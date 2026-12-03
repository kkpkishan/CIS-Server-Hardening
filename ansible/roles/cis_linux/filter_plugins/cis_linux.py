# -*- coding: utf-8 -*-
"""Filters used by the cis_linux role (pure functions, no host access)."""

from __future__ import absolute_import, division, print_function

__metaclass__ = type

import re


# --------------------------------------------------------------- results
def _item_id(item):
    if isinstance(item, dict):
        if "id" in item:
            return item["id"]
        if "ctl" in item and isinstance(item["ctl"], dict):
            return item["ctl"].get("id")
    if isinstance(item, (list, tuple)) and item:
        return _item_id(item[0])
    return None


def cis_loop_status(loops, mode, reboot_ids=None):
    """Merge one or more registered loop results into {id: {status, detail}}.

    changed -> FIXED (apply) / FAIL (audit); failed -> ERROR; ok -> PASS.
    Items skipped by `when` are ignored (the plan already recorded them).
    """
    if isinstance(loops, dict):
        loops = [loops]
    acc = {}
    for loop in loops or []:
        if not isinstance(loop, dict):
            continue
        for r in loop.get("results") or []:
            if not isinstance(r, dict) or r.get("skipped"):
                continue
            cid = _item_id(r.get("item"))
            if cid is None:
                continue
            a = acc.setdefault(cid, {"changed": False, "failed": False, "msgs": []})
            if r.get("failed"):
                a["failed"] = True
                msg = r.get("msg") or r.get("stderr") or ""
                if isinstance(msg, list):
                    msg = " ".join(str(x) for x in msg)
                if msg:
                    a["msgs"].append(str(msg)[:300])
            if r.get("changed"):
                a["changed"] = True
    out = {}
    for cid, a in acc.items():
        if a["failed"]:
            st = "ERROR"
        elif a["changed"]:
            st = "FIXED" if mode == "apply" else "FAIL"
            if mode == "apply" and reboot_ids and cid in reboot_ids:
                st = "REBOOT"
        else:
            st = "PASS"
        out[cid] = {"status": st, "detail": "; ".join(a["msgs"])[:600]}
    return out


def cis_status_map(ids, status, detail=""):
    """Same status for several control ids."""
    return dict((i, {"status": status, "detail": detail}) for i in (ids or []))


def cis_worst(results):
    """Combine several {id:{status,detail}} dicts keeping the worst status
    per control (ERROR > FAIL > REBOOT > FIXED > ADJUSTED > MANUAL > PASS > NA)."""
    order = ["ERROR", "FAIL", "REBOOT", "FIXED", "ADJUSTED", "MANUAL", "PASS", "NA", "SKIPPED"]
    out = {}
    for res in results or []:
        for cid, v in (res or {}).items():
            cur = out.get(cid)
            if cur is None or order.index(v.get("status", "PASS")) < order.index(cur.get("status", "PASS")):
                d = v.get("detail") or ""
                if cur and cur.get("detail") and cur.get("detail") not in d:
                    d = (d + "; " + cur["detail"]).strip("; ")
                out[cid] = {"status": v.get("status"), "detail": d[:800]}
            elif v.get("detail") and v["detail"] not in (cur.get("detail") or ""):
                cur["detail"] = ((cur.get("detail") or "") + "; " + v["detail"]).strip("; ")[:800]
    return out


# --------------------------------------------------------------- compare
def _num(v):
    try:
        return int(str(v).strip().split()[0])
    except (ValueError, IndexError):
        return None


def cis_cmp(actual, expected, cmp_="eq"):
    """True when `actual` satisfies the CIS requirement `expected`/`cmp`."""
    if actual is None:
        return cmp_ in ("absent",)
    a = str(actual).strip()
    e = str(expected).strip()
    al, el = a.lower(), e.lower()
    if cmp_ == "eq":
        return al == el
    if cmp_ == "set":
        return al not in ("", "none")
    if cmp_ == "flag":
        return True  # presence is the requirement; caller passes None when absent
    if cmp_.startswith("in:"):
        return al in [x.strip().lower() for x in cmp_[3:].split(",")]
    n, m = _num(a), _num(e)
    if cmp_ == "le":
        return n is not None and m is not None and n <= m
    if cmp_ == "le_nonzero":
        return n is not None and m is not None and 0 < n <= m
    if cmp_ == "ge":
        return n is not None and m is not None and n >= m
    if cmp_ == "nonzero":
        return n is not None and n != 0
    if cmp_ == "range":
        return n is not None and m is not None and 0 < n <= m
    if cmp_ == "unlock":  # faillock unlock_time: 0 (never) or >= 900
        return n is not None and (n == 0 or n >= (m or 900))
    if cmp_ == "umask":
        try:
            return (int(a, 8) & 0o027) == 0o027
        except ValueError:
            return False
    if cmp_ == "hash":
        return al in ("sha512", "yescrypt")
    if cmp_ == "maxstartups":
        try:
            p = [int(x) for x in a.split(":")]
            q = [int(x) for x in e.split(":")]
        except ValueError:
            return False
        if len(p) == 1:
            p = [p[0], 100, p[0]]
        return p[0] <= q[0] and p[1] <= q[1] and p[2] <= q[2]
    if cmp_ == "noweak":
        return True  # evaluated by cis_algos_ok
    return al == el


def cis_algos_ok(actual, weak):
    vals = [x.strip().lower() for x in str(actual or "").split(",") if x.strip()]
    if not vals:
        return False
    w = [x.lower() for x in weak or []]
    return not any(v in w for v in vals)


def cis_algos_pick(supported, preferred, weak):
    """Ordered list of preferred algorithms supported by this OpenSSH."""
    sup = [x.strip() for x in (supported or []) if x.strip()]
    w = set(x.lower() for x in weak or [])
    out = [p for p in preferred if p in sup and p.lower() not in w]
    return out


# --------------------------------------------------------------- parsing
def cis_kv(text, sep=None, comment="#"):
    """Parse 'key value' / 'key = value' lines into a dict (last wins,
    keys lower-cased)."""
    out = {}
    for line in str(text or "").splitlines():
        s = line.strip()
        if not s or s.startswith(comment):
            continue
        if "=" in s and (sep in (None, "=")):
            k, v = s.split("=", 1)
        else:
            parts = s.split(None, 1)
            k, v = parts[0], parts[1] if len(parts) > 1 else ""
        out[k.strip().lower()] = v.strip()
    return out


def cis_sshd_t(text):
    """`sshd -T` output -> {keyword: value}; repeated keywords are joined
    with a space (e.g. allowusers)."""
    out = {}
    for line in str(text or "").splitlines():
        parts = line.strip().split(None, 1)
        if not parts:
            continue
        k = parts[0].lower()
        v = parts[1] if len(parts) > 1 else ""
        out[k] = (out[k] + " " + v) if k in out else v
    return out


def cis_passwd(text):
    """getent passwd -> list of dicts."""
    out = []
    for line in str(text or "").splitlines():
        f = line.split(":")
        if len(f) < 7:
            continue
        try:
            uid, gid = int(f[2]), int(f[3])
        except ValueError:
            continue
        out.append({"name": f[0], "pw": f[1], "uid": uid, "gid": gid, "home": f[5], "shell": f[6]})
    return out


def cis_shadow(text):
    """Lines 'name:state:lastchg:min:max:warn:inactive:expire' produced by the
    role's awk filter (state: hash|locked|empty|none; the hash itself is
    never read into Ansible)."""
    out = []
    for line in str(text or "").splitlines():
        f = line.split(":")
        if len(f) < 7:
            continue

        def n(x):
            try:
                return int(x)
            except ValueError:
                return None
        out.append({"name": f[0], "state": f[1], "lastchg": n(f[2]), "min": n(f[3]),
                    "max": n(f[4]), "warn": n(f[5]), "inactive": n(f[6])})
    return out


def cis_group(text):
    out = []
    for line in str(text or "").splitlines():
        f = line.split(":")
        if len(f) < 4:
            continue
        try:
            gid = int(f[2])
        except ValueError:
            continue
        out.append({"name": f[0], "gid": gid, "members": [m for m in f[3].split(",") if m]})
    return out


def cis_dupes(values):
    seen, d = set(), set()
    for v in values or []:
        if v in seen:
            d.add(v)
        seen.add(v)
    return sorted(d)


# --------------------------------------------------------------- fstab
def cis_fstab_entry(content, path):
    """The fstab line (dict) that mounts `path`, or {}."""
    for line in str(content or "").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        f = s.split()
        if len(f) >= 4 and f[1].rstrip("/") == path.rstrip("/") or (len(f) >= 4 and path == "/" and f[1] == "/"):
            return {"src": f[0], "path": f[1], "fstype": f[2], "opts": f[3],
                    "dump": f[4] if len(f) > 4 else "0", "passno": f[5] if len(f) > 5 else "0"}
    return {}


def cis_add_opts(opts, add):
    cur = [o for o in str(opts or "defaults").split(",") if o]
    for o in add or []:
        if o not in cur:
            cur.append(o)
    return ",".join(cur)


# --------------------------------------------------------------- audit rules
def cis_audit_rules_fix(rules, uid_min=1000, arch="x86_64", syscalls=None, keep_b32=None):
    """Adapt CIS audit rules to this host: UID_MIN, 64-bit only architectures
    and syscall names that do not exist on the architecture."""
    out = []
    known = set(syscalls or [])
    if keep_b32 is None:
        keep_b32 = arch in ("x86_64", "amd64", "i386", "i686")
    for r in rules or []:
        r = re.sub(r"auid>=\$?\{?UID_MIN\}?", "auid>=%s" % uid_min, r)
        r = re.sub(r"auid>=\d+", "auid>=%s" % uid_min, r)
        r = r.replace("auid!=-1", "auid!=unset").replace("auid!=4294967295", "auid!=unset")
        if "arch=b32" in r and not keep_b32:
            continue
        m = re.search(r"-S\s+([\w,]+)", r)
        if m and known and "arch=b32" not in r:
            names = [s for s in m.group(1).split(",") if s in known]
            if not names:
                continue
            r = r[:m.start(1)] + ",".join(names) + r[m.end(1):]
        if r not in out:
            out.append(r)
    return out


def cis_audit_keys(rules):
    keys = []
    for r in rules or []:
        m = re.search(r"(?:-k\s+|key=)(\S+)", r)
        if m and m.group(1) not in keys:
            keys.append(m.group(1))
    return keys


# --------------------------------------------------------------- answers
def cis_parse_answer(text, hosts, allowed=None):
    """'aws' -> all hosts; 'web1=aws db1=onprem' -> per host; '' -> {}."""
    out = {}
    t = str(text or "").strip()
    if not t:
        return out
    parts = re.split(r"[\s,;]+", t)
    for p in parts:
        if not p:
            continue
        if "=" in p:
            h, v = p.split("=", 1)
            v = v.strip().lower()
            if (allowed is None or v in allowed) and h in hosts:
                out[h] = v
        else:
            v = p.strip().lower()
            if allowed is None or v in allowed:
                for h in hosts:
                    out.setdefault(h, v)
    return out


def cis_parse_partitions(text, hosts):
    """'web1:/var/log=/dev/nvme1n1,/home=/dev/nvme2n1 db1:lvm=/dev/sdb'
    or '/var/log=/dev/xvdf' (all hosts) -> {host: {path: dev} | {'lvm': dev}}"""
    out = {}
    t = str(text or "").strip()
    if not t or t.lower() in ("skip", "no", "n", "none"):
        return out
    for chunk in t.split():
        host = None
        spec = chunk
        if ":" in chunk and not chunk.startswith("/"):
            host, spec = chunk.split(":", 1)
        targets = [host] if host in hosts else (hosts if host is None else [])
        m = {}
        for kv in spec.split(","):
            if "=" not in kv:
                continue
            k, v = kv.split("=", 1)
            if k.lower() == "lvm":
                m["lvm"] = v
            elif k.startswith("/") and v.startswith("/dev/"):
                m[k.rstrip("/") or "/"] = v
        for h in targets:
            out.setdefault(h, {}).update(m)
    return out


def cis_plan(controls, sel):
    """Decide for every control whether this run applies it.

    sel: dict with level, profile, stig, platform, conditions{}, only[],
         skip[], logging_method, firewall_tool, time_daemon
    Returns list of controls with added keys: run (bool), why (str).
    """
    level = int(sel.get("level", 1))
    prof = (sel.get("profile") or "server").lower()[0].upper()  # S / W
    platform = (sel.get("platform") or "onprem").lower()
    conds = sel.get("conditions") or {}
    only = [str(x) for x in sel.get("only") or []]
    skip = [str(x) for x in sel.get("skip") or []]
    include_stig = bool(sel.get("stig"))
    out = []
    for c in controls or []:
        c = dict(c)
        run, why = True, ""
        profs = c.get("profiles") or ["L1"]
        wanted = set()
        for lv in range(1, level + 1):
            wanted.update(["L%d%s" % (lv, prof), "L%d" % lv])
        if include_stig:
            wanted.add("STIG")
        if not any(p in wanted for p in profs):
            run, why = False, "profile %s not selected (cis_level=%d, cis_profile=%s)" % (",".join(profs), level, sel.get("profile"))
        cid = str(c.get("id"))
        if run and only and not any(cid == o or cid.startswith(o.rstrip("*").rstrip(".") + ".") for o in only):
            run, why = False, "not in cis_only_controls"
        if run and any(cid == s or cid.startswith(s.rstrip("*").rstrip(".") + ".") for s in skip):
            run, why = False, "listed in cis_skip_controls"
        if run and platform in ("aws", "azure", "gcp") and c.get("cloud"):
            st = (c["cloud"].get(platform) or "APPLY").upper()
            if st == "SKIP":
                run, why = False, "cloud rule %s: do not apply on %s" % (",".join(c.get("cloud_rules") or []), platform)
        if run:
            hit = [w for w in c.get("skip_when") or [] if conds.get(w)]
            if hit:
                run, why = False, "workload condition true: %s (see cloud rule %s)" % (
                    ", ".join(hit), ",".join(c.get("cloud_rules") or []))
        # scope rules: parts of the benchmark that do not apply to the
        # tools this host uses (reported as NA, not as skipped)
        na = ""
        kind = c.get("kind")
        args = c.get("args") or {}
        title = str(c.get("title") or "").lower()
        names = " ".join(args.get("pkgs") or []) + " " + " ".join(args.get("svcs") or [])
        logm = sel.get("logging_method")
        if logm == "journald" and (kind == "rsyslog" or "rsyslog" in names or args.get("requires_logging") == "rsyslog"):
            na = "logging method is journald (cis_logging_method)"
        if logm == "rsyslog" and args.get("requires_logging") == "journald":
            na = "logging method is rsyslog (cis_logging_method)"
        if "syslog-ng" in title and logm != "syslog-ng":
            na = "syslog-ng is not the logging method"
        if kind == "firewall":
            tool = args.get("tool")
            if not sel.get("firewall_enabled", True):
                na = "host firewall not managed (cis_firewall: false)"
            elif tool and tool != sel.get("firewall_tool") and args.get("setting") not in ("single",):
                na = "firewall tool on this host is %s" % sel.get("firewall_tool")
        if kind == "timesync" or (kind in ("svc_on", "pkg_present") and re.search(r"chrony|timesyncd|\bntp", names + " " + title)):
            td = sel.get("time_daemon")
            if "timesyncd" in title and td != "timesyncd":
                na = "time daemon on this host is %s" % td
            elif "chrony" in title and td != "chrony" and "single" not in title:
                na = "time daemon on this host is %s" % td
            elif re.search(r"\bntp\b|ntpd", title) and td != "ntp":
                na = "time daemon on this host is %s" % td
        if kind == "gdm" and not sel.get("gdm_installed"):
            na = "GDM is not installed"
        if na and run:
            run, why = False, na
            c["na"] = True
        c["run"] = run
        c["why"] = why
        out.append(c)
    return out


def cis_columns(lines, key_col=0, val_col=1):
    """['a.service enabled vendor', ...] -> {'a.service': 'enabled'}"""
    out = {}
    for line in lines or []:
        f = str(line).split()
        if len(f) > max(key_col, val_col):
            out[f[key_col]] = f[val_col]
    return out


def cis_by_kind(plan):
    out = {}
    for c in plan or []:
        if c.get("run"):
            out.setdefault(c.get("kind"), []).append(c)
    return out


def cis_initial_results(plan):
    """SKIPPED/NA results for the controls this run does not apply."""
    out = {}
    for c in plan or []:
        if not c.get("run"):
            out[c["id"]] = {"status": "NA" if c.get("na") else "SKIPPED", "detail": c.get("why", "")}
    return out


def cis_pick_benchmark(index, dist, version, major, family, use_stig=False):
    cands = []
    for b in index or []:
        m = b.get("match") or {}
        if dist not in (m.get("dist") or []):
            continue
        if m.get("version") and m["version"] != version:
            continue
        if m.get("major") and not re.match("^(?:%s)$" % m["major"], str(major)):
            continue
        cands.append(b)
    if not cands and family == "RedHat":
        for b in index or []:
            m = b.get("match") or {}
            if m.get("family_fallback") and re.match("^(?:%s)$" % m.get("major", ""), str(major)):
                cands.append(b)
    if not cands:
        return {}
    stig = [b for b in cands if b.get("stig")]
    nostig = [b for b in cands if not b.get("stig")]
    pool = (stig or nostig) if use_stig else (nostig or stig)
    pool.sort(key=lambda b: (1 if b.get("archive") else 0, [-x for x in b.get("version") or [0]]))
    return pool[0]


class FilterModule(object):
    def filters(self):
        return {
            "cis_loop_status": cis_loop_status,
            "cis_status_map": cis_status_map,
            "cis_worst": cis_worst,
            "cis_cmp": cis_cmp,
            "cis_algos_ok": cis_algos_ok,
            "cis_algos_pick": cis_algos_pick,
            "cis_kv": cis_kv,
            "cis_sshd_t": cis_sshd_t,
            "cis_passwd": cis_passwd,
            "cis_shadow": cis_shadow,
            "cis_group": cis_group,
            "cis_dupes": cis_dupes,
            "cis_fstab_entry": cis_fstab_entry,
            "cis_add_opts": cis_add_opts,
            "cis_audit_rules_fix": cis_audit_rules_fix,
            "cis_audit_keys": cis_audit_keys,
            "cis_parse_answer": cis_parse_answer,
            "cis_parse_partitions": cis_parse_partitions,
            "cis_plan": cis_plan,
            "cis_by_kind": cis_by_kind,
            "cis_columns": cis_columns,
            "cis_initial_results": cis_initial_results,
            "cis_pick_benchmark": cis_pick_benchmark,
        }
