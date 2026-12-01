"""
Helpers for turning an extracted CIS recommendation into Ansible input.

1. Shell corrections: some scripts and commands printed in the CIS PDFs do not
   run (a missing `fi`, an unclosed quote, typographic quotes inserted by the
   word processor, statements whose line breaks were lost). The extractor keeps
   the text exactly as printed and adds a corrected copy next to it, with the
   reason, only when the corrected copy passes `bash -n`.

2. Derived facts: the settings a recommendation is about (packages, services,
   sysctl keys, kernel modules, file modes, mount options, audit rules, sshd
   options, Windows registry values and Group Policy paths, STIG ids, ...),
   read from its title, scripts, commands and expected output by pattern
   matching. They are an index for writing Ansible tasks; the blocks they come
   from stay the authority.
"""
from __future__ import annotations

import functools
import re
import shutil
import subprocess

BASH = shutil.which("bash")

# --------------------------------------------------------------------------- #
# Shell syntax check and corrections
# --------------------------------------------------------------------------- #
PLACEHOLDER_RE = re.compile(r"<[/A-Za-z][^<>\n]{0,80}>")
PROMPT_RE = re.compile(r"^\s*[#$]\s+\S")


def shell_source(block: dict, text: str | None = None) -> str | None:
    """The shell code of a script/command block (prompts removed), or None."""
    text = block["text"] if text is None else text
    if block.get("role") == "script":
        return text
    if block.get("role") != "command":
        return None
    lines = [x for x in text.splitlines() if x.strip()]
    if not lines or not all(PROMPT_RE.match(x) for x in lines):
        return None  # a command followed by its output: not checkable as a whole
    return "\n".join(re.sub(r"^\s*[#$]\s", "", x) for x in text.splitlines())


@functools.lru_cache(maxsize=4096)
def bash_error(src: str) -> str | None:
    if not BASH:
        return None
    p = subprocess.run([BASH, "-n"], input=src, capture_output=True, text=True)
    if p.returncode == 0:
        return None
    return (p.stderr.strip().splitlines() or ["syntax error"])[0]


TYPO_CHARS_RE = re.compile("[‘’“”–]")


def fix_typography(line: str) -> str:
    """Word-processor characters in shell code: curly quotes -> ASCII quotes,
    an en dash used as an option dash -> '-' (or '--' when it stands alone
    outside a string, as in `grep -P – 'pattern'`)."""
    line = line.replace("“", '"').replace("”", '"').replace("‘", "'").replace("’", "'")
    out, in_dq, in_sq = [], False, False
    i = 0
    while i < len(line):
        ch = line[i]
        if ch == '"' and not in_sq and (i == 0 or line[i - 1] != "\\"):
            in_dq = not in_dq
        elif ch == "'" and not in_dq:
            in_sq = not in_sq
        if ch == "–":
            nxt = line[i + 1] if i + 1 < len(line) else ""
            prv = line[i - 1] if i else " "
            if nxt.isalnum():
                out.append("-")              # –o, –h, –sh
            elif prv == " " and nxt in (" ", "") and not in_dq and not in_sq:
                out.append("--")             # grep -P – 'pattern'  (end of options)
            else:
                out.append("-")              # " – module:" inside a string
        else:
            out.append(ch)
        i += 1
    return "".join(out)


OPENERS = re.compile(r"^\s*(if|while|until|for|case)\b")


def add_missing_fi(src: str) -> str:
    """`done` reached while an `if` opened inside the loop is still open: the
    `fi` is missing. Insert it, indented like its `if`."""
    lines = src.split("\n")
    stack: list[tuple[str, str]] = []
    out = []
    for ln in lines:
        code = re.sub(r"(['\"]).*?\1", "", ln.split(" #")[0])
        m = OPENERS.match(code)
        if m and not re.search(r"\b(fi|done|esac)\s*;?\s*$", code):
            stack.append((m.group(1), re.match(r"^\s*", ln).group(0)))
        closer = re.match(r"^\s*(fi|done|esac)\b", code)
        if closer:
            want = {"fi": ("if",), "done": ("while", "until", "for"), "esac": ("case",)}[closer.group(1)]
            while stack and stack[-1][0] not in want and closer.group(1) == "done" and stack[-1][0] == "if":
                out.append(stack.pop()[1] + "fi")
            if stack and stack[-1][0] in want:
                stack.pop()
        out.append(ln)
    return "\n".join(out)


KEYWORDS = r"(?:then|do|done|fi|else|elif)"


def restore_separators(src: str) -> str:
    """Old PDFs whose line breaks were lost print `... fi done` or
    `if [ $x != "y" ]    then` on one line: put back the `;` a shell needs
    before a keyword that follows a command on the same line."""
    # a test `[ ... ` whose `]` went to the next line, and `\ ` continuations
    # whose line break was lost
    raw = src.split("\n")
    merged: list[str] = []
    for ln in raw:
        if merged and re.match(r"^\s*\]", ln) and merged[-1].count("[") > merged[-1].count("]"):
            merged[-1] = merged[-1].rstrip() + " " + ln.lstrip()
        else:
            merged.append(ln)
    out = []
    for ln in merged:
        if ln.lstrip().startswith("#"):
            out.append(ln)
            continue
        ln = re.sub(r"\|\\\s+(?=\S)", "| ", ln)
        # a new statement started on the same line after a complete command
        ln = re.sub(r"(?<=[^\s;&|(])(\s+)(?=(?:if|while|for|until)\s+[\[(\w$`\"])", r";\1", ln) \
            if not re.match(r"^\s*(?:if|while|for|until|elif)\b", ln) or re.search(r"\b(?:then|do)\b.*\b(?:if|while|for)\b", ln) else ln
        ln = re.sub(r"\b(break|continue|shift)(\s+)(?=[a-z])", r"\1;\2", ln)
        ln = re.sub(r"(&&\s*break)(\s+)(?=\w)", r"\1;\2", ln)
        parts = re.split(r"(\"(?:[^\"\\]|\\.)*\"|'[^']*'|`[^`]*`)", ln)  # keep strings intact
        for k in range(0, len(parts), 2):
            seg = parts[k]
            # a keyword after a command word (not after ; & | or another keyword)
            seg = re.sub(rf"(?<=[^\s;&|(])(\s+)(?={KEYWORDS}\b)", r";\1", seg)
            seg = re.sub(rf"(?<=[\"'`\]])(\s+)(?={KEYWORDS}\b)", r";\1", seg) if k else seg
            parts[k] = seg
        ln = "".join(parts)
        # keyword at the start of a segment directly after a closing quote
        ln = re.sub(rf"([\"'`\]])(\s+)({KEYWORDS})\b", r"\1;\2\3", ln)
        # `fi done`, `fi fi`: separate consecutive closing keywords
        ln = re.sub(r"\b(fi|done)(\s+)(?=(?:fi|done)\b)", r"\1;\2", ln)
        # `then;` / `do;` / `else;` created above are invalid
        ln = re.sub(r"\b(then|do|else);", r"\1", ln)
        ln = re.sub(r";(\s*);", r";\1", ln)
        out.append(ln)
    return "\n".join(out)


def target_file(script: str) -> str | None:
    m = re.search(r">>?\s*(/[\w./-]+)", script)
    return m.group(1) if m else None


# (pattern, replacement, reason). Typos found in the CIS PDFs themselves.
KNOWN_TYPOS: list[tuple[re.Pattern, object, str]] = [
    (re.compile(r"('\^\\h\*\\\[Journal\\\])(\s+/)"), r"\1'\2",
     "closing quote of the grep pattern is missing in the PDF"),
    (re.compile(r"('[^'\n`]*)`(\s+/)"), r"\1'\2",
     "a backtick closes a single-quoted pattern in the PDF; replaced by a quote"),
    (re.compile(r"\buser's username\b"), "<username>",
     "the PDF writes the argument as prose (\"user's username\"); shown as a <username> placeholder"),
]


def correct_shell(block: dict) -> tuple[str, list[str]] | None:
    """Return (corrected_text, reasons) for a script/command block that does not
    pass `bash -n` or carries typographic characters, when the correction
    passes `bash -n` (placeholders like <user> aside). None otherwise."""
    if block.get("role") not in ("script", "command"):
        return None
    text = block["text"]
    src = shell_source(block, text)
    typo = bool(TYPO_CHARS_RE.search(text))
    if src is None and not typo:
        return None
    err = bash_error(src) if src is not None else None
    if err is None and not typo:
        return None

    reasons: list[str] = []
    new = text
    if typo:
        if block["role"] == "script":
            new = "\n".join(fix_typography(x) for x in new.split("\n"))
        else:  # only the command lines, not output lines printed in the same box
            new = "\n".join(fix_typography(x) if PROMPT_RE.match(x) else x for x in new.split("\n"))
        if new != text:
            reasons.append("typographic quotes/dashes from the word processor replaced by ASCII")
    for pat, rep, why in KNOWN_TYPOS:
        nxt = pat.sub(rep, new)
        if nxt != new:
            new = nxt
            reasons.append(why)
    if block["role"] == "script":
        if re.search(r"'\s*,\s*then\b", new):
            tf = target_file(new)
            if tf:
                new = re.sub(r"(-P\s+--\s+'[^'\n]*')\s*,\s*then\b", rf"\1 {tf}; then", new)
                new = new.replace("grep -P -- '", "grep -Pq -- '", 1) if f"' {tf}; then" in new else new
                reasons.append(f"`grep` has no file argument and a comma instead of `;` in the PDF; "
                               f"checks {tf}, the file the script writes")
        s2 = shell_source(block, new)
        e2 = bash_error(s2) if s2 is not None else None
        if e2 and "`done'" in e2:
            nxt = add_missing_fi(new)
            if nxt != new and bash_error(nxt) is None:
                new = nxt
                reasons.append("`fi` missing before `done` in the PDF")
        s2 = shell_source(block, new)
        e2 = bash_error(s2) if s2 is not None else None
        if e2:
            nxt = restore_separators(new)
            if nxt != new and bash_error(nxt) is None:
                new = nxt
                reasons.append("line breaks lost in the PDF; `;` restored before shell keywords")
    if new == text:
        return None
    s2 = shell_source(block, new)
    e2 = bash_error(s2) if s2 is not None else None
    if e2 and not PLACEHOLDER_RE.search(s2 or ""):
        return None
    return new, reasons


# --------------------------------------------------------------------------- #
# Derived facts
# --------------------------------------------------------------------------- #
def blocks(rec: dict, fields=("audit", "remediation")):
    for f in fields:
        val = rec.get(f)
        if isinstance(val, dict):
            for i, b in enumerate(val.get("blocks", [])):
                yield f, i, b


def code_of(b: dict) -> str:
    return b.get("corrected_text") or b["text"]


def exec_lines(b: dict) -> list[str]:
    """Shell lines of a command/script block (prompts removed, `\\` joined)."""
    text = code_of(b)
    if b.get("role") == "script":
        raw = text.split("\n")
    elif b.get("role") == "command":
        raw, keep = [], False
        for x in text.split("\n"):
            m = re.match(r"^\s*[#$]\s+(.*)$", x)
            if m:
                raw.append(m.group(1))
                keep = m.group(1).rstrip().endswith("\\")
            elif keep:
                raw.append(x)
                keep = x.rstrip().endswith("\\")
    else:
        return []
    joined, cur = [], ""
    for x in raw:
        if x.rstrip().endswith("\\"):
            cur += x.rstrip()[:-1] + " "
        else:
            joined.append(cur + x)
            cur = ""
    if cur:
        joined.append(cur)
    out = []
    for x in joined:
        x = x.strip()
        if not x or (x.startswith("#") and not x.startswith("#!")):
            continue  # a comment line of a script
        x = re.sub(r"\s+#\s+[A-Za-z][^'\"]*$", "", x)  # trailing "# explanation"
        out.append(x)
    return out


def plain(md: str) -> str:
    return re.sub(r"[`*]", "", md or "")


def add(d: dict, key: str, value) -> None:
    if value in (None, "", [], {}):
        return
    lst = d.setdefault(key, [])
    if value not in lst:
        lst.append(value)


SHELL_WORDS = {"do", "done", "then", "fi", "if", "for", "while", "echo", "grep", "awk", "sed", "xargs",
               "else", "true", "false", "in", "-y", "|", "&&", "||"}
PKG_TOOLS = {"dnf", "yum", "apt", "apt-get", "zypper", "rpm", "dpkg", "pattern", "patch", "package"}
SYSTEMCTL_VERBS = {"is-enabled", "is-active", "enable", "disable", "mask", "unmask", "stop", "start", "restart",
                   "reload", "status", "list-unit-files", "list-units", "show", "cat", "daemon-reload"}
PKG_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9+._:-]*$")
ARG_STOP = re.compile(r"^(?:[|;&<>]|\d?>|&>|\|\||&&|2>|>>)")


def args_after(line: str, start: int) -> list[str]:
    out = []
    for tok in line[start:].split():
        if ARG_STOP.match(tok) or tok.startswith(("$(", "`")):
            break
        tok = tok.strip("'\"").rstrip(";")
        if not tok or tok.startswith("-") or "$" in tok or "<" in tok or "{" in tok:
            continue
        if tok in SHELL_WORDS or not PKG_RE.match(tok):
            break
        out.append(tok)
    return out


SYSCTL_NS = r"(?:net|kernel|fs|vm|dev|user|crypto|abi|debug|sunrpc)"
SYSCTL_LINE_RE = re.compile(rf"^\s*({SYSCTL_NS}\.[\w.\-/*]+)\s*=\s*(\S+)\s*$")
PATH_RE = re.compile(r"(?<![\w.$~\-/])/(?:etc|usr|var|boot|lib|lib64|proc|sys|run|opt|home|root|tmp|dev|bin|sbin|srv|mnt|media|snap)(?:/[\w.@+%,{}*?\[\]-]+)*/?")
VAR_RE = re.compile(r"""(?<![\w$])([la]_[A-Za-z0-9_]+)=(?:"([^"$`\\]*)"|'([^']*)'|\(([^()]*)\))""")
AUDIT_RULE_RE = re.compile(r"^\s*(-(?:a\s+(?:always|never|exit|task|user|exclude)\S*\s+\S.*|w\s+/\S+.*|e\s+[0-2]\b.*|D\b.*|b\s+\d+.*|f\s+[0-2]\b.*|-backlog_wait_time\s+\d+.*|-loginuid-immutable.*))$")
PLACEHOLDER_TOKEN_RE = re.compile(r"<([A-Za-z][A-Za-z0-9_ .:'/-]{0,60}[A-Za-z0-9_'.)])>")
STAT_RE = re.compile(r"Access:\s*\(\s*(\d{3,4})/[^)]*\)\s*Uid:\s*\(\s*\d+/\s*([\w-]+)\)\s*Gid:\s*\(\s*\d+/\s*([\w-]+)\)")


def array_items(body: str) -> list[str]:
    return [a or b or c for a, b, c in re.findall(r'"([^"]*)"|\'([^\']*)\'|(\S+)', body)]


def derive_linux(rec: dict) -> dict:
    d: dict = {}
    title = rec["title"]
    variables: dict = {}
    for f, i, b in blocks(rec):
        if b["type"] != "code":
            continue
        role = b.get("role")
        text = code_of(b)
        if role == "script":
            for name, dq, sq, arr in VAR_RE.findall(text):
                val = array_items(arr) if arr else (dq or sq)
                if val in ("", []) or (isinstance(val, list) and any("$" in x for x in val)):
                    continue
                cur = variables.get(name)
                if cur is None:
                    variables[name] = val
                elif cur != val:
                    if not (isinstance(cur, list) and cur and isinstance(cur[0], list)):
                        variables[name] = cur = [cur]
                    if val not in cur:
                        cur.append(val)
        lines = exec_lines(b)
        for ln in lines:
            for m in re.finditer(r"\brpm\s+-q\w*\s+", ln):
                for p in args_after(ln, m.end()):
                    add(d.setdefault("packages", {}), "query", p)
            for m in re.finditer(r"\bdpkg(?:-query)?\s+(?:-[A-Za-z]+\s+(?:'[^']*'\s+|\"[^\"]*\"\s+)?)*", ln):
                for p in args_after(ln, m.end())[:3]:
                    if re.match(r"^[a-z0-9][a-z0-9+.\-]+$", p):
                        add(d.setdefault("packages", {}), "query", p)
            for m in re.finditer(r"\b(dnf|yum|zypper|apt-get|apt|pkg)\s+(?:-\S+\s+)*(remove|erase|purge|autoremove|install|in|rm|update|upgrade)\b", ln):
                act = {"in": "install", "rm": "remove", "erase": "remove", "purge": "remove",
                       "autoremove": "remove"}.get(m.group(2), m.group(2))
                if act in ("update", "upgrade"):
                    add(d.setdefault("packages", {}), "update", m.group(1))
                    continue
                for p in args_after(ln, m.end()):
                    if re.match(r"^[A-Za-z0-9][\w+.\-:]*$", p) and p not in PKG_TOOLS:
                        add(d.setdefault("packages", {}), act, p)
            for m in re.finditer(r"\bsystemctl\s+((?:--\S+\s+)*)(is-enabled|is-active|enable|disable|mask|unmask|stop|start|restart|reload|reload-or-restart|try-reload-or-restart|status|daemon-reload)\b((?:\s+--\S+)*)", ln):
                act = m.group(2)
                if act == "daemon-reload":
                    continue
                for u in args_after(ln, m.end()):
                    if re.match(r"^[\w@.\-]+$", u) and u not in SYSTEMCTL_VERBS and u not in SHELL_WORDS:
                        add(d.setdefault("services", {}), act + (" --now" if "--now" in (m.group(1) + m.group(3)) else ""), u)
            m = re.search(rf"\bsysctl\s+(?:-w\s+)?({SYSCTL_NS}\.[\w.\-/]+)(?:=(\S+))?", ln)
            if m:
                if m.group(2):
                    add(d.setdefault("sysctl", {}), m.group(1), m.group(2).strip("'\""))
                else:
                    d.setdefault("sysctl", {}).setdefault(m.group(1), [])
            for m in re.finditer(r"\bmodprobe\s+(?:-[rnv]+\s+)*([A-Za-z0-9][\w-]*)\b", ln):
                add(d, "kernel_modules", m.group(1))
            for m in re.finditer(r"\bchmod\s+(?:-[A-Za-z]+\s+)*([0-7]{3,4}|[ugoa]*[-+=][rwxXst]*(?:,[ugoa]*[-+=][rwxXst]*)*)\s+((?:/[^\s;|&\"']+\s*)+)", ln):
                for p in m.group(2).split():
                    add(d, "file_permissions", {"path": p, "mode": m.group(1)})
            for m in re.finditer(r"\bchown\s+(?:-[A-Za-z]+\s+)*([\w.\-]+(?::[\w.\-]*)?)\s+((?:/[^\s;|&\"']+\s*)+)", ln):
                for p in m.group(2).split():
                    owner, _, group = m.group(1).partition(":")
                    add(d, "file_permissions", {"path": p, "owner": owner, **({"group": group} if group else {})})
            for m in re.finditer(r"\bchgrp\s+(?:-[A-Za-z]+\s+)*([\w.\-]+)\s+((?:/[^\s;|&\"']+\s*)+)", ln):
                for p in m.group(2).split():
                    add(d, "file_permissions", {"path": p, "group": m.group(1)})
            if re.search(r"\bsshd\s+-T\b", ln):
                d["sshd"] = d.get("sshd", {})
        # content lines (expected output, file content, command output)
        for x in text.split("\n"):
            m = SYSCTL_LINE_RE.match(x)
            if m and role in ("expected_output", "file_content", "other"):
                add(d.setdefault("sysctl", {}), m.group(1), m.group(2))
            m = AUDIT_RULE_RE.match(x)
            if m and role in ("expected_output", "file_content", "other", "command"):
                add(d, "audit_rules", m.group(1).strip())
            m = re.match(r"^\s*(install|blacklist)\s+([\w-]+)(?:\s+(/bin/(?:true|false)))?\s*$", x)
            if m and role in ("expected_output", "file_content", "other"):
                add(d, "kernel_modules", m.group(2))
            m = STAT_RE.search(x)
            if m and role in ("expected_output", "other", "command"):
                add(d, "stat_expected", {"mode": m.group(1), "owner": m.group(2), "group": m.group(3)})
        if role == "file_content":
            label = " ".join(filter(None, [b.get("label")]))
            paths = PATH_RE.findall(label)
            add(d, "file_content_blocks", {"field": f, "block": i, "file": paths[0].rstrip(".:,") if paths else None})
        if role in ("script", "command", "file_content", "expected_output", "other"):
            for ph in PLACEHOLDER_TOKEN_RE.findall(text):
                if not ph.startswith("/") and "/dev/" not in ph:
                    add(d, "placeholders", f"<{ph}>")
    if "sshd" in d:
        opts: dict = {}
        for f, i, b in blocks(rec):
            if b["type"] == "code" and b.get("role") in ("expected_output", "file_content"):
                for x in code_of(b).split("\n"):
                    m = re.match(r"^\s*([A-Za-z][A-Za-z0-9]+)\s+(\S.*?)\s*$", x)
                    if (m and (m.group(1).islower() or b["role"] == "file_content") and len(m.group(1)) > 3
                            and m.group(1).lower() not in SHELL_WORDS | {"hash", "sign", "grep", "sshd", "match"}):
                        add(opts, m.group(1).lower(), m.group(2))
        d["sshd"] = opts
        if not opts:
            del d["sshd"]
    # variables that name the setting
    uses_modprobe = any("modprobe" in code_of(b) or "lsmod" in code_of(b)
                        for _, _, b in blocks(rec) if b["type"] == "code")
    for name in ("l_mod_name", "l_mname", "l_module_name"):
        v = variables.get(name)
        if isinstance(v, str) and (name != "l_module_name" or uses_modprobe):
            add(d, "kernel_modules", v)
    for name, v in variables.items():
        items = v if isinstance(v, list) else [v]
        for it in items:
            if isinstance(it, str) and (m := re.match(rf"^({SYSCTL_NS}\.[\w.\-/]+)\s*=\s*(\S+)$", it)):
                add(d.setdefault("sysctl", {}), m.group(1), m.group(2))
    m = re.match(r"^Ensure (?:the )?([\w.-]+) kernel module is not available", title, re.I) or \
        re.match(r"^(?:Ensure|Disable) mounting of ([\w.-]+) filesystems?", title, re.I)
    if m:
        add(d, "kernel_modules", m.group(1))
    m = re.match(r"^(?:Ensure|Set) (\w+) option (?:is )?(?:set )?(?:on|for) (\S+?) partition", title, re.I) or \
        re.match(r"^Add (\w+) Option to (\S+) Partition", title, re.I)
    if m:
        d["mount"] = {"mount_point": m.group(2), "option": m.group(1)}
    m = re.match(r"^(?:Ensure|Create) (?:a )?separate partition (?:exists )?for (\S+)", title, re.I) or \
        re.match(r"^Ensure (\S+) is a separate partition", title, re.I)
    if m:
        d["mount"] = {"mount_point": m.group(1), "separate_partition": True}
    if variables:
        d["script_variables"] = variables
    files = []
    for f, i, b in blocks(rec):
        for p in PATH_RE.findall(code_of(b) if b["type"] == "code" else b["text"]):
            p = p.rstrip(".:,;)")
            if len(p) > 4 and p not in files:
                files.append(p)
    if files:
        d["paths"] = files[:60]
    for k in ("sysctl",):
        if k in d:
            d[k] = {kk: (vv[0] if isinstance(vv, list) and len(vv) == 1 else vv) for kk, vv in d[k].items()}
    return d


REG_LINE_RE = re.compile(r"\b(HKLM|HKU|HKCU|HKCR|HKEY_LOCAL_MACHINE|HKEY_USERS|HKEY_CURRENT_USER)\\([^\n`]+)")
HIVE = {"HKEY_LOCAL_MACHINE": "HKLM", "HKEY_USERS": "HKU", "HKEY_CURRENT_USER": "HKCU"}


def parse_registry(s: str) -> dict | None:
    m = REG_LINE_RE.search(s)
    if not m:
        return None
    hive = HIVE.get(m.group(1), m.group(1))
    rest = m.group(2).strip().rstrip(".")
    key, sep, value = rest.rpartition(":")
    if not sep or "\\" in value or not value.strip():
        key, value = rest, None
    return {"hive": hive, "key": key.strip().rstrip("\\"), "value_name": value.strip() if value else None}


def derive_windows(rec: dict) -> dict:
    d: dict = {}
    t = rec["title"]
    m = re.match(r"^\((L\d|NG|BL|SA)\)\s*", t)
    if m:
        d["profile_tag"] = m.group(1)
        t = t[m.end():]
    q = re.findall(r"\(((?:MS|DC|SA|BL|NG|STIG)[^()]*only)\)", t)
    if q:
        d["applies_only"] = q
    t2 = re.sub(r"\s*\((?:MS|DC|SA|BL|NG|STIG)[^()]*only\)", "", t).strip()
    for sep in ("' is set to '", "' is configured to '", "' to '", "' is '"):
        if sep in t2 and t2.split(sep, 1)[0].count("'") >= 1:
            left, right = t2.split(sep, 1)
            d["setting"] = left[left.index("'") + 1:]
            d["value"] = right[:right.rindex("'")] if "'" in right else right
            break
    else:
        m = re.match(r"^(?:Ensure|Configure|Set)\s+'(.+)'(?:\s+(.*))?$", t2)
        if m:
            d["setting"] = m.group(1)
            if m.group(2):
                d["value"] = m.group(2)
    desc = " ".join(plain(b["text"]) for _, _, b in blocks(rec, ("description",)) if b["type"] == "text")
    m = re.search(r"recommended state for this setting is:?\s*(.+?)(?:\.\s|\.?$)", desc)
    if m:
        d["recommended_state"] = m.group(1).strip()
    rem_texts = [plain(b["text"]) for _, _, b in blocks(rec, ("remediation",)) if b["type"] == "text"]
    rem_all = "\n".join(code_of(b) if b["type"] == "code" else plain(b["text"])
                        for _, _, b in blocks(rec, ("remediation",)))
    for x in rem_texts:
        m = re.search(r"UI path to\s+(.+?):\s*$", x) or re.search(r"UI path to\s+(.+?):\s", x)
        if m:
            d["gpo_value"] = re.sub(r"\s+", " ", m.group(1)).strip()
            break
    gp = re.findall(r"((?:Computer|User) Configuration\\[^\n`]+)", rem_all)
    if gp:
        d["gpo_path"] = gp[0].strip().rstrip(".")
    m = re.search(r"Group Policy template\s+\W*([\w.\-]+?\.adm[lx](?:/adm[lx])?)", rem_all)
    if m:
        d["admx_template"] = m.group(1)
    regs = []
    for _, _, b in blocks(rec, ("audit", "remediation", "description")):
        src = code_of(b) if b["type"] == "code" else plain(b["text"])
        for line in src.split("\n"):
            r = parse_registry(line)
            if r and r not in regs:
                regs.append(r)
    if regs:
        d["registry"] = regs
    audit_txt = " ".join(plain(b["text"]) for _, _, b in blocks(rec, ("audit",)) if b["type"] == "text")
    m = re.search(r"\b(REG_[A-Z_]+)\b[^.]*?\bvalue(?:\s+of)?\s+(.+?)(?:\.\s|\.$|$)", audit_txt)
    if m:
        d["registry_type"] = m.group(1)
        d["registry_data"] = m.group(2).strip()
    elif (m := re.search(r"\b(REG_[A-Z_]+)\b", audit_txt)):
        d["registry_type"] = m.group(1)
    for _, _, b in blocks(rec, ("audit",)):
        if b["type"] == "code":
            m = re.search(r"auditpol\s+/get\s+/subcategory:\"?(\{[0-9a-fA-F-]+\}|[^\"\n]+)\"?", code_of(b))
            if m:
                d["auditpol_subcategory"] = m.group(1)
    return d


STIG_PATTERNS = {
    "stig_id": re.compile(r"\b((?:[A-Z][A-Z0-9]{1,7}-){1,2}[A-Z0-9]{0,4}-?\d{6})\b"),
    "vuln_id": re.compile(r"\bV-\d{4,7}\b"),
    "rule_id": re.compile(r"\bSV-\d+r\d+(?:_rule)?\b"),
    "cci": re.compile(r"\bCCI-\d{6}\b"),
    "srg": re.compile(r"\bSRG-[A-Z]{2,4}-\d{6}(?:-[A-Z]+-\d{5})?\b"),
}


def rec_text(rec: dict) -> str:
    parts = [rec.get("full_title", "")]
    for k, v in rec.items():
        if isinstance(v, dict) and "blocks" in v:
            parts += [b["text"] for b in v["blocks"]]
    return "\n".join(parts)


def derive_common(rec: dict) -> dict:
    d: dict = {}
    txt = rec_text(rec)
    stig = {}
    m = STIG_PATTERNS["stig_id"].search(rec.get("full_title", "")) or \
        re.search(r"STIG[- ]ID:?\s*((?:[A-Z][A-Z0-9]{1,7}-){1,2}[A-Z0-9]{0,4}-?\d{6})", txt)
    if m and not re.match(r"^(?:CCI|SRG|SV|V)-", m.group(1)):
        stig["stig_id"] = m.group(1)
    for k in ("vuln_id", "rule_id", "cci", "srg"):
        found = list(dict.fromkeys(STIG_PATTERNS[k].findall(txt)))
        if found:
            stig[k] = found if k in ("cci", "srg") else found[0]
    m = re.search(r"\bCAT\s+(III|II|I)\b", txt)
    if m and stig:
        stig["severity"] = f"CAT {m.group(1)}"
    if stig:
        d["stig"] = stig
    nist = []
    for item in (rec.get("references") or {}).get("items", []):
        for m in re.finditer(r"NIST SP 800-53(?: Rev(?:ision)?\.? ?(\d))?\s*(?::|::)\s*([A-Z]{2}-\d+[^;]*)", item):
            for c in re.findall(r"[A-Z]{2}-\d+(?:\s*\(\d+\))?(?:\s+[a-z](?:\.\d+)?)?", m.group(2)):
                c = re.sub(r"\s+", " ", c).strip()
                if c not in nist:
                    nist.append(c)
    if nist:
        d["nist_800_53"] = nist
    mitre = rec.get("mitre_attack_mappings")
    if isinstance(mitre, dict):
        t = "\n".join(b["text"] for b in mitre.get("blocks", []))
        tech = list(dict.fromkeys(re.findall(r"\bT\d{4}(?:\.\d{3})?\b", t)))
        tac = list(dict.fromkeys(re.findall(r"\bTA\d{4}\b", t)))
        mit = list(dict.fromkeys(re.findall(r"\bM\d{4}\b", t)))
        if tech or tac or mit:
            d["mitre"] = {k: v for k, v in (("techniques", tech), ("tactics", tac), ("mitigations", mit)) if v}
    return d


def derive(rec: dict, platform: str) -> dict:
    d = derive_common(rec)
    d.update(derive_windows(rec) if platform == "windows" else derive_linux(rec))
    return d


def summary(d: dict) -> str:
    """One-line summary of derived facts (for the CSV index)."""
    parts = []
    if d.get("setting"):
        parts.append(f"{d['setting']} = {d.get('value') or d.get('recommended_state') or ''}".strip())
    for r in d.get("registry", [])[:2]:
        parts.append(f"{r['hive']}\\{r['key']}" + (f":{r['value_name']}" if r.get("value_name") else ""))
    if d.get("registry_type"):
        parts.append(f"{d['registry_type']} {d.get('registry_data', '')}".strip())
    if d.get("auditpol_subcategory"):
        parts.append(f"auditpol {d['auditpol_subcategory']}")
    for act, pk in (d.get("packages") or {}).items():
        parts.append(f"packages {act}: {' '.join(pk)}")
    for act, us in (d.get("services") or {}).items():
        parts.append(f"systemctl {act}: {' '.join(us)}")
    if d.get("sysctl"):
        parts.append("sysctl " + " ".join(f"{k}={v if not isinstance(v, list) else '|'.join(map(str, v))}"
                                          for k, v in d["sysctl"].items()))
    if d.get("kernel_modules"):
        parts.append("kernel modules: " + " ".join(d["kernel_modules"]))
    if d.get("mount"):
        m = d["mount"]
        parts.append(f"mount {m['mount_point']}: " + (m.get("option") or "separate partition"))
    if d.get("sshd"):
        parts.append("sshd " + " ".join(f"{k}={'|'.join(v)}" for k, v in d["sshd"].items()))
    for fp in d.get("file_permissions", [])[:3]:
        parts.append(f"{fp['path']} " + " ".join(f"{k}={v}" for k, v in fp.items() if k != "path"))
    if d.get("audit_rules"):
        parts.append(f"{len(d['audit_rules'])} audit rules")
    if d.get("stig", {}).get("stig_id"):
        parts.append(f"STIG {d['stig']['stig_id']}")
    return "; ".join(parts)
