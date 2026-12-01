# Cloud deployment notes: CIS Microsoft Windows Server 2003 Benchmark [imported] v3.1.0

How to apply this benchmark on **AWS, Azure and Google Cloud** VMs: which recommendations apply as written, which need cloud-specific settings, and which conflict with a cloud feature. Read [the cloud guide](../README.md) first for the statuses, the hardening workflow and the platform reference.

Source: [`extracted/Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2003_Benchmark_imported_v3.1.0_ARCHIVE`](../../extracted/Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2003_Benchmark_imported_v3.1.0_ARCHIVE/README.md) · 220 recommendations · machine-readable: [`CIS_Microsoft_Windows_Server_2003_Benchmark_imported_v3.1.0_ARCHIVE.json`](CIS_Microsoft_Windows_Server_2003_Benchmark_imported_v3.1.0_ARCHIVE.json)

| Status | AWS | Azure | Google Cloud |
|---|---|---|---|
| **Conditional**: apply unless the workload condition is true | 3 | 3 | 2 |
| **Adjust**: apply with cloud-specific settings | 4 | 4 | 4 |
| **N/A**: the hardware/component does not exist on cloud VMs; harmless to apply | 1 | 1 | 1 |
| **Apply**: apply as written | 212 | 212 | 213 |

## Workload conditions

`Conditional` recommendations depend on what the server does. Set these variables per host group in the Ansible inventory:

| Condition | Ansible variable |
|---|---|
| Windows VM is not joined to an AD domain (workgroup / stand-alone) | `cis_domain_joined: false` |
| Administrators need RDP (direct, Fleet Manager, Azure Bastion, IAP) | `cis_rdp_needed: true` |

## Recommendations that need attention on cloud

| ID | Title | AWS | Azure | GCP | Rule |
|---|---|---|---|---|---|
| 1.1.1.1.2.3 | Set 'Account lockout threshold' is set to '6' or fewer | Adjust | Adjust | Adjust | [Account lockout including the Administrator](#win-lockout) |
| 1.1.1.2.1.5 | Set 'Accounts: Administrator account status' to 'Disabled' | Conditional | Conditional | Apply | [Built-in Administrator account disabled](#win-admin-disabled) |
| 1.1.1.2.1.35 | Set 'Devices: Allowed to format and eject removable media' to 'Administrators' | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#win-no-hardware) |
| 1.2.3.2.1 | Configure 'Configure Automatic Updates' | Adjust | Adjust | Adjust | [Automatic Updates schedule](#win-updates) |
| 1.2.3.2.5 | Configure 'No auto-restart with logged on users for scheduled automatic updates installations' | Adjust | Adjust | Adjust | [Automatic Updates schedule](#win-updates) |
| 1.2.3.2.8 | Configure 'Reschedule Automatic Updates scheduled installations' | Adjust | Adjust | Adjust | [Automatic Updates schedule](#win-updates) |
| 1.2.3.4.2.2.1 | Configure 'Allow users to connect remotely using Remote Desktop Services' | Conditional | Conditional | Conditional | [Remote Desktop disabled](#win-rdp-off) |
| 1.2.3.6.1 | Configure 'Disable remote Desktop Sharing' | Conditional | Conditional | Conditional | [Remote Desktop disabled](#win-rdp-off) |

## What to do, by rule

### Built-in Administrator account disabled

<a id="win-admin-disabled"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Apply**

**When it conflicts:** Windows VM is not joined to an AD domain (workgroup / stand-alone) (`cis_domain_joined: false`)

**Why:** AWS: the launch password ('Get Windows password') belongs to the built-in Administrator, and EC2Launch enables that account when an instance starts from a Sysprep'd AMI (EC2Launch v2 unattend.xml runs `net user Administrator /ACTIVE:YES`; EC2Launch v1 sets the password with `/ACTIVE:YES`). The CIS policy then disables it again at the next Group Policy refresh, leaving a workgroup VM with no administrator. Google Cloud: the built-in Administrator is already disabled by default; access uses accounts created by `reset-windows-password`.

**How:**

- AWS (workgroup VMs): create and test another administrator first (user data or Ansible), store its password in Secrets Manager, then apply. Recovery: SSM Run Command, or EC2Rescue through Systems Manager, which can re-enable the local Administrator.
- Azure (workgroup VMs): VMAccess 'Reset password' enables a disabled account and can add a new local admin, so it remains the recovery path (not on domain controllers).
- Google Cloud: apply as written; it is the image default.
- Domain-joined VMs: apply as written.

**Sources:** [AWS: Create an AMI using Windows Sysprep with EC2Launch v2 (unattend.xml commands)](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/sysprep-using-ec2launchv2.html) · [AWS: Reset the Windows admin password with EC2Launch v2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ResettingAdminPassword_EC2Launchv2.html) · [Microsoft: Reset Remote Desktop Services or its administrator password in a Windows VM](https://learn.microsoft.com/en-us/troubleshoot/azure/virtual-machines/windows/reset-rdp) · [Google Cloud: Manage accounts and credentials on Windows VMs](https://cloud.google.com/compute/docs/instances/windows/generating-credentials)

Recommendations: 1.1.1.2.1.5

### Remote Desktop disabled

<a id="win-rdp-off"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Administrators need RDP (direct, Fleet Manager, Azure Bastion, IAP) (`cis_rdp_needed: true`)

**Why:** AWS Fleet Manager RDP, Azure Bastion and IAP Desktop all use RDP.

**How:**

- Keep RDP where it is the admin path (restricted by security group / NSG), or move to SSM Session Manager / Azure Run Command / PowerShell over SSH and apply as written.

Recommendations: 1.2.3.4.2.2.1, 1.2.3.6.1

### Automatic Updates schedule

<a id="win-updates"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** A daily Windows Update schedule competes with the cloud patch service and its maintenance windows and reboots.

**How:**

- Use one orchestrator: AWS Systems Manager Patch Manager, Azure Update Manager or GCP VM Manager OS patch management, and set Automatic Updates to match it (record the deviation).

Recommendations: 1.2.3.2.1, 1.2.3.2.5, 1.2.3.2.8

### Account lockout including the Administrator

<a id="win-lockout"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** An internet-exposed RDP port lets anyone lock the only admin account.

**How:**

- Do not expose RDP to the internet (Bastion / Fleet Manager / IAP, security groups); keep a break-glass path (SSM Run Command, Azure Run Command, serial console SAC).

Recommendations: 1.1.1.1.2.3

### Hardware that cloud VMs do not have

<a id="win-no-hardware"></a>AWS: **N/A** · Azure: **N/A** · Google Cloud: **N/A**

**Why:** Cloud VMs do not sleep and have no camera, Bluetooth or removable drives.

**How:**

- Harmless to apply.

Recommendations: 1.1.1.2.1.35

## Recommendations that apply as written (212)

No cloud-specific handling is needed for these on AWS, Azure or Google Cloud.

<details><summary>Show the list</summary>

| ID | Title |
|---|---|
| 1.1.1.1.1.1 | Configure 'Maximum lifetime for service ticket' |
| 1.1.1.1.1.2 | Configure 'Enforce user logon restrictions' |
| 1.1.1.1.1.3 | Configure 'Maximum lifetime for user ticket' |
| 1.1.1.1.1.4 | Configure 'Maximum tolerance for computer clock synchronization' |
| 1.1.1.1.1.5 | Configure 'Maximum lifetime for user ticket renewal' |
| 1.1.1.1.2.1 | Set 'Reset account lockout counter after' to '15' or more |
| 1.1.1.1.2.2 | Set 'Account lockout duration' to '15' or greater |
| 1.1.1.1.3.1 | Set 'Maximum password age' to '60' or less |
| 1.1.1.1.3.2 | Set 'Enforce password history' to '24' or more |
| 1.1.1.1.3.3 | Set 'Store passwords using reversible encryption' to 'Disabled' |
| 1.1.1.1.3.4 | Set 'Minimum password age' to '1' or more |
| 1.1.1.1.3.5 | Set 'Password must meet complexity requirements' to 'Enabled' |
| 1.1.1.1.3.6 | Set 'Minimum password length' to '14' or more |
| 1.1.1.2.1.1 | Set 'Domain controller: Allow server operators to schedule tasks' to 'Disabled' |
| 1.1.1.2.1.2 | Set 'Accounts: Guest account status' to 'Disabled' |
| 1.1.1.2.1.3 | Set 'Accounts: Limit local account use of blank passwords to console logon only' to 'Enabled' |
| 1.1.1.2.1.4 | Set 'Domain controller: Refuse machine account password changes' to 'Disabled' |
| 1.1.1.2.1.6 | Set 'System objects: Default owner for objects created by members of the Administrators group' to 'Object creator' |
| 1.1.1.2.1.7 | Set 'Network access: Shares that can be accessed anonymously' to 'None' |
| 1.1.1.2.1.8 | Set 'Interactive logon: Smart card removal behavior' to 'Lock Workstation' |
| 1.1.1.2.1.9 | Set 'Network security: Minimum session security for NTLM SSP based (including secure RPC) clients' to 'Require message integrity,Require message confidentiality,Require NTLMv2 session security,Require |
| 1.1.1.2.1.10 | Set 'Devices: Prevent users from installing printer drivers' to 'Enabled' |
| 1.1.1.2.1.11 | Set 'Devices: Unsigned driver installation behavior' to 'Warn but allow installation' |
| 1.1.1.2.1.12 | Set 'Recovery console: Allow floppy copy and access to all drives and all folders' to 'Disabled' |
| 1.1.1.2.1.13 | Set 'MSS: (DisableSavePassword) Prevent the dial- up password from being saved (recommended)' to 'Enabled' |
| 1.1.1.2.1.14 | Set 'Network access: Restrict anonymous access to Named Pipes and Shares' to 'Enabled' |
| 1.1.1.2.1.15 | Set 'MSS: (WarningLevel) Percentage threshold for the security event log at which the system will generate a warning' to '90' |
| 1.1.1.2.1.16 | Set 'MSS: (SynAttackProtect) Syn attack protection level (protects against DoS)' to 'Connections time out sooner if a SYN attack is detected' |
| 1.1.1.2.1.17 | Set 'System settings: Use Certificate Rules on Windows Executables for Software Restriction Policies' to 'Enabled' |
| 1.1.1.2.1.18 | Set 'MSS: (AutoShareServer) Enable Administrative Shares (recommended except for highly secure environments)' to 'Enabled' |
| 1.1.1.2.1.19 | Set 'Shutdown: Clear virtual memory pagefile' to 'Disabled' |
| 1.1.1.2.1.20 | Set 'Domain member: Disable machine account password changes' to 'Disabled' |
| 1.1.1.2.1.21 | Set 'Microsoft network server: Amount of idle time required before suspending session' to '15' |
| 1.1.1.2.1.22 | Set 'MSS: (NoNameReleaseOnDemand) Allow the computer to ignore NetBIOS name release requests except from WINS servers' to 'Enabled' |
| 1.1.1.2.1.23 | Configure 'Devices: Restrict CD-ROM access to locally logged-on user only' |
| 1.1.1.2.1.24 | Set 'MSS: (KeepAliveTime) How often keep-alive packets are sent in milliseconds' to '300000 or 5 minutes (recommended)' |
| 1.1.1.2.1.25 | Set 'Shutdown: Allow system to be shut down without having to log on' to 'Disabled' |
| 1.1.1.2.1.26 | Set 'Interactive logon: Do not display last user name' to 'Enabled' |
| 1.1.1.2.1.27 | Set 'Network security: LAN Manager authentication level' to 'Send NTLMv2 response only. Refuse LM & NTLM' |
| 1.1.1.2.1.28 | Configure 'DCOM: Machine Access Restrictions in Security Descriptor Definition Language (SDDL) syntax' |
| 1.1.1.2.1.29 | Configure 'MSS: (Hidden) Hide Computer From the Browse List (not recommended except for highly secure environments)' |
| 1.1.1.2.1.30 | Set 'MSS: (AutoAdminLogon) Enable Automatic Logon (not recommended)' to 'Disabled' |
| 1.1.1.2.1.31 | Set 'Network security: Minimum session security for NTLM SSP based (including secure RPC) servers' to 'Require message integrity,Require message confidentiality,Require NTLMv2 session security,Require |
| 1.1.1.2.1.32 | Set 'System objects: Require case insensitivity for non-Windows subsystems' to 'Enabled' |
| 1.1.1.2.1.33 | Configure 'DCOM: Machine Launch Restrictions in Security Descriptor Definition Language (SDDL) syntax' |
| 1.1.1.2.1.34 | Set 'System settings: Optional subsystems' to '' |
| 1.1.1.2.1.36 | Set 'Microsoft network client: Digitally sign communications (always)' to 'Enabled' |
| 1.1.1.2.1.37 | Set 'Interactive logon: Prompt user to change password before expiration' to '14' |
| 1.1.1.2.1.38 | Set 'Domain member: Maximum machine account password age' to '30' |
| 1.1.1.2.1.39 | Set 'MSS: (SafeDllSearchMode) Enable Safe DLL search mode (recommended)' to 'Enabled' |
| 1.1.1.2.1.40 | Configure 'Interactive logon: Display user information when the session is locked' |
| 1.1.1.2.1.41 | Set 'MSS: (TcpMaxDataRetransmissions) How many times unacknowledged data is retransmitted (3 recommended, 5 is default)' to '3' |
| 1.1.1.2.1.42 | Set 'Domain member: Digitally sign secure channel data (when possible)' to 'Enabled' |
| 1.1.1.2.1.43 | Set 'Domain member: Digitally encrypt secure channel data (when possible)' to 'Enabled' |
| 1.1.1.2.1.44 | Configure 'Domain controller: LDAP server signing requirements' |
| 1.1.1.2.1.45 | Set 'Microsoft network client: Send unencrypted password to third-party SMB servers' to 'Disabled' |
| 1.1.1.2.1.46 | Set 'Interactive logon: Do not require CTRL+ALT+DEL' to 'Disabled' |
| 1.1.1.2.1.47 | Configure 'Interactive logon: Message title for users attempting to log on' |
| 1.1.1.2.1.48 | Configure 'Interactive logon: Message text for users attempting to log on' |
| 1.1.1.2.1.49 | Set 'MSS: (ScreenSaverGracePeriod) The time in seconds before the screen saver grace period expires (0 recommended)' to '0' |
| 1.1.1.2.1.50 | Set 'Microsoft network client: Digitally sign communications (if server agrees)' to 'Enabled' |
| 1.1.1.2.1.51 | Set 'Domain member: Digitally encrypt or sign secure channel data (always)' to 'Enabled' |
| 1.1.1.2.1.52 | Set 'System objects: Strengthen default permissions of internal system objects (e.g. Symbolic Links)' to 'Enabled' |
| 1.1.1.2.1.53 | Set 'Network security: Do not store LAN Manager hash value on next password change' to 'Enabled' |
| 1.1.1.2.1.54 | Set 'Network access: Remotely accessible registry paths and sub-paths' to 'System\CurrentControlSet\Control\Print\Printers System\CurrentControlSet\Services\Eventlog Software\Microsoft\OLAP Server Sof |
| 1.1.1.2.1.55 | Configure 'System cryptography: Force strong key protection for user keys stored on the computer' |
| 1.1.1.2.1.56 | Set 'MSS: (DisableIPSourceRouting) IP source routing protection level (protects against packet spoofing)' to 'Highest protection, source routing is completely disabled' |
| 1.1.1.2.1.57 | Set 'MSS: (PerformRouterDiscovery) Allow IRDP to detect and configure Default Gateway addresses (could lead to DoS)' to 'Disabled' |
| 1.1.1.2.1.58 | Set 'MSS: (TcpMaxConnectResponseRetransmissions) SYN-ACK retransmissions when a connection request is not acknowledged' to '3 & 6 seconds, half-open connections dropped after 21 seconds' |
| 1.1.1.2.1.59 | Set 'Microsoft network server: Disconnect clients when logon hours expire' to 'Enabled' |
| 1.1.1.2.1.60 | Set 'Network access: Let Everyone permissions apply to anonymous users' to 'Disabled' |
| 1.1.1.2.1.61 | Set 'Microsoft network server: Digitally sign communications (always)' to 'Enabled' |
| 1.1.1.2.1.62 | Set 'Network security: LDAP client signing requirements' to 'Negotiate signing' or better |
| 1.1.1.2.1.63 | Set 'Devices: Allow undock without having to log on' to 'Disabled' |
| 1.1.1.2.1.64 | Set 'Audit: Audit the access of global system objects' to 'Disabled' |
| 1.1.1.2.1.65 | Set 'MSS: (AutoReboot) Allow Windows to automatically restart after a system crash (recommended except for highly secure environments)' to 'Enabled' |
| 1.1.1.2.1.66 | Set 'Interactive logon: Require smart card' to 'Disabled' |
| 1.1.1.2.1.67 | Configure 'Devices: Restrict floppy access to locally logged-on user only' |
| 1.1.1.2.1.68 | Set 'Network access: Allow anonymous SID/Name translation' to 'Disabled' |
| 1.1.1.2.1.69 | Set 'Domain member: Require strong (Windows 2000 or later) session key' to 'Enabled' |
| 1.1.1.2.1.70 | Set 'Network access: Remotely accessible registry paths' to 'System\CurrentControlSet\Control\ProductOptions System\CurrentControlSet\Control\Server Applications Software\Microsoft\Windows NT\CurrentV |
| 1.1.1.2.1.71 | Set 'Interactive logon: Number of previous logons to cache (in case domain controller is not available)' to '0' |
| 1.1.1.2.1.72 | Configure 'Network access: Named Pipes that can be accessed anonymously' |
| 1.1.1.2.1.73 | Set 'Network access: Do not allow anonymous enumeration of SAM accounts and shares' to 'Enabled' |
| 1.1.1.2.1.74 | Set 'Recovery console: Allow automatic administrative logon' to 'Disabled' |
| 1.1.1.2.1.75 | Set 'Audit: Shut down system immediately if unable to log security audits' to 'Disabled' |
| 1.1.1.2.1.76 | Set 'Microsoft network server: Digitally sign communications (if client agrees)' to 'Enabled' |
| 1.1.1.2.1.77 | Set 'Network access: Sharing and security model for local accounts' to 'Classic - local users authenticate as themselves' |
| 1.1.1.2.1.78 | Set 'Network access: Do not allow anonymous enumeration of SAM accounts' to 'Enabled' |
| 1.1.1.2.1.79 | Set 'Interactive logon: Require Domain Controller authentication to unlock workstation' to 'Enabled' |
| 1.1.1.2.1.80 | Set 'Network access: Do not allow storage of credentials or .NET Passports for network authentication' to 'Enabled' |
| 1.1.1.2.1.81 | Set 'MSS: (EnableDeadGWDetect) Allow automatic detection of dead network gateways (could lead to DoS)' to 'Disabled' |
| 1.1.1.2.1.82 | Set 'System cryptography: Use FIPS compliant algorithms for encryption, hashing, and signing' to 'Disabled' |
| 1.1.1.2.1.83 | Set 'Audit: Audit the use of Backup and Restore privilege' to 'Disabled' |
| 1.1.1.2.1.84 | Set 'MSS: (EnableICMPRedirect) Allow ICMP redirects to override OSPF generated routes' to 'Disabled' |
| 1.1.1.2.1.85 | Set 'MSS: (NoDefaultExempt) Configure IPSec exemptions for various types of network traffic.' to 'Only ISAKMP is exempt (recommended for Windows Server 2003)' |
| 1.1.1.2.2.1 | Set 'Audit directory service access' to 'Failure' |
| 1.1.1.2.2.2 | Set 'Audit account logon events' to 'Success, Failure' |
| 1.1.1.2.2.3 | Set 'Audit logon events' to 'Success, Failure' |
| 1.1.1.2.2.4 | Set 'Audit process tracking' to 'No Auditing' |
| 1.1.1.2.2.5 | Set 'Audit account management' to 'Success, Failure' |
| 1.1.1.2.2.6 | Set 'Audit policy change' to 'Success' (minimum) or 'Success and Failure' |
| 1.1.1.2.2.7 | Set 'Audit system events' to 'Success' (minimum) or 'Success and Failure' |
| 1.1.1.2.2.8 | Set 'Audit privilege use' to 'Failure' (minimum) or 'Success and Failure' |
| 1.1.1.2.2.9 | Configure 'Audit object access' |
| 1.1.1.2.3.1 | Set 'Allow log on through Terminal Services' to 'Administrators' |
| 1.1.1.2.3.2 | Set 'Allow log on through Terminal Services' to 'Administrators, Remote desktop Users' |
| 1.1.1.2.3.3 | Set 'Take ownership of files or other objects' to 'Administrators' |
| 1.1.1.2.3.4 | Set 'Enable computer and user accounts to be trusted for delegation' to 'Administrators' |
| 1.1.1.2.3.5 | Configure 'Enable computer and user accounts to be trusted for delegation' |
| 1.1.1.2.3.6 | Set 'Remove computer from docking station' to 'Administrators' |
| 1.1.1.2.3.7 | Configure 'Create permanent shared objects' |
| 1.1.1.2.3.8 | Set 'Debug programs' to 'Administrators' |
| 1.1.1.2.3.9 | Configure 'Load and unload device drivers' |
| 1.1.1.2.3.10 | Set 'Adjust memory quotas for a process' to 'Administrators, LOCAL SERVICE, NETWORK SERVICE' |
| 1.1.1.2.3.11 | Configure 'Generate security audits' |
| 1.1.1.2.3.12 | Set 'Shut down the system' to 'Administrators' |
| 1.1.1.2.3.13 | Configure 'Increase scheduling priority' |
| 1.1.1.2.3.14 | Set 'Replace a process level token' to 'LOCAL SERVICE, NETWORK SERVICE' |
| 1.1.1.2.3.15 | Configure 'Add workstations to domain' |
| 1.1.1.2.3.16 | Configure 'Change the system time' |
| 1.1.1.2.3.17 | Configure 'Restore files and directories' |
| 1.1.1.2.3.18 | Configure 'Create a token object' |
| 1.1.1.2.3.19 | Configure 'Synchronize directory service data' |
| 1.1.1.2.3.20 | Set 'Profile system performance' to 'Administrators' |
| 1.1.1.2.3.21 | Configure 'Access this computer from the network' |
| 1.1.1.2.3.22 | Set 'Profile single process' to 'Administrators' |
| 1.1.1.2.3.23 | Configure 'Impersonate a client after authentication' |
| 1.1.1.2.3.24 | Set 'Create a pagefile' to 'Administrators' |
| 1.1.1.2.3.25 | Set 'Deny log on as a batch job' to 'Guests' |
| 1.1.1.2.3.26 | Set 'Deny log on through Terminal Services' to 'Guests' |
| 1.1.1.2.3.27 | Configure 'Act as part of the operating system' |
| 1.1.1.2.3.28 | Configure 'Back up files and directories' |
| 1.1.1.2.3.29 | Set 'Log on as a service' to 'NETWORK SERVICE' |
| 1.1.1.2.3.30 | Set 'Deny access to this computer from the network' to 'ANONYMOUS LOGON, Guests' |
| 1.1.1.2.3.31 | Configure 'Perform volume maintenance tasks' |
| 1.1.1.2.3.32 | Configure 'Deny log on locally' |
| 1.1.1.2.3.33 | Set 'Allow log on locally' to 'Administrators' |
| 1.1.1.2.3.34 | Configure 'Create global objects' |
| 1.1.1.2.3.35 | Configure 'Bypass traverse checking' |
| 1.1.1.2.3.36 | Configure 'Deny log on as a service' |
| 1.1.1.2.3.37 | Set 'Manage auditing and security log' to 'Administrators' |
| 1.1.1.2.3.38 | Configure 'Lock pages in memory' |
| 1.1.1.2.3.39 | Configure 'Force shutdown from a remote system' |
| 1.1.1.2.3.40 | Set 'Modify firmware environment values' to 'Administrators' |
| 1.1.1.2.3.41 | Configure 'Log on as a batch job' |
| 1.1.1.3.1 | Set 'Retention method for system log' to 'Overwrites events as needed' |
| 1.1.1.3.2 | Set 'Maximum application log size' to '16384' |
| 1.1.1.3.3 | Set 'Retention method for security log' to 'Overwrites events as needed' |
| 1.1.1.3.4 | Set 'Maximum system log size' to '16384' |
| 1.1.1.3.5 | Set 'Maximum security log size' to '81920' |
| 1.1.1.3.6 | Set 'Retention method for application log' to 'Overwrites events as needed' |
| 1.1.1.3.7 | Configure 'Retain system log' |
| 1.1.1.3.8 | Configure 'Retain security log' |
| 1.1.1.3.9 | Configure 'Retain application log' |
| 1.2.1.1.1.1.1 | Configure 'Windows Firewall: Allow ICMP exceptions' |
| 1.2.1.1.1.1.2 | Configure 'Windows Firewall: Define inbound port exceptions' |
| 1.2.1.1.1.1.3 | Configure 'Windows Firewall: Prohibit unicast response to multicast or broadcast requests' |
| 1.2.1.1.1.1.4 | Configure 'Windows Firewall: Allow local program exceptions' |
| 1.2.1.1.1.1.5 | Configure 'Windows Firewall: Allow inbound remote administration exception' |
| 1.2.1.1.1.1.6 | Configure 'Windows Firewall: Allow inbound Remote Desktop exceptions' |
| 1.2.1.1.1.1.7 | Configure 'Windows Firewall: Allow inbound UPnP framework exceptions' |
| 1.2.1.1.1.1.8 | Configure 'Windows Firewall: Allow inbound file and printer sharing exception' |
| 1.2.1.1.1.1.9 | Configure 'Windows Firewall: Define inbound program exceptions' |
| 1.2.1.1.1.1.10 | Configure 'Windows Firewall: Allow local port exceptions' |
| 1.2.1.1.1.1.11 | Configure 'Windows Firewall: Prohibit notifications' |
| 1.2.1.1.1.1.12 | Configure 'Windows Firewall: Do not allow exceptions' |
| 1.2.1.1.1.1.13 | Configure 'Windows Firewall: Protect all network connections' |
| 1.2.1.1.1.2.1 | Configure 'Windows Firewall: Allow inbound UPnP framework exceptions' |
| 1.2.1.1.1.2.2 | Configure 'Windows Firewall: Do not allow exceptions' |
| 1.2.1.1.1.2.3 | Configure 'Windows Firewall: Allow local program exceptions' |
| 1.2.1.1.1.2.4 | Configure 'Windows Firewall: Allow local port exceptions' |
| 1.2.1.1.1.2.5 | Configure 'Windows Firewall: Allow inbound remote administration exception' |
| 1.2.1.1.1.2.6 | Configure 'Windows Firewall: Allow inbound file and printer sharing exception' |
| 1.2.1.1.1.2.7 | Configure 'Windows Firewall: Allow ICMP exceptions' |
| 1.2.1.1.1.2.8 | Configure 'Windows Firewall: Prohibit notifications' |
| 1.2.1.1.1.2.9 | Configure 'Windows Firewall: Define inbound port exceptions' |
| 1.2.1.1.1.2.10 | Configure 'Windows Firewall: Protect all network connections' |
| 1.2.1.1.1.2.11 | Configure 'Windows Firewall: Prohibit unicast response to multicast or broadcast requests' |
| 1.2.1.1.1.2.12 | Configure 'Windows Firewall: Define inbound program exceptions' |
| 1.2.1.1.1.2.13 | Configure 'Windows Firewall: Allow inbound Remote Desktop exceptions' |
| 1.2.2.1.1 | Configure 'Offer Remote Assistance' |
| 1.2.2.1.2 | Configure 'Solicited Remote Assistance' |
| 1.2.2.2.1.1 | Configure 'Turn off Windows Update device driver searching' |
| 1.2.2.2.1.2 | Configure 'Turn off Search Companion content file updates' |
| 1.2.2.2.1.3 | Configure 'Turn off Internet download for Web publishing and online ordering wizards' |
| 1.2.2.2.1.4 | Configure 'Turn off the Windows Messenger Customer Experience Improvement Program' |
| 1.2.2.2.1.5 | Configure 'Turn off printing over HTTP' |
| 1.2.2.2.1.6 | Configure 'Turn off the "Publish to Web" task for files and folders' |
| 1.2.2.2.1.7 | Configure 'Turn off downloading of print drivers over HTTP' |
| 1.2.2.3.1 | Configure 'Registry policy processing' |
| 1.2.2.3.2 | Configure 'Do not apply during periodic background processing' |
| 1.2.2.3.3 | Configure 'Process even if the Group Policy objects have not changed' |
| 1.2.2.4.1 | Set 'RPC Endpoint Mapper Client Authentication' to 'Enabled' |
| 1.2.2.4.2 | Set 'Restrictions for Unauthenticated RPC clients' to 'Enabled:Authenticated' |
| 1.2.2.5.1 | Configure 'Do not process the legacy run list' |
| 1.2.2.5.2 | Configure 'Do not process the run once list' |
| 1.2.3.1.1 | Set 'Turn off Autoplay' to 'Enabled:All drives' |
| 1.2.3.2.2 | Configure 'Specify intranet Microsoft update service location' |
| 1.2.3.2.3 | Configure 'Set the intranet statistics server' |
| 1.2.3.2.4 | Configure 'Set the intranet update service for detecting updates' |
| 1.2.3.2.6 | Configure 'Do not display 'Install Updates and Shut Down' option in Shut Down Windows dialog box' |
| 1.2.3.2.7 | Configure 'Do not adjust default option to 'Install Updates and Shut Down' in Shut Down Windows dialog box' |
| 1.2.3.3.1 | Configure 'Do not allow Windows Messenger to be run' |
| 1.2.3.4.1.1 | Configure 'Do not allow passwords to be saved' |
| 1.2.3.4.2.1.1 | Configure 'Do not allow drive redirection' |
| 1.2.3.4.2.3.1 | Configure 'Set client connection encryption level' |
| 1.2.3.4.2.3.2 | Configure 'Always prompt for password upon connection' |
| 1.2.3.5.1.1 | Configure 'Report operating system errors' |
| 1.2.3.5.2 | Configure 'Display Error Notification' |
| 1.2.3.7.1 | Set 'Always install with elevated privileges' to 'Disabled' |
| 1.2.3.8.1 | Configure 'Require trusted path for credential entry.' |

</details>
