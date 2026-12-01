# Cloud deployment notes: CIS Microsoft Windows Server 2012 v 1.0.0 0 1 - 3 1 - 2013

How to apply this benchmark on **AWS, Azure and Google Cloud** VMs: which recommendations apply as written, which need cloud-specific settings, and which conflict with a cloud feature. Read [the cloud guide](../README.md) first for the statuses, the hardening workflow and the platform reference.

Source: [`extracted/Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2012_Benchmark_v1.0.0_ARCHIVE`](../../extracted/Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2012_Benchmark_v1.0.0_ARCHIVE/README.md) · 245 recommendations · machine-readable: [`CIS_Microsoft_Windows_Server_2012_Benchmark_v1.0.0_ARCHIVE.json`](CIS_Microsoft_Windows_Server_2012_Benchmark_v1.0.0_ARCHIVE.json)

| Status | AWS | Azure | Google Cloud |
|---|---|---|---|
| **Conditional**: apply unless the workload condition is true | 1 | 1 | 1 |
| **Adjust**: apply with cloud-specific settings | 6 | 6 | 5 |
| **N/A**: the hardware/component does not exist on cloud VMs; harmless to apply | 2 | 2 | 2 |
| **Apply**: apply as written | 236 | 236 | 237 |

## Workload conditions

`Conditional` recommendations depend on what the server does. Set these variables per host group in the Ansible inventory:

| Condition | Ansible variable |
|---|---|
| Stores network credentials (cmdkey for Azure Files, scheduled tasks) | `cis_stored_network_credentials: true` |

## Recommendations that need attention on cloud

| ID | Title | AWS | Azure | GCP | Rule |
|---|---|---|---|---|---|
| 1.1.1.1 | Set 'Account lockout threshold' to '5 invalid logon attempt(s)' | Adjust | Adjust | Adjust | [Account lockout including the Administrator](#win-lockout) |
| 1.1.2.40 | Set 'Audit Policy: Object Access: Removable Storage' to 'No Auditing' | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#win-no-hardware) |
| 1.1.3.1.1 | Configure 'Accounts: Rename administrator account' | Adjust | Adjust | Apply | [Rename the Administrator account](#win-admin-rename) |
| 1.1.3.4.4 | Set 'Devices: Allowed to format and eject removable media' to 'Administrators' | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#win-no-hardware) |
| 1.1.3.7.12 | Set 'Interactive logon: Machine account lockout threshold' to 10 or fewer invalid logon attempts | Adjust | Adjust | Adjust | [Account lockout including the Administrator](#win-lockout) |
| 1.1.3.11.1 | Configure 'Network access: Do not allow storage of passwords and credentials for network authentication' | Conditional | Conditional | Conditional | [No stored network credentials](#win-stored-creds) |
| 1.1.5.1.6 | Set 'Windows Firewall: Public: Firewall state' to 'On (recommended)' | Adjust | Adjust | Adjust | [Firewall on, inbound blocked](#win-firewall-inbound) |
| 1.1.5.2.6 | Set 'Windows Firewall: Private: Firewall state' to 'On (recommended)' | Adjust | Adjust | Adjust | [Firewall on, inbound blocked](#win-firewall-inbound) |
| 1.1.5.3.6 | Set 'Windows Firewall: Domain: Firewall state' to 'On (recommended)' | Adjust | Adjust | Adjust | [Firewall on, inbound blocked](#win-firewall-inbound) |

## What to do, by rule

### Rename the Administrator account

<a id="win-admin-rename"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Apply**

**Why:** AWS: when an instance boots from a Sysprep'd AMI, the EC2Launch v2 unattend.xml runs `net user Administrator /ACTIVE:YES ...` and `EC2Launch.exe internal randomize-password --username Administrator`, by name. An account renamed inside the image no longer matches these steps, and EC2 Image Builder users report Sysprep/AWSTOE failures after renaming it during the build. Renaming does not change the account's SID or password (Microsoft), so a rename done after EC2Launch has set the password keeps the 'Get Windows password' value valid. EC2Launch v1 (Windows Server 2016/2019) finds the built-in administrator by its -500 SID and prints its current name with the encrypted password. Azure: the admin user is named at deployment; VMAccess 'Reset password' with a name that does not exist adds a new local admin. Google Cloud: the built-in Administrator is disabled by default and not used for access.

**How:**

- AWS: keep the built-in Administrator untouched in the AMI and the Image Builder pipeline. Apply the rename after first boot, once EC2Launch has set the password: from user data (runs after the setAdminAccount task), SSM State Manager, Ansible or a domain GPO. Log in with the new name and the password from 'Get Windows password' (the console's RDP dialog may still suggest 'Administrator').
- AWS: the EC2Launch v2 password reset (deleting `.run-once`) re-runs setAdminAccount for the name in agent-config.yml (default `Administrator`). After a rename, either set `setAdminAccount` `name:` to the new name, or use SSM Run Command / EC2Rescue to reset the password.
- AWS, if the rename must be baked into the AMI: EC2Launch v2 has a documented option to change the administrator user name (`setAdminAccount` `name:`). AWS does not document how it interacts with the unattend.xml steps above, so verify once: build the AMI with the name set, launch with a key pair, retrieve the password, RDP with the new name, and check `Get-LocalUser | Where-Object SID -like '*-500'` and that no second 'Administrator' account was created.
- Azure: apply. Record the new name; VMAccess reset must use it to reset that account (another name creates an extra admin account). Not supported on domain controllers.
- Google Cloud: apply as written.

**Sources:** [AWS: Create an AMI using Windows Sysprep with EC2Launch v2 (unattend.xml commands)](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/sysprep-using-ec2launchv2.html) · [AWS: EC2Launch v2 task definitions (setAdminAccount name, PreReady stage)](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2launch-v2-task-definitions.html) · [AWS What's New, Jul 2020: EC2Launch v2 can change the local administrator's username](https://aws.amazon.com/about-aws/whats-new/2020/07/introducing-ec2-launch-v2-simplify-customizing-windows-instances) · [AWS: Reset the Windows admin password with EC2Launch v2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ResettingAdminPassword_EC2Launchv2.html) · [AWS re:Post (community experts): renaming the local admin in EC2 Image Builder](https://repost.aws/questions/QU1LTdW0KERAOdOCbcCxQU1A/renaming-local-admin-account-using-ec2-image-builder-for-windows-11-images) · [EC2Launch v1 scripts (community mirror): Set-AdminAccount selects the SID ending in -500](https://github.com/grephq/Amazon-EC2-Windows/blob/master/Module/Scripts/Set-AdminAccount.ps1) · [Microsoft: Local accounts (a renamed Administrator keeps its SID)](https://learn.microsoft.com/en-us/windows/security/identity-protection/access-control/local-accounts) · [Microsoft: Reset Remote Desktop Services or its administrator password in a Windows VM](https://learn.microsoft.com/en-us/troubleshoot/azure/virtual-machines/windows/reset-rdp) · [Google Cloud: Manage accounts and credentials on Windows VMs](https://cloud.google.com/compute/docs/instances/windows/generating-credentials)

Recommendations: 1.1.3.1.1

### Firewall on, inbound blocked

<a id="win-firewall-inbound"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Block-by-default needs explicit allow rules for the management path and the platform endpoints.

**How:**

- Allow RDP/WinRM/SSH only from the admin/bastion ranges (or use SSM / Azure Run Command / IAP), and outbound to 169.254.169.254 (metadata); Azure also 168.63.129.16 (VM agent).
- Security groups / NSGs / VPC firewall rules remain the first layer.

Recommendations: 1.1.5.1.6, 1.1.5.2.6, 1.1.5.3.6

### No stored network credentials

<a id="win-stored-creds"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Stores network credentials (cmdkey for Azure Files, scheduled tasks) (`cis_stored_network_credentials: true`)

**Why:** Persistent Azure Files mounts store the storage key with cmdkey, and scheduled tasks may store credentials; this setting blocks both.

**How:**

- Use identity-based access (AD/Entra Kerberos for Azure Files, gMSA for tasks) and apply as written; otherwise record the exception.

Recommendations: 1.1.3.11.1

### Account lockout including the Administrator

<a id="win-lockout"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** An internet-exposed RDP port lets anyone lock the only admin account.

**How:**

- Do not expose RDP to the internet (Bastion / Fleet Manager / IAP, security groups); keep a break-glass path (SSM Run Command, Azure Run Command, serial console SAC).

Recommendations: 1.1.1.1, 1.1.3.7.12

### Hardware that cloud VMs do not have

<a id="win-no-hardware"></a>AWS: **N/A** · Azure: **N/A** · Google Cloud: **N/A**

**Why:** Cloud VMs do not sleep and have no camera, Bluetooth or removable drives.

**How:**

- Harmless to apply.

Recommendations: 1.1.2.40, 1.1.3.4.4

## Recommendations that apply as written (236)

No cloud-specific handling is needed for these on AWS, Azure or Google Cloud.

<details><summary>Show the list</summary>

| ID | Title |
|---|---|
| 1.1.1.2 | Set 'Account lockout duration' to '15 or more minute(s)' |
| 1.1.1.3 | Set 'Reset account lockout counter after' to '15 minute(s)' |
| 1.1.1.4 | Set 'Minimum password length' to '14 or more character(s)' |
| 1.1.1.5 | Set 'Enforce password history' to '24 or more password(s)' |
| 1.1.1.6 | Set 'Password must meet complexity requirements' to 'Enabled' |
| 1.1.1.7 | Set 'Store passwords using reversible encryption' to 'Disabled' |
| 1.1.1.8 | Set 'Minimum password age' to '1 or more day(s)' |
| 1.1.1.9 | Set 'Maximum password age' to '60 or fewer days' |
| 1.1.2.1 | Set 'Audit Policy: Account Logon: Credential Validation' to 'Success and Failure' |
| 1.1.2.2 | Set 'Audit Policy: Account Logon: Kerberos Authentication Service' to 'No Auditing' |
| 1.1.2.3 | Set 'Audit Policy: Account Logon: Kerberos Service Ticket Operations' to 'No Auditing' |
| 1.1.2.4 | Set 'Audit Policy: Account Logon: Other Account Logon Events' to 'No Auditing' |
| 1.1.2.5 | Set 'Audit Policy: Account Management: Application Group Management' to 'No Auditing' |
| 1.1.2.6 | Configure 'Audit Policy: Account Management: Computer Account Management' |
| 1.1.2.7 | Set 'Audit Policy: Account Management: Distribution Group Management' to 'No Auditing' |
| 1.1.2.8 | Set 'Audit Policy: Account Management: Other Account Management Events' to 'Success and Failure' |
| 1.1.2.9 | Set 'Audit Policy: Account Management: Security Group Management' to 'Success and Failure' |
| 1.1.2.10 | Set 'Audit Policy: Account Management: User Account Management' to 'Success and Failure' |
| 1.1.2.11 | Set 'Audit Policy: Detailed Tracking: DPAPI Activity' to 'No Auditing' |
| 1.1.2.12 | Set 'Audit Policy: Detailed Tracking: Process Creation' to 'Success' |
| 1.1.2.13 | Set 'Audit Policy: Detailed Tracking: Process Termination' to 'No Auditing' |
| 1.1.2.14 | Set 'Audit Policy: Detailed Tracking: RPC Events' to 'No Auditing' |
| 1.1.2.15 | Set 'Audit Policy: DS Access: Detailed Directory Service Replication' to 'No Auditing' |
| 1.1.2.16 | Set 'Audit Policy: DS Access: Directory Service Access' to 'Success and Failure' |
| 1.1.2.17 | Set 'Audit Policy: DS Access: Directory Service Changes' to 'Success and Failure' |
| 1.1.2.18 | Set 'Audit Policy: DS Access: Directory Service Replication' to 'No Auditing' |
| 1.1.2.19 | Set 'Audit Policy: Logon-Logoff: Account Lockout' to 'No Auditing' |
| 1.1.2.20 | Set 'Audit Policy: Logon-Logoff: IPsec Extended Mode' to 'No Auditing' |
| 1.1.2.21 | Set 'Audit Policy: Logon-Logoff: IPsec Main Mode' to 'No Auditing' |
| 1.1.2.22 | Set 'Audit Policy: Logon-Logoff: IPsec Quick Mode' to 'No Auditing' |
| 1.1.2.23 | Set 'Audit Policy: Logon-Logoff: Logoff' to 'Success' |
| 1.1.2.24 | Set 'Audit Policy: Logon-Logoff: Logon' to 'Success and Failure' |
| 1.1.2.25 | Set 'Audit Policy: Logon-Logoff: Network Policy Server' to 'No Auditing' |
| 1.1.2.26 | Set 'Audit Policy: Logon-Logoff: Other Logon/Logoff Events' to 'No Auditing' |
| 1.1.2.27 | Set 'Audit Policy: Logon-Logoff: Special Logon' to 'Success' |
| 1.1.2.28 | Set 'Audit Policy: Object Access: Application Generated' to 'No Auditing' |
| 1.1.2.29 | Set 'Audit Policy: Object Access: Central Access Policy Staging' to 'No Auditing' |
| 1.1.2.30 | Set 'Audit Policy: Object Access: Certification Services' to 'No Auditing' |
| 1.1.2.31 | Set 'Audit Policy: Object Access: Detailed File Share' to 'No Auditing' |
| 1.1.2.32 | Set 'Audit Policy: Object Access: File Share' to 'No Auditing' |
| 1.1.2.33 | Set 'Audit Policy: Object Access: File System' to 'No Auditing' |
| 1.1.2.34 | Set 'Audit Policy: Object Access: Filtering Platform Connection' to 'No Auditing' |
| 1.1.2.35 | Set 'Audit Policy: Object Access: Filtering Platform Packet Drop' to 'No Auditing' |
| 1.1.2.36 | Set 'Audit Policy: Object Access: Handle Manipulation' to 'No Auditing' |
| 1.1.2.37 | Set 'Audit Policy: Object Access: Kernel Object' to 'No Auditing' |
| 1.1.2.38 | Set 'Audit Policy: Object Access: Other Object Access Events' to 'No Auditing' |
| 1.1.2.39 | Set 'Audit Policy: Object Access: Registry' to 'No Auditing' |
| 1.1.2.41 | Set 'Audit Policy: Object Access: SAM' to 'No Auditing' |
| 1.1.2.42 | Set 'Audit Policy: Policy Change: Audit Policy Change' to 'Success and Failure' |
| 1.1.2.43 | Set 'Audit Policy: Policy Change: Authentication Policy Change' to 'Success' |
| 1.1.2.44 | Set 'Audit Policy: Policy Change: Authorization Policy Change' to 'No Auditing' |
| 1.1.2.45 | Set 'Audit Policy: Policy Change: Filtering Platform Policy Change' to 'No Auditing' |
| 1.1.2.46 | Set 'Audit Policy: Policy Change: MPSSVC Rule-Level Policy Change' to 'No Auditing' |
| 1.1.2.47 | Set 'Audit Policy: Policy Change: Other Policy Change Events' to 'No Auditing' |
| 1.1.2.48 | Set 'Audit Policy: Privilege Use: Non Sensitive Privilege Use' to 'No Auditing' |
| 1.1.2.49 | Set 'Audit Policy: Privilege Use: Other Privilege Use Events' to 'No Auditing' |
| 1.1.2.50 | Set 'Audit Policy: Privilege Use: Sensitive Privilege Use' to 'Success and Failure' |
| 1.1.2.51 | Set 'Audit Policy: System: IPsec Driver' to 'Success and Failure' |
| 1.1.2.52 | Set 'Audit Policy: System: Other System Events' to 'No Auditing' |
| 1.1.2.53 | Set 'Audit Policy: System: Security State Change' to 'Success and Failure' |
| 1.1.2.54 | Set 'Audit Policy: System: Security System Extension' to 'Success and Failure' |
| 1.1.2.55 | Set 'Audit Policy: System: System Integrity' to 'Success and Failure' |
| 1.1.3.1.2 | Configure 'Accounts: Rename guest account' |
| 1.1.3.1.3 | Set 'Accounts: Limit local account use of blank passwords to console logon only' to 'Enabled' |
| 1.1.3.2.1 | Configure 'Audit: Audit the access of global system objects' |
| 1.1.3.2.2 | Configure 'Audit: Audit the use of Backup and Restore privilege' |
| 1.1.3.2.3 | Set 'Audit: Force audit policy subcategory settings (Windows Vista or later) to override audit policy category settings' to 'Enabled' |
| 1.1.3.2.4 | Set 'Audit: Shut down system immediately if unable to log security audits' to 'Disabled' |
| 1.1.3.3.1 | Configure 'DCOM: Machine Access Restrictions in Security Descriptor Definition Language (SDDL) syntax' |
| 1.1.3.3.2 | Configure 'DCOM: Machine Launch Restrictions in Security Descriptor Definition Language (SDDL) syntax' |
| 1.1.3.4.1 | Configure 'Devices: Allow undock without having to log on' |
| 1.1.3.4.2 | Configure 'Devices: Restrict CD-ROM access to locally loggedon user only' |
| 1.1.3.4.3 | Configure 'Devices: Restrict floppy access to locally logged-on user only' |
| 1.1.3.4.5 | Set 'Devices: Prevent users from installing printer drivers' to 'Enabled' |
| 1.1.3.5.1 | Set 'Domain controller: Allow server operators to schedule tasks' to 'Disabled' |
| 1.1.3.5.2 | Set 'Domain controller: LDAP server signing requirements' to 'Require signing' |
| 1.1.3.5.3 | Set 'Domain controller: Refuse machine account password changes' to 'Disabled' |
| 1.1.3.6.1 | Set 'Domain member: Digitally encrypt or sign secure channel data (always)' to 'Enabled' |
| 1.1.3.6.2 | Set 'Domain member: Digitally encrypt secure channel data (when possible)' to 'Enabled' |
| 1.1.3.6.3 | Set 'Domain member: Digitally sign secure channel data (when possible)' to 'Enabled' |
| 1.1.3.6.4 | Set 'Domain member: Disable machine account password changes' to 'Disabled' |
| 1.1.3.6.5 | Set 'Domain member: Maximum machine account password age' to '30 or fewer day(s)' |
| 1.1.3.6.6 | Set 'Domain member: Require strong (Windows 2000 or later) session key' to 'Enabled' |
| 1.1.3.7.1 | Configure 'Interactive logon: Display user information when the session is locked' |
| 1.1.3.7.2 | Configure 'Interactive logon: Message text for users attempting to log on' |
| 1.1.3.7.3 | Configure 'Interactive logon: Message title for users attempting to log on' |
| 1.1.3.7.4 | Configure 'Interactive logon: Require smart card' |
| 1.1.3.7.5 | Set 'Interactive logon: Do not display last user name' to 'Enabled' |
| 1.1.3.7.6 | Set 'Interactive logon: Do not require CTRL+ALT+DEL' to 'Disabled' |
| 1.1.3.7.7 | Set 'Interactive logon: Machine inactivity limit' to '900 or fewer seconds' |
| 1.1.3.7.8 | Set 'Interactive logon: Number of previous logons to cache (in case domain controller is not available)' to '4 or fewer logon(s)' |
| 1.1.3.7.9 | Set 'Interactive logon: Prompt user to change password before expiration' to '14 or more day(s)' |
| 1.1.3.7.10 | Set 'Interactive logon: Require Domain Controller authentication to unlock workstation' to 'Disabled' |
| 1.1.3.7.11 | Set 'Interactive logon: Smart card removal behavior' to 'Lock Workstation' |
| 1.1.3.8.1 | Set 'Microsoft network client: Digitally sign communications (always)' to 'Enabled' |
| 1.1.3.8.2 | Set 'Microsoft network client: Digitally sign communications (if server agrees)' to 'Enabled' |
| 1.1.3.8.3 | Set 'Microsoft network client: Send unencrypted password to third-party SMB servers' to 'Disabled' |
| 1.1.3.9.1 | Configure 'Microsoft network server: Server SPN target name validation level' |
| 1.1.3.9.2 | Set 'Microsoft network server: Amount of idle time required before suspending session' to '15 or fewer minute(s)' |
| 1.1.3.9.3 | Set 'Microsoft network server: Digitally sign communications (always)' to 'Enabled' |
| 1.1.3.9.4 | Set 'Microsoft network server: Digitally sign communications (if client agrees)' to 'Enabled' |
| 1.1.3.9.5 | Set 'Microsoft network server: Disconnect clients when logon hours expire' to 'Enabled' |
| 1.1.3.10.1 | Configure 'MSS: (AutoReboot) Allow Windows to automatically restart after a system crash (recommended except for highly secure environments)' |
| 1.1.3.10.2 | Configure 'MSS: (AutoShareServer) Enable Administrative Shares (recommended except for highly secure environments)' |
| 1.1.3.10.3 | Configure 'MSS: (EnableICMPRedirect) Allow ICMP redirects to override OSPF generated routes' |
| 1.1.3.10.4 | Configure 'MSS: (Hidden) Hide Computer From the Browse List (not recommended except for highly secure environments)' |
| 1.1.3.10.5 | Configure 'MSS: (KeepAliveTime) How often keep-alive packets are sent in milliseconds' |
| 1.1.3.10.6 | Configure 'MSS: (NoDefaultExempt) Configure IPSec exemptions for various types of network traffic.' |
| 1.1.3.10.7 | Configure 'MSS: (NoNameReleaseOnDemand) Allow the computer to ignore NetBIOS name release requests except from WINS servers' |
| 1.1.3.10.8 | Configure 'MSS: (PerformRouterDiscovery) Allow IRDP to detect and configure Default Gateway addresses (could lead to DoS)' |
| 1.1.3.10.9 | Configure 'MSS: (TcpMaxDataRetransmissions IPv6) How many times unacknowledged data is retransmitted (3 recommended, 5 is default)' |
| 1.1.3.10.10 | Configure 'MSS: (TcpMaxDataRetransmissions) How many times unacknowledged data is retransmitted (3 recommended, 5 is default)' |
| 1.1.3.10.11 | Set 'MSS: (AutoAdminLogon) Enable Automatic Logon (not recommended)' to 'Disabled' |
| 1.1.3.10.12 | Set 'MSS: (DisableIPSourceRouting IPv6) IP source routing protection level (protects against packet spoofing)' to 'Highest protection, source routing is completely disabled' |
| 1.1.3.10.13 | Set 'MSS: (DisableIPSourceRouting) IP source routing protection level (protects against packet spoofing)' to 'Highest protection, source routing is completely disabled' |
| 1.1.3.10.14 | Set 'MSS: (SafeDllSearchMode) Enable Safe DLL search mode (recommended)' to 'Enabled' |
| 1.1.3.10.15 | Set 'MSS: (ScreenSaverGracePeriod) The time in seconds before the screen saver grace period expires (0 recommended)' to '0' |
| 1.1.3.10.16 | Set 'MSS: (WarningLevel) Percentage threshold for the security event log at which the system will generate a warning' to '0.9 or less' |
| 1.1.3.11.2 | Configure 'Network access: Named Pipes that can be accessed anonymously' |
| 1.1.3.11.3 | Configure 'Network access: Shares that can be accessed anonymously' |
| 1.1.3.11.4 | Set 'Network access: Allow anonymous SID/Name translation' to 'Disabled' |
| 1.1.3.11.5 | Set 'Network access: Do not allow anonymous enumeration of SAM accounts and shares' to 'Enabled' |
| 1.1.3.11.6 | Set 'Network access: Do not allow anonymous enumeration of SAM accounts' to 'Enabled' |
| 1.1.3.11.7 | Set 'Network access: Let Everyone permissions apply to anonymous users' to 'Disabled' |
| 1.1.3.11.8 | Set 'Network access: Remotely accessible registry paths and sub-paths' to 'System\CurrentControlSet\Control\Print\Printers System\CurrentControlSet\Services\Eventlog Software\Microsoft\OLAP Server Sof |
| 1.1.3.11.9 | Set 'Network access: Remotely accessible registry paths' to 'System\CurrentControlSet\Control\ProductOptions System\CurrentControlSet\Control\Server Applications Software\Microsoft\Windows NT\CurrentV |
| 1.1.3.11.10 | Set 'Network access: Restrict anonymous access to Named Pipes and Shares' to 'Enabled' |
| 1.1.3.11.11 | Set 'Network access: Sharing and security model for local accounts' to 'Classic - local users authenticate as themselves' |
| 1.1.3.12.1 | Configure 'Network Security: Allow PKU2U authentication requests to this computer to use online identities' |
| 1.1.3.12.2 | Configure 'Network Security: Configure encryption types allowed for Kerberos' |
| 1.1.3.12.3 | Configure 'Network security: Force logoff when logon hours expire' |
| 1.1.3.12.4 | Configure 'Network Security: Restrict NTLM: Add remote server exceptions for NTLM authentication' |
| 1.1.3.12.5 | Configure 'Network Security: Restrict NTLM: Add server exceptions in this domain' |
| 1.1.3.12.6 | Configure 'Network Security: Restrict NTLM: Audit Incoming NTLM Traffic' |
| 1.1.3.12.7 | Configure 'Network Security: Restrict NTLM: Audit NTLM authentication in this domain' |
| 1.1.3.12.8 | Configure 'Network Security: Restrict NTLM: Incoming NTLM traffic' |
| 1.1.3.12.9 | Configure 'Network Security: Restrict NTLM: NTLM authentication in this domain' |
| 1.1.3.12.10 | Configure 'Network Security: Restrict NTLM: Outgoing NTLM traffic to remote servers' |
| 1.1.3.12.11 | Set 'Network security: Allow Local System to use computer identity for NTLM' to 'Enabled' |
| 1.1.3.12.12 | Set 'Network security: Allow LocalSystem NULL session fallback' to 'Disabled' |
| 1.1.3.12.13 | Set 'Network security: Do not store LAN Manager hash value on next password change' to 'Enabled' |
| 1.1.3.12.14 | Set 'Network security: LAN Manager authentication level' to 'Send NTLMv2 response only. Refuse LM & NTLM' |
| 1.1.3.12.15 | Set 'Network security: LDAP client signing requirements' to 'Negotiate signing' |
| 1.1.3.12.16 | Set 'Network security: Minimum session security for NTLM SSP based (including secure RPC) clients' to 'Require NTLMv2 session security,Require 128-bit encryption' |
| 1.1.3.12.17 | Set 'Network security: Minimum session security for NTLM SSP based (including secure RPC) servers' to 'Require NTLMv2 session security,Require 128-bit encryption' |
| 1.1.3.13.1 | Set 'Recovery console: Allow automatic administrative logon' to 'Disabled' |
| 1.1.3.13.2 | Set 'Recovery console: Allow floppy copy and access to all drives and all folders' to 'Disabled' |
| 1.1.3.14.1 | Set 'Shutdown: Allow system to be shut down without having to log on' to 'Disabled' |
| 1.1.3.14.2 | Set 'Shutdown: Clear virtual memory pagefile' to 'Disabled' |
| 1.1.3.15.1 | Configure 'System cryptography: Force strong key protection for user keys stored on the computer' |
| 1.1.3.15.2 | Set 'System cryptography: Use FIPS compliant algorithms for encryption, hashing, and signing' to 'Enabled' |
| 1.1.3.16.1 | Set 'System objects: Require case insensitivity for nonWindows subsystems' to 'Enabled' |
| 1.1.3.16.2 | Set 'System objects: Strengthen default permissions of internal system objects (e.g. Symbolic Links)' to 'Enabled' |
| 1.1.3.17.1 | Configure 'System settings: Optional subsystems' |
| 1.1.3.17.2 | Set 'System settings: Use Certificate Rules on Windows Executables for Software Restriction Policies' to 'Enabled' |
| 1.1.3.18.1 | Set 'User Account Control: Admin Approval Mode for the Built-in Administrator account' to 'Enabled' |
| 1.1.3.18.2 | Set 'User Account Control: Allow UIAccess applications to prompt for elevation without using the secure desktop' to 'Disabled' |
| 1.1.3.18.3 | Set 'User Account Control: Behavior of the elevation prompt for administrators in Admin Approval Mode' to 'Prompt for consent for non-Windows binaries' |
| 1.1.3.18.4 | Set 'User Account Control: Behavior of the elevation prompt for standard users' to 'Prompt for credentials' |
| 1.1.3.18.5 | Set 'User Account Control: Detect application installations and prompt for elevation' to 'Enabled' |
| 1.1.3.18.6 | Set 'User Account Control: Only elevate executables that are signed and validated' to 'Disabled' |
| 1.1.3.18.7 | Set 'User Account Control: Only elevate UIAccess applications that are installed in secure locations' to 'Enabled' |
| 1.1.3.18.8 | Set 'User Account Control: Run all administrators in Admin Approval Mode' to 'Enabled' |
| 1.1.3.18.9 | Set 'User Account Control: Switch to the secure desktop when prompting for elevation' to 'Enabled' |
| 1.1.3.18.10 | Set 'User Account Control: Virtualize file and registry write failures to per-user locations' to 'Enabled' |
| 1.1.4.1 | Configure 'Deny log on through Remote Desktop Services' |
| 1.1.4.2 | Configure 'Log on as a service' |
| 1.1.4.3 | Set 'Access Credential Manager as a trusted caller' to 'No One' |
| 1.1.4.4 | Configure 'Access this computer from the network' |
| 1.1.4.5 | Set 'Act as part of the operating system' to 'No One' |
| 1.1.4.6 | Set 'Add workstations to domain' to 'Administrators' |
| 1.1.4.7 | Set 'Adjust memory quotas for a process' to 'Administrators, Local Service, Network Service' |
| 1.1.4.8 | Set 'Allow log on locally' to 'Administrators' |
| 1.1.4.9 | Set 'Allow log on through Remote Desktop Services' to 'Administrators' |
| 1.1.4.10 | Set 'Back up files and directories' to 'Administrators' |
| 1.1.4.11 | Configure 'Bypass traverse checking' |
| 1.1.4.12 | Set 'Change the system time' to 'LOCAL SERVICE, Administrators' |
| 1.1.4.13 | Set 'Change the time zone' to 'LOCAL SERVICE, Administrators' |
| 1.1.4.14 | Set 'Create a pagefile' to 'Administrators' |
| 1.1.4.15 | Set 'Create a token object' to 'No One' |
| 1.1.4.16 | Set 'Create global objects' to 'Administrators, SERVICE, LOCAL SERVICE, NETWORK SERVICE' |
| 1.1.4.17 | Set 'Create permanent shared objects' to 'No One' |
| 1.1.4.18 | Set 'Create symbolic links' to 'Administrators' |
| 1.1.4.19 | Set 'Debug programs' to 'Administrators' |
| 1.1.4.20 | Set 'Deny access to this computer from the network' to 'Guests' |
| 1.1.4.21 | Set 'Deny log on as a batch job' to 'Guests' |
| 1.1.4.22 | Set 'Deny log on as a service' to 'No One' |
| 1.1.4.23 | Set 'Deny log on locally' to 'Guests' |
| 1.1.4.24 | Configure 'Enable computer and user accounts to be trusted for delegation' |
| 1.1.4.25 | Set 'Force shutdown from a remote system' to 'Administrators' |
| 1.1.4.26 | Set 'Generate security audits' to 'Local Service, Network Service' |
| 1.1.4.27 | Set 'Impersonate a client after authentication' to 'Administrators, SERVICE, Local Service, Network Service' |
| 1.1.4.28 | Set 'Increase a process working set' to 'Administrators, Local Service' |
| 1.1.4.29 | Set 'Increase scheduling priority' to 'Administrators' |
| 1.1.4.30 | Set 'Load and unload device drivers' to 'Administrators' |
| 1.1.4.31 | Set 'Lock pages in memory' to 'No One' |
| 1.1.4.32 | Set 'Log on as a batch job' to 'Administrators' |
| 1.1.4.33 | Set 'Manage auditing and security log' to 'Administrators' |
| 1.1.4.34 | Set 'Modify an object label' to 'No One' |
| 1.1.4.35 | Set 'Modify firmware environment values' to 'Administrators' |
| 1.1.4.36 | Set 'Perform volume maintenance tasks' to 'Administrators' |
| 1.1.4.37 | Set 'Profile single process' to 'Administrators' |
| 1.1.4.38 | Set 'Profile system performance' to 'Administrators,NT SERVICE\WdiServiceHost' |
| 1.1.4.39 | Set 'Remove computer from docking station' to 'Administrators' |
| 1.1.4.40 | Set 'Replace a process level token' to 'Local Service, Network Service' |
| 1.1.4.41 | Set 'Restore files and directories' to 'Administrators' |
| 1.1.4.42 | Set 'Shut down the system' to 'Administrators' |
| 1.1.4.43 | Set 'Synchronize directory service data' to 'No One' |
| 1.1.4.44 | Set 'Take ownership of files or other objects' to 'Administrators' |
| 1.1.5.1.1 | Set 'Inbound connections' to 'Enabled:Block (default)' |
| 1.1.5.1.2 | Set 'Windows Firewall: Public: Allow unicast response' to 'No' |
| 1.1.5.1.3 | Set 'Windows Firewall: Public: Apply local connection security rules' to 'Yes' |
| 1.1.5.1.4 | Set 'Windows Firewall: Public: Apply local firewall rules' to 'Yes (default)' |
| 1.1.5.1.5 | Set 'Windows Firewall: Public: Display a notification' to 'Yes' |
| 1.1.5.1.7 | Set 'Windows Firewall: Public: Outbound connections' to 'Allow (default)' |
| 1.1.5.2.1 | Set 'Inbound connections' to 'Enabled:Block (default)' |
| 1.1.5.2.2 | Set 'Windows Firewall: Private: Allow unicast response' to 'No' |
| 1.1.5.2.3 | Set 'Windows Firewall: Private: Apply local connection security rules' to 'Yes (default)' |
| 1.1.5.2.4 | Set 'Windows Firewall: Private: Apply local firewall rules' to 'Yes (default)' |
| 1.1.5.2.5 | Set 'Windows Firewall: Private: Display a notification' to 'Yes (default)' |
| 1.1.5.2.7 | Set 'Windows Firewall: Private: Outbound connections' to 'Allow (default)' |
| 1.1.5.3.1 | Set 'Inbound connections' to 'Enabled:Block (default)' |
| 1.1.5.3.2 | Set 'Windows Firewall: Domain: Allow unicast response' to 'No' |
| 1.1.5.3.3 | Set 'Windows Firewall: Domain: Apply local connection security rules' to 'Yes (default)' |
| 1.1.5.3.4 | Set 'Windows Firewall: Domain: Apply local firewall rules' to 'Yes (default)' |
| 1.1.5.3.5 | Set 'Windows Firewall: Domain: Display a notification' to 'Yes (default)' |
| 1.1.5.3.7 | Set 'Windows Firewall: Domain: Outbound connections' to 'Allow (default)' |
| 1.2.1.1.1 | Set 'Turn off Autoplay on:' to 'Enabled:All drives' |
| 1.2.1.2.1 | Set 'Security: Maximum Log Size (KB)' to 'Enabled:196608 or greater' |
| 1.2.1.2.2 | Set 'System: Maximum Log Size (KB)' to 'Enabled:32768 or greater' |
| 1.2.1.2.3 | Set 'Application: Maximum Log Size (KB)' to 'Enabled:32768 or greater' |
| 1.2.1.2.4 | Set 'Security: Control Event Log behavior when the log file reaches its maximum size' to 'Disabled' |
| 1.2.1.2.5 | Set 'System: Control Event Log behavior when the log file reaches its maximum size' to 'Disabled' |
| 1.2.1.2.6 | Set 'Application: Control Event Log behavior when the log file reaches its maximum size' to 'Disabled' |
| 1.2.1.3.1 | Configure 'Encryption Level' |
| 1.2.1.4.1 | Set 'Always install with elevated privileges' to 'Disabled' |

</details>
