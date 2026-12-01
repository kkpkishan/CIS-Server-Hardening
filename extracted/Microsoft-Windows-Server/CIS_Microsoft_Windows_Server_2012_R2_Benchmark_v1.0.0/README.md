# CIS Microsoft Windows Server 2012 R2 v1.0.0

Source PDF: `CIS_Microsoft_Windows_Server_2012_R2_Benchmark_v1.0.0.pdf` · released 09-15-2014

| | |
|---|---|
| Recommendations | 215 |
| Assessment status | not stated in this PDF |
| Level 1 / Level 2 | 215 / 0 |
| Word coverage | 67,062 / 67,062 words of the PDF |
| Validation | **PASS_WITH_WARNINGS** (0 errors, 1 warnings; see `validation.json`) |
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
- [9 Windows Firewall With Advanced Security](chapters/09-windows-firewall-with-advanced-security.md)
- [10 Network List Manager Policies](chapters/10-network-list-manager-policies.md)
- [11 Wireless Network (IEEE 802.11) Policies](chapters/11-wireless-network-ieee-802-11-policies.md)
- [12 Public Key Policies](chapters/12-public-key-policies.md)
- [13 Software Restriction Policies](chapters/13-software-restriction-policies.md)
- [14 Network Access Protection NAP Client Configuration](chapters/14-network-access-protection-nap-client-configuration.md)
- [15 Application Control Policies AppLocker](chapters/15-application-control-policies-applocker.md)
- [16 IP Security Policies](chapters/16-ip-security-policies.md)
- [17 Advanced Audit Policy Configuration](chapters/17-advanced-audit-policy-configuration.md)
- [18 Administrative Templates (Computer)](chapters/18-administrative-templates-computer.md)
- [19 Administrative Templates (User)](chapters/19-administrative-templates-user.md)

## Profile definitions

The following configuration profiles are defined by this Benchmark:

 **Level 1 - Domain Controller**

Items in this profile apply to Domain Controllers intend to:

`o` be practical and prudent; `o` provide a clear security benefit; and `o` not inhibit the utility of the technology beyond acceptable means.

 **Level 1 - Member Server**

Items in this profile apply to Member Servers intend to:

`o` be practical and prudent; `o` provide a clear security benefit; and `o` not inhibit the utility of the technology beyond acceptable means.

Items in this profile also apply to Member Servers that have the following Roles enabled:

`o` AD Certificate Services `o` DHCP Server `o` DNS Server `o` File Server `o` Hyper-V `o` Network Policy and Access Services `o` Print Server `o` Remote Access Services `o` Remote Desktop Services `o` Web Server

## Recommendations

| ID | Title | Status | Profile |
|---|---|---|---|
| [1.1.1](chapters/01-account-policies.md#rec-1-1-1) | Set 'Enforce password history' to '24 or more password(s)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [1.1.2](chapters/01-account-policies.md#rec-1-1-2) | Set 'Maximum password age' to '60 or fewer day(s)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [1.1.3](chapters/01-account-policies.md#rec-1-1-3) | Set 'Minimum password age' to '1 or more day(s)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [1.1.4](chapters/01-account-policies.md#rec-1-1-4) | Set 'Minimum password length' to '14 or more character(s)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [1.1.5](chapters/01-account-policies.md#rec-1-1-5) | Set 'Password must meet complexity requirements' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [1.1.6](chapters/01-account-policies.md#rec-1-1-6) | Set 'Store passwords using reversible encryption' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [1.2.1](chapters/01-account-policies.md#rec-1-2-1) | Set 'Account lockout duration' to '15 or more minute(s)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [1.2.2](chapters/01-account-policies.md#rec-1-2-2) | Set 'Account lockout threshold' to '5 or fewer but not 0 invalid logon attempt(s)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [1.2.3](chapters/01-account-policies.md#rec-1-2-3) | Set 'Reset account lockout counter after' to '15 or more minute(s)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.1](chapters/02-local-policies.md#rec-2-2-1) | Set 'Access Credential Manager as a trusted caller' to 'No One' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.2](chapters/02-local-policies.md#rec-2-2-2) | Set 'Access this computer from the network' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.3](chapters/02-local-policies.md#rec-2-2-3) | Set 'Act as part of the operating system' to 'No One' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.4](chapters/02-local-policies.md#rec-2-2-4) | Set 'Add workstations to domain' to 'Administrators' | Scored |   Level 1 - Domain Controller |
| [2.2.5](chapters/02-local-policies.md#rec-2-2-5) | Set 'Adjust memory quotas for a process' to 'Administrators, LOCAL SERVICE, NETWORK SERVICE' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.6](chapters/02-local-policies.md#rec-2-2-6) | Set 'Allow log on locally' to 'Administrators' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.7](chapters/02-local-policies.md#rec-2-2-7) | Set 'Allow log on through Remote Desktop Services' to 'Administrators' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.8](chapters/02-local-policies.md#rec-2-2-8) | Set 'Back up files and directories' to 'Administrators' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.9](chapters/02-local-policies.md#rec-2-2-9) | Set 'Change the system time' to 'Administrators, LOCAL SERVICE' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.10](chapters/02-local-policies.md#rec-2-2-10) | Set 'Change the time zone' to 'Administrators, LOCAL SERVICE' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.11](chapters/02-local-policies.md#rec-2-2-11) | Set 'Create a pagefile' to 'Administrators' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.12](chapters/02-local-policies.md#rec-2-2-12) | Set 'Create a token object' to 'No One' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.13](chapters/02-local-policies.md#rec-2-2-13) | Set 'Create global objects' to 'Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.14](chapters/02-local-policies.md#rec-2-2-14) | Set 'Create permanent shared objects' to 'No One' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.15](chapters/02-local-policies.md#rec-2-2-15) | Set 'Create symbolic links' to 'Administrators' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.16](chapters/02-local-policies.md#rec-2-2-16) | Set 'Debug programs' to 'Administrators' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.17](chapters/02-local-policies.md#rec-2-2-17) | Set 'Deny access to this computer from the network' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.18](chapters/02-local-policies.md#rec-2-2-18) | Set 'Deny log on as a batch job' to include 'Guests' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.19](chapters/02-local-policies.md#rec-2-2-19) | Set 'Deny log on as a service' to include 'Guests' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.20](chapters/02-local-policies.md#rec-2-2-20) | Set 'Deny log on locally' to include 'Guests' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.21](chapters/02-local-policies.md#rec-2-2-21) | Set 'Deny log on through Remote Desktop Services' to include 'Guests, Local account' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.22](chapters/02-local-policies.md#rec-2-2-22) | Set 'Enable computer and user accounts to be trusted for delegation' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.23](chapters/02-local-policies.md#rec-2-2-23) | Set 'Force shutdown from a remote system' to 'Administrators' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.24](chapters/02-local-policies.md#rec-2-2-24) | Set 'Generate security audits' to 'LOCAL SERVICE, NETWORK SERVICE' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.25](chapters/02-local-policies.md#rec-2-2-25) | Set 'Impersonate a client after authentication' to 'Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.26](chapters/02-local-policies.md#rec-2-2-26) | Set 'Increase scheduling priority' to 'Administrators' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.27](chapters/02-local-policies.md#rec-2-2-27) | Set 'Load and unload device drivers' to 'Administrators' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.28](chapters/02-local-policies.md#rec-2-2-28) | Set 'Lock pages in memory' to 'No One' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.29](chapters/02-local-policies.md#rec-2-2-29) | Set 'Manage auditing and security log' to 'Administrators' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.30](chapters/02-local-policies.md#rec-2-2-30) | Set 'Modify an object label' to 'No One' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.31](chapters/02-local-policies.md#rec-2-2-31) | Set 'Modify firmware environment values' to 'Administrators' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.32](chapters/02-local-policies.md#rec-2-2-32) | Set 'Perform volume maintenance tasks' to 'Administrators' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.33](chapters/02-local-policies.md#rec-2-2-33) | Set 'Profile single process' to 'Administrators' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.34](chapters/02-local-policies.md#rec-2-2-34) | Set 'Profile system performance' to 'Administrators, NT SERVICE\WdiServiceHost' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.35](chapters/02-local-policies.md#rec-2-2-35) | Set 'Replace a process level token' to 'LOCAL SERVICE, NETWORK SERVICE' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.36](chapters/02-local-policies.md#rec-2-2-36) | Set 'Restore files and directories' to 'Administrators' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.37](chapters/02-local-policies.md#rec-2-2-37) | Set 'Shut down the system' to 'Administrators' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.38](chapters/02-local-policies.md#rec-2-2-38) | Set 'Synchronize directory service data' to 'No One' | Scored |   Level 1 - Domain Controller |
| [2.2.39](chapters/02-local-policies.md#rec-2-2-39) | Set 'Take ownership of files or other objects' to 'Administrators' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.1.1](chapters/02-local-policies.md#rec-2-3-1-1) | Set 'Accounts: Limit local account use of blank passwords to console logon only' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.1.2](chapters/02-local-policies.md#rec-2-3-1-2) | Configure 'Accounts: Rename administrator account' | Scored |   Level 1 - Member Server |
| [2.3.1.3](chapters/02-local-policies.md#rec-2-3-1-3) | Configure 'Accounts: Rename guest account' | Scored |   Level 1 - Member Server |
| [2.3.2.1](chapters/02-local-policies.md#rec-2-3-2-1) | Set 'Audit: Force audit policy subcategory settings (Windows Vista or later) to override audit policy category settings' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.2.2](chapters/02-local-policies.md#rec-2-3-2-2) | Set 'Audit: Shut down system immediately if unable to log security audits' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.4.1](chapters/02-local-policies.md#rec-2-3-4-1) | Set 'Devices: Allowed to format and eject removable media' to 'Administrators' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.4.2](chapters/02-local-policies.md#rec-2-3-4-2) | Set 'Devices: Prevent users from installing printer drivers' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.5.1](chapters/02-local-policies.md#rec-2-3-5-1) | Set 'Domain controller: Allow server operators to schedule tasks' to 'Disabled' | Scored |   Level 1 - Domain Controller |
| [2.3.5.2](chapters/02-local-policies.md#rec-2-3-5-2) | Set 'Domain controller: LDAP server signing requirements' to 'Require signing' | Scored |   Level 1 - Domain Controller |
| [2.3.5.3](chapters/02-local-policies.md#rec-2-3-5-3) | Set 'Domain controller: Refuse machine account password changes' to 'Disabled' | Scored |   Level 1 - Domain Controller |
| [2.3.6.1](chapters/02-local-policies.md#rec-2-3-6-1) | Set 'Domain member: Digitally encrypt or sign secure channel data (always)' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.6.2](chapters/02-local-policies.md#rec-2-3-6-2) | Set 'Domain member: Digitally encrypt secure channel data (when possible)' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.6.3](chapters/02-local-policies.md#rec-2-3-6-3) | Set 'Domain member: Digitally sign secure channel data (when possible)' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.6.4](chapters/02-local-policies.md#rec-2-3-6-4) | Set 'Domain member: Disable machine account password changes' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.6.5](chapters/02-local-policies.md#rec-2-3-6-5) | Set 'Domain member: Maximum machine account password age' to '30 or fewer day(s)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.6.6](chapters/02-local-policies.md#rec-2-3-6-6) | Set 'Domain member: Require strong (Windows 2000 or later) session key' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.7.1](chapters/02-local-policies.md#rec-2-3-7-1) | Set 'Interactive logon: Do not display last user name' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.7.2](chapters/02-local-policies.md#rec-2-3-7-2) | Set 'Interactive logon: Do not require CTRL+ALT+DEL' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.7.3](chapters/02-local-policies.md#rec-2-3-7-3) | Set 'Interactive logon: Machine inactivity limit' to '900 or fewer seconds' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.7.4](chapters/02-local-policies.md#rec-2-3-7-4) | Configure 'Interactive logon: Message text for users attempting to log on' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.7.5](chapters/02-local-policies.md#rec-2-3-7-5) | Configure 'Interactive logon: Message title for users attempting to log on' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.7.6](chapters/02-local-policies.md#rec-2-3-7-6) | Set 'Interactive logon: Number of previous logons to cache (in case domain controller is not available)' to '4 or fewer logon(s)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.7.7](chapters/02-local-policies.md#rec-2-3-7-7) | Set 'Interactive logon: Prompt user to change password before expiration' to 'between 5 and 14 days' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.7.8](chapters/02-local-policies.md#rec-2-3-7-8) | Set 'Interactive logon: Smart card removal behavior' to 'Lock Workstation' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.8.1](chapters/02-local-policies.md#rec-2-3-8-1) | Set 'Microsoft network client: Digitally sign communications (always)' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.8.2](chapters/02-local-policies.md#rec-2-3-8-2) | Set 'Microsoft network client: Digitally sign communications (if server agrees)' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.8.3](chapters/02-local-policies.md#rec-2-3-8-3) | Set 'Microsoft network client: Send unencrypted password to third-party SMB servers' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.9.1](chapters/02-local-policies.md#rec-2-3-9-1) | Set 'Microsoft network server: Amount of idle time required before suspending session' to '15 or fewer minute(s)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.9.2](chapters/02-local-policies.md#rec-2-3-9-2) | Set 'Microsoft network server: Digitally sign communications (always)' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.9.3](chapters/02-local-policies.md#rec-2-3-9-3) | Set 'Microsoft network server: Digitally sign communications (if client agrees)' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.9.4](chapters/02-local-policies.md#rec-2-3-9-4) | Set 'Microsoft network server: Disconnect clients when logon hours expire' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.9.5](chapters/02-local-policies.md#rec-2-3-9-5) | Set 'Microsoft network server: Server SPN target name validation level' to 'Accept if provided by client' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.10.1](chapters/02-local-policies.md#rec-2-3-10-1) | Set 'MSS: (AutoAdminLogon) Enable Automatic Logon (not recommended)' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.10.2](chapters/02-local-policies.md#rec-2-3-10-2) | Set 'MSS: (DisableIPSourceRouting IPv6) IP source routing protection level (protects against packet spoofing)' to 'Highest protection, source routing is completely disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.10.3](chapters/02-local-policies.md#rec-2-3-10-3) | Set 'MSS: (DisableIPSourceRouting) IP source routing protection level (protects against packet spoofing)' to 'Highest protection, source routing is completely disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.10.4](chapters/02-local-policies.md#rec-2-3-10-4) | Set 'MSS: (SafeDllSearchMode) Enable Safe DLL search mode (recommended)' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.10.5](chapters/02-local-policies.md#rec-2-3-10-5) | Set 'MSS: (ScreenSaverGracePeriod) The time in seconds before the screen saver grace period expires (0 recommended)' to '5 or fewer seconds' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.10.6](chapters/02-local-policies.md#rec-2-3-10-6) | Set 'MSS: (WarningLevel) Percentage threshold for the security event log at which the system will generate a warning' to '90% or less' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.11.1](chapters/02-local-policies.md#rec-2-3-11-1) | Set 'Network access: Allow anonymous SID/Name translation' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.11.2](chapters/02-local-policies.md#rec-2-3-11-2) | Set 'Network access: Do not allow anonymous enumeration of SAM accounts' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.11.3](chapters/02-local-policies.md#rec-2-3-11-3) | Set 'Network access: Do not allow anonymous enumeration of SAM accounts and shares' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.11.4](chapters/02-local-policies.md#rec-2-3-11-4) | Set 'Network access: Let Everyone permissions apply to anonymous users' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.11.5](chapters/02-local-policies.md#rec-2-3-11-5) | Set 'Network access: Remotely accessible registry paths' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.11.6](chapters/02-local-policies.md#rec-2-3-11-6) | Set 'Network access: Remotely accessible registry paths and sub-paths' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.11.7](chapters/02-local-policies.md#rec-2-3-11-7) | Set 'Network access: Restrict anonymous access to Named Pipes and Shares' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.11.8](chapters/02-local-policies.md#rec-2-3-11-8) | Set 'Network access: Sharing and security model for local accounts' to 'Classic - local users authenticate as themselves' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.12.1](chapters/02-local-policies.md#rec-2-3-12-1) | Set 'Network security: Allow Local System to use computer identity for NTLM' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.12.2](chapters/02-local-policies.md#rec-2-3-12-2) | Set 'Network security: Allow LocalSystem NULL session fallback' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.12.3](chapters/02-local-policies.md#rec-2-3-12-3) | Set 'Network security: Do not store LAN Manager hash value on next password change' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.12.4](chapters/02-local-policies.md#rec-2-3-12-4) | Set 'Network security: Force logoff when logon hours expire' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.12.5](chapters/02-local-policies.md#rec-2-3-12-5) | Set 'Network security: LAN Manager authentication level' to 'Send NTLMv2 response only. Refuse LM & NTLM' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.12.6](chapters/02-local-policies.md#rec-2-3-12-6) | Set 'Network security: LDAP client signing requirements' to 'Negotiate signing' or higher | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.12.7](chapters/02-local-policies.md#rec-2-3-12-7) | Set 'Network security: Minimum session security for NTLM SSP based (including secure RPC) clients' to 'Require NTLMv2 session security,Require 128-bit encryption' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.12.8](chapters/02-local-policies.md#rec-2-3-12-8) | Set 'Network security: Minimum session security for NTLM SSP based (including secure RPC) servers' to 'Require NTLMv2 session security,Require 128-bit encryption' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.13.1](chapters/02-local-policies.md#rec-2-3-13-1) | Set 'Recovery console: Allow automatic administrative logon' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.13.2](chapters/02-local-policies.md#rec-2-3-13-2) | Set 'Recovery console: Allow floppy copy and access to all drives and all folders' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.14.1](chapters/02-local-policies.md#rec-2-3-14-1) | Set 'Shutdown: Allow system to be shut down without having to log on' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.14.2](chapters/02-local-policies.md#rec-2-3-14-2) | Set 'Shutdown: Clear virtual memory pagefile' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.16.1](chapters/02-local-policies.md#rec-2-3-16-1) | Set 'System objects: Require case insensitivity for non-Windows subsystems' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.16.2](chapters/02-local-policies.md#rec-2-3-16-2) | Set 'System objects: Strengthen default permissions of internal system objects (e.g. Symbolic Links)' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.18.1](chapters/02-local-policies.md#rec-2-3-18-1) | Set 'User Account Control: Admin Approval Mode for the Built- in Administrator account' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.18.2](chapters/02-local-policies.md#rec-2-3-18-2) | Set 'User Account Control: Allow UIAccess applications to prompt for elevation without using the secure desktop' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.18.3](chapters/02-local-policies.md#rec-2-3-18-3) | Set 'User Account Control: Behavior of the elevation prompt for administrators in Admin Approval Mode' to 'Prompt for consent for non- Windows binaries' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.18.4](chapters/02-local-policies.md#rec-2-3-18-4) | Set 'User Account Control: Behavior of the elevation prompt for standard users' to 'Automatically deny elevation requests' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.18.5](chapters/02-local-policies.md#rec-2-3-18-5) | Set 'User Account Control: Detect application installations and prompt for elevation' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.18.6](chapters/02-local-policies.md#rec-2-3-18-6) | Set 'User Account Control: Only elevate executables that are signed and validated' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.18.7](chapters/02-local-policies.md#rec-2-3-18-7) | Set 'User Account Control: Only elevate UIAccess applications that are installed in secure locations' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.18.8](chapters/02-local-policies.md#rec-2-3-18-8) | Set 'User Account Control: Run all administrators in Admin Approval Mode' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.18.9](chapters/02-local-policies.md#rec-2-3-18-9) | Set 'User Account Control: Switch to the secure desktop when prompting for elevation' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.18.10](chapters/02-local-policies.md#rec-2-3-18-10) | Set 'User Account Control: Virtualize file and registry write failures to per-user locations' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.1.1](chapters/09-windows-firewall-with-advanced-security.md#rec-9-1-1) | Set 'Windows Firewall: Domain: Firewall state' to 'On (recommended)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.1.2](chapters/09-windows-firewall-with-advanced-security.md#rec-9-1-2) | Set 'Windows Firewall: Domain: Inbound connections' to 'Block (default)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.1.3](chapters/09-windows-firewall-with-advanced-security.md#rec-9-1-3) | Set 'Windows Firewall: Domain: Outbound connections' to 'Allow (default)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.1.4](chapters/09-windows-firewall-with-advanced-security.md#rec-9-1-4) | Set 'Windows Firewall: Domain: Display a notification' to 'Yes (default)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.1.5](chapters/09-windows-firewall-with-advanced-security.md#rec-9-1-5) | Set 'Windows Firewall: Domain: Allow unicast response' to 'No' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.1.6](chapters/09-windows-firewall-with-advanced-security.md#rec-9-1-6) | Set 'Windows Firewall: Domain: Apply local firewall rules' to 'Yes (default)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.1.7](chapters/09-windows-firewall-with-advanced-security.md#rec-9-1-7) | Set 'Windows Firewall: Domain: Apply local connection security rules' to 'Yes (default)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.1.8](chapters/09-windows-firewall-with-advanced-security.md#rec-9-1-8) | Set 'Windows Firewall: Domain: Logging: Name' to '%SYSTEMROOT%\System32\logfiles\firewall\domainfw.log' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.1.9](chapters/09-windows-firewall-with-advanced-security.md#rec-9-1-9) | Set 'Windows Firewall: Domain: Logging: Size limit (KB)' to '16384 KB or greater ' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.1.10](chapters/09-windows-firewall-with-advanced-security.md#rec-9-1-10) | Set 'Windows Firewall: Domain: Logging: Log dropped packets' to 'Yes' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.1.11](chapters/09-windows-firewall-with-advanced-security.md#rec-9-1-11) | Set 'Windows Firewall: Domain: Logging: Log successful connections' to 'Yes' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.2.1](chapters/09-windows-firewall-with-advanced-security.md#rec-9-2-1) | Set 'Windows Firewall: Private: Firewall state' to 'On (recommended)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.2.2](chapters/09-windows-firewall-with-advanced-security.md#rec-9-2-2) | Set 'Windows Firewall: Private: Inbound connections' to 'Block (default)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.2.3](chapters/09-windows-firewall-with-advanced-security.md#rec-9-2-3) | Set 'Windows Firewall: Private: Outbound connections' to 'Allow (default)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.2.4](chapters/09-windows-firewall-with-advanced-security.md#rec-9-2-4) | Set 'Windows Firewall: Private: Display a notification' to 'Yes (default)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.2.5](chapters/09-windows-firewall-with-advanced-security.md#rec-9-2-5) | Set 'Windows Firewall: Private: Allow unicast response' to 'No' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.2.6](chapters/09-windows-firewall-with-advanced-security.md#rec-9-2-6) | Set 'Windows Firewall: Private: Apply local firewall rules' to 'Yes (default)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.2.7](chapters/09-windows-firewall-with-advanced-security.md#rec-9-2-7) | Set 'Windows Firewall: Private: Apply local connection security rules' to 'Yes (default)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.2.8](chapters/09-windows-firewall-with-advanced-security.md#rec-9-2-8) | Set 'Windows Firewall: Private: Logging: Name' to '%SYSTEMROOT%\System32\logfiles\firewall\privatefw.log' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.2.9](chapters/09-windows-firewall-with-advanced-security.md#rec-9-2-9) | Set 'Windows Firewall: Private: Logging: Size limit (KB)' to '16384 KB or greater' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.2.10](chapters/09-windows-firewall-with-advanced-security.md#rec-9-2-10) | Set 'Windows Firewall: Private: Logging: Log dropped packets' to 'Yes' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.2.11](chapters/09-windows-firewall-with-advanced-security.md#rec-9-2-11) | Set 'Windows Firewall: Private: Logging: Log successful connections' to 'Yes' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.3.1](chapters/09-windows-firewall-with-advanced-security.md#rec-9-3-1) | Set 'Windows Firewall: Public: Firewall state' to 'On (recommended)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.3.2](chapters/09-windows-firewall-with-advanced-security.md#rec-9-3-2) | Set 'Windows Firewall: Public: Inbound connections' to 'Block (default)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.3.3](chapters/09-windows-firewall-with-advanced-security.md#rec-9-3-3) | Set 'Windows Firewall: Public: Outbound connections' to 'Allow (default)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.3.4](chapters/09-windows-firewall-with-advanced-security.md#rec-9-3-4) | Set 'Windows Firewall: Public: Display a notification' to 'Yes' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.3.5](chapters/09-windows-firewall-with-advanced-security.md#rec-9-3-5) | Set 'Windows Firewall: Public: Allow unicast response' to 'No' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.3.6](chapters/09-windows-firewall-with-advanced-security.md#rec-9-3-6) | Set 'Windows Firewall: Public: Apply local firewall rules' to 'Yes (default)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.3.7](chapters/09-windows-firewall-with-advanced-security.md#rec-9-3-7) | Set 'Windows Firewall: Public: Apply local connection security rules' to 'No' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.3.8](chapters/09-windows-firewall-with-advanced-security.md#rec-9-3-8) | Set 'Windows Firewall: Public: Logging: Name' to '%SYSTEMROOT%\System32\logfiles\firewall\publicfw.log' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.3.9](chapters/09-windows-firewall-with-advanced-security.md#rec-9-3-9) | Set 'Windows Firewall: Public: Logging: Size limit (KB)' to '16384 KB or greater' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.3.10](chapters/09-windows-firewall-with-advanced-security.md#rec-9-3-10) | Set 'Windows Firewall: Public: Logging: Log dropped packets' to 'Yes' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.3.11](chapters/09-windows-firewall-with-advanced-security.md#rec-9-3-11) | Set 'Windows Firewall: Public: Logging: Log successful connections' to 'Yes' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.1.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-1-1) | Set 'Audit Policy: Account Logon: Credential Validation' to 'Success and Failure' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.2.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-2-1) | Set 'Audit Policy: Account Management: Application Group Management' to 'No Auditing' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.2.2](chapters/17-advanced-audit-policy-configuration.md#rec-17-2-2) | Configure 'Audit Policy: Account Management: Computer Account Management' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.2.3](chapters/17-advanced-audit-policy-configuration.md#rec-17-2-3) | Set 'Audit Policy: Account Management: Distribution Group Management' to 'No Auditing' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.2.4](chapters/17-advanced-audit-policy-configuration.md#rec-17-2-4) | Set 'Audit Policy: Account Management: Other Account Management Events' to 'Success and Failure' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.2.5](chapters/17-advanced-audit-policy-configuration.md#rec-17-2-5) | Set 'Audit Policy: Account Management: Security Group Management' to 'Success and Failure' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.2.6](chapters/17-advanced-audit-policy-configuration.md#rec-17-2-6) | Set 'Audit Policy: Account Management: User Account Management' to 'Success and Failure' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.3.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-3-1) | Set 'Audit Policy: Detailed Tracking: Process Creation' to 'Success' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.4.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-4-1) | Set 'Audit Policy: DS Access: Directory Service Access' to 'Success and Failure' | Scored |   Level 1 - Domain Controller |
| [17.4.2](chapters/17-advanced-audit-policy-configuration.md#rec-17-4-2) | Set 'Audit Policy: DS Access: Directory Service Changes' to 'Success and Failure' | Scored |   Level 1 - Domain Controller |
| [17.5.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-5-1) | Set 'Audit Policy: Logon-Logoff: Account Lockout' to 'No Auditing' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.5.2](chapters/17-advanced-audit-policy-configuration.md#rec-17-5-2) | Set 'Audit Policy: Logon-Logoff: Logoff' to 'Success' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.5.3](chapters/17-advanced-audit-policy-configuration.md#rec-17-5-3) | Set 'Audit Policy: Logon-Logoff: Logon' to 'Success and Failure' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.5.4](chapters/17-advanced-audit-policy-configuration.md#rec-17-5-4) | Set 'Audit Policy: Logon-Logoff: Other Logon/Logoff Events' to 'No Auditing' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.5.5](chapters/17-advanced-audit-policy-configuration.md#rec-17-5-5) | Set 'Audit Policy: Logon-Logoff: Special Logon' to 'Success' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.6.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-6-1) | Set 'Audit Policy: Object Access: File System' to 'No Auditing' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.6.2](chapters/17-advanced-audit-policy-configuration.md#rec-17-6-2) | Set 'Audit Policy: Object Access: Handle Manipulation' to 'No Auditing' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.6.3](chapters/17-advanced-audit-policy-configuration.md#rec-17-6-3) | Set 'Audit Policy: Object Access: Registry' to 'No Auditing' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.6.4](chapters/17-advanced-audit-policy-configuration.md#rec-17-6-4) | Set 'Audit Policy: Object Access: Removable Storage' to 'No Auditing' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.7.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-7-1) | Set 'Audit Policy: Policy Change: Audit Policy Change' to 'Success and Failure' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.7.2](chapters/17-advanced-audit-policy-configuration.md#rec-17-7-2) | Set 'Audit Policy: Policy Change: Authentication Policy Change' to 'Success' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.8.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-8-1) | Set 'Audit Policy: Privilege Use: Sensitive Privilege Use' to 'Success and Failure' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.9.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-9-1) | Set 'Audit Policy: System: IPsec Driver' to 'Success and Failure' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.9.2](chapters/17-advanced-audit-policy-configuration.md#rec-17-9-2) | Set 'Audit Policy: System: Other System Events' to 'No Auditing' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.9.3](chapters/17-advanced-audit-policy-configuration.md#rec-17-9-3) | Set 'Audit Policy: System: Security State Change' to 'Success and Failure' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.9.4](chapters/17-advanced-audit-policy-configuration.md#rec-17-9-4) | Set 'Audit Policy: System: Security System Extension' to 'Success and Failure' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.9.5](chapters/17-advanced-audit-policy-configuration.md#rec-17-9-5) | Set 'Audit Policy: System: System Integrity' to 'Success and Failure' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.1.1.1](chapters/18-administrative-templates-computer.md#rec-18-1-1-1) | Set 'Prevent enabling lock screen camera' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.1.1.2](chapters/18-administrative-templates-computer.md#rec-18-1-1-2) | Set 'Prevent enabling lock screen slide show' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.4.1](chapters/18-administrative-templates-computer.md#rec-18-4-1) | Set 'Apply UAC restrictions to local accounts on network logons' to 'Enabled' | Scored |   Level 1 - Member Server |
| [18.4.2](chapters/18-administrative-templates-computer.md#rec-18-4-2) | Set 'WDigest Authentication' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.7.23.1](chapters/18-administrative-templates-computer.md#rec-18-7-23-1) | Set 'Do not display network selection UI' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.5.1](chapters/18-administrative-templates-computer.md#rec-18-8-5-1) | Set 'Allow Microsoft accounts to be optional' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.7.1](chapters/18-administrative-templates-computer.md#rec-18-8-7-1) | Set 'Turn off Autoplay' to 'Enabled:All drives' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.17.1](chapters/18-administrative-templates-computer.md#rec-18-8-17-1) | Ensure EMET is installed | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.17.2](chapters/18-administrative-templates-computer.md#rec-18-8-17-2) | Set 'Default Protections for Internet Explorer' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.17.3](chapters/18-administrative-templates-computer.md#rec-18-8-17-3) | Set 'Default Protections for Popular Software' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.17.4](chapters/18-administrative-templates-computer.md#rec-18-8-17-4) | Set 'Default Protections for Recommended Software' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.17.5](chapters/18-administrative-templates-computer.md#rec-18-8-17-5) | Set 'System ASLR' to 'Enabled:Application Opt-In' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.17.6](chapters/18-administrative-templates-computer.md#rec-18-8-17-6) | Set 'System DEP' to 'Enabled:Application Opt-Out' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.17.7](chapters/18-administrative-templates-computer.md#rec-18-8-17-7) | Set 'System SEHOP' to 'Enabled:Application Opt-Out' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.19.1.1](chapters/18-administrative-templates-computer.md#rec-18-8-19-1-1) | Set 'Application: Control Event Log behavior when the log file reaches its maximum size' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.19.1.2](chapters/18-administrative-templates-computer.md#rec-18-8-19-1-2) | Set 'Application: Maximum Log Size (KB)' to 'Enabled:32768 or greater' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.19.2.1](chapters/18-administrative-templates-computer.md#rec-18-8-19-2-1) | Set 'Security: Control Event Log behavior when the log file reaches its maximum size' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.19.2.2](chapters/18-administrative-templates-computer.md#rec-18-8-19-2-2) | Set 'Security: Maximum Log Size (KB)' to 'Enabled:196608 or greater' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.19.3.1](chapters/18-administrative-templates-computer.md#rec-18-8-19-3-1) | Set 'Setup: Control Event Log behavior when the log file reaches its maximum size' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.19.3.2](chapters/18-administrative-templates-computer.md#rec-18-8-19-3-2) | Set 'Setup: Maximum Log Size (KB)' to 'Enabled:32768 or greater' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.19.4.1](chapters/18-administrative-templates-computer.md#rec-18-8-19-4-1) | Set 'System: Control Event Log behavior when the log file reaches its maximum size' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.19.4.2](chapters/18-administrative-templates-computer.md#rec-18-8-19-4-2) | Set 'System: Maximum Log Size (KB)' to 'Enabled:32768 or greater' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.39.3.9.1](chapters/18-administrative-templates-computer.md#rec-18-8-39-3-9-1) | Set 'Set client connection encryption level: Encryption Level' to 'Enabled: High Level' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.41.1](chapters/18-administrative-templates-computer.md#rec-18-8-41-1) | Set 'Allow indexing of encrypted files' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.56.1](chapters/18-administrative-templates-computer.md#rec-18-8-56-1) | Set 'Always install with elevated privileges' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.57.1](chapters/18-administrative-templates-computer.md#rec-18-8-57-1) | Set 'Sign-in last interactive user automatically after a system- initiated restart' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.71.1](chapters/18-administrative-templates-computer.md#rec-18-8-71-1) | Set 'Configure Automatic Updates' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.71.2](chapters/18-administrative-templates-computer.md#rec-18-8-71-2) | Set 'Configure Automatic Updates: Scheduled install day' to '0 - Every day' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.71.3](chapters/18-administrative-templates-computer.md#rec-18-8-71-3) | Set 'Do not adjust default option to 'Install Updates and Shut Down' in Shut Down Windows dialog box' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.71.4](chapters/18-administrative-templates-computer.md#rec-18-8-71-4) | Set 'Do not display 'Install Updates and Shut Down' option in Shut Down Windows dialog box' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.71.5](chapters/18-administrative-templates-computer.md#rec-18-8-71-5) | Set 'No auto-restart with logged on users for scheduled automatic updates installations' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.71.6](chapters/18-administrative-templates-computer.md#rec-18-8-71-6) | Set 'Reschedule Automatic Updates scheduled installations' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [19.1.3.1](chapters/19-administrative-templates-user.md#rec-19-1-3-1) | Set 'Enable screen saver' to 'Enabled' | Scored |   Level 1 - Member Server |
| [19.1.3.2](chapters/19-administrative-templates-user.md#rec-19-1-3-2) | Set 'Force specific screen saver: Screen saver executable name' to 'Enabled:scrnsave.scr' | Scored |   Level 1 - Member Server |
| [19.1.3.3](chapters/19-administrative-templates-user.md#rec-19-1-3-3) | Set 'Password protect the screen saver' to 'Enabled' | Scored |   Level 1 - Member Server |
| [19.1.3.4](chapters/19-administrative-templates-user.md#rec-19-1-3-4) | Set 'Screen saver timeout:Seconds' to 'Enabled:900 or fewer seconds' | Scored |   Level 1 - Member Server |
| [19.5.1.1](chapters/19-administrative-templates-user.md#rec-19-5-1-1) | Set 'Turn off toast notifications on the lock screen' to 'Enabled' | Scored |   Level 1 - Member Server |
