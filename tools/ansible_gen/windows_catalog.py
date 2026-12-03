"""Map extracted Windows Server CIS recommendations to Ansible kinds.

kinds
  registry     win_regedit on one or more values          args: values[]
  secpol       secedit (Account Policies, some Security   args: section, key, value, cmp
               Options without a registry value)
  user_right   win_user_right                             args: right, sids[], action
  auditpol     auditpol by subcategory GUID               args: guid, success, failure
  banner       legal notice caption/text from the role's banner variables
  admin_rename / guest_rename  opt-in renames
  audit_only   current value is read and reported, nothing is changed
  manual

The registry data for a recommended value is taken, in order, from the
benchmark itself (derived registry_data), from any other Windows benchmark
that states it for the same key and value text, from a table of the
well-known enumerations below, then from the Enabled/Disabled polarity of the
setting name. Values found by the polarity rule are marked "inferred".
"""

import json
import re

# ------------------------------------------------------------ helpers
def nkey(hive, key):
    return ("%s\\%s" % (hive or "HKLM", key or "")).lower().replace("/", "\\").strip("\\")


def norm_val(v):
    v = str(v or "").strip()
    v = re.sub(r"\s+", " ", v)
    v = v.replace("\u2019", "'").replace("Opt- ", "Opt-")
    v = re.sub(r"^enabled\s*:\s*", "enabled: ", v, flags=re.I)
    return v.lower()


REG_TYPES = {"REG_DWORD": "dword", "REG_SZ": "string", "REG_MULTI_SZ": "multistring",
             "REG_QWORD": "qword", "REG_EXPAND_SZ": "expandstring", "REG_BINARY": "binary"}


def build_knowledge(paths):
    """(key, value_name, normalized value text) -> (type, data) from every
    benchmark that states the registry data."""
    kb = {}
    for p in paths:
        d = json.load(open(p))
        for r in d["recommendations"]:
            dv = r.get("derived") or {}
            if dv.get("registry_data") is None or not dv.get("registry"):
                continue
            regs = dv["registry"]
            if len(regs) != 1:
                continue
            rg = regs[0]
            k = (nkey(rg.get("hive"), rg.get("key")), (rg.get("value_name") or "").lower(),
                 norm_val(dv.get("value") or dv.get("recommended_state")))
            kb.setdefault(k, (dv.get("registry_type"), dv.get("registry_data")))
    return kb


# ------------------------------------------------------------ tables
USER_RIGHTS = {
    "access credential manager as a trusted caller": "SeTrustedCredManAccessPrivilege",
    "access this computer from the network": "SeNetworkLogonRight",
    "act as part of the operating system": "SeTcbPrivilege",
    "add workstations to domain": "SeMachineAccountPrivilege",
    "adjust memory quotas for a process": "SeIncreaseQuotaPrivilege",
    "allow log on locally": "SeInteractiveLogonRight",
    "allow log on through remote desktop services": "SeRemoteInteractiveLogonRight",
    "allow log on through terminal services": "SeRemoteInteractiveLogonRight",
    "back up files and directories": "SeBackupPrivilege",
    "bypass traverse checking": "SeChangeNotifyPrivilege",
    "change the system time": "SeSystemtimePrivilege",
    "change the time zone": "SeTimeZonePrivilege",
    "create a pagefile": "SeCreatePagefilePrivilege",
    "create a token object": "SeCreateTokenPrivilege",
    "create global objects": "SeCreateGlobalPrivilege",
    "create permanent shared objects": "SeCreatePermanentPrivilege",
    "create symbolic links": "SeCreateSymbolicLinkPrivilege",
    "debug programs": "SeDebugPrivilege",
    "deny access to this computer from the network": "SeDenyNetworkLogonRight",
    "deny log on as a batch job": "SeDenyBatchLogonRight",
    "deny log on as a service": "SeDenyServiceLogonRight",
    "deny log on locally": "SeDenyInteractiveLogonRight",
    "deny log on through remote desktop services": "SeDenyRemoteInteractiveLogonRight",
    "deny log on through terminal services": "SeDenyRemoteInteractiveLogonRight",
    "enable computer and user accounts to be trusted for delegation": "SeEnableDelegationPrivilege",
    "force shutdown from a remote system": "SeRemoteShutdownPrivilege",
    "generate security audits": "SeAuditPrivilege",
    "impersonate a client after authentication": "SeImpersonatePrivilege",
    "increase a process working set": "SeIncreaseWorkingSetPrivilege",
    "increase scheduling priority": "SeIncreaseBasePriorityPrivilege",
    "load and unload device drivers": "SeLoadDriverPrivilege",
    "lock pages in memory": "SeLockMemoryPrivilege",
    "log on as a batch job": "SeBatchLogonRight",
    "log on as a service": "SeServiceLogonRight",
    "manage auditing and security log": "SeSecurityPrivilege",
    "modify an object label": "SeRelabelPrivilege",
    "modify firmware environment values": "SeSystemEnvironmentPrivilege",
    "perform volume maintenance tasks": "SeManageVolumePrivilege",
    "profile single process": "SeProfileSingleProcessPrivilege",
    "profile system performance": "SeSystemProfilePrivilege",
    "remove computer from docking station": "SeUndockPrivilege",
    "replace a process level token": "SeAssignPrimaryTokenPrivilege",
    "restore files and directories": "SeRestorePrivilege",
    "shut down the system": "SeShutdownPrivilege",
    "synchronize directory service data": "SeSyncAgentPrivilege",
    "take ownership of files or other objects": "SeTakeOwnershipPrivilege",
}

PRINCIPALS = {
    "administrators": "*S-1-5-32-544",
    "users": "*S-1-5-32-545",
    "guests": "*S-1-5-32-546",
    "power users": "*S-1-5-32-547",
    "account operators": "*S-1-5-32-548",
    "server operators": "*S-1-5-32-549",
    "print operators": "*S-1-5-32-550",
    "backup operators": "*S-1-5-32-551",
    "remote desktop users": "*S-1-5-32-555",
    "network configuration operators": "*S-1-5-32-556",
    "performance log users": "*S-1-5-32-559",
    "distributed com users": "*S-1-5-32-562",
    "iis_iusrs": "*S-1-5-32-568",
    "event log readers": "*S-1-5-32-573",
    "hyper-v administrators": "*S-1-5-32-578",
    "remote management users": "*S-1-5-32-580",
    "authenticated users": "*S-1-5-11",
    "everyone": "*S-1-1-0",
    "local service": "*S-1-5-19",
    "network service": "*S-1-5-20",
    "service": "*S-1-5-6",
    "local account": "*S-1-5-113",
    "local account and member of administrators group": "*S-1-5-114",
    "enterprise domain controllers": "*S-1-5-9",
    "nt service\\wdiservicehost": "*S-1-5-80-3139157870-2983391045-3678747466-658725712-1809340420",
    "window manager\\window manager group": "*S-1-5-90-0",
    "nt virtual machine\\virtual machines": "*S-1-5-83-0",
    "virtual machines": "*S-1-5-83-0",
    "nt service\\all services": "*S-1-5-80-0",
    "system": "*S-1-5-18",
    "local system": "*S-1-5-18",
    "anonymous logon": "*S-1-5-7",
    # domain-relative groups stay as names (resolved on domain controllers)
    "domain admins": "Domain Admins",
    "enterprise admins": "Enterprise Admins",
    "schema admins": "Schema Admins",
    "domain controllers": "Domain Controllers",
}

SECPOL = {
    # setting -> (section, key, cmp, default)
    "enforce password history": ("System Access", "PasswordHistorySize", "ge", 24),
    "maximum password age": ("System Access", "MaximumPasswordAge", "le_nonzero", 365),
    "minimum password age": ("System Access", "MinimumPasswordAge", "ge", 1),
    "minimum password length": ("System Access", "MinimumPasswordLength", "ge", 14),
    "password must meet complexity requirements": ("System Access", "PasswordComplexity", "eq", 1),
    "store passwords using reversible encryption": ("System Access", "ClearTextPassword", "eq", 0),
    "account lockout duration": ("System Access", "LockoutDuration", "ge", 15),
    "account lockout threshold": ("System Access", "LockoutBadCount", "le_nonzero", 5),
    "reset account lockout counter after": ("System Access", "ResetLockoutCount", "ge", 15),
    "allow administrator account lockout": ("System Access", "AllowAdministratorLockout", "eq", 1),
    "accounts: administrator account status": ("System Access", "EnableAdminAccount", "eq", 0),
    "accounts: guest account status": ("System Access", "EnableGuestAccount", "eq", 0),
    "network access: allow anonymous sid/name translation": ("System Access", "LSAAnonymousNameLookup", "eq", 0),
    "network security: force logoff when logon hours expire": ("System Access", "ForceLogoffWhenHourExpire", "eq", 1),
    "enforce user logon restrictions": ("Kerberos Policy", "TicketValidateClient", "eq", 1),
    "maximum lifetime for service ticket": ("Kerberos Policy", "MaxServiceAge", "le_nonzero", 600),
    "maximum lifetime for user ticket": ("Kerberos Policy", "MaxTicketAge", "le_nonzero", 10),
    "maximum lifetime for user ticket renewal": ("Kerberos Policy", "MaxRenewAge", "le_nonzero", 7),
    "maximum tolerance for computer clock synchronization": ("Kerberos Policy", "MaxClockSkew", "le", 5),
}

LEGACY_AUDIT = {
    "audit account logon events": "AuditAccountLogon",
    "audit account management": "AuditAccountManage",
    "audit directory service access": "AuditDSAccess",
    "audit logon events": "AuditLogonEvents",
    "audit object access": "AuditObjectAccess",
    "audit policy change": "AuditPolicyChange",
    "audit privilege use": "AuditPrivilegeUse",
    "audit process tracking": "AuditProcessTracking",
    "audit system events": "AuditSystemEvents",
}

# value_name -> {normalized value text prefix: (type, data)}
ENUMS = {
    "lmcompatibilitylevel": [("refuse lm & ntlm", ("REG_DWORD", 5)), ("refuse lm", ("REG_DWORD", 4))],
    "ntlmminclientsec": [("require ntlmv2 session security", ("REG_DWORD", 537395200))],
    "ntlmminserversec": [("require ntlmv2 session security", ("REG_DWORD", 537395200))],
    "supportedencryptiontypes": [("aes128", ("REG_DWORD", 2147483640))],
    "ldapclientintegrity": [("negotiate signing", ("REG_DWORD", 1)), ("require signing", ("REG_DWORD", 2))],
    "ldapserverintegrity": [("require signing", ("REG_DWORD", 2))],
    "consentpromptbehavioradmin": [("prompt for consent on the secure desktop", ("REG_DWORD", 2)),
                                   ("prompt for credentials on the secure desktop", ("REG_DWORD", 1))],
    "consentpromptbehavioruser": [("automatically deny", ("REG_DWORD", 0))],
    "noconnecteduser": [("users can't add or log on", ("REG_DWORD", 3))],
    "scremoveoption": [("lock workstation", ("REG_SZ", "1")), ("force logoff", ("REG_SZ", "2"))],
    "allocatedasd": [("administrators", ("REG_SZ", "0"))],
    "disableipsourcerouting": [("highest protection", ("REG_DWORD", 2))],
    "keepalivetime": [("300,000", ("REG_DWORD", 300000))],
    "nonamereleaseondemand": [("enabled", ("REG_DWORD", 1))],
    "drivetypeautorun": [],
    "nodrivetypeautorun": [("all drives", ("REG_DWORD", 255))],
    "noautorun": [("do not execute any autorun commands", ("REG_DWORD", 1))],
    "driverloadpolicy": [("good, unknown and bad but critical", ("REG_DWORD", 3))],
    "enableicmpredirect": [("disabled", ("REG_DWORD", 0))],
    "nodefaultexempt": [],
    "allowtelemetry": [("0 - security", ("REG_DWORD", 0)), ("1 - basic", ("REG_DWORD", 1)),
                       ("diagnostic data off", ("REG_DWORD", 0)), ("send required diagnostic data", ("REG_DWORD", 1))],
    "enablesmartscreen": [("warn and prevent bypass", ("REG_DWORD", 1))],
    "shieldusage": [("warn and prevent bypass", ("REG_SZ", "Block"))],
    "dcsettingindex": [], "acsettingindex": [],
    "smb1": [("disabled", ("REG_DWORD", 0))],
    "minencryptionlevel": [("high level", ("REG_DWORD", 3))],
    "securitylayer": [("ssl", ("REG_DWORD", 2))],
    "defaultinboundaction": [("block", ("REG_DWORD", 1))],
    "defaultoutboundaction": [("allow", ("REG_DWORD", 0))],
    "enablefirewall": [("on", ("REG_DWORD", 1))],
    "disablenotifications": [("no", ("REG_DWORD", 1)), ("yes", ("REG_DWORD", 0))],
    "allowlocalpolicymerge": [("no", ("REG_DWORD", 0)), ("yes", ("REG_DWORD", 1))],
    "allowlocalipsecpolicymerge": [("no", ("REG_DWORD", 0)), ("yes", ("REG_DWORD", 1))],
    "logdroppedpackets": [("yes", ("REG_DWORD", 1))],
    "logsuccessfulconnections": [("yes", ("REG_DWORD", 1))],
    "enableuiadesktoptoggle": [("disabled", ("REG_DWORD", 0))],
    "promptonsecuredesktop": [("enabled", ("REG_DWORD", 1))],
    "nullsessionpipes": [("<blank>", ("REG_MULTI_SZ", [])), ("(blank)", ("REG_MULTI_SZ", [])), ("none", ("REG_MULTI_SZ", []))],
    "nullsessionshares": [("<blank>", ("REG_MULTI_SZ", [])), ("(blank)", ("REG_MULTI_SZ", [])), ("none", ("REG_MULTI_SZ", []))],
    "restrictremotesam": [("administrators: remote access: allow", ("REG_SZ", "O:BAG:BAD:(A;;RC;;;BA)"))],
    "smbservernamehardeninglevel": [("accept if provided by client", ("REG_DWORD", 1))],
    "allowinsecureguestauth": [("disabled", ("REG_DWORD", 0))],
    "nodeviceredirection": [],
}

NUMBER = re.compile(r"(\d[\d,]*)")

# numeric settings Windows stores as strings (REG_SZ)
STRING_NUMBERS = {"cachedlogonscount", "screensavergraceperiod", "scremoveoption", "allocatedasd"}


def number_rule(text):
    """'15 or more minute(s)' -> (15, 'ge'); '900 or fewer seconds, but not 0'
    -> (900, 'le_nonzero'); 'between 5 and 14 days' -> (14, 'range5')"""
    t = text.lower()
    m = re.search(r"between (\d+) and (\d+)", t)
    if m:
        return int(m.group(2)), "range:%s" % m.group(1)
    m = NUMBER.search(t)
    if not m:
        return None, None
    n = int(m.group(1).replace(",", ""))
    if re.search(r"or (?:more|greater|higher)|or later|greater than", t):
        return n, "ge"
    if re.search(r"but not 0", t):
        return n, "le_nonzero"
    if re.search(r"or (?:fewer|less|lower)", t):
        return n, "le"
    return n, "eq"


NEG_SETTING = re.compile(r"^(?:turn off|disable|do not|don't|dont|prevent|deny|remove|hide|block|exclude|disallow|no |suppress|restrict access)", re.I)
NEG_VALUE = re.compile(r"^(?:f)?(?:disable|no(?=[A-Z])|deny|dont|donot|prevent|block|hide|remove|exclude|disallow|suppress|turnoff)", re.I)


def polarity_data(setting, value_name, rec_value):
    v = norm_val(rec_value)
    if v not in ("enabled", "disabled"):
        return None
    neg_s = bool(NEG_SETTING.search(setting or ""))
    vn = value_name or ""
    neg_v = bool(NEG_VALUE.search(vn[1:] if re.match(r"^f[A-Z]", vn) else vn)) or bool(re.match(r"^fDeny|^fDisable", vn))
    on = (v == "enabled")
    if neg_s != neg_v:
        on = not on
    return 1 if on else 0


def reg_entry(hive, key, name, rtype, data, cmp_="eq", src="cis"):
    path = "%s:\\%s" % (hive or "HKLM", key)
    t = REG_TYPES.get(rtype or "REG_DWORD", "dword")
    if t == "dword" and isinstance(data, str) and re.match(r"^-?\d+$", data.strip()):
        data = int(data.strip())
    return {"path": path, "name": name, "type": t, "data": data, "cmp": cmp_, "src": src}


GUARDS = [
    # (setting regex, guard name) - see roles/cis_windows/README for each
    (r"^deny access to this computer from the network", "deny_network_local"),
    (r"^deny log on through (?:remote desktop|terminal) services", "deny_rdp_local"),
    (r"allow remote shell access", "winrm_shell"),
    (r"allow remote server management through winrm", "winrm_service"),
    (r"allow basic authentication", "winrm_basic"),
    (r"allow unencrypted traffic", "winrm_unencrypted"),
    (r"apply uac restrictions to local accounts on network logons", "uac_remote_local"),
    (r"admin approval mode for the built-in administrator account", "uac_builtin_admin"),
    (r"accounts: administrator account status", "admin_disable"),
    (r"apply local (?:firewall|connection security) rules", "firewall_local_rules"),
    (r"allow users to connect remotely by using remote desktop services", "rdp_service"),
    (r"do not allow storage of passwords and credentials for network authentication", "stored_creds"),
]


def guard_of(setting):
    s = (setting or "").lower()
    for pat, g in GUARDS:
        if re.search(pat, s):
            return g
    return None


def classify(rec, kb):
    dv = rec.get("derived") or {}
    setting = (dv.get("setting") or "").strip().strip("'")
    s = setting.lower()
    gp = dv.get("gpo_path") or ""
    value = dv.get("value") or dv.get("recommended_state") or ""
    title = rec.get("title") or ""
    manual = (rec.get("assessment_status") or "").lower() == "manual"
    args = {}
    g = guard_of(setting)
    if g:
        args["guard"] = g

    # banners
    if re.search(r"interactive logon: message text", s):
        return "banner", dict(args, part="text")
    if re.search(r"interactive logon: message title", s):
        return "banner", dict(args, part="title")
    if re.search(r"accounts: rename administrator account", s):
        return "account_rename", dict(args, account="administrator")
    if re.search(r"accounts: rename guest account", s):
        return "account_rename", dict(args, account="guest")

    # advanced audit policy
    if dv.get("auditpol_subcategory"):
        v = norm_val(value or dv.get("gpo_value") or title)
        succ = "success" in v
        fail = "failure" in v
        if "no auditing" in v:
            succ = fail = False
        return "auditpol", dict(args, guid=dv["auditpol_subcategory"], name=setting.replace("' is set to include 'Success", "").replace("' is set to include 'Failure", ""),
                                success=succ, failure=fail, include="include" in v or "include" in title.lower())

    # legacy audit policy (2003/2008)
    for name, key in LEGACY_AUDIT.items():
        if s.startswith(name):
            v = norm_val(value or title)
            n = (1 if "success" in v else 0) + (2 if "failure" in v else 0)
            return "secpol", dict(args, section="Event Audit", key=key, value=n, cmp="bits")

    # user rights
    if "User Rights Assignment" in gp or s in USER_RIGHTS or s.split("'")[0] in USER_RIGHTS:
        right = USER_RIGHTS.get(s) or USER_RIGHTS.get(s.split("'")[0].strip())
        if right:
            v = str(value or dv.get("recommended_state") or "")
            include = bool(re.search(r"include", v + " " + title, re.I))
            v = re.sub(r"^(?:to )?include:?\s*", "", v.strip(), flags=re.I)
            v = re.sub(r"\(.*?\)", "", v)
            if re.search(r"no one", v, re.I):
                return "user_right", dict(args, right=right, sids=[], action="set")
            names = [x.strip().strip("'\".") for x in re.split(r",\s*|\s+and\s+(?=[A-Z])(?!member)", v) if x.strip()]
            sids, unknown = [], []
            for n in names:
                key = n.lower().replace("  ", " ")
                if key in PRINCIPALS:
                    sids.append(PRINCIPALS[key])
                elif key:
                    unknown.append(n)
            if unknown or not sids:
                return "audit_only", dict(args, right=right, reason="Principals not mapped: %s" % ", ".join(unknown or ["(none)"]))
            return "user_right", dict(args, right=right, sids=sids, action="add" if include else "set")

    # account policies / security options handled by secedit
    for name, (section, key, cmp_, default) in SECPOL.items():
        if s == name or s.startswith(name + " ") or (name in s and len(s) < len(name) + 4):
            v = str(value)
            if key in ("EnableAdminAccount", "EnableGuestAccount", "PasswordComplexity",
                       "ClearTextPassword", "LSAAnonymousNameLookup", "ForceLogoffWhenHourExpire",
                       "AllowAdministratorLockout", "TicketValidateClient"):
                data = 1 if re.search(r"^\s*enabled", v, re.I) else 0 if re.search(r"^\s*disabled", v, re.I) else default
                return "secpol", dict(args, section=section, key=key, value=data, cmp="eq")
            n, c = number_rule(v)
            if n is None:
                n, c = default, cmp_
            if c == "eq" and cmp_ != "eq":
                c = cmp_
            return "secpol", dict(args, section=section, key=key, value=n, cmp=c)

    # registry
    regs = dv.get("registry") or []
    if regs:
        entries = []
        for rg in regs:
            name = rg.get("value_name")
            key = rg.get("key") or ""
            if not name and "\\" in key:
                key, name = key.rsplit("\\", 1)
            if not name:
                continue
            hive = rg.get("hive") or "HKLM"
            if hive.upper() not in ("HKLM", "HKEY_LOCAL_MACHINE"):
                return "audit_only", dict(args, values=[], expected=str(value)[:200],
                                          reason="User Configuration policy (%s): set it through Group Policy for the users." % hive)
            data, rtype, src, cmp_ = None, None, None, "eq"
            if dv.get("registry_data") is not None and len(regs) == 1:
                rtype, data, src = dv.get("registry_type"), dv["registry_data"], "cis"
            if data is None:
                hit = kb.get((nkey(hive, key), name.lower(), norm_val(value)))
                if hit:
                    rtype, data = hit
                    src = "cis-other-benchmark"
            if data is None:
                for prefix, (t, d) in ENUMS.get(name.lower(), []):
                    if prefix in norm_val(value):
                        rtype, data, src = t, d, "table"
                        break
            if data is None and len(regs) == 1:
                vtext = norm_val(value)
                if re.search(r"\d", vtext) and not re.search(r"[a-z]:\\|%", vtext):
                    n, c = number_rule(vtext)
                    if n is not None:
                        rtype, data, src, cmp_ = "REG_DWORD", n, "number", c
                        if name.lower() in STRING_NUMBERS:
                            rtype, data = "REG_SZ", str(n)
            if data is None and len(regs) == 1:
                pd = polarity_data(setting, name, value)
                if pd is not None:
                    rtype, data, src = "REG_DWORD", pd, "inferred"
            if data is None and re.match(r"^%systemroot%", str(value), re.I):
                rtype, data, src = "REG_SZ", str(value).replace("%SYSTEMROOT%", "%SystemRoot%"), "cis"
            if data is None:
                return "audit_only", dict(args, values=[{"path": "%s:\\%s" % (hive, key), "name": name}],
                                          expected=str(value)[:200],
                                          reason="Registry data for '%s' is not stated by CIS; current value is reported." % str(value)[:80])
            if isinstance(data, str) and rtype in (None, "REG_DWORD") and not re.match(r"^-?\d+$", data):
                rtype = "REG_SZ"
            entries.append(reg_entry(hive, key, name, rtype, data, cmp_, src))
        if entries:
            return "registry", dict(args, values=entries)

    if "Security Options" in gp:
        return "audit_only", dict(args, reason="Security option without a registry value in the CIS text.")
    if manual:
        return "manual", args
    return "audit_only", dict(args, reason="No automatic remediation; reported for review.")
