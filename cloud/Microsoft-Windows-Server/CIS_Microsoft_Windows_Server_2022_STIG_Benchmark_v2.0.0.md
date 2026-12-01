# Cloud deployment notes: CIS Microsoft Windows Server 2022 STIG Benchmark v2.0.0

How to apply this benchmark on **AWS, Azure and Google Cloud** VMs: which recommendations apply as written, which need cloud-specific settings, and which conflict with a cloud feature. Read [the cloud guide](../README.md) first for the statuses, the hardening workflow and the platform reference.

Source: [`extracted/Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2022_STIG_Benchmark_v2.0.0`](../../extracted/Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2022_STIG_Benchmark_v2.0.0/README.md) · 540 recommendations · machine-readable: [`CIS_Microsoft_Windows_Server_2022_STIG_Benchmark_v2.0.0.json`](CIS_Microsoft_Windows_Server_2022_STIG_Benchmark_v2.0.0.json)

| Status | AWS | Azure | Google Cloud |
|---|---|---|---|
| **Conditional**: apply unless the workload condition is true | 17 | 17 | 17 |
| **Image/launch**: do at image build / instance launch | 8 | 8 | 8 |
| **Adjust**: apply with cloud-specific settings | 24 | 24 | 23 |
| **N/A**: the hardware/component does not exist on cloud VMs; harmless to apply | 9 | 9 | 9 |
| **Apply**: apply as written | 482 | 482 | 483 |

## Workload conditions

`Conditional` recommendations depend on what the server does. Set these variables per host group in the Ansible inventory:

| Condition | Ansible variable |
|---|---|
| Managed with Ansible over WinRM | `ansible_connection: winrm` |
| Uses IPv6 (dual-stack or IPv6-only subnet) | `cis_ipv6_enabled: true` |
| Windows VM is not joined to an AD domain (workgroup / stand-alone) | `cis_domain_joined: false` |
| Stores network credentials (cmdkey for Azure Files, scheduled tasks) | `cis_stored_network_credentials: true` |

## Recommendations that need attention on cloud

| ID | Title | AWS | Azure | GCP | Rule |
|---|---|---|---|---|---|
| 1.2.2 | Ensure 'Account lockout threshold' is set to '5 or fewer invalid logon attempt(s), but not 0' | Adjust | Adjust | Adjust | [Account lockout including the Administrator](#win-lockout) |
| 1.2.3 | Ensure 'Account lockout threshold' is set to '3 or fewer invalid logon attempt(s), but not 0' (STIG only) | Adjust | Adjust | Adjust | [Account lockout including the Administrator](#win-lockout) |
| 1.2.4 | Ensure 'Allow Administrator account lockout' is set to 'Enabled' (MS only) | Adjust | Adjust | Adjust | [Account lockout including the Administrator](#win-lockout) |
| 2.2.24 | Ensure 'Deny access to this computer from the network' to include 'Guests, Local account and member of Administrators group' (MS only) | Conditional | Conditional | Conditional | [Deny network / RDP logon to local accounts](#win-deny-local-accounts) |
| 2.2.25 | Ensure 'Deny access to this computer from the network' to include 'Guests, Enterprise Admins Group, Domains Admins Group, Local account, and member of Administrators group' (STIG MS only) | Conditional | Conditional | Conditional | [Deny network / RDP logon to local accounts](#win-deny-local-accounts) |
| 2.2.35 | Ensure 'Deny log on through Remote Desktop Services' is set to 'Guests, Local account' (MS only) | Conditional | Conditional | Conditional | [Deny network / RDP logon to local accounts](#win-deny-local-accounts) |
| 2.2.36 | Ensure 'Deny log on through Remote Desktop Services' is set to 'Guests, Local account, Enterprise Admins Group, and Domain Admins Group' (STIG MS only) | Conditional | Conditional | Conditional | [Deny network / RDP logon to local accounts](#win-deny-local-accounts) |
| 2.3.1.5 | Configure 'Accounts: Rename administrator account' | Adjust | Adjust | Apply | [Rename the Administrator account](#win-admin-rename) |
| 2.3.10.6 | Ensure 'Network access: Do not allow storage of passwords and credentials for network authentication' is set to 'Enabled' | Conditional | Conditional | Conditional | [No stored network credentials](#win-stored-creds) |
| 9.1.1 | Ensure 'Windows Firewall: Domain: Firewall state' is set to 'On (recommended)' | Adjust | Adjust | Adjust | [Firewall on, inbound blocked](#win-firewall-inbound) |
| 9.1.2 | Ensure 'Windows Firewall: Domain: Inbound connections' is set to 'Block (default)' | Adjust | Adjust | Adjust | [Firewall on, inbound blocked](#win-firewall-inbound) |
| 9.2.1 | Ensure 'Windows Firewall: Private: Firewall state' is set to 'On (recommended)' | Adjust | Adjust | Adjust | [Firewall on, inbound blocked](#win-firewall-inbound) |
| 9.2.2 | Ensure 'Windows Firewall: Private: Inbound connections' is set to 'Block (default)' | Adjust | Adjust | Adjust | [Firewall on, inbound blocked](#win-firewall-inbound) |
| 9.3.1 | Ensure 'Windows Firewall: Public: Firewall state' is set to 'On (recommended)' | Adjust | Adjust | Adjust | [Firewall on, inbound blocked](#win-firewall-inbound) |
| 9.3.2 | Ensure 'Windows Firewall: Public: Inbound connections' is set to 'Block (default)' | Adjust | Adjust | Adjust | [Firewall on, inbound blocked](#win-firewall-inbound) |
| 9.3.4 | Ensure 'Windows Firewall: Public: Settings: Apply local firewall rules' is set to 'No' | Adjust | Adjust | Adjust | [Firewall: ignore locally created rules](#win-firewall-local-rules) |
| 9.3.5 | Ensure 'Windows Firewall: Public: Settings: Apply local connection security rules' is set to 'No' | Adjust | Adjust | Adjust | [Firewall: ignore locally created rules](#win-firewall-local-rules) |
| 17.6.4 | Ensure 'Audit Removable Storage' is set to 'Success and Failure' | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#win-no-hardware) |
| 18.1.1.1 | Ensure 'Prevent enabling lock screen camera' is set to 'Enabled' | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#win-no-hardware) |
| 18.6.19.2.1 | Disable IPv6 (Ensure TCPIP6 Parameter 'DisabledComponents' is set to '0xff (255)') | Conditional | Conditional | Conditional | [Disable IPv6 (DisabledComponents 0xff)](#win-ipv6-disable) |
| 18.9.5.1 | Ensure 'Turn On Virtualization Based Security' is set to 'Enabled' | Image/launch | Image/launch | Image/launch | [Virtualization-based security, Credential Guard, TPM](#win-vbs) |
| 18.9.5.2 | Ensure 'Turn On Virtualization Based Security: Select Platform Security Level' is set to 'Secure Boot' or higher | Image/launch | Image/launch | Image/launch | [Virtualization-based security, Credential Guard, TPM](#win-vbs) |
| 18.9.5.3 | Ensure 'Turn On Virtualization Based Security: Virtualization Based Protection of Code Integrity' is set to 'Enabled with UEFI lock' | Image/launch | Image/launch | Image/launch | [Virtualization-based security, Credential Guard, TPM](#win-vbs) |
| 18.9.5.4 | Ensure 'Turn On Virtualization Based Security: Require UEFI Memory Attributes Table' is set to 'True (checked)' | Image/launch | Image/launch | Image/launch | [Virtualization-based security, Credential Guard, TPM](#win-vbs) |
| 18.9.5.5 | Ensure 'Turn On Virtualization Based Security: Credential Guard Configuration' is set to 'Enabled with UEFI lock' (MS Only) | Image/launch | Image/launch | Image/launch | [Virtualization-based security, Credential Guard, TPM](#win-vbs) |
| 18.9.5.6 | Ensure 'Turn On Virtualization Based Security: Credential Guard Configuration' is set to 'Disabled' (DC Only) | Image/launch | Image/launch | Image/launch | [Virtualization-based security, Credential Guard, TPM](#win-vbs) |
| 18.9.5.7 | Ensure 'Turn On Virtualization Based Security: Secure Launch Configuration' is set to 'Enabled' | Image/launch | Image/launch | Image/launch | [Virtualization-based security, Credential Guard, TPM](#win-vbs) |
| 18.9.7.2 | Ensure 'Prevent device metadata retrieval from the Internet' is set to 'Enabled' | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#win-no-hardware) |
| 18.9.25.1 | Ensure 'Configure password backup directory' is set to 'Enabled: Active Directory' or 'Enabled: Azure Active Directory' | Conditional | Conditional | Conditional | [LAPS](#win-laps) |
| 18.9.25.2 | Ensure 'Do not allow password expiration time longer than required by policy' is set to 'Enabled' | Conditional | Conditional | Conditional | [LAPS](#win-laps) |
| 18.9.25.3 | Ensure 'Enable password encryption' is set to 'Enabled' | Conditional | Conditional | Conditional | [LAPS](#win-laps) |
| 18.9.25.4 | Ensure 'Password Settings: Password Complexity' is set to 'Enabled: Large letters + small letters + numbers + special characters' | Conditional | Conditional | Conditional | [LAPS](#win-laps) |
| 18.9.25.5 | Ensure 'Password Settings: Password Length' is set to 'Enabled: 15 or more' | Conditional | Conditional | Conditional | [LAPS](#win-laps) |
| 18.9.25.6 | Ensure 'Password Settings: Password Age (Days)' is set to 'Enabled: 30 or fewer' | Conditional | Conditional | Conditional | [LAPS](#win-laps) |
| 18.9.25.7 | Ensure 'Password Settings: Password Age (Days)' is set to 'Enabled: 60 or fewer' (STIG only) | Conditional | Conditional | Conditional | [LAPS](#win-laps) |
| 18.9.25.8 | Ensure 'Post-authentication actions: Grace period (hours)' is set to 'Enabled: 8 or fewer hours, but not 0' | Conditional | Conditional | Conditional | [LAPS](#win-laps) |
| 18.9.25.9 | Ensure 'Post-authentication actions: Actions' is set to 'Enabled: Reset the password and logoff the managed account' or higher | Conditional | Conditional | Conditional | [LAPS](#win-laps) |
| 18.9.33.6.1 | Ensure 'Allow network connectivity during connected- standby (on battery)' is set to 'Disabled' | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#win-no-hardware) |
| 18.9.33.6.2 | Ensure 'Allow network connectivity during connected- standby (plugged in)' is set to 'Disabled' | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#win-no-hardware) |
| 18.9.33.6.3 | Ensure 'Require a password when a computer wakes (on battery)' is set to 'Enabled' | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#win-no-hardware) |
| 18.9.33.6.4 | Ensure 'Require a password when a computer wakes (plugged in)' is set to 'Enabled' | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#win-no-hardware) |
| 18.9.51.1.1 | Ensure 'Configure Windows NTP Client' is set to 'Enabled: NT5DS' (STIG only) | Adjust | Adjust | Adjust | [Windows time source](#win-time) |
| 18.9.51.1.2 | Ensure 'Enable Windows NTP Client' is set to 'Enabled' | Adjust | Adjust | Adjust | [Windows time source](#win-time) |
| 18.10.10.1 | Ensure 'Allow Use of Camera' is set to 'Disabled' | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#win-no-hardware) |
| 18.10.42.13.2 | Ensure 'Scan removable drives' is set to 'Enabled' | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#win-no-hardware) |
| 18.10.86.1 | Ensure 'Turn on PowerShell Script Block Logging' is set to 'Enabled' | Adjust | Adjust | Adjust | [PowerShell transcription and script block logging](#win-ps-logging) |
| 18.10.86.2 | Ensure 'Turn on PowerShell Transcription' is set to 'Enabled' | Adjust | Adjust | Adjust | [PowerShell transcription and script block logging](#win-ps-logging) |
| 18.10.88.1.1 | Ensure 'Allow Basic authentication' is set to 'Disabled' | Adjust | Adjust | Adjust | [WinRM authentication and encryption](#win-winrm-auth) |
| 18.10.88.1.2 | Ensure 'Allow unencrypted traffic' is set to 'Disabled' | Adjust | Adjust | Adjust | [WinRM authentication and encryption](#win-winrm-auth) |
| 18.10.88.1.3 | Ensure 'Disallow Digest authentication' is set to 'Enabled' | Adjust | Adjust | Adjust | [WinRM authentication and encryption](#win-winrm-auth) |
| 18.10.88.2.1 | Ensure 'Allow Basic authentication' is set to 'Disabled' | Adjust | Adjust | Adjust | [WinRM authentication and encryption](#win-winrm-auth) |
| 18.10.88.2.2 | Ensure 'Allow remote server management through WinRM' is set to 'Disabled' | Conditional | Conditional | Conditional | [WinRM service management and remote shell disabled](#win-winrm-off) |
| 18.10.88.2.3 | Ensure 'Allow unencrypted traffic' is set to 'Disabled' | Adjust | Adjust | Adjust | [WinRM authentication and encryption](#win-winrm-auth) |
| 18.10.89.1 | Ensure 'Allow Remote Shell Access' is set to 'Disabled' | Conditional | Conditional | Conditional | [WinRM service management and remote shell disabled](#win-winrm-off) |
| 18.10.92.1.1 | Ensure 'No auto-restart with logged on users for scheduled automatic updates installations' is set to 'Disabled' | Adjust | Adjust | Adjust | [Automatic Updates schedule](#win-updates) |
| 18.10.92.2.1 | Ensure 'Configure Automatic Updates' is set to 'Enabled' | Adjust | Adjust | Adjust | [Automatic Updates schedule](#win-updates) |
| 18.10.92.2.2 | Ensure 'Configure Automatic Updates: Scheduled install day' is set to '0 - Every day' | Adjust | Adjust | Adjust | [Automatic Updates schedule](#win-updates) |
| 20.25 | Ensure 'Domain-joined systems have a Trusted Platform Module (TPM) enabled and ready for use' (STIG only) | Image/launch | Image/launch | Image/launch | [Virtualization-based security, Credential Guard, TPM](#win-vbs) |

## What to do, by rule

### Deny network / RDP logon to local accounts

<a id="win-deny-local-accounts"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Windows VM is not joined to an AD domain (workgroup / stand-alone) (`cis_domain_joined: false`)

**Why:** On a workgroup VM every administrator is a local account, so this blocks RDP and network logons (WinRM, SMB admin shares). CIS's own caution: a standalone or cloud-hosted (Azure) system configured this way cannot be administered remotely.

**How:**

- Non-domain-joined VMs: use the CIS Stand-alone benchmark for these settings (it has no 'Local account' entry), or leave 'Local account' out and record the exception.
- Domain-joined VMs (AWS Managed Microsoft AD, Microsoft Entra Domain Services, Managed Microsoft AD on GCP): apply as written.

Recommendations: 2.2.24, 2.2.25, 2.2.35, 2.2.36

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

Recommendations: 2.3.1.5

### Firewall: ignore locally created rules

<a id="win-firewall-local-rules"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** With 'Apply local firewall rules = No' only rules delivered by policy count; rules created on the VM (RDP, the WinRM listener for Ansible, OpenSSH, agent rules) are ignored. A non-domain cloud VM usually has its network in the Public profile.

**How:**

- Define the RDP / WinRM (5986) / SSH and agent rules in the same policy (GPO or local security policy import) before applying; check the profile with `Get-NetConnectionProfile`.

Recommendations: 9.3.4, 9.3.5

### Firewall on, inbound blocked

<a id="win-firewall-inbound"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Block-by-default needs explicit allow rules for the management path and the platform endpoints.

**How:**

- Allow RDP/WinRM/SSH only from the admin/bastion ranges (or use SSM / Azure Run Command / IAP), and outbound to 169.254.169.254 (metadata); Azure also 168.63.129.16 (VM agent).
- Security groups / NSGs / VPC firewall rules remain the first layer.

Recommendations: 9.1.1, 9.1.2, 9.2.1, 9.2.2, 9.3.1, 9.3.2

### WinRM service management and remote shell disabled

<a id="win-winrm-off"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Managed with Ansible over WinRM (`ansible_connection: winrm`)

**Why:** Ansible's WinRM connection uses the WinRM service and the remote shell (WinRS); both settings stop it.

**How:**

- Manage these VMs with Ansible over OpenSSH, or through AWS SSM / Azure Run Command, then apply as written; otherwise record the exception for the Ansible management hosts only.

Recommendations: 18.10.88.2.2, 18.10.89.1

### WinRM authentication and encryption

<a id="win-winrm-auth"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Basic authentication and unencrypted traffic are turned off.

**How:**

- Ansible: use an HTTPS listener (5986) with NTLM, Kerberos or certificate authentication (`ansible_winrm_transport: ntlm|kerberos|certificate`), not Basic over HTTP.

Recommendations: 18.10.88.1.1, 18.10.88.1.2, 18.10.88.1.3, 18.10.88.2.1, 18.10.88.2.3

### Virtualization-based security, Credential Guard, TPM

<a id="win-vbs"></a>AWS: **Image/launch** · Azure: **Image/launch** · Google Cloud: **Image/launch**

**Why:** VBS needs UEFI, Secure Boot and a virtual TPM. The CIS text notes Credential Guard and Device Guard were not supported on Azure IaaS VMs when it was written.

**How:**

- Choose VM types that provide them: AWS UEFI Secure Boot + NitroTPM instances, Azure Trusted Launch (Gen2) VMs, GCP Shielded VMs; enable them when the instance is created.
- Where the platform cannot provide them, record the controls (NG profile) as not achievable.

Recommendations: 18.9.5.1, 18.9.5.2, 18.9.5.3, 18.9.5.4, 18.9.5.5, 18.9.5.6, 18.9.5.7, 20.25

CIS's own cloud notes in these recommendations:

> **18.9.5.1:** **Note #2:** Credential Guard and Device Guard are not currently supported when using Azure IaaS VMs.
> **18.9.5.2:** **Note #2:** Credential Guard and Device Guard are not currently supported when using Azure IaaS VMs.
> **18.9.5.3:** **Note #2:** Credential Guard and Device Guard are not currently supported when using Azure IaaS VMs.
> **18.9.5.4:** **Note #2:** Credential Guard and Device Guard are not currently supported when using Azure IaaS VMs.
> **18.9.5.5:** **Note #2:** Credential Guard and Device Guard are not currently supported when using Azure IaaS VMs.
> **18.9.5.6:** **Note #2:** Credential Guard and Device Guard are not currently supported when using Azure IaaS VMs.
> **18.9.5.7:** **Note #2:** Credential Guard and Device Guard are not currently supported when using Azure IaaS VMs.

### Disable IPv6 (DisabledComponents 0xff)

<a id="win-ipv6-disable"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Uses IPv6 (dual-stack or IPv6-only subnet) (`cis_ipv6_enabled: true`)

**Why:** Dual-stack and IPv6-only subnets and the IPv6 metadata endpoint need IPv6.

**How:**

- Apply only on IPv4-only VMs.

Recommendations: 18.6.19.2.1

### Windows time source

<a id="win-time"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Each cloud provides the time source.

**How:**

- AWS: 169.254.169.123 (EC2Launch sets it). Azure: the Hyper-V time provider (VMICTimeProvider) plus time.windows.com. GCP: metadata.google.internal. Domain members: NT5DS (domain hierarchy) as CIS says.

Recommendations: 18.9.51.1.1, 18.9.51.1.2

### Automatic Updates schedule

<a id="win-updates"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** A daily Windows Update schedule competes with the cloud patch service and its maintenance windows and reboots.

**How:**

- Use one orchestrator: AWS Systems Manager Patch Manager, Azure Update Manager or GCP VM Manager OS patch management, and set Automatic Updates to match it (record the deviation).

Recommendations: 18.10.92.1.1, 18.10.92.2.1, 18.10.92.2.2

### LAPS

<a id="win-laps"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Windows VM is not joined to an AD domain (workgroup / stand-alone) (`cis_domain_joined: false`)

**Why:** CIS notes that Windows LAPS does not support standalone computers: they must be joined to AD or Microsoft Entra ID.

**How:**

- Domain/Entra-joined VMs: apply. Workgroup VMs: rotate the local admin password with the cloud (EC2Launch + Secrets Manager rotation, Azure Key Vault, GCP Secret Manager) and record it as the compensating control.

Recommendations: 18.9.25.1, 18.9.25.2, 18.9.25.3, 18.9.25.4, 18.9.25.5, 18.9.25.6, 18.9.25.7, 18.9.25.8, 18.9.25.9

CIS's own cloud notes in these recommendations:

> **18.9.25.1:** The recommended state for this setting is: `Enabled: Active Directory` or `Enabled:` `Azure Active Directory`.
> **18.9.25.1:** **Note #2:** Windows LAPS does not support standalone computers - they must be joined to an Active Directory domain or Entra ID (formerly Azure Active Directory).
> **18.9.25.1:** To establish the recommended configuration via GP, set the following UI path to `Enabled: Active Directory` or `Enabled: Azure Active Directory`:
> **18.9.25.2:** **Note #2:** Windows LAPS does not support standalone computers - they must be joined to an Active Directory domain or Entra ID (formerly Azure Active Directory).
> **18.9.25.3:** **Note #2:** Windows LAPS does not support standalone computers - they must be joined to an Active Directory domain or Entra ID (formerly Azure Active Directory).
> **18.9.25.3:** **Note #4:** This setting has no relevance (but is harmless) when storing Windows LAPS passwords to Entra ID (formerly Azure Active Directory) as it automatically encrypts all Windows LAPS passwords.
> **18.9.25.4:** **Note #2:** Windows LAPS does not support standalone computers - they must be joined to an Active Directory domain or Entra ID (formerly Azure Active Directory).
> **18.9.25.5:** **Note #2:** Windows LAPS does not support standalone computers - they must be joined to an Active Directory domain or Entra ID (formerly Azure Active Directory).

### No stored network credentials

<a id="win-stored-creds"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Stores network credentials (cmdkey for Azure Files, scheduled tasks) (`cis_stored_network_credentials: true`)

**Why:** Persistent Azure Files mounts store the storage key with cmdkey, and scheduled tasks may store credentials; this setting blocks both.

**How:**

- Use identity-based access (AD/Entra Kerberos for Azure Files, gMSA for tasks) and apply as written; otherwise record the exception.

Recommendations: 2.3.10.6

### Account lockout including the Administrator

<a id="win-lockout"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** An internet-exposed RDP port lets anyone lock the only admin account.

**How:**

- Do not expose RDP to the internet (Bastion / Fleet Manager / IAP, security groups); keep a break-glass path (SSM Run Command, Azure Run Command, serial console SAC).

Recommendations: 1.2.2, 1.2.3, 1.2.4

### PowerShell transcription and script block logging

<a id="win-ps-logging"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud agents run PowerShell (EC2Launch user data, SSM Run Command, Azure Run Command and extensions); their scripts and any secrets in them end up in the logs.

**How:**

- Write transcripts to a protected folder, forward them to the log service, and keep secrets out of user data and Run Command parameters.

Recommendations: 18.10.86.1, 18.10.86.2

### Hardware that cloud VMs do not have

<a id="win-no-hardware"></a>AWS: **N/A** · Azure: **N/A** · Google Cloud: **N/A**

**Why:** Cloud VMs do not sleep and have no camera, Bluetooth or removable drives.

**How:**

- Harmless to apply.

Recommendations: 17.6.4, 18.1.1.1, 18.9.7.2, 18.9.33.6.1, 18.9.33.6.2, 18.9.33.6.3, 18.9.33.6.4, 18.10.10.1, 18.10.42.13.2

## Other cloud notes in this benchmark

These recommendations apply as written; their CIS text mentions a cloud platform:

> **2.3.10.13:** **Note #3:** If your organization is using Microsoft Defender for Identity (formerly Azure Advanced Threat Protection (Azure ATP)), the (organization-named) Defender for Identity Directory Service Account (DSA), will also need to be granted the same `Remote` `Access: Allow` permission.

> **2.3.11.4:** **Note #4:** If your organization uses Azure Files, please note that Microsoft did not introduce AES 256 Kerberos encryption support for it until AD DS authentication module v0.2.2.
> **2.3.11.4:** Azure Files on-premises AD DS Authentication support for AES 256 Kerberos encryption \| Microsoft Docs

## Recommendations that apply as written (482)

No cloud-specific handling is needed for these on AWS, Azure or Google Cloud.

<details><summary>Show the list</summary>

| ID | Title |
|---|---|
| 1.1.1 | Ensure 'Enforce password history' is set to '24 or more password(s)' |
| 1.1.2 | Ensure 'Maximum password age' is set to '365 or fewer days, but not 0' |
| 1.1.3 | Ensure 'Maximum password age' is set to '60 or fewer days, but not 0' (STIG only) |
| 1.1.4 | Ensure 'Minimum password age' is set to '1 or more day(s)' |
| 1.1.5 | Ensure 'Minimum password length' is set to '14 or more character(s)' |
| 1.1.6 | Ensure 'Password must meet complexity requirements' is set to 'Enabled' |
| 1.1.7 | Ensure 'Relax minimum password length limits' is set to 'Enabled' |
| 1.1.8 | Ensure 'Store passwords using reversible encryption' is set to 'Disabled' |
| 1.2.1 | Ensure 'Account lockout duration' is set to '15 or more minute(s)' |
| 1.2.5 | Ensure 'Reset account lockout counter after' is set to '15 or more minute(s)' |
| 1.3.1 | Ensure 'Enforce user logon restrictions' is set to 'Enabled' (STIG DC only) |
| 1.3.2 | Ensure 'Maximum lifetime for service ticket' is set to '600 or fewer minutes, but not 0' (STIG DC only) |
| 1.3.3 | Ensure 'Maximum lifetime for user ticket' is set to '10 or fewer hours, but not 0' (STIG DC only) |
| 1.3.4 | Ensure 'Maximum lifetime for user ticket renewal' is set to '7 or fewer days' (STIG DC only) |
| 1.3.5 | Ensure 'Maximum tolerance for computer clock synchronization' is set to '5 or fewer minutes' (STIG DC only) |
| 2.2.1 | Ensure 'Access Credential Manager as a trusted caller' is set to 'No One' |
| 2.2.2 | Ensure 'Access this computer from the network' is set to 'Administrators, Authenticated Users, ENTERPRISE DOMAIN CONTROLLERS' (DC only) |
| 2.2.3 | Ensure 'Access this computer from the network' is set to 'Administrators, Authenticated Users' (MS only) |
| 2.2.4 | Ensure 'Act as part of the operating system' is set to 'No One' |
| 2.2.5 | Ensure 'Add workstations to domain' is set to 'Administrators' (DC only) |
| 2.2.6 | Ensure 'Adjust memory quotas for a process' is set to 'Administrators, LOCAL SERVICE, NETWORK SERVICE' |
| 2.2.7 | Ensure 'Allow log on locally' is set to 'Administrators, ENTERPRISE DOMAIN CONTROLLERS' (DC only) |
| 2.2.8 | Ensure 'Allow log on locally' is set to 'Administrators' (MS only) |
| 2.2.9 | Ensure 'Allow log on locally' is set to 'Administrators' (STIG only) |
| 2.2.10 | Ensure 'Allow log on through Remote Desktop Services' is set to 'Administrators' (DC only) |
| 2.2.11 | Ensure 'Allow log on through Remote Desktop Services' is set to 'Administrators, Remote Desktop Users' (MS only) |
| 2.2.12 | Ensure 'Back up files and directories' is set to 'Administrators' |
| 2.2.13 | Ensure 'Change the system time' is set to 'Administrators, LOCAL SERVICE' |
| 2.2.14 | Ensure 'Change the time zone' is set to 'Administrators, LOCAL SERVICE' |
| 2.2.15 | Ensure 'Create a pagefile' is set to 'Administrators' |
| 2.2.16 | Ensure 'Create a token object' is set to 'No One' |
| 2.2.17 | Ensure 'Create global objects' is set to 'Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE' |
| 2.2.18 | Ensure 'Create permanent shared objects' is set to 'No One' |
| 2.2.19 | Ensure 'Create symbolic links' is set to 'Administrators' (DC only) |
| 2.2.20 | Ensure 'Create symbolic links' is set to 'Administrators, NT VIRTUAL MACHINE\Virtual Machines' (MS only) |
| 2.2.21 | Ensure 'Create symbolic links' is set to 'Administrators, NT VIRTUAL MACHINE\Virtual Machines' (STIG only) |
| 2.2.22 | Ensure 'Debug programs' is set to 'Administrators' |
| 2.2.23 | Ensure 'Deny access to this computer from the network' to include 'Guests' (DC only) |
| 2.2.26 | Ensure 'Deny log on as a batch job' to include 'Guests' |
| 2.2.27 | Ensure 'Deny log on as a batch job' to include 'Guests, Enterprise Admins Group, and Domain Admins Group' (STIG MS only) |
| 2.2.28 | Ensure 'Deny log on as a service' to include 'Guests' |
| 2.2.29 | Ensure 'Deny log on as a service' to include 'No one' (STIG DC only) |
| 2.2.30 | Ensure 'Deny log on as a service' to include 'Enterprise Admins Group and Domain Admins Group' (STIG MS only) |
| 2.2.31 | Ensure 'Deny log on locally' to include 'Guests' |
| 2.2.32 | Ensure 'Deny log on locally' to include 'Guests' (STIG DC only) |
| 2.2.33 | Ensure 'Deny log on locally' to include 'Guests, Enterprise Admins group, and Domain Admins group' (STIG MS only) |
| 2.2.34 | Ensure 'Deny log on through Remote Desktop Services' to include 'Guests' (DC only) |
| 2.2.37 | Ensure 'Enable computer and user accounts to be trusted for delegation' is set to 'Administrators' (DC only) |
| 2.2.38 | Ensure 'Enable computer and user accounts to be trusted for delegation' is set to 'No One' (MS only) |
| 2.2.39 | Ensure 'Enable computer and user accounts to be trusted for delegation' is set to 'No One' (MS only) |
| 2.2.40 | Ensure 'Force shutdown from a remote system' is set to 'Administrators' |
| 2.2.41 | Ensure 'Generate security audits' is set to 'LOCAL SERVICE, NETWORK SERVICE' |
| 2.2.42 | Ensure 'Impersonate a client after authentication' is set to 'Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE' (DC only) |
| 2.2.43 | Ensure 'Impersonate a client after authentication' is set to 'Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE' and (when the Web Server (IIS) Role with Web Services Role Service is installed)  |
| 2.2.44 | Ensure 'Impersonate a client after authentication' is set to 'Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE' (STIG MS only) |
| 2.2.45 | Ensure 'Increase scheduling priority' is set to 'Administrators, Window Manager\Window Manager Group' |
| 2.2.46 | Ensure 'Increase scheduling priority' is set to 'Administrators' (STIG only) |
| 2.2.47 | Ensure 'Load and unload device drivers' is set to 'Administrators' |
| 2.2.48 | Ensure 'Lock pages in memory' is set to 'No One' |
| 2.2.49 | Ensure 'Log on as a batch job' is set to 'Administrators' (DC Only) |
| 2.2.50 | Ensure 'Manage auditing and security log' is set to 'Administrators' and (when Exchange is running in the environment) 'Exchange Servers' (DC only) |
| 2.2.51 | Ensure 'Manage auditing and security log' is set to 'Administrators' (MS only) |
| 2.2.52 | Ensure 'Modify an object label' is set to 'No One' |
| 2.2.53 | Ensure 'Modify firmware environment values' is set to 'Administrators' |
| 2.2.54 | Ensure 'Perform volume maintenance tasks' is set to 'Administrators' |
| 2.2.55 | Ensure 'Profile single process' is set to 'Administrators' |
| 2.2.56 | Ensure 'Profile system performance' is set to 'Administrators, NT SERVICE\WdiServiceHost' |
| 2.2.57 | Ensure 'Replace a process level token' is set to 'LOCAL SERVICE, NETWORK SERVICE' |
| 2.2.58 | Ensure 'Restore files and directories' is set to 'Administrators' |
| 2.2.59 | Ensure 'Shut down the system' is set to 'Administrators' |
| 2.2.60 | Ensure 'Synchronize directory service data' is set to 'No One' (DC only) |
| 2.2.61 | Ensure 'Take ownership of files or other objects' is set to 'Administrators' |
| 2.3.1.1 | Ensure 'Accounts: Block Microsoft accounts' is set to 'Users can't add or log on with Microsoft accounts' |
| 2.3.1.2 | Ensure 'Accounts: Guest account status' is set to 'Disabled' (MS only) |
| 2.3.1.3 | Ensure 'Accounts: Guest account status' is set to 'Disabled' (STIG DC & MS only) |
| 2.3.1.4 | Ensure 'Accounts: Limit local account use of blank passwords to console logon only' is set to 'Enabled' |
| 2.3.1.6 | Configure 'Accounts: Rename guest account' |
| 2.3.2.1 | Ensure 'Audit: Force audit policy subcategory settings (Windows Vista or later) to override audit policy category settings' is set to 'Enabled' |
| 2.3.2.2 | Ensure 'Audit: Shut down system immediately if unable to log security audits' is set to 'Disabled' |
| 2.3.4.1 | Ensure 'Devices: Prevent users from installing printer drivers' is set to 'Enabled' |
| 2.3.5.1 | Ensure 'Domain controller: Allow server operators to schedule tasks' is set to 'Disabled' (DC only) |
| 2.3.5.2 | Ensure 'Domain controller: Allow vulnerable Netlogon secure channel connections' is set to 'Not Configured' (DC Only) |
| 2.3.5.3 | Ensure 'Domain controller: LDAP server channel binding token requirements' is set to 'Always' (DC Only) |
| 2.3.5.4 | Ensure 'Domain controller: LDAP server signing requirements' is set to 'Require signing' (DC only) |
| 2.3.5.5 | Ensure 'Domain controller: Refuse machine account password changes' is set to 'Disabled' (DC only) |
| 2.3.6.1 | Ensure 'Domain member: Digitally encrypt or sign secure channel data (always)' is set to 'Enabled' |
| 2.3.6.2 | Ensure 'Domain member: Digitally encrypt secure channel data (when possible)' is set to 'Enabled' |
| 2.3.6.3 | Ensure 'Domain member: Digitally sign secure channel data (when possible)' is set to 'Enabled' |
| 2.3.6.4 | Ensure 'Domain member: Disable machine account password changes' is set to 'Disabled' |
| 2.3.6.5 | Ensure 'Domain member: Maximum machine account password age' is set to '30 or fewer days, but not 0' |
| 2.3.6.6 | Ensure 'Domain member: Require strong (Windows 2000 or later) session key' is set to 'Enabled' |
| 2.3.7.1 | Ensure 'Interactive logon: Do not require CTRL+ALT+DEL' is set to 'Disabled' |
| 2.3.7.2 | Ensure 'Interactive logon: Don't display last signed-in' is set to 'Enabled' |
| 2.3.7.3 | Ensure 'Interactive logon: Machine inactivity limit' is set to '900 or fewer second(s), but not 0' |
| 2.3.7.4 | Configure 'Interactive logon: Message text for users attempting to log on' |
| 2.3.7.5 | Configure 'Interactive logon: Message title for users attempting to log on' |
| 2.3.7.6 | Ensure 'Interactive logon: Number of previous logons to cache (in case domain controller is not available)' is set to '4 or fewer logon(s)' (MS only) |
| 2.3.7.7 | Ensure 'Interactive logon: Prompt user to change password before expiration' is set to 'between 5 and 14 days' |
| 2.3.7.8 | Ensure 'Interactive logon: Require Domain Controller Authentication to unlock workstation' is set to 'Enabled' (MS only) |
| 2.3.7.9 | Ensure 'Interactive logon: Smart card removal behavior' is set to 'Lock Workstation' or higher |
| 2.3.7.10 | Ensure 'Interactive logon: Smart card removal behavior' is set to 'Lock Workstation' or 'Force Logoff' (STIG DC & MS only) |
| 2.3.8.1 | Ensure 'Microsoft network client: Digitally sign communications (always)' is set to 'Enabled' |
| 2.3.8.2 | Ensure 'Microsoft network client: Digitally sign communications (if server agrees)' is set to 'Enabled' |
| 2.3.8.3 | Ensure 'Microsoft network client: Send unencrypted password to third-party SMB servers' is set to 'Disabled' |
| 2.3.9.1 | Ensure 'Microsoft network server: Amount of idle time required before suspending session' is set to '15 or fewer minute(s)' |
| 2.3.9.2 | Ensure 'Microsoft network server: Digitally sign communications (always)' is set to 'Enabled' |
| 2.3.9.3 | Ensure 'Microsoft network server: Digitally sign communications (if client agrees)' is set to 'Enabled' |
| 2.3.9.4 | Ensure 'Microsoft network server: Disconnect clients when logon hours expire' is set to 'Enabled' |
| 2.3.9.5 | Ensure 'Microsoft network server: Server SPN target name validation level' is set to 'Accept if provided by client' or higher (MS only) |
| 2.3.10.1 | Ensure 'Network access: Allow anonymous SID/Name translation' is set to 'Disabled' |
| 2.3.10.2 | Ensure 'Network access: Do not allow anonymous enumeration of SAM accounts' is set to 'Enabled' (MS only) |
| 2.3.10.3 | Ensure 'Network access: Do not allow anonymous enumeration of SAM accounts' is set to 'Enabled' (STIG DC and MS only) |
| 2.3.10.4 | Ensure 'Network access: Do not allow anonymous enumeration of SAM accounts and shares' is set to 'Enabled' (MS only) |
| 2.3.10.5 | Ensure 'Network access: Do not allow anonymous enumeration of SAM accounts and shares' is set to 'Enabled' (STIG DC & MS only) |
| 2.3.10.7 | Ensure 'Network access: Let Everyone permissions apply to anonymous users' is set to 'Disabled' |
| 2.3.10.8 | Configure 'Network access: Named Pipes that can be accessed anonymously' (DC only) |
| 2.3.10.9 | Configure 'Network access: Named Pipes that can be accessed anonymously' (MS only) |
| 2.3.10.10 | Configure 'Network access: Remotely accessible registry paths' is configured |
| 2.3.10.11 | Configure 'Network access: Remotely accessible registry paths and sub-paths' is configured |
| 2.3.10.12 | Ensure 'Network access: Restrict anonymous access to Named Pipes and Shares' is set to 'Enabled' |
| 2.3.10.13 | Ensure 'Network access: Restrict clients allowed to make remote calls to SAM' is set to 'Administrators: Remote Access: Allow' (MS only) |
| 2.3.10.14 | Ensure 'Network access: Shares that can be accessed anonymously' is set to 'None' |
| 2.3.10.15 | Ensure 'Network access: Sharing and security model for local accounts' is set to 'Classic - local users authenticate as themselves' |
| 2.3.11.1 | Ensure 'Network security: Allow Local System to use computer identity for NTLM' is set to 'Enabled' |
| 2.3.11.2 | Ensure 'Network security: Allow LocalSystem NULL session fallback' is set to 'Disabled' |
| 2.3.11.3 | Ensure 'Network Security: Allow PKU2U authentication requests to this computer to use online identities' is set to 'Disabled' |
| 2.3.11.4 | Ensure 'Network security: Configure encryption types allowed for Kerberos' is set to 'AES128_HMAC_SHA1, AES256_HMAC_SHA1, Future encryption types' |
| 2.3.11.5 | Ensure 'Network security: Do not store LAN Manager hash value on next password change' is set to 'Enabled' |
| 2.3.11.6 | Ensure 'Network security: Force logoff when logon hours expire' is set to 'Enabled' |
| 2.3.11.7 | Ensure 'Network security: LAN Manager authentication level' is set to 'Send NTLMv2 response only. Refuse LM & NTLM' |
| 2.3.11.8 | Ensure 'Network security: LDAP client signing requirements' is set to 'Negotiate signing' or higher |
| 2.3.11.9 | Ensure 'Network security: Minimum session security for NTLM SSP based (including secure RPC) clients' is set to 'Require NTLMv2 session security, Require 128-bit encryption' |
| 2.3.11.10 | Ensure 'Network security: Minimum session security for NTLM SSP based (including secure RPC) servers' is set to 'Require NTLMv2 session security, Require 128-bit encryption' |
| 2.3.11.11 | Ensure 'Network security: Restrict NTLM: Audit Incoming NTLM Traffic' is set to 'Enable auditing for all accounts' |
| 2.3.11.12 | Ensure 'Network security: Restrict NTLM: Audit NTLM authentication in this domain' is set to 'Enable all' (DC only) |
| 2.3.11.13 | Ensure 'Network security: Restrict NTLM: Outgoing NTLM traffic to remote servers' is set to 'Audit all' or higher |
| 2.3.13.1 | Ensure 'Shutdown: Allow system to be shut down without having to log on' is set to 'Disabled' |
| 2.3.14.1 | Ensure 'System cryptography: Force strong key protection for user keys stored on the computer' is set to 'User must enter a password each time they use a key' |
| 2.3.14.2 | Ensure 'System cryptography: Use FIPS compliant algorithms for encryption, hashing, and signing' is set to 'Enabled' |
| 2.3.15.1 | Ensure 'System objects: Require case insensitivity for non-Windows subsystems' is set to 'Enabled' |
| 2.3.15.2 | Ensure 'System objects: Strengthen default permissions of internal system objects (e.g. Symbolic Links)' is set to 'Enabled' |
| 2.3.17.1 | Ensure 'User Account Control: Admin Approval Mode for the Built-in Administrator account' is set to 'Enabled' |
| 2.3.17.2 | Ensure 'User Account Control: Allow UIAccess applications to prompt for elevation without using the secure desktop' is set to 'Disabled' |
| 2.3.17.3 | Ensure 'User Account Control: Behavior of the elevation prompt for administrators in Admin Approval Mode' is set to 'Prompt for consent on the secure desktop' or higher |
| 2.3.17.4 | Ensure 'User Account Control: Behavior of the elevation prompt for standard users' is set to 'Automatically deny elevation requests' |
| 2.3.17.5 | Ensure 'User Account Control: Detect application installations and prompt for elevation' is set to 'Enabled' |
| 2.3.17.6 | Ensure 'User Account Control: Only elevate UIAccess applications that are installed in secure locations' is set to 'Enabled' |
| 2.3.17.7 | Ensure 'User Account Control: Run all administrators in Admin Approval Mode' is set to 'Enabled' |
| 2.3.17.8 | Ensure 'User Account Control: Switch to the secure desktop when prompting for elevation' is set to 'Enabled' |
| 2.3.17.9 | Ensure 'User Account Control: Virtualize file and registry write failures to per-user locations' is set to 'Enabled' |
| 5.1 | Ensure 'Microsoft FTP Service (FTPSVC)' is set to 'Not Installed' (STIG only) |
| 5.2 | Ensure 'Peer Name Resolution Protocol (PNRPsvc)' is set to 'Not Installed' (STIG only) |
| 5.3 | Ensure 'Print Spooler (Spooler)' is set to 'Disabled' (DC only) |
| 5.4 | Ensure 'Print Spooler (Spooler)' is set to 'Disabled' (MS only) |
| 5.5 | Ensure 'Simple TCP/IP Services (simptcp)' is set to 'Not Installed' (STIG only) |
| 9.1.3 | Ensure 'Windows Firewall: Domain: Settings: Display a notification' is set to 'No' |
| 9.1.4 | Ensure 'Windows Firewall: Domain: Logging: Name' is set to '%SystemRoot%\System32\logfiles\firewall\domainfw.log' |
| 9.1.5 | Ensure 'Windows Firewall: Domain: Logging: Size limit (KB)' is set to '16,384 KB or greater' |
| 9.1.6 | Ensure 'Windows Firewall: Domain: Logging: Log dropped packets' is set to 'Yes' |
| 9.1.7 | Ensure 'Windows Firewall: Domain: Logging: Log successful connections' is set to 'Yes' |
| 9.2.3 | Ensure 'Windows Firewall: Private: Settings: Display a notification' is set to 'No' |
| 9.2.4 | Ensure 'Windows Firewall: Private: Logging: Name' is set to '%SystemRoot%\System32\logfiles\firewall\privatefw.log' |
| 9.2.5 | Ensure 'Windows Firewall: Private: Logging: Size limit (KB)' is set to '16,384 KB or greater' |
| 9.2.6 | Ensure 'Windows Firewall: Private: Logging: Log dropped packets' is set to 'Yes' |
| 9.2.7 | Ensure 'Windows Firewall: Private: Logging: Log successful connections' is set to 'Yes' |
| 9.3.3 | Ensure 'Windows Firewall: Public: Settings: Display a notification' is set to 'No' |
| 9.3.6 | Ensure 'Windows Firewall: Public: Logging: Name' is set to '%SystemRoot%\System32\logfiles\firewall\publicfw.log' |
| 9.3.7 | Ensure 'Windows Firewall: Public: Logging: Size limit (KB)' is set to '16,384 KB or greater' |
| 9.3.8 | Ensure 'Windows Firewall: Public: Logging: Log dropped packets' is set to 'Yes' |
| 9.3.9 | Ensure 'Windows Firewall: Public: Logging: Log successful connections' is set to 'Yes' |
| 17.1.1 | Ensure 'Audit Credential Validation' is set to 'Success and Failure' |
| 17.1.2 | Ensure 'Audit Kerberos Authentication Service' is set to 'Success and Failure' (DC Only) |
| 17.1.3 | Ensure 'Audit Kerberos Service Ticket Operations' is set to 'Success and Failure' (DC Only) |
| 17.2.1 | Ensure 'Audit Application Group Management' is set to 'Success and Failure' |
| 17.2.2 | Ensure 'Audit Computer Account Management' is set to include 'Success' (DC only) |
| 17.2.3 | Ensure 'Audit Distribution Group Management' is set to include 'Success' (DC only) |
| 17.2.4 | Ensure 'Audit Other Account Management Events' is set to include 'Success' (DC only) |
| 17.2.5 | Ensure 'Audit Other Account Management Events' is set to include 'Success' (STIG only) |
| 17.2.6 | Ensure 'Audit Security Group Management' is set to include 'Success' |
| 17.2.7 | Ensure 'Audit User Account Management' is set to 'Success and Failure' |
| 17.3.1 | Ensure 'Audit PNP Activity' is set to include 'Success' |
| 17.3.2 | Ensure 'Audit Process Creation' is set to include 'Success' |
| 17.4.1 | Ensure 'Audit Directory Service Access' is set to include 'Failure' (DC only) |
| 17.4.2 | Ensure 'Audit Directory Service Access' is set to include 'Success and Failure' (STIG DC only) |
| 17.4.3 | Ensure 'Audit Directory Service Changes' is set to include 'Success' (DC only) |
| 17.5.1 | Ensure 'Audit Account Lockout' is set to include 'Failure' |
| 17.5.2 | Ensure 'Audit Group Membership' is set to include 'Success' |
| 17.5.3 | Ensure 'Audit Logoff' is set to include 'Success' |
| 17.5.4 | Ensure 'Audit Logon' is set to 'Success and Failure' |
| 17.5.5 | Ensure 'Audit Other Logon/Logoff Events' is set to 'Success and Failure' |
| 17.5.6 | Ensure 'Audit Special Logon' is set to include 'Success' |
| 17.6.1 | Ensure 'Audit Detailed File Share' is set to include 'Failure' |
| 17.6.2 | Ensure 'Audit File Share' is set to 'Success and Failure' |
| 17.6.3 | Ensure 'Audit Other Object Access Events' is set to 'Success and Failure' |
| 17.7.1 | Ensure 'Audit Audit Policy Change' is set to include 'Success' |
| 17.7.2 | Ensure 'Audit Audit Policy Change' is set to include 'Success and Failure' (STIG only) |
| 17.7.3 | Ensure 'Audit Authentication Policy Change' is set to include 'Success' |
| 17.7.4 | Ensure 'Audit Authorization Policy Change' is set to include 'Success' |
| 17.7.5 | Ensure 'Audit MPSSVC Rule-Level Policy Change' is set to 'Success and Failure' |
| 17.7.6 | Ensure 'Audit Other Policy Change Events' is set to include 'Failure' |
| 17.8.1 | Ensure 'Audit Sensitive Privilege Use' is set to 'Success and Failure' |
| 17.9.1 | Ensure 'Audit IPsec Driver' is set to 'Success and Failure' |
| 17.9.2 | Ensure 'Audit Other System Events' is set to 'Success and Failure' |
| 17.9.3 | Ensure 'Audit Security State Change' is set to include 'Success' |
| 17.9.4 | Ensure 'Audit Security System Extension' is set to include 'Success' |
| 17.9.5 | Ensure 'Audit System Integrity' is set to 'Success and Failure' |
| 18.1.1.2 | Ensure 'Prevent enabling lock screen slide show' is set to 'Enabled' |
| 18.1.2.2 | Ensure 'Allow users to enable online speech recognition services' is set to 'Disabled' |
| 18.1.3 | Ensure 'Allow Online Tips' is set to 'Disabled' |
| 18.4.1 | Ensure 'Apply UAC restrictions to local accounts on network logons' is set to 'Enabled' (MS only) |
| 18.4.2 | Ensure 'Configure RPC packet level privacy setting for incoming connections' is set to 'Enabled' |
| 18.4.3 | Ensure 'Configure SMB v1 client driver' is set to 'Enabled: Disable driver (recommended)' |
| 18.4.4 | Ensure 'Configure SMB v1 server' is set to 'Disabled' |
| 18.4.5 | Ensure 'Enable Certificate Padding' is set to 'Enabled' |
| 18.4.6 | Ensure 'Enable Structured Exception Handling Overwrite Protection (SEHOP)' is set to 'Enabled' |
| 18.4.7 | Ensure 'NetBT NodeType configuration' is set to 'Enabled: P-node (recommended)' |
| 18.4.8 | Ensure 'WDigest Authentication' is set to 'Disabled' |
| 18.5.1 | Ensure 'MSS: (AutoAdminLogon) Enable Automatic Logon' is set to 'Disabled' |
| 18.5.2 | Ensure 'MSS: (DisableIPSourceRouting IPv6) IP source routing protection level' is set to 'Enabled: Highest protection, source routing is completely disabled' |
| 18.5.3 | Ensure 'MSS: (DisableIPSourceRouting) IP source routing protection level' is set to 'Enabled: Highest protection, source routing is completely disabled' |
| 18.5.4 | Ensure 'MSS: (EnableICMPRedirect) Allow ICMP redirects to override OSPF generated routes' is set to 'Disabled' |
| 18.5.5 | Ensure 'MSS: (KeepAliveTime) How often keep-alive packets are sent in milliseconds' is set to 'Enabled: 300,000 or 5 minutes' |
| 18.5.6 | Ensure 'MSS: (NoNameReleaseOnDemand) Allow the computer to ignore NetBIOS name release requests except from WINS servers' is set to 'Enabled' |
| 18.5.7 | Ensure 'MSS: (PerformRouterDiscovery) Allow IRDP to detect and configure Default Gateway addresses' is set to 'Disabled' |
| 18.5.8 | Ensure 'MSS: (SafeDllSearchMode) Enable Safe DLL search mode' is set to 'Enabled' |
| 18.5.9 | Ensure 'MSS: (ScreenSaverGracePeriod) The time in seconds before the screen saver grace period expires' is set to 'Enabled: 5 or fewer seconds' |
| 18.5.10 | Ensure 'MSS: (TcpMaxDataRetransmissions IPv6) How many times unacknowledged data is retransmitted' is set to 'Enabled: 3' |
| 18.5.11 | Ensure 'MSS: (TcpMaxDataRetransmissions) How many times unacknowledged data is retransmitted' is set to 'Enabled: 3' |
| 18.5.12 | Ensure 'MSS: (WarningLevel) Percentage threshold for the security event log at which the system will generate a warning' is set to 'Enabled: 90% or less' |
| 18.6.4.1 | Ensure 'Configure DNS over HTTPS (DoH) name resolution' is set to 'Enabled: Allow DoH' or higher |
| 18.6.4.2 | Ensure 'Configure NetBIOS settings' is set to 'Enabled: Disable NetBIOS name resolution on public networks' |
| 18.6.4.3 | Ensure 'Turn off multicast name resolution' is set to 'Enabled' |
| 18.6.5.1 | Ensure 'Enable Font Providers' is set to 'Disabled' |
| 18.6.8.1 | Ensure 'Enable insecure guest logons' is set to 'Disabled' |
| 18.6.9.1 | Ensure 'Turn on Mapper I/O (LLTDIO) driver' is set to 'Disabled' |
| 18.6.9.2 | Ensure 'Turn on Responder (RSPNDR) driver' is set to 'Disabled' |
| 18.6.10.2 | Ensure 'Turn off Microsoft Peer-to-Peer Networking Services' is set to 'Enabled' |
| 18.6.11.2 | Ensure 'Prohibit installation and configuration of Network Bridge on your DNS domain network' is set to 'Enabled' |
| 18.6.11.3 | Ensure 'Prohibit use of Internet Connection Sharing on your DNS domain network' is set to 'Enabled' |
| 18.6.11.4 | Ensure 'Require domain users to elevate when setting a network's location' is set to 'Enabled' |
| 18.6.14.1 | Ensure 'Hardened UNC Paths' is set to 'Enabled, with "Require Mutual Authentication", "Require Integrity", and “Require Privacy” set for all NETLOGON and SYSVOL shares' |
| 18.6.14.2 | Ensure 'Hardened UNC Paths' is set to 'Enabled, with "Require Mutual Authentication" and "Require Integrity" set for all NETLOGON and SYSVOL shares' (STIG only) |
| 18.6.20.1 | Ensure 'Configuration of wireless settings using Windows Connect Now' is set to 'Disabled' |
| 18.6.20.2 | Ensure 'Prohibit access of the Windows Connect Now wizards' is set to 'Enabled' |
| 18.6.21.1 | Ensure 'Minimize the number of simultaneous connections to the Internet or a Windows Domain' is set to 'Enabled: 3 = Prevent Wi-Fi when on Ethernet' |
| 18.6.21.2 | Ensure 'Prohibit connection to non-domain networks when connected to domain authenticated network' is set to 'Enabled' (MS only) |
| 18.7.1 | Ensure 'Allow Print Spooler to accept client connections' is set to 'Disabled' |
| 18.7.2 | Ensure 'Configure Redirection Guard' is set to 'Enabled: Redirection Guard Enabled' |
| 18.7.3 | Ensure 'Configure RPC connection settings: Protocol to use for outgoing RPC connections' is set to 'Enabled: RPC over TCP' |
| 18.7.4 | Ensure 'Configure RPC connection settings: Use authentication for outgoing RPC connections' is set to 'Enabled: Default' |
| 18.7.5 | Ensure 'Configure RPC listener settings: Protocols to allow for incoming RPC connections' is set to 'Enabled: RPC over TCP' |
| 18.7.6 | Ensure 'Configure RPC listener settings: Authentication protocol to use for incoming RPC connections:' is set to 'Enabled: Negotiate' or higher |
| 18.7.7 | Ensure 'Configure RPC over TCP port' is set to 'Enabled: 0' |
| 18.7.8 | Ensure 'Limits print driver installation to Administrators' is set to 'Enabled' |
| 18.7.9 | Ensure 'Manage processing of Queue-specific files' is set to 'Enabled: Limit Queue-specific files to Color profiles' |
| 18.7.10 | Ensure 'Point and Print Restrictions: When installing drivers for a new connection' is set to 'Enabled: Show warning and elevation prompt' |
| 18.7.11 | Ensure 'Point and Print Restrictions: When updating drivers for an existing connection' is set to 'Enabled: Show warning and elevation prompt' |
| 18.8.1.1 | Ensure 'Turn off notifications network usage' is set to 'Enabled' |
| 18.9.3.1 | Ensure 'Include command line in process creation events' is set to 'Enabled' |
| 18.9.4.1 | Ensure 'Encryption Oracle Remediation' is set to 'Enabled: Force Updated Clients' |
| 18.9.4.2 | Ensure 'Remote host allows delegation of non-exportable credentials' is set to 'Enabled' |
| 18.9.13.1 | Ensure 'Boot-Start Driver Initialization Policy' is set to 'Enabled: Good, unknown and bad but critical' |
| 18.9.19.2 | Ensure 'Configure registry policy processing: Do not apply during periodic background processing' is set to 'Enabled: FALSE' |
| 18.9.19.3 | Ensure 'Configure registry policy processing: Process even if the Group Policy objects have not changed' is set to 'Enabled: TRUE' |
| 18.9.19.4 | Ensure 'Configure security policy processing: Do not apply during periodic background processing' is set to 'Enabled: FALSE' |
| 18.9.19.5 | Ensure 'Configure security policy processing: Process even if the Group Policy objects have not changed' is set to 'Enabled: TRUE' |
| 18.9.19.6 | Ensure 'Continue experiences on this device' is set to 'Disabled' |
| 18.9.19.7 | Ensure 'Turn off background refresh of Group Policy' is set to 'Disabled' |
| 18.9.20.1.1 | Ensure 'Turn off downloading of print drivers over HTTP' is set to 'Enabled' |
| 18.9.20.1.2 | Ensure 'Turn off handwriting personalization data sharing' is set to 'Enabled' |
| 18.9.20.1.3 | Ensure 'Turn off handwriting recognition error reporting' is set to 'Enabled' |
| 18.9.20.1.4 | Ensure 'Turn off Internet Connection Wizard if URL connection is referring to Microsoft.com' is set to 'Enabled' |
| 18.9.20.1.5 | Ensure 'Turn off Internet download for Web publishing and online ordering wizards' is set to 'Enabled' |
| 18.9.20.1.6 | Ensure 'Turn off printing over HTTP' is set to 'Enabled' |
| 18.9.20.1.7 | Ensure 'Turn off Registration if URL connection is referring to Microsoft.com' is set to 'Enabled' |
| 18.9.20.1.8 | Ensure 'Turn off Search Companion content file updates' is set to 'Enabled' |
| 18.9.20.1.9 | Ensure 'Turn off the "Order Prints" picture task' is set to 'Enabled' |
| 18.9.20.1.10 | Ensure 'Turn off the "Publish to Web" task for files and folders' is set to 'Enabled' |
| 18.9.20.1.11 | Ensure 'Turn off the Windows Messenger Customer Experience Improvement Program' is set to 'Enabled' |
| 18.9.20.1.12 | Ensure 'Turn off Windows Customer Experience Improvement Program' is set to 'Enabled' |
| 18.9.20.1.13 | Ensure 'Turn off Windows Error Reporting' is set to 'Enabled' |
| 18.9.23.1 | Ensure 'Support device authentication using certificate' is set to 'Enabled: Automatic' |
| 18.9.24.1 | Ensure 'Enumeration policy for external devices incompatible with Kernel DMA Protection' is set to 'Enabled: Block All' |
| 18.9.26.1 | Ensure 'Allow Custom SSPs and APs to be loaded into LSASS' is set to 'Disabled' |
| 18.9.26.2 | Ensure 'Configures LSASS to run as a protected process' is set to 'Enabled: Enabled with UEFI Lock' |
| 18.9.27.1 | Ensure 'Disallow copying of user input methods to the system account for sign-in' is set to 'Enabled' |
| 18.9.28.1 | Ensure 'Block user from showing account details on sign-in' is set to 'Enabled' |
| 18.9.28.2 | Ensure 'Do not display network selection UI' is set to 'Enabled' |
| 18.9.28.3 | Ensure 'Do not enumerate connected users on domain- joined computers' is set to 'Enabled' |
| 18.9.28.4 | Ensure 'Enumerate local users on domain-joined computers' is set to 'Disabled' (MS only) |
| 18.9.28.5 | Ensure 'Turn off app notifications on the lock screen' is set to 'Enabled' |
| 18.9.28.6 | Ensure 'Turn off picture password sign-in' is set to 'Enabled' |
| 18.9.28.7 | Ensure 'Turn on convenience PIN sign-in' is set to 'Disabled' |
| 18.9.31.1 | Ensure 'Allow Clipboard synchronization across devices' is set to 'Disabled' |
| 18.9.31.2 | Ensure 'Allow upload of User Activities' is set to 'Disabled' |
| 18.9.35.1 | Ensure 'Configure Offer Remote Assistance' is set to 'Disabled' |
| 18.9.35.2 | Ensure 'Configure Solicited Remote Assistance' is set to 'Disabled' |
| 18.9.36.1 | Ensure 'Enable RPC Endpoint Mapper Client Authentication' is set to 'Enabled' (MS only) |
| 18.9.36.2 | Ensure 'Restrict Unauthenticated RPC clients' is set to 'Enabled: Authenticated' (MS only) |
| 18.9.39.1 | Ensure 'Configure validation of ROCA-vulnerable WHfB keys during authentication' is set to 'Enabled: Audit' or higher (DC only) |
| 18.9.47.5.1 | Ensure 'Microsoft Support Diagnostic Tool: Turn on MSDT interactive communication with support provider' is set to 'Disabled' |
| 18.9.47.11.1 | Ensure 'Enable/Disable PerfTrack' is set to 'Disabled' |
| 18.9.49.1 | Ensure 'Turn off the advertising ID' is set to 'Enabled' |
| 18.9.51.1.3 | Ensure 'Enable Windows NTP Server' is set to 'Disabled' (MS only) |
| 18.10.3.1 | Ensure 'Allow a Windows app to share application data between users' is set to 'Disabled' |
| 18.10.5.1 | Ensure 'Allow Microsoft accounts to be optional' is set to 'Enabled' |
| 18.10.6.1 | Ensure 'Turn off Inventory Collector' is set to 'Enabled' (STIG only) |
| 18.10.7.1 | Ensure 'Disallow Autoplay for non-volume devices' is set to 'Enabled' |
| 18.10.7.2 | Ensure 'Set the default behavior for AutoRun' is set to 'Enabled: Do not execute any autorun commands' |
| 18.10.7.3 | Ensure 'Turn off Autoplay' is set to 'Enabled: All drives' |
| 18.10.8.1.1 | Ensure 'Configure enhanced anti-spoofing' is set to 'Enabled' |
| 18.10.12.1 | Ensure 'Turn off cloud consumer account state content' is set to 'Enabled' |
| 18.10.12.2 | Ensure 'Turn off cloud optimized content' is set to 'Enabled' |
| 18.10.12.3 | Ensure 'Turn off Microsoft consumer experiences' is set to 'Enabled' |
| 18.10.13.1 | Ensure 'Require pin for pairing' is set to 'Enabled: First Time' OR 'Enabled: Always' |
| 18.10.14.1 | Ensure 'Do not display the password reveal button' is set to 'Enabled' |
| 18.10.14.2 | Ensure 'Enumerate administrator accounts on elevation' is set to 'Disabled' |
| 18.10.15.1 | Ensure 'Allow Diagnostic Data' is set to 'Enabled: Diagnostic data off (not recommended)' or 'Enabled: Send required diagnostic data' |
| 18.10.15.2 | Ensure 'Allow Diagnostic Data' is set to 'Enabled: Send required diagnostic data' or 'Enabled: Send optional diagnostic data' (STIG only) |
| 18.10.15.3 | Ensure 'Configure Authenticated Proxy usage for the Connected User Experience and Telemetry service' is set to 'Enabled: Disable Authenticated Proxy usage' |
| 18.10.15.4 | Ensure 'Disable OneSettings Downloads' is set to 'Enabled' |
| 18.10.15.5 | Ensure 'Do not show feedback notifications' is set to 'Enabled' |
| 18.10.15.6 | Ensure 'Enable OneSettings Auditing' is set to 'Enabled' |
| 18.10.15.7 | Ensure 'Limit Diagnostic Log Collection' is set to 'Enabled' |
| 18.10.15.8 | Ensure 'Limit Dump Collection' is set to 'Enabled' |
| 18.10.15.9 | Ensure 'Toggle user control over Insider builds' is set to 'Disabled' |
| 18.10.16.1 | Ensure 'Download Mode' is set to 'Enabled' (STIG only) |
| 18.10.17.1 | Ensure 'Enable App Installer' is set to 'Disabled' |
| 18.10.17.2 | Ensure 'Enable App Installer Experimental Features' is set to 'Disabled' |
| 18.10.17.3 | Ensure 'Enable App Installer Hash Override' is set to 'Disabled' |
| 18.10.17.4 | Ensure 'Enable App Installer ms-appinstaller protocol' is set to 'Disabled' |
| 18.10.25.1.1 | Ensure 'Application: Control Event Log behavior when the log file reaches its maximum size' is set to 'Disabled' |
| 18.10.25.1.2 | Ensure 'Application: Specify the maximum log file size (KB)' is set to 'Enabled: 32,768 or greater' |
| 18.10.25.2.1 | Ensure 'Security: Control Event Log behavior when the log file reaches its maximum size' is set to 'Disabled' |
| 18.10.25.2.2 | Ensure 'Security: Specify the maximum log file size (KB)' is set to 'Enabled: 196,608 or greater' |
| 18.10.25.3.1 | Ensure 'Setup: Control Event Log behavior when the log file reaches its maximum size' is set to 'Disabled' |
| 18.10.25.3.2 | Ensure 'Setup: Specify the maximum log file size (KB)' is set to 'Enabled: 32,768 or greater' |
| 18.10.25.4.1 | Ensure 'System: Control Event Log behavior when the log file reaches its maximum size' is set to 'Disabled' |
| 18.10.25.4.2 | Ensure 'System: Specify the maximum log file size (KB)' is set to 'Enabled: 32,768 or greater' |
| 18.10.28.2 | Ensure 'Turn off Data Execution Prevention for Explorer' is set to 'Disabled' |
| 18.10.28.3 | Ensure 'Turn off heap termination on corruption' is set to 'Disabled' |
| 18.10.28.4 | Ensure 'Turn off shell protocol protected mode' is set to 'Disabled' |
| 18.10.36.1 | Ensure 'Turn off location' is set to 'Enabled' |
| 18.10.40.1 | Ensure 'Allow Message Service Cloud Sync' is set to 'Disabled' |
| 18.10.41.1 | Ensure 'Block all consumer Microsoft account user authentication' is set to 'Enabled' |
| 18.10.42.5.1 | Ensure 'Configure local setting override for reporting to Microsoft MAPS' is set to 'Disabled' |
| 18.10.42.5.2 | Ensure 'Join Microsoft MAPS' is set to 'Disabled' |
| 18.10.42.6.1.1 | Ensure 'Configure Attack Surface Reduction rules' is set to 'Enabled' |
| 18.10.42.6.1.2 | Ensure 'Configure Attack Surface Reduction rules: Set the state for each ASR rule' is configured |
| 18.10.42.6.3.1 | Ensure 'Prevent users and apps from accessing dangerous websites' is set to 'Enabled: Block' |
| 18.10.42.7.1 | Ensure 'Enable file hash computation feature' is set to 'Enabled' |
| 18.10.42.10.1 | Ensure 'Scan all downloaded files and attachments' is set to 'Enabled' |
| 18.10.42.10.2 | Ensure 'Turn off real-time protection' is set to 'Disabled' |
| 18.10.42.10.3 | Ensure 'Turn on behavior monitoring' is set to 'Enabled' |
| 18.10.42.10.4 | Ensure 'Turn on script scanning' is set to 'Enabled' |
| 18.10.42.12.1 | Ensure 'Configure Watson events' is set to 'Disabled' |
| 18.10.42.13.1 | Ensure 'Scan packed executables' is set to 'Enabled' |
| 18.10.42.13.3 | Ensure 'Turn on e-mail scanning' is set to 'Enabled' |
| 18.10.42.16 | Ensure 'Configure detection for potentially unwanted applications' is set to 'Enabled: Block' |
| 18.10.42.17 | Ensure 'Turn off Microsoft Defender AntiVirus' is set to 'Disabled' |
| 18.10.50.1 | Ensure 'Prevent the usage of OneDrive for file storage' is set to 'Enabled' |
| 18.10.55.1 | Ensure 'Turn off Push To Install service' is set to 'Enabled' |
| 18.10.56.2.2 | Ensure 'Do not allow passwords to be saved' is set to 'Enabled' |
| 18.10.56.3.2.1 | Ensure 'Restrict Remote Desktop Services users to a single Remote Desktop Services session' is set to 'Enabled' |
| 18.10.56.3.3.1 | Ensure 'Allow UI Automation redirection' is set to 'Disabled' |
| 18.10.56.3.3.2 | Ensure 'Do not allow COM port redirection' is set to 'Enabled' |
| 18.10.56.3.3.3 | Ensure 'Do not allow drive redirection' is set to 'Enabled' |
| 18.10.56.3.3.4 | Ensure 'Do not allow location redirection' is set to 'Enabled' |
| 18.10.56.3.3.5 | Ensure 'Do not allow LPT port redirection' is set to 'Enabled' |
| 18.10.56.3.3.6 | Ensure 'Do not allow supported Plug and Play device redirection' is set to 'Enabled' |
| 18.10.56.3.3.7 | Ensure 'Do not allow WebAuthn redirection' is set to 'Enabled' |
| 18.10.56.3.9.1 | Ensure 'Always prompt for password upon connection' is set to 'Enabled' |
| 18.10.56.3.9.2 | Ensure 'Require secure RPC communication' is set to 'Enabled' |
| 18.10.56.3.9.3 | Ensure 'Require use of specific security layer for remote (RDP) connections' is set to 'Enabled: SSL' |
| 18.10.56.3.9.4 | Ensure 'Require user authentication for remote connections by using Network Level Authentication' is set to 'Enabled' |
| 18.10.56.3.9.5 | Ensure 'Set client connection encryption level' is set to 'Enabled: High Level' |
| 18.10.56.3.10.1 | Ensure 'Set time limit for active but idle Remote Desktop Services sessions' is set to 'Enabled: 15 minutes or less, but not Never (0)' |
| 18.10.56.3.10.2 | Ensure 'Set time limit for disconnected sessions' is set to 'Enabled: 1 minute' |
| 18.10.56.3.11.1 | Ensure 'Do not delete temp folders upon exit' is set to 'Disabled' |
| 18.10.56.3.11.2 | Ensure 'Do not use temporary folders per session' is set to 'Disabled' |
| 18.10.57.1 | Ensure 'Prevent downloading of enclosures' is set to 'Enabled' |
| 18.10.57.2 | Ensure 'Turn on Basic feed authentication over HTTP' is set to 'Not configured' or 'Disabled' (STIG only) |
| 18.10.58.2 | Ensure 'Allow Cloud Search' is set to 'Enabled: Disable Cloud Search' |
| 18.10.58.3 | Ensure 'Allow indexing of encrypted files' is set to 'Disabled' |
| 18.10.58.4 | Ensure 'Allow search highlights' is set to 'Disabled' |
| 18.10.62.1 | Ensure 'Turn off KMS Client Online AVS Validation' is set to 'Enabled' |
| 18.10.75.2.1 | Ensure 'Configure Windows Defender SmartScreen' is set to 'Enabled: Warn and prevent bypass' |
| 18.10.75.2.2 | Ensure 'Configure Windows Defender SmartScreen' is set to 'Enabled: Warn' or 'Enabled: Warn and prevent bypass' (STIG only) |
| 18.10.79.1 | Ensure 'Allow suggested apps in Windows Ink Workspace' is set to 'Disabled' |
| 18.10.79.2 | Ensure 'Allow Windows Ink Workspace' is set to 'Enabled: On, but disallow access above lock' OR 'Enabled: Disabled' |
| 18.10.80.1 | Ensure 'Allow user control over installs' is set to 'Disabled' |
| 18.10.80.2 | Ensure 'Always install with elevated privileges' is set to 'Disabled' |
| 18.10.80.3 | Ensure 'Prevent Internet Explorer security prompt for Windows Installer scripts' is set to 'Disabled' |
| 18.10.81.1 | Ensure 'Enable MPR notifications for the system' is set to 'Disabled' |
| 18.10.81.2 | Ensure 'Sign-in and lock last interactive user automatically after a restart' is set to 'Disabled' |
| 18.10.88.2.4 | Ensure 'Disallow WinRM from storing RunAs credentials' is set to 'Enabled' |
| 18.10.91.2.1 | Ensure 'Prevent users from modifying settings' is set to 'Enabled' |
| 18.10.92.4.1 | Ensure 'Manage preview builds' is set to 'Disabled' |
| 18.10.92.4.2 | Ensure 'Select when Preview Builds and Feature Updates are received' is set to 'Enabled: 180 or more days' |
| 18.10.92.4.3 | Ensure 'Select when Quality Updates are received' is set to 'Enabled: 0 days' |
| 19.5.1.1 | Ensure 'Turn off toast notifications on the lock screen' is set to 'Enabled' |
| 19.6.6.1.1 | Ensure 'Turn off Help Experience Improvement Program' is set to 'Enabled' |
| 19.7.5.1 | Ensure 'Do not preserve zone information in file attachments' is set to 'Disabled' |
| 19.7.5.2 | Ensure 'Notify antivirus programs when opening attachments' is set to 'Enabled' |
| 19.7.8.1 | Ensure 'Configure Windows spotlight on lock screen' is set to 'Disabled' |
| 19.7.8.2 | Ensure 'Do not suggest third-party content in Windows spotlight' is set to 'Enabled' |
| 19.7.8.3 | Ensure 'Do not use diagnostic data for tailored experiences' is set to 'Enabled' |
| 19.7.8.4 | Ensure 'Turn off all Windows spotlight features' is set to 'Enabled' |
| 19.7.8.5 | Ensure 'Turn off Spotlight collection on Desktop' is set to 'Enabled' |
| 19.7.26.1 | Ensure 'Prevent users from sharing files within their profile.' is set to 'Enabled' |
| 19.7.42.1 | Ensure 'Always install with elevated privileges' is set to 'Disabled' |
| 19.7.44.2.1 | Ensure 'Prevent Codec Download' is set to 'Enabled' |
| 20.1 | Ensure 'Accounts require passwords' (STIG only) |
| 20.2 | Ensure 'Active Directory AdminSDHolder object is configured with proper audit settings' (STIG DC only) |
| 20.3 | Ensure 'Active Directory Domain Controllers Organizational Unit (OU) object have the proper access control permissions' (STIG DC only) |
| 20.4 | Ensure 'Active Directory Domain Controllers Organizational Unit (OU) object is configured with proper audit settings' (STIG DC only) |
| 20.5 | Ensure 'Active Directory Domain object is configured with proper audit settings' (STIG DC only) |
| 20.6 | Ensure 'Active Directory Group Policy objects are configured with proper audit settings' (STIG DC only) |
| 20.7 | Ensure 'Active Directory Group Policy objects have proper access control permissions' (STIG DC only) |
| 20.8 | Ensure 'Active Directory Infrastructure object is configured with proper audit settings' (STIG DC only) |
| 20.9 | Ensure 'Active Directory RID Manager$ object is configured with proper audit settings' (STIG DC only) |
| 20.10 | Ensure 'Active Directory SYSVOL directory must have the proper access control permissions' (STIG DC only) |
| 20.11 | Ensure 'Active Directory user accounts are configured to require the use of a Common Access Card (CAC), Personal Identity Verification (PIV)-compliant hardware token, or Alternate Logon Token (ALT)' ( |
| 20.12 | Ensure 'Administrative accounts can not be used with applications that access the Internet, such as web browsers, or with potential Internet sources, such as email' (STIG only) |
| 20.13 | Ensure 'Audit records must be backed up to a different system or media than the system being audited' (STIG only) |
| 20.14 | Ensure 'Automated mechanisms must be employed to determine the state of system components' (STIG only) |
| 20.15 | Ensure 'Data files owned by users must be on a different logical partition from the directory server data files' (STIG DC only) |
| 20.16 | Ensure 'Default permissions for the HKEY_LOCAL_MACHINE registry hive must be maintained' (STIG only) |
| 20.17 | Ensure 'Deny-all, permit-by-exception policy to allow the execution of authorized software programs' (STIG only) |
| 20.18 | Ensure 'Directory data (outside the root DSE) of a non- public directory is configured' (STIG DC only) |
| 20.19 | Ensure 'Directory service must be configured to terminate LDAP-based network connections to the directory server after five minutes of inactivity' (STIG DC only) |
| 20.20 | Ensure 'DoD Interoperability Root CA cross-certificates' are installed in the 'Untrusted Certificates Store' on unclassified systems (STIG only) |
| 20.21 | Ensure 'DoD Root Certificate Authority (CA) certificates' are installed in the 'Trusted Root Store' |
| 20.22 | Ensure 'Domain Controller PKI certificates must be issued by the DoD PKI or an approved External Certificate Authority' (STIG DC only) |
| 20.23 | Ensure 'Domain controllers have a PKI server certificate' (STIG DC only) |
| 20.24 | Ensure 'Domain Controllers run on a machine dedicated to that function' (STIG DC only) |
| 20.26 | Ensure 'Emergency accounts must be automatically removed or disabled after the crisis is resolved or within 72 hours' (STIG only) |
| 20.27 | Ensure 'Event Viewer must be protected from unauthorized modification and deletion' (STIG only) |
| 20.28 | Ensure 'Fax Server role' is set to 'Not Installed' (STIG only) |
| 20.29 | Ensure 'FTP servers are configured to prevent access to the system drive' (STIG only) |
| 20.30 | Ensure 'FTP servers must be configured to prevent anonymous logons' (STIG only) |
| 20.31 | Ensure 'Host-based firewall is installed and enabled' (STIG only) |
| 20.32 | Ensure 'krbtgt account password' is no more than '180 days old' (STIG DC only) |
| 20.33 | Ensure 'Local volumes must use a format that supports NTFS attributes' (STIG only) |
| 20.34 | Ensure 'Manually managed application account passwords are 14 characters in length' (STIG Only) |
| 20.35 | Ensure 'Manually managed application account passwords be changed at least annually or when a system administrator with knowledge of the password leaves the organization' (STIG only) |
| 20.36 | Ensure 'Members of the Backup Operators group have separate accounts for backup duties and normal operational tasks' (STIG only) |
| 20.37 | Ensure 'Non-administrative accounts or groups only have print permissions on printer shares' (STIG only) |
| 20.38 | Ensure 'Non-system-created file shares must limit access to groups that require it' (STIG only) |
| 20.39 | Ensure 'Off-load of audit records of interconnected systems in real time and off-load standalone systems weekly' (STIG only) |
| 20.40 | Ensure 'Only Administrators have Administrator rights on the system' (STIG MS only) |
| 20.41 | Ensure 'Only administrators responsible for the Domain Controller to have Administrator rights on the system' (STIG DC only) |
| 20.42 | Ensure 'Operating System is maintained at a supported servicing level' (STIG only) |
| 20.43 | Ensure 'Organization created Active Directory Organizational Unit (OU) objects have proper access control permissions' (STIG DC only) |
| 20.44 | Ensure 'Orphaned security identifiers (SIDs) must be removed from user rights' (STIG only) |
| 20.45 | Ensure 'Outdated or unused accounts are removed or disabled' (STIG only) |
| 20.46 | Ensure 'Passwords Expire' (STIG only) |
| 20.47 | Ensure 'Permissions for program file directories must conform to minimum requirements' (STIG only) |
| 20.48 | Ensure 'Permissions for the Application Event Log must prevent access by non-privileged accounts' (STIG only) |
| 20.49 | Ensure 'Permissions for the Security Event Log must prevent access by non-privileged accounts' (STIG only) |
| 20.50 | Ensure 'Permissions for the System Event Log must prevent access by non-privileged accounts' (STIG only) |
| 20.51 | Ensure 'Permissions for the system drive root directory must conform to minimum requirements' (STIG only) |
| 20.52 | Ensure 'Permissions for the Windows installation directory conform to minimum requirements' (STIG only) |
| 20.53 | Ensure 'Permissions on Active Directory data files only allow System and Administrator access' (STIG DC only) |
| 20.54 | Ensure 'PKI certificates associated with user accounts must be issued by a DoD PKI or an approved External Certificate Authority (ECA)' (STIG DC only) |
| 20.55 | Ensure 'Protection methods such as TLS, encrypted VPN's, or IPsec must be implemented if the data owner has a strict requirement for ensuring data integrity and confidentiality is maintained at every  |
| 20.56 | Ensure 'Separate NSA-approved (Type 1) cryptography is used' (STIG DC only) |
| 20.57 | Ensure 'Server Message Block (SMB) v1 protocol must not be installed' (STIG only) |
| 20.58 | Ensure 'Shared user accounts do not exist' (STIG only) |
| 20.59 | Ensure 'Software certificate installation files must be removed' (STIG only) |
| 20.60 | Ensure 'System files must be monitored for unauthorized changes' (STIG only) |
| 20.61 | Ensure 'Systems requiring data at rest protections must employ cryptographic mechanisms to prevent unauthorized disclosure and modification of the information at rest' (STIG only) |
| 20.62 | Ensure 'Telnet Client is not installed' (STIG only) |
| 20.63 | Ensure 'Temporary user accounts must be automatically removed or disabled after 72 hours' (STIG only) |
| 20.64 | Ensure 'TFTP Client' is 'not installed' (STIG only) |
| 20.65 | Ensure 'The system must have the Roles and Features required for it documented' (STIG only) |
| 20.66 | Ensure 'The system uses a host-based intrusion detection or prevention system' (STIG only) |
| 20.67 | Ensure 'The system uses an anti-virus program' (STIG only) |
| 20.68 | Ensure 'Unified Extensible Firmware Interface (UEFI) firmware must be configured and run in UEFI mode, not Legacy BIOS' (STIG only) |
| 20.69 | Ensure 'US DoD CCEB Interoperability Root CA cross- certificates' are installed in the 'Untrusted Certificates Store' on unclassified systems (STIG only) |
| 20.70 | Ensure 'Users with Administrative privileges have separate accounts for administrative duties and normal operational tasks' (STIG only) |
| 20.71 | Ensure 'Windows PowerShell 2.0' is 'not installed' (STIG only) |

</details>
