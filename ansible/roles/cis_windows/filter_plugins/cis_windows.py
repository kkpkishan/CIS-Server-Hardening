# -*- coding: utf-8 -*-
"""Filters used by the cis_windows role."""

from __future__ import absolute_import, division, print_function

__metaclass__ = type

import re

BUILDS = [(26100, "2025"), (20348, "2022"), (17763, "2019"), (14393, "2016"),
          (9600, "2012R2"), (9200, "2012"), (7600, "2008R2"), (6001, "2008"), (3790, "2003")]


def cis_win_version(build):
    try:
        b = int(build)
    except (TypeError, ValueError):
        return ""
    for start, name in BUILDS:
        if b >= start:
            return name
    return ""


def cis_win_pick_benchmark(index, version, role, edition="auto", use_stig=False):
    """role: standalone | member | dc"""
    cands = [b for b in index or [] if (b.get("match") or {}).get("version") == version]
    if not cands:
        return {}

    def best(pool):
        pool = sorted(pool, key=lambda b: (1 if b.get("archive") else 0, [-x for x in b.get("version") or [0]]))
        return pool[0] if pool else {}

    if use_stig:
        st = [b for b in cands if b["match"].get("edition") == "stig"]
        if st:
            return best(st)
    want = edition
    if want == "auto":
        want = "standalone" if role == "standalone" else "domain"
    pool = [b for b in cands if b["match"].get("edition") == want]
    if not pool and want == "standalone":
        pool = [b for b in cands if b["match"].get("edition") == "domain"]
    return best(pool) or best([b for b in cands if b["match"].get("edition") != "stig"])


def cis_win_plan(controls, sel):
    """Decide which controls run. sel: level, role (standalone|member|dc),
    stig, ng, bitlocker, platform, conditions{}, only[], skip[]."""
    level = int(sel.get("level", 1))
    role = sel.get("role", "member")
    suffix = "DC" if role == "dc" else "MS"
    platform = (sel.get("platform") or "onprem").lower()
    conds = sel.get("conditions") or {}
    only = [str(x) for x in sel.get("only") or []]
    skip = [str(x) for x in sel.get("skip") or []]
    wanted = set()
    for lv in range(1, level + 1):
        wanted.update(["L%d%s" % (lv, suffix), "L%d" % lv])
    if sel.get("stig"):
        wanted.add("STIG")
    if sel.get("ng"):
        wanted.add("NG")
    if sel.get("bitlocker"):
        wanted.add("BL")
    out = []
    for c in controls or []:
        c = dict(c)
        run, why, na = True, "", False
        profs = c.get("profiles") or ["L1" + suffix]
        if not any(p in wanted for p in profs):
            run, why = False, "profile %s not selected (cis_level=%d, %s)" % (",".join(profs), level, role)
        o = " ".join(c.get("only") or []).lower()
        if run and o:
            if "dc only" in o and role != "dc":
                run, why, na = False, "applies to domain controllers only", True
            elif "ms only" in o and role == "dc":
                run, why, na = False, "applies to member servers only", True
        cid = str(c.get("id"))
        if run and only and not any(cid == x or cid.startswith(x.rstrip("*").rstrip(".") + ".") for x in only):
            run, why = False, "not in cis_only_controls"
        if run and any(cid == x or cid.startswith(x.rstrip("*").rstrip(".") + ".") for x in skip):
            run, why = False, "listed in cis_skip_controls"
        if run and platform in ("aws", "azure", "gcp") and c.get("cloud"):
            st = (c["cloud"].get(platform) or "APPLY").upper()
            if st == "SKIP":
                run, why = False, "cloud rule %s: do not apply on %s" % (",".join(c.get("cloud_rules") or []), platform)
        if run:
            hit = [w for w in c.get("skip_when") or [] if conds.get(w)]
            if hit:
                run, why = False, "workload condition true: %s (cloud rule %s)" % (", ".join(hit), ",".join(c.get("cloud_rules") or []))
        c["run"], c["why"], c["na"] = run, why, na
        out.append(c)
    return out


LOCAL_SIDS = ["*S-1-5-113", "*S-1-5-114"]


def cis_win_guard(controls, ctx):
    """Apply the access guards. ctx: keep_access, local_account, rid500,
    connection, transport, scheme, rdp_needed, firewall_gpo_rules.
    Returns controls with possibly changed args and 'adjusted' reasons."""
    out = []
    keep = ctx.get("keep_access", True)
    for c in controls or []:
        c = dict(c)
        g = (c.get("args") or {}).get("guard")
        if not g or not c.get("run") or not keep:
            out.append(c)
            continue
        a = dict(c.get("args") or {})
        reason = ""
        winrm = ctx.get("connection") in ("winrm", "psrp")
        if g == "deny_network_local" and ctx.get("local_account") and winrm:
            removed = [s for s in a.get("sids", []) if s in LOCAL_SIDS]
            if removed:
                a["sids"] = [s for s in a.get("sids", []) if s not in LOCAL_SIDS]
                reason = "kept network logon for local accounts (Ansible connects with a local account over WinRM)"
        elif g == "deny_rdp_local" and ctx.get("rdp_needed") and ctx.get("local_account"):
            removed = [s for s in a.get("sids", []) if s in LOCAL_SIDS]
            if removed:
                a["sids"] = [s for s in a.get("sids", []) if s not in LOCAL_SIDS]
                reason = "kept RDP for local accounts (cis_windows_rdp_needed; workgroup/cloud server)"
        elif g in ("winrm_shell", "winrm_service") and winrm:
            reason = "not applied: it would cut the WinRM connection Ansible uses"
        elif g == "winrm_basic" and winrm and ctx.get("transport") == "basic":
            reason = "not applied: Ansible uses WinRM Basic authentication"
        elif g == "winrm_unencrypted" and winrm and ctx.get("scheme") == "http" and ctx.get("transport") in ("basic", "certificate"):
            reason = "not applied: Ansible uses unencrypted WinRM"
        elif g == "uac_remote_local" and winrm and ctx.get("local_account") and not ctx.get("rid500"):
            reason = "not applied: Ansible's local admin account would lose admin rights over WinRM"
        elif g == "uac_builtin_admin" and winrm and ctx.get("rid500"):
            reason = "not applied: Ansible logs in as the built-in Administrator; it would lose admin rights over WinRM"
        elif g == "admin_disable" and ctx.get("rid500"):
            reason = "not applied: Ansible logs in as the built-in Administrator"
        elif g == "firewall_local_rules" and not ctx.get("firewall_gpo_rules"):
            reason = "not applied: with no firewall rules from Group Policy, RDP/WinRM rules would be ignored (cis_windows_firewall_gpo_rules)"
        elif g == "rdp_service" and ctx.get("rdp_needed"):
            reason = "not applied: RDP is needed (cis_windows_rdp_needed)"
        if reason:
            c["adjusted"] = reason
            if a.get("sids") is not None and "kept" in reason:
                c["args"] = a
            else:
                c["run"] = False
                c["why"] = reason
        out.append(c)
    return out


def cis_win_status(results, mode, key="id"):
    """Module result list -> {id: {status, detail}} (worst per id)."""
    order = ["ERROR", "FAIL", "FIXED", "PASS"]
    out = {}
    for r in results or []:
        cid = r.get(key)
        if r.get("error"):
            st, det = "ERROR", str(r.get("error"))[:300]
        elif r.get("changed"):
            st = "FIXED" if mode == "apply" else "FAIL"
            det = "%s was %s" % (r.get("name") or r.get("key") or r.get("guid") or "", r.get("before"))
        else:
            st, det = "PASS", ""
        prev = out.get(cid)
        if prev is None or order.index(st) < order.index(prev["status"]):
            out[cid] = {"status": st, "detail": det}
    return out


class FilterModule(object):
    def filters(self):
        return {
            "cis_win_version": cis_win_version,
            "cis_win_pick_benchmark": cis_win_pick_benchmark,
            "cis_win_plan": cis_win_plan,
            "cis_win_guard": cis_win_guard,
            "cis_win_status": cis_win_status,
        }
