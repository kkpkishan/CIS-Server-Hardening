# Cloud deployment notes: CIS Microsoft Windows Server 2012 R2 v1.1.0

How to apply this benchmark on **AWS, Azure and Google Cloud** VMs: which recommendations apply as written, which need cloud-specific settings, and which conflict with a cloud feature. Read [the cloud guide](../README.md) first for the statuses, the hardening workflow and the platform reference.

Source: [`extracted/Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2012_R2_Benchmark_v1.1.0`](../../extracted/Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2012_R2_Benchmark_v1.1.0/README.md) · 238 recommendations · machine-readable: [`CIS_Microsoft_Windows_Server_2012_R2_Benchmark_v1.1.0.json`](CIS_Microsoft_Windows_Server_2012_R2_Benchmark_v1.1.0.json)

| Status | AWS | Azure | Google Cloud |
|---|---|---|---|
| **Conditional**: apply unless the workload condition is true | 1 | 1 | 1 |
| **Adjust**: apply with cloud-specific settings | 18 | 18 | 17 |
| **N/A**: the hardware/component does not exist on cloud VMs; harmless to apply | 3 | 3 | 3 |
| **Apply**: apply as written | 216 | 216 | 217 |

## Workload conditions

`Conditional` recommendations depend on what the server does. Set these variables per host group in the Ansible inventory:

| Condition | Ansible variable |
|---|---|
| Windows VM is not joined to an AD domain (workgroup / stand-alone) | `cis_domain_joined: false` |

## Recommendations that need attention on cloud

| ID | Title | AWS | Azure | GCP | Rule |
|---|---|---|---|---|---|
| 1.2.2 | Set 'Account lockout threshold' to 10 or fewer invalid logon attempt(s), but not 0 | Adjust | Adjust | Adjust | [Account lockout including the Administrator](#win-lockout) |
| 2.2.21 | Set 'Deny log on through Remote Desktop Services' to include 'Guests, Local account' | Conditional | Conditional | Conditional | [Deny network / RDP logon to local accounts](#win-deny-local-accounts) |
| 2.3.1.4 | Configure 'Accounts: Rename administrator account' | Adjust | Adjust | Apply | [Rename the Administrator account](#win-admin-rename) |
| 2.3.4.1 | Set 'Devices: Allowed to format and eject removable media' to 'Administrators' | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#win-no-hardware) |
| 9.1.1 | Set 'Windows Firewall: Domain: Firewall state' to 'On (recommended)' | Adjust | Adjust | Adjust | [Firewall on, inbound blocked](#win-firewall-inbound) |
| 9.1.2 | Set 'Windows Firewall: Domain: Inbound connections' to 'Block (default)' | Adjust | Adjust | Adjust | [Firewall on, inbound blocked](#win-firewall-inbound) |
| 9.2.1 | Set 'Windows Firewall: Private: Firewall state' to 'On (recommended)' | Adjust | Adjust | Adjust | [Firewall on, inbound blocked](#win-firewall-inbound) |
| 9.2.2 | Set 'Windows Firewall: Private: Inbound connections' to 'Block (default)' | Adjust | Adjust | Adjust | [Firewall on, inbound blocked](#win-firewall-inbound) |
| 9.3.1 | Set 'Windows Firewall: Public: Firewall state' to 'On (recommended)' | Adjust | Adjust | Adjust | [Firewall on, inbound blocked](#win-firewall-inbound) |
| 9.3.2 | Set 'Windows Firewall: Public: Inbound connections' to 'Block (default)' | Adjust | Adjust | Adjust | [Firewall on, inbound blocked](#win-firewall-inbound) |
| 9.3.7 | Set 'Windows Firewall: Public: Apply local connection security rules' to 'No' | Adjust | Adjust | Adjust | [Firewall: ignore locally created rules](#win-firewall-local-rules) |
| 17.6.1 | Set 'Audit Removable Storage' to 'Success and Failure' | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#win-no-hardware) |
| 18.1.1.1 | Set 'Prevent enabling lock screen camera' to 'Enabled' | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#win-no-hardware) |
| 18.7.67.1.1 | Set 'Allow Basic authentication' to 'Disabled' | Adjust | Adjust | Adjust | [WinRM authentication and encryption](#win-winrm-auth) |
| 18.7.67.1.2 | Set 'Allow unencrypted traffic' to 'Disabled' | Adjust | Adjust | Adjust | [WinRM authentication and encryption](#win-winrm-auth) |
| 18.7.67.1.3 | Set 'Disallow Digest authentication' to 'Enabled' | Adjust | Adjust | Adjust | [WinRM authentication and encryption](#win-winrm-auth) |
| 18.7.67.2.1 | Set 'Allow Basic authentication' to 'Disabled' | Adjust | Adjust | Adjust | [WinRM authentication and encryption](#win-winrm-auth) |
| 18.7.67.2.2 | Set 'Allow unencrypted traffic' to 'Disabled' | Adjust | Adjust | Adjust | [WinRM authentication and encryption](#win-winrm-auth) |
| 18.7.71.1 | Set 'Configure Automatic Updates' to 'Enabled' | Adjust | Adjust | Adjust | [Automatic Updates schedule](#win-updates) |
| 18.7.71.2 | Set 'Configure Automatic Updates: Scheduled install day' to '0 - Every day' | Adjust | Adjust | Adjust | [Automatic Updates schedule](#win-updates) |
| 18.7.71.5 | Set 'No auto-restart with logged on users for scheduled automatic updates installations' to 'Disabled' | Adjust | Adjust | Adjust | [Automatic Updates schedule](#win-updates) |
| 18.7.71.6 | Set 'Reschedule Automatic Updates scheduled installations' to 'Enabled:1 minute' | Adjust | Adjust | Adjust | [Automatic Updates schedule](#win-updates) |

## What to do, by rule

### Deny network / RDP logon to local accounts

<a id="win-deny-local-accounts"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Windows VM is not joined to an AD domain (workgroup / stand-alone) (`cis_domain_joined: false`)

**Why:** On a workgroup VM every administrator is a local account, so this blocks RDP and network logons (WinRM, SMB admin shares). CIS's own caution: a standalone or cloud-hosted (Azure) system configured this way cannot be administered remotely.

**How:**

- Non-domain-joined VMs: use the CIS Stand-alone benchmark for these settings (it has no 'Local account' entry), or leave 'Local account' out and record the exception.
- Domain-joined VMs (AWS Managed Microsoft AD, Microsoft Entra Domain Services, Managed Microsoft AD on GCP): apply as written.

Recommendations: 2.2.21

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

Recommendations: 2.3.1.4

### Firewall: ignore locally created rules

<a id="win-firewall-local-rules"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** With 'Apply local firewall rules = No' only rules delivered by policy count; rules created on the VM (RDP, the WinRM listener for Ansible, OpenSSH, agent rules) are ignored. A non-domain cloud VM usually has its network in the Public profile.

**How:**

- Define the RDP / WinRM (5986) / SSH and agent rules in the same policy (GPO or local security policy import) before applying; check the profile with `Get-NetConnectionProfile`.

Recommendations: 9.3.7

### Firewall on, inbound blocked

<a id="win-firewall-inbound"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Block-by-default needs explicit allow rules for the management path and the platform endpoints.

**How:**

- Allow RDP/WinRM/SSH only from the admin/bastion ranges (or use SSM / Azure Run Command / IAP), and outbound to 169.254.169.254 (metadata); Azure also 168.63.129.16 (VM agent).
- Security groups / NSGs / VPC firewall rules remain the first layer.

Recommendations: 9.1.1, 9.1.2, 9.2.1, 9.2.2, 9.3.1, 9.3.2

### WinRM authentication and encryption

<a id="win-winrm-auth"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Basic authentication and unencrypted traffic are turned off.

**How:**

- Ansible: use an HTTPS listener (5986) with NTLM, Kerberos or certificate authentication (`ansible_winrm_transport: ntlm|kerberos|certificate`), not Basic over HTTP.

Recommendations: 18.7.67.1.1, 18.7.67.1.2, 18.7.67.1.3, 18.7.67.2.1, 18.7.67.2.2

### Automatic Updates schedule

<a id="win-updates"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** A daily Windows Update schedule competes with the cloud patch service and its maintenance windows and reboots.

**How:**

- Use one orchestrator: AWS Systems Manager Patch Manager, Azure Update Manager or GCP VM Manager OS patch management, and set Automatic Updates to match it (record the deviation).

Recommendations: 18.7.71.1, 18.7.71.2, 18.7.71.5, 18.7.71.6

### Account lockout including the Administrator

<a id="win-lockout"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** An internet-exposed RDP port lets anyone lock the only admin account.

**How:**

- Do not expose RDP to the internet (Bastion / Fleet Manager / IAP, security groups); keep a break-glass path (SSM Run Command, Azure Run Command, serial console SAC).

Recommendations: 1.2.2

### Hardware that cloud VMs do not have

<a id="win-no-hardware"></a>AWS: **N/A** · Azure: **N/A** · Google Cloud: **N/A**

**Why:** Cloud VMs do not sleep and have no camera, Bluetooth or removable drives.

**How:**

- Harmless to apply.

Recommendations: 2.3.4.1, 17.6.1, 18.1.1.1

## Recommendations that apply as written (216)

No cloud-specific handling is needed for these on AWS, Azure or Google Cloud.

<details><summary>Show the list</summary>

| ID | Title |
|---|---|
| 1.1.1 | Set 'Enforce password history' to '24 or more password(s)' |
| 1.1.2 | Set 'Maximum password age' to 60 or fewer days, but not 0 |
| 1.1.3 | Set 'Minimum password age' to '1 or more day(s)' |
| 1.1.4 | Set 'Minimum password length' to '14 or more character(s)' |
| 1.1.5 | Set 'Password must meet complexity requirements' to 'Enabled' |
| 1.1.6 | Set 'Store passwords using reversible encryption' to 'Disabled' |
| 1.2.1 | Set 'Account lockout duration' to '15 or more minute(s)' |
| 1.2.3 | Set 'Reset account lockout counter after' to '15 or more minute(s)' |
| 2.2.1 | Set 'Access Credential Manager as a trusted caller' to 'No One' |
| 2.2.2 | Set 'Access this computer from the network' |
| 2.2.3 | Set 'Act as part of the operating system' to 'No One' |
| 2.2.4 | Set 'Add workstations to domain' to 'Administrators' |
| 2.2.5 | Set 'Adjust memory quotas for a process' to 'Administrators, LOCAL SERVICE, NETWORK SERVICE' |
| 2.2.6 | Set 'Allow log on locally' to 'Administrators' |
| 2.2.7 | Configure 'Allow log on through Remote Desktop Services' |
| 2.2.8 | Set 'Back up files and directories' to 'Administrators' |
| 2.2.9 | Set 'Change the system time' to 'Administrators, LOCAL SERVICE' |
| 2.2.10 | Set 'Change the time zone' to 'Administrators, LOCAL SERVICE' |
| 2.2.11 | Set 'Create a pagefile' to 'Administrators' |
| 2.2.12 | Set 'Create a token object' to 'No One' |
| 2.2.13 | Set 'Create global objects' to 'Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE' |
| 2.2.14 | Set 'Create permanent shared objects' to 'No One' |
| 2.2.15 | Set 'Create symbolic links' to 'Administrators' |
| 2.2.16 | Set 'Debug programs' to 'Administrators' |
| 2.2.17 | Set 'Deny access to this computer from the network' |
| 2.2.18 | Set 'Deny log on as a batch job' to include 'Guests' |
| 2.2.19 | Set 'Deny log on as a service' to include 'Guests' |
| 2.2.20 | Set 'Deny log on locally' to include 'Guests' |
| 2.2.22 | Set 'Enable computer and user accounts to be trusted for delegation' |
| 2.2.23 | Set 'Force shutdown from a remote system' to 'Administrators' |
| 2.2.24 | Set 'Generate security audits' to 'LOCAL SERVICE, NETWORK SERVICE' |
| 2.2.25 | Set 'Impersonate a client after authentication' to 'Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE' |
| 2.2.26 | Set 'Increase scheduling priority' to 'Administrators' |
| 2.2.27 | Set 'Load and unload device drivers' to 'Administrators' |
| 2.2.28 | Set 'Lock pages in memory' to 'No One' |
| 2.2.29 | Set 'Manage auditing and security log' to 'Administrators' |
| 2.2.30 | Set 'Modify an object label' to 'No One' |
| 2.2.31 | Set 'Modify firmware environment values' to 'Administrators' |
| 2.2.32 | Set 'Perform volume maintenance tasks' to 'Administrators' |
| 2.2.33 | Set 'Profile single process' to 'Administrators' |
| 2.2.34 | Set 'Profile system performance' to 'Administrators, NT SERVICE\WdiServiceHost' |
| 2.2.35 | Set 'Replace a process level token' to 'LOCAL SERVICE, NETWORK SERVICE' |
| 2.2.36 | Set 'Restore files and directories' to 'Administrators' |
| 2.2.37 | Set 'Shut down the system' to 'Administrators' |
| 2.2.38 | Set 'Synchronize directory service data' to 'No One' |
| 2.2.39 | Set 'Take ownership of files or other objects' to 'Administrators' |
| 2.3.1.1 | Set 'Accounts: Block Microsoft accounts' to 'Users can't add or log on with Microsoft accounts' |
| 2.3.1.2 | Set 'Accounts: Guest account status' to 'Disabled' |
| 2.3.1.3 | Set 'Accounts: Limit local account use of blank passwords to console logon only' to 'Enabled' |
| 2.3.1.5 | Configure 'Accounts: Rename guest account' |
| 2.3.2.1 | Set 'Audit: Force audit policy subcategory settings (Windows Vista or later) to override audit policy category settings' to 'Enabled' |
| 2.3.2.2 | Set 'Audit: Shut down system immediately if unable to log security audits' to 'Disabled' |
| 2.3.4.2 | Set 'Devices: Prevent users from installing printer drivers' to 'Enabled' |
| 2.3.5.1 | Set 'Domain controller: Allow server operators to schedule tasks' to 'Disabled' |
| 2.3.5.2 | Set 'Domain controller: LDAP server signing requirements' to 'Require signing' |
| 2.3.5.3 | Set 'Domain controller: Refuse machine account password changes' to 'Disabled' |
| 2.3.6.1 | Set 'Domain member: Digitally encrypt or sign secure channel data (always)' to 'Enabled' |
| 2.3.6.2 | Set 'Domain member: Digitally encrypt secure channel data (when possible)' to 'Enabled' |
| 2.3.6.3 | Set 'Domain member: Digitally sign secure channel data (when possible)' to 'Enabled' |
| 2.3.6.4 | Set 'Domain member: Disable machine account password changes' to 'Disabled' |
| 2.3.6.5 | Set 'Domain member: Maximum machine account password age' to 30 or fewer days, but not 0 |
| 2.3.6.6 | Set 'Domain member: Require strong (Windows 2000 or later) session key' to 'Enabled' |
| 2.3.7.1 | Set 'Interactive logon: Do not display last user name' to 'Enabled' |
| 2.3.7.2 | Set 'Interactive logon: Do not require CTRL+ALT+DEL' to 'Disabled' |
| 2.3.7.3 | Set 'Interactive logon: Machine inactivity limit' to 900 or fewer second(s), but not 0 |
| 2.3.7.4 | Configure 'Interactive logon: Message text for users attempting to log on' |
| 2.3.7.5 | Configure 'Interactive logon: Message title for users attempting to log on' |
| 2.3.7.6 | Set 'Interactive logon: Number of previous logons to cache (in case domain controller is not available)' to '4 or fewer logon(s)' |
| 2.3.7.7 | Set 'Interactive logon: Prompt user to change password before expiration' to 'between 5 and 14 days' |
| 2.3.7.8 | Set 'Interactive logon: Smart card removal behavior' to 'Lock Workstation' |
| 2.3.8.1 | Set 'Microsoft network client: Digitally sign communications (always)' to 'Enabled' |
| 2.3.8.2 | Set 'Microsoft network client: Digitally sign communications (if server agrees)' to 'Enabled' |
| 2.3.8.3 | Set 'Microsoft network client: Send unencrypted password to third- party SMB servers' to 'Disabled' |
| 2.3.9.1 | Set 'Microsoft network server: Amount of idle time required before suspending session' to '15 or fewer minute(s)' |
| 2.3.9.2 | Set 'Microsoft network server: Digitally sign communications (always)' to 'Enabled' |
| 2.3.9.3 | Set 'Microsoft network server: Digitally sign communications (if client agrees)' to 'Enabled' |
| 2.3.9.4 | Set 'Microsoft network server: Disconnect clients when logon hours expire' to 'Enabled' |
| 2.3.9.5 | Set 'Microsoft network server: Server SPN target name validation level' to 'Accept if provided by client' |
| 2.3.10.1 | Set 'MSS: (AutoAdminLogon) Enable Automatic Logon (not recommended)' to 'Disabled' |
| 2.3.10.2 | Set 'MSS: (DisableIPSourceRouting IPv6) IP source routing protection level (protects against packet spoofing)' to 'Highest protection, source routing is completely disabled' |
| 2.3.10.3 | Set 'MSS: (DisableIPSourceRouting) IP source routing protection level (protects against packet spoofing)' to 'Highest protection, source routing is completely disabled' |
| 2.3.10.4 | Set 'MSS: (SafeDllSearchMode) Enable Safe DLL search mode (recommended)' to 'Enabled' |
| 2.3.10.5 | Set 'MSS: (ScreenSaverGracePeriod) The time in seconds before the screen saver grace period expires (0 recommended)' to '5 or fewer seconds' |
| 2.3.10.6 | Set 'MSS: (WarningLevel) Percentage threshold for the security event log at which the system will generate a warning' to '90% or less' |
| 2.3.11.1 | Set 'Network access: Allow anonymous SID/Name translation' to 'Disabled' |
| 2.3.11.2 | Set 'Network access: Do not allow anonymous enumeration of SAM accounts' to 'Enabled' |
| 2.3.11.3 | Set 'Network access: Do not allow anonymous enumeration of SAM accounts and shares' to 'Enabled' |
| 2.3.11.4 | Set 'Network access: Let Everyone permissions apply to anonymous users' to 'Disabled' |
| 2.3.11.5 | Configure 'Network Access: Named Pipes that can be accessed anonymously' |
| 2.3.11.6 | Set 'Network access: Remotely accessible registry paths' |
| 2.3.11.7 | Set 'Network access: Remotely accessible registry paths and sub- paths' |
| 2.3.11.8 | Set 'Network access: Restrict anonymous access to Named Pipes and Shares' to 'Enabled' |
| 2.3.11.9 | Set 'Network access: Shares that can be accessed anonymously' to 'None' |
| 2.3.11.10 | Set 'Network access: Sharing and security model for local accounts' to 'Classic - local users authenticate as themselves' |
| 2.3.12.1 | Set 'Network security: Allow Local System to use computer identity for NTLM' to 'Enabled' |
| 2.3.12.2 | Set 'Network security: Allow LocalSystem NULL session fallback' to 'Disabled' |
| 2.3.12.3 | Set 'Network Security: Allow PKU2U authentication requests to this computer to use online identities' to 'Disabled' |
| 2.3.12.4 | Set 'Network Security: Configure encryption types allowed for Kerberos' to 'RC4\AES128\AES256\Future types' |
| 2.3.12.5 | Set 'Network security: Do not store LAN Manager hash value on next password change' to 'Enabled' |
| 2.3.12.6 | Set 'Network security: Force logoff when logon hours expire' to 'Enabled' |
| 2.3.12.7 | Set 'Network security: LAN Manager authentication level' to 'Send NTLMv2 response only. Refuse LM & NTLM' |
| 2.3.12.8 | Set 'Network security: LDAP client signing requirements' to 'Negotiate signing' or higher |
| 2.3.12.9 | Set 'Network security: Minimum session security for NTLM SSP based (including secure RPC) clients' to 'Require NTLMv2 session security,Require 128-bit encryption' |
| 2.3.12.10 | Set 'Network security: Minimum session security for NTLM SSP based (including secure RPC) servers' to 'Require NTLMv2 session security,Require 128-bit encryption' |
| 2.3.13.1 | Set 'Recovery console: Allow automatic administrative logon' to 'Disabled' |
| 2.3.13.2 | Set 'Recovery console: Allow floppy copy and access to all drives and all folders' to 'Disabled' |
| 2.3.14.1 | Set 'Shutdown: Allow system to be shut down without having to log on' to 'Disabled' |
| 2.3.16.1 | Set 'System objects: Require case insensitivity for non-Windows subsystems' to 'Enabled' |
| 2.3.16.2 | Set 'System objects: Strengthen default permissions of internal system objects (e.g. Symbolic Links)' to 'Enabled' |
| 2.3.18.1 | Set 'User Account Control: Admin Approval Mode for the Built-in Administrator account' to 'Enabled' |
| 2.3.18.2 | Set 'User Account Control: Allow UIAccess applications to prompt for elevation without using the secure desktop' to 'Disabled' |
| 2.3.18.3 | Set 'User Account Control: Behavior of the elevation prompt for administrators in Admin Approval Mode' to 'Prompt for consent on the secure desktop' |
| 2.3.18.4 | Set 'User Account Control: Behavior of the elevation prompt for standard users' to 'Automatically deny elevation requests' |
| 2.3.18.5 | Set 'User Account Control: Detect application installations and prompt for elevation' to 'Enabled' |
| 2.3.18.6 | Set 'User Account Control: Only elevate UIAccess applications that are installed in secure locations' to 'Enabled' |
| 2.3.18.7 | Set 'User Account Control: Run all administrators in Admin Approval Mode' to 'Enabled' |
| 2.3.18.8 | Set 'User Account Control: Switch to the secure desktop when prompting for elevation' to 'Enabled' |
| 2.3.18.9 | Set 'User Account Control: Virtualize file and registry write failures to per-user locations' to 'Enabled' |
| 9.1.3 | Set 'Windows Firewall: Domain: Outbound connections' to 'Allow (default)' |
| 9.1.4 | Set 'Windows Firewall: Domain: Display a notification' to 'Yes (default)' |
| 9.1.5 | Set 'Windows Firewall: Domain: Allow unicast response' to 'No' |
| 9.1.6 | Set 'Windows Firewall: Domain: Apply local firewall rules' to 'Yes (default)' |
| 9.1.7 | Set 'Windows Firewall: Domain: Apply local connection security rules' to 'Yes (default)' |
| 9.1.8 | Set 'Windows Firewall: Domain: Logging: Name' to '%SYSTEMROOT%\System32\logfiles\firewall\domainfw.log' |
| 9.1.9 | Set 'Windows Firewall: Domain: Logging: Size limit (KB)' to '16,384 KB or greater ' |
| 9.1.10 | Set 'Windows Firewall: Domain: Logging: Log dropped packets' to 'Yes' |
| 9.1.11 | Set 'Windows Firewall: Domain: Logging: Log successful connections' to 'Yes' |
| 9.2.3 | Set 'Windows Firewall: Private: Outbound connections' to 'Allow (default)' |
| 9.2.4 | Set 'Windows Firewall: Private: Display a notification' to 'Yes (default)' |
| 9.2.5 | Set 'Windows Firewall: Private: Allow unicast response' to 'No' |
| 9.2.6 | Set 'Windows Firewall: Private: Apply local firewall rules' to 'Yes (default)' |
| 9.2.7 | Set 'Windows Firewall: Private: Apply local connection security rules' to 'Yes (default)' |
| 9.2.8 | Set 'Windows Firewall: Private: Logging: Name' to '%SYSTEMROOT%\System32\logfiles\firewall\privatefw.log' |
| 9.2.9 | Set 'Windows Firewall: Private: Logging: Size limit (KB)' to '16,384 KB or greater' |
| 9.2.10 | Set 'Windows Firewall: Private: Logging: Log dropped packets' to 'Yes' |
| 9.2.11 | Set 'Windows Firewall: Private: Logging: Log successful connections' to 'Yes' |
| 9.3.3 | Set 'Windows Firewall: Public: Outbound connections' to 'Allow (default)' |
| 9.3.4 | Set 'Windows Firewall: Public: Display a notification' to 'Yes' |
| 9.3.5 | Set 'Windows Firewall: Public: Allow unicast response' to 'No' |
| 9.3.6 | Set 'Windows Firewall: Public: Apply local firewall rules' to 'Yes (default)' |
| 9.3.8 | Set 'Windows Firewall: Public: Logging: Name' to '%SYSTEMROOT%\System32\logfiles\firewall\publicfw.log' |
| 9.3.9 | Set 'Windows Firewall: Public: Logging: Size limit (KB)' to '16,384 KB or greater' |
| 9.3.10 | Set 'Windows Firewall: Public: Logging: Log dropped packets' to 'Yes' |
| 9.3.11 | Set 'Windows Firewall: Public: Logging: Log successful connections' to 'Yes' |
| 17.1.1 | Set 'Audit Credential Validation' to 'Success and Failure' |
| 17.2.1 | Set 'Audit Computer Account Management' to 'Success and Failure' |
| 17.2.2 | Set 'Audit Distribution Group Management' to 'Success and Failure' |
| 17.2.3 | Set 'Audit Other Account Management Events' to 'Success and Failure' |
| 17.2.4 | Set 'Audit Security Group Management' to 'Success and Failure' |
| 17.2.5 | Set 'Audit User Account Management' to 'Success and Failure' |
| 17.3.1 | Set 'Audit Process Creation' to 'Success' |
| 17.4.1 | Set 'Audit Directory Service Access' to 'Success and Failure' |
| 17.4.2 | Set 'Audit Directory Service Changes' to 'Success and Failure' |
| 17.5.1 | Set 'Audit Account Lockout' to 'Success' |
| 17.5.2 | Set 'Audit Logoff' to 'Success' |
| 17.5.3 | Set 'Audit Logon' to 'Success and Failure' |
| 17.5.4 | Set 'Audit Other Logon/Logoff Events' to 'Success and Failure' |
| 17.5.5 | Set 'Audit Special Logon' to 'Success' |
| 17.7.1 | Set 'Audit Audit Policy Change' to 'Success and Failure' |
| 17.7.2 | Set 'Audit Authentication Policy Change' to 'Success' |
| 17.8.1 | Set 'Audit Sensitive Privilege Use' to 'Success and Failure' |
| 17.9.1 | Set 'Audit IPsec Driver' to 'Success and Failure' |
| 17.9.2 | Set 'Audit Other System Events' to 'Success and Failure' |
| 17.9.3 | Set 'Audit Security State Change' to 'Success and Failure' |
| 17.9.4 | Set 'Audit Security System Extension' to 'Success and Failure' |
| 17.9.5 | Set 'Audit System Integrity' to 'Success and Failure' |
| 18.1.1.2 | Set 'Prevent enabling lock screen slide show' to 'Enabled' |
| 18.4.1 | Set 'Apply UAC restrictions to local accounts on network logons' to 'Enabled' |
| 18.4.2 | Set 'WDigest Authentication' to 'Disabled' |
| 18.6.10.1 | Set 'Boot-Start Driver Initialization Policy' to 'Enabled:Good, unknown and bad but critical' |
| 18.6.17.2 | Set 'Configure registry policy processing: Do not apply during periodic background processing' to 'False' |
| 18.6.17.3 | Set 'Configure registry policy processing: Process even if the Group Policy objects have not changed' to 'True' |
| 18.6.18.1.1 | Set 'Turn off downloading of print drivers over HTTP' to 'Enabled' |
| 18.6.18.1.2 | Set 'Turn off Internet download for Web publishing and online ordering wizards' to 'Enabled' |
| 18.6.18.1.3 | Set 'Turn off printing over HTTP' to 'Enabled' |
| 18.6.18.1.4 | Set 'Turn off Search Companion content file updates' to 'Enabled' |
| 18.6.18.1.5 | Set 'Turn off the "Publish to Web" task for files and folders' to 'Enabled' |
| 18.6.18.1.6 | Set 'Turn off the Windows Messenger Customer Experience Improvement Program' to 'Enabled' |
| 18.6.23.1 | Set 'Do not display network selection UI' to 'Enabled' |
| 18.6.28.1 | Set 'Configure Offer Remote Assistance' to 'Disabled' |
| 18.6.28.2 | Set 'Configure Solicited Remote Assistance' to 'Disabled' |
| 18.6.29.1 | Set 'Enable RPC Endpoint Mapper Client Authentication' to 'Enabled' |
| 18.7.5.1 | Set 'Allow Microsoft accounts to be optional' to 'Enabled' |
| 18.7.7.1 | Set 'Turn off Autoplay' to 'Enabled:All drives' |
| 18.7.17.1 | Ensure EMET is installed |
| 18.7.17.2 | Set 'Default Protections for Internet Explorer' to 'Enabled' |
| 18.7.17.3 | Set 'Default Protections for Popular Software' to 'Enabled' |
| 18.7.17.4 | Set 'Default Protections for Recommended Software' to 'Enabled' |
| 18.7.17.5 | Set 'System ASLR' to 'Enabled:Application Opt-In' |
| 18.7.17.6 | Set 'System DEP' to 'Enabled:Application Opt-Out' |
| 18.7.17.7 | Set 'System SEHOP' to 'Enabled:Application Opt-Out' |
| 18.7.19.1.1 | Set 'Application: Control Event Log behavior when the log file reaches its maximum size' to 'Disabled' |
| 18.7.19.1.2 | Set 'Application: Maximum Log Size (KB)' to 'Enabled:32,768 or greater' |
| 18.7.19.2.1 | Set 'Security: Control Event Log behavior when the log file reaches its maximum size' to 'Disabled' |
| 18.7.19.2.2 | Set 'Security: Maximum Log Size (KB)' to 'Enabled:196,608 or greater' |
| 18.7.19.3.1 | Set 'Setup: Control Event Log behavior when the log file reaches its maximum size' to 'Disabled' |
| 18.7.19.3.2 | Set 'Setup: Maximum Log Size (KB)' to 'Enabled:32,768 or greater' |
| 18.7.19.4.1 | Set 'System: Control Event Log behavior when the log file reaches its maximum size' to 'Disabled' |
| 18.7.19.4.2 | Set 'System: Maximum Log Size (KB)' to 'Enabled:32,768 or greater' |
| 18.7.39.2.2 | Set 'Do not allow passwords to be saved' to 'Enabled' |
| 18.7.39.3.3.1 | Set 'Do not allow drive redirection' to 'Enabled' |
| 18.7.39.3.9.1 | Set 'Always prompt for password upon connection' to 'Enabled' |
| 18.7.39.3.9.2 | Set 'Set client connection encryption level: Encryption Level' to 'Enabled: High Level' |
| 18.7.41.2 | Set 'Allow indexing of encrypted files' to 'Disabled' |
| 18.7.56.1 | Set 'Always install with elevated privileges' to 'Disabled' |
| 18.7.57.1 | Set 'Sign-in last interactive user automatically after a system- initiated restart' to 'Disabled' |
| 18.7.67.2.3 | Set 'Disallow WinRM from storing RunAs credentials' to 'Enabled' |
| 18.7.71.3 | Set 'Do not adjust default option to 'Install Updates and Shut Down' in Shut Down Windows dialog box' to 'Disabled' |
| 18.7.71.4 | Set 'Do not display 'Install Updates and Shut Down' option in Shut Down Windows dialog box' to 'Disabled' |
| 19.1.3.1 | Set 'Enable screen saver' to 'Enabled' |
| 19.1.3.2 | Set 'Force specific screen saver: Screen saver executable name' to 'Enabled:scrnsave.scr' |
| 19.1.3.3 | Set 'Password protect the screen saver' to 'Enabled' |
| 19.1.3.4 | Set 'Screen saver timeout' to 'Enabled:900 seconds or fewer ', but not 0 |
| 19.7.4.1 | Set 'Do not preserve zone information in file attachments' to 'Disabled' |
| 19.7.4.2 | Set 'Notify antivirus programs when opening attachments' to 'Enabled' |
| 19.7.35.1 | Set 'Always install with elevated privileges' to 'Disabled' |

</details>
