"""Turn the Audit section of an extracted CIS recommendation into steps the
on-host runner (roles/cis_linux/files/cis_audit.py) can execute.

A step is {"t": "script"|"cmd", "c": code, "e": expectation}
expectation:
  {"k": "markers"}               script prints ** PASS ** / ** FAIL **
  {"k": "empty"}                 nothing should be returned
  {"k": "lines", "alts": [[...], [...]]}   every line of one alternative
                                 must appear in the output
  {"k": "info"}                  output is evidence only (manual review)

Commands that would change the system (rm, chmod, systemctl stop, ...) or
need a value from the operator (<user>) are not run: they are kept with
"skip" so the report can show them.
"""

import re

PROMPT = re.compile(r"^\s*(?:#|\$)\s+(?=\S)")
PLACEHOLDER = re.compile(r"<[A-Za-z][\w .:/|-]*>|\{[A-Z_]{3,}\}")
EMPTY_RE = re.compile(
    r"nothing (?:should be|is|will be) (?:returned|displayed|output)|"
    r"no (?:output|lines|results?) (?:should be |is |are )?(?:returned|displayed)|"
    r"should (?:not )?return (?:nothing|no output)|returns? nothing|"
    r"verify (?:that )?(?:no|nothing) (?:output|lines|results?) (?:is|are) returned|"
    r"if (?:nothing|no output) is returned", re.I)
MARKER_RE = re.compile(r"\*\*\s*(?:PASS|FAIL)\s*\*\*|Audit Result", re.I)

MUTATING_CMD = re.compile(
    r"(?:^|[;&|`(]\s*|\s|sudo\s+)(?:"
    r"rm|mv|cp|chmod|chown|chgrp|chattr|setfacl|tee|truncate|shred|dd|mkfs\S*|"
    r"useradd|usermod|userdel|groupadd|groupmod|groupdel|passwd|chage|gpasswd|chpasswd|pwconv|grpconv|"
    r"sed\s+-[a-zA-Z]*i|perl\s+-[a-zA-Z]*i|"
    r"systemctl\s+(?:--now\s+)?(?:start|stop|restart|reload|reload-or-restart|try-restart|enable|disable|mask|unmask|daemon-reload|isolate|reboot|poweroff|kill)|"
    r"service\s+\S+\s+(?:start|stop|restart|reload)|"
    r"(?:apt|apt-get|aptitude)\s+(?:-\S+\s+)*(?:install|remove|purge|upgrade|dist-upgrade|full-upgrade|update|autoremove)|"
    r"(?:dnf|yum)\s+(?:-\S+\s+)*(?:install|remove|erase|update|upgrade|downgrade|swap|autoremove|reinstall)|"
    r"zypper\s+(?:-\S+\s+)*(?:in|install|rm|remove|up|update|patch|dup|addlock|al)|"
    r"rpm\s+-[a-zA-Z]*[eiUF]|dpkg\s+-[a-zA-Z]*[irP]|snap\s+(?:install|remove)|"
    r"modprobe\s+(?:-\S+\s+)*-r|rmmod|insmod|"
    r"mount\s+(?:-\S+\s+)*-o|umount|swapoff|swapon|"
    r"sysctl\s+(?:-\S+\s+)*-w|sysctl\s+(?:-\S+\s+)*--system|sysctl\s+-p|"
    r"update-grub|grub2?-mkconfig|grub2?-setpassword|grubby\s+--(?:update|args|remove)|"
    r"augenrules\s+--load|auditctl\s+-[eDRwa]|service\s+auditd|"
    r"aide(?:init)?\s+(?:--init|-i\b|--update|-u\b)|aideinit|"
    r"reboot|shutdown|halt|poweroff|telinit|init\s+[0-6]|"
    r"setenforce|setsebool|semanage|restorecon|fixfiles|aa-enforce|aa-complain|aa-disable|"
    r"ufw\s+(?:allow|deny|reject|limit|enable|disable|default|reset|delete|insert|route|reload|logging)|"
    r"firewall-cmd\s+(?:--\S+\s+)*--(?:add|remove|set|reload|complete-reload|change|new|delete|runtime-to-permanent|panic)|"
    r"nft\s+(?:-\S+\s+)*(?:add|insert|replace|delete|flush|create|destroy|-f)|"
    r"(?:ip6?tables|ip6?tables-restore)\s+(?:-t\s+\S+\s+)*-[AIDFPNXRZ]|iptables-restore|"
    r"update-crypto-policies\s+--set|fips-mode-setup\s+--enable|"
    r"authselect\s+(?:select|enable-feature|disable-feature|create-profile|apply-changes)|pam-auth-update|pam-config\s+-[adu]|"
    r"touch|mkdir|ln\s|install\s+-|crontab\s+-[re]|visudo\s+-f|"
    r"echo\s+[^|]*>|printf\s+[^|]*>|cat\s*>|"
    r"kill|pkill|killall|nmcli\s+(?:radio|con|device)\s+\S+\s+(?:off|on|down|up|mod|delete)|rfkill\s+block"
    r")(?=\s|$|;)")

REDIRECT = re.compile(r"(?<![0-9&<>=-])>>?\s*(?!/dev/null|&|\s*$)[/\w$\"'~.]")


def _strip_quotes(s):
    s = re.sub(r"'[^']*'", "''", s)
    s = re.sub(r'"(?:\\.|[^"\\])*"', '""', s)
    return s


def mutates(cmd, script=False):
    bare = _strip_quotes(cmd)
    # drop comment lines
    bare = "\n".join(l for l in bare.splitlines() if not l.lstrip().startswith("#"))
    if MUTATING_CMD.search(bare):
        return True
    if not script and REDIRECT.search(bare):
        return True
    return False


def split_commands(text):
    """Split a command block into commands: a new command starts on each
    line with a '# ' or '$ ' prompt; lines without a prompt continue the
    previous one (heredocs, wrapped pipes). Returns (commands, embedded
    expectation text)."""
    lines = text.splitlines()
    has_prompt = any(PROMPT.match(l) for l in lines)
    cmds, cur, trailer = [], [], []
    for l in lines:
        if EMPTY_RE.search(l) and not PROMPT.match(l):
            trailer.append(l)
            continue
        if has_prompt and PROMPT.match(l):
            if cur:
                cmds.append("\n".join(cur))
            cur = [PROMPT.sub("", l, count=1)]
        else:
            if has_prompt and not cur:
                # text before the first prompt: output sample, ignore
                trailer.append(l)
                continue
            cur.append(l)
    if cur:
        cmds.append("\n".join(cur))
    cmds = [c.strip() for c in cmds if c.strip()]
    return cmds, "\n".join(trailer)


def parse_expected(text):
    alts, cur = [], []
    for l in text.splitlines():
        s = l.strip()
        if not s:
            continue
        if re.match(r"^-?\s*(?:OR|-OR-)\s*-?$", s, re.I):
            if cur:
                alts.append(cur)
            cur = []
            continue
        if re.match(r"^-?\s*(?:AND|-AND-)\s*-?$", s, re.I):
            continue
        cur.append(s)
    if cur:
        alts.append(cur)
    return alts


def build_steps(rec):
    blocks = (rec.get("audit") or {}).get("blocks") or []
    steps = []
    i = 0
    n = len(blocks)
    while i < n:
        b = blocks[i]
        if b.get("type") != "code" or b.get("role") not in ("script", "command"):
            i += 1
            continue
        code = b.get("corrected_text") or b.get("text") or ""
        # what follows: expectation text / expected output, up to next command
        exp = None
        j = i + 1
        while j < n:
            nb = blocks[j]
            if nb.get("type") == "code" and nb.get("role") in ("script", "command"):
                break
            if nb.get("type") == "text":
                txt = nb.get("text") or ""
                if EMPTY_RE.search(txt) and exp is None:
                    exp = {"k": "empty"}
                    break
                if re.search(r"^\s*(?:\*\*)?\s*-?\s*(?:IF|OR)\b", txt):
                    break
            if nb.get("type") == "code" and nb.get("role") == "expected_output":
                label = (nb.get("label") or "").lower()
                if label.startswith("example") or "example" in label[:30]:
                    j += 1
                    continue
                alts = parse_expected(nb.get("corrected_text") or nb.get("text") or "")
                if alts and not any(PLACEHOLDER.search(x) for a in alts for x in a):
                    exp = {"k": "lines", "alts": alts}
                else:
                    exp = {"k": "info"}
                break
            j += 1

        if b.get("role") == "script":
            step = {"t": "script", "c": code}
            if MARKER_RE.search(code):
                step["e"] = {"k": "markers"}
            else:
                step["e"] = exp or {"k": "info"}
            if PLACEHOLDER.search(code):
                step["skip"] = "needs a site value"
            elif mutates(code, script=True):
                step["skip"] = "changes the system"
            steps.append(step)
        else:
            cmds, trailer = split_commands(code)
            if EMPTY_RE.search(trailer):
                exp = {"k": "empty"}
            for k, c in enumerate(cmds):
                step = {"t": "cmd", "c": c}
                last = k == len(cmds) - 1
                step["e"] = (exp if last and exp else {"k": "info"})
                if PLACEHOLDER.search(c):
                    step["skip"] = "needs a site value"
                elif mutates(c):
                    step["skip"] = "changes the system"
                steps.append(step)
        i += 1
    return steps
