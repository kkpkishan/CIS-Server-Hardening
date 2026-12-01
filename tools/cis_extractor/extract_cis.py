#!/usr/bin/env python3
"""
CIS Benchmark PDF extractor.

Reads an official CIS Benchmark PDF and extracts every recommendation with all
of its sections (Profile Applicability, Description, Rationale, Impact, Audit,
Remediation, Default Value, References, CIS Controls, Additional Information,
...) into structured JSON, readable Markdown and a CSV index. Audit and
Remediation keep their commands, scripts and expected-output blocks
("Verify the output includes:", "Example output:", ...) as separate blocks so
they can be turned into Ansible tasks.

The parser works from the fonts and positions in the PDF (PyMuPDF), not from
plain text, so code blocks keep their exact text and indentation. It handles
the CIS layouts used since 2014 (Linux, STIG, Windows Server, Bottlerocket).

Every run cross-checks the result against the PDF itself (Summary Table or
Table of Contents, word-for-word coverage, CIS Controls IG appendices, bash
syntax of scripts) and writes validation.json, so a missing or merged
recommendation is reported instead of silently lost.

For building automation it also adds, per recommendation, a corrected copy of
any CIS script that does not run as printed, repairs of misprinted headings,
and `derived` facts (packages, services, sysctl, registry, GPO path, STIG ids,
...; see derive.py), plus extracted/crossref.json across all benchmarks.

Usage:
    python extract_cis.py PDF [PDF ...] [-o OUTPUT_DIR] [-j JOBS]
    python extract_cis.py /path/to/CIS/OS -o extracted -j 6   # every PDF, one sub-folder per OS
"""
from __future__ import annotations

import argparse
import csv
import html
import json
import re
import shutil
import subprocess
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

try:
    import pymupdf  # PyMuPDF >= 1.24
except ImportError:  # pragma: no cover
    sys.exit("PyMuPDF is required: pip install -r requirements.txt")

__version__ = "2.1.0"

sys.path.insert(0, str(Path(__file__).resolve().parent))
import derive  # noqa: E402  (shell corrections + derived facts)

# --------------------------------------------------------------------------- #
# Patterns
# --------------------------------------------------------------------------- #
MONO_FONT_RE = re.compile(r"courier|consolas|mono|menlo|lucida ?console|inconsolata", re.I)
REC_ID_RE = re.compile(r"^(\d+(?:\.\d+)+)\s+(.*?)\s*$")
SECTION_ID_RE = re.compile(r"^(\d+(?:\.\d+)*)\s+(.*?)\s*$")
ASSESSMENT_RE = re.compile(r"\s*\((Automated|Manual|Scored|Not Scored)\)\s*$", re.I)


def status_name(m) -> str | None:
    return " ".join(w.capitalize() for w in m.group(1).split()) if m else None
FOOTER_RE = re.compile(
    r"^\s*(?:Page\s+\d+(?:\s+of\s+\d+)?|\d+\s*\|\s*P\s*a\s*g\s*e|P\s*a\s*g\s*e\s*\|?\s*\d+)\s*$", re.I)
ID_ONLY_RE = re.compile(r"^\s*(\d+(?:\.\d+)*)\s*$")
LIST_MARKER_RE = re.compile(r"^\s*(?:[•▪◦○●■□\-–]\s|\d{1,2}[.)]\s|[a-z][.)]\s|[ivx]{1,4}[.)]\s)")
BULLET_CHARS = "•▪◦○■□"
CONTROL_ROW_RE = re.compile(r"^(\d+\.\d+)\s+(.*)$")
VERSION_RE = re.compile(r"^v\d+$")

# Section headings inside a recommendation, normalised (lower case, no colon).
FIELD_HEADINGS = {
    "profile applicability": "profile_applicability",
    "description": "description",
    "rationale": "rationale",
    "rationale statement": "rationale",
    "impact": "impact",
    "impact statement": "impact",
    "audit": "audit",
    "audit procedure": "audit",
    "remediation": "remediation",
    "remediation procedure": "remediation",
    "default value": "default_value",
    "default values": "default_value",
    "references": "references",
    "cis controls": "cis_controls",
    "cis critical security controls": "cis_controls",
    "additional information": "additional_information",
    "mitre att&ck mappings": "mitre_attack_mappings",
}
FIELD_ORDER = [
    "profile_applicability", "description", "rationale", "impact", "audit",
    "remediation", "default_value", "references", "cis_controls",
    "additional_information", "mitre_attack_mappings",
]
FIELD_TITLES = {
    "profile_applicability": "Profile Applicability", "description": "Description",
    "rationale": "Rationale", "impact": "Impact", "audit": "Audit",
    "remediation": "Remediation", "default_value": "Default Value",
    "references": "References", "cis_controls": "CIS Controls",
    "additional_information": "Additional Information",
    "mitre_attack_mappings": "MITRE ATT&CK Mappings",
}
REQUIRED_FIELDS = ["profile_applicability", "description", "rationale", "audit", "remediation"]
# Section introductions may have Description/Rationale/References of their own;
# only recommendations have these.
REC_MARKER_FIELDS = {"profile_applicability", "audit", "remediation"}

OUTPUT_LABEL_RE = re.compile(
    r"(example output|output (?:is|should|includes|similar|will|must|matches)|expected output|output:|"
    r"\bverify\b[^.]*\b(?:output|returned|returns?|result|loaded|present|value|values|includes?|"
    r"match(?:es)?|similar|shows?|displays?|contains?)\b|"
    r"should (?:return|output|be returned|include|look|show|display|contain)|"
    r"returns?(?: the following)?:|similar to(?: the following)?:|normali[sz]ed form)",
    re.I,
)
COMMAND_LABEL_RE = re.compile(
    r"(run the following|following command|following script|execute the following|"
    r"commands?:|script:|perform the following)",
    re.I,
)
FILE_LABEL_RE = re.compile(
    r"(following line|following lines|add or modify|add or correct|add the following|edit (?:the )?|"
    r"create (?:or edit )?(?:the |a )?file|in the file|to the file|file:|parameter|/etc/\S+|"
    r"following content|section:|section\.|as follows:|directive format)",
    re.I,
)
ALTERNATIVE_RE = re.compile(r"^\W*(?:-\s*)?(?:or|and/or|and either|and)\W*$", re.I)


# --------------------------------------------------------------------------- #
# Low level text model
# --------------------------------------------------------------------------- #
@dataclass
class Span:
    text: str
    font: str
    size: float
    flags: int
    bbox: tuple | None = None

    @property
    def mono(self) -> bool:
        return bool(MONO_FONT_RE.search(self.font)) or bool(self.flags & 8)

    @property
    def bold(self) -> bool:
        return bool(self.flags & 16) or "bold" in self.font.lower()

    @property
    def italic(self) -> bool:
        return bool(self.flags & 2) or "italic" in self.font.lower() or "oblique" in self.font.lower()


@dataclass
class Line:
    page: int  # 0-based page index
    x0: float
    y0: float
    x1: float
    y1: float
    spans: list[Span]
    kind: str = "text"  # text | code
    first_on_page: bool = False
    last_on_page: bool = False

    @property
    def text(self) -> str:
        return "".join(s.text for s in self.spans)

    @property
    def size(self) -> float:
        sizes = [s.size for s in self.spans if s.text.strip()] or [s.size for s in self.spans]
        return max(sizes) if sizes else 0.0

    @property
    def height(self) -> float:
        return max(self.y1 - self.y0, 1.0)

    def solid(self) -> list[Span]:
        return [s for s in self.spans if s.text.strip()]

    def all_bold(self) -> bool:
        sp = self.solid()
        return bool(sp) and all(s.bold for s in sp)

    def all_italic(self) -> bool:
        sp = self.solid()
        return bool(sp) and all(s.italic for s in sp)

    def gy(self) -> float:
        """Global y (page-major) for ordering across pages."""
        return self.page * 10000.0 + self.y0


SPACE_CHARS = dict.fromkeys(map(ord, "           "), " ")


def clean(text: str) -> str:
    return text.translate(SPACE_CHARS).replace("​", "")


def detect_body_size(doc, pages) -> float:
    sizes = Counter()
    for p in pages:
        for b in doc[p].get_text("dict")["blocks"]:
            for ln in b.get("lines", []):
                for s in ln["spans"]:
                    if s["text"].strip() and not MONO_FONT_RE.search(s["font"]):
                        sizes[round(s["size"])] += len(s["text"])
    return float(sizes.most_common(1)[0][0]) if sizes else 12.0


# Text repeated in the page margins (classification labels such as
# "Internal Only - General", running headers). Filled per PDF by parse_pdf.
FURNITURE: set[str] = set()


def furniture_key(text: str) -> str:
    return re.sub(r"\d+", "#", re.sub(r"\s+", " ", text).strip())


def in_margin(y0: float, y1: float, height: float) -> bool:
    return y0 > height * 0.88 or y1 < height * 0.07


def detect_furniture(doc, pages) -> set[str]:
    pages = list(pages)
    step = max(1, len(pages) // 300)
    sample = pages[::step]
    seen_on = Counter()
    for p in sample:
        height = doc[p].rect.height
        keys = set()
        for b in doc[p].get_text("dict")["blocks"]:
            for ln in b.get("lines", []):
                t = "".join(s["text"] for s in ln["spans"]).strip()
                if t and in_margin(ln["bbox"][1], ln["bbox"][3], height):
                    keys.add(furniture_key(clean(t)))
        seen_on.update(keys)
    return {k for k, n in seen_on.items() if n >= max(3, 0.2 * len(sample))}


def page_lines(page, pno: int, body_size: float) -> list[Line]:
    """All meaningful lines of a page, in content order, footer removed."""
    flags = pymupdf.TEXT_PRESERVE_WHITESPACE | pymupdf.TEXT_MEDIABOX_CLIP
    height = page.rect.height
    out: list[Line] = []
    for b in page.get_text("dict", flags=flags)["blocks"]:
        if b.get("type") != 0:
            continue
        for ln in b["lines"]:
            spans = [
                Span(clean(s["text"]), s["font"], float(s["size"]), int(s["flags"]), tuple(s["bbox"]))
                for s in ln["spans"]
                if s["size"] >= 4  # drop the 2pt placeholder glyphs Word leaves in tables
            ]
            if not spans:
                continue
            x0, y0, x1, y1 = ln["bbox"]
            line = Line(pno, x0, y0, x1, y1, spans)
            text = line.text
            if y0 > height * 0.85 and (FOOTER_RE.match(text) or not text.strip()):
                continue  # page footer
            if FURNITURE and in_margin(y0, y1, height) and furniture_key(text) in FURNITURE:
                continue  # repeated header/footer text
            solid = line.solid()
            if solid and all(s.mono for s in solid) and max(s.size for s in solid) < body_size - 0.5:
                line.kind = "code"
            elif not solid:
                if spans and all(s.mono for s in spans) and max(s.size for s in spans) < body_size - 0.5:
                    line.kind = "code"  # blank line inside a code block
                else:
                    continue
            out.append(line)
    if out:
        out[0].first_on_page = True
        out[-1].last_on_page = True
    return out


# --------------------------------------------------------------------------- #
# Rendering lines into blocks (paragraphs / code)
# --------------------------------------------------------------------------- #
def span_markdown(line: Line) -> str:
    """Line text with inline code in backticks and bold in **."""
    groups: list[tuple[str, str]] = []
    for s in line.spans:
        style = "code" if s.mono else ("bold" if s.bold else "plain")
        if s.text.strip() == "" and groups:
            groups[-1] = (groups[-1][0], groups[-1][1] + s.text)
            continue
        if groups and groups[-1][0] == style:
            groups[-1] = (style, groups[-1][1] + s.text)
        else:
            groups.append((style, s.text))
    parts = []
    for style, txt in groups:
        if style == "plain" or not txt.strip():
            parts.append(txt)
            continue
        lead = txt[: len(txt) - len(txt.lstrip())]
        trail = txt[len(txt.rstrip()):]
        core = txt.strip()
        if style == "code":
            tick = "``" if "`" in core else "`"
            pad = " " if core.startswith("`") or core.endswith("`") else ""
            parts.append(f"{lead}{tick}{pad}{core}{pad}{tick}{trail}")
        else:
            parts.append(f"{lead}**{core}**{trail}")
    return "".join(parts)


def bulletize(text: str) -> str:
    stripped = text.lstrip()
    if stripped[:1] in BULLET_CHARS:
        return "- " + stripped[1:].lstrip()
    return text


def same_code_block(a: Line, b: Line) -> bool:
    if b.text.lstrip().startswith("#!") and a.text.strip() != "{":
        return False  # a shebang starts a new script (CIS sometimes prints "{" above it)
    if a.page == b.page:
        return (b.y0 - a.y1) < max(6.0, 0.6 * a.height)
    return b.page == a.page + 1 and a.last_on_page and b.first_on_page


def continues_paragraph(a: Line, b: Line) -> bool:
    if LIST_MARKER_RE.match(b.text) or b.text.lstrip()[:1] in BULLET_CHARS:
        return False
    if a.all_bold() and a.text.rstrip().endswith(":"):
        return False
    if b.all_bold() and b.text.rstrip().endswith(":") and not a.all_bold():
        return False
    if a.page == b.page:
        return (b.y0 - a.y1) < max(4.0, 0.45 * a.height) and b.x0 >= a.x0 - 25
    return (
        b.page == a.page + 1 and a.last_on_page and b.first_on_page
        and not a.text.rstrip().endswith((":", "."))
    )


# Word pieces glued together when a soft-wrapped line is rejoined ("60-" + "cramfs.conf").
# The coverage check adds them back so it can count words exactly.
JOINED_FRAGMENTS: Counter = Counter()
# Words of field heading lines ("Rationale Statement:") turned into structure.
HEADING_WORDS: Counter = Counter()


def note_join(left: str, right: str) -> None:
    lw, rw = left.split(), right.split()
    if lw and rw:
        JOINED_FRAGMENTS[lw[-1]] += 1
        JOINED_FRAGMENTS[rw[0]] += 1


def join_wrapped(prev: str, nxt: str) -> str:
    """Join two visual lines of one paragraph. Lines that were wrapped in the
    middle of a token (URLs, paths) carry no trailing space in the PDF."""
    if prev.endswith((" ", "\t")) or not prev.strip() or not nxt.strip() or nxt[:1].isspace():
        return prev.rstrip() + " " + nxt.lstrip()
    note_join(prev, nxt)
    return prev + nxt


def char_width(line: Line) -> float:
    return 0.6 * (line.size or 9.0)  # monospace glyphs are 0.6 em wide


def visible_end(line: Line) -> float:
    """x where the last visible character ends (trailing spaces removed)."""
    t = line.text
    return line.x1 - char_width(line) * (len(t) - len(t.rstrip()))


# "# certificate files - just CA for a client": a comment line of a config
# example, never a command that Word wrapped
PROSE_COMMENT_RE = re.compile(r"^\s*#\s+[A-Za-z][A-Za-z,()]*(?:\s+(?:-\s+)?[A-Za-z][A-Za-z,()]*){3,}\s*$")
PROMPT_START_RE = re.compile(r"^(?:[#$]\s|#!|[{}]|-AND|-OR|- OR|- AND)")


def code_text(lines: list[Line], right_limit: float | None = None) -> tuple[str, int]:
    """Text of a code block. Word wraps long code lines inside the grey box;
    those soft wraps are joined back so commands stay intact:
      1. a line that ends without a trailing space was broken mid-token;
      2. a line ending with a space is a soft wrap when the next line starts
         at the left edge and its first word could not have fitted on it.
    Returns (text, number of joined lines)."""
    solid = [l for l in lines if l.text.strip()]
    base = min((l.x0 for l in solid), default=lines[0].x0)
    rows: list[dict] = []
    joined = 0
    for l in lines:
        t = l.text
        cw = char_width(l)
        prev = rows[-1] if rows else None
        if prev and prev["text"].strip() and t.strip():
            # Word also breaks after a hyphen or slash, well before the edge; any
            # other line ending 10+ characters before the edge was not wrapped.
            if not prev["text"].endswith((" ", "\t")) and (
                    not right_limit or prev["text"].endswith(("-", "/"))
                    or prev["x1"] >= right_limit - 10 * cw):
                note_join(prev["text"], t)
                prev["text"] += t.lstrip()
                prev["x1"] = l.x1
                joined += 1
                continue
            if (right_limit and not t.startswith((" ", "\t")) and abs(l.x0 - base) < cw
                    and not PROMPT_START_RE.match(t) and not (PROSE_COMMENT_RE.match(prev["text"])
                                 and re.search(r"[=(\[{$/#]", t.split()[0]))):
                first_word = t.split()[0]
                # Word moves a word to the next line when it would end past the
                # margin; positions are on a fixed character grid.
                if prev["x1"] + cw * len(first_word) > right_limit + 0.25 * cw:
                    prev["text"] = prev["text"].rstrip() + " " + t
                    prev["x1"] = l.x1
                    joined += 1
                    continue
        if t.strip():
            extra = int(round((l.x0 - base) / cw)) if l.x0 - base > cw * 0.5 else 0
            rows.append({"text": " " * extra + t, "x1": l.x1})
        else:
            rows.append({"text": "", "x1": l.x1})
    out = [r["text"].rstrip() for r in rows]
    while out and not out[0].strip():
        out.pop(0)
    while out and not out[-1].strip():
        out.pop()
    return "\n".join(out), joined


PROMPT_LINE_RE = re.compile(r"^\s*[#$]\s+\S")
KNOWN_COMMANDS = set("""
aa-enforce aa-status aide apparmor_parser apparmor_status apt apt-cache apt-get apt-key augenrules ausearch
auditctl authselect awk bash cat chage chgrp chmod chown chronyc chrony cp crontab cut dconf df dnf
dpkg dpkg-query du echo egrep faillock find findmnt fips-mode-setup firewall-cmd gdbus getenforce getent
gpg grep grub-mkconfig grub2-mkconfig grub2-setpassword grubby gsettings head id ip ip6tables iptables
iptables-save ip6tables-save journalctl less ln loginctl ls lsmod lsof mkdir modinfo modprobe mokutil
mount mv needs-restarting netstat nft nmcli ntpq openssl pam-auth-update passwd pgrep printf ps
pwck grpck readlink rm rmmod rpm rsyslogd sed semanage semodule sestatus setenforce sh sort source ss
ssh-keygen sshd stat sudo swapon sysctl systemctl systemd-analyze tail tee test timedatectl touch tr
ufw umask uniq update-crypto-policies update-grub update-initramfs useradd userdel usermod vi visudo
wc who xargs yum zypper cd export unset sha256sum sha512sum ln restorecon chcon getsebool setsebool
""".split())


def looks_like_command(line: str) -> bool:
    """'# auditctl -l | grep time-change' (a command) vs '# module(load="imtcp")'
    or '# Set this to true ...' (commented lines of a file)."""
    m = re.match(r"^\s*[#$]\s+(?:sudo\s+)?(\S+)", line)
    if not m:
        return False
    tok = m.group(1)
    return tok in KNOWN_COMMANDS or bool(re.match(r"^/(?:usr/)?s?bin/[\w.-]+$", tok)) or tok.endswith("ctl")


def classify_code(text: str, label: str | None, context: str = "", previous_role: str | None = None) -> str:
    """Role of a code block: script | command | expected_output | file_content | other.
    `label` is the paragraph right before the block, `context` the one before that."""
    lines = [l for l in text.splitlines() if l.strip()]
    first = lines[0].lstrip() if lines else ""
    lab = label or ""
    if first.startswith("#!") or (first == "{" and len(lines) > 1 and lines[1].lstrip().startswith("#!")):
        return "script"
    if previous_role and ALTERNATIVE_RE.match(lab):
        return previous_role  # "- OR -" between two alternatives of the same kind
    if lines and all(PROMPT_LINE_RE.match(l) for l in lines) and (
            COMMAND_LABEL_RE.search(lab) or all(looks_like_command(l) for l in lines)):
        # "Run the following command and verify the output:" + "# sshd -T | grep ..."
        return "command"
    if OUTPUT_LABEL_RE.search(lab):
        return "expected_output"
    if lines and all(re.match(r"^\s*[#$]\s+\S", l) for l in lines):
        return "command"
    if COMMAND_LABEL_RE.search(lab):
        return "command"
    if FILE_LABEL_RE.search(lab):
        return "file_content"
    if lines and re.match(r"^\s*[#$]\s+\S", lines[0]):
        # "# comment" + configuration lines (rsyslog `global(...)`, `key = value`)
        # shown as an example of a file to edit
        rest = [l for l in lines[1:] if not re.match(r"^\s*[#$]\s", l)]
        if rest and FILE_LABEL_RE.search(context) and all(
                re.match(r"^\s*[\w.$-]+\s*\(|^\s*[\w.-]+\s*=", l) for l in rest):
            return "file_content"
        return "command"
    if FILE_LABEL_RE.search(context):
        return "file_content"
    return "other"


def build_blocks(lines: list[Line], right_limit: float | None = None) -> list[dict]:
    """Group lines into ordered text/code blocks with markdown + plain text."""
    groups: list[dict] = []
    for ln in lines:
        if ln.kind == "code":
            if groups and groups[-1]["type"] == "code" and same_code_block(groups[-1]["lines"][-1], ln):
                groups[-1]["lines"].append(ln)
            else:
                groups.append({"type": "code", "lines": [ln]})
        else:
            if groups and groups[-1]["type"] == "text" and continues_paragraph(groups[-1]["lines"][-1], ln):
                groups[-1]["lines"].append(ln)
            else:
                groups.append({"type": "text", "lines": [ln]})

    blocks: list[dict] = []
    last_text: str | None = None
    prev_text: str = ""
    for g in groups:
        if g["type"] == "code":
            txt, joined = code_text(g["lines"], right_limit)
            if not txt.strip():
                continue
            prev_role = next((b["role"] for b in reversed(blocks) if b["type"] == "code"), None)
            blk = {
                "type": "code",
                "label": last_text,
                "role": classify_code(txt, last_text, prev_text, prev_role),
                "text": txt,
                "page": g["lines"][0].page + 1,
            }
            if joined:
                blk["wrapped_lines_joined"] = joined
            blocks.append(blk)
        else:
            md, plain = "", ""
            for ln in g["lines"]:
                md = join_wrapped(md, span_markdown(ln)) if md else span_markdown(ln)
                plain = join_wrapped(plain, ln.text) if plain else ln.text
            md, plain = bulletize(md.strip()), bulletize(plain.strip())
            if not plain:
                continue
            blocks.append({"type": "text", "text": plain, "markdown": md, "page": g["lines"][0].page + 1})
            prev_text, last_text = last_text or "", plain
    return blocks


def blocks_markdown(blocks: list[dict]) -> str:
    out = []
    for b in blocks:
        if b["type"] == "code":
            fence = "```"
            while fence in b["text"] or fence in b.get("corrected_text", ""):
                fence += "`"
            out.append(f"{fence}\n{b['text']}\n{fence}")
            if b.get("corrected_text"):
                why = "; ".join(b["corrections"])
                out.append(f"<details><summary>Corrected copy (not CIS text): {why}</summary>\n\n"
                           f"{fence}\n{b['corrected_text']}\n{fence}\n\n</details>")
        else:
            out.append(b["markdown"])
    return "\n\n".join(out)


# --------------------------------------------------------------------------- #
# CIS Controls table
# --------------------------------------------------------------------------- #
def parse_controls_table(lines: list[Line], body_size: float) -> tuple[list[dict], list[str]]:
    """Parse the 'CIS Controls:' part of one recommendation into mappings.

    Handles the table layout (version | control | IG1 IG2 IG3 with ● marks, at
    any font size) and the older text layout ("Version 7" followed by
    "5.1 Title" and a description). The raw text is kept separately by the
    caller, so nothing is lost even if a row cannot be structured."""
    warnings: list[str] = []
    header = [l for l in lines if l.all_bold()]
    data = [l for l in lines if not l.all_bold() and l.text.strip()]

    # IG column centres, per page (the table can continue on the next page).
    ig_centres: dict[int, list[float]] = {}
    for l in header + data:
        t = re.sub(r"\s+", " ", l.text.strip())
        if re.fullmatch(r"IG ?1 IG ?2 IG ?3", t):
            w = l.x1 - l.x0
            ig_centres[l.page] = [l.x0 + w / 6, l.x0 + w / 2, l.x0 + 5 * w / 6]
        elif re.fullmatch(r"IG ?[123]", t):
            ig_centres.setdefault(l.page, [0.0, 0.0, 0.0])
            ig_centres[l.page][int(t[-1]) - 1] = (l.x0 + l.x1) / 2
    ig_centres = {p: c for p, c in ig_centres.items() if 0.0 not in c}
    any_centres = next(iter(ig_centres.values()), None)
    header_words = {"Controls", "Version", "Control", "Controls Version", "IG 1", "IG 2", "IG 3",
                    "IG 1 IG 2 IG 3", "IG1", "IG2", "IG3"}
    data = [l for l in data if re.sub(r"\s+", " ", l.text.strip()) not in header_words]

    # IG marks: "●" lines, or "●" spans inside a line of other text
    marks: list[Line] = []
    rest: list[Line] = []
    for l in data:
        mark_spans = [sp for sp in l.spans if sp.text.strip() and set(sp.text.strip()) <= set("●✓✔")]
        if not mark_spans:
            rest.append(l)
            continue
        for sp in mark_spans:
            x0, y0, x1, y1 = sp.bbox or (l.x0, l.y0, l.x1, l.y1)
            marks.append(Line(l.page, x0, y0, x1, y1, [sp]))
        other = [sp for sp in l.spans if sp not in mark_spans]
        if any(sp.text.strip() for sp in other):
            xs = [sp.bbox for sp in other if sp.bbox and sp.text.strip()]
            x0 = min(b[0] for b in xs) if xs else l.x0
            x1 = max(b[2] for b in xs) if xs else l.x1
            rest.append(Line(l.page, x0, l.y0, x1, l.y1, other))
    content = sorted(rest, key=lambda l: (l.gy(), l.x0))

    table_layout = bool(ig_centres) or bool(marks) or any(
        re.sub(r"\s+", " ", l.text.strip()) in header_words for l in header)
    rows: list[dict] = []
    vlabels: list[tuple[str, Line]] = []
    text_version: str | None = None
    sizes = sorted({round(l.size) for l in content})
    big = sizes[-1] if sizes else body_size
    for l in content:
        t = re.sub(r"\s+", " ", l.text.strip())
        mv = re.fullmatch(r"(?:CIS )?(?:Controls )?Version (\d+)", t, re.I)
        if mv:  # older text layout
            text_version = f"v{mv.group(1)}"
            continue
        if VERSION_RE.match(t):
            vlabels.append((t, l))
            continue
        m = re.match(r"^(v\d+)\s+(\d+(?:\.\d+)?)\s+(\S.*)$", t)
        if m:  # "v8 4.8 Title" on one line
            rows.append({"id": m.group(2), "title": [m.group(3)], "desc": [], "lines": [l], "version": m.group(1)})
            continue
        m = re.match(r"^(\d+(?:\.\d+)?)\s+(\S.*)$", t)
        if m and (l.size >= big - 0.5 or not rows or rows[-1]["desc"] or len(sizes) == 1):
            rows.append({"id": m.group(1), "title": [m.group(2)], "desc": [], "lines": [l],
                         "version": text_version})
            continue
        if rows:
            r = rows[-1]
            first = r["lines"][0]
            same_line_block = l.page == r["lines"][-1].page and l.y0 - r["lines"][-1].y1 < 0.6 * l.height
            # the description starts indented, with a leading space, or in a smaller font
            starts_desc = (l.text[:1].isspace() or l.x0 > first.x0 + 4
                           or (len(sizes) > 1 and l.size < big - 0.5)
                           or not table_layout)  # plain-text layout: one-line titles
            if not r["desc"] and not starts_desc and same_line_block:
                r["title"].append(t)  # wrapped title
            else:
                r["desc"].append(t)
            r["lines"].append(l)
        else:
            warnings.append(f"CIS Controls text outside any row: {t!r}")

    # Version labels of the table layout are vertically centred in (possibly
    # merged) cells: split rows into consecutive groups, one per label.
    for r in rows:
        r["top"] = min(x.gy() for x in r["lines"])
        r["bottom"] = max(x.page * 10000.0 + x.y1 for x in r["lines"])
    todo = [i for i, r in enumerate(rows) if r["version"] is None]
    labs = sorted(vlabels, key=lambda v: v[1].gy())
    if todo and labs:
        sub = [rows[i] for i in todo]
        n, k = len(sub), len(labs)
        if k == 1:
            for r in sub:
                r["version"] = labs[0][0]
        elif n >= k:
            def splits(start, remaining):
                if remaining == 1:
                    yield [(start, n)]
                    return
                for end in range(start + 1, n - remaining + 2):
                    for rest in splits(end, remaining - 1):
                        yield [(start, end)] + rest
            best = None
            for parts in splits(0, k):
                cost = sum(abs((sub[a]["top"] + sub[b - 1]["bottom"]) / 2 - (lab.gy() + lab.height / 2))
                           for (a, b), (_, lab) in zip(parts, labs))
                if best is None or cost < best[0]:
                    best = (cost, parts)
            for (a, b), (name, _) in zip(best[1], labs):
                for r in sub[a:b]:
                    r["version"] = name
        else:
            for r in sub:
                r["version"] = min(labs, key=lambda v: abs(v[1].gy() - r["top"]))[0]

    result = [{
        "version": r["version"],
        "control_id": r["id"],
        "title": " ".join(r["title"]).strip(),
        "description": " ".join(r["desc"]).strip(),
        "ig1": False, "ig2": False, "ig3": False,
    } for r in rows]

    for m in marks:
        centres = ig_centres.get(m.page) or any_centres
        if not centres or not rows:
            warnings.append("IG mark found but IG columns or control rows not located")
            continue
        cx = (m.x0 + m.x1) / 2
        col = min(range(3), key=lambda i: abs(centres[i] - cx))
        my = m.gy() + m.height / 2
        cand = [i for i, r in enumerate(rows) if r["top"] - 12 <= my <= r["bottom"] + 12]
        if not cand:
            warnings.append("IG mark outside every control row")
            continue
        idx = min(cand, key=lambda i: abs((rows[i]["top"] + rows[i]["bottom"]) / 2 - my))
        result[idx][f"ig{col + 1}"] = True
    return result, warnings


# --------------------------------------------------------------------------- #
# Document level parsing
# --------------------------------------------------------------------------- #
@dataclass
class Rec:
    id: str
    title_lines: list[str]
    page: int
    section_id: str | None
    fields: dict[str, list[Line]] = field(default_factory=dict)
    preamble: list[Line] = field(default_factory=list)
    order: list[str] = field(default_factory=list)
    last_page: int = 0


@dataclass
class Section:
    id: str
    title: str
    level: int
    page: int
    parent: str | None
    lines: list[Line] = field(default_factory=list)


def field_key(ln: Line) -> str | None:
    """Field name if the line is a field heading such as 'Audit:'. Headings are
    bold; a few older PDFs print one in regular weight, so a regular-weight line
    counts too when it is exactly the heading followed by a colon."""
    t = re.sub(r"\s+", " ", ln.text).strip()
    if not t or len(t) > 50:
        return None
    key = FIELD_HEADINGS.get(re.sub(r"[\s:®]+$", "", t).lower().replace("®", "").strip())
    if not key:
        return None
    if ln.all_bold() or (ln.kind == "text" and t.endswith(":")):
        return key
    return None


INLINE_HEADING_RE = re.compile(
    r"^(.*?[.)'\"\w])\s+((?:Profile Applicability|Description|Rationale|Impact|Audit|Remediation|"
    r"Default Value|References|CIS Controls|Additional Information):)\s*$")
INLINE_TITLE_RE = re.compile(
    r"^(.*?[.:)])\s+(\d+(?:\.\d+)+\s+\S.*\((?:Scored|Not Scored|Automated|Manual)\))\s*$")
STATUS_TITLE_RE = re.compile(r"^\d+(?:\.\d+)+\s+\S.*\((?:Scored|Not Scored|Automated|Manual)\)\s*$")


def split_line(ln: Line, at: int) -> tuple[Line, Line]:
    """Split a line into two at character offset `at` of its text."""
    first, second, pos = [], [], 0
    for s in ln.spans:
        end = pos + len(s.text)
        if end <= at:
            first.append(s)
        elif pos >= at:
            second.append(s)
        else:
            cut = at - pos
            first.append(Span(s.text[:cut], s.font, s.size, s.flags))
            second.append(Span(s.text[cut:], s.font, s.size, s.flags))
        pos = end
    frac = at / max(len(ln.text), 1)
    xm = ln.x0 + (ln.x1 - ln.x0) * frac
    a = Line(ln.page, ln.x0, ln.y0, xm, ln.y1, first, ln.kind, ln.first_on_page, False)
    b = Line(ln.page, xm, ln.y0, ln.x1, ln.y1, second, "text", False, ln.last_on_page)
    return a, b


def normalize_lines(lines: list[Line]) -> tuple[list[Line], Counter]:
    """Repair formatting slips of older PDFs before parsing:
    - a field heading printed at the end of another line ("... the file. Audit:")
      is split onto its own line;
    - a recommendation title or field heading set in the code font is text."""
    out: list[Line] = []
    fixes = Counter()
    for ln in lines:
        t = ln.text.rstrip()
        if ln.kind == "text":
            mt = INLINE_TITLE_RE.match(t)
            if mt and len(mt.group(1).strip()) > 2:
                # "...installation directories. 5.1.1 Ensure NIS is not installed (Scored)"
                a, b = split_line(ln, len(mt.group(1)))
                out.extend([a, b])
                fixes["inline_title_split"] += 1
                continue
            m = INLINE_HEADING_RE.match(t)
            if m and len(m.group(1).strip()) > 2:
                a, b = split_line(ln, len(m.group(1)))
                if a.text.strip() and FIELD_HEADINGS.get(m.group(2)[:-1].lower()):
                    out.extend([a, b])
                    fixes["inline_field_heading_split"] += 1
                    continue
        if ln.kind == "code" and (STATUS_TITLE_RE.match(t.strip()) or
                                  (ln.all_bold() and field_key(ln))):
            ln.kind = "text"
            fixes["heading_in_code_font"] += 1
        out.append(ln)
    return out, fixes


def heading_style(ln: Line) -> tuple:
    return (ln.all_bold(), ln.all_italic(), round(ln.size * 2) / 2)


def known_section_titles(doc, ranges, body_size) -> dict[str, str]:
    """Section ids and titles the PDF itself lists (bookmarks, Summary Table)."""
    known: dict[str, str] = {}
    for lvl, t, pg in ranges["toc"]:
        m = SECTION_ID_RE.match(t.strip())
        if m:
            known[m.group(1)] = m.group(2)
    key = next((k for k in ranges["appendix"] if k.startswith("Appendix: Summary Table")), None)
    if key:
        a, b = ranges["appendix"][key]
        for i, t, is_sec in parse_listing_appendix(doc, a, b, body_size):
            if is_sec and t:
                known.setdefault(i, t)
    return known


def classify_headings(lines: list[Line], body_size: float,
                      known_sections: dict[str, str] | None = None) -> list[str | None]:
    """Role of every line: 'doc' (part heading), 'sec'/'sec_cont' (section heading
    and its wrapped lines), 'rec'/'rec_cont' (recommendation title), or None.

    Fonts differ between CIS templates (italic titles, bold or bold-italic
    sections, ...), so the decision is made from content: a numbered heading is
    a recommendation when a field heading (Profile Applicability:, Description:,
    ...) follows it before the next numbered heading; otherwise it is a section."""
    roles: list[str | None] = [None] * len(lines)
    heads: list[tuple[int, str]] = []
    cont_of: dict[int, int] = {}
    xs = Counter(round(l.x0) for l in lines if l.kind == "text")
    left_margin = float(xs.most_common(1)[0][0]) if xs else 72.0
    prev_head: int | None = None
    skip: set[int] = set()
    for i, ln in enumerate(lines):
        if i in skip:
            continue
        if ln.kind != "text":
            prev_head = None
            continue
        t = ln.text.strip()
        m = SECTION_ID_RE.match(t)
        # A title printed in body text by mistake: "N.N ... " directly followed
        # (after its wrapped lines) by "Profile Applicability:".
        if m and "." in m.group(1) and ln.all_bold() is False and ln.size < body_size + 0.5:
            nxt = next((j for j in range(i + 1, min(i + 4, len(lines)))
                        if field_key(lines[j]) == "profile_applicability"), None)
            prev_first = int(heads[-1][1].split(".")[0]) if heads else None
            first = int(m.group(1).split(".")[0])
            if (nxt is not None and all(lines[k].kind == "text" and lines[k].page == ln.page
                                        for k in range(i + 1, nxt))
                    and (prev_first is None or prev_first <= first <= prev_first + 2)):
                heads.append((i, m.group(1)))
                for k in range(i + 1, nxt):
                    cont_of[k] = i
                    skip.add(k)
                prev_head = None
                continue
        if ln.size >= body_size + 8 and ln.all_bold() and not m:
            roles[i] = "doc"  # "Recommendations"
            prev_head = None
            continue
        styled = (ln.size >= body_size + 0.5 and (ln.all_bold() or ln.all_italic())) or bool(STATUS_TITLE_RE.match(t))
        if (not styled and m and known_sections and m.group(1) in known_sections
                and norm_title(m.group(2)) == norm_title(known_sections[m.group(1)])
                and abs(ln.x0 - left_margin) < 3):
            styled = True  # a section heading printed as plain text, listed by the PDF itself
        if (not styled and m and "." in m.group(1) and ln.all_bold() and not ln.all_italic()
                and ln.size >= body_size - 0.5 and abs(ln.x0 - left_margin) < 3 and heads):
            # deep section headings printed bold at body size: accept when the
            # number continues the current branch ("18.8.45.3.3" after "18.8.45.3.2.1")
            parent = m.group(1).rsplit(".", 1)[0]
            last = heads[-1][1]
            styled = last == parent or last.startswith(parent + ".")
        # the last line of a wrapped title ends with its assessment status, even
        # when an old PDF sets it in another font
        status_end = bool(re.search(r"\((?:Scored|Not Scored|Automated|Manual)\)\s*$", t))
        if not styled and not (status_end and prev_head is not None):
            prev_head = None
            continue
        if prev_head is not None:
            p = lines[prev_head]
            close = ((ln.page == p.page and (ln.y0 - p.y1) < (1.0 if status_end else 0.75) * max(ln.size, p.size))
                     or (ln.page == p.page + 1 and p.last_on_page and ln.first_on_page))  # title split by a page break
            head_id = heads[-1][1]
            plausible_new = bool(m) and m.group(1).split(".")[0] in {
                head_id.split(".")[0], str(int(head_id.split(".")[0]) + 1)}
            if close and (heading_style(p) == heading_style(ln) or status_end) and not plausible_new:
                cont_of[i] = heads[-1][0]
                prev_head = i
                continue
        if m and heads:
            # a heading continues the current chapter or starts one of the next
            # ones; "32 Bit Rules" inside an audit procedure is not a heading
            prev_first = int(heads[-1][1].split(".")[0])
            if not prev_first <= int(m.group(1).split(".")[0]) <= prev_first + 2:
                m = None
        if m:
            heads.append((i, m.group(1)))
            prev_head = i
        else:
            prev_head = None  # an unnumbered sub-heading: stays in the text
    starts = [h for h, _ in heads] + [len(lines)]
    for k, (i, _) in enumerate(heads):
        nxt = starts[k + 1]
        # Section introductions can carry their own "References:", so only the
        # core fields mark a recommendation.
        is_rec = any(field_key(lines[j]) in REC_MARKER_FIELDS for j in range(i + 1, nxt))
        roles[i] = "rec" if is_rec else "sec"
    for j, h in cont_of.items():
        roles[j] = roles[h] + "_cont"
    return roles


def toc_page(toc, predicate) -> int | None:
    for lvl, title, page, *_ in toc:
        if predicate(title.strip()):
            return page - 1
    return None


def scan_big_headings(doc) -> list[tuple[int, str, float, bool]]:
    """(page, text, size, bold) of every large heading line, for PDFs without bookmarks."""
    out = []
    for i in range(len(doc)):
        for b in doc[i].get_text("dict")["blocks"]:
            for ln in b.get("lines", []):
                sp = [s for s in ln["spans"] if s["text"].strip()]
                if not sp:
                    continue
                size = max(s["size"] for s in sp)
                if size < 13.5:
                    continue
                bold = all(s["flags"] & 16 or "bold" in s["font"].lower() for s in sp)
                out.append((i, "".join(s["text"] for s in ln["spans"]).strip(), size, bold))
    return out


def find_ranges(doc) -> dict:
    toc = [(lvl, t.strip(), p - 1) for lvl, t, p, *_ in doc.get_toc(simple=True)]
    ranges = {"toc": toc}
    scanned = None
    # Start: the "Recommendations" part, or the first top-level section ("1 Initial Setup").
    cands = [p for lvl, t, p in toc if t == "Recommendations" or re.match(r"^1\s+[A-Za-z]", t)]
    rec_start = min(cands) if cands else None
    if rec_start is None:
        scanned = scan_big_headings(doc)
        cands = [p for p, t, size, bold in scanned if p > 1 and (
            (t == "Recommendations" and size >= 18) or
            (bold and re.match(r"^1\s+[A-Z][^.]*$", t) and not re.search(r"\.{4,}|\s\d+$", t)))]
        rec_start = min(cands) if cands else None
    if rec_start is None:
        raise ValueError("Could not find the 'Recommendations' part of the PDF")

    # Appendices: from bookmarks, else from the big "Appendix..." headings.
    appx = sorted({(p, t) for lvl, t, p in toc if t.startswith("Appendix") and p > rec_start})
    if not appx:
        scanned = scanned if scanned is not None else scan_big_headings(doc)
        seen = set()
        for p, t, size, bold in scanned:
            if p > rec_start and bold and size >= 16 and t.startswith("Appendix") and t not in seen:
                appx.append((p, t))
                seen.add(t)
    first_appx = appx[0][0] if appx else len(doc)
    if not any(t.startswith("Appendix: Summary Table") for _, t in appx):
        # Old PDFs: the summary checklist ("Control | Set Correctly | Yes No")
        # follows the last recommendation without a heading of its own.
        for p in range(rec_start + 1, first_appx):
            words = [w[4] for w in doc[p].get_text("words") if w[1] < doc[p].rect.height * 0.3]
            if "Correctly" in words and "Yes" in words and "No" in words:
                appx = sorted(appx + [(p, "Appendix: Summary Table")])
                break
    rec_end = appx[0][0] if appx else len(doc)
    ranges["rec"] = (rec_start, rec_end)
    ranges["appendix"] = {}
    for i, (p, t) in enumerate(appx):
        nxt = appx[i + 1][0] if i + 1 < len(appx) else len(doc)
        ranges["appendix"][t] = (p, max(nxt, p + 1))
    toc = [(lvl, t, p + 1) for lvl, t, p in toc]  # back to 1-based for toc_page()
    ranges["profile_definitions"] = toc_page(toc, lambda t: t == "Profile Definitions")
    ranges["acknowledgements"] = toc_page(toc, lambda t: t == "Acknowledgements")
    ranges["target"] = toc_page(toc, lambda t: t == "Target Technology Details")
    ranges["intended"] = toc_page(toc, lambda t: t == "Intended Audience")
    return ranges


def heading_slice(doc, start_page, end_page, start_text, stop_texts, body_size) -> list[Line]:
    """Lines between a heading and the next of the stop headings."""
    if start_page is None:
        return []
    lines = []
    for p in range(start_page, min(end_page + 1, len(doc))):
        lines.extend(page_lines(doc[p], p, body_size))
    out, on = [], False
    for l in lines:
        t = l.text.strip()
        is_heading = l.all_bold() and l.size >= body_size + 1
        if is_heading and t == start_text:
            on = True
            continue
        if on and is_heading and t in stop_texts:
            break
        if on:
            out.append(l)
    return out


def parse_metadata(doc, pdf_path: Path) -> dict:
    first = doc[0].get_text("text")
    lines = [l.strip() for l in first.splitlines() if l.strip()]
    version = date = None
    title_parts = []
    for l in lines:
        m = re.search(r"\bv(\d+\.\d+\.\d+)\b", l)
        if m and version is None:
            version = m.group(1)
            d = re.search(r"(\d{1,2}[-/]\d{1,2}[-/]\d{4})", l)
            date = d.group(1) if d else None
            break
        title_parts.append(l)
    junk = re.compile(r"https?://|www\.|Internal Only|Microsoft Word|\.docx?\b", re.I)
    meta_title = ((doc.metadata or {}).get("title") or "").strip()
    if junk.search(meta_title):
        meta_title = ""
    cover = " ".join(l for l in title_parts if not junk.search(l))
    title = meta_title or cover or pdf_path.stem
    if version and f"v{version}" not in title:
        title = f"{title} v{version}"
    return {
        "title": title.strip(),
        "version": version,
        "release_date": date,
        "source_file": pdf_path.name,
        "pages": len(doc),
    }


def parse_listing_appendix(doc, start: int, end: int, body_size: float) -> list[tuple[str, str, bool]]:
    """Rows (id, title, is_section) of the Summary Table / IG appendix tables.
    Uses the drawn table grid when there is one, else line positions."""
    rows = parse_listing_tables(doc, start, end)
    if rows:
        return rows
    return parse_listing_positions(doc, start, end, body_size)


def parse_listing_tables(doc, start: int, end: int) -> list[tuple[str, str, bool]]:
    rows: list[list] = []
    for p in range(start, end):
        try:
            tables = doc[p].find_tables().tables
        except Exception:
            tables = []
        for t in tables:
            for r in t.extract():
                cells = [clean(c or "").strip() for c in r]
                if not cells:
                    continue
                raw_id = re.sub(r"\s+", "", cells[0])
                rid = raw_id.rstrip(".")
                rest = [c for c in cells[1:] if c]
                texts = [c for c in rest if re.search(r"[A-Za-z]{2}", c)]
                if rows and rows[-1][3].endswith(".") and re.fullmatch(r"\d+(?:\.\d+)*", rid):
                    # an id wrapped across two table rows: "18.10.26." + "2"
                    rows[-1][0] = rows[-1][3] + rid
                    rows[-1][3] = rows[-1][3] + raw_id
                    if texts:
                        rows[-1][1] = f"{rows[-1][1]} {re.sub(r'\s+', ' ', texts[0])}".strip()
                    continue
                if re.fullmatch(r"\d+(?:\.\d+)*", rid):
                    title = re.sub(r"\s+", " ", texts[0]) if texts else ""
                    # underscores and the Yes/No header end up as stray tokens
                    title = re.sub(r"(?:\s+(?:_+|Yes|No))+\s*$", "", re.sub(r"\s_+(?=\s|$)", "", title))
                    marks = [c for c in rest if c not in texts]
                    rows.append([rid, title, not marks, raw_id])
                elif not cells[0] and texts and rows and not any(
                        k in texts[0] for k in ("CIS Benchmark", "Recommendation", "Correctly")) \
                        and texts[0].strip() not in ("Yes", "No", "Set"):
                    rows[-1][1] = f"{rows[-1][1]} {re.sub(r'\s+', ' ', texts[0])}".strip()
    # Recommendation rows carry an assessment status in their title when the
    # PDF uses one; otherwise they are the rows with Yes/No checkboxes.
    status = re.compile(r"\((?:Automated|Manual|Scored|Not Scored)\)", re.I)
    if any(status.search(r[1]) for r in rows):
        for r in rows:
            r[2] = not status.search(r[1])
    return [tuple(r[:3]) for r in rows]


def parse_listing_positions(doc, start: int, end: int, body_size: float) -> list[tuple[str, str, bool]]:
    rows = []
    for p in range(start, end):
        lines = page_lines(doc[p], p, body_size)
        raw_ids = sorted((l for l in lines if ID_ONLY_RE.match(l.text) and l.x0 < 160), key=lambda l: l.y0)
        ids_set = set(id(l) for l in raw_ids)
        # Long ids wrap inside the narrow id column ("18.10.57.3.1" + "0.1").
        ids: list[Line] = []
        for l in raw_ids:
            if ids and l.y0 - ids[-1].y1 < 0.45 * ids[-1].height and abs(l.x0 - ids[-1].x0) < 30:
                prev = ids[-1]
                ids[-1] = Line(prev.page, prev.x0, prev.y0, max(prev.x1, l.x1), l.y1,
                               [Span(prev.text.strip() + l.text.strip(), prev.spans[0].font,
                                     prev.spans[0].size, prev.spans[0].flags)])
            else:
                ids.append(l)
        titles = [l for l in lines if id(l) not in ids_set and 140 <= l.x0 < 460 and l.text.strip()
                  and not l.text.strip().startswith("CIS Benchmark Recommendation")]
        for l in ids:
            rows.append({"id": l.text.strip(), "y": l.y0 + l.height / 2, "page": p,
                         "bold": l.all_bold(), "title": []})
        page_rows = [r for r in rows if r["page"] == p]
        for t in sorted(titles, key=lambda l: l.y0):
            if not page_rows:
                continue
            cy = t.y0 + t.height / 2
            r = min(page_rows, key=lambda r: abs(r["y"] - cy))
            if abs(r["y"] - cy) < 30:
                r["title"].append(t.text.strip())
    return [(r["id"], re.sub(r"\s+", " ", " ".join(r["title"])).strip(), r["bold"]) for r in rows]


def make_entry(key: str, blocks: list[dict]) -> dict:
    """A recommendation field: Markdown text + ordered blocks (+ lists)."""
    entry: dict = {"text": blocks_markdown(blocks), "blocks": blocks}
    if key == "profile_applicability":
        entry["items"] = [re.sub(r"^-\s*", "", b["text"]).strip() for b in blocks if b["type"] == "text"]
    if key == "references":
        items: list[str] = []
        for b in blocks:
            if b["type"] != "text":
                continue
            if re.match(r"^\d+\.\s", b["text"]) or not items:
                items.append(re.sub(r"^\d+\.\s*", "", b["text"]).strip())
            else:
                items[-1] = join_wrapped(items[-1] + " ", b["text"])
        entry["items"] = items
    if key in ("audit", "remediation"):
        code = [b for b in blocks if b["type"] == "code"]
        entry["scripts"] = [b["text"] for b in code if b["role"] == "script"]
        entry["commands"] = [b["text"] for b in code if b["role"] == "command"]
        for name, role in (("expected_outputs", "expected_output"), ("file_contents", "file_content"),
                           ("other_code", "other")):
            entry[name] = [{"label": b["label"], "text": b["text"]} for b in code if b["role"] == role]
    return entry


# First paragraph of an audit procedure (used when CIS left out the "Audit:" heading).
AUDIT_START_RE = re.compile(
    r"^(?:\d+\.\s+)?(?:(?:Run|Use|Execute|Perform)\s+the\s+following\b.*?\b(?:verify|check|determine|confirm|"
    r"ensure|review|audit|list|show)\b|(?:Verify|Check|Review|Inspect|Confirm|Determine)\b)", re.I)
REMEDIATION_START_RE = re.compile(
    r"^(?:\d+\.\s+)?(?:Change|Configure|Set|Run|Remove|Add|Edit|Install|Create|Disable|Enable|Update|"
    r"Modify|Replace|Delete|Restrict|Use|Uninstall|Lock|Mask|Stop)\b|^To\s", re.I)


def repair_fields(rec: dict, order: list[str]) -> list[str]:
    """Fix section headings CIS misprinted, so audit and remediation text end up
    under Audit and Remediation. Returns a note for every repair."""
    notes = []
    # 1. "Audit:" heading missing: the audit procedure is printed at the end of
    #    the section before "Remediation:" (e.g. RHEL 8 v4.0.0 2.1.18, 3.3.1.4).
    if not rec.get("audit") and rec.get("remediation") and "remediation" in order:
        idx = order.index("remediation")
        prev = order[idx - 1] if idx else None
        if prev in ("description", "rationale", "impact", "additional_information") and rec.get(prev):
            bl = rec[prev]["blocks"]
            for k in range(1, len(bl)):
                b = bl[k]
                if (b["type"] == "text" and AUDIT_START_RE.match(b["text"])
                        and any(x["type"] == "code" for x in bl[k:])):
                    rec[prev] = make_entry(prev, bl[:k])
                    rec["audit"] = make_entry("audit", bl[k:])
                    order.insert(idx, "audit")
                    notes.append(f"'Audit:' heading missing in the PDF: the audit procedure printed at the end "
                                 f"of {FIELD_TITLES[prev]} (page {b['page']}) was moved to Audit")
                    break
    # 2. "Remediation:" directly followed by "Default Value:" and then the
    #    remediation text (e.g. RHEL 9 STIG v1.0.0 1.120).
    rem = rec.get("remediation")
    if rem is not None and not rem["text"].strip() and rec.get("default_value") and "remediation" in order:
        idx = order.index("remediation")
        if idx + 1 < len(order) and order[idx + 1] == "default_value":
            dv = rec["default_value"]["blocks"]
            first = next((b for b in dv if b["type"] == "text"), None)
            if first and REMEDIATION_START_RE.match(first["text"]):
                rec["remediation"] = make_entry("remediation", dv)
                rec["default_value"] = None
                notes.append("'Remediation:' heading is followed directly by 'Default Value:' in the PDF: "
                             "the remediation text printed under Default Value was moved to Remediation")
    return notes


def parse_pdf(pdf_path: Path) -> dict:
    JOINED_FRAGMENTS.clear()
    HEADING_WORDS.clear()
    doc = pymupdf.open(pdf_path)
    ranges = find_ranges(doc)
    rec_start, rec_end = ranges["rec"]
    FURNITURE.clear()
    FURNITURE.update(detect_furniture(doc, range(rec_start, rec_end)))
    body_size = detect_body_size(doc, range(rec_start, rec_end))
    meta = parse_metadata(doc, pdf_path)

    lines: list[Line] = []
    image_uses: list[tuple[int, int, object]] = []
    for p in range(rec_start, rec_end):
        lines.extend(page_lines(doc[p], p, body_size))
        for im in doc[p].get_image_info(xrefs=True):
            image_uses.append((p + 1, im.get("xref", 0), pymupdf.Rect(im["bbox"])))
    # Bullet glyphs drawn as tiny pictures and a watermark/logo repeated on
    # most pages are decoration; any other picture may carry content.
    pages_of: dict[int, set] = defaultdict(set)
    for pg, x, _ in image_uses:
        pages_of[x].add(pg)
    npages = max(1, rec_end - rec_start)

    def decorative(x, r) -> bool:
        return (r.width < 24 and r.height < 24) or bool(x and len(pages_of[x]) >= 0.3 * npages)
    images = sorted({pg for pg, x, r in image_uses if not decorative(x, r)})
    decorative_images = sum(1 for _, x, r in image_uses if decorative(x, r))
    platform = "windows" if "windows" in f"{meta.get('title') or ''} {pdf_path.name}".lower() else "linux"

    lines, fixes = normalize_lines(lines)

    # Right margin of code boxes: where the longest code line's text ends.
    ends = [visible_end(l) for l in lines if l.kind == "code" and l.text.strip()]
    right_limit = max(ends) if ends else None

    roles = classify_headings(lines, body_size, known_section_titles(doc, ranges, body_size))

    sections: dict[str, Section] = {}
    recs: list[Rec] = []
    intro_lines: list[Line] = []
    stats = Counter()
    unknown_bold_headings = Counter()
    cur_sec: Section | None = None
    cur_rec: Rec | None = None
    cur_field: str | None = None

    for ln, role in zip(lines, roles):
        stats["lines_total"] += 1
        t = ln.text.strip()

        if role == "doc":
            stats["lines_doc_heading"] += 1
            continue
        if role == "sec":
            m = SECTION_ID_RE.match(t)
            sid = m.group(1)
            parent = sid.rsplit(".", 1)[0] if "." in sid else None
            cur_sec = Section(sid, m.group(2), sid.count(".") + 1, ln.page, parent)
            if sid in sections:
                stats["duplicate_section_ids"] += 1
            sections[sid] = cur_sec
            cur_rec, cur_field = None, None
            stats["lines_section_heading"] += 1
            continue
        if role == "sec_cont":
            cur_sec.title = f"{cur_sec.title} {t}".strip()
            stats["lines_section_heading"] += 1
            continue
        if role == "rec":
            m = REC_ID_RE.match(t) or SECTION_ID_RE.match(t)
            cur_rec = Rec(m.group(1), [m.group(2)], ln.page, cur_sec.id if cur_sec else None, last_page=ln.page)
            recs.append(cur_rec)
            cur_field = None
            stats["lines_rec_title"] += 1
            continue
        if role == "rec_cont":
            cur_rec.title_lines.append(t)
            stats["lines_rec_title"] += 1
            continue

        # Field heading inside a recommendation
        if cur_rec is not None:
            key = field_key(ln)
            if key:
                cur_field = key
                if key in cur_rec.fields:
                    stats["duplicate_field_headings"] += 1
                cur_rec.fields.setdefault(key, [])
                cur_rec.order.append(key)
                HEADING_WORDS.update(t.split())
                stats["lines_field_heading"] += 1
                continue
            if ln.all_bold() and t.endswith(":") and cur_field is None:
                unknown_bold_headings[t] += 1

        if cur_rec is not None:
            cur_rec.last_page = ln.page
            if cur_field is None:
                cur_rec.preamble.append(ln)
            else:
                cur_rec.fields[cur_field].append(ln)
            stats["lines_rec_body"] += 1
        elif cur_sec is not None:
            cur_sec.lines.append(ln)
            stats["lines_section_intro"] += 1
        else:
            intro_lines.append(ln)  # text before the first heading of the part
            stats["lines_part_intro"] += 1

    # ---- assemble output ------------------------------------------------ #
    def section_path(sid: str | None) -> list[dict]:
        path = []
        while sid:
            s = sections.get(sid)
            if s is None:
                break
            path.insert(0, {"id": s.id, "title": s.title})
            sid = s.parent
        return path

    out_sections = []
    for s in sections.values():
        blocks = build_blocks(s.lines, right_limit)
        out_sections.append({
            "id": s.id, "title": s.title, "level": s.level, "parent": s.parent,
            "page": s.page + 1, "text": blocks_markdown(blocks), "blocks": blocks,
        })

    out_recs = []
    warnings: list[str] = [f"Formatting repaired: {dict(fixes)}"] if fixes else []
    for r in recs:
        full_title = re.sub(r"\s+", " ", " ".join(r.title_lines)).strip()
        am = ASSESSMENT_RE.search(full_title)
        title = ASSESSMENT_RE.sub("", full_title).strip()
        rec: dict = {
            "id": r.id,
            "title": title,
            "assessment_status": status_name(am),
            "full_title": full_title,
            "section": section_path(r.section_id),
            "page_start": r.page + 1,
            "page_end": r.last_page + 1,
        }
        if (r.preamble and "profile_applicability" not in r.fields
                and all(re.match(r"^\W*Level\s+\d", l.text.strip()) for l in r.preamble if l.text.strip())):
            # bullets "Level 1 - Server" without their "Profile Applicability:" heading
            r.fields["profile_applicability"] = r.preamble
            r.order.insert(0, "profile_applicability")
            r.preamble = []
            warnings.append(f"{r.id}: 'Profile Applicability:' heading missing in the PDF; taken from the Level bullets")
        if r.preamble:
            pb = build_blocks(r.preamble, right_limit)
            rec["preamble"] = {"text": blocks_markdown(pb), "blocks": pb}
        for key in FIELD_ORDER:
            if key not in r.fields:
                rec[key] = None
                continue
            flines = r.fields[key]
            if key == "cis_controls":
                mappings, w = parse_controls_table(flines, body_size)
                warnings.extend(f"{r.id}: {x}" for x in w)
                raw = "\n".join(re.sub(r"\s+", " ", l.text).strip()
                                for l in sorted(flines, key=lambda l: (l.gy(), l.x0)) if l.text.strip())
                rec[key] = {"text": raw, "mappings": mappings}
                continue
            rec[key] = make_entry(key, build_blocks(flines, right_limit))
        for note in repair_fields(rec, r.order):
            rec.setdefault("repairs", []).append(note)
            warnings.append(f"{r.id}: {note}")
        for key in ("audit", "remediation"):
            for b in (rec.get(key) or {}).get("blocks", []):
                if b["type"] == "code":
                    fix = derive.correct_shell(b)
                    if fix:
                        b["corrected_text"], b["corrections"] = fix
            if rec.get(key) and any(b.get("corrected_text") for b in rec[key]["blocks"]):
                rec[key]["text"] = blocks_markdown(rec[key]["blocks"])
        profiles = rec["profile_applicability"]["items"] if rec["profile_applicability"] else []
        rec["levels"] = sorted({int(m.group(1)) for p in profiles for m in [re.search(r"Level\s+(\d)", p)] if m})
        rec["field_order"] = r.order
        rec["derived"] = derive.derive(rec, platform)
        out_recs.append(rec)

    # ---- metadata sections -------------------------------------------- #
    pd_lines = heading_slice(doc, ranges["profile_definitions"], (ranges["acknowledgements"] or ranges["profile_definitions"] or 0),
                             "Profile Definitions", {"Acknowledgements"}, body_size)
    tt_lines = heading_slice(doc, ranges["target"], (ranges["intended"] or ranges["target"] or 0),
                             "Target Technology Details", {"Intended Audience"}, body_size)
    meta["target_technology"] = blocks_markdown(build_blocks(tt_lines)) if tt_lines else None
    meta["profile_definitions"] = blocks_markdown(build_blocks(pd_lines)) if pd_lines else None
    intro_blocks = build_blocks(intro_lines, right_limit)
    meta["recommendations_intro"] = blocks_markdown(intro_blocks) or None
    meta["extractor"] = {"name": "cis_extractor", "version": __version__, "pymupdf": pymupdf.__version__}

    # ---- validation ----------------------------------------------------- #
    validation = validate(doc, ranges, body_size, out_recs, sections, stats, warnings, images,
                          unknown_bold_headings, decorative_images)
    cov = text_coverage(doc, ranges["rec"], out_recs,
                        out_sections + [{"id": "", "title": "", "blocks": intro_blocks}])
    validation["text_coverage"] = cov
    if cov["missing_words"]:
        validation["errors"].append(
            f"{cov['missing_words']} words on the recommendation pages are not in the output "
            f"(coverage {cov['coverage_percent']}%), see text_coverage.missing_sample")
        validation["status"] = "FAIL"
    return {"benchmark": meta, "sections": out_sections, "recommendations": out_recs,
            "validation": validation}


PLACEHOLDER_RE = re.compile(r"<[/A-Za-z][^<>\n]{0,80}>")

# Words the parser turns into structure instead of text (headings, table headers, marks).
STRUCTURAL_WORDS = {
    "Profile", "Applicability:", "Description:", "Rationale:", "Impact:", "Audit:", "Remediation:",
    "Default", "Value:", "References:", "CIS", "Controls:", "Controls", "Version", "Control",
    "IG", "1", "2", "3", "Additional", "Information:", "●", "•", "▪", "Recommendations",
    "MITRE", "ATT&CK", "Mappings:",
}


def text_coverage(doc, rec_range: tuple[int, int], recs: list[dict], sections: list[dict]) -> dict:
    """Independent completeness check: every word printed on the recommendation
    pages (read with PyMuPDF's word extractor, not the line parser) must occur in
    the extracted output at least as often as in the PDF."""
    src: Counter = Counter()
    for p in range(*rec_range):
        page = doc[p]
        height = page.rect.height
        by_line: dict = defaultdict(list)
        for w in page.get_text("words"):
            by_line[(w[5], w[6])].append(w)
        for ws in by_line.values():
            text = " ".join(w[4] for w in ws)
            if ws[0][1] > height * 0.85 and FOOTER_RE.match(text):
                continue
            y0, y1 = min(w[1] for w in ws), max(w[3] for w in ws)
            if FURNITURE and in_margin(y0, y1, height) and furniture_key(clean(text)) in FURNITURE:
                continue
            for w in ws:
                for tok in clean(w[4]).replace("\ufffd", " ").split():
                    src[tok] += 1

    parts: list[str] = []

    def add_blocks(blocks):
        for b in blocks:
            parts.append(b["text"])

    for s in sections:
        parts.append(f"{s['id']} {s['title']}")
        add_blocks(s["blocks"])
    for r in recs:
        parts.append(f"{r['id']} {r['full_title']}")
        if r.get("preamble"):
            add_blocks(r["preamble"]["blocks"])
        for f in FIELD_ORDER:
            val = r.get(f)
            if not val:
                continue
            if f == "cis_controls":
                parts.append(val.get("text", ""))
            else:
                add_blocks(val["blocks"])
    out = Counter("\n".join(parts).replace("\ufffd", " ").split()) + JOINED_FRAGMENTS + HEADING_WORDS
    total = sum(n for t, n in src.items() if t not in STRUCTURAL_WORDS)
    missing = {tok: n - out.get(tok, 0) for tok, n in src.items()
               if tok not in STRUCTURAL_WORDS and out.get(tok, 0) < n}
    lost = sum(missing.values())
    return {
        "pdf_words": total,
        "missing_words": lost,
        "coverage_percent": round(100.0 * (total - lost) / total, 4) if total else 100.0,
        "missing_sample": dict(sorted(missing.items(), key=lambda kv: -kv[1])[:50]),
    }


def shell_syntax_check(recs: list[dict]) -> dict | None:
    """Run `bash -n` on scripts and on '# command' blocks.
    passed: the block parses as printed. corrected: it does not (or it has
    typographic quotes) and the corrected copy next to it parses.
    failed_with_placeholders: CIS commands with <placeholders> (e.g.
    `chage --maxdays <N> <user>`) that cannot parse until filled in.
    failed: anything else, i.e. a CIS typo that could not be corrected."""
    if not derive.BASH:
        return None
    res = {"checked": 0, "passed": 0, "corrected": [], "failed_with_placeholders": [], "failed": []}
    for r in recs:
        for f in ("audit", "remediation"):
            if not r.get(f):
                continue
            for b in r[f]["blocks"]:
                if b["type"] != "code":
                    continue
                src = derive.shell_source(b)
                if src is None:
                    continue
                res["checked"] += 1
                item = {"id": r["id"], "field": f, "page": b["page"]}
                if b.get("corrected_text"):
                    res["corrected"].append({**item, "reasons": b["corrections"]})
                    continue
                err = derive.bash_error(src)
                if err is None:
                    res["passed"] += 1
                    continue
                item["error"] = err
                if derive.PLACEHOLDER_RE.search(src):
                    res["failed_with_placeholders"].append(item)
                else:
                    if derive.restore_separators(src) != src:
                        item["note"] = ("line breaks lost in the PDF (statements run together); "
                                        "not repairable automatically")
                    res["failed"].append(item)
    return res


def cosmetic_title(t: str) -> str:
    """Title with HTML entities decoded and doubled words collapsed."""
    t = html.unescape(t)
    t = re.sub(r"\b(\w+)(\s+\1\b)+", r"\1", t, flags=re.I)
    return norm_title(t)


def norm_title(t: str) -> str:
    t = re.sub(r"\((?:Automated|Manual|Scored|Not Scored)\)", "", t, flags=re.I)
    return re.sub(r"[^a-z0-9]+", "", t.lower())


def validate(doc, ranges, body_size, recs, sections, stats, warnings, images, unknown_bold,
             decorative_images: int = 0) -> dict:
    v: dict = {"status": "PASS", "errors": [], "warnings": list(warnings)}
    ids = [r["id"] for r in recs]
    dup = [i for i, c in Counter(ids).items() if c > 1]
    if dup:
        v["errors"].append(f"Duplicate recommendation ids: {dup}")

    # 1. Summary Table appendix (the PDF's own list of recommendations)
    summary_key = next((k for k in ranges["appendix"] if k.startswith("Appendix: Summary Table")), None)
    summary_ids: list[str] = []
    if summary_key:
        a, b = ranges["appendix"][summary_key]
        rows = parse_listing_appendix(doc, a, b, body_size)
        # Some checklists print section rows without bold: a row whose id is a
        # section heading and whose title carries no assessment status is a section.
        rows = [(i, t, is_sec or (i in sections and not re.search(
            r"\((?:Automated|Manual|Scored|Not Scored)\)", t, re.I))) for i, t, is_sec in rows]
        summary = [(i, t) for i, t, is_sec in rows if not is_sec]
        summary_sections = [(i, t) for i, t, is_sec in rows if is_sec]
        summary_ids = [i for i, _ in summary]
        st_title = dict(summary)
        by_id = {r["id"]: r for r in recs}
        body_by_title: dict[str, list[str]] = defaultdict(list)
        for r in recs:
            body_by_title[norm_title(r["full_title"])].append(r["id"])
        st_by_title: dict[str, list[str]] = defaultdict(list)
        for i, t in summary:
            st_by_title[norm_title(t)].append(i)
        # CIS sometimes numbers a recommendation differently in the body and in
        # the Summary Table: pair them by title.
        renumbered = []
        for i, t in summary:
            r = by_id.get(i)
            if r and norm_title(r["full_title"]) == norm_title(t):
                continue
            other = [j for j in body_by_title.get(norm_title(t), []) if j != i]
            if other:
                renumbered.append({"summary_table_id": i, "body_id": other[0], "title": t})
        paired_st = {x["summary_table_id"] for x in renumbered}
        paired_body = {x["body_id"] for x in renumbered}
        missing = [i for i in summary_ids if i not in ids and i not in paired_st]
        extra = [i for i in ids if i not in summary_ids and i not in paired_body]
        by_id_all = by_id
        if renumbered:
            v["warnings"].append(f"{len(renumbered)} recommendations are numbered differently in the body and in "
                                 f"the Summary Table (CIS numbering slip; body numbers used, pairs in "
                                 f"summary_table_renumbered)")
        v["summary_table_renumbered"] = renumbered
        if extra:
            # complete recommendations in the body that CIS left out of the Summary Table
            complete = [i for i in extra if all(by_id_all[i].get(f) for f in REQUIRED_FIELDS)]
            extra = [i for i in extra if i not in complete]
            if complete:
                v["warnings"].append(f"In the PDF body but missing from its Summary Table "
                                     f"(CIS omission; extracted in full): {complete}")
            v["body_only"] = complete
        only_st = []
        if missing:
            # A recommendation CIS left in the Summary Table but dropped from the
            # body has no title line anywhere in the Recommendations pages.
            a0, b0 = ranges["rec"]
            body_text = "\n".join(doc[p].get_text() for p in range(a0, b0))
            absent = [i for i in missing
                      if not re.search(rf"(?m)^\s*{re.escape(i)}\s+\S", body_text)
                      or (i in ids and norm_title(by_id[i]["full_title"]) != norm_title(st_title[i]))]
            really = [i for i in missing if i not in absent]
            only_st = [{"id": i, "title": st_title[i]} for i in absent]
            if really:
                v["errors"].append(f"In Summary Table but not extracted: {really}")
        # an id of the Summary Table reused in the body for another title
        for i in summary_ids:
            if (i in ids and i not in paired_st and norm_title(by_id[i]["full_title"]) != norm_title(st_title[i])
                    and st_by_title.get(norm_title(by_id[i]["full_title"])) and i not in [x["id"] for x in only_st]):
                only_st.append({"id": i, "title": st_title[i]})
        v["summary_table_only"] = only_st
        if only_st:
            v["warnings"].append(f"In the Summary Table but with no page in the PDF body (CIS omission, "
                                 f"nothing to extract; see summary_table_only): {[x['id'] for x in only_st]}")
        if extra:
            v["errors"].append(f"Extracted but not in Summary Table: {extra}")
        if [i for i in ids if i in summary_ids] != [i for i in summary_ids if i in ids]:
            v["warnings"].append("Recommendation order differs from Summary Table")
        mismatched, cosmetic = [], []
        renum_ids = paired_st | paired_body
        for i, t in summary:
            r = by_id.get(i)
            if not r or i in renum_ids or i in [x["id"] for x in only_st]:
                continue
            if norm_title(t) != norm_title(r["full_title"]):
                item = {"id": i, "summary_table": t, "extracted": r["full_title"]}
                if cosmetic_title(t) == cosmetic_title(r["full_title"]):
                    cosmetic.append(item)
                else:
                    mismatched.append(item)
        if mismatched:
            v["warnings"].append(f"{len(mismatched)} titles differ from the Summary Table (see title_mismatches)")
        v["title_mismatches"] = mismatched
        if cosmetic:
            # HTML entities (&amp;) or a doubled word printed in the Summary Table
            v["title_differences_cosmetic"] = cosmetic
        # assessment status from the Summary Table when the title has none
        status_by_id = {i: status_name(ASSESSMENT_RE.search(t)) for i, t in summary}
        filled = 0
        for r in recs:
            if r["assessment_status"] is None and status_by_id.get(r["id"]):
                r["assessment_status"] = status_by_id[r["id"]]
                filled += 1
        if filled:
            v["warnings"].append(f"assessment_status taken from Summary Table for {filled} recommendations")
        sec_missing = [i for i, _ in summary_sections if i not in sections]
        if sec_missing:
            v["warnings"].append(f"Sections in Summary Table not found as headings: {sec_missing}")
        v["summary_table_count"] = len(summary_ids)
    else:
        # Older PDFs have no Summary Table: check against the printed Table of
        # Contents and the bookmarks instead.
        a0 = ranges["rec"][0]
        toc_ids = set()
        for p in range(0, a0):
            page_text = doc[p].get_text().splitlines()
            if sum(1 for line in page_text if re.search(r"\.{5,}", line)) < 5:
                continue  # not a Table of Contents page
            for line in page_text:
                m = re.match(r"^\s*(\d+(?:\.\d+)+)\s+\S", line)
                if m:
                    toc_ids.add(m.group(1))
        for lvl, t, pg in ranges["toc"]:
            m = re.match(r"^\s*(\d+(?:\.\d+)+)\s+\S", t)
            if m:
                toc_ids.add(m.group(1))
        listed = toc_ids - set(sections)
        missing = sorted(listed - set(ids), key=lambda x: [int(n) for n in x.split(".")])
        if listed:
            body_text = "\n".join(doc[p].get_text() for p in range(*ranges["rec"]))
            absent = [i for i in missing if not re.search(rf"(?m)^\s*{re.escape(i)}\s+\S", body_text)]
            really = [i for i in missing if i not in absent]
            v["toc_crosscheck"] = {"listed_in_toc": len(listed), "missing": really, "not_in_body": absent}
            if really:
                v["errors"].append(f"In the Table of Contents but not extracted: {really}")
            if absent:
                v["warnings"].append(f"In the Table of Contents but with no page in the PDF body: {absent}")
            v["warnings"].append("No Summary Table in this PDF: completeness checked against its Table of Contents")
        else:
            v["warnings"].append("No Summary Table or Table of Contents entries: count of recommendations not cross-checked")

    no_status = [r["id"] for r in recs if r["assessment_status"] is None]
    if no_status:
        v["warnings"].append(f"{len(no_status)} recommendations have no Automated/Manual status in this PDF")

    # 2. Required fields
    # A required section that is absent: if its heading word appears nowhere in
    # the recommendation's text, the PDF itself has no such section (CIS
    # omission); if it does appear, the parser missed a heading.
    missing_fields, absent_in_pdf = {}, {}
    for r in recs:
        miss = [f for f in REQUIRED_FIELDS if not r.get(f)]
        if not miss:
            continue
        rec_text = "\n".join(
            (r[f].get("text", "") if isinstance(r.get(f), dict) else "")
            for f in FIELD_ORDER + ["preamble"])
        for f in miss:
            name = FIELD_TITLES[f]
            if re.search(rf"\b{re.escape(name)}\s*:", rec_text):
                missing_fields.setdefault(r["id"], []).append(f)
            else:
                absent_in_pdf.setdefault(r["id"], []).append(f)
    if missing_fields:
        v["errors"].append(f"{len(missing_fields)} recommendations miss required sections (see missing_fields)")
    if absent_in_pdf:
        v["warnings"].append(f"Sections the PDF itself does not have (CIS omission): {absent_in_pdf}")
    v["missing_fields"] = missing_fields
    v["sections_absent_in_pdf"] = absent_in_pdf
    empty = {r["id"]: [f for f in FIELD_ORDER if isinstance(r.get(f), dict) and "text" in r[f] and not r[f]["text"].strip()]
             for r in recs}
    v["empty_fields"] = {k: x for k, x in empty.items() if x}
    pre = [r["id"] for r in recs if r.get("preamble")]
    if pre:
        v["warnings"].append(f"Text before the first section heading in: {pre}")

    # 3. CIS Controls cross-check against the IG appendices
    ig_check = {}
    recs_by_id = {r["id"]: r for r in recs}
    for key, (a, b) in ranges["appendix"].items():
        m = re.match(r"Appendix: CIS Controls (v\d+) (IG ([123]) Mapped|Unmapped) Recommendations", key)
        if not m:
            continue
        listed = {i for i, _, is_sec in parse_listing_appendix(doc, a, b, body_size) if not is_sec}
        ver = m.group(1)
        if m.group(3):
            ig = f"ig{m.group(3)}"
            have = {r["id"] for r in recs if r["cis_controls"] and any(
                c["version"] == ver and c[ig] for c in r["cis_controls"]["mappings"])}
        else:
            # CIS uses two meanings of "Unmapped": no IG mark for this version
            # (e.g. "0.0 Explicitly Not Mapped"), or no mapping row at all.
            rows_of = {r["id"]: [c for c in (r["cis_controls"] or {}).get("mappings", []) if c["version"] == ver]
                       for r in recs}
            no_ig = {i for i, cs in rows_of.items() if not any(c["ig1"] or c["ig2"] or c["ig3"] for c in cs)}
            no_rows = {i for i, cs in rows_of.items() if not cs}
            with_section_no_ig = {i for i in no_ig if recs_by_id[i]["cis_controls"]}
            rows_no_ig = {i for i in no_ig if rows_of[i]}
            have = min((no_ig, no_rows, with_section_no_ig, rows_no_ig), key=lambda s: len(s ^ listed))
        diff_a = sorted(listed - have)
        diff_b = sorted(have - listed)
        ig_check[key] = {"listed": len(listed), "extracted": len(have),
                         "only_in_appendix": diff_a, "only_in_extraction": diff_b}
        if diff_a or diff_b:
            # If every disagreeing recommendation has IG marks parsed for this
            # version, the table and the appendix of the PDF disagree with each
            # other; a recommendation without any mark may be a parsing miss.
            def has_marks(i):
                return any(c["version"] == ver and (c["ig1"] or c["ig2"] or c["ig3"])
                           for c in (recs_by_id[i]["cis_controls"] or {}).get("mappings", []))
            if m.group(3) and all(i in recs_by_id and has_marks(i) for i in diff_a + diff_b):
                v["warnings"].append(f"'{key}' disagrees with the IG marks in the recommendation tables "
                                     f"(PDF inconsistency; tables used): {diff_a + diff_b}")
            else:
                v["errors"].append(f"CIS Controls mapping differs from '{key}'")
    v["cis_controls_crosscheck"] = ig_check
    no_ver = [r["id"] for r in recs if r["cis_controls"] and any(c["version"] is None for c in r["cis_controls"]["mappings"])]
    any_ver = any(c["version"] for r in recs if r["cis_controls"] for c in r["cis_controls"]["mappings"])
    if no_ver and any_ver:
        v["errors"].append(f"CIS Controls rows without a version: {no_ver}")
    elif no_ver:
        v["warnings"].append("This PDF does not state the CIS Controls version of its mappings; version is null")
    # A CIS Control always has the same title and IG set, wherever it is used.
    seen: dict[tuple, dict] = defaultdict(lambda: defaultdict(list))
    for r in recs:
        for c in (r["cis_controls"] or {}).get("mappings", []):
            sig = (c["title"], c["ig1"], c["ig2"], c["ig3"])
            seen[(c["version"], c["control_id"])][sig].append(r["id"])
    inconsistent = {f"{k[0]} {k[1]}": {f"{s[0]} IG={'123'[0] if s[1] else ''}{'2' if s[2] else ''}{'3' if s[3] else ''}": ids
                                       for s, ids in sigs.items()}
                    for k, sigs in seen.items() if len(sigs) > 1}
    no_marks = {}
    for k, sigs in list(seen.items()):
        titles = {sig[0] for sig in sigs}
        marked = [sig for sig in sigs if any(sig[1:])]
        if len(sigs) > 1 and len(titles) == 1 and len(marked) == 1:
            key = f"{k[0]} {k[1]}"
            no_marks[key] = [i for sig, ids in sigs.items() if not any(sig[1:]) for i in ids]
            inconsistent.pop(key, None)
    if no_marks:
        v["warnings"].append(f"IG marks missing in the PDF for some uses of a control (CIS omission): {no_marks}")
    if inconsistent:
        v["errors"].append(f"CIS Controls parsed differently in different recommendations: {list(inconsistent)}")
    v["cis_controls_inconsistent"] = inconsistent
    v["cis_controls_distinct"] = len(seen)

    # 4. Nothing dropped
    v["line_accounting"] = dict(stats)
    if stats.get("lines_unassigned"):
        v["errors"].append(f"{stats['lines_unassigned']} lines in the Recommendations part were not assigned")
    if images:
        v["warnings"].append(f"Images on pages {images}: their content is not text and is not extracted")
    if decorative_images:
        v["decorative_images_ignored"] = decorative_images  # bullet glyphs, watermark, logos
    if unknown_bold:
        v["warnings"].append(f"Unrecognised bold headings: {dict(unknown_bold)}")

    # 5. Code sanity: typographic quotes/dashes left in shell code (not corrected)
    odd = []
    for r in recs:
        for f in ("audit", "remediation"):
            if r.get(f):
                for b in r[f]["blocks"]:
                    if b["type"] != "code" or b.get("role") not in ("script", "command") or b.get("corrected_text"):
                        continue
                    code = b["text"].split("\n") if b["role"] == "script" else \
                        [x for x in b["text"].split("\n") if derive.PROMPT_RE.match(x)]
                    if any(derive.TYPO_CHARS_RE.search(x) for x in code):
                        odd.append(f"{r['id']}:{f}")
    if odd:
        v["warnings"].append(f"Shell code with typographic quotes/dashes not corrected: {sorted(set(odd))}")

    # 6. Shell syntax check of every audit/remediation script and command
    shell = shell_syntax_check(recs)
    if shell is not None:
        v["shell_syntax"] = shell
        if shell["failed"]:
            v["warnings"].append(
                f"{len(shell['failed'])} shell blocks fail `bash -n` as printed in the PDF and could not be "
                f"corrected: {sorted({f['id'] for f in shell['failed']})} (see shell_syntax.failed)")
        if shell["corrected"]:
            v["info"] = v.get("info", []) + [
                f"{len(shell['corrected'])} CIS scripts/commands do not run as printed (typos, typographic quotes, "
                f"lost line breaks); a corrected copy is stored next to each (corrected_text, corrections)"]

    v["counts"] = {
        "recommendations": len(recs),
        "sections": len(sections),
        "automated": sum(1 for r in recs if r["assessment_status"] == "Automated"),
        "manual": sum(1 for r in recs if r["assessment_status"] == "Manual"),
        "level1": sum(1 for r in recs if 1 in r["levels"] and 2 not in r["levels"]),
        "level2": sum(1 for r in recs if 2 in r["levels"]),
        **{f"with_{f}": sum(1 for r in recs if r.get(f)) for f in FIELD_ORDER},
        "code_blocks": Counter(b["role"] for r in recs for f in ("audit", "remediation") if r.get(f)
                               for b in r[f]["blocks"] if b["type"] == "code"),
        "derived": dict(sorted(Counter(k for r in recs for k in (r.get("derived") or {})).items())),
        "repaired": sum(1 for r in recs if r.get("repairs")),
    }
    if v["errors"]:
        v["status"] = "FAIL"
    elif v["warnings"]:
        v["status"] = "PASS_WITH_WARNINGS"
    return v


# --------------------------------------------------------------------------- #
# Writers
# --------------------------------------------------------------------------- #
MD_SPLIT_BYTES = 400_000  # keep chapter files small enough for GitHub to render


def slim_blocks(blocks: list[dict]) -> list[dict]:
    """One copy of every text: text blocks keep their Markdown form."""
    out = []
    for b in blocks:
        if b["type"] == "text":
            out.append({"type": "text", "text": b["markdown"], "page": b["page"]})
        else:
            out.append(b)
    return out


def to_output_json(data: dict) -> dict:
    """The JSON written to disk: every field as ordered blocks (text blocks in
    Markdown; code blocks with their role and label), no duplicated text."""
    def slim_field(val):
        if not isinstance(val, dict) or "blocks" not in val:
            return val
        out = {"blocks": slim_blocks(val["blocks"])}
        if "items" in val:
            out["items"] = val["items"]
        return out

    recs = []
    for r in data["recommendations"]:
        r2 = {}
        for k, v in r.items():
            r2[k] = slim_field(v) if k in FIELD_ORDER or k == "preamble" else v
        cc = r2.get("cis_controls")
        if cc and cc.get("mappings"):
            # rows parsed: the raw cell text would only repeat them
            r2["cis_controls"] = {"mappings": cc["mappings"]}
        recs.append(r2)
    sections = [{**{k: v for k, v in s.items() if k not in ("text", "blocks")},
                 "blocks": slim_blocks(s["blocks"])} for s in data["sections"]]
    return {
        "format": {
            "name": "cis-benchmark-extract", "version": 3,
            "notes": ("Each field is a list of blocks in PDF order. Text blocks are Markdown. "
                      "Code blocks have 'role' (script | command | expected_output | file_content | other) "
                      "and 'label' (the sentence before the block, e.g. 'Verify the output includes:'). "
                      "'text' is always the PDF text; a code block that does not run as printed also has "
                      "'corrected_text' and 'corrections' (why). 'derived' holds facts read from the "
                      "recommendation by pattern matching (packages, services, sysctl, registry, GPO path, "
                      "STIG ids, ...) to help write automation; the blocks remain the authority. "
                      "'repairs' lists misprinted headings that were fixed."),
        },
        "benchmark": data["benchmark"],
        "sections": sections,
        "recommendations": recs,
    }


def dump_json_lines(obj: dict) -> str:
    """Valid JSON with one section / recommendation per line: compact, and a
    git diff shows exactly which recommendations changed."""
    def c(x):
        return json.dumps(x, ensure_ascii=False, separators=(",", ":"))
    parts = []
    for k, v in obj.items():
        if isinstance(v, list):
            body = ",\n".join(c(x) for x in v)
            parts.append(f"{c(k)}:[\n{body}\n]")
        else:
            parts.append(f"{c(k)}:{c(v)}")
    return "{\n" + ",\n".join(parts) + "\n}\n"


def anchor(rec_id: str) -> str:
    return "rec-" + rec_id.replace(".", "-")


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:60]


def rec_markdown(r: dict) -> list[str]:
    status = f" ({r['assessment_status']})" if r["assessment_status"] else ""
    out = [f'<a id="{anchor(r["id"])}"></a>', "", f"### {r['id']} {r['title']}{status}", "",
           f"*PDF pages {r['page_start']}-{r['page_end']}*", ""]
    for note in r.get("repairs", []):
        out += [f"> **Repaired:** {note}", ""]
    summ = derive.summary(r.get("derived") or {})
    if summ:
        out += [f"> **Derived for automation** (not CIS text): {summ.replace('|', chr(92) + '|')}", ""]
    if r.get("preamble"):
        out += [r["preamble"]["text"], ""]
    for key in FIELD_ORDER:
        val = r.get(key)
        if not val:
            continue
        out += [f"#### {FIELD_TITLES[key]}", ""]
        if key == "cis_controls":
            if val["mappings"]:
                out += ["| Version | Control | IG1 | IG2 | IG3 |", "|---|---|---|---|---|"]
                for c in val["mappings"]:
                    desc = f"<br>{c['description']}" if c["description"] else ""
                    cell = f"{c['control_id']} {c['title']}{desc}".replace("|", "\\|")
                    out.append(f"| {c['version'] or ''} | {cell} | {'●' if c['ig1'] else ''} | "
                               f"{'●' if c['ig2'] else ''} | {'●' if c['ig3'] else ''} |")
                out.append("")
            else:
                out += ["```", val["text"], "```", ""]
        else:
            out += [val["text"], ""]
    return out


def write_markdown(data: dict, out_dir: Path) -> list[str]:
    """README.md (index of all recommendations) + chapters/*.md (full text)."""
    meta = data["benchmark"]
    v = data["validation"]
    secs = {s["id"]: s for s in data["sections"]}
    recs_by_sec = defaultdict(list)
    for r in data["recommendations"]:
        recs_by_sec[r["section"][-1]["id"] if r["section"] else None].append(r)

    def key(sid: str):
        return [int(x) for x in sid.split(".")]

    # body per top-level chapter (split per level-2 section when too large)
    groups: dict[str, list[str]] = defaultdict(list)
    for sid in sorted(secs, key=key):
        s = secs[sid]
        top = sid.split(".")[0]
        groups[top] += [f"## {s['id']} {s['title']}", ""]
        if s["text"].strip():
            groups[top] += [s["text"], ""]
        for r in recs_by_sec.get(sid, []):
            groups[top] += rec_markdown(r)
    orphans = recs_by_sec.get(None, [])
    if orphans:
        groups["0"] = ["## Recommendations without a section heading", ""]
        for r in orphans:
            groups["0"] += rec_markdown(r)

    chapters_dir = out_dir / "chapters"
    chapters_dir.mkdir(parents=True, exist_ok=True)
    for old in chapters_dir.glob("*.md"):
        old.unlink()
    file_of: dict[str, str] = {}
    files: list[tuple[str, str]] = []
    for top in sorted(groups, key=lambda t: int(t)):
        text = "\n".join(groups[top])
        title = secs[top]["title"] if top in secs else "other"
        parts = [text]
        if len(text.encode()) > MD_SPLIT_BYTES:
            # split at level-2 sections, and inside those at recommendations
            pieces = []
            for p in re.split(r"(?m)^(?=## \d+\.\d+ )", text):
                if len(p.encode()) > MD_SPLIT_BYTES:
                    pieces += re.split(r'(?m)^(?=<a id="rec-)', p)
                else:
                    pieces.append(p)
            merged, cur = [], ""
            for p in pieces:
                if not p.strip():
                    continue
                if cur and len((cur + p).encode()) > MD_SPLIT_BYTES:
                    merged.append(cur)
                    cur = ""
                cur += p
            merged.append(cur)
            parts = merged
        for n, part in enumerate(parts, 1):
            name = f"{int(top):02d}-{slug(title)}" + (f"-part{n}" if len(parts) > 1 else "") + ".md"
            header = f"# {meta['title']}\n\n[Back to index](../README.md)\n\n"
            (chapters_dir / name).write_text(header + part, encoding="utf-8")
            files.append((name, f"{top} {title}" + (f" (part {n})" if len(parts) > 1 else "")))
            for rid in re.findall(r'<a id="rec-([\d-]+)"></a>', part):
                file_of[rid.replace("-", ".")] = name

    c = v["counts"]
    cov = v["text_coverage"]
    lines = [f"# {meta['title']}", "",
             f"Source PDF: `{meta['source_file']}`" + (f" · released {meta['release_date']}" if meta.get("release_date") else ""), "",
             "| | |", "|---|---|",
             f"| Recommendations | {c['recommendations']} |",
             f"| Automated / Manual | {c['automated']} / {c['manual']} |" if c["automated"] or c["manual"] else
             "| Assessment status | not stated in this PDF |",
             f"| Level 1 / Level 2 | {c['level1']} / {c['level2']} |",
             f"| Word coverage | {cov['pdf_words'] - cov['missing_words']:,} / {cov['pdf_words']:,} words of the PDF |",
             f"| Validation | **{v['status']}** ({len(v['errors'])} errors, {len(v['warnings'])} warnings; see `validation.json`) |",
             f"| CIS code that does not run as printed | {len((v.get('shell_syntax') or {}).get('corrected', []))} blocks, corrected copy added next to each |",
             f"| Misprinted headings repaired | {c.get('repaired', 0)} recommendations |",
             (f"| In the Summary Table, missing from the PDF body | {', '.join(x['id'] for x in v.get('summary_table_only', []))} |"
              if v.get("summary_table_only") else "| In the Summary Table, missing from the PDF body | none |"),
             "", "Machine-readable: `benchmark.json` (all fields, code blocks with roles) · `index.csv`", "",
             "## Chapters", ""]
    lines += [f"- [{label}](chapters/{name})" for name, label in files]
    if meta.get("target_technology"):
        lines += ["", "## Target technology", "", meta["target_technology"]]
    if meta.get("profile_definitions"):
        lines += ["", "## Profile definitions", "", meta["profile_definitions"]]
    lines += ["", "## Recommendations", "", "| ID | Title | Status | Profile |", "|---|---|---|---|"]
    for r in data["recommendations"]:
        prof = ", ".join((r.get("profile_applicability") or {}).get("items", [])).replace("|", "\\|")
        link = f"chapters/{file_of.get(r['id'], '')}#{anchor(r['id'])}"
        lines.append(f"| [{r['id']}]({link}) | {r['title'].replace('|', '\\|')} | {r['assessment_status'] or ''} | {prof} |")
    (out_dir / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return [name for name, _ in files]


def write_csv(data: dict, path: Path) -> None:
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "title", "assessment_status", "profiles", "section", "page_start", "page_end",
                    "has_impact", "audit_scripts", "audit_commands", "audit_expected_outputs",
                    "remediation_scripts", "remediation_commands", "cis_v8", "cis_v7",
                    "corrected_code_blocks", "repairs", "derived"])
        for r in data["recommendations"]:
            a, m = r.get("audit") or {}, r.get("remediation") or {}
            cc = (r.get("cis_controls") or {}).get("mappings", [])
            w.writerow([
                r["id"], r["title"], r["assessment_status"] or "",
                "; ".join((r.get("profile_applicability") or {}).get("items", [])),
                " > ".join(f"{s['id']} {s['title']}" for s in r["section"]),
                r["page_start"], r["page_end"], bool(r.get("impact")),
                len(a.get("scripts", [])), len(a.get("commands", [])), len(a.get("expected_outputs", [])),
                len(m.get("scripts", [])), len(m.get("commands", [])),
                "; ".join(c["control_id"] for c in cc if c["version"] == "v8"),
                "; ".join(c["control_id"] for c in cc if c["version"] == "v7"),
                sum(1 for f in ("audit", "remediation") for b in (r.get(f) or {}).get("blocks", [])
                    if b.get("corrected_text")),
                len(r.get("repairs", [])),
                derive.summary(r.get("derived") or {}),
            ])


def folder_name(name: str) -> str:
    return re.sub(r"_+", "_", re.sub(r"\s+", "_", name.strip())).strip("_") or "benchmark"


def os_folder(name: str) -> str:
    return re.sub(r"\s+", "-", name.strip()) or "Other"


def run(job: tuple[str, str, str]) -> dict:
    pdf, out_root, os_name = Path(job[0]), Path(job[1]), job[2]
    try:
        data = parse_pdf(pdf)
    except Exception as exc:  # report and keep going with the other PDFs
        return {"pdf": pdf.name, "os": os_name, "status": "ERROR", "error": f"{type(exc).__name__}: {exc}"}
    out_dir = out_root / os_folder(os_name) / folder_name(pdf.stem)
    out_dir.mkdir(parents=True, exist_ok=True)
    v = data["validation"]
    (out_dir / "benchmark.json").write_text(dump_json_lines(to_output_json(data)), encoding="utf-8")
    (out_dir / "validation.json").write_text(
        json.dumps(v, indent=1, ensure_ascii=False, default=dict), encoding="utf-8")
    for stale in ("benchmark.md",):
        (out_dir / stale).unlink(missing_ok=True)
    write_markdown(data, out_dir)
    write_csv(data, out_dir / "index.csv")
    return {"pdf": pdf.name, "os": os_name, "out": str(out_dir), "status": v["status"],
            "recommendations": v["counts"]["recommendations"],
            "summary_table": v.get("summary_table_count"),
            "errors": len(v["errors"]), "warnings": len(v["warnings"])}


def write_summary(out_root: Path) -> None:
    """extracted/README.md: one line per extracted benchmark."""
    rows = []
    for vf in sorted(out_root.glob("*/*/validation.json")):
        bj = vf.parent / "benchmark.json"
        if not bj.exists():
            continue
        with bj.open(encoding="utf-8") as fh:
            meta = json.load(fh)["benchmark"]
        v = json.loads(vf.read_text(encoding="utf-8"))
        cov = v.get("text_coverage", {})
        rows.append((vf.parent.parent.name, meta, v, cov, vf.parent.relative_to(out_root)))
    lines = ["# Extracted CIS Benchmarks", "",
             "Generated by `tools/cis_extractor/extract_cis.py` from the official CIS Benchmark PDFs. "
             "Each folder has `README.md` (index + chapters), `benchmark.json`, `index.csv` and `validation.json`.", "",
             "Cross-benchmark index: [crossref.json](crossref.json) (each recommendation title and the "
             "benchmarks/ids that contain it).", "",
             "| OS | Benchmark | Released | Recommendations | Word coverage | Corrected code | Repaired | Validation |",
             "|---|---|---|---|---|---|---|---|"]
    for os_name, meta, v, cov, rel in rows:
        words = f"{cov.get('coverage_percent', '?')}%"
        corrected = len((v.get("shell_syntax") or {}).get("corrected", []))
        lines.append(f"| {os_name.replace('-', ' ')} | [{meta['title']}]({rel.as_posix()}/README.md) | "
                     f"{meta.get('release_date') or ''} | {v['counts']['recommendations']} | {words} | "
                     f"{corrected or ''} | {v['counts'].get('repaired') or ''} | "
                     f"{v['status']} ({len(v['errors'])} errors, {len(v['warnings'])} warnings) |")
    (out_root / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def crossref_key(title: str) -> str:
    t = re.sub(r"^\((?:L\d|NG|BL|SA)\)\s*", "", title)
    return cosmetic_title(t)


def write_crossref(out_root: Path) -> None:
    """extracted/crossref.json: every recommendation title and the benchmarks
    (with ids) that contain it, so one Ansible task can serve several OS
    versions and a recommendation missing from one PDF can be read in another.
    Also adds `same_title_in` to the gaps listed in each validation.json."""
    index: dict[str, dict] = {}
    titles: dict[str, dict[str, str]] = {}
    for bj in sorted(out_root.glob("*/*/benchmark.json")):
        rel = bj.parent.relative_to(out_root).as_posix()
        with bj.open(encoding="utf-8") as fh:
            data = json.load(fh)
        titles[rel] = {}
        for r in data["recommendations"]:
            k = crossref_key(r["title"])
            titles[rel][r["id"]] = r["title"]
            e = index.setdefault(k, {"title": r["title"], "in": []})
            e["in"].append([rel, r["id"], r.get("assessment_status")])
    items = sorted(index.values(), key=lambda e: e["title"].lower())
    body = ",\n".join(json.dumps(e, ensure_ascii=False, separators=(",", ":")) for e in items)
    (out_root / "crossref.json").write_text(
        '{"format":"title -> [benchmark folder, recommendation id, assessment status]",\n"titles":[\n'
        + body + "\n]}\n", encoding="utf-8")

    def elsewhere(rel: str, title: str) -> list:
        e = index.get(crossref_key(title))
        if not e:
            return []
        os_name = rel.split("/")[0]
        hits = [x[:2] for x in e["in"] if x[0] != rel]
        hits.sort(key=lambda x: (x[0].split("/")[0] != os_name, x[0]), reverse=False)
        return hits[:8]

    for vf in sorted(out_root.glob("*/*/validation.json")):
        rel = vf.parent.relative_to(out_root).as_posix()
        v = json.loads(vf.read_text(encoding="utf-8"))
        changed = False
        for item in v.get("summary_table_only", []):
            item["same_title_in"] = elsewhere(rel, re.sub(r"\s*\((?:Automated|Manual|Scored|Not Scored)\)\s*$", "",
                                                         item["title"]))
            changed = True
        for item in (v.get("shell_syntax") or {}).get("failed", []):
            t = titles.get(rel, {}).get(item["id"])
            if t:
                item["same_title_in"] = elsewhere(rel, t)
                changed = True
        if changed:
            vf.write_text(json.dumps(v, indent=1, ensure_ascii=False, default=dict), encoding="utf-8")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("inputs", nargs="+", type=Path,
                    help="CIS Benchmark PDF files, or folders searched recursively for PDFs")
    ap.add_argument("-o", "--output", type=Path, default=Path("extracted"), help="output folder (default: extracted)")
    ap.add_argument("-j", "--jobs", type=int, default=1, help="PDFs to process in parallel (default: 1)")
    ap.add_argument("--version", action="version", version=__version__)
    args = ap.parse_args(argv)

    jobs: list[tuple[str, str, str]] = []
    out_abs = args.output.resolve()
    for p in args.inputs:
        if p.is_dir():
            for pdf in sorted(p.rglob("*.pdf")):
                if out_abs in pdf.resolve().parents:
                    continue
                jobs.append((str(pdf), str(args.output), pdf.parent.name))
        else:
            jobs.append((str(p), str(args.output), p.resolve().parent.name))
    if not jobs:
        ap.error("no PDF files found")

    if args.jobs > 1:
        from multiprocessing import Pool
        with Pool(args.jobs) as pool:
            results = pool.map(run, jobs, chunksize=1)
    else:
        results = [run(j) for j in jobs]

    worst = 0
    for res in results:
        if res["status"] == "ERROR":
            print(f"[ERROR] {res['pdf']}: {res['error']}", file=sys.stderr)
            worst = 2
            continue
        print(f"[{res['status']}] {res['pdf']}: {res['recommendations']} recommendations "
              f"(Summary Table: {res['summary_table']}), {res['errors']} errors, "
              f"{res['warnings']} warnings -> {res['out']}")
        if res["status"] == "FAIL":
            worst = max(worst, 1)
    write_crossref(args.output)
    write_summary(args.output)
    return worst


if __name__ == "__main__":
    sys.exit(main())
