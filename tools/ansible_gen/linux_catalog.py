"""Map each extracted Linux CIS recommendation to an Ansible "kind" with its
arguments.

A kind is one implementation in roles/cis_linux/tasks/kinds/<kind>.yml (or a
group of them). The catalog matches on the recommendation title first (titles
are stable across CIS benchmarks), then falls back on the facts derive.py
extracted from the Audit/Remediation text (sysctl keys, packages, audit
rules, ...). Every recommendation ends up with a kind: when no remediation can
be generated safely it becomes `audit_only` (checked with the CIS audit
commands, never changed) or `manual`.

classify(rec, bench) -> (kind, args, note)
"""

import re

# ---------------------------------------------------------------- helpers

def norm(title):
    t = title.replace("’", "'").replace("“", '"').replace("”", '"')
    t = re.sub(r"\s+", " ", t).strip().lower()
    t = t.replace("chacha20- poly1305", "chacha20-poly1305")
    return t


def blocks(rec, field):
    return (rec.get(field) or {}).get("blocks") or []


def code_texts(rec, field, roles=None):
    out = []
    for b in blocks(rec, field):
        if b.get("type") != "code":
            continue
        if roles and b.get("role") not in roles:
            continue
        out.append(b.get("corrected_text") or b.get("text") or "")
    return out


def all_text(rec, field):
    parts = []
    for b in blocks(rec, field):
        parts.append(b.get("corrected_text") or b.get("text") or "")
    return "\n".join(parts)


def file_content_kv(rec, sep=r"\s*=\s*|\s+"):
    """key -> value pairs from remediation file_content blocks (last wins,
    examples override the generic form)."""
    kv = {}
    for t in code_texts(rec, "remediation", ("file_content", "other")):
        for line in t.splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "<" in line:
                continue
            m = re.match(r"^([A-Za-z_][\w.-]*)\s*(?:=\s*|\s+)(.+?)\s*$", line)
            if m:
                kv[m.group(1)] = m.group(2)
    return kv


def derived(rec):
    return rec.get("derived") or {}


SYSCTL_KEY = re.compile(r"^(?:net|kernel|fs|vm|user|dev|crypto)\.[\w.\-*]+$")


def sysctl_params(rec):
    sc = derived(rec).get("sysctl") or {}
    out = {}
    for k, v in sc.items():
        if not SYSCTL_KEY.match(k) or "*" in k:
            continue
        vals = v if isinstance(v, list) else [v]
        for cand in vals:
            cand = str(cand).strip()
            if re.match(r"^-?\d+(\s+\d+)*$", cand):
                out[k] = cand
                break
    if not out:
        return TITLE_SYSCTL_FALLBACK(rec)
    return out


TITLE_SYSCTL = [
    (r"ip forwarding is disabled", {"net.ipv4.ip_forward": "0", "net.ipv6.conf.all.forwarding": "0"}),
    (r"packet redirect sending is disabled", {"net.ipv4.conf.all.send_redirects": "0", "net.ipv4.conf.default.send_redirects": "0"}),
    (r"source routed packets are not accepted", {"net.ipv4.conf.all.accept_source_route": "0", "net.ipv4.conf.default.accept_source_route": "0", "net.ipv6.conf.all.accept_source_route": "0", "net.ipv6.conf.default.accept_source_route": "0"}),
    (r"secure icmp redirects are not accepted", {"net.ipv4.conf.all.secure_redirects": "0", "net.ipv4.conf.default.secure_redirects": "0"}),
    (r"icmp redirects are not accepted", {"net.ipv4.conf.all.accept_redirects": "0", "net.ipv4.conf.default.accept_redirects": "0", "net.ipv6.conf.all.accept_redirects": "0", "net.ipv6.conf.default.accept_redirects": "0"}),
    (r"suspicious packets are logged", {"net.ipv4.conf.all.log_martians": "1", "net.ipv4.conf.default.log_martians": "1"}),
    (r"broadcast icmp requests are ignored", {"net.ipv4.icmp_echo_ignore_broadcasts": "1"}),
    (r"bogus icmp responses are ignored", {"net.ipv4.icmp_ignore_bogus_error_responses": "1"}),
    (r"reverse path filtering is enabled", {"net.ipv4.conf.all.rp_filter": "1", "net.ipv4.conf.default.rp_filter": "1"}),
    (r"tcp syn cookies is enabled", {"net.ipv4.tcp_syncookies": "1"}),
    (r"ipv6 router advertisements are not accepted", {"net.ipv6.conf.all.accept_ra": "0", "net.ipv6.conf.default.accept_ra": "0"}),
    (r"address space layout randomization|aslr", {"kernel.randomize_va_space": "2"}),
    (r"ptrace_scope", {"kernel.yama.ptrace_scope": "1"}),
    (r"kptr_restrict", {"kernel.kptr_restrict": "1"}),
    (r"dmesg_restrict", {"kernel.dmesg_restrict": "1"}),
    (r"protected_hardlinks", {"fs.protected_hardlinks": "1"}),
    (r"protected_symlinks", {"fs.protected_symlinks": "1"}),
    (r"suid_dumpable", {"fs.suid_dumpable": "0"}),
]


def TITLE_SYSCTL_FALLBACK(rec):
    t = norm(rec.get("title") or "")
    for pat, params in TITLE_SYSCTL:
        if re.search(pat, t):
            return dict(params)
    # "Ensure net.ipv4.x is configured": key in the title, value from text
    m = re.search(r"\b((?:net|kernel|fs)\.[\w.]+) is configured", t)
    if m:
        key = m.group(1)
        txt = all_text(rec, "remediation") + "\n" + all_text(rec, "audit")
        mm = re.search(re.escape(key) + r"\s*=\s*(\d+)", txt)
        if mm:
            return {key: mm.group(1)}
    return {}


# keyword in title -> (packages, services) for old titles whose remediation
# text gives no parsable command
SERVICE_HINTS = [
    (r"\brsh\b", (["rsh-server", "rsh-redone-server"], ["rsh.socket", "rlogin.socket", "rexec.socket"])),
    (r"\btalk\b", (["talk-server", "talkd"], ["ntalk.service"])),
    (r"\btelnet\b", (["telnet-server", "telnetd"], ["telnet.socket"])),
    (r"\brsync\b", (["rsync-daemon"], ["rsyncd.service", "rsync.service"])),
    (r"\bxinetd\b", (["xinetd"], ["xinetd.service"])),
    (r"\bdns server\b", (["bind", "bind9"], ["named.service", "bind9.service"])),
    (r"\bsnmp\b", (["net-snmp", "snmpd"], ["snmpd.service"])),
    (r"\bnfs\b", (["nfs-utils", "nfs-kernel-server"], ["nfs-server.service"])),
    (r"\brpc\b", (["rpcbind"], ["rpcbind.socket", "rpcbind.service"])),
    (r"\bavahi\b", (["avahi-daemon", "avahi"], ["avahi-daemon.socket", "avahi-daemon.service"])),
    (r"\bdhcp\b", (["dhcp-server", "isc-dhcp-server", "kea"], ["dhcpd.service", "isc-dhcp-server.service"])),
    (r"\bftp server\b|\bvsftpd\b", (["vsftpd"], ["vsftpd.service"])),
    (r"\bsamba\b", (["samba"], ["smb.service", "smbd.service"])),
    (r"\bhttp proxy\b|\bsquid\b", (["squid"], ["squid.service"])),
    (r"\bcups\b", (["cups"], ["cups.socket", "cups.service"])),
    (r"\bldap server\b", (["openldap-servers", "slapd"], ["slapd.service"])),
    (r"\bhttp server\b|\bweb server\b", (["httpd", "apache2", "nginx"], ["httpd.service", "apache2.service", "nginx.service"])),
    (r"\bimap\b|\bpop3\b", (["dovecot", "dovecot-imapd", "dovecot-pop3d"], ["dovecot.socket", "dovecot.service"])),
    (r"\bnis server\b", (["ypserv"], ["ypserv.service"])),
    (r"\btftp\b", (["tftp-server", "tftpd-hpa"], ["tftp.socket", "tftpd-hpa.service"])),
    (r"\bautomount|\bautofs\b", (["autofs"], ["autofs.service"])),
    (r"\bbluetooth\b", (["bluez"], ["bluetooth.service"])),
    (r"\bopenbsd-inetd\b|\binetd\b", (["openbsd-inetd", "inetutils-inetd"], [])),
    (r"x window system|x11 server|xorg", (["xorg-x11-server-common", "xserver-xorg-core", "xserver-common"], [])),
    (r"gnome display manager|\bgdm\b", (["gdm", "gdm3"], [])),
    (r"\bnis client\b", (["ypbind", "nis"], [])),
    (r"\brsh client\b", (["rsh", "rsh-client"], [])),
    (r"\btalk client\b", (["talk"], [])),
    (r"\bldap client\b", (["openldap-clients", "ldap-utils", "openldap2-client"], [])),
    (r"\btelnet client\b", (["telnet"], [])),
    (r"\bftp client\b", (["ftp", "tnftp"], [])),
    (r"\bprelink\b", (["prelink"], [])),
]


def service_hint(t):
    for pat, (p, s) in SERVICE_HINTS:
        if re.search(pat, t):
            return list(p), list(s)
    return [], []


def pkgs(rec, which=("remove", "query")):
    p = derived(rec).get("packages") or {}
    out = []
    for w in which:
        for x in p.get(w) or []:
            if re.match(r"^[a-z0-9][a-z0-9+._-]*$", x) and x not in out:
                out.append(x)
    return out


def svcs(rec):
    s = derived(rec).get("services") or {}
    out = []
    for w in ("mask", "stop", "disable", "is-enabled", "is-active", "enable"):
        for x in s.get(w) or []:
            x = x.strip()
            if re.match(r"^[\w@.-]+$", x) and x not in out and not x.startswith("-"):
                out.append(x)
    return out


def octal_to_symbolic_max(mode):
    """'0640' -> 'u-x,g-wx,o-rwx' : removes every bit above the CIS maximum
    without adding any (Ansible's file module applies it relative to the
    current mode, so stricter modes stay as they are)."""
    m = int(str(mode), 8) & 0o777
    parts = []
    for who, shift in (("u", 6), ("g", 3), ("o", 0)):
        allowed = (m >> shift) & 7
        rm = ""
        for bit, ch in ((4, "r"), (2, "w"), (1, "x")):
            if not allowed & bit:
                rm += ch
        if rm:
            parts.append("%s-%s" % (who, rm))
    return ",".join(parts) or "u=rwx"  # 777 -> no-op equivalent never used


# well known files: path -> (max octal mode, owner, allowed groups, type)
PERM_TABLE = {
    "/etc/passwd": ("644", "root", ["root"], "file"),
    "/etc/passwd-": ("644", "root", ["root"], "file"),
    "/etc/group": ("644", "root", ["root"], "file"),
    "/etc/group-": ("644", "root", ["root"], "file"),
    "/etc/shadow": ("640", "root", ["root", "shadow"], "file"),
    "/etc/shadow-": ("640", "root", ["root", "shadow"], "file"),
    "/etc/gshadow": ("640", "root", ["root", "shadow"], "file"),
    "/etc/gshadow-": ("640", "root", ["root", "shadow"], "file"),
    "/etc/shells": ("644", "root", ["root"], "file"),
    "/etc/security/opasswd": ("600", "root", ["root"], "file"),
    "/etc/crontab": ("600", "root", ["root"], "file"),
    "/etc/cron.hourly": ("700", "root", ["root"], "dir"),
    "/etc/cron.daily": ("700", "root", ["root"], "dir"),
    "/etc/cron.weekly": ("700", "root", ["root"], "dir"),
    "/etc/cron.monthly": ("700", "root", ["root"], "dir"),
    "/etc/cron.yearly": ("700", "root", ["root"], "dir"),
    "/etc/cron.d": ("700", "root", ["root"], "dir"),
    "/etc/ssh/sshd_config": ("600", "root", ["root"], "file"),
    "/etc/ssh/sshd_config.d": ("700", "root", ["root"], "dir"),
    "/etc/motd": ("644", "root", ["root"], "file"),
    "/etc/issue": ("644", "root", ["root"], "file"),
    "/etc/issue.net": ("644", "root", ["root"], "file"),
    "/etc/sudoers": ("440", "root", ["root"], "file"),
    "/etc/sudoers.d": ("750", "root", ["root"], "dir"),
    "/etc/rsyslog.conf": ("640", "root", ["root"], "file"),
    "/etc/rsyslog.d": ("750", "root", ["root"], "dir"),
    "/etc/hosts.allow": ("644", "root", ["root"], "file"),
    "/etc/hosts.deny": ("644", "root", ["root"], "file"),
    "/etc/at.allow": ("640", "root", ["root", "daemon"], "file"),
    "/etc/cron.allow": ("640", "root", ["root", "crontab"], "file"),
    "/etc/apt/trusted.gpg.d": ("755", "root", ["root"], "dir"),
    "/etc/apt/auth.conf.d": ("755", "root", ["root"], "dir"),
    "/usr/share/keyrings": ("755", "root", ["root"], "dir"),
    "/etc/apt/sources.list.d": ("755", "root", ["root"], "dir"),
}

# "files in <dir>" style controls: dir -> (glob, max mode, owner, groups)
PERM_DIR_FILES = {
    "/etc/apt/auth.conf.d": ("*", "640", "root", ["root"]),
    "/etc/apt/sources.list.d": ("*", "644", "root", ["root"]),
    "/etc/ssh/sshd_config.d": ("*.conf", "600", "root", ["root"]),
    "/etc/sudoers.d": ("*", "440", "root", ["root"]),
    "/etc/rsyslog.d": ("*.conf", "640", "root", ["root"]),
}


def perm_items_from_title(t):
    """Paths named in 'permissions on X'/'access to X' titles."""
    items = []
    for p in re.findall(r"(/[\w./\-]+)", t):
        p = p.rstrip(".,")
        if p.endswith("/"):
            p = p[:-1]
        if p in PERM_TABLE:
            mode, owner, groups, typ = PERM_TABLE[p]
            items.append({"path": p, "mode": octal_to_symbolic_max(mode),
                          "max": mode, "owner": owner, "groups": groups,
                          "type": typ})
    return items


def perm_items_from_derived(rec):
    d = derived(rec)
    by = {}
    for fp in d.get("file_permissions") or []:
        p = fp.get("path") or ""
        if not p.startswith("/") or "<" in p or "$" in p or "*" in p:
            continue
        e = by.setdefault(p, {"path": p})
        if fp.get("mode"):
            mode = fp["mode"]
            if re.match(r"^0?[0-7]{3}$", mode):
                e["max"] = mode[-3:]
                e["mode"] = octal_to_symbolic_max(mode)
            elif re.match(r"^[ugoa]*[-+=][rwxXst]*(,[ugoa]*[-+=][rwxXst]*)*$", mode) and "+" not in mode:
                e["mode"] = mode
        if fp.get("owner"):
            e["owner"] = fp["owner"]
        if fp.get("group"):
            e.setdefault("groups", [])
            if fp["group"] not in e["groups"]:
                e["groups"].append(fp["group"])
    items = []
    for p, e in by.items():
        if "mode" in e or "owner" in e:
            e.setdefault("type", "any")
            items.append(e)
    return items


# ------------------------------------------------------------- sshd table
# option -> (keyword, default value, comparator)
#   eq: effective value must equal; le/ge: numeric bound; range: 1..value
#   in: value in list; noweak: list must not contain any weak algorithm
WEAK = {
    "ciphers": ["3des-cbc", "aes128-cbc", "aes192-cbc", "aes256-cbc",
                "arcfour", "arcfour128", "arcfour256", "blowfish-cbc",
                "cast128-cbc", "rijndael-cbc@lysator.liu.se",
                "chacha20-poly1305@openssh.com"],
    "macs": ["hmac-md5", "hmac-md5-96", "hmac-ripemd160", "hmac-sha1",
             "hmac-sha1-96", "umac-64@openssh.com", "umac-128@openssh.com",
             "hmac-md5-etm@openssh.com", "hmac-md5-96-etm@openssh.com",
             "hmac-ripemd160-etm@openssh.com", "hmac-sha1-etm@openssh.com",
             "hmac-sha1-96-etm@openssh.com", "umac-64-etm@openssh.com"],
    "kexalgorithms": ["diffie-hellman-group1-sha1",
                      "diffie-hellman-group14-sha1",
                      "diffie-hellman-group-exchange-sha1"],
}

SSHD = [
    (r"sshd? (?:warning )?banner|ssh warning banner", "Banner", "/etc/issue.net", "set"),
    (r"loglevel|log ?level", "LogLevel", "VERBOSE", "in:INFO,VERBOSE"),
    (r"x11 ?forwarding", "X11Forwarding", "no", "eq"),
    (r"maxauthtries", "MaxAuthTries", "4", "le"),
    (r"ignorerhosts", "IgnoreRhosts", "yes", "eq"),
    (r"hostbasedauthentication|hostbased authentication", "HostbasedAuthentication", "no", "eq"),
    (r"permitrootlogin|root login", "PermitRootLogin", "no", "eq"),
    (r"permitemptypasswords", "PermitEmptyPasswords", "no", "eq"),
    (r"permituserenvironment", "PermitUserEnvironment", "no", "eq"),
    (r"logingracetime", "LoginGraceTime", "60", "range"),
    (r"maxstartups", "MaxStartups", "10:30:60", "maxstartups"),
    (r"maxsessions", "MaxSessions", "10", "le"),
    (r"usepam|ssh pam is enabled", "UsePAM", "yes", "eq"),
    (r"allowtcpforwarding", "AllowTcpForwarding", "no", "eq"),
    (r"disableforwarding", "DisableForwarding", "yes", "eq"),
    (r"gssapiauthentication", "GSSAPIAuthentication", "no", "eq"),
    (r"post-quantum", "KexAlgorithms", "pq", "pq"),
    (r"kexalgorithms|key exchange algorithms|strong key exchange", "KexAlgorithms", "strong", "noweak"),
    (r"\bciphers\b|strong ciphers", "Ciphers", "strong", "noweak"),
    (r"\bmacs?\b|mac algorithms", "MACs", "strong", "noweak"),
    (r"protocol is set to 2|ssh protocol", "Protocol", "2", "eq"),
    (r"rhostsrsaauthentication", "RhostsRSAAuthentication", "no", "legacy"),
    (r"compression", "Compression", "no", "in:no,delayed"),
    (r"printlastlog", "PrintLastLog", "yes", "eq"),
    (r"strictmodes", "StrictModes", "yes", "eq"),
    (r"passwordauthentication", "PasswordAuthentication", "no", "eq"),
    (r"pubkeyauthentication", "PubkeyAuthentication", "yes", "eq"),
    (r"kerberosauthentication", "KerberosAuthentication", "no", "eq"),
    (r"usedns", "UseDNS", "no", "eq"),
]


def sshd_args(rec, t):
    d = derived(rec).get("sshd") or {}
    if re.search(r"(access is (?:configured|limited))|allowusers|allowgroups", t):
        return "sshd_access", {}
    if re.search(r"listenaddress", t):
        return "manual", {"reason": "ListenAddress depends on the server's IP addresses; set cis_sshd_listen_addresses to enforce it."}
    if re.search(r"idle timeout|clientalive", t):
        iv = (d.get("clientaliveinterval") or ["15"])[0]
        cm = (d.get("clientalivecountmax") or ["3"])[0]
        if not re.match(r"^\d+$", str(iv)):
            iv = "15"
        if not re.match(r"^\d+$", str(cm)) or cm == "0":
            cm = "3"
        return "sshd", {"opts": [
            {"key": "ClientAliveInterval", "value": iv, "cmp": "range"},
            {"key": "ClientAliveCountMax", "value": cm, "cmp": "range"}]}
    if re.search(r"crypto policy is not set in sshd", t):
        return "crypto_policy", {"setting": "sshd_not_overridden"}
    for pat, key, val, cmp_ in SSHD:
        if re.search(pat, t):
            v = d.get(key.lower())
            if v and cmp_ in ("eq", "le", "range") and isinstance(v, list):
                cand = str(v[0])
                if "<" not in cand and re.match(r"^[\w:./-]+$", cand):
                    val = cand
            return "sshd", {"opts": [{"key": key, "value": val, "cmp": cmp_}]}
    return None, None


# ---------------------------------------------------------- the catalog
# (regex on normalized title, handler) ; handler(rec, match, t) ->
# (kind, args) or (None, None) to fall through.

def H(kind, **fixed):
    return lambda rec, m, t: (kind, dict(fixed))


def h_kmod(rec, m, t):
    mod = m.group(1).strip().lower()
    mod = {"usb storage": "usb-storage", "freevxfs": "freevxfs"}.get(mod, mod)
    if not re.match(r"^[a-z0-9_-]+$", mod):
        return None, None
    rem = all_text(rec, "remediation")
    cmd = "/bin/false"
    mm = re.search(r"install\s+%s\s+(/bin/(?:true|false))" % re.escape(mod), rem)
    if mm:
        cmd = mm.group(1)
    elif re.search(r"/bin/true", rem):
        cmd = "/bin/true"
    blk = bool(re.search(r"blacklist\s+%s" % re.escape(mod), rem + all_text(rec, "audit")))
    return "kmod", {"mod": mod, "cmd": cmd, "blacklist": blk or cmd == "/bin/false"}


def h_partition(rec, m, t):
    path = m.group(1)
    return "partition", {"path": path}


def h_mount_opt(rec, m, t):
    opt, path = m.group(1), m.group(2)
    return "mount_opt", {"path": path, "opt": opt}


def h_sysctl(rec, m, t):
    p = sysctl_params(rec)
    if not p:
        return None, None
    return "sysctl", {"params": p}


def h_pkg_absent(rec, m, t):
    p = pkgs(rec)
    if not p:
        p = service_hint(t)[0]
    if not p:
        return None, None
    return "pkg_absent", {"pkgs": p}


def h_pkg_present(rec, m, t):
    p = pkgs(rec, ("install", "query"))
    if not p:
        return None, None
    return "pkg_present", {"pkgs": p}


def h_svc_off(rec, m, t):
    p, s = pkgs(rec), svcs(rec)
    if not p and not s:
        p, s = service_hint(t)
    if not p and not s:
        return None, None
    return "svc_off", {"pkgs": p, "svcs": s}


SVC_ON_HINTS = [
    (r"\bcron\b", ["cron", "crond", "cronie"]),
    (r"\bauditd\b", ["auditd"]),
    (r"\brsyslog\b", ["rsyslog"]),
    (r"\bsyslog-ng\b", ["syslog-ng"]),
    (r"\bjournald\b", ["systemd-journald"]),
]


def h_svc_on(rec, m, t):
    s = [x for x in svcs(rec)]
    p = pkgs(rec, ("install", "query"))
    for pat, names in SVC_ON_HINTS:
        if re.search(pat, t):
            return "svc_on", {"svcs": names, "pkgs": p, "any": True}
    if not s:
        return None, None
    return "svc_on", {"svcs": s, "pkgs": p}


def h_perm(rec, m, t):
    items = perm_items_from_title(t)
    if re.search(r"files in (?:the )?(/[\w./-]+)", t):
        d = re.search(r"files in (?:the )?(/[\w./-]+)", t).group(1).rstrip("/")
        if d in PERM_DIR_FILES:
            glob, mode, owner, groups = PERM_DIR_FILES[d]
            items = [{"path": d, "glob": glob, "mode": octal_to_symbolic_max(mode),
                      "max": mode, "owner": owner, "groups": groups, "type": "files"}]
    derived_items = perm_items_from_derived(rec)
    if items:
        # the benchmark's own mode/groups win over the generic table
        # (e.g. RHEL wants /etc/shadow 0000, Ubuntu 0640 root:shadow)
        for it in items:
            for d in derived_items:
                if d["path"] == it["path"]:
                    if d.get("mode"):
                        it["mode"] = d["mode"]
                        if d.get("max"):
                            it["max"] = d["max"]
                    for g in d.get("groups") or []:
                        if g not in it["groups"]:
                            it["groups"].append(g)
    if not items:
        items = derived_items
    if not items:
        return None, None
    return "perm", {"items": items}


def h_sshd(rec, m, t):
    k, a = sshd_args(rec, t)
    if not k:
        return None, None
    return k, a


def h_pam_conf(file, key, default, cmp_="eq"):
    def f(rec, m, t):
        kv = file_content_kv(rec)
        v = kv.get(key, default)
        if v is None or "<" in str(v):
            v = default
        return "pam_conf", {"file": file, "key": key, "value": str(v), "cmp": cmp_}
    return f


def h_login_defs(key, default, cmp_):
    def f(rec, m, t):
        kv = file_content_kv(rec)
        v = kv.get(key, default)
        if not re.match(r"^[\w-]+$", str(v)):
            v = default
        return "login_defs", {"key": key, "value": str(v), "cmp": cmp_}
    return f


def h_audit_rules(rec, m, t):
    rules = [r for r in (derived(rec).get("audit_rules") or [])
             if not re.search(r"<|\$\{?[A-Z]", r) or "UID_MIN" in r]
    if not rules:
        return None, None
    if rules == ["-e 2"]:
        return "audit_rules", {"rules": rules, "file": "99-finalize.rules"}
    return "audit_rules", {"rules": rules}


def h_auditd_conf(keys):
    def f(rec, m, t):
        kv = file_content_kv(rec)
        out = {}
        for k, default in keys:
            v = kv.get(k, default)
            if v is None or "<" in str(v) or "|" in str(v):
                v = default
            out[k] = str(v)
        return "auditd_conf", {"settings": out}
    return f


def h_grub(add=None, remove=None):
    def f(rec, m, t):
        a = list(add or [])
        if "audit_backlog_limit" in t:
            mm = re.search(r"audit_backlog_limit=(\d+)", all_text(rec, "remediation"))
            a = ["audit_backlog_limit=%s" % (mm.group(1) if mm else "8192")]
        return "grub_args", {"add": a, "remove": list(remove or [])}
    return f


def h_banner(which):
    return lambda rec, m, t: ("banner", {"file": which})


def h_journald(key, value, method=None):
    def f(rec, m, t):
        a = {"key": key, "value": value}
        if method:
            a["requires_logging"] = method
        return "journald", a
    return f


CATALOG = [
    (r"\b(ufw|firewalld|nftables|iptables|ip6tables)\b", None),  # firewall family, see FIREWALL
    # ---------------------------------------------- 1 filesystem / modules
    (r"ensure (?:the )?([\w-]+) kernel module is not available", h_kmod),
    (r"ensure mounting of ([\w-]+) filesystems is disabled", h_kmod),
    (r"disable mounting of ([\w-]+) filesystems", h_kmod),
    (r"add (nodev|nosuid|noexec) option to (/[\w/]+)(?: partition)?$", h_mount_opt),
    (r"set sticky bit on all world-writable directories", H("fs_scan", check="sticky")),
    (r"(?:disable|ensure) (usb[ -]storage)", h_kmod),
    (r"ensure (dccp|sctp|rds|tipc) is disabled", h_kmod),
    (r"ensure unused filesystems kernel modules are not available", H("audit_only", reason="Review the list of loadable filesystem modules against your site policy.")),
    (r"ensure (/tmp|/dev/shm) is (?:tmpfs|configured|tmpfs or a separate partition)", h_partition),
    (r"ensure separate partition exists for (/[\w/]+)", h_partition),
    (r"ensure (/[\w/]+) is a separate partition", h_partition),
    (r"ensure (?:a )?separate partition for (/[\w/]+)", h_partition),
    (r"create separate partition for (/[\w/]+)", h_partition),
    (r"ensure (nodev|nosuid|noexec) option set on (/[\w/]+) partition", h_mount_opt),
    (r"removable media partition", H("audit_only", reason="Removable media mounts are site specific.")),
    (r"sticky bit is set on all world-writable directories", H("fs_scan", check="sticky")),
    (r"disable automounting|autofs services are not in use|automounting is disabled", h_svc_off),
    # ---------------------------------------------- packages / repos
    (r"gpgcheck is (?:globally activated|configured)", H("pkg_repo", setting="gpgcheck")),
    (r"repo_gpgcheck", H("pkg_repo", setting="repo_gpgcheck")),
    (r"weak dependencies are configured", H("pkg_repo", setting="weak_deps")),
    (r"gpg keys are configured|package manager repositories are configured|updates, patches|signed-by option|source.list", H("manual")),
    # ---------------------------------------------- MAC
    (r"apparmor packages are installed|apparmor is installed", h_pkg_present),
    (r"apparmor is enabled in the bootloader|apparmor is enabled$", H("grub_args", add=["apparmor=1", "security=apparmor"], remove=["apparmor=0"])),
    (r"all apparmor profiles are (?:in enforce or complain mode|not disabled)", H("mac", setting="apparmor_loaded")),
    (r"all apparmor profiles are enforcing", H("mac", setting="apparmor_enforce")),
    (r"apparmor_restrict_unprivileged_unconfined", h_sysctl),
    (r"selinux is installed|libselinux is installed", h_pkg_present),
    (r"selinux is not disabled in bootloader", H("grub_args", add=[], remove=["selinux=0", "enforcing=0"])),
    (r"selinux policy is configured", H("mac", setting="selinux_policy")),
    (r"selinux (?:mode|state) is (?:not disabled|enforcing or permissive)", H("mac", setting="selinux_not_disabled")),
    (r"selinux (?:mode|state) is enforcing", H("mac", setting="selinux_enforcing")),
    (r"no unconfined (?:services|daemons) exist", H("audit_only", reason="Unconfined processes need a SELinux policy decision per service.")),
    (r"(?:mcs translation service|mcstrans|setroubleshoot).* is not installed", h_pkg_absent),
    # ---------------------------------------------- bootloader
    (r"bootloader password is set", H("grub_password")),
    (r"(?:permissions on|access to) bootloader config", H("perm_special", what="bootloader")),
    (r"authentication (?:is )?required (?:for single user mode|when booting into (?:rescue|emergency) mode)", H("audit_only", reason="Requires a root password policy decision; checked only.")),
    (r"interactive boot", H("audit_only", reason="Checked only (systemd.confirm_spawn must not be enabled).")),
    # ---------------------------------------------- process hardening
    (r"core dumps are restricted|core file size is configured", H("coredump", setting="limits")),
    (r"systemd-coredump processsizemax", H("coredump", setting="ProcessSizeMax")),
    (r"systemd-coredump storage", H("coredump", setting="Storage")),
    (r"prelink is (?:not installed|disabled)", H("pkg_absent", pkgs=["prelink"], pre="prelink -ua")),
    (r"automatic error reporting", h_svc_off),
    (r"xd/nx support", H("audit_only", reason="Hardware/kernel feature; checked only.")),
    # ---------------------------------------------- crypto policy
    (r"system wide crypto policy is not (?:legacy|set to legacy)", H("crypto_policy", setting="not_legacy")),
    (r"system wide crypto policy (?:is )?not (?:set to )?(?:legacy|fips)?", H("crypto_policy", setting="not_legacy")),
    (r"crypto[- ]policies-scripts package is installed", h_pkg_present),
    (r"system wide crypto policy disables sha1", H("crypto_policy", setting="NO-SHA1")),
    (r"system wide crypto policy macs are configured", H("crypto_policy", setting="NO-WEAKMAC")),
    (r"system wide crypto policy disables cbc for ssh", H("crypto_policy", setting="NO-SSHCBC")),
    (r"system wide crypto policy disables chacha20-poly1305 for ssh", H("crypto_policy", setting="NO-SSHCHACHA20")),
    (r"system wide crypto policy disables etm for ssh", H("crypto_policy", setting="NO-SSHETM")),
    (r"system wide crypto policy enables post-quantum", H("audit_only", reason="Post-quantum policy modules depend on the OS minor release.")),
    # ---------------------------------------------- banners
    (r"pam_motd is configured", H("banner", file="pam_motd")),
    (r"ensure /etc/motd is configured|message of the day is configured", h_banner("motd")),
    (r"ensure /etc/issue is configured|local login warning banner is configured", h_banner("issue")),
    (r"ensure /etc/issue\.net is configured|remote login warning banner is configured", h_banner("issue.net")),
    (r"(?:permissions on|access to) (?:/etc/motd|/etc/issue)", h_perm),
    (r"access to pam_motd file", H("audit_only", reason="Checked only.")),
    (r"access to sshd warning banner", H("perm_special", what="sshd_banner")),
    # ---------------------------------------------- desktop
    (r"gnome display manager is removed|gdm is removed", h_pkg_absent),
    (r"gdm login banner|gdm disable-user-list|disable-user-list|gdm screen lock|screen locks? (?:when the user is idle|cannot be overridden)|gdm automount|automatic mounting of removable media|gdm autorun|autorun-never|xdmcp|xdcmp|xwayland|wayland is configured|gdm is configured", H("gdm")),
    (r"graphical user interface is not in use|x window (?:server services are not in use|system is not installed)|x11 server components", h_svc_off),
    # ---------------------------------------------- time sync
    (r"single time synchronization daemon|time synchronization is in use", H("timesync", setting="in_use")),
    (r"chrony is configured|ntp is configured|timesyncd (?:is )?configured with authorized|authorized timeserver", H("timesync", setting="servers")),
    (r"chrony is (?:running as user|not run as the root user)", H("timesync", setting="chrony_user")),
    (r"(?:systemd-timesyncd|chrony) is enabled and running", H("timesync", setting="enabled")),
    # ---------------------------------------------- cron / at
    (r"cron daemon is enabled", h_svc_on),
    (r"(?:permissions on|access to) /etc/cron", h_perm),
    (r"(?:permissions on|access to) /etc/crontab", h_perm),
    (r"access to crontab is configured|cron is restricted to authorized users|at/cron is restricted", H("cron_access", what="cron")),
    (r"access to at is configured|at is restricted to authorized users", H("cron_access", what="at")),
    # ---------------------------------------------- MTA / services
    (r"mail transfer agents? (?:is|are) configured for local-only", H("mta_local")),
    (r"only approved services are listening", H("manual")),
    (r"journal-remote", h_svc_off),
    # ---------------------------------------------- network
    (r"ipv6 status is identified|ipv6 is disabled|disable ipv6", H("manual", reason="IPv6 on/off is a site decision (see cloud rule ipv6-disable).")),
    (r"wireless interfaces are (?:disabled|not available)", H("wireless")),
    (r"bluetooth", h_svc_off),
    (r"tcp wrappers|hosts\.allow|hosts\.deny", H("audit_only", reason="TCP wrappers are obsolete on current systems; checked only.")),
    # ---------------------------------------------- firewall
    (r"single firewall configuration utility|conflicting firewall", H("firewall", setting="single")),
    (r"firewall to drop all traffic|default deny firewall policy", H("firewall", setting="default_deny")),
    (r"loopback traffic is configured", H("firewall", setting="loopback")),
    (r"outbound and established connections", H("firewall", setting="outbound")),
    (r"firewall rules exist for all open ports", H("firewall", setting="open_ports")),
    (r"network interface zone|active zone target", H("firewall", setting="zone")),
    # ---------------------------------------------- ssh perms + sshd
    (r"(?:permissions on|access to) ssh private host key", H("perm_special", what="ssh_private_keys")),
    (r"(?:permissions on|access to) ssh public host key", H("perm_special", what="ssh_public_keys")),
    (r"(?:permissions on|access to) (?:/etc/ssh/sshd_config|sshd_config files)", H("perm_special", what="sshd_config")),
    (r"only (?:strong|approved) (?:mac algorithms|key exchange algorithms|ciphers) are used", h_sshd),
    (r"\b(?:sshd?|openssh)\b", h_sshd),
    # ---------------------------------------------- sudo / su
    (r"sudo is installed", lambda rec, m, t: ("pkg_present", {"pkgs": ["sudo"], "any": True})),
    (r"sudo commands use pty", H("sudo", setting="use_pty")),
    (r"sudo log file exists", H("sudo", setting="logfile")),
    (r"users must provide password for (?:privilege )?escalation", H("sudo", setting="nopasswd")),
    (r"re-authentication for privilege escalation is not disabled", H("sudo", setting="authenticate")),
    (r"sudo (?:authentication )?timeout|timestamp_timeout", H("sudo", setting="timestamp_timeout")),
    (r"sudo pwfeedback", H("sudo", setting="pwfeedback")),
    (r"sudo visiblepw", H("sudo", setting="visiblepw")),
    (r"sudo timestamp_type", H("sudo", setting="timestamp_type")),
    (r"(?:permissions|access) on (?:the )?(?:sudoers configuration files|/etc/sudoers\.d directory)", H("perm_special", what="sudoers")),
    (r"access to the su command is restricted", H("su_restrict")),
    # ---------------------------------------------- PAM
    (r"latest version of (?:pam|libpam[\w-]*|cracklib-runtime|authselect|libpwquality)|(?:libpam-pwquality|libpwquality|pam_pwquality) is installed", h_pkg_present),
    (r"pam is managed by an active authselect profile|authselect", H("pam_stack", feature="authselect")),
    (r"pam_unix module is enabled", H("pam_stack", feature="unix")),
    (r"pam_faillock module is enabled", H("pam_stack", feature="faillock")),
    (r"pam_pwquality module is enabled|pam_cracklib module is enabled", H("pam_stack", feature="pwquality")),
    (r"pam_pwhistory module is enabled", H("pam_stack", feature="pwhistory")),
    (r"failed (?:password )?attempts lockout is configured", h_pam_conf("faillock", "deny", "5", "le_nonzero")),
    (r"password unlock time is configured", h_pam_conf("faillock", "unlock_time", "900", "unlock")),
    (r"lockout includes root account", h_pam_conf("faillock", "even_deny_root", "", "flag")),
    (r"password number of changed characters", h_pam_conf("pwquality", "difok", "2", "ge")),
    (r"password length is configured|minimum password length", h_pam_conf("pwquality", "minlen", "14", "ge")),
    (r"password complexity is configured", h_pam_conf("pwquality", "minclass", "4", "ge")),
    (r"password same consecutive characters", h_pam_conf("pwquality", "maxrepeat", "3", "le_nonzero")),
    (r"password maximum sequential characters", h_pam_conf("pwquality", "maxsequence", "3", "le_nonzero")),
    (r"password dictionary check is enabled", h_pam_conf("pwquality", "dictcheck", "1", "nonzero")),
    (r"password quality checking is enforced", h_pam_conf("pwquality", "enforcing", "1", "nonzero")),
    (r"password quality is enforced for the root user", h_pam_conf("pwquality", "enforce_for_root", "", "flag")),
    (r"password history remember is configured", h_pam_conf("pwhistory", "remember", "24", "ge")),
    (r"password history is enforced for the root user", h_pam_conf("pwhistory", "enforce_for_root", "", "flag")),
    (r"pam_pwhistory includes use_authtok", H("pam_stack", feature="pwhistory_use_authtok")),
    (r"pam_unix does not include nullok", H("pam_stack", feature="unix_no_nullok")),
    (r"pam_unix does not include remember", H("pam_stack", feature="unix_no_remember")),
    (r"pam_unix includes a strong password hashing", H("pam_stack", feature="unix_hash")),
    (r"pam_unix includes use_authtok", H("pam_stack", feature="unix_use_authtok")),
    (r"password creation requirements are configured", H("pam_conf_multi", file="pwquality", settings={"minlen": "14", "minclass": "4"})),
    (r"lockout for failed password attempts is configured", H("pam_conf_multi", file="faillock", settings={"deny": "5", "unlock_time": "900"})),
    (r"password reuse is limited", H("pam_conf_multi", file="pwhistory", settings={"remember": "5"})),
    (r"password hashing algorithm is sha-512|strong password hashing algorithm is configured|password hashing algorithm is up to date", h_login_defs("ENCRYPT_METHOD", "SHA512", "hash")),
    # ---------------------------------------------- accounts
    (r"password expiration is (?:configured|365 days or less)|password expiration is \d+ days", h_login_defs("PASS_MAX_DAYS", "365", "le_nonzero")),
    (r"minimum (?:password )?days (?:between password changes )?is configured|minimum days between password changes", h_login_defs("PASS_MIN_DAYS", "1", "ge")),
    (r"password expiration warning days", h_login_defs("PASS_WARN_AGE", "7", "ge")),
    (r"inactive password lock", H("useradd_inactive", days="45")),
    (r"default user umask is configured in /etc/login.defs", h_login_defs("UMASK", "027", "umask")),
    (r"all users last password change date is in the past", H("accounts", check="lastchg_future")),
    (r"root is the only uid 0 account", H("accounts", check="uid0")),
    (r"root is the only gid 0 account|default group for the root account is gid 0", H("accounts", check="root_gid")),
    (r"group root is the only gid 0 group", H("accounts", check="gid0_group")),
    (r"root account access is controlled|root password is set", H("audit_only", reason="Root must have a password or be locked; checked only.")),
    (r"root path integrity", H("audit_only", reason="PATH entries are site specific; checked only.")),
    (r"root user umask", H("umask", scope="root", value="0027")),
    (r"default user umask", H("umask", scope="users", value="027")),
    (r"default user shell timeout", H("shell_timeout", seconds="900")),
    (r"system accounts (?:do not have a valid login shell|are secured|are non-login)", H("accounts", check="system_shells")),
    (r"accounts without a valid login shell are locked", H("accounts", check="lock_nologin")),
    (r"nologin is not listed in /etc/shells", H("shells")),
    (r"accounts in /etc/passwd use shadowed passwords", H("accounts", check="shadowed")),
    (r"password fields are not empty", H("accounts", check="empty_password")),
    (r"all groups in /etc/passwd exist in /etc/group", H("accounts", check="groups_exist")),
    (r"no legacy \"\+\" entries exist in (/etc/\w+)", lambda rec, m, t: ("accounts", {"check": "legacy_plus", "file": m.group(1)})),
    (r"shadow group is empty", H("accounts", check="shadow_group")),
    (r"no duplicate (uids|gids|user names|group names) exist", lambda rec, m, t: ("accounts", {"check": "dup_" + m.group(1).replace(" ", "_")})),
    (r"local interactive user home directories|users' home directories|home directories (?:exist|permissions)|users own their home", H("home_dirs")),
    (r"dot files|(?:^|\s)\.(?:forward|netrc|rhosts|bash_history)\b", H("dot_files")),
    # ---------------------------------------------- logging
    (r"journald service is (?:active|enabled)", H("svc_on", svcs=["systemd-journald"], pkgs=[])),
    (r"journald is configured to send logs to rsyslog|journald forwardtosyslog is configured", h_journald("ForwardToSyslog", "yes", "rsyslog")),
    (r"journald forwardtosyslog is disabled|journald is not configured to send logs to rsyslog", h_journald("ForwardToSyslog", "no", "journald")),
    (r"journald (?:storage|is configured to write logfiles to persistent disk)", h_journald("Storage", "persistent")),
    (r"journald compress|journald is configured to compress", h_journald("Compress", "yes")),
    (r"journald log file (?:rotation|access)|logrotate|logging is configured|rsyslog logging is configured|rsyslog logging rules", H("manual")),
    (r"journald is not configured to receive logs from a remote client", h_svc_off),
    (r"rsyslog is installed", h_pkg_present),
    (r"rsyslog (?:service )?is enabled", h_svc_on),
    (r"rsyslog (?:default )?(?:log )?file (?:creation mode|permissions)", H("rsyslog", setting="filecreatemode")),
    (r"rsyslog is not configured to receive logs|rsyslog is not configured as a log server|remote rsyslog messages are only accepted", H("rsyslog", setting="no_receive")),
    (r"rsyslog is configured to send logs to a remote log host|rsyslog forwarding uses|rsyslog network forwarding|rsyslog tls|rsyslog ca cert|rsyslog-gnutls|tls network stream driver", H("rsyslog", setting="remote")),
    (r"access to (?:rsyslog configuration files|the /etc/rsyslog\.d directory)", h_perm),
    (r"access to the rsyslog work directory", H("audit_only", reason="Checked only.")),
    (r"access to all logfiles|permissions on all logfiles", H("logfiles")),
    # ---------------------------------------------- auditd
    (r"auditd (?:packages )?(?:is|are) installed|audit packages are installed", h_pkg_present),
    (r"auditd service is enabled", h_svc_on),
    (r"auditing for processes that start prior to auditd", H("grub_args", add=["audit=1"])),
    (r"audit_backlog_limit is (?:configured|sufficient)", h_grub()),
    (r"audit log storage size", h_auditd_conf([("max_log_file", "8")])),
    (r"audit logs are not automatically deleted", h_auditd_conf([("max_log_file_action", "keep_logs")])),
    (r"system is disabled when audit logs are full", h_auditd_conf([("disk_full_action", "halt"), ("disk_error_action", "halt")])),
    (r"system warns when audit logs are low on space", h_auditd_conf([("space_left_action", "email"), ("action_mail_acct", "root"), ("admin_space_left_action", "single")])),
    (r"use of privileged commands", H("audit_priv")),
    (r"audit configuration is immutable", H("audit_rules", rules=["-e 2"], file="99-finalize.rules")),
    (r"running and on disk configuration is the same", H("audit_only", reason="Checked with augenrules --check.")),
    (r"audit log file directory mode|audit log files (?:mode|owner|group owner)|only authorized (?:users|groups) own audit log|audit log files are mode", H("perm_special", what="audit_logs")),
    (r"audit configuration files (?:mode|owner|group owner)|audit configuration files are", H("perm_special", what="audit_conf")),
    (r"audit tools (?:mode|owner|group owner)|audit tools are", H("perm_special", what="audit_tools")),
    (r"collected|are (?:always )?(?:logged|recorded)|is recorded|audit .*events|events .* are collected", h_audit_rules),
    (r"loaded regardless of errors", H("audit_rules", rules=["--loginuid-immutable"], file="10-cis-loginuid.rules")),
    # ---------------------------------------------- AIDE
    (r"aide is installed", H("aide", part="install")),
    (r"filesystem integrity is regularly checked", H("aide", part="schedule")),
    (r"cryptographic mechanisms are used to protect the integrity of audit tools", H("aide", part="audit_tools")),
    (r"report_url", H("audit_only", reason="Checked only.")),
    # ---------------------------------------------- file system scans
    (r"world writable files and directories are secured|no world writable files exist", H("fs_scan", check="world_writable")),
    (r"no (?:files or directories without an owner|unowned files|ungrouped files)", H("fs_scan", check="unowned")),
    (r"suid and sgid files are reviewed|audit suid|audit sgid", H("fs_scan", check="suid")),
    # ---------------------------------------------- services / packages (generic)
    (r"services? (?:are|is) not in use|is not enabled|are not enabled|services are disabled|server is not enabled|is disabled$|or the .* service is masked|is masked", h_svc_off),
    (r"(?:client|server|clients|servers|daemon|package|tools|utilities|components|services) (?:is|are) not installed|ensure [\w.+-]+ is not installed|is not installed", h_pkg_absent),
    # ---------------------------------------------- permissions (generic)
    (r"(?:permissions on|access to|access on) ", h_perm),
    # ---------------------------------------------- generic sysctl titles
    (r"ip forwarding|packet redirect|source routed|icmp redirects|broadcast icmp|bogus icmp|reverse path|tcp syn cookies|suspicious packets|router advertisements|\bnet\.(?:ipv4|ipv6)\.|kernel\.|fs\.protected|fs\.suid_dumpable|address space layout|aslr|ptrace|dmesg|kptr", h_sysctl),
    # ---------------------------------------------- package installed (generic)
    (r"ensure [\w.+-]+ (?:is|are) installed", h_pkg_present),
    (r"service is (?:enabled|running|active)|is enabled and (?:running|active)", h_svc_on),
]

FIREWALL = [
    (r"(ufw|firewalld|nftables|iptables|ip6tables)(?:[\w-]*)? (?:package )?is installed", "installed"),
    (r"iptables-persistent is not installed with ufw|ufw is uninstalled or disabled with nftables|nftables is not installed with iptables|ufw is not installed or disabled with iptables|firewalld is not installed|nftables is not in use|iptables is not in use|conflicting firewall", "single"),
    (r"(?:ufw|firewalld|nftables)(?:\.service)? (?:service )?(?:is|state is) (?:enabled|configured)|firewalld\.service is configured|nftables service is enabled", "enabled"),
    (r"firewalld backend", "backend"),
    (r"loopback (?:source address )?traffic is configured|loopback interface is configured", "loopback"),
    (r"outbound (?:and established )?connections are configured|ufw outbound connections|outgoing default", "outbound"),
    (r"firewall rules exist for all open ports|services and ports are configured", "open_ports"),
    (r"default (?:deny firewall policy|zone is set to drop)|incoming default|default deny|drop all traffic", "default_deny"),
    (r"routed default", "routed"),
    (r"iptables are flushed|flushed with nftables", "flushed"),
    (r"table exists", "nft_table"),
    (r"base chains exist", "nft_chains"),
    (r"rules are permanent|nftables rules are permanent", "persistent"),
    (r"logs denied packets", "log_denied"),
    (r"icmp timestamp", "icmp_timestamp"),
    (r"active zone target|network interface zone", "zone"),
]


def classify_firewall(t):
    tool = None
    for name in ("ufw", "firewalld", "nftables", "ip6tables", "iptables"):
        if name in t:
            tool = name
            break
    for pat, setting in FIREWALL:
        if re.search(pat, t):
            return "firewall", {"tool": "iptables" if tool == "ip6tables" else tool,
                                "ipv6": tool == "ip6tables", "setting": setting}
    return "firewall", {"tool": tool, "setting": "audit"}


STIG_HINT = re.compile(r"^[A-Z]{2,6}-\d{2}-\d{6}$|^[A-Z]+-\d+-\d+$")


def classify(rec, bench=None):
    """-> (kind, args)"""
    title = rec.get("title") or ""
    t = norm(title)
    # STIG-ID titles: use the first sentence of the description instead
    if STIG_HINT.match(title.strip()):
        desc = all_text(rec, "description").split("\n")[0]
        t = norm(desc)[:300]
    manual = (rec.get("assessment_status") or "").lower() == "manual"

    for pat, handler in CATALOG:
        m = re.search(pat, t)
        if not m:
            continue
        if handler is None:  # firewall family
            kind, args = classify_firewall(t)
            return kind, args
        kind, args = handler(rec, m, t)
        if kind:
            return kind, args

    # derived-fact fallbacks (mainly STIG benchmarks)
    d = derived(rec)
    if sysctl_params(rec) and re.search(r"sysctl|kernel|parameter|ipv4|ipv6|icmp|redirect", t + all_text(rec, "remediation").lower()):
        return "sysctl", {"params": sysctl_params(rec)}
    k, a = h_audit_rules(rec, None, t)
    if k and re.search(r"audit", t):
        return k, a
    if d.get("sshd") and re.search(r"ssh", t):
        k, a = sshd_args(rec, t)
        if k:
            return k, a
    if d.get("mount") and d["mount"].get("option") and d["mount"].get("mount_point"):
        return "mount_opt", {"path": d["mount"]["mount_point"], "opt": d["mount"]["option"]}
    if pkgs(rec, ("remove",)) and not pkgs(rec, ("install",)) and re.search(r"not (?:be )?install|remove", t + " " + all_text(rec, "remediation").lower()):
        return "pkg_absent", {"pkgs": pkgs(rec, ("remove",))}
    if pkgs(rec, ("install",)) and not pkgs(rec, ("remove",)) and re.search(r"install", t):
        return "pkg_present", {"pkgs": pkgs(rec, ("install",))}
    if manual:
        return "manual", {}
    return "audit_only", {"reason": "No safe automatic remediation; checked with the CIS audit commands."}
