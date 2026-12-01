#!/usr/bin/env python3
"""
CIS Benchmark PDF extractor.

Reads an official CIS Benchmark PDF and extracts every recommendation with all
of its sections (Profile Applicability, Description, Rationale, Impact, Audit,
Remediation, Default Value, References, CIS Controls, Additional Information,
...) into structured JSON, a readable Markdown file and a CSV index. Audit and
Remediation keep their commands, scripts and expected-output blocks
("Verify the output includes:", "Example output:", ...) as separate blocks so
they can be turned into Ansible tasks.

The parser works from the fonts and positions in the PDF (PyMuPDF), not from
plain text, so code blocks keep their exact text and indentation.

Every run also cross-checks the result against the PDF's own appendices
(Summary Table, CIS Controls IG mapping lists) and writes validation.json, so a
missing or merged recommendation is reported instead of silently lost.

Usage:
    python extract_cis.py PDF [PDF ...] [-o OUTPUT_DIR]
    python extract_cis.py "Amazon Linux/" -o extracted/      # every PDF in a folder
"""
from __future__ import annotations

import argparse
import csv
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

__version__ = "1.0.0"

# --------------------------------------------------------------------------- #
# Patterns
# --------------------------------------------------------------------------- #
MONO_FONT_RE = re.compile(r"courier|consolas|mono|menlo|lucida ?console|inconsolata", re.I)
REC_ID_RE = re.compile(r"^(\d+(?:\.\d+)+)\s+(.*?)\s*$")
SECTION_ID_RE = re.compile(r"^(\d+(?:\.\d+)*)\s+(.*?)\s*$")
ASSESSMENT_RE = re.compile(r"\s*\((Automated|Manual)\)\s*$", re.I)
FOOTER_RE = re.compile(r"^\s*Page\s+\d+\s*$")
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


def clean(text: str) -> str:
    return text.replace(" ", " ").replace("​", "")


def detect_body_size(doc, pages) -> float:
    sizes = Counter()
    for p in pages:
        for b in doc[p].get_text("dict")["blocks"]:
            for ln in b.get("lines", []):
                for s in ln["spans"]:
                    if s["text"].strip() and not MONO_FONT_RE.search(s["font"]):
                        sizes[round(s["size"])] += len(s["text"])
    return float(sizes.most_common(1)[0][0]) if sizes else 12.0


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
                Span(clean(s["text"]), s["font"], float(s["size"]), int(s["flags"]))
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
            if not prev["text"].endswith((" ", "\t")):
                note_join(prev["text"], t)
                prev["text"] += t.lstrip()
                prev["x1"] = l.x1
                joined += 1
                continue
            if (right_limit and not t.startswith((" ", "\t")) and abs(l.x0 - base) < cw
                    and not PROMPT_START_RE.match(t)):
                first_word = t.split()[0]
                if prev["x1"] + cw * len(first_word) > right_limit + 0.5 * cw:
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


def classify_code(text: str, label: str | None, context: str = "", previous_role: str | None = None) -> str:
    """Role of a code block: script | command | expected_output | file_content | other.
    `label` is the paragraph right before the block, `context` the one before that."""
    lines = [l for l in text.splitlines() if l.strip()]
    first = lines[0].lstrip() if lines else ""
    lab = label or ""
    if first.startswith("#!"):
        return "script"
    if previous_role and ALTERNATIVE_RE.match(lab):
        return previous_role  # "- OR -" between two alternatives of the same kind
    if OUTPUT_LABEL_RE.search(lab):
        return "expected_output"
    if lines and all(re.match(r"^\s*[#$]\s+\S", l) for l in lines):
        return "command"
    if COMMAND_LABEL_RE.search(lab):
        return "command"
    if FILE_LABEL_RE.search(lab):
        return "file_content"
    if lines and re.match(r"^\s*[#$]\s+\S", lines[0]):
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
            while fence in b["text"]:
                fence += "`"
            out.append(f"{fence}\n{b['text']}\n{fence}")
        else:
            out.append(b["markdown"])
    return "\n\n".join(out)


# --------------------------------------------------------------------------- #
# CIS Controls table
# --------------------------------------------------------------------------- #
def parse_controls_table(lines: list[Line], body_size: float) -> tuple[list[dict], list[str]]:
    """Parse the 'CIS Controls:' table of one recommendation."""
    warnings: list[str] = []
    header = [l for l in lines if l.all_bold()]
    data = [l for l in lines if not l.all_bold()]

    # IG column centres, per page (the table can continue on the next page).
    ig_centres: dict[int, list[float]] = {}
    for l in header:
        t = re.sub(r"\s+", " ", l.text.strip())
        if re.fullmatch(r"IG 1 IG 2 IG 3", t):
            w = l.x1 - l.x0
            ig_centres[l.page] = [l.x0 + w / 6, l.x0 + w / 2, l.x0 + 5 * w / 6]
        elif re.fullmatch(r"IG [123]", t):
            ig_centres.setdefault(l.page, [0.0, 0.0, 0.0])
            ig_centres[l.page][int(t[-1]) - 1] = (l.x0 + l.x1) / 2
    any_centres = next(iter(ig_centres.values()), None)
    if any_centres is None or 0.0 in any_centres:
        any_centres = None

    versions = [l for l in data if VERSION_RE.match(l.text.strip())]
    marks = [l for l in data if l.text.strip() and set(l.text.strip()) <= set("●•✓✔")]
    content = [l for l in data if l not in versions and l not in marks and l.text.strip()]

    # Control rows: a body-size line starting "N.N Title" opens a row.
    rows: list[dict] = []
    for l in sorted(content, key=Line.gy):
        t = l.text.strip()
        m = CONTROL_ROW_RE.match(t)
        if m and l.size >= body_size - 0.5:
            rows.append({"id": m.group(1), "title": [m.group(2)], "desc": [], "lines": [l]})
        elif rows:
            (rows[-1]["title"] if l.size >= body_size - 0.5 and not rows[-1]["desc"] else rows[-1]["desc"]).append(t)
            rows[-1]["lines"].append(l)
        else:
            warnings.append(f"CIS Controls text outside any row: {t!r}")

    # Version labels are vertically centred in (possibly merged) cells:
    # split rows into consecutive groups, one per label, best fitting the centres.
    vlabels = sorted(versions, key=Line.gy)
    for r in rows:
        r["top"] = min(l.gy() for l in r["lines"])
        r["bottom"] = max(l.page * 10000.0 + l.y1 for l in r["lines"])
    assign: list[str | None] = [None] * len(rows)
    if vlabels and rows:
        if len(vlabels) == 1:
            assign = [vlabels[0].text.strip()] * len(rows)
        else:
            best = None
            n, k = len(rows), len(vlabels)

            def splits(start, remaining):
                if remaining == 1:
                    yield [(start, n)]
                    return
                for end in range(start + 1, n - remaining + 2):
                    for rest in splits(end, remaining - 1):
                        yield [(start, end)] + rest

            if n >= k:
                for parts in splits(0, k):
                    cost = 0.0
                    for (a, b), lab in zip(parts, vlabels):
                        centre = (rows[a]["top"] + rows[b - 1]["bottom"]) / 2
                        cost += abs(centre - (lab.gy() + lab.height / 2))
                    if best is None or cost < best[0]:
                        best = (cost, parts)
                for (a, b), lab in zip(best[1], vlabels):
                    for i in range(a, b):
                        assign[i] = lab.text.strip()
            else:
                for i, r in enumerate(rows):
                    lab = min(vlabels, key=lambda v: abs(v.gy() - r["top"]))
                    assign[i] = lab.text.strip()
    elif rows:
        warnings.append("CIS Controls table has no version labels")

    result = []
    for r, ver in zip(rows, assign):
        result.append({
            "version": ver,
            "control_id": r["id"],
            "title": " ".join(r["title"]).strip(),
            "description": " ".join(r["desc"]).strip(),
            "ig1": False, "ig2": False, "ig3": False,
        })

    for m in marks:
        centres = ig_centres.get(m.page) or any_centres
        if not centres:
            warnings.append("IG mark found but IG column headers not located")
            continue
        cx = (m.x0 + m.x1) / 2
        col = min(range(3), key=lambda i: abs(centres[i] - cx))
        my = m.gy() + m.height / 2
        cand = [i for i, r in enumerate(rows) if r["top"] - 12 <= my <= r["bottom"] + 12]
        if not cand:
            cand = list(range(len(rows)))
        if not cand:
            warnings.append("IG mark without a control row")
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


def toc_page(toc, predicate) -> int | None:
    for lvl, title, page, *_ in toc:
        if predicate(title.strip()):
            return page - 1
    return None


def find_ranges(doc) -> dict:
    toc = doc.get_toc(simple=True)
    ranges = {"toc": toc}
    rec_start = toc_page(toc, lambda t: t == "Recommendations")
    appx = [(t.strip(), p - 1) for lvl, t, p, *_ in toc if lvl == 1 and t.strip().startswith("Appendix")]
    rec_end = appx[0][1] if appx else None
    if rec_start is None or rec_end is None:
        # Fallback: scan for the big headings.
        for i in range(len(doc)):
            for b in doc[i].get_text("dict")["blocks"]:
                for ln in b.get("lines", []):
                    t = "".join(s["text"] for s in ln["spans"]).strip()
                    big = any(s["size"] >= 20 for s in ln["spans"])
                    if big and t == "Recommendations" and rec_start is None:
                        rec_start = i
                    if big and t.startswith("Appendix") and rec_start is not None and rec_end is None and i > rec_start:
                        rec_end = i
                        appx.append((t, i))
    if rec_start is None:
        raise ValueError("Could not find the 'Recommendations' part of the PDF")
    ranges["rec"] = (rec_start, rec_end if rec_end is not None else len(doc))
    # Appendix ranges: each runs until the next level-1 TOC entry.
    lvl1 = sorted([(p - 1, t.strip()) for lvl, t, p, *_ in toc if lvl == 1])
    ranges["appendix"] = {}
    for i, (p, t) in enumerate(lvl1):
        if t.startswith("Appendix"):
            nxt = lvl1[i + 1][0] if i + 1 < len(lvl1) else len(doc)
            ranges["appendix"][t] = (p, max(nxt, p + 1))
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
    title = (doc.metadata or {}).get("title") or " ".join(title_parts)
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
    """Rows (id, title, is_section) of the Summary Table / IG appendix tables."""
    rows = []
    for p in range(start, end):
        lines = page_lines(doc[p], p, body_size)
        ids = [l for l in lines if ID_ONLY_RE.match(l.text) and l.x0 < 160]
        ids_set = set(id(l) for l in ids)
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


def parse_pdf(pdf_path: Path) -> dict:
    JOINED_FRAGMENTS.clear()
    doc = pymupdf.open(pdf_path)
    ranges = find_ranges(doc)
    rec_start, rec_end = ranges["rec"]
    body_size = detect_body_size(doc, range(rec_start, rec_end))
    meta = parse_metadata(doc, pdf_path)

    lines: list[Line] = []
    images: list[int] = []
    for p in range(rec_start, rec_end):
        lines.extend(page_lines(doc[p], p, body_size))
        if doc[p].get_images():
            images.append(p + 1)

    # Right margin of code boxes: where the longest code line's text ends.
    ends = [visible_end(l) for l in lines if l.kind == "code" and l.text.strip()]
    right_limit = max(ends) if ends else None

    sections: dict[str, Section] = {}
    recs: list[Rec] = []
    stats = Counter()
    unknown_bold_headings = Counter()
    cur_sec: Section | None = None
    cur_rec: Rec | None = None
    cur_field: str | None = None
    in_title = False
    last_heading_line: Line | None = None

    for ln in lines:
        stats["lines_total"] += 1
        t = ln.text.strip()
        size = ln.size
        is_big = size >= body_size + 0.5

        # Part heading ("Recommendations")
        if is_big and size >= body_size + 8 and ln.all_bold():
            stats["lines_doc_heading"] += 1
            continue

        # Recommendation title (italic, large, numbered)
        if ln.kind == "text" and size >= body_size + 3 and ln.all_italic():
            m = REC_ID_RE.match(t)
            if m and not in_title:
                cur_rec = Rec(m.group(1), [m.group(2)], ln.page, cur_sec.id if cur_sec else None, last_page=ln.page)
                recs.append(cur_rec)
                cur_field, in_title = None, True
                stats["lines_rec_title"] += 1
                continue
            if in_title and cur_rec is not None:
                cur_rec.title_lines.append(t)
                stats["lines_rec_title"] += 1
                continue

        # Numbered section heading (bold, larger than body)
        if ln.kind == "text" and is_big and ln.all_bold():
            m = SECTION_ID_RE.match(t)
            if m:
                sid = m.group(1)
                parent = sid.rsplit(".", 1)[0] if "." in sid else None
                cur_sec = Section(sid, m.group(2), sid.count(".") + 1, ln.page, parent)
                sections[sid] = cur_sec
                cur_rec, cur_field, in_title = None, None, False
                last_heading_line = ln
                stats["lines_section_heading"] += 1
                continue
            if (last_heading_line is not None and cur_rec is None and cur_sec is not None
                    and not cur_sec.lines and ln.page == last_heading_line.page
                    and ln.y0 - last_heading_line.y1 < 6 and abs(ln.size - last_heading_line.size) < 0.5):
                cur_sec.title += " " + t  # wrapped section title
                last_heading_line = ln
                stats["lines_section_heading"] += 1
                continue

        # Field heading inside a recommendation
        if cur_rec is not None and ln.kind == "text" and ln.all_bold():
            key = FIELD_HEADINGS.get(re.sub(r"[\s:®]+$", "", re.sub(r"\s+", " ", t)).lower().replace("®", ""))
            if key:
                cur_field, in_title = key, False
                if key in cur_rec.fields:
                    stats["duplicate_field_headings"] += 1
                cur_rec.fields.setdefault(key, [])
                cur_rec.order.append(key)
                stats["lines_field_heading"] += 1
                continue
            if t.endswith(":") and abs(ln.x0 - 72) < 3 and cur_field is None:
                unknown_bold_headings[t] += 1

        in_title = False if ln.kind == "code" or not (size >= body_size + 3) else in_title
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
            stats["lines_unassigned"] += 1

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
    warnings: list[str] = []
    for r in recs:
        full_title = re.sub(r"\s+", " ", " ".join(r.title_lines)).strip()
        am = ASSESSMENT_RE.search(full_title)
        title = ASSESSMENT_RE.sub("", full_title).strip()
        rec: dict = {
            "id": r.id,
            "title": title,
            "assessment_status": am.group(1).capitalize() if am else None,
            "full_title": full_title,
            "section": section_path(r.section_id),
            "page_start": r.page + 1,
            "page_end": r.last_page + 1,
        }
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
                rec[key] = {"mappings": mappings}
                continue
            blocks = build_blocks(flines, right_limit)
            entry: dict = {"text": blocks_markdown(blocks), "blocks": blocks}
            if key == "profile_applicability":
                entry["items"] = [re.sub(r"^-\s*", "", b["text"]).strip() for b in blocks if b["type"] == "text"]
            if key == "references":
                items = []
                for b in blocks:
                    if b["type"] != "text":
                        continue
                    if re.match(r"^\d+\.\s", b["text"]) or not items:
                        items.append(re.sub(r"^\d+\.\s*", "", b["text"]).strip())
                    else:
                        items[-1] = join_wrapped(items[-1] + " ", b["text"])
                entry["items"] = items
            if key in ("audit", "remediation"):
                entry["scripts"] = [b["text"] for b in blocks if b["type"] == "code" and b["role"] == "script"]
                entry["commands"] = [b["text"] for b in blocks if b["type"] == "code" and b["role"] == "command"]
                entry["expected_outputs"] = [
                    {"label": b["label"], "text": b["text"]}
                    for b in blocks if b["type"] == "code" and b["role"] == "expected_output"
                ]
                entry["file_contents"] = [
                    {"label": b["label"], "text": b["text"]}
                    for b in blocks if b["type"] == "code" and b["role"] == "file_content"
                ]
                entry["other_code"] = [
                    {"label": b["label"], "text": b["text"]}
                    for b in blocks if b["type"] == "code" and b["role"] == "other"
                ]
            rec[key] = entry
        profiles = rec["profile_applicability"]["items"] if rec["profile_applicability"] else []
        rec["levels"] = sorted({int(m.group(1)) for p in profiles for m in [re.search(r"Level\s+(\d)", p)] if m})
        rec["field_order"] = r.order
        out_recs.append(rec)

    # ---- metadata sections -------------------------------------------- #
    pd_lines = heading_slice(doc, ranges["profile_definitions"], (ranges["acknowledgements"] or ranges["profile_definitions"] or 0),
                             "Profile Definitions", {"Acknowledgements"}, body_size)
    tt_lines = heading_slice(doc, ranges["target"], (ranges["intended"] or ranges["target"] or 0),
                             "Target Technology Details", {"Intended Audience"}, body_size)
    meta["target_technology"] = blocks_markdown(build_blocks(tt_lines)) if tt_lines else None
    meta["profile_definitions"] = blocks_markdown(build_blocks(pd_lines)) if pd_lines else None
    meta["extractor"] = {"name": "cis_extractor", "version": __version__, "pymupdf": pymupdf.__version__}

    # ---- validation ----------------------------------------------------- #
    validation = validate(doc, ranges, body_size, out_recs, sections, stats, warnings, images,
                          unknown_bold_headings)
    cov = text_coverage(doc, ranges["rec"], out_recs, out_sections)
    validation["text_coverage"] = cov
    if cov["missing_words"]:
        validation["errors"].append(
            f"{cov['missing_words']} words on the recommendation pages are not in the output "
            f"(coverage {cov['coverage_percent']}%), see text_coverage.missing_sample")
        validation["status"] = "FAIL"
    return {"benchmark": meta, "sections": out_sections, "recommendations": out_recs,
            "validation": validation}


PLACEHOLDER_RE = re.compile(r"<[A-Za-z][A-Za-z0-9_ ./:-]*>")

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
            for w in ws:
                src[clean(w[4])] += 1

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
                for c in val["mappings"]:
                    parts.append(f"{c['version']} {c['control_id']} {c['title']} {c['description']}")
            else:
                add_blocks(val["blocks"])
    out = Counter("\n".join(parts).split()) + JOINED_FRAGMENTS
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
    """Run `bash -n` on scripts and on '# command' blocks. CIS commands that
    contain <placeholders> (e.g. `chage --maxdays <N> <user>`) cannot parse and
    are listed separately; any other failure points at an extraction problem
    or a typo in the benchmark itself."""
    bash = shutil.which("bash")
    if not bash:
        return None
    res = {"checked": 0, "passed": 0, "failed_with_placeholders": [], "failed": []}
    for r in recs:
        for f in ("audit", "remediation"):
            if not r.get(f):
                continue
            for b in r[f]["blocks"]:
                if b["type"] != "code":
                    continue
                lines = [x for x in b["text"].splitlines() if x.strip()]
                if b["role"] == "script":
                    src = b["text"]
                elif lines and all(re.match(r"^\s*[#$]\s+\S", x) for x in lines):
                    src = "\n".join(re.sub(r"^\s*[#$]\s", "", x) for x in b["text"].splitlines())
                else:
                    continue
                res["checked"] += 1
                p = subprocess.run([bash, "-n"], input=src, capture_output=True, text=True)
                if p.returncode == 0:
                    res["passed"] += 1
                    continue
                item = {"id": r["id"], "field": f, "page": b["page"],
                        "error": (p.stderr.strip().splitlines() or [""])[0]}
                (res["failed_with_placeholders"] if PLACEHOLDER_RE.search(src) else res["failed"]).append(item)
    return res


def norm_title(t: str) -> str:
    t = ASSESSMENT_RE.sub("", t)
    return re.sub(r"[^a-z0-9]+", "", t.lower())


def validate(doc, ranges, body_size, recs, sections, stats, warnings, images, unknown_bold) -> dict:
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
        summary = [(i, t) for i, t, is_sec in rows if not is_sec]
        summary_sections = [(i, t) for i, t, is_sec in rows if is_sec]
        summary_ids = [i for i, _ in summary]
        missing = [i for i in summary_ids if i not in ids]
        extra = [i for i in ids if i not in summary_ids]
        if missing:
            v["errors"].append(f"In Summary Table but not extracted: {missing}")
        if extra:
            v["errors"].append(f"Extracted but not in Summary Table: {extra}")
        if [i for i in ids if i in summary_ids] != [i for i in summary_ids if i in ids]:
            v["warnings"].append("Recommendation order differs from Summary Table")
        by_id = {r["id"]: r for r in recs}
        mismatched = []
        for i, t in summary:
            r = by_id.get(i)
            if r and norm_title(t) != norm_title(r["full_title"]):
                mismatched.append({"id": i, "summary_table": t, "extracted": r["full_title"]})
        if mismatched:
            v["warnings"].append(f"{len(mismatched)} titles differ from the Summary Table (see title_mismatches)")
        v["title_mismatches"] = mismatched
        # assessment status from the Summary Table when the title has none
        status_by_id = {i: (ASSESSMENT_RE.search(t).group(1).capitalize() if ASSESSMENT_RE.search(t) else None)
                        for i, t in summary}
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
        v["warnings"].append("No Summary Table appendix found: completeness check against it skipped")

    no_status = [r["id"] for r in recs if r["assessment_status"] is None]
    if no_status:
        v["warnings"].append(f"{len(no_status)} recommendations have no Automated/Manual status in this PDF")

    # 2. Required fields
    missing_fields = {}
    for r in recs:
        miss = [f for f in REQUIRED_FIELDS if not r.get(f)]
        if miss:
            missing_fields[r["id"]] = miss
    if missing_fields:
        v["errors"].append(f"{len(missing_fields)} recommendations miss required sections (see missing_fields)")
    v["missing_fields"] = missing_fields
    empty = {r["id"]: [f for f in FIELD_ORDER if isinstance(r.get(f), dict) and "text" in r[f] and not r[f]["text"].strip()]
             for r in recs}
    v["empty_fields"] = {k: x for k, x in empty.items() if x}
    pre = [r["id"] for r in recs if r.get("preamble")]
    if pre:
        v["warnings"].append(f"Text before the first section heading in: {pre}")

    # 3. CIS Controls cross-check against the IG appendices
    ig_check = {}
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
            have = {r["id"] for r in recs if r["cis_controls"] and not any(
                c["version"] == ver and (c["ig1"] or c["ig2"] or c["ig3"]) for c in r["cis_controls"]["mappings"])}
        diff_a = sorted(listed - have)
        diff_b = sorted(have - listed)
        ig_check[key] = {"listed": len(listed), "extracted": len(have),
                         "only_in_appendix": diff_a, "only_in_extraction": diff_b}
        if diff_a or diff_b:
            v["errors"].append(f"CIS Controls mapping differs from '{key}'")
    v["cis_controls_crosscheck"] = ig_check
    no_ver = [r["id"] for r in recs if r["cis_controls"] and any(c["version"] is None for c in r["cis_controls"]["mappings"])]
    if no_ver:
        v["errors"].append(f"CIS Controls rows without a version: {no_ver}")
    # A CIS Control always has the same title and IG set, wherever it is used.
    seen: dict[tuple, dict] = defaultdict(lambda: defaultdict(list))
    for r in recs:
        for c in (r["cis_controls"] or {}).get("mappings", []):
            sig = (c["title"], c["ig1"], c["ig2"], c["ig3"])
            seen[(c["version"], c["control_id"])][sig].append(r["id"])
    inconsistent = {f"{k[0]} {k[1]}": {f"{s[0]} IG={'123'[0] if s[1] else ''}{'2' if s[2] else ''}{'3' if s[3] else ''}": ids
                                       for s, ids in sigs.items()}
                    for k, sigs in seen.items() if len(sigs) > 1}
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
    if unknown_bold:
        v["warnings"].append(f"Unrecognised bold headings: {dict(unknown_bold)}")

    # 5. Code sanity: curly quotes / odd characters that would break shell commands
    odd = []
    for r in recs:
        for f in ("audit", "remediation"):
            if r.get(f):
                for b in r[f]["blocks"]:
                    if b["type"] == "code" and re.search(r"[‘’“”–—]", b["text"]):
                        odd.append(f"{r['id']}:{f}")
    if odd:
        v["warnings"].append(f"Code blocks containing typographic quotes/dashes: {sorted(set(odd))}")

    # 6. Shell syntax check of every audit/remediation script and command
    shell = shell_syntax_check(recs)
    if shell is not None:
        v["shell_syntax"] = shell
        if shell["failed"]:
            v["warnings"].append(
                f"{len(shell['failed'])} shell blocks fail `bash -n` (no <placeholder> in them): "
                f"{sorted({f['id'] for f in shell['failed']})} - check these against the PDF")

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
    }
    if v["errors"]:
        v["status"] = "FAIL"
    elif v["warnings"]:
        v["status"] = "PASS_WITH_WARNINGS"
    return v


# --------------------------------------------------------------------------- #
# Writers
# --------------------------------------------------------------------------- #
def write_markdown(data: dict, path: Path) -> None:
    meta = data["benchmark"]
    out = [f"# {meta['title']}", ""]
    if meta.get("release_date"):
        out += [f"Release date: {meta['release_date']}  ", f"Source: `{meta['source_file']}`", ""]
    secs = {s["id"]: s for s in data["sections"]}
    recs_by_sec = defaultdict(list)
    for r in data["recommendations"]:
        recs_by_sec[r["section"][-1]["id"] if r["section"] else None].append(r)

    def sort_key(sid: str):
        return [int(x) for x in sid.split(".")]

    for sid in sorted(secs, key=sort_key):
        s = secs[sid]
        out += [f"## {s['id']} {s['title']}", ""]
        if s["text"].strip():
            out += [s["text"], ""]
        for r in recs_by_sec.get(sid, []):
            status = f" ({r['assessment_status']})" if r["assessment_status"] else ""
            out += [f"### {r['id']} {r['title']}{status}", ""]
            out += [f"*PDF pages {r['page_start']}-{r['page_end']}*", ""]
            for key in FIELD_ORDER:
                val = r.get(key)
                if not val:
                    continue
                out += [f"#### {FIELD_TITLES[key]}", ""]
                if key == "cis_controls":
                    out += ["| Version | Control | IG1 | IG2 | IG3 |", "|---|---|---|---|---|"]
                    for c in val["mappings"]:
                        desc = f"<br>{c['description']}" if c["description"] else ""
                        out.append(f"| {c['version']} | {c['control_id']} {c['title']}{desc} | "
                                   f"{'●' if c['ig1'] else ''} | {'●' if c['ig2'] else ''} | {'●' if c['ig3'] else ''} |")
                    out.append("")
                else:
                    out += [val["text"], ""]
    path.write_text("\n".join(out), encoding="utf-8")


def write_csv(data: dict, path: Path) -> None:
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "title", "assessment_status", "profiles", "section", "page_start", "page_end",
                     "has_impact", "audit_scripts", "audit_commands", "audit_expected_outputs",
                     "remediation_scripts", "remediation_commands", "cis_v8", "cis_v7"])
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
            ])


def run(pdf: Path, out_root: Path) -> dict:
    data = parse_pdf(pdf)
    out_dir = out_root / pdf.stem
    out_dir.mkdir(parents=True, exist_ok=True)
    validation = data["validation"]
    (out_dir / "benchmark.json").write_text(
        json.dumps({k: data[k] for k in ("benchmark", "sections", "recommendations")}, indent=2, ensure_ascii=False),
        encoding="utf-8")
    (out_dir / "validation.json").write_text(json.dumps(validation, indent=2, ensure_ascii=False, default=dict),
                                             encoding="utf-8")
    write_markdown(data, out_dir / "benchmark.md")
    write_csv(data, out_dir / "index.csv")
    return {"pdf": pdf.name, "out": str(out_dir), "status": validation["status"],
            "recommendations": validation["counts"]["recommendations"],
            "summary_table": validation.get("summary_table_count"),
            "errors": len(validation["errors"]), "warnings": len(validation["warnings"])}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("inputs", nargs="+", type=Path, help="CIS Benchmark PDF files or folders of PDFs")
    ap.add_argument("-o", "--output", type=Path, default=Path("extracted"), help="output folder (default: extracted)")
    ap.add_argument("--version", action="version", version=__version__)
    args = ap.parse_args(argv)

    pdfs: list[Path] = []
    for p in args.inputs:
        pdfs.extend(sorted(p.glob("*.pdf")) if p.is_dir() else [p])
    if not pdfs:
        ap.error("no PDF files found")

    worst = 0
    for pdf in pdfs:
        try:
            res = run(pdf, args.output)
        except Exception as exc:  # keep going with the other PDFs
            print(f"[ERROR] {pdf.name}: {exc}", file=sys.stderr)
            worst = 2
            continue
        print(f"[{res['status']}] {res['pdf']}: {res['recommendations']} recommendations "
              f"(Summary Table: {res['summary_table']}), {res['errors']} errors, "
              f"{res['warnings']} warnings -> {res['out']}")
        if res["status"] == "FAIL":
            worst = max(worst, 1)
    return worst


if __name__ == "__main__":
    sys.exit(main())
