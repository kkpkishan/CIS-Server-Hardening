# CIS Microsoft Windows Server 2025 Benchmark v2.1.1

[Back to index](../README.md)

## 5 System Services

This section contains recommendations for system services.

<a id="rec-5-1"></a>

### 5.1 Ensure 'Print Spooler (Spooler)' is set to 'Disabled' (DC only) (Automated)

*PDF pages 320-321*

> **Derived for automation** (not CIS text): Print Spooler (Spooler) = Disabled; HKLM\SYSTEM\CurrentControlSet\Services\Spooler:Start; REG_DWORD 4

#### Profile Applicability

- Level 1 - Domain Controller

#### Description

This service spools print jobs and handles interaction with printers.

The recommended state for this setting is: `Disabled`.

#### Rationale

Disabling the Print Spooler (Spooler) service mitigates the PrintNightmare vulnerability (CVE-2021-34527) and other attacks against the service.

#### Impact

Domain Controllers will not be able to prune published printers from Active Directory. By default, Domain Controllers prune printer objects from Active Directory if the computer that published them doesn't respond to contact requests.

Domain Controllers will not be able to act as a print server, sharing printers for clients.

Applications on and users logged in at Domain Controllers will not be able to print, including printing to files (such as Adobe Portable Document Format (PDF)) which uses the Print Spooler service.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `4`.

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Spooler:Start
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to: `Disabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\System Services\Print Spooler
```

#### Default Value

Automatic

#### References

1. https://msrc.microsoft.com/update-guide/vulnerability/CVE-2021-34527

2. GRID: MS-00000145

3. NIST SP 800-53:rev5:CM-7 b

4. NIST CSF 2.0: PR.PS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-5-2"></a>

### 5.2 Ensure 'Print Spooler (Spooler)' is set to 'Disabled' (MS only) (Automated)

*PDF pages 322-323*

> **Derived for automation** (not CIS text): Print Spooler (Spooler) = Disabled; HKLM\SYSTEM\CurrentControlSet\Services\Spooler:Start; REG_DWORD 4

#### Profile Applicability

- Level 2 - Member Server

#### Description

This service spools print jobs and handles interaction with printers.

The recommended state for this setting is: `Disabled`.

#### Rationale

Disabling the Print Spooler (Spooler) service mitigates the PrintNightmare vulnerability (CVE-2021-34527) and other attacks against the service.

#### Impact

Member Servers will not be able to act as a print server, sharing printers for clients.

Applications on and users logged in to Member Servers will not be able to print, including printing to files (such as Adobe Portable Document Format (PDF)) which uses the Print Spooler service.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `4`.

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Spooler:Start
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to: `Disabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\System Services\Print Spooler
```

#### Default Value

Automatic

#### References

1. https://msrc.microsoft.com/update-guide/vulnerability/CVE-2021-34527

2. GRID: MS-00000145

3. NIST SP 800-53:rev5:CM-7 b

4. NIST CSF 2.0: PR.PS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |
