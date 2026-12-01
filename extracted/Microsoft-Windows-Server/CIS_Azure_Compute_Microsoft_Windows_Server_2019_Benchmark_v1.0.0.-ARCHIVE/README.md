# CIS Azure Compute Microsoft Windows Server 2019 Benchmark v1.0.0

Source PDF: `CIS_Azure_Compute_Microsoft_Windows_Server_2019_Benchmark_v1.0.0.-ARCHIVE.pdf` · released 09-19-2022

| | |
|---|---|
| Recommendations | 250 |
| Automated / Manual | 250 / 0 |
| Level 1 / Level 2 | 243 / 0 |
| Word coverage | 94,058 / 94,058 words of the PDF |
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
- [18 Administrative Templates (Computer)](chapters/18-administrative-templates-computer.md)

## Profile definitions

The following configuration profiles are defined by this Benchmark:

- **Level 1 - Domain Controller**

Items in this profile apply to Domain Controllers and intend to:

`o` be practical and prudent; `o` provide a clear security benefit; and `o` not inhibit the utility of the technology beyond acceptable means.

- **Level 1 - Member Server**

Items in this profile apply to Member Servers and intend to:

`o` be practical and prudent; `o` provide a clear security benefit; and `o` not inhibit the utility of the technology beyond acceptable means.

Items in this profile also apply to Member Servers that have the following Roles enabled:

`o` AD Certificate Services `o` DHCP Server `o` DNS Server `o` File Server `o` Hyper-V `o` Network Policy and Access Services `o` Print Server `o` Remote Access Services `o` Remote Desktop Services `o` Web Server

- **Next Generation Windows Security - Domain Controller**

This profile contains advanced Windows security features that have specific configuration dependencies, and may not be compatible with all systems. It therefore requires special attention to detail and testing before implementation. If your environment supports these features, they are highly recommended as they have tangible security benefits. This profile is intended to be an optional "add-on" to the Level 1 or Level 2 profiles.

- **Next Generation Windows Security - Member Server**

This profile contains advanced Windows security features that have specific configuration dependencies, and may not be compatible with all systems. It therefore requires special attention to detail and testing before implementation. If your environment supports these features, they are highly recommended as they have tangible security benefits. This profile is intended to be an optional "add-on" to the Level 1 or Level 2 profiles.

## Recommendations

| ID | Title | Status | Profile |
|---|---|---|---|
| [1.1.1](chapters/01-account-policies.md#rec-1-1-1) | (L1) Ensure 'Enforce password history' is set to '24 or more password(s)' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.1.2](chapters/01-account-policies.md#rec-1-1-2) | (L1) Ensure 'Maximum password age' is set to '365 or fewer days, but not 0' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.1.3](chapters/01-account-policies.md#rec-1-1-3) | (L1) Ensure 'Minimum password age' is set to '1 or more day(s)' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.1.4](chapters/01-account-policies.md#rec-1-1-4) | (L1) Ensure 'Minimum password length' is set to '14 or more character(s)' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.1.5](chapters/01-account-policies.md#rec-1-1-5) | (L1) Ensure 'Password must meet complexity requirements' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.1.6](chapters/01-account-policies.md#rec-1-1-6) | (L1) Ensure 'Store passwords using reversible encryption' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.1](chapters/02-local-policies.md#rec-2-2-1) | (L1) Ensure 'Access Credential Manager as a trusted caller' is set to 'No One' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.2](chapters/02-local-policies.md#rec-2-2-2) | (L1) Ensure 'Access this computer from the network' is set to 'Administrators, Authenticated Users, ENTERPRISE DOMAIN CONTROLLERS' (DC only) | Automated | Level 1 - Domain Controller |
| [2.2.3](chapters/02-local-policies.md#rec-2-2-3) | (L1) Ensure 'Access this computer from the network' is set to 'Administrators, Authenticated Users' (MS only) | Automated | Level 1 - Member Server |
| [2.2.4](chapters/02-local-policies.md#rec-2-2-4) | (L1) Ensure 'Act as part of the operating system' is set to 'No One' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.5](chapters/02-local-policies.md#rec-2-2-5) | (L1) Ensure 'Add workstations to domain' is set to 'Administrators' (DC only) | Automated | Level 1 - Domain Controller |
| [2.2.6](chapters/02-local-policies.md#rec-2-2-6) | (L1) Ensure 'Adjust memory quotas for a process' is set to 'Administrators, LOCAL SERVICE, NETWORK SERVICE' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.7](chapters/02-local-policies.md#rec-2-2-7) | (L1) Ensure 'Allow log on locally' is set to 'Administrators' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.8](chapters/02-local-policies.md#rec-2-2-8) | (L1) Ensure 'Allow log on through Remote Desktop Services' is set to 'Administrators' (DC only) | Automated | Level 1 - Domain Controller |
| [2.2.9](chapters/02-local-policies.md#rec-2-2-9) | (L1) Ensure 'Allow log on through Remote Desktop Services' is set to 'Administrators, Remote Desktop Users' (MS only) | Automated | Level 1 - Member Server |
| [2.2.10](chapters/02-local-policies.md#rec-2-2-10) | (L1) Ensure 'Back up files and directories' is set to 'Administrators, Backup Operators, Server Operators' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.11](chapters/02-local-policies.md#rec-2-2-11) | (L1) Ensure 'Change the system time' is set to 'Administrators, LOCAL SERVICE' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.12](chapters/02-local-policies.md#rec-2-2-12) | (L1) Ensure 'Change the time zone' is set to 'Administrators, LOCAL SERVICE' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.13](chapters/02-local-policies.md#rec-2-2-13) | (L1) Ensure 'Create a pagefile' is set to 'Administrators' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.14](chapters/02-local-policies.md#rec-2-2-14) | (L1) Ensure 'Create a token object' is set to 'No One' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.15](chapters/02-local-policies.md#rec-2-2-15) | (L1) Ensure 'Create global objects' is set to 'Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.16](chapters/02-local-policies.md#rec-2-2-16) | (L1) Ensure 'Create permanent shared objects' is set to 'No One' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.17](chapters/02-local-policies.md#rec-2-2-17) | (L1) Ensure 'Create symbolic links' is set to 'Administrators' (DC only) | Automated | Level 1 - Domain Controller |
| [2.2.18](chapters/02-local-policies.md#rec-2-2-18) | (L1) Ensure 'Create symbolic links' is set to 'Administrators, NT VIRTUAL MACHINE\Virtual Machines' (MS only) | Automated | Level 1 - Member Server |
| [2.2.19](chapters/02-local-policies.md#rec-2-2-19) | (L1) Ensure 'Debug programs' is set to 'Administrators' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.20](chapters/02-local-policies.md#rec-2-2-20) | (L1) Ensure 'Deny access to this computer from the network' to include 'Guests' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.21](chapters/02-local-policies.md#rec-2-2-21) | (L1) Ensure 'Deny log on as a batch job' to include 'Guests' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.22](chapters/02-local-policies.md#rec-2-2-22) | (L1) Ensure 'Deny log on as a service' to include 'Guests' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.23](chapters/02-local-policies.md#rec-2-2-23) | (L1) Ensure 'Deny log on locally' to include 'Guests' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.24](chapters/02-local-policies.md#rec-2-2-24) | (L1) Ensure 'Deny log on through Remote Desktop Services' to include 'Guests' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.25](chapters/02-local-policies.md#rec-2-2-25) | (L1) Ensure 'Enable computer and user accounts to be trusted for delegation' is set to 'Administrators' (DC only) | Automated | Level 1 - Domain Controller |
| [2.2.26](chapters/02-local-policies.md#rec-2-2-26) | (L1) Ensure 'Enable computer and user accounts to be trusted for delegation' is set to 'No One' (MS only) | Automated | Level 1 - Member Server |
| [2.2.27](chapters/02-local-policies.md#rec-2-2-27) | (L1) Ensure 'Force shutdown from a remote system' is set to 'Administrators' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.28](chapters/02-local-policies.md#rec-2-2-28) | (L1) Ensure 'Generate security audits' is set to 'LOCAL SERVICE, NETWORK SERVICE' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.29](chapters/02-local-policies.md#rec-2-2-29) | (L1) Ensure 'Impersonate a client after authentication' is set to 'Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE' (DC only) | Automated | Level 1 - Domain Controller |
| [2.2.30](chapters/02-local-policies.md#rec-2-2-30) | (L1) Ensure 'Impersonate a client after authentication' is set to 'Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE' and (when the Web Server (IIS) Role with Web Services Role Service is installed) 'IIS_IUSRS' (MS only) | Automated | Level 1 - Member Server |
| [2.2.31](chapters/02-local-policies.md#rec-2-2-31) | (L1) Ensure 'Increase scheduling priority' is set to 'Administrators' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.32](chapters/02-local-policies.md#rec-2-2-32) | (L1) Ensure 'Load and unload device drivers' is set to 'Administrators' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.33](chapters/02-local-policies.md#rec-2-2-33) | (L1) Ensure 'Lock pages in memory' is set to 'No One' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.34](chapters/02-local-policies.md#rec-2-2-34) | (L1) Ensure 'Manage auditing and security log' is set to 'Administrators' and (when Exchange is running in the environment) 'Exchange Servers' (DC only) | Automated | Level 1 - Domain Controller |
| [2.2.35](chapters/02-local-policies.md#rec-2-2-35) | (L1) Ensure 'Manage auditing and security log' is set to 'Administrators' (MS only) | Automated | Level 1 - Member Server |
| [2.2.36](chapters/02-local-policies.md#rec-2-2-36) | (L1) Ensure 'Modify an object label' is set to 'No One' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.37](chapters/02-local-policies.md#rec-2-2-37) | (L1) Ensure 'Modify firmware environment values' is set to 'Administrators' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.38](chapters/02-local-policies.md#rec-2-2-38) | (L1) Ensure 'Perform volume maintenance tasks' is set to 'Administrators' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.39](chapters/02-local-policies.md#rec-2-2-39) | (L1) Ensure 'Profile single process' is set to 'Administrators' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.40](chapters/02-local-policies.md#rec-2-2-40) | (L1) Ensure 'Profile system performance' is set to 'Administrators, NT SERVICE\WdiServiceHost' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.41](chapters/02-local-policies.md#rec-2-2-41) | (L1) Ensure 'Replace a process level token' is set to 'LOCAL SERVICE, NETWORK SERVICE' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.42](chapters/02-local-policies.md#rec-2-2-42) | (L1) Ensure 'Restore files and directories' is set to 'Administrators, Backup Operators' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.43](chapters/02-local-policies.md#rec-2-2-43) | (L1) Ensure 'Shut down the system' is set to 'Administrators, Backup Operators' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.2.44](chapters/02-local-policies.md#rec-2-2-44) | (L1) Ensure 'Synchronize directory service data' is set to 'No One' (DC only) | Automated | Level 1 - Domain Controller |
| [2.2.45](chapters/02-local-policies.md#rec-2-2-45) | (L1) Ensure 'Take ownership of files or other objects' is set to 'Administrators' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.1.1](chapters/02-local-policies.md#rec-2-3-1-1) | (L1) Ensure 'Accounts: Block Microsoft accounts' is set to 'Users can't add or log on with Microsoft accounts' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.1.2](chapters/02-local-policies.md#rec-2-3-1-2) | (L1) Ensure 'Accounts: Guest account status' is set to 'Disabled' (MS only) | Automated | Level 1 - Member Server |
| [2.3.1.3](chapters/02-local-policies.md#rec-2-3-1-3) | (L1) Ensure 'Accounts: Limit local account use of blank passwords to console logon only' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.1.4](chapters/02-local-policies.md#rec-2-3-1-4) | (L1) Configure 'Accounts: Rename administrator account' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.1.5](chapters/02-local-policies.md#rec-2-3-1-5) | (L1) Configure 'Accounts: Rename guest account' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.2.1](chapters/02-local-policies.md#rec-2-3-2-1) | (L1) Ensure 'Audit: Force audit policy subcategory settings (Windows Vista or later) to override audit policy category settings' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.2.2](chapters/02-local-policies.md#rec-2-3-2-2) | (L1) Ensure 'Audit: Shut down system immediately if unable to log security audits' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.5.1](chapters/02-local-policies.md#rec-2-3-5-1) | (L1) Ensure 'Domain controller: Allow server operators to schedule tasks' is set to 'Disabled' (DC only) | Automated | Level 1 - Domain Controller |
| [2.3.5.2](chapters/02-local-policies.md#rec-2-3-5-2) | (L1) Ensure 'Domain controller: Allow vulnerable Netlogon secure channel connections' is set to 'Not Configured' (DC Only) | Automated | Level 1 - Domain Controller |
| [2.3.5.3](chapters/02-local-policies.md#rec-2-3-5-3) | (L1) Ensure 'Domain controller: LDAP server channel binding token requirements' is set to 'Always' (DC Only) | Automated | Level 1 - Domain Controller |
| [2.3.5.4](chapters/02-local-policies.md#rec-2-3-5-4) | (L1) Ensure 'Domain controller: LDAP server signing requirements' is set to 'Require signing' (DC only) | Automated | Level 1 - Domain Controller |
| [2.3.5.5](chapters/02-local-policies.md#rec-2-3-5-5) | (L1) Ensure 'Domain controller: Refuse machine account password changes' is set to 'Disabled' (DC only) | Automated | Level 1 - Domain Controller |
| [2.3.6.1](chapters/02-local-policies.md#rec-2-3-6-1) | (L1) Ensure 'Domain member: Digitally encrypt or sign secure channel data (always)' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.6.2](chapters/02-local-policies.md#rec-2-3-6-2) | (L1) Ensure 'Domain member: Digitally encrypt secure channel data (when possible)' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.6.3](chapters/02-local-policies.md#rec-2-3-6-3) | (L1) Ensure 'Domain member: Digitally sign secure channel data (when possible)' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.6.4](chapters/02-local-policies.md#rec-2-3-6-4) | (L1) Ensure 'Domain member: Disable machine account password changes' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.6.5](chapters/02-local-policies.md#rec-2-3-6-5) | (L1) Ensure 'Domain member: Maximum machine account password age' is set to '30 or fewer days, but not 0' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.7.1](chapters/02-local-policies.md#rec-2-3-7-1) | (L1) Ensure 'Interactive logon: Machine inactivity limit' is set to '900 or fewer second(s), but not 0' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.7.2](chapters/02-local-policies.md#rec-2-3-7-2) | (L1) Configure 'Interactive logon: Message text for users attempting to log on' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.7.3](chapters/02-local-policies.md#rec-2-3-7-3) | (L1) Configure 'Interactive logon: Message title for users attempting to log on' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.7.4](chapters/02-local-policies.md#rec-2-3-7-4) | (L1) Ensure 'Interactive logon: Prompt user to change password before expiration' is set to 'between 5 and 14 days' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.8.1](chapters/02-local-policies.md#rec-2-3-8-1) | (L1) Ensure 'Microsoft network client: Digitally sign communications (always)' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.8.2](chapters/02-local-policies.md#rec-2-3-8-2) | (L1) Ensure 'Microsoft network client: Digitally sign communications (if server agrees)' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.8.3](chapters/02-local-policies.md#rec-2-3-8-3) | (L1) Ensure 'Microsoft network client: Send unencrypted password to third-party SMB servers' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.9.1](chapters/02-local-policies.md#rec-2-3-9-1) | (L1) Ensure 'Microsoft network server: Amount of idle time required before suspending session' is set to '15 or fewer minute(s)' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.9.2](chapters/02-local-policies.md#rec-2-3-9-2) | (L1) Ensure 'Microsoft network server: Digitally sign communications (always)' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.9.3](chapters/02-local-policies.md#rec-2-3-9-3) | (L1) Ensure 'Microsoft network server: Digitally sign communications (if client agrees)' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.9.4](chapters/02-local-policies.md#rec-2-3-9-4) | (L1) Ensure 'Microsoft network server: Disconnect clients when logon hours expire' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.9.5](chapters/02-local-policies.md#rec-2-3-9-5) | (L1) Ensure 'Microsoft network server: Server SPN target name validation level' is set to 'Accept if provided by client' or higher (MS only) | Automated | Level 1 - Member Server |
| [2.3.10.1](chapters/02-local-policies.md#rec-2-3-10-1) | (L1) Ensure 'Network access: Allow anonymous SID/Name translation' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.10.2](chapters/02-local-policies.md#rec-2-3-10-2) | (L1) Ensure 'Network access: Do not allow anonymous enumeration of SAM accounts' is set to 'Enabled' (MS only) | Automated | Level 1 - Member Server |
| [2.3.10.3](chapters/02-local-policies.md#rec-2-3-10-3) | (L1) Ensure 'Network access: Do not allow anonymous enumeration of SAM accounts and shares' is set to 'Enabled' (MS only) | Automated | Level 1 - Member Server |
| [2.3.10.4](chapters/02-local-policies.md#rec-2-3-10-4) | (L1) Ensure 'Network access: Let Everyone permissions apply to anonymous users' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.10.5](chapters/02-local-policies.md#rec-2-3-10-5) | (L1) Configure 'Network access: Named Pipes that can be accessed anonymously' (DC only) | Automated | Level 1 - Domain Controller |
| [2.3.10.6](chapters/02-local-policies.md#rec-2-3-10-6) | (L1) Configure 'Network access: Named Pipes that can be accessed anonymously' (MS only) | Automated | Level 1 - Member Server |
| [2.3.10.7](chapters/02-local-policies.md#rec-2-3-10-7) | (L1) Configure 'Network access: Remotely accessible registry paths' is configured | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.10.8](chapters/02-local-policies.md#rec-2-3-10-8) | (L1) Configure 'Network access: Remotely accessible registry paths and sub-paths' is configured | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.10.9](chapters/02-local-policies.md#rec-2-3-10-9) | (L1) Ensure 'Network access: Restrict anonymous access to Named Pipes and Shares' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.10.10](chapters/02-local-policies.md#rec-2-3-10-10) | (L1) Ensure 'Network access: Restrict clients allowed to make remote calls to SAM' is set to 'Administrators: Remote Access: Allow' (MS only) | Automated | Level 1 - Member Server |
| [2.3.10.11](chapters/02-local-policies.md#rec-2-3-10-11) | (L1) Ensure 'Network access: Shares that can be accessed anonymously' is set to 'None' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.10.12](chapters/02-local-policies.md#rec-2-3-10-12) | (L1) Ensure 'Network access: Sharing and security model for local accounts' is set to 'Classic - local users authenticate as themselves' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.11.1](chapters/02-local-policies.md#rec-2-3-11-1) | (L1) Ensure 'Network security: Allow Local System to use computer identity for NTLM' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.11.2](chapters/02-local-policies.md#rec-2-3-11-2) | (L1) Ensure 'Network security: Allow LocalSystem NULL session fallback' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.11.3](chapters/02-local-policies.md#rec-2-3-11-3) | (L1) Ensure 'Network Security: Allow PKU2U authentication requests to this computer to use online identities' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.11.4](chapters/02-local-policies.md#rec-2-3-11-4) | (L1) Ensure 'Network security: Configure encryption types allowed for Kerberos' is set to 'AES128_HMAC_SHA1, AES256_HMAC_SHA1, Future encryption types' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.11.5](chapters/02-local-policies.md#rec-2-3-11-5) | (L1) Ensure 'Network security: Do not store LAN Manager hash value on next password change' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.11.6](chapters/02-local-policies.md#rec-2-3-11-6) | (L1) Ensure 'Network security: LAN Manager authentication level' is set to 'Send NTLMv2 response only. Refuse LM & NTLM' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.11.7](chapters/02-local-policies.md#rec-2-3-11-7) | (L1) Ensure 'Network security: LDAP client signing requirements' is set to 'Negotiate signing' or higher | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.11.8](chapters/02-local-policies.md#rec-2-3-11-8) | (L1) Ensure 'Network security: Minimum session security for NTLM SSP based (including secure RPC) clients' is set to 'Require NTLMv2 session security, Require 128-bit encryption' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.11.9](chapters/02-local-policies.md#rec-2-3-11-9) | (L1) Ensure 'Network security: Minimum session security for NTLM SSP based (including secure RPC) servers' is set to 'Require NTLMv2 session security, Require 128-bit encryption' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.13.1](chapters/02-local-policies.md#rec-2-3-13-1) | (L1) Ensure 'Shutdown: Allow system to be shut down without having to log on' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.15.1](chapters/02-local-policies.md#rec-2-3-15-1) | (L1) Ensure 'System objects: Require case insensitivity for non-Windows subsystems' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.15.2](chapters/02-local-policies.md#rec-2-3-15-2) | (L1) Ensure 'System objects: Strengthen default permissions of internal system objects (e.g. Symbolic Links)' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.17.1](chapters/02-local-policies.md#rec-2-3-17-1) | (L1) Ensure 'User Account Control: Admin Approval Mode for the Built-in Administrator account' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.17.2](chapters/02-local-policies.md#rec-2-3-17-2) | (L1) Ensure 'User Account Control: Behavior of the elevation prompt for administrators in Admin Approval Mode' is set to 'Prompt for consent on the secure desktop' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.17.3](chapters/02-local-policies.md#rec-2-3-17-3) | (L1) Ensure 'User Account Control: Behavior of the elevation prompt for standard users' is set to 'Automatically deny elevation requests' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.17.4](chapters/02-local-policies.md#rec-2-3-17-4) | (L1) Ensure 'User Account Control: Detect application installations and prompt for elevation' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.17.5](chapters/02-local-policies.md#rec-2-3-17-5) | (L1) Ensure 'User Account Control: Only elevate UIAccess applications that are installed in secure locations' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.17.6](chapters/02-local-policies.md#rec-2-3-17-6) | (L1) Ensure 'User Account Control: Run all administrators in Admin Approval Mode' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.17.7](chapters/02-local-policies.md#rec-2-3-17-7) | (L1) Ensure 'User Account Control: Switch to the secure desktop when prompting for elevation' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [2.3.17.8](chapters/02-local-policies.md#rec-2-3-17-8) | (L1) Ensure 'User Account Control: Virtualize file and registry write failures to per-user locations' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [5.1](chapters/05-system-services.md#rec-5-1) | (L1) Ensure 'Print Spooler (Spooler)' is set to 'Disabled' (DC only) | Automated | Level 1 - Domain Controller |
| [9.1.1](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-1-1) | (L1) Ensure 'Windows Firewall: Domain: Firewall state' is set to 'On (recommended)' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.1.2](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-1-2) | (L1) Ensure 'Windows Firewall: Domain: Inbound connections' is set to 'Block (default)' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.1.3](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-1-3) | (L1) Ensure 'Windows Firewall: Domain: Outbound connections' is set to 'Allow (default)' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.1.4](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-1-4) | (L1) Ensure 'Windows Firewall: Domain: Logging: Name' is set to '%SystemRoot%\System32\logfiles\firewall\domainfw.log' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.1.5](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-1-5) | (L1) Ensure 'Windows Firewall: Domain: Logging: Size limit (KB)' is set to '16,384 KB or greater' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.1.6](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-1-6) | (L1) Ensure 'Windows Firewall: Domain: Logging: Log dropped packets' is set to 'Yes' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.1.7](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-1-7) | (L1) Ensure 'Windows Firewall: Domain: Logging: Log successful connections' is set to 'Yes' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.2.1](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-2-1) | (L1) Ensure 'Windows Firewall: Private: Firewall state' is set to 'On (recommended)' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.2.2](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-2-2) | (L1) Ensure 'Windows Firewall: Private: Inbound connections' is set to 'Block (default)' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.2.3](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-2-3) | (L1) Ensure 'Windows Firewall: Private: Outbound connections' is set to 'Allow (default)' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.2.4](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-2-4) | (L1) Ensure 'Windows Firewall: Private: Logging: Name' is set to '%SystemRoot%\System32\logfiles\firewall\privatefw.log' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.2.5](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-2-5) | (L1) Ensure 'Windows Firewall: Private: Logging: Size limit (KB)' is set to '16,384 KB or greater' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.2.6](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-2-6) | (L1) Ensure 'Windows Firewall: Private: Logging: Log dropped packets' is set to 'Yes' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.2.7](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-2-7) | (L1) Ensure 'Windows Firewall: Private: Logging: Log successful connections' is set to 'Yes' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.3.1](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-3-1) | (L1) Ensure 'Windows Firewall: Public: Firewall state' is set to 'On (recommended)' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.3.2](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-3-2) | (L1) Ensure 'Windows Firewall: Public: Inbound connections' is set to 'Block (default)' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.3.3](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-3-3) | (L1) Ensure 'Windows Firewall: Public: Outbound connections' is set to 'Allow (default)' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.3.4](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-3-4) | (L1) Ensure 'Windows Firewall: Public: Logging: Name' is set to '%SystemRoot%\System32\logfiles\firewall\publicfw.log' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.3.5](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-3-5) | (L1) Ensure 'Windows Firewall: Public: Logging: Size limit (KB)' is set to '16,384 KB or greater' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.3.6](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-3-6) | (L1) Ensure 'Windows Firewall: Public: Logging: Log dropped packets' is set to 'Yes' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [9.3.7](chapters/09-windows-defender-firewall-with-advanced-security-formerly-wi.md#rec-9-3-7) | (L1) Ensure 'Windows Firewall: Public: Logging: Log successful connections' is set to 'Yes' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.1.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-1-1) | (L1) Ensure 'Audit Credential Validation' is set to 'Success and Failure' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.1.2](chapters/17-advanced-audit-policy-configuration.md#rec-17-1-2) | (L1) Ensure 'Audit Kerberos Authentication Service' is set to 'Success and Failure' (DC Only) | Automated | Level 1 - Domain Controller |
| [17.2.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-2-1) | (L1) Ensure 'Audit Computer Account Management' is set to include 'Success and Failure' (DC only) | Automated | Level 1 - Domain Controller |
| [17.2.2](chapters/17-advanced-audit-policy-configuration.md#rec-17-2-2) | (L1) Ensure 'Audit Distribution Group Management' is set to include 'Success and Failure' (DC only) | Automated | Level 1 - Domain Controller |
| [17.2.3](chapters/17-advanced-audit-policy-configuration.md#rec-17-2-3) | (L1) Ensure 'Audit Other Account Management Events' is set to include 'Success' (DC only) | Automated | Level 1 - Domain Controller |
| [17.2.4](chapters/17-advanced-audit-policy-configuration.md#rec-17-2-4) | (L1) Ensure 'Audit Security Group Management' is set to include 'Success' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.2.5](chapters/17-advanced-audit-policy-configuration.md#rec-17-2-5) | (L1) Ensure 'Audit User Account Management' is set to 'Success and Failure' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.3.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-3-1) | (L1) Ensure 'Audit PNP Activity' is set to include 'Success' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.3.2](chapters/17-advanced-audit-policy-configuration.md#rec-17-3-2) | (L1) Ensure 'Audit Process Creation' is set to include 'Success' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.5.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-5-1) | (L1) Ensure 'Audit Account Lockout' is set to include 'Success and Failure' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.5.2](chapters/17-advanced-audit-policy-configuration.md#rec-17-5-2) | (L1) Ensure 'Audit Group Membership' is set to include 'Success' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.5.3](chapters/17-advanced-audit-policy-configuration.md#rec-17-5-3) | (L1) Ensure 'Audit Logoff' is set to include 'Success' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.5.4](chapters/17-advanced-audit-policy-configuration.md#rec-17-5-4) | (L1) Ensure 'Audit Logon' is set to 'Success and Failure' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.5.5](chapters/17-advanced-audit-policy-configuration.md#rec-17-5-5) | (L1) Ensure 'Audit Other Logon/Logoff Events' is set to 'Success and Failure' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.5.6](chapters/17-advanced-audit-policy-configuration.md#rec-17-5-6) | (L1) Ensure 'Audit Special Logon' is set to include 'Success' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.6.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-6-1) | (L1) Ensure 'Audit Other Object Access Events' is set to 'Success and Failure' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.6.2](chapters/17-advanced-audit-policy-configuration.md#rec-17-6-2) | (L1) Ensure 'Audit Removable Storage' is set to 'Success and Failure' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.7.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-7-1) | (L1) Ensure 'Audit Audit Policy Change' is set to include 'Success' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.7.2](chapters/17-advanced-audit-policy-configuration.md#rec-17-7-2) | (L1) Ensure 'Audit Authentication Policy Change' is set to include 'Success' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.7.3](chapters/17-advanced-audit-policy-configuration.md#rec-17-7-3) | (L1) Ensure 'Audit MPSSVC Rule-Level Policy Change' is set to 'Success and Failure' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.8.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-8-1) | (L1) Ensure 'Audit Sensitive Privilege Use' is set to 'Success and Failure' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.9.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-9-1) | (L1) Ensure 'Audit Security State Change' is set to include 'Success' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.9.2](chapters/17-advanced-audit-policy-configuration.md#rec-17-9-2) | (L1) Ensure 'Audit Security System Extension' is set to include 'Success' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [17.9.3](chapters/17-advanced-audit-policy-configuration.md#rec-17-9-3) | (L1) Ensure 'Audit System Integrity' is set to 'Success and Failure' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.1.1.1](chapters/18-administrative-templates-computer.md#rec-18-1-1-1) | (L1) Ensure 'Prevent enabling lock screen camera' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.1.1.2](chapters/18-administrative-templates-computer.md#rec-18-1-1-2) | (L1) Ensure 'Prevent enabling lock screen slide show' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.1.2.2](chapters/18-administrative-templates-computer.md#rec-18-1-2-2) | (L1) Ensure 'Allow users to enable online speech recognition services' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.3.1](chapters/18-administrative-templates-computer.md#rec-18-3-1) | (L1) Ensure 'Configure SMB v1 client driver' is set to 'Enabled: Disable driver (recommended)' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.3.2](chapters/18-administrative-templates-computer.md#rec-18-3-2) | (L1) Ensure 'Configure SMB v1 server' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.3.3](chapters/18-administrative-templates-computer.md#rec-18-3-3) | (L1) Ensure 'Enable Structured Exception Handling Overwrite Protection (SEHOP)' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.3.5](chapters/18-administrative-templates-computer.md#rec-18-3-5) | (L1) Ensure 'NetBT NodeType configuration' is set to 'Enabled: P-node (recommended)' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [18.3.6](chapters/18-administrative-templates-computer.md#rec-18-3-6) | (L1) Ensure 'WDigest Authentication' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.4.1](chapters/18-administrative-templates-computer.md#rec-18-4-1) | (L1) Ensure 'MSS: (DisableIPSourceRouting IPv6) IP source routing protection level (protects against packet spoofing)' is set to 'Enabled: Highest protection, source routing is completely disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.4.2](chapters/18-administrative-templates-computer.md#rec-18-4-2) | (L1) Ensure 'MSS: (DisableIPSourceRouting) IP source routing protection level (protects against packet spoofing)' is set to 'Enabled: Highest protection, source routing is completely disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.4.3](chapters/18-administrative-templates-computer.md#rec-18-4-3) | (L1) Ensure 'MSS: (EnableICMPRedirect) Allow ICMP redirects to override OSPF generated routes' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.4.4](chapters/18-administrative-templates-computer.md#rec-18-4-4) | (L1) Ensure 'MSS: (NoNameReleaseOnDemand) Allow the computer to ignore NetBIOS name release requests except from WINS servers' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.5.4.1](chapters/18-administrative-templates-computer.md#rec-18-5-4-1) | (L1) Ensure 'Turn off multicast name resolution' is set to 'Enabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [18.5.8.1](chapters/18-administrative-templates-computer.md#rec-18-5-8-1) | (L1) Ensure 'Enable insecure guest logons' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.5.11.2](chapters/18-administrative-templates-computer.md#rec-18-5-11-2) | (L1) Ensure 'Prohibit installation and configuration of Network Bridge on your DNS domain network' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.5.11.3](chapters/18-administrative-templates-computer.md#rec-18-5-11-3) | (L1) Ensure 'Prohibit use of Internet Connection Sharing on your DNS domain network' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.5.14.1](chapters/18-administrative-templates-computer.md#rec-18-5-14-1) | (L1) Ensure 'Hardened UNC Paths' is set to 'Enabled, with "Require Mutual Authentication" and "Require Integrity" set for all NETLOGON and SYSVOL shares' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.5.21.1](chapters/18-administrative-templates-computer.md#rec-18-5-21-1) | (L1) Ensure 'Minimize the number of simultaneous connections to the Internet or a Windows Domain' is set to 'Enabled: 1 = Minimize simultaneous connections' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.6.1](chapters/18-administrative-templates-computer.md#rec-18-6-1) | (L1) Ensure 'Allow Print Spooler to accept client connections' is set to 'Disabled' | Automated | Level 1 - Domain Controller |
| [18.8.3.1](chapters/18-administrative-templates-computer.md#rec-18-8-3-1) | (L1) Ensure 'Include command line in process creation events' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.8.4.1](chapters/18-administrative-templates-computer.md#rec-18-8-4-1) | (L1) Ensure 'Encryption Oracle Remediation' is set to 'Enabled: Force Updated Clients' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.8.4.2](chapters/18-administrative-templates-computer.md#rec-18-8-4-2) | (L1) Ensure 'Remote host allows delegation of non- exportable credentials' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.8.5.1](chapters/18-administrative-templates-computer.md#rec-18-8-5-1) | (NG) Ensure 'Turn On Virtualization Based Security' is set to 'Enabled' | Automated | Next Generation Windows Security - Domain Controller, Next Generation Windows Security - Member Server |
| [18.8.5.2](chapters/18-administrative-templates-computer.md#rec-18-8-5-2) | (NG) Ensure 'Turn On Virtualization Based Security: Select Platform Security Level' is set to 'Secure Boot and DMA Protection' | Automated | Next Generation Windows Security - Domain Controller, Next Generation Windows Security - Member Server |
| [18.8.5.3](chapters/18-administrative-templates-computer.md#rec-18-8-5-3) | (NG) Ensure 'Turn On Virtualization Based Security: Virtualization Based Protection of Code Integrity' is set to 'Enabled with UEFI lock' | Automated | Next Generation Windows Security - Domain Controller, Next Generation Windows Security - Member Server |
| [18.8.5.4](chapters/18-administrative-templates-computer.md#rec-18-8-5-4) | (NG) Ensure 'Turn On Virtualization Based Security: Require UEFI Memory Attributes Table' is set to 'True (checked)' | Automated | Next Generation Windows Security - Domain Controller, Next Generation Windows Security - Member Server |
| [18.8.5.5](chapters/18-administrative-templates-computer.md#rec-18-8-5-5) | (NG) Ensure 'Turn On Virtualization Based Security: Credential Guard Configuration' is set to 'Enabled with UEFI lock' (MS Only) | Automated | Next Generation Windows Security - Member Server |
| [18.8.5.6](chapters/18-administrative-templates-computer.md#rec-18-8-5-6) | (NG) Ensure 'Turn On Virtualization Based Security: Credential Guard Configuration' is set to 'Disabled' (DC Only) | Automated | Next Generation Windows Security - Domain Controller |
| [18.8.5.7](chapters/18-administrative-templates-computer.md#rec-18-8-5-7) | (NG) Ensure 'Turn On Virtualization Based Security: Secure Launch Configuration' is set to 'Enabled' | Automated | Next Generation Windows Security - Domain Controller, Next Generation Windows Security - Member Server |
| [18.8.14.1](chapters/18-administrative-templates-computer.md#rec-18-8-14-1) | (L1) Ensure 'Boot-Start Driver Initialization Policy' is set to 'Enabled: Good, unknown and bad but critical' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.8.21.2](chapters/18-administrative-templates-computer.md#rec-18-8-21-2) | (L1) Ensure 'Configure registry policy processing: Do not apply during periodic background processing' is set to 'Enabled: FALSE' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.8.21.3](chapters/18-administrative-templates-computer.md#rec-18-8-21-3) | (L1) Ensure 'Configure registry policy processing: Process even if the Group Policy objects have not changed' is set to 'Enabled: TRUE' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.8.21.4](chapters/18-administrative-templates-computer.md#rec-18-8-21-4) | (L1) Ensure 'Continue experiences on this device' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.8.21.5](chapters/18-administrative-templates-computer.md#rec-18-8-21-5) | (L1) Ensure 'Turn off background refresh of Group Policy' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.8.22.1.1](chapters/18-administrative-templates-computer.md#rec-18-8-22-1-1) | (L1) Ensure 'Turn off downloading of print drivers over HTTP' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.8.28.1](chapters/18-administrative-templates-computer.md#rec-18-8-28-1) | (L1) Ensure 'Block user from showing account details on sign-in' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.8.28.2](chapters/18-administrative-templates-computer.md#rec-18-8-28-2) | (L1) Ensure 'Do not display network selection UI' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.8.36.1](chapters/18-administrative-templates-computer.md#rec-18-8-36-1) | (L1) Ensure 'Configure Offer Remote Assistance' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.8.36.2](chapters/18-administrative-templates-computer.md#rec-18-8-36-2) | (L1) Ensure 'Configure Solicited Remote Assistance' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.8.37.1](chapters/18-administrative-templates-computer.md#rec-18-8-37-1) | (L1) Ensure 'Enable RPC Endpoint Mapper Client Authentication' is set to 'Enabled' (MS only) | Automated | Level 1 - Member Server |
| [18.8.40.1](chapters/18-administrative-templates-computer.md#rec-18-8-40-1) | (L1) Ensure 'Configure validation of ROCA-vulnerable WHfB keys during authentication' is set to 'Enabled: Audit' or higher (DC only) | Automated | Level 1 - Domain Controller |
| [18.9.6.1](chapters/18-administrative-templates-computer.md#rec-18-9-6-1) | (L1) Ensure 'Allow Microsoft accounts to be optional' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.14.1](chapters/18-administrative-templates-computer.md#rec-18-9-14-1) | (L1) Ensure 'Turn off cloud consumer account state content' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.14.2](chapters/18-administrative-templates-computer.md#rec-18-9-14-2) | (L1) Ensure 'Turn off Microsoft consumer experiences' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.16.1](chapters/18-administrative-templates-computer.md#rec-18-9-16-1) | (L1) Ensure 'Do not display the password reveal button' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.16.2](chapters/18-administrative-templates-computer.md#rec-18-9-16-2) | (L1) Ensure 'Enumerate administrator accounts on elevation' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.17.1](chapters/18-administrative-templates-computer.md#rec-18-9-17-1) | (L1) Ensure 'Allow Diagnostic Data' is set to 'Enabled: Send required diagnostic data' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.27.1.1](chapters/18-administrative-templates-computer.md#rec-18-9-27-1-1) | (L1) Ensure 'Application: Control Event Log behavior when the log file reaches its maximum size' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.27.1.2](chapters/18-administrative-templates-computer.md#rec-18-9-27-1-2) | (L1) Ensure 'Application: Specify the maximum log file size (KB)' is set to 'Enabled: 32,768 or greater' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.27.2.1](chapters/18-administrative-templates-computer.md#rec-18-9-27-2-1) | (L1) Ensure 'Security: Control Event Log behavior when the log file reaches its maximum size' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.27.2.2](chapters/18-administrative-templates-computer.md#rec-18-9-27-2-2) | (L1) Ensure 'Security: Specify the maximum log file size (KB)' is set to 'Enabled: 196,608 or greater' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.27.3.1](chapters/18-administrative-templates-computer.md#rec-18-9-27-3-1) | (L1) Ensure 'Setup: Control Event Log behavior when the log file reaches its maximum size' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.27.3.2](chapters/18-administrative-templates-computer.md#rec-18-9-27-3-2) | (L1) Ensure 'Setup: Specify the maximum log file size (KB)' is set to 'Enabled: 32,768 or greater' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.27.4.1](chapters/18-administrative-templates-computer.md#rec-18-9-27-4-1) | (L1) Ensure 'System: Control Event Log behavior when the log file reaches its maximum size' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.27.4.2](chapters/18-administrative-templates-computer.md#rec-18-9-27-4-2) | (L1) Ensure 'System: Specify the maximum log file size (KB)' is set to 'Enabled: 32,768 or greater' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.31.2](chapters/18-administrative-templates-computer.md#rec-18-9-31-2) | (L1) Ensure 'Turn off Data Execution Prevention for Explorer' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.31.3](chapters/18-administrative-templates-computer.md#rec-18-9-31-3) | (L1) Ensure 'Turn off heap termination on corruption' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.31.4](chapters/18-administrative-templates-computer.md#rec-18-9-31-4) | (L1) Ensure 'Turn off shell protocol protected mode' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.46.1](chapters/18-administrative-templates-computer.md#rec-18-9-46-1) | (L1) Ensure 'Block all consumer Microsoft account user authentication' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.47.4.1](chapters/18-administrative-templates-computer.md#rec-18-9-47-4-1) | (L1) Ensure 'Configure local setting override for reporting to Microsoft MAPS' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.47.5.1.1](chapters/18-administrative-templates-computer.md#rec-18-9-47-5-1-1) | (L1) Ensure 'Configure Attack Surface Reduction rules' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.47.5.1.2](chapters/18-administrative-templates-computer.md#rec-18-9-47-5-1-2) | (L1) Ensure 'Configure Attack Surface Reduction rules: Set the state for each ASR rule' is configured | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.47.5.3.1](chapters/18-administrative-templates-computer.md#rec-18-9-47-5-3-1) | (L1) Ensure 'Prevent users and apps from accessing dangerous websites' is set to 'Enabled: Block' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.47.9.1](chapters/18-administrative-templates-computer.md#rec-18-9-47-9-1) | (L1) Ensure 'Scan all downloaded files and attachments' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.47.9.2](chapters/18-administrative-templates-computer.md#rec-18-9-47-9-2) | (L1) Ensure 'Turn off real-time protection' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.47.9.3](chapters/18-administrative-templates-computer.md#rec-18-9-47-9-3) | (L1) Ensure 'Turn on behavior monitoring' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.47.9.4](chapters/18-administrative-templates-computer.md#rec-18-9-47-9-4) | (L1) Ensure 'Turn on script scanning' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.47.12.1](chapters/18-administrative-templates-computer.md#rec-18-9-47-12-1) | (L1) Ensure 'Turn on e-mail scanning' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.47.15](chapters/18-administrative-templates-computer.md#rec-18-9-47-15) | (L1) Ensure 'Configure detection for potentially unwanted applications' is set to 'Enabled: Block' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.47.16](chapters/18-administrative-templates-computer.md#rec-18-9-47-16) | (L1) Ensure 'Turn off Microsoft Defender AntiVirus' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.65.2.2](chapters/18-administrative-templates-computer.md#rec-18-9-65-2-2) | (L1) Ensure 'Do not allow passwords to be saved' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.65.3.3.1](chapters/18-administrative-templates-computer.md#rec-18-9-65-3-3-1) | (L1) Ensure 'Do not allow drive redirection' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.65.3.9.1](chapters/18-administrative-templates-computer.md#rec-18-9-65-3-9-1) | (L1) Ensure 'Always prompt for password upon connection' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.65.3.9.2](chapters/18-administrative-templates-computer.md#rec-18-9-65-3-9-2) | (L1) Ensure 'Require secure RPC communication' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.65.3.9.3](chapters/18-administrative-templates-computer.md#rec-18-9-65-3-9-3) | (L1) Ensure 'Set client connection encryption level' is set to 'Enabled: High Level' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.65.3.11.1](chapters/18-administrative-templates-computer.md#rec-18-9-65-3-11-1) | (L1) Ensure 'Do not delete temp folders upon exit' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.65.3.11.2](chapters/18-administrative-templates-computer.md#rec-18-9-65-3-11-2) | (L1) Ensure 'Do not use temporary folders per session' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.66.1](chapters/18-administrative-templates-computer.md#rec-18-9-66-1) | (L1) Ensure 'Prevent downloading of enclosures' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.67.2](chapters/18-administrative-templates-computer.md#rec-18-9-67-2) | (L1) Ensure 'Allow indexing of encrypted files' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.85.1.1](chapters/18-administrative-templates-computer.md#rec-18-9-85-1-1) | (L1) Ensure 'Configure Windows Defender SmartScreen' is set to 'Enabled: Warn and prevent bypass' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.90.1](chapters/18-administrative-templates-computer.md#rec-18-9-90-1) | (L1) Ensure 'Allow user control over installs' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.90.2](chapters/18-administrative-templates-computer.md#rec-18-9-90-2) | (L1) Ensure 'Always install with elevated privileges' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.91.1](chapters/18-administrative-templates-computer.md#rec-18-9-91-1) | (L1) Ensure 'Sign-in and lock last interactive user automatically after a restart' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.100.1](chapters/18-administrative-templates-computer.md#rec-18-9-100-1) | (L1) Ensure 'Turn on PowerShell Script Block Logging' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.100.2](chapters/18-administrative-templates-computer.md#rec-18-9-100-2) | (L1) Ensure 'Turn on PowerShell Transcription' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.102.1.1](chapters/18-administrative-templates-computer.md#rec-18-9-102-1-1) | (L1) Ensure 'Allow Basic authentication' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.102.1.2](chapters/18-administrative-templates-computer.md#rec-18-9-102-1-2) | (L1) Ensure 'Allow unencrypted traffic' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.102.1.3](chapters/18-administrative-templates-computer.md#rec-18-9-102-1-3) | (L1) Ensure 'Disallow Digest authentication' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.102.2.1](chapters/18-administrative-templates-computer.md#rec-18-9-102-2-1) | (L1) Ensure 'Allow Basic authentication' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.102.2.2](chapters/18-administrative-templates-computer.md#rec-18-9-102-2-2) | (L1) Ensure 'Allow unencrypted traffic' is set to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.102.2.3](chapters/18-administrative-templates-computer.md#rec-18-9-102-2-3) | (L1) Ensure 'Disallow WinRM from storing RunAs credentials' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [18.9.105.2.1](chapters/18-administrative-templates-computer.md#rec-18-9-105-2-1) | (L1) Ensure 'Prevent users from modifying settings' is set to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
