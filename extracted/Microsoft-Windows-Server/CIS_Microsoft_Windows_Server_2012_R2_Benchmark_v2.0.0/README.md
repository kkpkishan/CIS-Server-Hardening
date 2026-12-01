# CIS Microsoft Windows Server 2012 R2 v2.0.0

Source PDF: `CIS_Microsoft_Windows_Server_2012_R2_Benchmark_v2.0.0.pdf` · released 09-30-2015

| | |
|---|---|
| Recommendations | 301 |
| Assessment status | not stated in this PDF |
| Level 1 / Level 2 | 253 / 48 |
| Word coverage | 86,239 / 86,239 words of the PDF |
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
- [9 Windows Firewall With Advanced Security](chapters/09-windows-firewall-with-advanced-security.md)
- [10 Network List Manager Policies](chapters/10-network-list-manager-policies.md)
- [11 Wireless Network (IEEE 802.11) Policies](chapters/11-wireless-network-ieee-802-11-policies.md)
- [12 Public Key Policies](chapters/12-public-key-policies.md)
- [13 Software Restriction Policies](chapters/13-software-restriction-policies.md)
- [14 Network Access Protection NAP Client Configuration](chapters/14-network-access-protection-nap-client-configuration.md)
- [15 Application Control Policies](chapters/15-application-control-policies.md)
- [16 IP Security Policies](chapters/16-ip-security-policies.md)
- [17 Advanced Audit Policy Configuration](chapters/17-advanced-audit-policy-configuration.md)
- [18 Administrative Templates (Computer)](chapters/18-administrative-templates-computer.md)
- [19 Administrative Templates (User)](chapters/19-administrative-templates-user.md)

## Recommendations

| ID | Title | Status | Profile |
|---|---|---|---|
| [1.1.1](chapters/01-account-policies.md#rec-1-1-1) | (L1) Set 'Enforce password history' to '24 or more password(s)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [1.1.2](chapters/01-account-policies.md#rec-1-1-2) | (L1) Set 'Maximum password age' to '60 or fewer days, but not 0' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [1.1.3](chapters/01-account-policies.md#rec-1-1-3) | (L1) Set 'Minimum password age' to '1 or more day(s)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [1.1.4](chapters/01-account-policies.md#rec-1-1-4) | (L1) Set 'Minimum password length' to '14 or more character(s)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [1.1.5](chapters/01-account-policies.md#rec-1-1-5) | (L1) Set 'Password must meet complexity requirements' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [1.1.6](chapters/01-account-policies.md#rec-1-1-6) | (L1) Set 'Store passwords using reversible encryption' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [1.2.1](chapters/01-account-policies.md#rec-1-2-1) | (L1) Set 'Account lockout duration' to '15 or more minute(s)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [1.2.2](chapters/01-account-policies.md#rec-1-2-2) | (L1) Set 'Account lockout threshold' to '10 or fewer invalid logon attempt(s), but not 0' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [1.2.3](chapters/01-account-policies.md#rec-1-2-3) | (L1) Set 'Reset account lockout counter after' to '15 or more minute(s)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.1](chapters/02-local-policies.md#rec-2-2-1) | (L1) Set 'Access Credential Manager as a trusted caller' to 'No One' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.2](chapters/02-local-policies.md#rec-2-2-2) | (L1) Configure 'Access this computer from the network' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.3](chapters/02-local-policies.md#rec-2-2-3) | (L1) Set 'Act as part of the operating system' to 'No One' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.4](chapters/02-local-policies.md#rec-2-2-4) | (L1) Set 'Add workstations to domain' to 'Administrators' | Scored |   Level 1 - Domain Controller |
| [2.2.5](chapters/02-local-policies.md#rec-2-2-5) | (L1) Set 'Adjust memory quotas for a process' to 'Administrators, LOCAL SERVICE, NETWORK SERVICE' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.6](chapters/02-local-policies.md#rec-2-2-6) | (L1) Configure 'Allow log on locally' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.7](chapters/02-local-policies.md#rec-2-2-7) | (L1) Configure 'Allow log on through Remote Desktop Services' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.8](chapters/02-local-policies.md#rec-2-2-8) | (L1) Set 'Back up files and directories' to 'Administrators' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.9](chapters/02-local-policies.md#rec-2-2-9) | (L1) Set 'Change the system time' to 'Administrators, LOCAL SERVICE' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.10](chapters/02-local-policies.md#rec-2-2-10) | (L1) Set 'Change the time zone' to 'Administrators, LOCAL SERVICE' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.11](chapters/02-local-policies.md#rec-2-2-11) | (L1) Set 'Create a pagefile' to 'Administrators' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.12](chapters/02-local-policies.md#rec-2-2-12) | (L1) Set 'Create a token object' to 'No One' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.13](chapters/02-local-policies.md#rec-2-2-13) | (L1) Set 'Create global objects' to 'Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.14](chapters/02-local-policies.md#rec-2-2-14) | (L1) Set 'Create permanent shared objects' to 'No One' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.15](chapters/02-local-policies.md#rec-2-2-15) | (L1) Configure 'Create symbolic links' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.16](chapters/02-local-policies.md#rec-2-2-16) | (L1) Set 'Debug programs' to 'Administrators' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.17](chapters/02-local-policies.md#rec-2-2-17) | (L1) Configure 'Deny access to this computer from the network' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.18](chapters/02-local-policies.md#rec-2-2-18) | (L1) Set 'Deny log on as a batch job' to include 'Guests' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.19](chapters/02-local-policies.md#rec-2-2-19) | (L1) Set 'Deny log on as a service' to include 'Guests' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.20](chapters/02-local-policies.md#rec-2-2-20) | (L1) Set 'Deny log on locally' to include 'Guests' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.21](chapters/02-local-policies.md#rec-2-2-21) | (L1) Set 'Deny log on through Remote Desktop Services' to include 'Guests, Local account' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.22](chapters/02-local-policies.md#rec-2-2-22) | (L1) Configure 'Enable computer and user accounts to be trusted for delegation' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.23](chapters/02-local-policies.md#rec-2-2-23) | (L1) Set 'Force shutdown from a remote system' to 'Administrators' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.24](chapters/02-local-policies.md#rec-2-2-24) | (L1) Set 'Generate security audits' to 'LOCAL SERVICE, NETWORK SERVICE' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.25](chapters/02-local-policies.md#rec-2-2-25) | (L1) Configure 'Impersonate a client after authentication' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.26](chapters/02-local-policies.md#rec-2-2-26) | (L1) Set 'Increase scheduling priority' to 'Administrators' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.27](chapters/02-local-policies.md#rec-2-2-27) | (L1) Set 'Load and unload device drivers' to 'Administrators' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.28](chapters/02-local-policies.md#rec-2-2-28) | (L1) Set 'Lock pages in memory' to 'No One' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.29](chapters/02-local-policies.md#rec-2-2-29) | (L1) Configure 'Manage auditing and security log' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.30](chapters/02-local-policies.md#rec-2-2-30) | (L1) Set 'Modify an object label' to 'No One' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.31](chapters/02-local-policies.md#rec-2-2-31) | (L1) Set 'Modify firmware environment values' to 'Administrators' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.32](chapters/02-local-policies.md#rec-2-2-32) | (L1) Set 'Perform volume maintenance tasks' to 'Administrators' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.33](chapters/02-local-policies.md#rec-2-2-33) | (L1) Set 'Profile single process' to 'Administrators' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.34](chapters/02-local-policies.md#rec-2-2-34) | (L1) Set 'Profile system performance' to 'Administrators, NT SERVICE\WdiServiceHost' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.35](chapters/02-local-policies.md#rec-2-2-35) | (L1) Set 'Replace a process level token' to 'LOCAL SERVICE, NETWORK SERVICE' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.36](chapters/02-local-policies.md#rec-2-2-36) | (L1) Set 'Restore files and directories' to 'Administrators' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.37](chapters/02-local-policies.md#rec-2-2-37) | (L1) Set 'Shut down the system' to 'Administrators' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.2.38](chapters/02-local-policies.md#rec-2-2-38) | (L1) Set 'Synchronize directory service data' to 'No One' | Scored |   Level 1 - Domain Controller |
| [2.2.39](chapters/02-local-policies.md#rec-2-2-39) | (L1) Set 'Take ownership of files or other objects' to 'Administrators' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.1.1](chapters/02-local-policies.md#rec-2-3-1-1) | (L1) Set 'Accounts: Administrator account status' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.1.2](chapters/02-local-policies.md#rec-2-3-1-2) | (L1) Set 'Accounts: Block Microsoft accounts' to 'Users can't add or log on with Microsoft accounts' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.1.3](chapters/02-local-policies.md#rec-2-3-1-3) | (L1) Set 'Accounts: Guest account status' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.1.4](chapters/02-local-policies.md#rec-2-3-1-4) | (L1) Set 'Accounts: Limit local account use of blank passwords to console logon only' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.1.5](chapters/02-local-policies.md#rec-2-3-1-5) | (L1) Configure 'Accounts: Rename administrator account' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.1.6](chapters/02-local-policies.md#rec-2-3-1-6) | (L1) Configure 'Accounts: Rename guest account' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.2.1](chapters/02-local-policies.md#rec-2-3-2-1) | (L1) Set 'Audit: Force audit policy subcategory settings (Windows Vista or later) to override audit policy category settings' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.2.2](chapters/02-local-policies.md#rec-2-3-2-2) | (L1) Set 'Audit: Shut down system immediately if unable to log security audits' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.4.1](chapters/02-local-policies.md#rec-2-3-4-1) | (L1) Set 'Devices: Allowed to format and eject removable media' to 'Administrators' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.4.2](chapters/02-local-policies.md#rec-2-3-4-2) | (L1) Set 'Devices: Prevent users from installing printer drivers' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.5.1](chapters/02-local-policies.md#rec-2-3-5-1) | (L1) Set 'Domain controller: Allow server operators to schedule tasks' to 'Disabled' | Scored |   Level 1 - Domain Controller |
| [2.3.5.2](chapters/02-local-policies.md#rec-2-3-5-2) | (L1) Set 'Domain controller: LDAP server signing requirements' to 'Require signing' | Scored |   Level 1 - Domain Controller |
| [2.3.5.3](chapters/02-local-policies.md#rec-2-3-5-3) | (L1) Set 'Domain controller: Refuse machine account password changes' to 'Disabled' | Scored |   Level 1 - Domain Controller |
| [2.3.6.1](chapters/02-local-policies.md#rec-2-3-6-1) | (L1) Set 'Domain member: Digitally encrypt or sign secure channel data (always)' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.6.2](chapters/02-local-policies.md#rec-2-3-6-2) | (L1) Set 'Domain member: Digitally encrypt secure channel data (when possible)' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.6.3](chapters/02-local-policies.md#rec-2-3-6-3) | (L1) Set 'Domain member: Digitally sign secure channel data (when possible)' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.6.4](chapters/02-local-policies.md#rec-2-3-6-4) | (L1) Set 'Domain member: Disable machine account password changes' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.6.5](chapters/02-local-policies.md#rec-2-3-6-5) | (L1) Set 'Domain member: Maximum machine account password age' to 30 or fewer days, but not 0 | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.6.6](chapters/02-local-policies.md#rec-2-3-6-6) | (L1) Set 'Domain member: Require strong (Windows 2000 or later) session key' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.7.1](chapters/02-local-policies.md#rec-2-3-7-1) | (L1) Set 'Interactive logon: Do not display last user name' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.7.2](chapters/02-local-policies.md#rec-2-3-7-2) | (L1) Set 'Interactive logon: Do not require CTRL+ALT+DEL' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.7.3](chapters/02-local-policies.md#rec-2-3-7-3) | (L1) Set 'Interactive logon: Machine inactivity limit' to '900 or fewer second(s), but not 0' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.7.4](chapters/02-local-policies.md#rec-2-3-7-4) | (L1) Configure 'Interactive logon: Message text for users attempting to log on' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.7.5](chapters/02-local-policies.md#rec-2-3-7-5) | (L1) Configure 'Interactive logon: Message title for users attempting to log on' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.7.6](chapters/02-local-policies.md#rec-2-3-7-6) | (L1) Set 'Interactive logon: Number of previous logons to cache (in case domain controller is not available)' to '4 or fewer logon(s)' | Scored |   Level 1 - Member Server |
| [2.3.7.7](chapters/02-local-policies.md#rec-2-3-7-7) | (L1) Set 'Interactive logon: Prompt user to change password before expiration' to 'between 5 and 14 days' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.7.8](chapters/02-local-policies.md#rec-2-3-7-8) | (L1) Set 'Interactive logon: Require Domain Controller Authentication to unlock workstation' to 'Enabled' | Scored |   Level 1 - Member Server |
| [2.3.7.9](chapters/02-local-policies.md#rec-2-3-7-9) | (L1) Set 'Interactive logon: Smart card removal behavior' to 'Lock Workstation' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.8.1](chapters/02-local-policies.md#rec-2-3-8-1) | (L1) Set 'Microsoft network client: Digitally sign communications (always)' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.8.2](chapters/02-local-policies.md#rec-2-3-8-2) | (L1) Set 'Microsoft network client: Digitally sign communications (if server agrees)' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.8.3](chapters/02-local-policies.md#rec-2-3-8-3) | (L1) Set 'Microsoft network client: Send unencrypted password to third-party SMB servers' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.9.1](chapters/02-local-policies.md#rec-2-3-9-1) | (L1) Set 'Microsoft network server: Amount of idle time required before suspending session' to '15 or fewer minute(s), but not 0' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.9.2](chapters/02-local-policies.md#rec-2-3-9-2) | (L1) Set 'Microsoft network server: Digitally sign communications (always)' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.9.3](chapters/02-local-policies.md#rec-2-3-9-3) | (L1) Set 'Microsoft network server: Digitally sign communications (if client agrees)' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.9.4](chapters/02-local-policies.md#rec-2-3-9-4) | (L1) Set 'Microsoft network server: Disconnect clients when logon hours expire' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.9.5](chapters/02-local-policies.md#rec-2-3-9-5) | (L1) Set 'Microsoft network server: Server SPN target name validation level' to 'Accept if provided by client' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.10.1](chapters/02-local-policies.md#rec-2-3-10-1) | (L1) Set 'MSS: (AutoAdminLogon) Enable Automatic Logon (not recommended)' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.10.2](chapters/02-local-policies.md#rec-2-3-10-2) | (L1) Set 'MSS: (DisableIPSourceRouting IPv6) IP source routing protection level (protects against packet spoofing)' to 'Highest protection, source routing is completely disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.10.3](chapters/02-local-policies.md#rec-2-3-10-3) | (L1) Set 'MSS: (DisableIPSourceRouting) IP source routing protection level (protects against packet spoofing)' to 'Highest protection, source routing is completely disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.10.4](chapters/02-local-policies.md#rec-2-3-10-4) | (L2) Set 'MSS: (KeepAliveTime) How often keep-alive packets are sent in milliseconds' to '300,000 or 5 minutes (recommended)' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [2.3.10.5](chapters/02-local-policies.md#rec-2-3-10-5) | (L2) Set 'MSS: (NoNameReleaseOnDemand) Allow the computer to ignore NetBIOS name release requests except from WINS servers' to 'Enabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [2.3.10.6](chapters/02-local-policies.md#rec-2-3-10-6) | (L2) Set 'MSS: (PerformRouterDiscovery) Allow IRDP to detect and configure Default Gateway addresses (could lead to DoS)' to 'Disabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [2.3.10.7](chapters/02-local-policies.md#rec-2-3-10-7) | (L1) Set 'MSS: (SafeDllSearchMode) Enable Safe DLL search mode (recommended)' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.10.8](chapters/02-local-policies.md#rec-2-3-10-8) | (L1) Set 'MSS: (ScreenSaverGracePeriod) The time in seconds before the screen saver grace period expires (0 recommended)' to '5 or fewer seconds' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.10.9](chapters/02-local-policies.md#rec-2-3-10-9) | (L2) Set 'MSS:(TcpMaxDataRetransmission IPv6) How many times unacknowledged data is retransmitted' to '3' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [2.3.10.10](chapters/02-local-policies.md#rec-2-3-10-10) | (L2) Set 'MSS:(TcpMaxDataRetransmission) How many times unacknowledged data is retransmitted' to '3' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [2.3.10.11](chapters/02-local-policies.md#rec-2-3-10-11) | (L1) Set 'MSS: (WarningLevel) Percentage threshold for the security event log at which the system will generate a warning' to '90% or less' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.11.1](chapters/02-local-policies.md#rec-2-3-11-1) | (L1) Set 'Network access: Allow anonymous SID/Name translation' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.11.2](chapters/02-local-policies.md#rec-2-3-11-2) | (L1) Set 'Network access: Do not allow anonymous enumeration of SAM accounts' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.11.3](chapters/02-local-policies.md#rec-2-3-11-3) | (L1) Set 'Network access: Do not allow anonymous enumeration of SAM accounts and shares' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.11.4](chapters/02-local-policies.md#rec-2-3-11-4) | (L2) Set 'Network access: Do not allow storage of passwords and credentials for network authentication' to 'Enabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [2.3.11.5](chapters/02-local-policies.md#rec-2-3-11-5) | (L1) Set 'Network access: Let Everyone permissions apply to anonymous users' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.11.6](chapters/02-local-policies.md#rec-2-3-11-6) | (L1) Configure 'Network access: Named Pipes that can be accessed anonymously' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.11.7](chapters/02-local-policies.md#rec-2-3-11-7) | (L1) Set 'Network access: Remotely accessible registry paths' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.11.8](chapters/02-local-policies.md#rec-2-3-11-8) | (L1) Set 'Network access: Remotely accessible registry paths and sub-paths' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.11.9](chapters/02-local-policies.md#rec-2-3-11-9) | (L1) Set 'Network access: Restrict anonymous access to Named Pipes and Shares' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.11.10](chapters/02-local-policies.md#rec-2-3-11-10) | (L1) Set 'Network access: Shares that can be accessed anonymously' to 'None' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.11.11](chapters/02-local-policies.md#rec-2-3-11-11) | (L1) Set 'Network access: Sharing and security model for local accounts' to 'Classic - local users authenticate as themselves' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.12.1](chapters/02-local-policies.md#rec-2-3-12-1) | (L1) Set 'Network security: Allow Local System to use computer identity for NTLM' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.12.2](chapters/02-local-policies.md#rec-2-3-12-2) | (L1) Set 'Network security: Allow LocalSystem NULL session fallback' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.12.3](chapters/02-local-policies.md#rec-2-3-12-3) | (L1) Set 'Network Security: Allow PKU2U authentication requests to this computer to use online identities' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.12.4](chapters/02-local-policies.md#rec-2-3-12-4) | (L1) Set 'Network Security: Configure encryption types allowed for Kerberos' to 'RC4\AES128\AES256\Future types' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.12.5](chapters/02-local-policies.md#rec-2-3-12-5) | (L1) Set 'Network security: Do not store LAN Manager hash value on next password change' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.12.6](chapters/02-local-policies.md#rec-2-3-12-6) | (L1) Set 'Network security: Force logoff when logon hours expire' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.12.7](chapters/02-local-policies.md#rec-2-3-12-7) | (L1) Set 'Network security: LAN Manager authentication level' to 'Send NTLMv2 response only. Refuse LM & NTLM' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.12.8](chapters/02-local-policies.md#rec-2-3-12-8) | (L1) Set 'Network security: LDAP client signing requirements' to 'Negotiate signing' or higher | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.12.9](chapters/02-local-policies.md#rec-2-3-12-9) | (L1) Set 'Network security: Minimum session security for NTLM SSP based (including secure RPC) clients' to 'Require NTLMv2 session security, Require 128-bit encryption' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.12.10](chapters/02-local-policies.md#rec-2-3-12-10) | (L1) Set 'Network security: Minimum session security for NTLM SSP based (including secure RPC) servers' to 'Require NTLMv2 session security, Require 128-bit encryption' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.13.1](chapters/02-local-policies.md#rec-2-3-13-1) | (L1) Set 'Recovery console: Allow automatic administrative logon' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.13.2](chapters/02-local-policies.md#rec-2-3-13-2) | (L1) Set 'Recovery console: Allow floppy copy and access to all drives and all folders' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.14.1](chapters/02-local-policies.md#rec-2-3-14-1) | (L1) Set 'Shutdown: Allow system to be shut down without having to log on' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.16.1](chapters/02-local-policies.md#rec-2-3-16-1) | (L1) Set 'System objects: Require case insensitivity for non- Windows subsystems' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.16.2](chapters/02-local-policies.md#rec-2-3-16-2) | (L1) Set 'System objects: Strengthen default permissions of internal system objects (e.g. Symbolic Links)' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.18.1](chapters/02-local-policies.md#rec-2-3-18-1) | (L1) Set 'User Account Control: Admin Approval Mode for the Built-in Administrator account' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.18.2](chapters/02-local-policies.md#rec-2-3-18-2) | (L1) Set 'User Account Control: Allow UIAccess applications to prompt for elevation without using the secure desktop' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.18.3](chapters/02-local-policies.md#rec-2-3-18-3) | (L1) Set 'User Account Control: Behavior of the elevation prompt for administrators in Admin Approval Mode' to 'Prompt for consent on the secure desktop' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.18.4](chapters/02-local-policies.md#rec-2-3-18-4) | (L1) Set 'User Account Control: Behavior of the elevation prompt for standard users' to 'Automatically deny elevation requests' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.18.5](chapters/02-local-policies.md#rec-2-3-18-5) | (L1) Set 'User Account Control: Detect application installations and prompt for elevation' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.18.6](chapters/02-local-policies.md#rec-2-3-18-6) | (L1) Set 'User Account Control: Only elevate UIAccess applications that are installed in secure locations' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.18.7](chapters/02-local-policies.md#rec-2-3-18-7) | (L1) Set 'User Account Control: Run all administrators in Admin Approval Mode' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.18.8](chapters/02-local-policies.md#rec-2-3-18-8) | (L1) Set 'User Account Control: Switch to the secure desktop when prompting for elevation' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [2.3.18.9](chapters/02-local-policies.md#rec-2-3-18-9) | (L1) Set 'User Account Control: Virtualize file and registry write failures to per-user locations' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.1.1](chapters/09-windows-firewall-with-advanced-security.md#rec-9-1-1) | (L1) Set 'Windows Firewall: Domain: Firewall state' to 'On (recommended)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.1.2](chapters/09-windows-firewall-with-advanced-security.md#rec-9-1-2) | (L1) Set 'Windows Firewall: Domain: Inbound connections' to 'Block (default)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.1.3](chapters/09-windows-firewall-with-advanced-security.md#rec-9-1-3) | (L1) Set 'Windows Firewall: Domain: Outbound connections' to 'Allow (default)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.1.4](chapters/09-windows-firewall-with-advanced-security.md#rec-9-1-4) | (L1) Set 'Windows Firewall: Domain: Display a notification' to 'Yes' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.1.5](chapters/09-windows-firewall-with-advanced-security.md#rec-9-1-5) | (L1) Set 'Windows Firewall: Domain: Allow unicast response' to 'No' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.1.6](chapters/09-windows-firewall-with-advanced-security.md#rec-9-1-6) | (L1) Set 'Windows Firewall: Domain: Apply local firewall rules' to 'Yes (default)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.1.7](chapters/09-windows-firewall-with-advanced-security.md#rec-9-1-7) | (L1) Set 'Windows Firewall: Domain: Apply local connection security rules' to 'Yes (default)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.1.8](chapters/09-windows-firewall-with-advanced-security.md#rec-9-1-8) | (L1) Set 'Windows Firewall: Domain: Logging: Name' to '%SYSTEMROOT%\System32\logfiles\firewall\domainfw.log' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.1.9](chapters/09-windows-firewall-with-advanced-security.md#rec-9-1-9) | (L1) Set 'Windows Firewall: Domain: Logging: Size limit (KB)' to '16,384 KB or greater ' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.1.10](chapters/09-windows-firewall-with-advanced-security.md#rec-9-1-10) | (L1) Set 'Windows Firewall: Domain: Logging: Log dropped packets' to 'Yes' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.1.11](chapters/09-windows-firewall-with-advanced-security.md#rec-9-1-11) | (L1) Set 'Windows Firewall: Domain: Logging: Log successful connections' to 'Yes' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.2.1](chapters/09-windows-firewall-with-advanced-security.md#rec-9-2-1) | (L1) Set 'Windows Firewall: Private: Firewall state' to 'On (recommended)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.2.2](chapters/09-windows-firewall-with-advanced-security.md#rec-9-2-2) | (L1) Set 'Windows Firewall: Private: Inbound connections' to 'Block (default)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.2.3](chapters/09-windows-firewall-with-advanced-security.md#rec-9-2-3) | (L1) Set 'Windows Firewall: Private: Outbound connections' to 'Allow (default)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.2.4](chapters/09-windows-firewall-with-advanced-security.md#rec-9-2-4) | (L1) Set 'Windows Firewall: Private: Display a notification' to 'Yes' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.2.5](chapters/09-windows-firewall-with-advanced-security.md#rec-9-2-5) | (L1) Set 'Windows Firewall: Private: Allow unicast response' to 'No' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.2.6](chapters/09-windows-firewall-with-advanced-security.md#rec-9-2-6) | (L1) Set 'Windows Firewall: Private: Apply local firewall rules' to 'Yes (default)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.2.7](chapters/09-windows-firewall-with-advanced-security.md#rec-9-2-7) | (L1) Set 'Windows Firewall: Private: Apply local connection security rules' to 'Yes (default)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.2.8](chapters/09-windows-firewall-with-advanced-security.md#rec-9-2-8) | (L1) Set 'Windows Firewall: Private: Logging: Name' to '%SYSTEMROOT%\System32\logfiles\firewall\privatefw.log' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.2.9](chapters/09-windows-firewall-with-advanced-security.md#rec-9-2-9) | (L1) Set 'Windows Firewall: Private: Logging: Size limit (KB)' to '16,384 KB or greater' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.2.10](chapters/09-windows-firewall-with-advanced-security.md#rec-9-2-10) | (L1) Set 'Windows Firewall: Private: Logging: Log dropped packets' to 'Yes' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.2.11](chapters/09-windows-firewall-with-advanced-security.md#rec-9-2-11) | (L1) Set 'Windows Firewall: Private: Logging: Log successful connections' to 'Yes' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.3.1](chapters/09-windows-firewall-with-advanced-security.md#rec-9-3-1) | (L1) Set 'Windows Firewall: Public: Firewall state' to 'On (recommended)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.3.2](chapters/09-windows-firewall-with-advanced-security.md#rec-9-3-2) | (L1) Set 'Windows Firewall: Public: Inbound connections' to 'Block (default)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.3.3](chapters/09-windows-firewall-with-advanced-security.md#rec-9-3-3) | (L1) Set 'Windows Firewall: Public: Outbound connections' to 'Allow (default)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.3.4](chapters/09-windows-firewall-with-advanced-security.md#rec-9-3-4) | (L1) Set 'Windows Firewall: Public: Display a notification' to 'Yes' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.3.5](chapters/09-windows-firewall-with-advanced-security.md#rec-9-3-5) | (L1) Set 'Windows Firewall: Public: Allow unicast response' to 'No' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.3.6](chapters/09-windows-firewall-with-advanced-security.md#rec-9-3-6) | (L1) Set 'Windows Firewall: Public: Apply local firewall rules' to 'Yes (default)' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.3.7](chapters/09-windows-firewall-with-advanced-security.md#rec-9-3-7) | (L1) Set 'Windows Firewall: Public: Apply local connection security rules' to 'No' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.3.8](chapters/09-windows-firewall-with-advanced-security.md#rec-9-3-8) | (L1) Set 'Windows Firewall: Public: Logging: Name' to '%SYSTEMROOT%\System32\logfiles\firewall\publicfw.log' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.3.9](chapters/09-windows-firewall-with-advanced-security.md#rec-9-3-9) | (L1) Set 'Windows Firewall: Public: Logging: Size limit (KB)' to '16,384 KB or greater' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.3.10](chapters/09-windows-firewall-with-advanced-security.md#rec-9-3-10) | (L1) Set 'Windows Firewall: Public: Logging: Log dropped packets' to 'Yes' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [9.3.11](chapters/09-windows-firewall-with-advanced-security.md#rec-9-3-11) | (L1) Set 'Windows Firewall: Public: Logging: Log successful connections' to 'Yes' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.1.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-1-1) | (L1) Set 'Audit Credential Validation' to 'Success and Failure' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.2.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-2-1) | (L1) Set 'Audit Computer Account Management' to 'Success and Failure' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.2.2](chapters/17-advanced-audit-policy-configuration.md#rec-17-2-2) | (L1) Set 'Audit Distribution Group Management' to 'Success and Failure' | Scored |   Level 1 - Domain Controller |
| [17.2.3](chapters/17-advanced-audit-policy-configuration.md#rec-17-2-3) | (L1) Set 'Audit Other Account Management Events' to 'Success and Failure' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.2.4](chapters/17-advanced-audit-policy-configuration.md#rec-17-2-4) | (L1) Set 'Audit Security Group Management' to 'Success and Failure' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.2.5](chapters/17-advanced-audit-policy-configuration.md#rec-17-2-5) | (L1) Set 'Audit User Account Management' to 'Success and Failure' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.3.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-3-1) | (L1) Set 'Audit Process Creation' to 'Success' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.4.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-4-1) | (L1) Set 'Audit Directory Service Access' to 'Success and Failure' | Scored |   Level 1 - Domain Controller |
| [17.4.2](chapters/17-advanced-audit-policy-configuration.md#rec-17-4-2) | (L1) Set 'Audit Directory Service Changes' to 'Success and Failure' | Scored |   Level 1 - Domain Controller |
| [17.5.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-5-1) | (L1) Set 'Audit Account Lockout' to 'Success' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.5.2](chapters/17-advanced-audit-policy-configuration.md#rec-17-5-2) | (L1) Set 'Audit Logoff' to 'Success' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.5.3](chapters/17-advanced-audit-policy-configuration.md#rec-17-5-3) | (L1) Set 'Audit Logon' to 'Success and Failure' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.5.4](chapters/17-advanced-audit-policy-configuration.md#rec-17-5-4) | (L1) Set 'Audit Other Logon/Logoff Events' to 'Success and Failure' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.5.5](chapters/17-advanced-audit-policy-configuration.md#rec-17-5-5) | (L1) Set 'Audit Special Logon' to 'Success' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.6.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-6-1) | (L1) Set 'Audit Removable Storage' to 'Success and Failure' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.7.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-7-1) | (L1) Set 'Audit Audit Policy Change' to 'Success and Failure' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.7.2](chapters/17-advanced-audit-policy-configuration.md#rec-17-7-2) | (L1) Set 'Audit Authentication Policy Change' to 'Success' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.8.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-8-1) | (L1) Set 'Audit Sensitive Privilege Use' to 'Success and Failure' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.9.1](chapters/17-advanced-audit-policy-configuration.md#rec-17-9-1) | (L1) Set 'Audit IPsec Driver' to 'Success and Failure' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.9.2](chapters/17-advanced-audit-policy-configuration.md#rec-17-9-2) | (L1) Set 'Audit Other System Events' to 'Success and Failure' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.9.3](chapters/17-advanced-audit-policy-configuration.md#rec-17-9-3) | (L1) Set 'Audit Security State Change' to 'Success and Failure' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.9.4](chapters/17-advanced-audit-policy-configuration.md#rec-17-9-4) | (L1) Set 'Audit Security System Extension' to 'Success and Failure' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [17.9.5](chapters/17-advanced-audit-policy-configuration.md#rec-17-9-5) | (L1) Set 'Audit System Integrity' to 'Success and Failure' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.1.1.1](chapters/18-administrative-templates-computer.md#rec-18-1-1-1) | (L1) Set 'Prevent enabling lock screen camera' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.1.1.2](chapters/18-administrative-templates-computer.md#rec-18-1-1-2) | (L1) Set 'Prevent enabling lock screen slide show' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.3.8.1](chapters/18-administrative-templates-computer.md#rec-18-3-8-1) | (L2) Set 'Turn on Mapper I/O (LLTDIO) Driver' to 'Disabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.3.8.2](chapters/18-administrative-templates-computer.md#rec-18-3-8-2) | (L2) Set 'Turn on Responder (RSPNDR) Driver' to 'Disabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.3.9.2](chapters/18-administrative-templates-computer.md#rec-18-3-9-2) | (L2) Set 'Turn off Microsoft Peer-to-Peer Networking Services' to 'Enabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.3.10.2](chapters/18-administrative-templates-computer.md#rec-18-3-10-2) | (L1) Set 'Prohibit installation and configuration of Network Bridge on your DNS domain network' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.3.10.3](chapters/18-administrative-templates-computer.md#rec-18-3-10-3) | (L1) Set 'Require domain users to elevate when setting a network's location' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.3.13.1](chapters/18-administrative-templates-computer.md#rec-18-3-13-1) | (L1) Set 'Hardened UNC Paths' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.3.18.2.1](chapters/18-administrative-templates-computer.md#rec-18-3-18-2-1) | (L2) Disable IPv6 (Set TCPIP6 Parameter 'DisabledComponents' to '0xff (255)') | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.3.19.1](chapters/18-administrative-templates-computer.md#rec-18-3-19-1) | (L2) Set 'Configuration of wireless settings using Windows Connect Now' to 'Disabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.3.19.2](chapters/18-administrative-templates-computer.md#rec-18-3-19-2) | (L2) Set 'Prohibit Access of the Windows Connect Now wizards' to 'Enabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.3.20.1](chapters/18-administrative-templates-computer.md#rec-18-3-20-1) | (L2) Set 'Prohibit connection to non-domain networks when connected to domain authenticated network' to 'Enabled' | Scored |   Level 2 - Member Server |
| [18.5.1](chapters/18-administrative-templates-computer.md#rec-18-5-1) | (L1) Set 'Apply UAC restrictions to local accounts on network logons' to 'Enabled' | Scored |   Level 1 - Member Server |
| [18.5.2](chapters/18-administrative-templates-computer.md#rec-18-5-2) | (L1) Set 'WDigest Authentication' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.7.2.1](chapters/18-administrative-templates-computer.md#rec-18-7-2-1) | (L1) Set 'Include command line in process creation events' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.7.11.1](chapters/18-administrative-templates-computer.md#rec-18-7-11-1) | (L1) Set 'Boot-Start Driver Initialization Policy' to 'Enabled:Good, unknown and bad but critical' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.7.18.2](chapters/18-administrative-templates-computer.md#rec-18-7-18-2) | (L1) Set 'Configure registry policy processing: Do not apply during periodic background processing' to 'False' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.7.18.3](chapters/18-administrative-templates-computer.md#rec-18-7-18-3) | (L1) Set 'Configure registry policy processing: Process even if the Group Policy objects have not changed' to 'True' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.7.18.4](chapters/18-administrative-templates-computer.md#rec-18-7-18-4) | (L1) Set 'Turn off background refresh of Group Policy' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.7.19.1.1](chapters/18-administrative-templates-computer.md#rec-18-7-19-1-1) | (L2) Set 'Turn off downloading of print drivers over HTTP' to 'Enabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.7.19.1.2](chapters/18-administrative-templates-computer.md#rec-18-7-19-1-2) | (L2) Set 'Turn off handwriting personalization data sharing' to 'Enabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.7.19.1.3](chapters/18-administrative-templates-computer.md#rec-18-7-19-1-3) | (L2) Set 'Turn off handwriting recognition error reporting' to 'Enabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.7.19.1.4](chapters/18-administrative-templates-computer.md#rec-18-7-19-1-4) | (L2) Set 'Turn off Internet Connection Wizard if URL connection is referring to Microsoft.com' to 'Enabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.7.19.1.5](chapters/18-administrative-templates-computer.md#rec-18-7-19-1-5) | (L2) Set 'Turn off Internet download for Web publishing and online ordering wizards' to 'Enabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.7.19.1.6](chapters/18-administrative-templates-computer.md#rec-18-7-19-1-6) | (L2) Set 'Turn off Internet File Association service' to 'Enabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.7.19.1.7](chapters/18-administrative-templates-computer.md#rec-18-7-19-1-7) | (L2) Set 'Turn off printing over HTTP' to 'Enabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.7.19.1.8](chapters/18-administrative-templates-computer.md#rec-18-7-19-1-8) | (L2) Set 'Turn off Registration if URL connection is referring to Microsoft.com' to 'Enabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.7.19.1.9](chapters/18-administrative-templates-computer.md#rec-18-7-19-1-9) | (L2) Set 'Turn off Search Companion content file updates' to 'Enabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.7.19.1.10](chapters/18-administrative-templates-computer.md#rec-18-7-19-1-10) | (L2) Set 'Turn off the "Order Prints" picture task' to 'Enabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.7.19.1.11](chapters/18-administrative-templates-computer.md#rec-18-7-19-1-11) | (L2) Set 'Turn off the "Publish to Web" task for files and folders' to 'Enabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.7.19.1.12](chapters/18-administrative-templates-computer.md#rec-18-7-19-1-12) | (L2) Set 'Turn off the Windows Messenger Customer Experience Improvement Program' to 'Enabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.7.19.1.13](chapters/18-administrative-templates-computer.md#rec-18-7-19-1-13) | (L2) Set 'Turn off Windows Customer Experience Improvement Program' to 'Enabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.7.19.1.14](chapters/18-administrative-templates-computer.md#rec-18-7-19-1-14) | (L2) Set 'Turn off Windows Error Reporting' to 'Enabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.7.23.1](chapters/18-administrative-templates-computer.md#rec-18-7-23-1) | (L2) Set 'Disallow copying of user input methods to the system account for sign-in' to 'Enabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.7.24.1](chapters/18-administrative-templates-computer.md#rec-18-7-24-1) | (L1) Set 'Do not display network selection UI' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.7.24.2](chapters/18-administrative-templates-computer.md#rec-18-7-24-2) | (L1) Set 'Do not enumerate connected users on domain-joined computers' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.7.24.3](chapters/18-administrative-templates-computer.md#rec-18-7-24-3) | (L1) Set 'Enumerate local users on domain-joined computers' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.7.24.4](chapters/18-administrative-templates-computer.md#rec-18-7-24-4) | (L1) Set 'Turn off app notifications on the lock screen' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.7.24.5](chapters/18-administrative-templates-computer.md#rec-18-7-24-5) | (L1) Set 'Turn on PIN sign-in' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.7.28.4.1](chapters/18-administrative-templates-computer.md#rec-18-7-28-4-1) | (L2) Set 'Require a password when a computer wakes (on battery)' to 'Enabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.7.28.4.2](chapters/18-administrative-templates-computer.md#rec-18-7-28-4-2) | (L2) Set 'Require a password when a computer wakes (plugged in)' to 'Enabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.7.30.1](chapters/18-administrative-templates-computer.md#rec-18-7-30-1) | (L1) Set 'Configure Offer Remote Assistance' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.7.30.2](chapters/18-administrative-templates-computer.md#rec-18-7-30-2) | (L1) Set 'Configure Solicited Remote Assistance' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.7.31.1](chapters/18-administrative-templates-computer.md#rec-18-7-31-1) | (L1) Set 'Enable RPC Endpoint Mapper Client Authentication' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.7.31.2](chapters/18-administrative-templates-computer.md#rec-18-7-31-2) | (L2) Set 'Restrict Unauthenticated RPC clients' to 'Enabled:Authenticated' | Scored |   Level 2 - Member Server |
| [18.7.38.11.1](chapters/18-administrative-templates-computer.md#rec-18-7-38-11-1) | (L2) Set 'Enable/Disable PerfTrack' to 'Disabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.7.43.1.1](chapters/18-administrative-templates-computer.md#rec-18-7-43-1-1) | (L2) Set 'Enable Windows NTP Client' to 'Enabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.7.43.1.2](chapters/18-administrative-templates-computer.md#rec-18-7-43-1-2) | (L2) Set 'Enable Windows NTP Server' to 'Disabled' | Scored |   Level 2 - Member Server |
| [18.8.5.1](chapters/18-administrative-templates-computer.md#rec-18-8-5-1) | (L1) Set 'Allow Microsoft accounts to be optional' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.7.1](chapters/18-administrative-templates-computer.md#rec-18-8-7-1) | (L2) Set 'Disallow Autoplay for non-volume devices' to 'Enabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.8.7.2](chapters/18-administrative-templates-computer.md#rec-18-8-7-2) | (L1) Set 'Turn off Autoplay' to 'Enabled:All drives' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.11.1](chapters/18-administrative-templates-computer.md#rec-18-8-11-1) | (L1) Set 'Do not display the password reveal button' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.11.2](chapters/18-administrative-templates-computer.md#rec-18-8-11-2) | (L1) Set 'Enumerate administrator accounts on elevation' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.11.3](chapters/18-administrative-templates-computer.md#rec-18-8-11-3) | (L2) Set 'Require trusted path for credential entry' to 'Enabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.8.20.1](chapters/18-administrative-templates-computer.md#rec-18-8-20-1) | (L1) Ensure EMET is installed | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.20.2](chapters/18-administrative-templates-computer.md#rec-18-8-20-2) | (L1) Set 'Default Protections for Internet Explorer' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.20.3](chapters/18-administrative-templates-computer.md#rec-18-8-20-3) | (L1) Set 'Default Protections for Popular Software' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.20.4](chapters/18-administrative-templates-computer.md#rec-18-8-20-4) | (L1) Set 'Default Protections for Recommended Software' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.20.5](chapters/18-administrative-templates-computer.md#rec-18-8-20-5) | (L1) Set 'System ASLR' to 'Enabled:Application Opt-In' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.20.6](chapters/18-administrative-templates-computer.md#rec-18-8-20-6) | (L1) Set 'System DEP' to 'Enabled:Application Opt-Out' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.20.7](chapters/18-administrative-templates-computer.md#rec-18-8-20-7) | (L1) Set 'System SEHOP' to 'Enabled:Application Opt-Out' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.22.1.1](chapters/18-administrative-templates-computer.md#rec-18-8-22-1-1) | (L1) Set 'Application: Control Event Log behavior when the log file reaches its maximum size' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.22.1.2](chapters/18-administrative-templates-computer.md#rec-18-8-22-1-2) | (L1) Set 'Application: Maximum Log Size (KB)' to 'Enabled:32,768 or greater' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.22.2.1](chapters/18-administrative-templates-computer.md#rec-18-8-22-2-1) | (L1) Set 'Security: Control Event Log behavior when the log file reaches its maximum size' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.22.2.2](chapters/18-administrative-templates-computer.md#rec-18-8-22-2-2) | (L1) Set 'Security: Maximum Log Size (KB)' to 'Enabled:196,608 or greater' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.22.3.1](chapters/18-administrative-templates-computer.md#rec-18-8-22-3-1) | (L1) Set 'Setup: Control Event Log behavior when the log file reaches its maximum size' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.22.3.2](chapters/18-administrative-templates-computer.md#rec-18-8-22-3-2) | (L1) Set 'Setup: Maximum Log Size (KB)' to 'Enabled:32,768 or greater' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.22.4.1](chapters/18-administrative-templates-computer.md#rec-18-8-22-4-1) | (L1) Set 'System: Control Event Log behavior when the log file reaches its maximum size' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.22.4.2](chapters/18-administrative-templates-computer.md#rec-18-8-22-4-2) | (L1) Set 'System: Maximum Log Size (KB)' to 'Enabled:32,768 or greater' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.26.2](chapters/18-administrative-templates-computer.md#rec-18-8-26-2) | (L1) Set 'Configure Windows SmartScreen' to 'Enabled: Require approval from an administrator before running downloaded unknown software' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.26.3](chapters/18-administrative-templates-computer.md#rec-18-8-26-3) | (L1) Set 'Turn off Data Execution Prevention for Explorer' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.26.4](chapters/18-administrative-templates-computer.md#rec-18-8-26-4) | (L2) Set 'Turn off heap termination on corruption' to 'Disabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.8.26.5](chapters/18-administrative-templates-computer.md#rec-18-8-26-5) | (L1) Set 'Turn off shell protocol protected mode' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.40.1](chapters/18-administrative-templates-computer.md#rec-18-8-40-1) | (L1) Set 'Prevent the usage of OneDrive for file storage' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.45.2.2](chapters/18-administrative-templates-computer.md#rec-18-8-45-2-2) | (L1) Set 'Do not allow passwords to be saved' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.45.3.2.1](chapters/18-administrative-templates-computer.md#rec-18-8-45-3-2-1) | (L2) Set 'Restrict Remote Desktop Services users to a single Remote Desktop Services session' to 'Enabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.8.45.3.3.1](chapters/18-administrative-templates-computer.md#rec-18-8-45-3-3-1) | (L2) Set 'Do not allow COM port redirection' to 'Enabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.8.45.3.3.2](chapters/18-administrative-templates-computer.md#rec-18-8-45-3-3-2) | (L1) Set 'Do not allow drive redirection' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.45.3.3.3](chapters/18-administrative-templates-computer.md#rec-18-8-45-3-3-3) | (L2) Set 'Do not allow LPT port redirection' to 'Enabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.8.45.3.3.4](chapters/18-administrative-templates-computer.md#rec-18-8-45-3-3-4) | (L2) Set 'Do not allow supported Plug and Play device redirection' to 'Enabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.8.45.3.9.1](chapters/18-administrative-templates-computer.md#rec-18-8-45-3-9-1) | (L1) Set 'Always prompt for password upon connection' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.45.3.9.2](chapters/18-administrative-templates-computer.md#rec-18-8-45-3-9-2) | (L1) Set 'Require secure RPC communication' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.45.3.9.3](chapters/18-administrative-templates-computer.md#rec-18-8-45-3-9-3) | (L1) Set 'Set client connection encryption level: Encryption Level' to 'Enabled: High Level' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.45.3.10.1](chapters/18-administrative-templates-computer.md#rec-18-8-45-3-10-1) | (L2) Set 'Set time limit for active but idle Remote Desktop Services sessions' to 'Enabled (15 minutes or less)' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.8.45.3.10.2](chapters/18-administrative-templates-computer.md#rec-18-8-45-3-10-2) | (L2) Set 'Set time limit for disconnected sessions' to 'Enabled (1 minute)' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.8.45.3.11.1](chapters/18-administrative-templates-computer.md#rec-18-8-45-3-11-1) | (L1) Set 'Do not use temporary folders per session' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.47.2](chapters/18-administrative-templates-computer.md#rec-18-8-47-2) | (L1) Set 'Allow indexing of encrypted files' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.47.3](chapters/18-administrative-templates-computer.md#rec-18-8-47-3) | (L2) Set 'Set what information is shared in Search' to 'Enabled' and 'Type of information' to 'Anonymous info' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.8.62.3.1](chapters/18-administrative-templates-computer.md#rec-18-8-62-3-1) | (L2) Set 'Join Microsoft MAPS' to 'Disabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.8.65.1](chapters/18-administrative-templates-computer.md#rec-18-8-65-1) | (L1) Set 'Always install with elevated privileges' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.65.2](chapters/18-administrative-templates-computer.md#rec-18-8-65-2) | (L2) Set 'Prevent Internet Explorer security prompt for Windows Installer scripts' to 'Disabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [18.8.66.1](chapters/18-administrative-templates-computer.md#rec-18-8-66-1) | (L1) Set 'Sign-in last interactive user automatically after a system-initiated restart' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.77.1.1](chapters/18-administrative-templates-computer.md#rec-18-8-77-1-1) | (L1) Set 'Allow Basic authentication' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.77.1.2](chapters/18-administrative-templates-computer.md#rec-18-8-77-1-2) | (L1) Set 'Allow unencrypted traffic' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.77.1.3](chapters/18-administrative-templates-computer.md#rec-18-8-77-1-3) | (L1) Set 'Disallow Digest authentication' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.77.2.1](chapters/18-administrative-templates-computer.md#rec-18-8-77-2-1) | (L1) Set 'Allow Basic authentication' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.77.2.2](chapters/18-administrative-templates-computer.md#rec-18-8-77-2-2) | (L1) Set 'Allow unencrypted traffic' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.77.2.3](chapters/18-administrative-templates-computer.md#rec-18-8-77-2-3) | (L1) Set 'Disallow WinRM from storing RunAs credentials' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.81.1](chapters/18-administrative-templates-computer.md#rec-18-8-81-1) | (L1) Set 'Configure Automatic Updates' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.81.2](chapters/18-administrative-templates-computer.md#rec-18-8-81-2) | (L1) Set 'Configure Automatic Updates: Scheduled install day' to '0 - Every day' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.81.3](chapters/18-administrative-templates-computer.md#rec-18-8-81-3) | (L1) Set 'Do not adjust default option to 'Install Updates and Shut Down' in Shut Down Windows dialog box' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.81.4](chapters/18-administrative-templates-computer.md#rec-18-8-81-4) | (L1) Set 'Do not display 'Install Updates and Shut Down' option in Shut Down Windows dialog box' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.81.5](chapters/18-administrative-templates-computer.md#rec-18-8-81-5) | (L1) Set 'No auto-restart with logged on users for scheduled automatic updates installations' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [18.8.81.6](chapters/18-administrative-templates-computer.md#rec-18-8-81-6) | (L1) Set 'Reschedule Automatic Updates scheduled installations' to 'Enabled:1 minute' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [19.1.3.1](chapters/19-administrative-templates-user.md#rec-19-1-3-1) | (L1) Set 'Enable screen saver' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [19.1.3.2](chapters/19-administrative-templates-user.md#rec-19-1-3-2) | (L1) Set 'Force specific screen saver: Screen saver executable name' to 'Enabled:scrnsave.scr' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [19.1.3.3](chapters/19-administrative-templates-user.md#rec-19-1-3-3) | (L1) Set 'Password protect the screen saver' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [19.1.3.4](chapters/19-administrative-templates-user.md#rec-19-1-3-4) | (L1) Set 'Screen saver timeout' to 'Enabled:900 seconds' or fewer, but not 0 | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [19.5.1.1](chapters/19-administrative-templates-user.md#rec-19-5-1-1) | (L1) Set 'Turn off toast notifications on the lock screen' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [19.6.5.1.1](chapters/19-administrative-templates-user.md#rec-19-6-5-1-1) | (L2) Set 'Turn off Help Experience Improvement Program' to 'Enabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
| [19.7.4.1](chapters/19-administrative-templates-user.md#rec-19-7-4-1) | (L1) Set 'Do not preserve zone information in file attachments' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [19.7.4.2](chapters/19-administrative-templates-user.md#rec-19-7-4-2) | (L1) Set 'Notify antivirus programs when opening attachments' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [19.7.25.1](chapters/19-administrative-templates-user.md#rec-19-7-25-1) | (L1) Set 'Prevent users from sharing files within their profile.' to 'Enabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [19.7.37.1](chapters/19-administrative-templates-user.md#rec-19-7-37-1) | (L1) Set 'Always install with elevated privileges' to 'Disabled' | Scored |   Level 1 - Domain Controller   Level 1 - Member Server |
| [19.7.41.2.1](chapters/19-administrative-templates-user.md#rec-19-7-41-2-1) | (L2) Set 'Prevent Codec Download' to 'Enabled' | Scored |   Level 2 - Domain Controller   Level 2 - Member Server |
