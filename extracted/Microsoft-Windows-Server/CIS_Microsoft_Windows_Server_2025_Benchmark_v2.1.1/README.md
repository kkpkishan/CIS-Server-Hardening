# CIS Microsoft Windows Server 2025 Benchmark v2.1.1

Source PDF: `CIS_Microsoft_Windows_Server_2025_Benchmark_v2.1.1.pdf` · released 11-03-2026

| | |
|---|---|
| Recommendations | 428 |
| Automated / Manual | 426 / 2 |
| Level 1 / Level 2 | 341 / 79 |
| Word coverage | 155,625 / 155,625 words of the PDF |
| Validation | **PASS** (0 errors, 0 warnings; see `validation.json`) |
| CIS code that does not run as printed | 0 blocks, corrected copy added next to each |
| Misprinted headings repaired | 0 recommendations |
| In the Summary Table, missing from the PDF body | none |

Machine-readable: `benchmark.json` (all fields, code blocks with roles) · `index.csv`

## Chapters

- [1 Account Policies](chapters/01-account-policies.md)
- [2 Local Policies](chapters/02-local-policies.md)
- [3 Event Log](chapters/03-event-log.md)
- [4 Restricted Groups](chapters/04-restricted-groups.md)
- [5 System Services](chapters/05-system-services.md)
- [6 Registry](chapters/06-registry.md)
- [7 File System](chapters/07-file-system.md)
- [8 Wired Network (IEEE 802.3) Policies](chapters/08-wired-network-ieee-802-3-policies.md)
- [9 Windows Defender Firewall with Advanced Security (formerly Windows Firewall with Advanced Security)](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md)
- [10 Network List Manager Policies](chapters/10-network-list-manager-policies.md)
- [11 Wireless Network (IEEE 802.11) Policies](chapters/11-wireless-network-ieee-802-11-policies.md)
- [12 Public Key Policies](chapters/12-public-key-policies.md)
- [13 Software Restriction Policies](chapters/13-software-restriction-policies.md)
- [14 Network Access Protection NAP Client Configuration](chapters/14-network-access-protection-nap-client-configuration.md)
- [15 Application Control Policies](chapters/15-application-control-policies.md)
- [16 IP Security Policies](chapters/16-ip-security-policies.md)
- [17 Advanced Audit Policy Configuration](chapters/17-advanced-audit-policy-configuration.md)
- [18 Administrative Templates (Computer) (part 1)](chapters/18-administrative-templates-computer-part1.md)
- [18 Administrative Templates (Computer) (part 2)](chapters/18-administrative-templates-computer-part2.md)
- [18 Administrative Templates (Computer) (part 3)](chapters/18-administrative-templates-computer-part3.md)
- [19 Administrative Templates (User)](chapters/19-administrative-templates-user.md)

## Target technology

This document provides prescriptive guidance for establishing a secure configuration posture for **Microsoft Windows Operating Systems** (OS).

This secure configuration guide is based on Server 2025 and was tested against **Microsoft Windows Server 2025 Datacenter** edition.

Ensure that the latest version of this benchmark is downloaded, as it contains new and updated group policy objects (GPO) released by Microsoft. To be certain that all new and updated GPOs are installed on the system, please download the latest version of the `ADMX/ADML` templates for **Microsoft Windows 11**. The newest version of the templates can be downloaded from Microsoft here: Download Administrative Templates (.admx) for Windows 11 2025 Update (25H2) from Official Microsoft Download Center.

Please note that all versions of the Windows OS Benchmarks, including Server, need the newest Windows 11 `ADMX/ADML` templates, as these templates contain all required GPOs for Benchmark compliance.

To obtain the latest version of this secure configuration guide, please visit the CIS Website or visit the CIS WorkBench Community. If you have questions, comments, or have identified ways to improve this guide, please write to us at benchmarkinfo@cisecurity.org.

## Profile definitions

The following configuration profiles are defined by this Benchmark:

- **Level 1 - Domain Controller**

Items in this profile apply to Domain Controllers and intend to:

- be practical and prudent;

- provide a clear security benefit; and

- not inhibit the utility of the technology beyond acceptable means.

- **Level 1 - Member Server**

Items in this profile apply to Member Servers and intend to:

- be practical and prudent;

- provide a clear security benefit; and

- not inhibit the utility of the technology beyond acceptable means. Items in this profile also apply to Member Servers that have the following Roles enabled:

- AD Certificate Services

- DHCP Server

- DNS Server

- File Server

- Hyper-V

- Network Policy and Access Services

- Print Server

- Remote Access Services

- Remote Desktop Services

- Web Server

- **Level 2 - Domain Controller**

This profile extends the "Level 1 - Domain Controller" profile. Items in this profile exhibit one or more of the following characteristics:

- are intended for environments or use cases where security is paramount

- acts as defense in depth measure

- may negatively inhibit the utility or performance of the technology

- **Level 2 - Member Server** This profile extends the "Level 1 - Member Server" profile. Items in this profile exhibit one or more of the following characteristics:

- are intended for environments or use cases where security is paramount

- acts as defense in depth measure

- may negatively inhibit the utility or performance of the technology

- **Next Generation Windows Security - Domain Controller**

This profile contains advanced Windows security features that have specific configuration dependencies, and may not be compatible with all systems. It therefore requires special attention to detail and testing before implementation. If your environment supports these features, they are highly recommended as they have tangible security benefits. This profile is intended to be an optional "add-on" to the Level 1 or Level 2 profiles.

- **Next Generation Windows Security - Member Server**

This profile contains advanced Windows security features that have specific configuration dependencies, and may not be compatible with all systems. It therefore requires special attention to detail and testing before implementation. If your environment supports these features, they are highly recommended as they have tangible security benefits. This profile is intended to be an optional "add-on" to the Level 1 or Level 2 profiles.

## Recommendations

| ID | Title | Status | Profile |
|---|---|---|---|
| [1.1.1](chapters/01-account-policies.md#rec-1-1-1) | Ensure 'Enforce password history' is set to '24 or more password(s)' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.1.2](chapters/01-account-policies.md#rec-1-1-2) | Ensure 'Maximum password age' is set to '365 or fewer days, but not 0' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.1.3](chapters/01-account-policies.md#rec-1-1-3) | Ensure 'Minimum password age' is set to '1 or more day(s)' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.1.4](chapters/01-account-policies.md#rec-1-1-4) | Ensure 'Minimum password length' is set to '14 or more character(s)' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.1.5](chapters/01-account-policies.md#rec-1-1-5) | Ensure 'Password must meet complexity requirements' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.1.6](chapters/01-account-policies.md#rec-1-1-6) | Ensure 'Relax minimum password length limits' is set to 'Enabled' | Automated | Level 1 - Member Server |
| [1.1.7](chapters/01-account-policies.md#rec-1-1-7) | Ensure 'Store passwords using reversible encryption' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.2.1](chapters/01-account-policies.md#rec-1-2-1) | Ensure 'Account lockout duration' is set to '15 or more minute(s)' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.2.2](chapters/01-account-policies.md#rec-1-2-2) | Ensure 'Account lockout threshold' is set to '5 or fewer invalid logon attempt(s), but not 0' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.2.3](chapters/01-account-policies.md#rec-1-2-3) | Ensure 'Allow Administrator account lockout' is set to 'Enabled' (MS only) | Manual | Level 1 - Member Server |
| [1.2.4](chapters/01-account-policies.md#rec-1-2-4) | Ensure 'Reset account lockout counter after' is set to '15 or more minute(s)' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.1](chapters/02-local-policies.md#rec-2-2-1) | Ensure 'Access Credential Manager as a trusted caller' is set to 'No One' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.2](chapters/02-local-policies.md#rec-2-2-2) | Ensure 'Access this computer from the network' is set to 'Administrators, Authenticated Users, ENTERPRISE DOMAIN CONTROLLERS' (DC only) | Automated | Level 1 - Domain Controller |
| [2.2.3](chapters/02-local-policies.md#rec-2-2-3) | Ensure 'Access this computer from the network' is set to 'Administrators, Authenticated Users' (MS only) | Automated | Level 1 - Member Server |
| [2.2.4](chapters/02-local-policies.md#rec-2-2-4) | Ensure 'Act as part of the operating system' is set to 'No One' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.5](chapters/02-local-policies.md#rec-2-2-5) | Ensure 'Add workstations to domain' is set to 'Administrators' (DC only) | Automated | Level 1 - Domain Controller |
| [2.2.6](chapters/02-local-policies.md#rec-2-2-6) | Ensure 'Adjust memory quotas for a process' is set to 'Administrators, LOCAL SERVICE, NETWORK SERVICE' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.7](chapters/02-local-policies.md#rec-2-2-7) | Ensure 'Allow log on locally' is set to 'Administrators, ENTERPRISE DOMAIN CONTROLLERS' (DC only) | Automated | Level 1 - Domain Controller |
| [2.2.8](chapters/02-local-policies.md#rec-2-2-8) | Ensure 'Allow log on locally' is set to 'Administrators' (MS only) | Automated | Level 1 - Member Server |
| [2.2.9](chapters/02-local-policies.md#rec-2-2-9) | Ensure 'Allow log on through Remote Desktop Services' is set to 'Administrators' (DC only) | Automated | Level 1 - Domain Controller |
| [2.2.10](chapters/02-local-policies.md#rec-2-2-10) | Ensure 'Allow log on through Remote Desktop Services' is set to 'Administrators, Remote Desktop Users' (MS only) | Automated | Level 1 - Member Server |
| [2.2.11](chapters/02-local-policies.md#rec-2-2-11) | Ensure 'Back up files and directories' is set to 'Administrators' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.12](chapters/02-local-policies.md#rec-2-2-12) | Ensure 'Change the system time' is set to 'Administrators, LOCAL SERVICE' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.13](chapters/02-local-policies.md#rec-2-2-13) | Ensure 'Create a pagefile' is set to 'Administrators' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.14](chapters/02-local-policies.md#rec-2-2-14) | Ensure 'Create a token object' is set to 'No One' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.15](chapters/02-local-policies.md#rec-2-2-15) | Ensure 'Create global objects' is set to 'Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.16](chapters/02-local-policies.md#rec-2-2-16) | Ensure 'Create permanent shared objects' is set to 'No One' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.17](chapters/02-local-policies.md#rec-2-2-17) | Ensure 'Create symbolic links' is set to 'Administrators' (DC only) | Automated | Level 1 - Domain Controller |
| [2.2.18](chapters/02-local-policies.md#rec-2-2-18) | Ensure 'Create symbolic links' is set to 'Administrators, NT VIRTUAL MACHINE\Virtual Machines' (MS only) | Automated | Level 1 - Member Server |
| [2.2.19](chapters/02-local-policies.md#rec-2-2-19) | Ensure 'Debug programs' is set to 'Administrators' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.20](chapters/02-local-policies.md#rec-2-2-20) | Ensure 'Deny access to this computer from the network' to include 'Guests' (DC only) | Automated | Level 1 - Domain Controller |
| [2.2.21](chapters/02-local-policies.md#rec-2-2-21) | Ensure 'Deny access to this computer from the network' to include 'Guests, Local account and member of Administrators group' (MS only) | Automated | Level 1 - Member Server |
| [2.2.22](chapters/02-local-policies.md#rec-2-2-22) | Ensure 'Deny log on as a batch job' to include 'Guests' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.23](chapters/02-local-policies.md#rec-2-2-23) | Ensure 'Deny log on as a service' to include 'Guests' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.24](chapters/02-local-policies.md#rec-2-2-24) | Ensure 'Deny log on locally' to include 'Guests' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.25](chapters/02-local-policies.md#rec-2-2-25) | Ensure 'Deny log on through Remote Desktop Services' to include 'Guests' (DC only) | Automated | Level 1 - Domain Controller |
| [2.2.26](chapters/02-local-policies.md#rec-2-2-26) | Ensure 'Deny log on through Remote Desktop Services' is set to 'Guests, Local account' (MS only) | Automated | Level 1 - Member Server |
| [2.2.27](chapters/02-local-policies.md#rec-2-2-27) | Ensure 'Enable computer and user accounts to be trusted for delegation' is set to 'Administrators' (DC only) | Automated | Level 1 - Domain Controller |
| [2.2.28](chapters/02-local-policies.md#rec-2-2-28) | Ensure 'Enable computer and user accounts to be trusted for delegation' is set to 'No One' (MS only) | Automated | Level 1 - Member Server |
| [2.2.29](chapters/02-local-policies.md#rec-2-2-29) | Ensure 'Force shutdown from a remote system' is set to 'Administrators' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.30](chapters/02-local-policies.md#rec-2-2-30) | Ensure 'Generate security audits' is set to 'LOCAL SERVICE, NETWORK SERVICE, RESTRICTED SERVICES\PrintSpoolerService' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.31](chapters/02-local-policies.md#rec-2-2-31) | Ensure 'Impersonate a client after authentication' is set to 'Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE, RESTRICTED SERVICES\PrintSpoolerService' (DC only) | Automated | Level 1 - Domain Controller |
| [2.2.32](chapters/02-local-policies.md#rec-2-2-32) | Ensure 'Impersonate a client after authentication' is set to 'Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE, RESTRICTED SERVICES\PrintSpoolerService' (MS only) | Automated | Level 1 - Member Server |
| [2.2.33](chapters/02-local-policies.md#rec-2-2-33) | Ensure 'Increase scheduling priority' is set to 'Administrators, Window Manager\Window Manager Group' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.34](chapters/02-local-policies.md#rec-2-2-34) | Ensure 'Load and unload device drivers' is set to 'Administrators' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.35](chapters/02-local-policies.md#rec-2-2-35) | Ensure 'Lock pages in memory' is set to 'No One' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.36](chapters/02-local-policies.md#rec-2-2-36) | Ensure 'Log on as a batch job' is set to 'Administrators' (DC Only) | Automated | Level 2 - Domain Controller |
| [2.2.37](chapters/02-local-policies.md#rec-2-2-37) | Ensure 'Manage auditing and security log' is set to 'Administrators' (DC only) | Automated | Level 1 - Domain Controller |
| [2.2.38](chapters/02-local-policies.md#rec-2-2-38) | Ensure 'Manage auditing and security log' is set to 'Administrators' (MS only) | Automated | Level 1 - Member Server |
| [2.2.39](chapters/02-local-policies.md#rec-2-2-39) | Ensure 'Modify an object label' is set to 'No One' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.40](chapters/02-local-policies.md#rec-2-2-40) | Ensure 'Modify firmware environment values' is set to 'Administrators' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.41](chapters/02-local-policies.md#rec-2-2-41) | Ensure 'Perform volume maintenance tasks' is set to 'Administrators' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.42](chapters/02-local-policies.md#rec-2-2-42) | Ensure 'Profile single process' is set to 'Administrators' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.43](chapters/02-local-policies.md#rec-2-2-43) | Ensure 'Profile system performance' is set to 'Administrators, NT SERVICE\WdiServiceHost' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.44](chapters/02-local-policies.md#rec-2-2-44) | Ensure 'Replace a process level token' is set to 'LOCAL SERVICE, NETWORK SERVICE' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.45](chapters/02-local-policies.md#rec-2-2-45) | Ensure 'Restore files and directories' is set to 'Administrators' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.46](chapters/02-local-policies.md#rec-2-2-46) | Ensure 'Shut down the system' is set to 'Administrators' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.47](chapters/02-local-policies.md#rec-2-2-47) | Ensure 'Synchronize directory service data' is set to 'No One' (DC only) | Automated | Level 1 - Domain Controller |
| [2.2.48](chapters/02-local-policies.md#rec-2-2-48) | Ensure 'Take ownership of files or other objects' is set to 'Administrators' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.1.1](chapters/02-local-policies.md#rec-2-3-1-1) | Ensure 'Accounts: Guest account status' is set to 'Disabled' (MS only) | Automated | Level 1 - Member Server |
| [2.3.1.2](chapters/02-local-policies.md#rec-2-3-1-2) | Ensure 'Accounts: Limit local account use of blank passwords to console logon only' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.1.3](chapters/02-local-policies.md#rec-2-3-1-3) | Configure 'Accounts: Rename administrator account' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.1.4](chapters/02-local-policies.md#rec-2-3-1-4) | Configure 'Accounts: Rename guest account' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.2.1](chapters/02-local-policies.md#rec-2-3-2-1) | Ensure 'Audit: Force audit policy subcategory settings (Windows Vista or later) to override audit policy category settings' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.2.2](chapters/02-local-policies.md#rec-2-3-2-2) | Ensure 'Audit: Shut down system immediately if unable to log security audits' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.4.1](chapters/02-local-policies.md#rec-2-3-4-1) | Ensure 'Devices: Prevent users from installing printer drivers' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.5.1](chapters/02-local-policies.md#rec-2-3-5-1) | Ensure 'Domain controller: Allow server operators to schedule tasks' is set to 'Disabled' (DC only) | Automated | Level 1 - Domain Controller |
| [2.3.5.2](chapters/02-local-policies.md#rec-2-3-5-2) | Ensure 'Domain controller: Allow vulnerable Netlogon secure channel connections' is set to 'Not Configured' (DC Only) | Automated | Level 1 - Domain Controller |
| [2.3.5.3](chapters/02-local-policies.md#rec-2-3-5-3) | Ensure 'Domain controller: LDAP server channel binding token requirements' is set to 'Always' (DC Only) | Automated | Level 1 - Domain Controller |
| [2.3.5.4](chapters/02-local-policies.md#rec-2-3-5-4) | Ensure 'Domain controller: LDAP server signing requirements Enforcement' is set to 'Enabled' (DC only) | Automated | Level 1 - Domain Controller |
| [2.3.5.5](chapters/02-local-policies.md#rec-2-3-5-5) | Ensure 'Domain controller: Refuse machine account password changes' is set to 'Disabled' (DC only) | Automated | Level 1 - Domain Controller |
| [2.3.6.1](chapters/02-local-policies.md#rec-2-3-6-1) | Ensure 'Domain member: Digitally encrypt or sign secure channel data (always)' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.6.2](chapters/02-local-policies.md#rec-2-3-6-2) | Ensure 'Domain member: Digitally encrypt secure channel data (when possible)' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.6.3](chapters/02-local-policies.md#rec-2-3-6-3) | Ensure 'Domain member: Digitally sign secure channel data (when possible)' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.6.4](chapters/02-local-policies.md#rec-2-3-6-4) | Ensure 'Domain member: Disable machine account password changes' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.6.5](chapters/02-local-policies.md#rec-2-3-6-5) | Ensure 'Domain member: Maximum machine account password age' is set to '30 or fewer days, but not 0' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.6.6](chapters/02-local-policies.md#rec-2-3-6-6) | Ensure 'Domain member: Require strong (Windows 2000 or later) session key' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.7.1](chapters/02-local-policies.md#rec-2-3-7-1) | Ensure 'Interactive logon: Do not require CTRL+ALT+DEL' is set to 'Disabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [2.3.7.2](chapters/02-local-policies.md#rec-2-3-7-2) | Ensure 'Interactive logon: Don't display last signed-in' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.7.3](chapters/02-local-policies.md#rec-2-3-7-3) | Ensure 'Interactive logon: Machine inactivity limit' is set to '900 or fewer second(s), but not 0' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.7.4](chapters/02-local-policies.md#rec-2-3-7-4) | Configure 'Interactive logon: Message text for users attempting to log on' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.7.5](chapters/02-local-policies.md#rec-2-3-7-5) | Configure 'Interactive logon: Message title for users attempting to log on' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.7.6](chapters/02-local-policies.md#rec-2-3-7-6) | Ensure 'Interactive logon: Number of previous logons to cache (in case domain controller is not available)' is set to '4 or fewer logon(s)' (MS only) | Automated | Level 2 - Member Server |
| [2.3.7.7](chapters/02-local-policies.md#rec-2-3-7-7) | Ensure 'Interactive logon: Prompt user to change password before expiration' is set to 'between 5 and 14 days' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.7.8](chapters/02-local-policies.md#rec-2-3-7-8) | Ensure 'Interactive logon: Require Domain Controller Authentication to unlock workstation' is set to 'Enabled' (MS only) | Automated | Level 1 - Member Server |
| [2.3.7.9](chapters/02-local-policies.md#rec-2-3-7-9) | Ensure 'Interactive logon: Smart card removal behavior' is set to 'Lock Workstation' or higher | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.8.1](chapters/02-local-policies.md#rec-2-3-8-1) | Ensure 'Microsoft network client: Digitally sign communications (always)' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.8.2](chapters/02-local-policies.md#rec-2-3-8-2) | Ensure 'Microsoft network client: Send unencrypted password to third-party SMB servers' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.9.1](chapters/02-local-policies.md#rec-2-3-9-1) | Ensure 'Microsoft network server: Amount of idle time required before suspending session' is set to '15 or fewer minute(s)' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.9.2](chapters/02-local-policies.md#rec-2-3-9-2) | Ensure 'Microsoft network server: Digitally sign communications (always)' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.9.3](chapters/02-local-policies.md#rec-2-3-9-3) | Ensure 'Microsoft network server: Disconnect clients when logon hours expire' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.9.4](chapters/02-local-policies.md#rec-2-3-9-4) | Ensure 'Microsoft network server: Server SPN target name validation level' is set to 'Accept if provided by client' or higher (MS only) | Automated | Level 1 - Member Server |
| [2.3.10.1](chapters/02-local-policies.md#rec-2-3-10-1) | Ensure 'Network access: Allow anonymous SID/Name translation' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.10.2](chapters/02-local-policies.md#rec-2-3-10-2) | Ensure 'Network access: Do not allow anonymous enumeration of SAM accounts' is set to 'Enabled' (MS only) | Automated | Level 1 - Member Server |
| [2.3.10.3](chapters/02-local-policies.md#rec-2-3-10-3) | Ensure 'Network access: Do not allow anonymous enumeration of SAM accounts and shares' is set to 'Enabled' (MS only) | Automated | Level 1 - Member Server |
| [2.3.10.4](chapters/02-local-policies.md#rec-2-3-10-4) | Ensure 'Network access: Do not allow storage of passwords and credentials for network authentication' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [2.3.10.5](chapters/02-local-policies.md#rec-2-3-10-5) | Ensure 'Network access: Let Everyone permissions apply to anonymous users' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.10.6](chapters/02-local-policies.md#rec-2-3-10-6) | Ensure 'Network access: Named Pipes that can be accessed anonymously' is configured (DC only) | Automated | Level 1 - Domain Controller |
| [2.3.10.7](chapters/02-local-policies.md#rec-2-3-10-7) | Ensure 'Network access: Named Pipes that can be accessed anonymously' is configured (MS only) | Automated | Level 1 - Member Server |
| [2.3.10.8](chapters/02-local-policies.md#rec-2-3-10-8) | Ensure 'Network access: Remotely accessible registry paths' is configured | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.10.9](chapters/02-local-policies.md#rec-2-3-10-9) | Ensure 'Network access: Remotely accessible registry paths and sub-paths' is configured | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.10.10](chapters/02-local-policies.md#rec-2-3-10-10) | Ensure 'Network access: Restrict anonymous access to Named Pipes and Shares' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.10.11](chapters/02-local-policies.md#rec-2-3-10-11) | Ensure 'Network access: Restrict clients allowed to make remote calls to SAM' is set to 'Administrators: Remote Access: Allow' (MS only) | Automated | Level 1 - Member Server |
| [2.3.10.12](chapters/02-local-policies.md#rec-2-3-10-12) | Ensure 'Network access: Shares that can be accessed anonymously' is set to 'None' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.10.13](chapters/02-local-policies.md#rec-2-3-10-13) | Ensure 'Network access: Sharing and security model for local accounts' is set to 'Classic - local users authenticate as themselves' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.11.1](chapters/02-local-policies.md#rec-2-3-11-1) | Ensure 'Network security: Allow Local System to use computer identity for NTLM' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.11.2](chapters/02-local-policies.md#rec-2-3-11-2) | Ensure 'Network security: Allow LocalSystem NULL session fallback' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.11.3](chapters/02-local-policies.md#rec-2-3-11-3) | Ensure 'Network Security: Allow PKU2U authentication requests to this computer to use online identities' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.11.4](chapters/02-local-policies.md#rec-2-3-11-4) | Ensure 'Network security: Configure encryption types allowed for Kerberos' is set to 'AES128_HMAC_SHA1, AES256_HMAC_SHA1, Future encryption types' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.11.5](chapters/02-local-policies.md#rec-2-3-11-5) | Ensure 'Network security: Force logoff when logon hours expire' is set to 'Enabled' | Manual | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.11.6](chapters/02-local-policies.md#rec-2-3-11-6) | Ensure 'Network security: LAN Manager authentication level' is set to 'Send NTLMv2 response only. Refuse LM & NTLM' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.11.7](chapters/02-local-policies.md#rec-2-3-11-7) | Ensure 'Network security: LDAP client encryption requirements' is set to 'Negotiate sealing' or higher | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.11.8](chapters/02-local-policies.md#rec-2-3-11-8) | Ensure 'Network security: LDAP client signing requirements' is set to 'Negotiate signing' or higher | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.11.9](chapters/02-local-policies.md#rec-2-3-11-9) | Ensure 'Network security: Minimum session security for NTLM SSP based (including secure RPC) clients' is set to 'Require NTLMv2 session security, Require 128-bit encryption' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.11.10](chapters/02-local-policies.md#rec-2-3-11-10) | Ensure 'Network security: Minimum session security for NTLM SSP based (including secure RPC) servers' is set to 'Require NTLMv2 session security, Require 128-bit encryption' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.11.11](chapters/02-local-policies.md#rec-2-3-11-11) | Ensure 'Network security: Restrict NTLM: Audit Incoming NTLM Traffic' is set to 'Enable auditing for all accounts' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.11.12](chapters/02-local-policies.md#rec-2-3-11-12) | Ensure 'Network security: Restrict NTLM: Audit NTLM authentication in this domain' is set to 'Enable all' (DC only) | Automated | Level 1 - Domain Controller |
| [2.3.11.13](chapters/02-local-policies.md#rec-2-3-11-13) | Ensure 'Network security: Restrict NTLM: Outgoing NTLM traffic to remote servers' is set to 'Audit all' or higher | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.13.1](chapters/02-local-policies.md#rec-2-3-13-1) | Ensure 'Shutdown: Allow system to be shut down without having to log on' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.15.1](chapters/02-local-policies.md#rec-2-3-15-1) | Ensure 'System objects: Require case insensitivity for non-Windows subsystems' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.15.2](chapters/02-local-policies.md#rec-2-3-15-2) | Ensure 'System objects: Strengthen default permissions of internal system objects (e.g. Symbolic Links)' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.17.1](chapters/02-local-policies.md#rec-2-3-17-1) | Ensure 'User Account Control: Admin Approval Mode for the Built-in Administrator account' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.17.2](chapters/02-local-policies.md#rec-2-3-17-2) | Ensure 'User Account Control: Behavior of the elevation prompt for administrators in Admin Approval Mode' is set to 'Prompt for consent on the secure desktop' or higher | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.17.3](chapters/02-local-policies.md#rec-2-3-17-3) | Ensure 'User Account Control: Behavior of the elevation prompt for standard users' is set to 'Automatically deny elevation requests' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.17.4](chapters/02-local-policies.md#rec-2-3-17-4) | Ensure 'User Account Control: Detect application installations and prompt for elevation' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.17.5](chapters/02-local-policies.md#rec-2-3-17-5) | Ensure 'User Account Control: Only elevate UIAccess applications that are installed in secure locations' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.17.6](chapters/02-local-policies.md#rec-2-3-17-6) | Ensure 'User Account Control: Run all administrators in Admin Approval Mode' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.17.7](chapters/02-local-policies.md#rec-2-3-17-7) | Ensure 'User Account Control: Switch to the secure desktop when prompting for elevation' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.17.8](chapters/02-local-policies.md#rec-2-3-17-8) | Ensure 'User Account Control: Virtualize file and registry write failures to per-user locations' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [5.1](chapters/05-system-services.md#rec-5-1) | Ensure 'Print Spooler (Spooler)' is set to 'Disabled' (DC only) | Automated | Level 1 - Domain Controller |
| [5.2](chapters/05-system-services.md#rec-5-2) | Ensure 'Print Spooler (Spooler)' is set to 'Disabled' (MS only) | Automated | Level 2 - Member Server |
| [9.1.1](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-1-1) | Ensure 'Windows Firewall: Domain: Firewall state' is set to 'On (recommended)' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.1.2](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-1-2) | Ensure 'Windows Firewall: Domain: Inbound connections' is set to 'Block (default)' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.1.3](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-1-3) | Ensure 'Windows Firewall: Domain: Settings: Display a notification' is set to 'No' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.1.4](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-1-4) | Ensure 'Windows Firewall: Domain: Logging: Name' is configured | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.1.5](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-1-5) | Ensure 'Windows Firewall: Domain: Logging: Size limit (KB)' is set to '16,384 KB or greater' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.1.6](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-1-6) | Ensure 'Windows Firewall: Domain: Logging: Log dropped packets' is set to 'Yes' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.1.7](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-1-7) | Ensure 'Windows Firewall: Domain: Logging: Log successful connections' is set to 'Yes' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.2.1](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-2-1) | Ensure 'Windows Firewall: Private: Firewall state' is set to 'On (recommended)' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.2.2](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-2-2) | Ensure 'Windows Firewall: Private: Inbound connections' is set to 'Block (default)' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.2.3](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-2-3) | Ensure 'Windows Firewall: Private: Settings: Display a notification' is set to 'No' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.2.4](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-2-4) | Ensure 'Windows Firewall: Private: Logging: Name' is configured | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.2.5](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-2-5) | Ensure 'Windows Firewall: Private: Logging: Size limit (KB)' is set to '16,384 KB or greater' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.2.6](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-2-6) | Ensure 'Windows Firewall: Private: Logging: Log dropped packets' is set to 'Yes' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.2.7](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-2-7) | Ensure 'Windows Firewall: Private: Logging: Log successful connections' is set to 'Yes' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.3.1](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-3-1) | Ensure 'Windows Firewall: Public: Firewall state' is set to 'On (recommended)' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.3.2](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-3-2) | Ensure 'Windows Firewall: Public: Inbound connections' is set to 'Block (default)' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.3.3](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-3-3) | Ensure 'Windows Firewall: Public: Settings: Display a notification' is set to 'No' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.3.4](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-3-4) | Ensure 'Windows Firewall: Public: Settings: Apply local firewall rules' is set to 'No' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.3.5](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-3-5) | Ensure 'Windows Firewall: Public: Settings: Apply local connection security rules' is set to 'No' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.3.6](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-3-6) | Ensure 'Windows Firewall: Public: Logging: Name' is configured | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.3.7](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-3-7) | Ensure 'Windows Firewall: Public: Logging: Size limit (KB)' is set to '16,384 KB or greater' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.3.8](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-3-8) | Ensure 'Windows Firewall: Public: Logging: Log dropped packets' is set to 'Yes' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.3.9](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-3-9) | Ensure 'Windows Firewall: Public: Logging: Log successful connections' is set to 'Yes' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.1.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-1-1) | Ensure 'Audit Credential Validation' is set to 'Success and Failure' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.1.2](chapters/17-advanced-audit-policy-configuration.md#rec-17-1-2) | Ensure 'Audit Kerberos Authentication Service' is set to 'Success and Failure' (DC Only) | Automated | Level 1 - Domain Controller |
| [17.1.3](chapters/17-advanced-audit-policy-configuration.md#rec-17-1-3) | Ensure 'Audit Kerberos Service Ticket Operations' is set to 'Success and Failure' (DC Only) | Automated | Level 1 - Domain Controller |
| [17.2.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-2-1) | Ensure 'Audit Application Group Management' is set to 'Success and Failure' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.2.2](chapters/17-advanced-audit-policy-configuration.md#rec-17-2-2) | Ensure 'Audit Computer Account Management' is set to include 'Success' (DC only) | Automated | Level 1 - Domain Controller |
| [17.2.3](chapters/17-advanced-audit-policy-configuration.md#rec-17-2-3) | Ensure 'Audit Distribution Group Management' is set to include 'Success' (DC only) | Automated | Level 1 - Domain Controller |
| [17.2.4](chapters/17-advanced-audit-policy-configuration.md#rec-17-2-4) | Ensure 'Audit Other Account Management Events' is set to include 'Success' (DC only) | Automated | Level 1 - Domain Controller |
| [17.2.5](chapters/17-advanced-audit-policy-configuration.md#rec-17-2-5) | Ensure 'Audit Security Group Management' is set to include 'Success' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.2.6](chapters/17-advanced-audit-policy-configuration.md#rec-17-2-6) | Ensure 'Audit User Account Management' is set to 'Success and Failure' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.3.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-3-1) | Ensure 'Audit PNP Activity' is set to include 'Success' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.3.2](chapters/17-advanced-audit-policy-configuration.md#rec-17-3-2) | Ensure 'Audit Process Creation' is set to include 'Success' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.4.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-4-1) | Ensure 'Audit Directory Service Access' is set to include 'Failure' (DC only) | Automated | Level 1 - Domain Controller |
| [17.4.2](chapters/17-advanced-audit-policy-configuration.md#rec-17-4-2) | Ensure 'Audit Directory Service Changes' is set to include 'Success' (DC only) | Automated | Level 1 - Domain Controller |
| [17.5.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-5-1) | Ensure 'Audit Account Lockout' is set to include 'Failure' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.5.2](chapters/17-advanced-audit-policy-configuration.md#rec-17-5-2) | Ensure 'Audit Group Membership' is set to include 'Success' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.5.3](chapters/17-advanced-audit-policy-configuration.md#rec-17-5-3) | Ensure 'Audit Logoff' is set to include 'Success' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.5.4](chapters/17-advanced-audit-policy-configuration.md#rec-17-5-4) | Ensure 'Audit Logon' is set to 'Success and Failure' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.5.5](chapters/17-advanced-audit-policy-configuration.md#rec-17-5-5) | Ensure 'Audit Other Logon/Logoff Events' is set to 'Success and Failure' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.5.6](chapters/17-advanced-audit-policy-configuration.md#rec-17-5-6) | Ensure 'Audit Special Logon' is set to include 'Success' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.6.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-6-1) | Ensure 'Audit Detailed File Share' is set to include 'Failure' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.6.2](chapters/17-advanced-audit-policy-configuration.md#rec-17-6-2) | Ensure 'Audit File Share' is set to 'Success and Failure' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.6.3](chapters/17-advanced-audit-policy-configuration.md#rec-17-6-3) | Ensure 'Audit Other Object Access Events' is set to 'Success and Failure' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.6.4](chapters/17-advanced-audit-policy-configuration.md#rec-17-6-4) | Ensure 'Audit Removable Storage' is set to 'Success and Failure' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.7.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-7-1) | Ensure 'Audit Audit Policy Change' is set to include 'Success' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.7.2](chapters/17-advanced-audit-policy-configuration.md#rec-17-7-2) | Ensure 'Audit Authentication Policy Change' is set to include 'Success' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.7.3](chapters/17-advanced-audit-policy-configuration.md#rec-17-7-3) | Ensure 'Audit Authorization Policy Change' is set to include 'Success' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.7.4](chapters/17-advanced-audit-policy-configuration.md#rec-17-7-4) | Ensure 'Audit MPSSVC Rule-Level Policy Change' is set to 'Success and Failure' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.7.5](chapters/17-advanced-audit-policy-configuration.md#rec-17-7-5) | Ensure 'Audit Other Policy Change Events' is set to include 'Failure' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.8.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-8-1) | Ensure 'Audit Sensitive Privilege Use' is set to 'Success' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.9.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-9-1) | Ensure 'Audit IPsec Driver' is set to 'Success and Failure' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.9.2](chapters/17-advanced-audit-policy-configuration.md#rec-17-9-2) | Ensure 'Audit Other System Events' is set to 'Success and Failure' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.9.3](chapters/17-advanced-audit-policy-configuration.md#rec-17-9-3) | Ensure 'Audit Security State Change' is set to include 'Success' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.9.4](chapters/17-advanced-audit-policy-configuration.md#rec-17-9-4) | Ensure 'Audit Security System Extension' is set to include 'Success' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.9.5](chapters/17-advanced-audit-policy-configuration.md#rec-17-9-5) | Ensure 'Audit System Integrity' is set to 'Success and Failure' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.1.1.1](chapters/18-administrative-templates-computer-part1.md#rec-18-1-1-1) | Ensure 'Prevent enabling lock screen camera' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.1.1.2](chapters/18-administrative-templates-computer-part1.md#rec-18-1-1-2) | Ensure 'Prevent enabling lock screen slide show' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.1.2.2](chapters/18-administrative-templates-computer-part1.md#rec-18-1-2-2) | Ensure 'Allow users to enable online speech recognition services' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.1.3](chapters/18-administrative-templates-computer-part1.md#rec-18-1-3) | Ensure 'Allow Online Tips' is set to 'Disabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.4.1](chapters/18-administrative-templates-computer-part1.md#rec-18-4-1) | Ensure 'Apply UAC restrictions to local accounts on network logons' is set to 'Enabled' (MS only) | Automated | Level 1 - Member Server |
| [18.4.2](chapters/18-administrative-templates-computer-part1.md#rec-18-4-2) | Ensure 'Configure SMB v1 client driver' is set to 'Enabled: Disable driver (recommended)' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.4.3](chapters/18-administrative-templates-computer-part1.md#rec-18-4-3) | Ensure 'Configure SMB v1 server' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.4.4](chapters/18-administrative-templates-computer-part1.md#rec-18-4-4) | Ensure 'Enable Certificate Padding' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.4.5](chapters/18-administrative-templates-computer-part1.md#rec-18-4-5) | Ensure 'Enable Structured Exception Handling Overwrite Protection (SEHOP)' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.4.6](chapters/18-administrative-templates-computer-part1.md#rec-18-4-6) | Ensure 'NetBT NodeType configuration' is set to 'Enabled: P-node (recommended)' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [18.5.1](chapters/18-administrative-templates-computer-part1.md#rec-18-5-1) | Ensure 'MSS: (AutoAdminLogon) Enable Automatic Logon' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.5.2](chapters/18-administrative-templates-computer-part1.md#rec-18-5-2) | Ensure 'MSS: (DisableIPSourceRouting IPv6) IP source routing protection level' is set to 'Enabled: Highest protection, source routing is completely disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.5.3](chapters/18-administrative-templates-computer-part1.md#rec-18-5-3) | Ensure 'MSS: (DisableIPSourceRouting) IP source routing protection level' is set to 'Enabled: Highest protection, source routing is completely disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.5.4](chapters/18-administrative-templates-computer-part1.md#rec-18-5-4) | Ensure 'MSS: (EnableICMPRedirect) Allow ICMP redirects to override OSPF generated routes' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.5.5](chapters/18-administrative-templates-computer-part1.md#rec-18-5-5) | Ensure 'MSS: (KeepAliveTime) How often keep-alive packets are sent in milliseconds' is set to 'Enabled: 300,000 or 5 minutes' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.5.6](chapters/18-administrative-templates-computer-part1.md#rec-18-5-6) | Ensure 'MSS: (NoNameReleaseOnDemand) Allow the computer to ignore NetBIOS name release requests except from WINS servers' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.5.7](chapters/18-administrative-templates-computer-part1.md#rec-18-5-7) | Ensure 'MSS: (PerformRouterDiscovery) Allow IRDP to detect and configure Default Gateway addresses' is set to 'Disabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.5.8](chapters/18-administrative-templates-computer-part1.md#rec-18-5-8) | Ensure 'MSS: (SafeDllSearchMode) Enable Safe DLL search mode' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.5.9](chapters/18-administrative-templates-computer-part1.md#rec-18-5-9) | Ensure 'MSS: (TcpMaxDataRetransmissions IPv6) How many times unacknowledged data is retransmitted' is set to 'Enabled: 3' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.5.10](chapters/18-administrative-templates-computer-part1.md#rec-18-5-10) | Ensure 'MSS: (TcpMaxDataRetransmissions) How many times unacknowledged data is retransmitted' is set to 'Enabled: 3' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.5.11](chapters/18-administrative-templates-computer-part1.md#rec-18-5-11) | Ensure 'MSS: (WarningLevel) Percentage threshold for the security event log at which the system will generate a warning' is set to 'Enabled: 90% or less' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.6.4.1](chapters/18-administrative-templates-computer-part1.md#rec-18-6-4-1) | Ensure 'Configure multicast DNS (mDNS) protocol' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.6.4.2](chapters/18-administrative-templates-computer-part1.md#rec-18-6-4-2) | Ensure 'Configure NetBIOS settings' is set to 'Enabled: Disable NetBIOS name resolution on public networks' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.6.4.3](chapters/18-administrative-templates-computer-part1.md#rec-18-6-4-3) | Ensure 'Turn off default IPv6 DNS Servers' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.6.4.4](chapters/18-administrative-templates-computer-part1.md#rec-18-6-4-4) | Ensure 'Turn off multicast name resolution' is set to 'Enabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [18.6.5.1](chapters/18-administrative-templates-computer-part1.md#rec-18-6-5-1) | Ensure 'Enable Font Providers' is set to 'Disabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.6.7.1](chapters/18-administrative-templates-computer-part1.md#rec-18-6-7-1) | Ensure 'Audit client does not support encryption' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.6.7.2](chapters/18-administrative-templates-computer-part1.md#rec-18-6-7-2) | Ensure 'Audit client does not support signing' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.6.7.3](chapters/18-administrative-templates-computer-part1.md#rec-18-6-7-3) | Ensure 'Audit insecure guest logon' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.6.7.4](chapters/18-administrative-templates-computer-part1.md#rec-18-6-7-4) | Ensure 'Enable authentication rate limiter' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.6.7.5](chapters/18-administrative-templates-computer-part1.md#rec-18-6-7-5) | Ensure 'Enable remote mailslots' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.6.7.6](chapters/18-administrative-templates-computer-part1.md#rec-18-6-7-6) | Ensure 'Mandate the minimum version of SMB' is set to 'Enabled: 3.1.1' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.6.7.7](chapters/18-administrative-templates-computer-part1.md#rec-18-6-7-7) | Ensure 'Set authentication rate limiter delay (milliseconds)' is set to 'Enabled: 2000' or more | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.6.8.1](chapters/18-administrative-templates-computer-part1.md#rec-18-6-8-1) | Ensure 'Audit insecure guest logon' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.6.8.2](chapters/18-administrative-templates-computer-part1.md#rec-18-6-8-2) | Ensure 'Audit server does not support encryption' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.6.8.3](chapters/18-administrative-templates-computer-part1.md#rec-18-6-8-3) | Ensure 'Audit server does not support signing' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.6.8.4](chapters/18-administrative-templates-computer-part1.md#rec-18-6-8-4) | Ensure 'Enable insecure guest logons' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.6.8.5](chapters/18-administrative-templates-computer-part1.md#rec-18-6-8-5) | Ensure 'Enable remote mailslots' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.6.8.6](chapters/18-administrative-templates-computer-part1.md#rec-18-6-8-6) | Ensure 'Mandate the minimum version of SMB' is set to 'Enabled: 3.1.1' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.6.8.7](chapters/18-administrative-templates-computer-part1.md#rec-18-6-8-7) | Ensure 'Require Encryption' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.6.9.1](chapters/18-administrative-templates-computer-part1.md#rec-18-6-9-1) | Ensure 'Turn on Mapper I/O (LLTDIO) driver' is set to 'Disabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.6.9.2](chapters/18-administrative-templates-computer-part1.md#rec-18-6-9-2) | Ensure 'Turn on Responder (RSPNDR) driver' is set to 'Disabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.6.10.2](chapters/18-administrative-templates-computer-part1.md#rec-18-6-10-2) | Ensure 'Turn off Microsoft Peer-to-Peer Networking Services' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.6.11.2](chapters/18-administrative-templates-computer-part1.md#rec-18-6-11-2) | Ensure 'Prohibit installation and configuration of Network Bridge on your DNS domain network' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.6.11.3](chapters/18-administrative-templates-computer-part1.md#rec-18-6-11-3) | Ensure 'Prohibit use of Internet Connection Sharing on your DNS domain network' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.6.11.4](chapters/18-administrative-templates-computer-part1.md#rec-18-6-11-4) | Ensure 'Require domain users to elevate when setting a network's location' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.6.14.1](chapters/18-administrative-templates-computer-part1.md#rec-18-6-14-1) | Ensure 'Hardened UNC Paths' is set to 'Enabled, with "Require Mutual Authentication", "Require Integrity", and "Require Privacy" set for all NETLOGON and SYSVOL shares' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.6.19.2.1](chapters/18-administrative-templates-computer-part1.md#rec-18-6-19-2-1) | Disable IPv6 (Ensure TCPIP6 Parameter 'DisabledComponents' is set to '0xff (255)') | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.6.20.1](chapters/18-administrative-templates-computer-part1.md#rec-18-6-20-1) | Ensure 'Configuration of wireless settings using Windows Connect Now' is set to 'Disabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.6.20.2](chapters/18-administrative-templates-computer-part1.md#rec-18-6-20-2) | Ensure 'Prohibit access of the Windows Connect Now wizards' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.6.21.1](chapters/18-administrative-templates-computer-part1.md#rec-18-6-21-1) | Ensure 'Minimize the number of simultaneous connections to the Internet or a Windows Domain' is set to 'Enabled: 3 = Prevent Wi-Fi when on Ethernet' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.6.21.2](chapters/18-administrative-templates-computer-part1.md#rec-18-6-21-2) | Ensure 'Prohibit connection to non-domain networks when connected to domain authenticated network' is set to 'Enabled' (MS only) | Automated | Level 2 - Member Server |
| [18.7.1](chapters/18-administrative-templates-computer-part1.md#rec-18-7-1) | Ensure 'Allow Print Spooler to accept client connections' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.7.2](chapters/18-administrative-templates-computer-part1.md#rec-18-7-2) | Ensure 'Configure Redirection Guard' is set to 'Enabled: Redirection Guard Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.7.3](chapters/18-administrative-templates-computer-part1.md#rec-18-7-3) | Ensure 'Configure RPC connection settings: Protocol to use for outgoing RPC connections' is set to 'Enabled: RPC over TCP' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.7.4](chapters/18-administrative-templates-computer-part1.md#rec-18-7-4) | Ensure 'Configure RPC connection settings: Use authentication for outgoing RPC connections' is set to 'Enabled: Default' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.7.5](chapters/18-administrative-templates-computer-part1.md#rec-18-7-5) | Ensure 'Configure RPC listener settings: Protocols to allow for incoming RPC connections' is set to 'Enabled: RPC over TCP' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.7.6](chapters/18-administrative-templates-computer-part1.md#rec-18-7-6) | Ensure 'Configure RPC listener settings: Authentication protocol to use for incoming RPC connections:' is set to 'Enabled: Negotiate' or higher | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.7.7](chapters/18-administrative-templates-computer-part1.md#rec-18-7-7) | Ensure 'Configure RPC over TCP port' is set to 'Enabled: 0' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.7.8](chapters/18-administrative-templates-computer-part1.md#rec-18-7-8) | Ensure 'Configure RPC packet level privacy setting for incoming connections' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.7.9](chapters/18-administrative-templates-computer-part1.md#rec-18-7-9) | Ensure 'Configure Windows protected print' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.7.10](chapters/18-administrative-templates-computer-part1.md#rec-18-7-10) | Ensure 'Limits print driver installation to Administrators' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.7.11](chapters/18-administrative-templates-computer-part1.md#rec-18-7-11) | Ensure 'Manage processing of Queue-specific files' is set to 'Enabled: Limit Queue-specific files to Color profiles' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.7.12](chapters/18-administrative-templates-computer-part1.md#rec-18-7-12) | Ensure 'Point and Print Restrictions: When installing drivers for a new connection' is set to 'Enabled: Show warning and elevation prompt' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [18.7.13](chapters/18-administrative-templates-computer-part1.md#rec-18-7-13) | Ensure 'Point and Print Restrictions: When updating drivers for an existing connection' is set to 'Enabled: Show warning and elevation prompt' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [18.7.14](chapters/18-administrative-templates-computer-part1.md#rec-18-7-14) | Ensure 'Require IPPS for IPP printers' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.7.15](chapters/18-administrative-templates-computer-part1.md#rec-18-7-15) | Ensure 'Set TLS/SSL security policy for IPP printers: Disallow invalid certificate authority' is set to 'Enabled: Checked' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.7.16](chapters/18-administrative-templates-computer-part1.md#rec-18-7-16) | Ensure 'Set TLS/SSL security policy for IPP printers: Disallow non-server certificates' is set to 'Enabled: Checked' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.7.17](chapters/18-administrative-templates-computer-part1.md#rec-18-7-17) | Ensure 'Set TLS/SSL security policy for IPP printers: Disallow invalid certificate common name' is set to 'Enabled: Checked' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.7.18](chapters/18-administrative-templates-computer-part1.md#rec-18-7-18) | Ensure 'Set TLS/SSL security policy for IPP printers: Disallow invalid certificate date' is set to 'Enabled: Checked' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.8.1.1](chapters/18-administrative-templates-computer-part1.md#rec-18-8-1-1) | Ensure 'Turn off notifications network usage' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.9.3.1](chapters/18-administrative-templates-computer-part2.md#rec-18-9-3-1) | Ensure 'Include command line in process creation events' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.4.1](chapters/18-administrative-templates-computer-part2.md#rec-18-9-4-1) | Ensure 'Encryption Oracle Remediation' is set to 'Enabled: Force Updated Clients' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.4.2](chapters/18-administrative-templates-computer-part2.md#rec-18-9-4-2) | Ensure 'Remote host allows delegation of non-exportable credentials' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.5.1](chapters/18-administrative-templates-computer-part2.md#rec-18-9-5-1) | Ensure 'Turn On Virtualization Based Security' is set to 'Enabled' | Automated | Next Generation Windows Security - Domain Controller, Next Generation Windows Security - Member Server |
| [18.9.5.2](chapters/18-administrative-templates-computer-part2.md#rec-18-9-5-2) | Ensure 'Turn On Virtualization Based Security: Select Platform Security Level' is set to 'Secure Boot' or higher | Automated | Next Generation Windows Security - Domain Controller, Next Generation Windows Security - Member Server |
| [18.9.5.3](chapters/18-administrative-templates-computer-part2.md#rec-18-9-5-3) | Ensure 'Turn On Virtualization Based Security: Virtualization Based Protection of Code Integrity' is set to 'Enabled with UEFI lock' | Automated | Next Generation Windows Security - Domain Controller, Next Generation Windows Security - Member Server |
| [18.9.5.4](chapters/18-administrative-templates-computer-part2.md#rec-18-9-5-4) | Ensure 'Turn On Virtualization Based Security: Require UEFI Memory Attributes Table' is set to 'True (checked)' | Automated | Next Generation Windows Security - Domain Controller, Next Generation Windows Security - Member Server |
| [18.9.5.5](chapters/18-administrative-templates-computer-part2.md#rec-18-9-5-5) | Ensure 'Turn On Virtualization Based Security: Credential Guard Configuration' is set to 'Enabled with UEFI lock' (MS Only) | Automated | Next Generation Windows Security - Member Server |
| [18.9.5.6](chapters/18-administrative-templates-computer-part2.md#rec-18-9-5-6) | Ensure 'Turn On Virtualization Based Security: Credential Guard Configuration' is set to 'Disabled' (DC Only) | Automated | Next Generation Windows Security - Domain Controller |
| [18.9.5.7](chapters/18-administrative-templates-computer-part2.md#rec-18-9-5-7) | Ensure 'Turn On Virtualization Based Security: Secure Launch Configuration' is set to 'Enabled' | Automated | Next Generation Windows Security - Domain Controller, Next Generation Windows Security - Member Server |
| [18.9.7.2](chapters/18-administrative-templates-computer-part2.md#rec-18-9-7-2) | Ensure 'Prevent automatic download of applications associated with device metadata' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.13.1](chapters/18-administrative-templates-computer-part2.md#rec-18-9-13-1) | Ensure 'Boot-Start Driver Initialization Policy' is set to 'Enabled: Good, unknown and bad but critical' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.17.1](chapters/18-administrative-templates-computer-part2.md#rec-18-9-17-1) | Ensure 'Enable / disable CLFS logfile authentication' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.19.2](chapters/18-administrative-templates-computer-part2.md#rec-18-9-19-2) | Ensure 'Configure security policy processing: Do not apply during periodic background processing' is set to 'Enabled: FALSE' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.19.3](chapters/18-administrative-templates-computer-part2.md#rec-18-9-19-3) | Ensure 'Configure security policy processing: Process even if the Group Policy objects have not changed' is set to 'Enabled: TRUE' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.19.4](chapters/18-administrative-templates-computer-part2.md#rec-18-9-19-4) | Ensure 'Continue experiences on this device' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.19.5](chapters/18-administrative-templates-computer-part2.md#rec-18-9-19-5) | Ensure 'Turn off background refresh of Group Policy' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.20.1.1](chapters/18-administrative-templates-computer-part2.md#rec-18-9-20-1-1) | Ensure 'Turn off downloading of print drivers over HTTP' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.20.1.2](chapters/18-administrative-templates-computer-part2.md#rec-18-9-20-1-2) | Ensure 'Turn off handwriting personalization data sharing' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.9.20.1.3](chapters/18-administrative-templates-computer-part2.md#rec-18-9-20-1-3) | Ensure 'Turn off handwriting recognition error reporting' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.9.20.1.4](chapters/18-administrative-templates-computer-part2.md#rec-18-9-20-1-4) | Ensure 'Turn off Internet Connection Wizard if URL connection is referring to Microsoft.com' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.9.20.1.5](chapters/18-administrative-templates-computer-part2.md#rec-18-9-20-1-5) | Ensure 'Turn off Internet download for Web publishing and online ordering wizards' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.20.1.6](chapters/18-administrative-templates-computer-part2.md#rec-18-9-20-1-6) | Ensure 'Turn off printing over HTTP' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.9.20.1.7](chapters/18-administrative-templates-computer-part2.md#rec-18-9-20-1-7) | Ensure 'Turn off Registration if URL connection is referring to Microsoft.com' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.9.20.1.8](chapters/18-administrative-templates-computer-part2.md#rec-18-9-20-1-8) | Ensure 'Turn off Search Companion content file updates' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.9.20.1.9](chapters/18-administrative-templates-computer-part2.md#rec-18-9-20-1-9) | Ensure 'Turn off the "Order Prints" picture task' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.9.20.1.10](chapters/18-administrative-templates-computer-part2.md#rec-18-9-20-1-10) | Ensure 'Turn off the "Publish to Web" task for files and folders' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.9.20.1.11](chapters/18-administrative-templates-computer-part2.md#rec-18-9-20-1-11) | Ensure 'Turn off the Windows Messenger Customer Experience Improvement Program' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.9.20.1.12](chapters/18-administrative-templates-computer-part2.md#rec-18-9-20-1-12) | Ensure 'Turn off Windows Customer Experience Improvement Program' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.9.20.1.13](chapters/18-administrative-templates-computer-part2.md#rec-18-9-20-1-13) | Ensure 'Turn off Windows Error Reporting' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.9.23.1](chapters/18-administrative-templates-computer-part2.md#rec-18-9-23-1) | Ensure 'Support device authentication using certificate' is set to 'Enabled: Automatic' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.9.24.1](chapters/18-administrative-templates-computer-part2.md#rec-18-9-24-1) | Ensure 'Enumeration policy for external devices incompatible with Kernel DMA Protection' is set to 'Enabled: Block All' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.26.1](chapters/18-administrative-templates-computer-part2.md#rec-18-9-26-1) | Ensure 'Configure password backup directory' is set to 'Enabled: Active Directory' or 'Enabled: Azure Active Directory' (MS only) | Automated | Level 1 - Member Server |
| [18.9.26.2](chapters/18-administrative-templates-computer-part2.md#rec-18-9-26-2) | Ensure 'Do not allow password expiration time longer than required by policy' is set to 'Enabled' (MS only) | Automated | Level 1 - Member Server |
| [18.9.26.3](chapters/18-administrative-templates-computer-part2.md#rec-18-9-26-3) | Ensure 'Enable password encryption' is set to 'Enabled' (MS only) | Automated | Level 1 - Member Server |
| [18.9.26.4](chapters/18-administrative-templates-computer-part2.md#rec-18-9-26-4) | Ensure 'Password Settings: Password Complexity' is set to 'Enabled: Large letters + small letters + numbers + specials' or higher (MS only) | Automated | Level 1 - Member Server |
| [18.9.26.5](chapters/18-administrative-templates-computer-part2.md#rec-18-9-26-5) | Ensure 'Password Settings: Password Length' is set to 'Enabled: 15 or more' (MS only) | Automated | Level 1 - Member Server |
| [18.9.26.6](chapters/18-administrative-templates-computer-part2.md#rec-18-9-26-6) | Ensure 'Password Settings: Password Age (Days)' is set to 'Enabled: 30 or fewer' (MS only) | Automated | Level 1 - Member Server |
| [18.9.26.7](chapters/18-administrative-templates-computer-part2.md#rec-18-9-26-7) | Ensure 'Post-authentication actions: Grace period (hours)' is set to 'Enabled: 8 or fewer hours, but not 0' (MS only) | Automated | Level 1 - Member Server |
| [18.9.26.8](chapters/18-administrative-templates-computer-part2.md#rec-18-9-26-8) | Ensure 'Post-authentication actions: Actions' is set to 'Enabled: Reset the password and logoff the managed account' or higher (MS only) | Automated | Level 1 - Member Server |
| [18.9.27.1](chapters/18-administrative-templates-computer-part2.md#rec-18-9-27-1) | Ensure 'Allow Custom SSPs and APs to be loaded into LSASS' is set to 'Disabled' (DC only) | Automated | Level 1 - Domain Controller |
| [18.9.27.2](chapters/18-administrative-templates-computer-part2.md#rec-18-9-27-2) | Ensure 'Configures LSASS to run as a protected process' is set to 'Enabled: Enabled with UEFI Lock' | Automated | Next Generation Windows Security - Domain Controller, Next Generation Windows Security - Member Server |
| [18.9.28.1](chapters/18-administrative-templates-computer-part2.md#rec-18-9-28-1) | Ensure 'Disallow copying of user input methods to the system account for sign-in' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.9.29.1](chapters/18-administrative-templates-computer-part2.md#rec-18-9-29-1) | Ensure 'Block user from showing account details on sign-in' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.29.2](chapters/18-administrative-templates-computer-part2.md#rec-18-9-29-2) | Ensure 'Do not display network selection UI' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.29.3](chapters/18-administrative-templates-computer-part2.md#rec-18-9-29-3) | Ensure 'Do not enumerate connected users on domain- joined computers' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.29.4](chapters/18-administrative-templates-computer-part2.md#rec-18-9-29-4) | Ensure 'Enumerate local users on domain-joined computers' is set to 'Disabled' (MS only) | Automated | Level 1 - Member Server |
| [18.9.29.5](chapters/18-administrative-templates-computer-part2.md#rec-18-9-29-5) | Ensure 'Turn off app notifications on the lock screen' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.29.6](chapters/18-administrative-templates-computer-part2.md#rec-18-9-29-6) | Ensure 'Turn on convenience PIN sign-in' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.31.1.1](chapters/18-administrative-templates-computer-part2.md#rec-18-9-31-1-1) | Ensure 'Block NetBIOS-based discovery for domain controller location' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.33.1](chapters/18-administrative-templates-computer-part2.md#rec-18-9-33-1) | Ensure 'Allow Clipboard synchronization across devices' is set to 'Disabled' | Automated | Level 2 - Member Server, Level 2 - Domain Controller |
| [18.9.33.2](chapters/18-administrative-templates-computer-part2.md#rec-18-9-33-2) | Ensure 'Allow upload of User Activities' is set to 'Disabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.9.35.6.1](chapters/18-administrative-templates-computer-part2.md#rec-18-9-35-6-1) | Ensure 'Allow network connectivity during connected- standby (on battery)' is set to 'Disabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.9.35.6.2](chapters/18-administrative-templates-computer-part2.md#rec-18-9-35-6-2) | Ensure 'Allow network connectivity during connected- standby (plugged in)' is set to 'Disabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.9.35.6.3](chapters/18-administrative-templates-computer-part2.md#rec-18-9-35-6-3) | Ensure 'Require a password when a computer wakes (on battery)' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.35.6.4](chapters/18-administrative-templates-computer-part2.md#rec-18-9-35-6-4) | Ensure 'Require a password when a computer wakes (plugged in)' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.37.1](chapters/18-administrative-templates-computer-part2.md#rec-18-9-37-1) | Ensure 'Configure Offer Remote Assistance' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.37.2](chapters/18-administrative-templates-computer-part2.md#rec-18-9-37-2) | Ensure 'Configure Solicited Remote Assistance' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.38.1](chapters/18-administrative-templates-computer-part2.md#rec-18-9-38-1) | Ensure 'Enable RPC Endpoint Mapper Client Authentication' is set to 'Enabled' (MS only) | Automated | Level 1 - Member Server |
| [18.9.38.2](chapters/18-administrative-templates-computer-part2.md#rec-18-9-38-2) | Ensure 'Restrict Unauthenticated RPC clients' is set to 'Enabled: Authenticated' (MS only) | Automated | Level 2 - Member Server |
| [18.9.41.1](chapters/18-administrative-templates-computer-part2.md#rec-18-9-41-1) | Ensure 'Configure SAM change password RPC methods policy' is set to 'Enabled: Allow strong encryption change password RPC method only' (DC only) | Automated | Level 1 - Domain Controller |
| [18.9.41.2](chapters/18-administrative-templates-computer-part2.md#rec-18-9-41-2) | Ensure 'Configure SAM change password RPC methods policy' is set to 'Enabled: Block all change password RPC methods' (MS only) | Automated | Level 1 - Member Server |
| [18.9.41.3](chapters/18-administrative-templates-computer-part2.md#rec-18-9-41-3) | Ensure 'Configure validation of ROCA-vulnerable WHfB keys during authentication' is set to 'Enabled: Block' (DC only) | Automated | Level 1 - Domain Controller |
| [18.9.49.5.1](chapters/18-administrative-templates-computer-part2.md#rec-18-9-49-5-1) | Ensure 'Microsoft Support Diagnostic Tool: Turn on MSDT interactive communication with support provider' is set to 'Disabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.9.49.11.1](chapters/18-administrative-templates-computer-part2.md#rec-18-9-49-11-1) | Ensure 'Enable/Disable PerfTrack' is set to 'Disabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.9.51.1](chapters/18-administrative-templates-computer-part2.md#rec-18-9-51-1) | Ensure 'Turn off the advertising ID' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.9.53.1.1](chapters/18-administrative-templates-computer-part2.md#rec-18-9-53-1-1) | Ensure 'Enable Windows NTP Client' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.53.1.2](chapters/18-administrative-templates-computer-part2.md#rec-18-9-53-1-2) | Ensure 'Enable Windows NTP Server' is set to 'Disabled' (MS only) | Automated | Level 1 - Member Server |
| [18.10.4.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-4-1) | Ensure 'Allow a Windows app to share application data between users' is set to 'Disabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.10.4.2](chapters/18-administrative-templates-computer-part3.md#rec-18-10-4-2) | Ensure 'Not allow per-user unsigned packages to install by default (requires explicitly allow per install)' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.6.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-6-1) | Ensure 'Allow Microsoft accounts to be optional' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.8.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-8-1) | Ensure 'Disallow Autoplay for non-volume devices' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.8.2](chapters/18-administrative-templates-computer-part3.md#rec-18-10-8-2) | Ensure 'Set the default behavior for AutoRun' is set to 'Enabled: Do not execute any autorun commands' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.8.3](chapters/18-administrative-templates-computer-part3.md#rec-18-10-8-3) | Ensure 'Turn off Autoplay' is set to 'Enabled: All drives' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.9.1.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-9-1-1) | Ensure 'Configure enhanced anti-spoofing' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.11.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-11-1) | Ensure 'Allow Use of Camera' is set to 'Disabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.10.13.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-13-1) | Ensure 'Turn off cloud consumer account state content' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.13.2](chapters/18-administrative-templates-computer-part3.md#rec-18-10-13-2) | Ensure 'Turn off cloud optimized content' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.10.14.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-14-1) | Ensure 'Require pin for pairing' is set to 'Enabled: First Time' OR 'Enabled: Always' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.15.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-15-1) | Ensure 'Do not display the password reveal button' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.15.2](chapters/18-administrative-templates-computer-part3.md#rec-18-10-15-2) | Ensure 'Enumerate administrator accounts on elevation' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.16.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-16-1) | Ensure 'Allow Diagnostic Data' is set to 'Enabled: Diagnostic data off (not recommended)' or 'Enabled: Send required diagnostic data' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.16.2](chapters/18-administrative-templates-computer-part3.md#rec-18-10-16-2) | Ensure 'Configure Authenticated Proxy usage for the Connected User Experience and Telemetry service' is set to 'Enabled: Disable Authenticated Proxy usage' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.10.16.3](chapters/18-administrative-templates-computer-part3.md#rec-18-10-16-3) | Ensure 'Do not show feedback notifications' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.16.4](chapters/18-administrative-templates-computer-part3.md#rec-18-10-16-4) | Ensure 'Enable OneSettings Auditing' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.10.16.5](chapters/18-administrative-templates-computer-part3.md#rec-18-10-16-5) | Ensure 'Limit Diagnostic Log Collection' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.10.16.6](chapters/18-administrative-templates-computer-part3.md#rec-18-10-16-6) | Ensure 'Limit Dump Collection' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.10.18.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-18-1) | Ensure 'Enable App Installer' is set to 'Disabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.10.18.2](chapters/18-administrative-templates-computer-part3.md#rec-18-10-18-2) | Ensure 'Enable App Installer Experimental Features' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.18.3](chapters/18-administrative-templates-computer-part3.md#rec-18-10-18-3) | Ensure 'Enable App Installer Hash Override' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.18.4](chapters/18-administrative-templates-computer-part3.md#rec-18-10-18-4) | Ensure 'Enable App Installer Local Archive Malware Scan Override' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.18.5](chapters/18-administrative-templates-computer-part3.md#rec-18-10-18-5) | Ensure 'Enable App Installer Microsoft Store Source Certificate Validation Bypass' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.18.6](chapters/18-administrative-templates-computer-part3.md#rec-18-10-18-6) | Ensure 'Enable App Installer ms-appinstaller protocol' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.18.7](chapters/18-administrative-templates-computer-part3.md#rec-18-10-18-7) | Ensure 'Enable Windows Package Manager command line interfaces' is set to 'Disabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.10.26.1.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-26-1-1) | Ensure 'Application: Control Event Log behavior when the log file reaches its maximum size' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.26.1.2](chapters/18-administrative-templates-computer-part3.md#rec-18-10-26-1-2) | Ensure 'Application: Specify the maximum log file size (KB)' is set to 'Enabled: 32,768 or greater' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.26.2.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-26-2-1) | Ensure 'Security: Control Event Log behavior when the log file reaches its maximum size' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.26.2.2](chapters/18-administrative-templates-computer-part3.md#rec-18-10-26-2-2) | Ensure 'Security: Specify the maximum log file size (KB)' is set to 'Enabled: 196,608 or greater' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.26.3.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-26-3-1) | Ensure 'Setup: Control Event Log behavior when the log file reaches its maximum size' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.26.3.2](chapters/18-administrative-templates-computer-part3.md#rec-18-10-26-3-2) | Ensure 'Setup: Specify the maximum log file size (KB)' is set to 'Enabled: 32,768 or greater' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.26.4.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-26-4-1) | Ensure 'System: Control Event Log behavior when the log file reaches its maximum size' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.26.4.2](chapters/18-administrative-templates-computer-part3.md#rec-18-10-26-4-2) | Ensure 'System: Specify the maximum log file size (KB)' is set to 'Enabled: 32,768 or greater' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.29.2](chapters/18-administrative-templates-computer-part3.md#rec-18-10-29-2) | Ensure 'Do not apply the Mark of the Web tag to files copied from insecure sources' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.29.3](chapters/18-administrative-templates-computer-part3.md#rec-18-10-29-3) | Ensure 'Turn off Data Execution Prevention for Explorer' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.29.4](chapters/18-administrative-templates-computer-part3.md#rec-18-10-29-4) | Ensure 'Turn off heap termination on corruption' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.29.5](chapters/18-administrative-templates-computer-part3.md#rec-18-10-29-5) | Ensure 'Turn off shell protocol protected mode' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.36.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-36-1) | Ensure 'Turn off location' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.10.40.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-40-1) | Ensure 'Allow Message Service Cloud Sync' is set to 'Disabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.10.41.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-41-1) | Ensure 'Block all consumer Microsoft account user authentication' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.57.2.2](chapters/18-administrative-templates-computer-part3.md#rec-18-10-57-2-2) | Ensure 'Do not allow passwords to be saved' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.57.3.2.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-57-3-2-1) | Ensure 'Restrict Remote Desktop Services users to a single Remote Desktop Services session' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.10.57.3.3.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-57-3-3-1) | Ensure 'Allow UI Automation redirection' is set to 'Disabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.10.57.3.3.2](chapters/18-administrative-templates-computer-part3.md#rec-18-10-57-3-3-2) | Ensure 'Do not allow COM port redirection' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.10.57.3.3.3](chapters/18-administrative-templates-computer-part3.md#rec-18-10-57-3-3-3) | Ensure 'Do not allow drive redirection' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.57.3.3.4](chapters/18-administrative-templates-computer-part3.md#rec-18-10-57-3-3-4) | Ensure 'Do not allow location redirection' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.10.57.3.3.5](chapters/18-administrative-templates-computer-part3.md#rec-18-10-57-3-3-5) | Ensure 'Do not allow LPT port redirection' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.10.57.3.3.6](chapters/18-administrative-templates-computer-part3.md#rec-18-10-57-3-3-6) | Ensure 'Do not allow supported Plug and Play device redirection' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.10.57.3.3.7](chapters/18-administrative-templates-computer-part3.md#rec-18-10-57-3-3-7) | Ensure 'Do not allow WebAuthn redirection' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.10.57.3.3.8](chapters/18-administrative-templates-computer-part3.md#rec-18-10-57-3-3-8) | Ensure 'Restrict clipboard transfer from server to client' is set to 'Enabled: Disable clipboard transfers from server to client' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.10.57.3.9.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-57-3-9-1) | Ensure 'Always prompt for password upon connection' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.57.3.9.2](chapters/18-administrative-templates-computer-part3.md#rec-18-10-57-3-9-2) | Ensure 'Require secure RPC communication' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.57.3.9.3](chapters/18-administrative-templates-computer-part3.md#rec-18-10-57-3-9-3) | Ensure 'Require use of specific security layer for remote (RDP) connections' is set to 'Enabled: SSL' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.57.3.9.4](chapters/18-administrative-templates-computer-part3.md#rec-18-10-57-3-9-4) | Ensure 'Require user authentication for remote connections by using Network Level Authentication' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.57.3.9.5](chapters/18-administrative-templates-computer-part3.md#rec-18-10-57-3-9-5) | Ensure 'Set client connection encryption level' is set to 'Enabled: High Level' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.57.3.10.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-57-3-10-1) | Ensure 'Set time limit for active but idle Remote Desktop Services sessions' is set to 'Enabled: 15 minutes or less, but not Never (0)' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.57.3.11.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-57-3-11-1) | Ensure 'Do not delete temp folders upon exit' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.57.3.11.2](chapters/18-administrative-templates-computer-part3.md#rec-18-10-57-3-11-2) | Ensure 'Do not use temporary folders per session' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.58.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-58-1) | Ensure 'Prevent downloading of enclosures' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.59.2](chapters/18-administrative-templates-computer-part3.md#rec-18-10-59-2) | Ensure 'Allow Cloud Search' is set to 'Enabled: Disable Cloud Search' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.10.59.3](chapters/18-administrative-templates-computer-part3.md#rec-18-10-59-3) | Ensure 'Allow indexing of encrypted files' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.59.4](chapters/18-administrative-templates-computer-part3.md#rec-18-10-59-4) | Ensure 'Allow search highlights' is set to 'Disabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.10.63.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-63-1) | Ensure 'Turn off KMS Client Online AVS Validation' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.10.77.2.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-77-2-1) | Ensure 'Configure Windows Defender SmartScreen' is set to 'Enabled: Warn and prevent bypass' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.81.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-81-1) | Ensure 'Allow suggested apps in Windows Ink Workspace' is set to 'Disabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.10.81.2](chapters/18-administrative-templates-computer-part3.md#rec-18-10-81-2) | Ensure 'Allow Windows Ink Workspace' is set to 'Enabled: On, but disallow access above lock' OR 'Enabled: Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.82.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-82-1) | Ensure 'Allow user control over installs' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.82.2](chapters/18-administrative-templates-computer-part3.md#rec-18-10-82-2) | Ensure 'Always install with elevated privileges' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.82.3](chapters/18-administrative-templates-computer-part3.md#rec-18-10-82-3) | Ensure 'Prevent Internet Explorer security prompt for Windows Installer scripts' is set to 'Disabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.10.83.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-83-1) | Ensure 'Configure the transmission of the user's password in the content of MPR notifications sent by winlogon.' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.83.2](chapters/18-administrative-templates-computer-part3.md#rec-18-10-83-2) | Ensure 'Sign-in and lock last interactive user automatically after a restart' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.88.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-88-1) | Ensure 'Turn on PowerShell Script Block Logging' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.10.88.2](chapters/18-administrative-templates-computer-part3.md#rec-18-10-88-2) | Ensure 'Turn on PowerShell Transcription' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.10.90.1.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-90-1-1) | Ensure 'Allow Basic authentication' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.90.1.2](chapters/18-administrative-templates-computer-part3.md#rec-18-10-90-1-2) | Ensure 'Allow unencrypted traffic' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.90.1.3](chapters/18-administrative-templates-computer-part3.md#rec-18-10-90-1-3) | Ensure 'Disallow Digest authentication' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.90.2.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-90-2-1) | Ensure 'Allow Basic authentication' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.90.2.2](chapters/18-administrative-templates-computer-part3.md#rec-18-10-90-2-2) | Ensure 'Allow remote server management through WinRM' is set to 'Disabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.10.90.2.3](chapters/18-administrative-templates-computer-part3.md#rec-18-10-90-2-3) | Ensure 'Allow unencrypted traffic' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.90.2.4](chapters/18-administrative-templates-computer-part3.md#rec-18-10-90-2-4) | Ensure 'Disallow WinRM from storing RunAs credentials' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.91.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-91-1) | Ensure 'Allow Remote Shell Access' is set to 'Disabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [18.10.93.2.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-93-2-1) | Ensure 'Prevent users from modifying settings' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.94.1.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-94-1-1) | Ensure 'No auto-restart with logged on users for scheduled automatic updates installations' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.94.2.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-94-2-1) | Ensure 'Configure Automatic Updates' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.94.2.2](chapters/18-administrative-templates-computer-part3.md#rec-18-10-94-2-2) | Ensure 'Configure Automatic Updates: Scheduled install day' is set to '0 - Every day' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.94.4.1](chapters/18-administrative-templates-computer-part3.md#rec-18-10-94-4-1) | Ensure 'Manage preview builds' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.10.94.4.2](chapters/18-administrative-templates-computer-part3.md#rec-18-10-94-4-2) | Ensure 'Select when Quality Updates are received' is set to 'Enabled: 0 days' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.11.1](chapters/18-administrative-templates-computer-part3.md#rec-18-11-1) | Ensure 'Disable HTTP proxy features: Disable WPAD' is set to 'Enabled: Checked' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.11.2](chapters/18-administrative-templates-computer-part3.md#rec-18-11-2) | Ensure 'Disable HTTP proxy features: Disable proxy authentication' is set to 'Enabled: Disable authentication over loopback interfaces' or higher | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [19.5.1.1](chapters/19-administrative-templates-user.md#rec-19-5-1-1) | Ensure 'Turn off toast notifications on the lock screen' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [19.6.6.1.1](chapters/19-administrative-templates-user.md#rec-19-6-6-1-1) | Ensure 'Turn off Help Experience Improvement Program' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [19.7.5.1](chapters/19-administrative-templates-user.md#rec-19-7-5-1) | Ensure 'Do not preserve zone information in file attachments' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [19.7.5.2](chapters/19-administrative-templates-user.md#rec-19-7-5-2) | Ensure 'Notify antivirus programs when opening attachments' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [19.7.8.1](chapters/19-administrative-templates-user.md#rec-19-7-8-1) | Ensure 'Configure Windows spotlight on lock screen' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [19.7.8.2](chapters/19-administrative-templates-user.md#rec-19-7-8-2) | Ensure 'Do not suggest third-party content in Windows spotlight' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [19.7.8.3](chapters/19-administrative-templates-user.md#rec-19-7-8-3) | Ensure 'Do not use diagnostic data for tailored experiences' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [19.7.8.4](chapters/19-administrative-templates-user.md#rec-19-7-8-4) | Ensure 'Turn off all Windows spotlight features' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
| [19.7.8.5](chapters/19-administrative-templates-user.md#rec-19-7-8-5) | Ensure 'Turn off Spotlight collection on Desktop' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [19.7.26.1](chapters/19-administrative-templates-user.md#rec-19-7-26-1) | Ensure 'Prevent users from sharing files within their profile.' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [19.7.46.2.1](chapters/19-administrative-templates-user.md#rec-19-7-46-2-1) | Ensure 'Prevent Codec Download' is set to 'Enabled' | Automated | Level 2 - Domain Controller, Level 2 - Member Server |
