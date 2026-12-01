# CIS Microsoft Windows Server 2016 STIG Benchmark v3.0.0

[Back to index](../README.md)

## 5 System Services

This section contains recommendations for system services.

<a id="rec-5-1"></a>

### 5.1 Ensure 'Microsoft FTP Service (FTPSVC)' is set to 'Not Installed' (STIG only) (Automated)

*PDF pages 386-387*

> **Derived for automation** (not CIS text): Microsoft FTP Service (FTPSVC) = Not Installed; HKLM\SYSTEM\CurrentControlSet\Services\FTPSVC:Start; REG_DWORD does not exist; STIG WN16-00-000360

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting enables the server to be a File Transfer Protocol (FTP) server.

The STIG recommended state for this setting is: `Not Installed`.

**Note:** This service is not installed by default. It is supplied with Windows, but is installed by enabling an optional Windows feature (Internet Information Services - FTP Server).

#### Rationale

Hosting an FTP server (especially a non-secure FTP server) from a workstation is an increased security risk, as the attack surface of that workstation is then greatly increased.

**Note:** This security concern applies to any FTP server application installed on a workstation, not just IIS.

#### Impact

The computer will not function as an FTP server.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location and when set properly a `REG_DWORD` value `does not exist`.

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\FTPSVC:Start
```

**Note:** Alternately this Windows Feature can be uninstalled by using Roles and Features in Server Manager.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to: `Not` `Installed`.

```
Computer Configuration\Policies\Windows Settings\Security Settings\System Services\Microsoft FTP Service
```

OR

To Uninstall the FTP Server role:

- Start Server Manager

- Select the server with the role

- Scroll down to ROLES AND FEATURES in the right pane

- Select Remove Roles and Features from the drop-down TASKS list

- Select the appropriate server on the Server Selection page and click Next

- Deselect FTP Server under Web Server (IIS) on the Roles page

- Click Next and Remove as prompted (if installed).

#### Default Value

Not Installed (Automatic when installed)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2016 Security Technical Implementation Guide: Version 2, Release 8, Benchmark Date: May 15, 2024

Vul ID:   V-224851
Rule ID:  SV-224851r569186_rule
STIG ID:  WN16-00-000360
Severity: CAT II
```

<a id="rec-5-2"></a>

### 5.2 Ensure 'Peer Name Resolution Protocol (PNRPsvc)' is set to 'Not Installed' (STIG only) (Automated)

*PDF pages 388-389*

> **Derived for automation** (not CIS text): Peer Name Resolution Protocol (PNRPsvc) = Not Installed; HKLM\SYSTEM\CurrentControlSet\Services\PNRPsvc:Start; REG_DWORD does not exist; STIG WN16-00-000370

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting enables serverless peer name resolution over the Internet using the Peer Name Resolution Protocol (PNRP).

The STIG recommended state for this setting is: `Not Installed`.

#### Rationale

Peer Name Resolution Protocol is a distributed and (mostly) serverless way to handle name resolution of clients with each other. In a high security environment, it is more secure to rely on centralized name resolution methods maintained by authorized staff.

#### Impact

Some peer-to-peer and collaborative applications, such as Remote Assistance, may not function.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location and when set properly a `REG_DWORD` value `does not exist`.

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\PNRPsvc:Start
```

**Note:** Alternately this Windows Feature can be uninstalled by using Roles and Features in Server Manager.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to: `Not` `Installed`.

```
Computer Configuration\Policies\Windows Settings\Security Settings\System Services\Peer Name Resolution Protocol
```

OR

To Uninstall the Peer Name Resolution Protocol feature:

- Start "Server Manager"

- Select the server with the role

- Scroll down to "ROLES AND FEATURES" in the right pane

- Select "Remove Roles and Features" from the drop-down "TASKS" list

- Select the appropriate server on the "Server Selection" page and click "Next"

- Deselect "Peer Name Resolution Protocol" on the "Features" page

- Click "Next" and "Remove" as prompted (if installed).

#### Default Value

Manual

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2016 Security Technical Implementation Guide: Version 2, Release 8, Benchmark Date: May 15, 2024

Vul ID:   V-224852
Rule ID:  SV-224852r569186_rule
STIG ID:  WN16-00-000370
Severity: CAT II
```

<a id="rec-5-3"></a>

### 5.3 Ensure 'Print Spooler (Spooler)' is set to 'Disabled' (DC only) (Automated)

*PDF pages 390-391*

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

**eferences:**

1. https://msrc.microsoft.com/update-guide/vulnerability/CVE-2021-34527

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-5-4"></a>

### 5.4 Ensure 'Print Spooler (Spooler)' is set to 'Disabled' (MS only) (Automated)

*PDF pages 392-393*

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-5-5"></a>

### 5.5 Ensure 'Simple TCP/IP Services (simptcp)' is set to 'Not Installed' (Automated)

*PDF pages 394-395*

> **Derived for automation** (not CIS text): Simple TCP/IP Services (simptcp) = Not Installed; HKLM\SYSTEM\CurrentControlSet\Services\simptcp:Start; STIG WN16-00-000380

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting supports the following TCP/IP services: Character Generator, Daytime, Discard, Echo, and Quote of the Day.

The STIG recommended state for this setting is: `Not Installed`.

**Note:** This service is not installed by default. It is supplied with Windows, but is installed by enabling an optional Windows feature (Simple TCPIP services (i.e. echo, daytime etc)).

#### Rationale

The Simple TCP/IP Services have very little purpose in a modern enterprise environment - allowing them might increase exposure and risk for attack.

#### Impact

The Simple TCP/IP services (Character Generator, Daytime, Discard, Echo and Quote of the Day) will not be available.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\simptcp:Start
```

**Note:** Alternately this Windows Feature can be uninstalled by using Roles and Features in Server Manager.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to: `Disabled` or ensure the service is not installed.

```
Computer Configuration\Policies\Windows Settings\Security Settings\System Services\Simple TCP/IP Services
```

OR

To Uninstall the Simple TCP/IP Services (simptcp) feature:

- Start "Server Manager"

- Select the server with the role

- Scroll down to "ROLES AND FEATURES" in the right pane

- Select "Remove Roles and Features" from the drop-down "TASKS" list

- Select the appropriate server on the "Server Selection" page and click "Next"

- Deselect "Simple TCP/IP Services" on the "Features" page

- Click "Next" and "Remove" as prompted (if installed).

#### Default Value

Not Installed (Automatic when installed)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2016 Security Technical Implementation Guide: Version 2, Release 8, Benchmark Date: May 15, 2024

Vul ID:   V-224853
Rule ID:  SV-224853r569186_rule
STIG ID:  WN16-00-000380
Severity: CAT II
```
