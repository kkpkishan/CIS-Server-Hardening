# CIS Microsoft Windows Server 2003 Benchmark [imported] v3.1.0

Source PDF: `CIS_Microsoft_Windows_Server_2003_Benchmark__imported__v3.1.0_ARCHIVE.pdf` · released 12-03-2013

| | |
|---|---|
| Recommendations | 220 |
| Automated / Manual | 119 / 101 |
| Level 1 / Level 2 | 220 / 0 |
| Word coverage | 67,906 / 67,906 words of the PDF |
| Validation | **PASS** (0 errors, 0 warnings; see `validation.json`) |
| CIS code that does not run as printed | 0 blocks, corrected copy added next to each |
| Misprinted headings repaired | 0 recommendations |
| In the Summary Table, missing from the PDF body | none |

Machine-readable: `benchmark.json` (all fields, code blocks with roles) · `index.csv`

## Chapters

- [1 Computer Configuration (part 1)](chapters/01-computer-configuration-part1.md)
- [1 Computer Configuration (part 2)](chapters/01-computer-configuration-part2.md)

## Profile definitions

The following configuration profiles are defined by this Benchmark:

- **Level 1 - Domain Controller**

Items in this profile apply to Domain Controllers and intend to:

`o` be practical and prudent; `o` provide a clear security benefit; and `o` not inhibit the utility of the technology beyond acceptable means.

- **Level 1 - Member Server**

Items in this profile apply to Member Servers and intend to:

`o` be practical and prudent; `o` provide a clear security benefit; and `o` not inhibit the utility of the technology beyond acceptable means.

## Recommendations

| ID | Title | Status | Profile |
|---|---|---|---|
| [1.1.1.1.1.1](chapters/01-computer-configuration-part1.md#rec-1-1-1-1-1-1) | Configure 'Maximum lifetime for service ticket' | Manual | Level 1 - Domain Controller |
| [1.1.1.1.1.2](chapters/01-computer-configuration-part1.md#rec-1-1-1-1-1-2) | Configure 'Enforce user logon restrictions' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.1.1.3](chapters/01-computer-configuration-part1.md#rec-1-1-1-1-1-3) | Configure 'Maximum lifetime for user ticket' | Manual | Level 1 - Domain Controller |
| [1.1.1.1.1.4](chapters/01-computer-configuration-part1.md#rec-1-1-1-1-1-4) | Configure 'Maximum tolerance for computer clock synchronization' | Manual | Level 1 - Domain Controller |
| [1.1.1.1.1.5](chapters/01-computer-configuration-part1.md#rec-1-1-1-1-1-5) | Configure 'Maximum lifetime for user ticket renewal' | Manual | Level 1 - Domain Controller |
| [1.1.1.1.2.1](chapters/01-computer-configuration-part1.md#rec-1-1-1-1-2-1) | Set 'Reset account lockout counter after' to '15' or more | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.1.1.1.2.2](chapters/01-computer-configuration-part1.md#rec-1-1-1-1-2-2) | Set 'Account lockout duration' to '15' or greater | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.1.1.1.2.3](chapters/01-computer-configuration-part1.md#rec-1-1-1-1-2-3) | Set 'Account lockout threshold' is set to '6' or fewer | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.1.1.1.3.1](chapters/01-computer-configuration-part1.md#rec-1-1-1-1-3-1) | Set 'Maximum password age' to '60' or less | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.1.1.1.3.2](chapters/01-computer-configuration-part1.md#rec-1-1-1-1-3-2) | Set 'Enforce password history' to '24' or more | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.1.1.1.3.3](chapters/01-computer-configuration-part1.md#rec-1-1-1-1-3-3) | Set 'Store passwords using reversible encryption' to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.1.1.1.3.4](chapters/01-computer-configuration-part1.md#rec-1-1-1-1-3-4) | Set 'Minimum password age' to '1' or more | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.1.1.1.3.5](chapters/01-computer-configuration-part1.md#rec-1-1-1-1-3-5) | Set 'Password must meet complexity requirements' to 'Enabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.1.1.1.3.6](chapters/01-computer-configuration-part1.md#rec-1-1-1-1-3-6) | Set 'Minimum password length' to '14' or more | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.1.1.2.1.1](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-1) | Set 'Domain controller: Allow server operators to schedule tasks' to 'Disabled' | Automated | Level 1 - Domain Controller |
| [1.1.1.2.1.2](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-2) | Set 'Accounts: Guest account status' to 'Disabled' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.1.1.2.1.3](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-3) | Set 'Accounts: Limit local account use of blank passwords to console logon only' to 'Enabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.4](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-4) | Set 'Domain controller: Refuse machine account password changes' to 'Disabled' | Automated | Level 1 - Domain Controller |
| [1.1.1.2.1.5](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-5) | Set 'Accounts: Administrator account status' to 'Disabled' | Automated | Level 1 - Member Server |
| [1.1.1.2.1.6](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-6) | Set 'System objects: Default owner for objects created by members of the Administrators group' to 'Object creator' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.7](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-7) | Set 'Network access: Shares that can be accessed anonymously' to 'None' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.1.1.2.1.8](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-8) | Set 'Interactive logon: Smart card removal behavior' to 'Lock Workstation' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.9](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-9) | Set 'Network security: Minimum session security for NTLM SSP based (including secure RPC) clients' to 'Require message integrity,Require message confidentiality,Require NTLMv2 session security,Require 128-bit encryption' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.10](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-10) | Set 'Devices: Prevent users from installing printer drivers' to 'Enabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.11](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-11) | Set 'Devices: Unsigned driver installation behavior' to 'Warn but allow installation' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.12](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-12) | Set 'Recovery console: Allow floppy copy and access to all drives and all folders' to 'Disabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.13](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-13) | Set 'MSS: (DisableSavePassword) Prevent the dial- up password from being saved (recommended)' to 'Enabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.14](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-14) | Set 'Network access: Restrict anonymous access to Named Pipes and Shares' to 'Enabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.15](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-15) | Set 'MSS: (WarningLevel) Percentage threshold for the security event log at which the system will generate a warning' to '90' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.16](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-16) | Set 'MSS: (SynAttackProtect) Syn attack protection level (protects against DoS)' to 'Connections time out sooner if a SYN attack is detected' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.17](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-17) | Set 'System settings: Use Certificate Rules on Windows Executables for Software Restriction Policies' to 'Enabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.18](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-18) | Set 'MSS: (AutoShareServer) Enable Administrative Shares (recommended except for highly secure environments)' to 'Enabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.19](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-19) | Set 'Shutdown: Clear virtual memory pagefile' to 'Disabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.20](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-20) | Set 'Domain member: Disable machine account password changes' to 'Disabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.21](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-21) | Set 'Microsoft network server: Amount of idle time required before suspending session' to '15' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.22](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-22) | Set 'MSS: (NoNameReleaseOnDemand) Allow the computer to ignore NetBIOS name release requests except from WINS servers' to 'Enabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.23](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-23) | Configure 'Devices: Restrict CD-ROM access to locally logged-on user only' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.24](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-24) | Set 'MSS: (KeepAliveTime) How often keep-alive packets are sent in milliseconds' to '300000 or 5 minutes (recommended)' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.25](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-25) | Set 'Shutdown: Allow system to be shut down without having to log on' to 'Disabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.26](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-26) | Set 'Interactive logon: Do not display last user name' to 'Enabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.27](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-27) | Set 'Network security: LAN Manager authentication level' to 'Send NTLMv2 response only. Refuse LM & NTLM' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.28](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-28) | Configure 'DCOM: Machine Access Restrictions in Security Descriptor Definition Language (SDDL) syntax' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.29](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-29) | Configure 'MSS: (Hidden) Hide Computer From the Browse List (not recommended except for highly secure environments)' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.30](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-30) | Set 'MSS: (AutoAdminLogon) Enable Automatic Logon (not recommended)' to 'Disabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.31](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-31) | Set 'Network security: Minimum session security for NTLM SSP based (including secure RPC) servers' to 'Require message integrity,Require message confidentiality,Require NTLMv2 session security,Require 128-bit encryption' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.32](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-32) | Set 'System objects: Require case insensitivity for non-Windows subsystems' to 'Enabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.33](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-33) | Configure 'DCOM: Machine Launch Restrictions in Security Descriptor Definition Language (SDDL) syntax' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.34](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-34) | Set 'System settings: Optional subsystems' to '' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.35](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-35) | Set 'Devices: Allowed to format and eject removable media' to 'Administrators' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.36](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-36) | Set 'Microsoft network client: Digitally sign communications (always)' to 'Enabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.37](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-37) | Set 'Interactive logon: Prompt user to change password before expiration' to '14' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.38](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-38) | Set 'Domain member: Maximum machine account password age' to '30' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.39](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-39) | Set 'MSS: (SafeDllSearchMode) Enable Safe DLL search mode (recommended)' to 'Enabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.40](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-40) | Configure 'Interactive logon: Display user information when the session is locked' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.41](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-41) | Set 'MSS: (TcpMaxDataRetransmissions) How many times unacknowledged data is retransmitted (3 recommended, 5 is default)' to '3' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.42](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-42) | Set 'Domain member: Digitally sign secure channel data (when possible)' to 'Enabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.43](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-43) | Set 'Domain member: Digitally encrypt secure channel data (when possible)' to 'Enabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.44](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-44) | Configure 'Domain controller: LDAP server signing requirements' | Manual | Level 1 - Domain Controller |
| [1.1.1.2.1.45](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-45) | Set 'Microsoft network client: Send unencrypted password to third-party SMB servers' to 'Disabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.46](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-46) | Set 'Interactive logon: Do not require CTRL+ALT+DEL' to 'Disabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.47](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-47) | Configure 'Interactive logon: Message title for users attempting to log on' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.48](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-48) | Configure 'Interactive logon: Message text for users attempting to log on' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.49](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-49) | Set 'MSS: (ScreenSaverGracePeriod) The time in seconds before the screen saver grace period expires (0 recommended)' to '0' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.50](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-50) | Set 'Microsoft network client: Digitally sign communications (if server agrees)' to 'Enabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.51](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-51) | Set 'Domain member: Digitally encrypt or sign secure channel data (always)' to 'Enabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.52](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-52) | Set 'System objects: Strengthen default permissions of internal system objects (e.g. Symbolic Links)' to 'Enabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.53](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-53) | Set 'Network security: Do not store LAN Manager hash value on next password change' to 'Enabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.54](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-54) | Set 'Network access: Remotely accessible registry paths and sub-paths' to 'System\CurrentControlSet\Control\Print\Printers System\CurrentControlSet\Services\Eventlog Software\Microsoft\OLAP Server Software\Microsoft\Windows NT\CurrentVersion\Print Sof | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.55](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-55) | Configure 'System cryptography: Force strong key protection for user keys stored on the computer' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.56](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-56) | Set 'MSS: (DisableIPSourceRouting) IP source routing protection level (protects against packet spoofing)' to 'Highest protection, source routing is completely disabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.57](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-57) | Set 'MSS: (PerformRouterDiscovery) Allow IRDP to detect and configure Default Gateway addresses (could lead to DoS)' to 'Disabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.58](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-58) | Set 'MSS: (TcpMaxConnectResponseRetransmissions) SYN-ACK retransmissions when a connection request is not acknowledged' to '3 & 6 seconds, half-open connections dropped after 21 seconds' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.59](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-59) | Set 'Microsoft network server: Disconnect clients when logon hours expire' to 'Enabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.60](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-60) | Set 'Network access: Let Everyone permissions apply to anonymous users' to 'Disabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.61](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-61) | Set 'Microsoft network server: Digitally sign communications (always)' to 'Enabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.62](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-62) | Set 'Network security: LDAP client signing requirements' to 'Negotiate signing' or better | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.1.1.2.1.63](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-63) | Set 'Devices: Allow undock without having to log on' to 'Disabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.64](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-64) | Set 'Audit: Audit the access of global system objects' to 'Disabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.65](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-65) | Set 'MSS: (AutoReboot) Allow Windows to automatically restart after a system crash (recommended except for highly secure environments)' to 'Enabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.66](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-66) | Set 'Interactive logon: Require smart card' to 'Disabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.67](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-67) | Configure 'Devices: Restrict floppy access to locally logged-on user only' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.68](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-68) | Set 'Network access: Allow anonymous SID/Name translation' to 'Disabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.69](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-69) | Set 'Domain member: Require strong (Windows 2000 or later) session key' to 'Enabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.70](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-70) | Set 'Network access: Remotely accessible registry paths' to 'System\CurrentControlSet\Control\ProductOptions System\CurrentControlSet\Control\Server Applications Software\Microsoft\Windows NT\CurrentVersion' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.71](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-71) | Set 'Interactive logon: Number of previous logons to cache (in case domain controller is not available)' to '0' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.72](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-72) | Configure 'Network access: Named Pipes that can be accessed anonymously' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.73](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-73) | Set 'Network access: Do not allow anonymous enumeration of SAM accounts and shares' to 'Enabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.74](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-74) | Set 'Recovery console: Allow automatic administrative logon' to 'Disabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.75](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-75) | Set 'Audit: Shut down system immediately if unable to log security audits' to 'Disabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.76](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-76) | Set 'Microsoft network server: Digitally sign communications (if client agrees)' to 'Enabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.77](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-77) | Set 'Network access: Sharing and security model for local accounts' to 'Classic - local users authenticate as themselves' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.78](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-78) | Set 'Network access: Do not allow anonymous enumeration of SAM accounts' to 'Enabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.79](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-79) | Set 'Interactive logon: Require Domain Controller authentication to unlock workstation' to 'Enabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.80](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-80) | Set 'Network access: Do not allow storage of credentials or .NET Passports for network authentication' to 'Enabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.81](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-81) | Set 'MSS: (EnableDeadGWDetect) Allow automatic detection of dead network gateways (could lead to DoS)' to 'Disabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.82](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-82) | Set 'System cryptography: Use FIPS compliant algorithms for encryption, hashing, and signing' to 'Disabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.83](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-83) | Set 'Audit: Audit the use of Backup and Restore privilege' to 'Disabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.84](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-84) | Set 'MSS: (EnableICMPRedirect) Allow ICMP redirects to override OSPF generated routes' to 'Disabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.1.85](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-1-85) | Set 'MSS: (NoDefaultExempt) Configure IPSec exemptions for various types of network traffic.' to 'Only ISAKMP is exempt (recommended for Windows Server 2003)' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.2.1](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-2-1) | Set 'Audit directory service access' to 'Failure' | Automated | Level 1 - Domain Controller |
| [1.1.1.2.2.2](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-2-2) | Set 'Audit account logon events' to 'Success, Failure' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.2.3](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-2-3) | Set 'Audit logon events' to 'Success, Failure' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.2.4](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-2-4) | Set 'Audit process tracking' to 'No Auditing' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.2.5](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-2-5) | Set 'Audit account management' to 'Success, Failure' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.2.6](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-2-6) | Set 'Audit policy change' to 'Success' (minimum) or 'Success and Failure' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.1.1.2.2.7](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-2-7) | Set 'Audit system events' to 'Success' (minimum) or 'Success and Failure' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.1.1.2.2.8](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-2-8) | Set 'Audit privilege use' to 'Failure' (minimum) or 'Success and Failure' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.1.1.2.2.9](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-2-9) | Configure 'Audit object access' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.1](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-1) | Set 'Allow log on through Terminal Services' to 'Administrators' | Automated | Level 1 - Domain Controller |
| [1.1.1.2.3.2](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-2) | Set 'Allow log on through Terminal Services' to 'Administrators, Remote desktop Users' | Automated | Level 1 - Member Server |
| [1.1.1.2.3.3](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-3) | Set 'Take ownership of files or other objects' to 'Administrators' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.4](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-4) | Set 'Enable computer and user accounts to be trusted for delegation' to 'Administrators' | Automated | Level 1 - Domain Controller |
| [1.1.1.2.3.5](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-5) | Configure 'Enable computer and user accounts to be trusted for delegation' | Manual | Level 1 - Domain Controller |
| [1.1.1.2.3.6](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-6) | Set 'Remove computer from docking station' to 'Administrators' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.7](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-7) | Configure 'Create permanent shared objects' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.8](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-8) | Set 'Debug programs' to 'Administrators' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.9](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-9) | Configure 'Load and unload device drivers' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.10](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-10) | Set 'Adjust memory quotas for a process' to 'Administrators, LOCAL SERVICE, NETWORK SERVICE' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.11](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-11) | Configure 'Generate security audits' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.12](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-12) | Set 'Shut down the system' to 'Administrators' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.13](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-13) | Configure 'Increase scheduling priority' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.14](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-14) | Set 'Replace a process level token' to 'LOCAL SERVICE, NETWORK SERVICE' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.15](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-15) | Configure 'Add workstations to domain' | Manual | Level 1 - Domain Controller |
| [1.1.1.2.3.16](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-16) | Configure 'Change the system time' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.17](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-17) | Configure 'Restore files and directories' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.18](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-18) | Configure 'Create a token object' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.19](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-19) | Configure 'Synchronize directory service data' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.20](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-20) | Set 'Profile system performance' to 'Administrators' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.21](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-21) | Configure 'Access this computer from the network' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.22](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-22) | Set 'Profile single process' to 'Administrators' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.23](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-23) | Configure 'Impersonate a client after authentication' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.24](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-24) | Set 'Create a pagefile' to 'Administrators' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.25](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-25) | Set 'Deny log on as a batch job' to 'Guests' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.26](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-26) | Set 'Deny log on through Terminal Services' to 'Guests' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.27](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-27) | Configure 'Act as part of the operating system' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.28](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-28) | Configure 'Back up files and directories' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.29](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-29) | Set 'Log on as a service' to 'NETWORK SERVICE' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.30](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-30) | Set 'Deny access to this computer from the network' to 'ANONYMOUS LOGON, Guests' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.31](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-31) | Configure 'Perform volume maintenance tasks' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.32](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-32) | Configure 'Deny log on locally' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.33](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-33) | Set 'Allow log on locally' to 'Administrators' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.34](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-34) | Configure 'Create global objects' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.35](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-35) | Configure 'Bypass traverse checking' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.36](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-36) | Configure 'Deny log on as a service' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.37](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-37) | Set 'Manage auditing and security log' to 'Administrators' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.38](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-38) | Configure 'Lock pages in memory' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.39](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-39) | Configure 'Force shutdown from a remote system' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.40](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-40) | Set 'Modify firmware environment values' to 'Administrators' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.2.3.41](chapters/01-computer-configuration-part1.md#rec-1-1-1-2-3-41) | Configure 'Log on as a batch job' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.3.1](chapters/01-computer-configuration-part1.md#rec-1-1-1-3-1) | Set 'Retention method for system log' to 'Overwrites events as needed' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.3.2](chapters/01-computer-configuration-part2.md#rec-1-1-1-3-2) | Set 'Maximum application log size' to '16384' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.3.3](chapters/01-computer-configuration-part2.md#rec-1-1-1-3-3) | Set 'Retention method for security log' to 'Overwrites events as needed' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.3.4](chapters/01-computer-configuration-part2.md#rec-1-1-1-3-4) | Set 'Maximum system log size' to '16384' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.3.5](chapters/01-computer-configuration-part2.md#rec-1-1-1-3-5) | Set 'Maximum security log size' to '81920' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.3.6](chapters/01-computer-configuration-part2.md#rec-1-1-1-3-6) | Set 'Retention method for application log' to 'Overwrites events as needed' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.3.7](chapters/01-computer-configuration-part2.md#rec-1-1-1-3-7) | Configure 'Retain system log' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.3.8](chapters/01-computer-configuration-part2.md#rec-1-1-1-3-8) | Configure 'Retain security log' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.1.1.3.9](chapters/01-computer-configuration-part2.md#rec-1-1-1-3-9) | Configure 'Retain application log' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.1.1.1.1.1](chapters/01-computer-configuration-part2.md#rec-1-2-1-1-1-1-1) | Configure 'Windows Firewall: Allow ICMP exceptions' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.1.1.1.1.2](chapters/01-computer-configuration-part2.md#rec-1-2-1-1-1-1-2) | Configure 'Windows Firewall: Define inbound port exceptions' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.1.1.1.1.3](chapters/01-computer-configuration-part2.md#rec-1-2-1-1-1-1-3) | Configure 'Windows Firewall: Prohibit unicast response to multicast or broadcast requests' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.1.1.1.1.4](chapters/01-computer-configuration-part2.md#rec-1-2-1-1-1-1-4) | Configure 'Windows Firewall: Allow local program exceptions' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.1.1.1.1.5](chapters/01-computer-configuration-part2.md#rec-1-2-1-1-1-1-5) | Configure 'Windows Firewall: Allow inbound remote administration exception' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.1.1.1.1.6](chapters/01-computer-configuration-part2.md#rec-1-2-1-1-1-1-6) | Configure 'Windows Firewall: Allow inbound Remote Desktop exceptions' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.1.1.1.1.7](chapters/01-computer-configuration-part2.md#rec-1-2-1-1-1-1-7) | Configure 'Windows Firewall: Allow inbound UPnP framework exceptions' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.1.1.1.1.8](chapters/01-computer-configuration-part2.md#rec-1-2-1-1-1-1-8) | Configure 'Windows Firewall: Allow inbound file and printer sharing exception' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.1.1.1.1.9](chapters/01-computer-configuration-part2.md#rec-1-2-1-1-1-1-9) | Configure 'Windows Firewall: Define inbound program exceptions' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.1.1.1.1.10](chapters/01-computer-configuration-part2.md#rec-1-2-1-1-1-1-10) | Configure 'Windows Firewall: Allow local port exceptions' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.1.1.1.1.11](chapters/01-computer-configuration-part2.md#rec-1-2-1-1-1-1-11) | Configure 'Windows Firewall: Prohibit notifications' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.1.1.1.1.12](chapters/01-computer-configuration-part2.md#rec-1-2-1-1-1-1-12) | Configure 'Windows Firewall: Do not allow exceptions' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.1.1.1.1.13](chapters/01-computer-configuration-part2.md#rec-1-2-1-1-1-1-13) | Configure 'Windows Firewall: Protect all network connections' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.1.1.1.2.1](chapters/01-computer-configuration-part2.md#rec-1-2-1-1-1-2-1) | Configure 'Windows Firewall: Allow inbound UPnP framework exceptions' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.1.1.1.2.2](chapters/01-computer-configuration-part2.md#rec-1-2-1-1-1-2-2) | Configure 'Windows Firewall: Do not allow exceptions' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.1.1.1.2.3](chapters/01-computer-configuration-part2.md#rec-1-2-1-1-1-2-3) | Configure 'Windows Firewall: Allow local program exceptions' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.1.1.1.2.4](chapters/01-computer-configuration-part2.md#rec-1-2-1-1-1-2-4) | Configure 'Windows Firewall: Allow local port exceptions' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.1.1.1.2.5](chapters/01-computer-configuration-part2.md#rec-1-2-1-1-1-2-5) | Configure 'Windows Firewall: Allow inbound remote administration exception' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.1.1.1.2.6](chapters/01-computer-configuration-part2.md#rec-1-2-1-1-1-2-6) | Configure 'Windows Firewall: Allow inbound file and printer sharing exception' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.1.1.1.2.7](chapters/01-computer-configuration-part2.md#rec-1-2-1-1-1-2-7) | Configure 'Windows Firewall: Allow ICMP exceptions' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.1.1.1.2.8](chapters/01-computer-configuration-part2.md#rec-1-2-1-1-1-2-8) | Configure 'Windows Firewall: Prohibit notifications' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.1.1.1.2.9](chapters/01-computer-configuration-part2.md#rec-1-2-1-1-1-2-9) | Configure 'Windows Firewall: Define inbound port exceptions' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.1.1.1.2.10](chapters/01-computer-configuration-part2.md#rec-1-2-1-1-1-2-10) | Configure 'Windows Firewall: Protect all network connections' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.1.1.1.2.11](chapters/01-computer-configuration-part2.md#rec-1-2-1-1-1-2-11) | Configure 'Windows Firewall: Prohibit unicast response to multicast or broadcast requests' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.1.1.1.2.12](chapters/01-computer-configuration-part2.md#rec-1-2-1-1-1-2-12) | Configure 'Windows Firewall: Define inbound program exceptions' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.1.1.1.2.13](chapters/01-computer-configuration-part2.md#rec-1-2-1-1-1-2-13) | Configure 'Windows Firewall: Allow inbound Remote Desktop exceptions' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.2.1.1](chapters/01-computer-configuration-part2.md#rec-1-2-2-1-1) | Configure 'Offer Remote Assistance' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.2.1.2](chapters/01-computer-configuration-part2.md#rec-1-2-2-1-2) | Configure 'Solicited Remote Assistance' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.2.2.1.1](chapters/01-computer-configuration-part2.md#rec-1-2-2-2-1-1) | Configure 'Turn off Windows Update device driver searching' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.2.2.1.2](chapters/01-computer-configuration-part2.md#rec-1-2-2-2-1-2) | Configure 'Turn off Search Companion content file updates' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.2.2.1.3](chapters/01-computer-configuration-part2.md#rec-1-2-2-2-1-3) | Configure 'Turn off Internet download for Web publishing and online ordering wizards' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.2.2.1.4](chapters/01-computer-configuration-part2.md#rec-1-2-2-2-1-4) | Configure 'Turn off the Windows Messenger Customer Experience Improvement Program' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.2.2.1.5](chapters/01-computer-configuration-part2.md#rec-1-2-2-2-1-5) | Configure 'Turn off printing over HTTP' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.2.2.1.6](chapters/01-computer-configuration-part2.md#rec-1-2-2-2-1-6) | Configure 'Turn off the "Publish to Web" task for files and folders' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.2.2.1.7](chapters/01-computer-configuration-part2.md#rec-1-2-2-2-1-7) | Configure 'Turn off downloading of print drivers over HTTP' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.2.3.1](chapters/01-computer-configuration-part2.md#rec-1-2-2-3-1) | Configure 'Registry policy processing' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.2.3.2](chapters/01-computer-configuration-part2.md#rec-1-2-2-3-2) | Configure 'Do not apply during periodic background processing' | Manual | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.2.2.3.3](chapters/01-computer-configuration-part2.md#rec-1-2-2-3-3) | Configure 'Process even if the Group Policy objects have not changed' | Manual | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.2.2.4.1](chapters/01-computer-configuration-part2.md#rec-1-2-2-4-1) | Set 'RPC Endpoint Mapper Client Authentication' to 'Enabled' | Manual | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.2.2.4.2](chapters/01-computer-configuration-part2.md#rec-1-2-2-4-2) | Set 'Restrictions for Unauthenticated RPC clients' to 'Enabled:Authenticated' | Automated | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.2.2.5.1](chapters/01-computer-configuration-part2.md#rec-1-2-2-5-1) | Configure 'Do not process the legacy run list' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.2.5.2](chapters/01-computer-configuration-part2.md#rec-1-2-2-5-2) | Configure 'Do not process the run once list' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.3.1.1](chapters/01-computer-configuration-part2.md#rec-1-2-3-1-1) | Set 'Turn off Autoplay' to 'Enabled:All drives' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.3.2.1](chapters/01-computer-configuration-part2.md#rec-1-2-3-2-1) | Configure 'Configure Automatic Updates' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.3.2.2](chapters/01-computer-configuration-part2.md#rec-1-2-3-2-2) | Configure 'Specify intranet Microsoft update service location' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.3.2.3](chapters/01-computer-configuration-part2.md#rec-1-2-3-2-3) | Configure 'Set the intranet statistics server' | Manual | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.2.3.2.4](chapters/01-computer-configuration-part2.md#rec-1-2-3-2-4) | Configure 'Set the intranet update service for detecting updates' | Manual | Level 1 - Domain Controller, Level 1 - Member Server |
| [1.2.3.2.5](chapters/01-computer-configuration-part2.md#rec-1-2-3-2-5) | Configure 'No auto-restart with logged on users for scheduled automatic updates installations' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.3.2.6](chapters/01-computer-configuration-part2.md#rec-1-2-3-2-6) | Configure 'Do not display 'Install Updates and Shut Down' option in Shut Down Windows dialog box' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.3.2.7](chapters/01-computer-configuration-part2.md#rec-1-2-3-2-7) | Configure 'Do not adjust default option to 'Install Updates and Shut Down' in Shut Down Windows dialog box' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.3.2.8](chapters/01-computer-configuration-part2.md#rec-1-2-3-2-8) | Configure 'Reschedule Automatic Updates scheduled installations' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.3.3.1](chapters/01-computer-configuration-part2.md#rec-1-2-3-3-1) | Configure 'Do not allow Windows Messenger to be run' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.3.4.1.1](chapters/01-computer-configuration-part2.md#rec-1-2-3-4-1-1) | Configure 'Do not allow passwords to be saved' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.3.4.2.1.1](chapters/01-computer-configuration-part2.md#rec-1-2-3-4-2-1-1) | Configure 'Do not allow drive redirection' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.3.4.2.2.1](chapters/01-computer-configuration-part2.md#rec-1-2-3-4-2-2-1) | Configure 'Allow users to connect remotely using Remote Desktop Services' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.3.4.2.3.1](chapters/01-computer-configuration-part2.md#rec-1-2-3-4-2-3-1) | Configure 'Set client connection encryption level' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.3.4.2.3.2](chapters/01-computer-configuration-part2.md#rec-1-2-3-4-2-3-2) | Configure 'Always prompt for password upon connection' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.3.5.1.1](chapters/01-computer-configuration-part2.md#rec-1-2-3-5-1-1) | Configure 'Report operating system errors' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.3.5.2](chapters/01-computer-configuration-part2.md#rec-1-2-3-5-2) | Configure 'Display Error Notification' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.3.6.1](chapters/01-computer-configuration-part2.md#rec-1-2-3-6-1) | Configure 'Disable remote Desktop Sharing' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.3.7.1](chapters/01-computer-configuration-part2.md#rec-1-2-3-7-1) | Set 'Always install with elevated privileges' to 'Disabled' | Automated | Level 1 - Member Server, Level 1 - Domain Controller |
| [1.2.3.8.1](chapters/01-computer-configuration-part2.md#rec-1-2-3-8-1) | Configure 'Require trusted path for credential entry.' | Manual | Level 1 - Member Server, Level 1 - Domain Controller |
