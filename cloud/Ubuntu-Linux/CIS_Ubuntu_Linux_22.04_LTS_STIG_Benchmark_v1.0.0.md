# Cloud deployment notes: CIS Ubuntu Linux 22.04 LTS STIG Benchmark v1.0.0

How to apply this benchmark on **AWS, Azure and Google Cloud** VMs: which recommendations apply as written, which need cloud-specific settings, and which conflict with a cloud feature. Read [the cloud guide](../README.md) first for the statuses, the hardening workflow and the platform reference.

Source: [`extracted/Ubuntu-Linux/CIS_Ubuntu_Linux_22.04_LTS_STIG_Benchmark_v1.0.0`](../../extracted/Ubuntu-Linux/CIS_Ubuntu_Linux_22.04_LTS_STIG_Benchmark_v1.0.0/README.md) · 179 recommendations · machine-readable: [`CIS_Ubuntu_Linux_22.04_LTS_STIG_Benchmark_v1.0.0.json`](CIS_Ubuntu_Linux_22.04_LTS_STIG_Benchmark_v1.0.0.json)

| Status | AWS | Azure | Google Cloud |
|---|---|---|---|
| **Conditional**: apply unless the workload condition is true | 1 | 1 | 1 |
| **Image/launch**: do at image build / instance launch | 1 | 1 | 1 |
| **Adjust**: apply with cloud-specific settings | 30 | 30 | 30 |
| **N/A**: the hardware/component does not exist on cloud VMs; harmless to apply | 6 | 6 | 6 |
| **Apply**: apply as written | 141 | 141 | 141 |

## Workload conditions

`Conditional` recommendations depend on what the server does. Set these variables per host group in the Ansible inventory:

| Condition | Ansible variable |
|---|---|
| Admins log in with SSH keys only and have no password (the cloud default) | `cis_admins_have_passwords: false` |

## Recommendations that need attention on cloud

| ID | Title | AWS | Azure | GCP | Rule |
|---|---|---|---|---|---|
| 1.2 | UBTU-22-212010: The operating system, when booted, must require authentication upon booting into single-user and maintenance modes. | Adjust | Adjust | Adjust | [Root password, single-user mode and bootloader password](#root-recovery) |
| 1.47 | UBTU-22-251015: The operating system must enable and run the Uncomplicated Firewall (ufw). | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 1.48 | UBTU-22-251020: The operating system must have an application firewall enabled. | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 1.49 | UBTU-22-251025: The operating system must configure the Uncomplicated Firewall (ufw) to rate-limit impacted network interfaces. | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 1.51 | UBTU-22-252010: The operating system must, for networked systems, compare internal information system clocks at least every 24 hours with a server synchronized to one of the redundant United States Naval Observatory (USNO) time servers, or a time server designated for the appropriate DOD network (NIPRNet/SIPRNet), and/or the Global Positioning System (GPS). | Adjust | Adjust | Adjust | [Time synchronization server](#time-sync) |
| 1.52 | UBTU-22-252015: The operating system must synchronize internal information system clocks to the authoritative time source when the time difference is greater than one second. | Adjust | Adjust | Adjust | [Time synchronization server](#time-sync) |
| 1.58 | UBTU-22-255025: The operating system must not allow unattended or automatic login via SSH. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.59 | UBTU-22-255030: The operating system must be configured so that all network connections associated with SSH traffic terminate after becoming unresponsive. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.60 | UBTU-22-255035: The operating system must be configured so that all network connections associated with SSH traffic are terminated after 10 minutes of becoming unresponsive. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.62 | UBTU-22-255045: The operating system SSH daemon must prevent remote hosts from connecting to the proxy display. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.63 | UBTU-22-255050: The operating system must configure the SSH daemon to use FIPS 140-3-approved ciphers to prevent the unauthorized disclosure of information and/or detect changes to information during transmission. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.64 | UBTU-22-255055: The operating system must configure the SSH daemon to use Message Authentication Codes (MACs) employing FIPS 140-3-approved cryptographic hashes to prevent the unauthorized disclosure of information and/or detect changes to information during transmission. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.65 | UBTU-22-255060: The operating system SSH server must be configured to use only FIPS-validated key exchange algorithms. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.67 | UBTU-22-271010: The operating system must enable the graphical user logon banner to display the Standard Mandatory DOD Notice and Consent Banner before granting local access to the system via a graphical user logon. | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.68 | UBTU-22-271015: The operating system must display the Standard Mandatory DOD Notice and Consent Banner before granting local access to the system via a graphical user logon. | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.70 | UBTU-22-271025: The operating system must initiate a graphical session lock after 15 minutes of inactivity. | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.71 | UBTU-22-271030: The operating system must disable the x86 Ctrl-Alt-Delete key sequence if a graphical user interface is installed. | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.72 | UBTU-22-291010: The operating system must disable automatic mounting of Universal Serial Bus (USB) mass storage driver. | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.73 | UBTU-22-291015: The operating system must disable all wireless network adapters. | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.77 | UBTU-22-411030: The operating system must enforce a 60-day maximum password lifetime restriction. Passwords for new users must have a 60-day maximum password lifetime restriction. | Adjust | Adjust | Adjust | [Password expiry and inactivity for key-only cloud users](#password-aging) |
| 1.78 | UBTU-22-411035: The operating system must disable account identifiers (individuals, groups, roles, and devices) after 35 days of inactivity. | Adjust | Adjust | Adjust | [Password expiry and inactivity for key-only cloud users](#password-aging) |
| 1.88 | UBTU-22-432010: The operating system must require users to reauthenticate for privilege escalation or when changing roles. | Conditional | Conditional | Conditional | [sudo password requirement (NOPASSWD)](#sudo-password) |
| 1.102 | UBTU-22-612010: The operating system must implement multifactor authentication for remote access to privileged accounts in such a way that one of the factors is provided by a device separate from the system gaining access. | Adjust | Adjust | Adjust | [Smart card / multifactor login (STIG)](#mfa-smartcard) |
| 1.103 | UBTU-22-612015: The operating system must accept personal identity verification (PIV) credentials. | Adjust | Adjust | Adjust | [Smart card / multifactor login (STIG)](#mfa-smartcard) |
| 1.104 | UBTU-22-612020: The operating system must implement smart card logins for multifactor authentication for local and network access to privileged and nonprivileged accounts. | Adjust | Adjust | Adjust | [Smart card / multifactor login (STIG)](#mfa-smartcard) |
| 1.105 | UBTU-22-612025: The operating system must electronically verify personal identity verification (PIV) credentials. | Adjust | Adjust | Adjust | [Smart card / multifactor login (STIG)](#mfa-smartcard) |
| 1.111 | UBTU-22-651010: The operating system must use a file integrity tool to verify correct operation of all security functions. | Adjust | Adjust | Adjust | [AIDE file integrity](#aide) |
| 1.112 | UBTU-22-651015: The operating system must configure AIDE to perform file integrity checking on the file system. | Adjust | Adjust | Adjust | [AIDE file integrity](#aide) |
| 1.113 | UBTU-22-651020: The operating system must notify designated personnel if baseline configurations are changed in an unauthorized manner. The file integrity tool must notify the system administrator when changes to the baseline configuration or anomalies in the operation of any security functions are discovered. | Adjust | Adjust | Adjust | [AIDE file integrity](#aide) |
| 1.114 | UBTU-22-651025: The operating system must be configured so that the script that runs each 30 days or less to check file integrity is the default. | Adjust | Adjust | Adjust | [AIDE file integrity](#aide) |
| 1.115 | UBTU-22-651030: The operating system must use cryptographic mechanisms to protect the integrity of audit tools. | Adjust | Adjust | Adjust | [AIDE file integrity](#aide) |
| 1.116 | UBTU-22-651035: The operating system must have a crontab script running weekly to offload audit events of standalone systems. | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 1.121 | UBTU-22-653020: The operating system audit event multiplexor must be configured to offload audit logs onto a different system from the system being audited. | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 1.122 | UBTU-22-653025: The operating system must alert the information system security officer (ISSO) and system administrator (SA) in the event of an audit processing failure. | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 1.123 | UBTU-22-653030: The operating system must shut down by default upon audit failure. | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 1.124 | UBTU-22-653035: The operating system must allocate audit record storage capacity to store at least one weeks' worth of audit records, when audit records are not immediately sent to a central audit record storage facility. | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 1.125 | UBTU-22-653040: The operating system must immediately notify the system administrator (SA) and information system security officer (ISSO) when the audit record storage volume reaches 25 percent remaining of the allocated capacity. | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 1.179 | UBTU-22-671010: The operating system must implement NIST FIPS-validated cryptography to protect classified information and for the following: To provision digital signatures, to generate cryptographic hashes, and to protect unclassified information requiring confidentiality and cryptographic protection in accordance with applicable federal laws, Executive Orders, directives, policies, regulations, and standards. | Image/launch | Image/launch | Image/launch | [FIPS mode](#fips) |

## What to do, by rule

### Host firewall policy (firewalld / nftables / iptables / ufw)

<a id="host-firewall"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** A default-deny host firewall that does not allow the cloud platform endpoints and the management path cuts off SSH, the instance agents, DNS and time sync. Container runtimes and kube-proxy write their own iptables/nftables rules, which 'flush' controls remove.

**How:**

- Allow the management path before switching to default deny: SSH from the admin/bastion ranges (EC2 Instance Connect, Azure Bastion subnet, GCP IAP 35.235.240.0/20), or rely on SSM Session Manager / Azure Run Command / serial console.
- Allow outbound to the platform endpoints (see the endpoint table in cloud/README.md): instance metadata 169.254.169.254, DHCP (UDP 67/68), DNS and NTP.
- AWS: also 169.254.169.123 (time), 169.254.169.253 (DNS) and HTTPS to SSM/CloudWatch endpoints. Azure: 168.63.129.16 (WireServer: agent, DNS, health probes; TCP 80/32526, UDP/TCP 53). GCP: health-check ranges 35.191.0.0/16 and 130.211.0.0/22 inbound for load balancers.
- Container hosts: do not flush rules managed by Docker/kube-proxy/the CNI; use the security group / NSG / VPC firewall plus Kubernetes network policies, and record the exception.
- Security groups, NSGs and VPC firewall rules are the first network layer; the host firewall is defence in depth, not a replacement.

Recommendations: 1.47, 1.48, 1.49

### Time synchronization server

<a id="time-sync"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Each cloud provides a local, highly available time source; CIS asks for an 'authorized' server.

**How:**

- AWS: Amazon Time Sync Service `server 169.254.169.123 prefer iburst` (IPv6 fd00:ec2::123); on instances with the PTP hardware clock add `refclock PHC /dev/ptp0 poll 0 delay 0.000010 prefer` (CIS AL2023 mentions this). Amazon Linux ships this by default.
- Azure: use the host clock through PTP: `refclock PHC /dev/ptp_hyperv poll 3 dpoll -2 offset 0` (Azure images ship it); NTP servers as a second source.
- Google Cloud: `server metadata.google.internal iburst` (169.254.169.254).
- Put the provider source in the authorized-timeserver list the CIS audit checks.

Recommendations: 1.51, 1.52

### sshd settings and cloud-init

<a id="sshd-config"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** cloud-init writes sshd settings at first boot (e.g. /etc/ssh/sshd_config.d/50-cloud-init.conf with PasswordAuthentication) and sshd uses the first value it reads for a keyword, so a CIS value written later in the files is ignored.

**How:**

- Write the CIS sshd settings to a drop-in that is read first, e.g. `/etc/ssh/sshd_config.d/00-cis.conf` (the `Include` line must be at the top of sshd_config), or above the Include line; check the effective value with `sshd -T`.
- Set the matching cloud-init options so they do not fight the hardening: `ssh_pwauth: false`, `disable_root: true`.
- Keep the provider login paths working: EC2 Instance Connect and GCP OS Login add an `AuthorizedKeysCommand`; Azure and GCP agents manage `authorized_keys`.

Recommendations: 1.58, 1.59, 1.60, 1.62, 1.63, 1.64, 1.65

### sudo password requirement (NOPASSWD)

<a id="sudo-password"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Admins log in with SSH keys only and have no password (the cloud default) (`cis_admins_have_passwords: false`)

**Why:** Cloud default users log in with SSH keys, have no password and get passwordless sudo from the platform: /etc/sudoers.d/90-cloud-init-users (ec2-user, ubuntu, ...), /etc/sudoers.d/ssm-agent-users (SSM Session Manager), the google-sudoers group / OS Login admin role. Removing NOPASSWD leaves nobody able to use sudo, and Ansible `become` fails.

**How:**

- Either give the admin accounts passwords (stored in Secrets Manager / Key Vault / Secret Manager) and pass them to Ansible as `ansible_become_password`, then remove NOPASSWD;
- or keep NOPASSWD for one automation/admin group, remove it everywhere else, and record the exception. Do this in the image and re-check after first boot, because cloud-init writes its sudoers file when it creates the user.

Recommendations: 1.88

### Password expiry and inactivity for key-only cloud users

<a id="password-aging"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** cloud-init and the guest agents create users with useradd, so they get PASS_MAX_DAYS and the inactivity lock from login.defs / useradd defaults. When that (unused) password ages out, PAM's account check refuses or forces a password change even for SSH-key logins (CIS AL2023 notes this for ec2-user).

**How:**

- Apply the policy to accounts that have passwords. For key-only users keep the password field locked (`!` or `*`) and clear the aging: `chage -M 99999 -I -1 <user>`; the CIS audit only checks accounts with a password hash.
- Or give these users passwords and include them in normal rotation.

Recommendations: 1.77, 1.78

### Root password, single-user mode and bootloader password

<a id="root-recovery"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud images ship with root locked; the serial console (EC2 Serial Console, Azure Serial Console, GCP serial port) is the recovery path, and emergency mode then needs the root password and GRUB editing needs the bootloader password.

**How:**

- Generate a unique root and GRUB password per image or instance, store them in Secrets Manager / Key Vault / Secret Manager, and document the break-glass procedure.
- Keep the provider console arguments on the kernel command line (e.g. console=ttyS0) when editing GRUB.

Recommendations: 1.2

### auditd action when the disk is full

<a id="audit-disk-full"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** `single` or `halt` on a full audit disk makes a cloud instance unreachable or stopped (an Auto Scaling group then replaces it), and `keep_logs` fills the disk.

**How:**

- Give /var/log/audit its own volume (see separate-volumes), alarm on its free space, and ship audit logs off the instance (CloudWatch agent, Azure Monitor Agent, Google Ops Agent, or rsyslog/audisp-remote).
- Then decide per risk: keep the CIS values (accepting the outage) or use `SYSLOG`/`SUSPEND` with alerting, and record the decision.

Recommendations: 1.122, 1.123, 1.124, 1.125

### Remote log host / log off-loading

<a id="remote-logging"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** On cloud the usual collector is the provider's log service, which CIS checks do not recognise.

**How:**

- Either point rsyslog / systemd-journal-upload / audisp at your central collector (as CIS checks), or use CloudWatch agent / Azure Monitor Agent / Google Ops Agent and record it as the compensating control.
- Allow the collector endpoint in the host firewall.

Recommendations: 1.116, 1.121

### AIDE file integrity

<a id="aide"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** A database built in the image does not match the instance after cloud-init and the agents change files on first boot; agent updates then raise alerts every day.

**How:**

- Initialise the database after first boot (or re-baseline it) and exclude paths the platform changes: /var/lib/cloud, /var/log, /var/lib/amazon/ssm, /var/lib/waagent, /var/lib/google, /etc/sudoers.d/90-cloud-init-users.
- Run the check off-peak: on burstable instances (t3, B-series, e2) a full scan uses CPU credits. Send the report to your log service.

Recommendations: 1.111, 1.112, 1.113, 1.114, 1.115

### FIPS mode

<a id="fips"></a>AWS: **Image/launch** · Azure: **Image/launch** · Google Cloud: **Image/launch**

**Why:** FIPS mode must be enabled before keys are generated and needs a reboot.

**How:**

- Use the provider's FIPS images or enable FIPS at image build (`fips-mode-setup --enable`, reboot), then use the provider's FIPS endpoints for API calls.

Recommendations: 1.179

### Smart card / multifactor login (STIG)

<a id="mfa-smartcard"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud VMs have no smart card reader on a console; administrators reach them over SSH, the agent shell or the serial console.

**How:**

- Put the multifactor step in front of the VM: IAM Identity Center/IAM with MFA for SSM Session Manager and EC2 Instance Connect, Microsoft Entra ID login with MFA (Conditional Access) on Azure, OS Login with 2-step verification on Google Cloud; or SSH certificates from a CA that requires MFA.
- Install the PIV/PKCS#11 packages only where users really sign in with smart cards (VDI), and record the compensating control elsewhere.

Recommendations: 1.102, 1.103, 1.104, 1.105

### Hardware that cloud VMs do not have

<a id="no-hardware"></a>AWS: **N/A** · Azure: **N/A** · Google Cloud: **N/A**

**Why:** Cloud VMs have no Wi-Fi, Bluetooth or USB devices and server images have no desktop.

**How:**

- Harmless to apply; the audit passes because the component is absent.

Recommendations: 1.67, 1.68, 1.70, 1.71, 1.72, 1.73

## Recommendations that apply as written (141)

No cloud-specific handling is needed for these on AWS, Azure or Google Cloud.

<details><summary>Show the list</summary>

| ID | Title |
|---|---|
| 1.1 | UBTU-22-211015: The operating system must disable the x86 Ctrl-Alt-Delete key sequence. |
| 1.3 | UBTU-22-212015: The operating system must initiate session audits at system startup. |
| 1.4 | UBTU-22-213010: The operating system must restrict access to the kernel message buffer. |
| 1.5 | UBTU-22-213015: The operating system must disable kernel core dumps so that it can fail to a secure state if system initialization fails, shutdown fails or aborts fail. |
| 1.6 | UBTU-22-213020: The operating system must implement address space layout randomization to protect its memory from unauthorized code execution. |
| 1.7 | UBTU-22-213025: The operating system must implement nonexecutable data to protect its memory from unauthorized code execution. |
| 1.8 | UBTU-22-214010: The operating system must be configured so that the Advance Package Tool (APT) prevents the installation of patches, service packs, device drivers, or operating system components witho |
| 1.9 | UBTU-22-214015: The operating system must be configured so that the Advance Package Tool (APT) removes all software components after updated versions have been installed. |
| 1.10 | UBTU-22-215010: The operating system must have the "libpam-pwquality" package installed. |
| 1.11 | UBTU-22-215015: The operating system must have the "chrony" package installed. |
| 1.12 | UBTU-22-215020: The operating system must not have the "systemd-timesyncd" package installed. |
| 1.13 | UBTU-22-215025: The operating system must not have the "ntp" package installed. |
| 1.14 | UBTU-22-215030: The operating system must not have the "rsh-server" package installed. |
| 1.15 | UBTU-22-215035: The operating system must not have the "telnet" package installed. |
| 1.16 | UBTU-22-231010: The operating system must implement cryptographic mechanisms to prevent unauthorized disclosure and modification of all information that requires protection at rest. |
| 1.17 | UBTU-22-232010: The operating system must have directories that contain system commands set to a mode of "755" or less permissive. |
| 1.18 | UBTU-22-232015: The operating system must have system commands set to a mode of "755" or less permissive. |
| 1.19 | UBTU-22-232020: The operating system library files must have mode "755" or less permissive. |
| 1.20 | UBTU-22-232025: The operating system must configure the "/var/log" directory to have mode "755" or less permissive. |
| 1.21 | UBTU-22-232026: The operating system must generate error messages that provide information necessary for corrective actions without revealing information that could be exploited by adversaries. |
| 1.22 | UBTU-22-232027: The operating system must generate system journal entries without revealing information that could be exploited by adversaries. |
| 1.23 | UBTU-22-232030: The operating system must configure "/var/log/syslog" file with mode "640" or less permissive. |
| 1.24 | UBTU-22-232035: The operating system must configure audit tools with a mode of "755" or less permissive. |
| 1.25 | UBTU-22-232040: The operating system must have directories that contain system commands owned by "root". |
| 1.26 | UBTU-22-232045: The operating system must have directories that contain system commands group-owned by "root". |
| 1.27 | UBTU-22-232050: The operating system must have system commands owned by "root" or a system account. |
| 1.28 | UBTU-22-232055: The operating system must have system commands group-owned by "root" or a system account. |
| 1.29 | UBTU-22-232060: The operating system library directories must be owned by "root". |
| 1.30 | UBTU-22-232065: The operating system library directories must be group-owned by "root". |
| 1.31 | UBTU-22-232070: The operating system library files must be owned by "root". |
| 1.32 | UBTU-22-232075: The operating system library files must be group-owned by "root". |
| 1.33 | UBTU-22-232080: The operating system must configure the directories used by the system journal to be owned by "root". |
| 1.34 | UBTU-22-232085: The operating system must configure the directories used by the system journal to be group-owned by "systemd-journal". |
| 1.35 | UBTU-22-232090: The operating system must configure the files used by the system journal to be owned by "root". |
| 1.36 | UBTU-22-232095: The operating system must configure the files used by the system journal to be group-owned by "systemd-journal". |
| 1.37 | UBTU-22-232100: The operating system must be configured so that the "journalctl" command is owned by "root". |
| 1.38 | UBTU-22-232105: The operating system must be configured so that the "journalctl" command is group-owned by "root". |
| 1.39 | UBTU-22-232110: The operating system must configure audit tools to be owned by "root". |
| 1.40 | UBTU-22-232120: The operating system must configure the "/var/log" directory to be owned by "root". |
| 1.41 | UBTU-22-232125: The operating system must configure the "/var/log" directory to be group-owned by "syslog". |
| 1.42 | UBTU-22-232130: The operating system must configure "/var/log/syslog" file to be owned by "syslog". |
| 1.43 | UBTU-22-232135: The operating system must configure the "/var/log/syslog" file to be group-owned by "adm". |
| 1.44 | UBTU-22-232140: The operating system must be configured so that the "journalctl" command is not accessible by unauthorized users. |
| 1.45 | UBTU-22-232145: The operating system must set a sticky bit on all public directories to prevent unauthorized and unintended information transferred via shared system resources. |
| 1.46 | UBTU-22-251010: The operating system must have an application firewall installed in order to control remote access methods. |
| 1.50 | UBTU-22-251030: The operating system must be configured to prohibit or restrict the use of functions, ports, protocols, and/or services, as defined in the PPSM CAL and vulnerability assessments. |
| 1.53 | UBTU-22-252020: The operating system must record time stamps for audit records that can be mapped to Coordinated Universal Time (UTC). |
| 1.54 | UBTU-22-253010: The operating system must be configured to use TCP syncookies. |
| 1.55 | UBTU-22-255010: The operating system must have SSH installed. |
| 1.56 | UBTU-22-255015: The operating system must use SSH to protect the confidentiality and integrity of transmitted information. |
| 1.57 | UBTU-22-255020: The operating system must display the Standard Mandatory DOD Notice and Consent Banner before granting any local or remote connection to the system. |
| 1.61 | UBTU-22-255040: The operating system must be configured so that remote X connections are disabled, unless to fulfill documented and validated mission requirements. |
| 1.66 | UBTU-22-255065: The operating system must use strong authenticators in establishing nonlocal maintenance and diagnostic sessions. |
| 1.69 | UBTU-22-271020: The operating system must retain a user's session lock until that user reestablishes access using established identification and authentication procedures. |
| 1.74 | UBTU-22-411010: The operating system must prevent direct login into the root account. |
| 1.75 | UBTU-22-411015: The operating system must uniquely identify interactive users. |
| 1.76 | UBTU-22-411025: The operating system must enforce 24 hours/one day as the minimum password lifetime. Passwords for new users must have a 24 hours/one day minimum password lifetime restriction. |
| 1.79 | UBTU-22-411040: The operating system must automatically expire temporary accounts within 72 hours. |
| 1.80 | UBTU-22-411045: The operating system must automatically lock an account until the locked account is released by an administrator when three unsuccessful logon attempts have been made. |
| 1.81 | UBTU-22-412010: The operating system must enforce a delay of at least four seconds between logon prompts following a failed logon attempt. |
| 1.82 | UBTU-22-412020: The operating system must limit the number of concurrent sessions to ten for all accounts and/or account types. |
| 1.83 | UBTU-22-412025: The operating system must allow users to directly initiate a session lock for all connection types. |
| 1.84 | UBTU-22-412030: The operating system must automatically exit interactive command shell user sessions after 15 minutes of inactivity. |
| 1.85 | UBTU-22-412035: The operating system default filesystem permissions must be defined in such a way that all authenticated users can read and modify only their own files. |
| 1.86 | UBTU-22-431010: The operating system must have the "apparmor" package installed. |
| 1.87 | UBTU-22-431015: The operating system must be configured to use AppArmor. |
| 1.89 | UBTU-22-432015: The operating system must ensure only users who need access to security functions are part of sudo group. |
| 1.90 | UBTU-22-611010: The operating system must enforce password complexity by requiring at least one uppercase character be used. |
| 1.91 | UBTU-22-611015: The operating system must enforce password complexity by requiring at least one lowercase character be used. |
| 1.92 | UBTU-22-611020: The operating system must enforce password complexity by requiring that at least one numeric character be used. |
| 1.93 | UBTU-22-611025: The operating system must enforce password complexity by requiring that at least one special character be used. |
| 1.94 | UBTU-22-611030: The operating system must prevent the use of dictionary words for passwords. |
| 1.95 | UBTU-22-611035: The operating system must enforce a minimum 15-character password length. |
| 1.96 | UBTU-22-611040: The operating system must require the change of at least eight characters when passwords are changed. |
| 1.97 | UBTU-22-611045: The operating system must be configured so that when passwords are changed or new passwords are established, pwquality must be used. |
| 1.98 | UBTU-22-611055: The operating system must store only encrypted representations of passwords. |
| 1.99 | UBTU-22-611060: The operating system must not allow accounts configured with blank or null passwords. |
| 1.100 | UBTU-22-611065: The operating system must not have accounts configured with blank or null passwords. |
| 1.101 | UBTU-22-611070: The operating system must encrypt all stored passwords with a FIPS 140-3-approved cryptographic hashing algorithm. |
| 1.106 | UBTU-22-612030: The operating system, for PKI-based authentication, must validate certificates by constructing a certification path (which includes status information) to an accepted trust anchor. |
| 1.107 | UBTU-22-612035: The operating system for PKI-based authentication, must implement a local cache of revocation data in case of the inability to access revocation information via the network. |
| 1.108 | UBTU-22-612040: The operating system must map the authenticated identity to the user or group account for PKI-based authentication. |
| 1.109 | UBTU-22-631010: The operating system must use DOD PKI-established certificate authorities for verification of the establishment of protected sessions. |
| 1.110 | UBTU-22-631015: The operating system must be configured such that Pluggable Authentication Module (PAM) prohibits the use of cached authentications after one day. |
| 1.117 | UBTU-22-652010: The operating system must be configured to preserve log records from failure events. |
| 1.118 | UBTU-22-652015: The operating system must monitor remote access methods. |
| 1.119 | UBTU-22-653010: The operating system must have the "auditd" package installed. |
| 1.120 | UBTU-22-653015: The operating system must produce audit records and reports containing information to establish when, where, what type, the source, and the outcome for all DOD-defined auditable events |
| 1.126 | UBTU-22-653045: The operating system must be configured so that audit log files are not read- or write-accessible by unauthorized users. |
| 1.127 | UBTU-22-653050: The operating system must be configured to permit only authorized users ownership of the audit log files. |
| 1.128 | UBTU-22-653055: The operating system must permit only authorized groups ownership of the audit log files. |
| 1.129 | UBTU-22-653060: The operating system must be configured so that the audit log directory is not write-accessible by unauthorized users. |
| 1.130 | UBTU-22-653065: The operating system must be configured so that audit configuration files are not write-accessible by unauthorized users. |
| 1.131 | UBTU-22-653070: The operating system must permit only authorized accounts to own the audit configuration files. |
| 1.132 | UBTU-22-653075: The operating system must permit only authorized groups to own the audit configuration files. |
| 1.133 | UBTU-22-654010: The operating system must generate audit records for successful/unsuccessful uses of the apparmor_parser command. |
| 1.134 | UBTU-22-654015: The operating system must generate audit records for successful/unsuccessful uses of the chacl command. |
| 1.135 | UBTU-22-654020: The operating system must generate audit records for successful/unsuccessful uses of the chage command. |
| 1.136 | UBTU-22-654025: The operating system must generate audit records for successful/unsuccessful uses of the chcon command. |
| 1.137 | UBTU-22-654030: The operating system must generate audit records for successful/unsuccessful uses of the chfn command. |
| 1.138 | UBTU-22-654035: The operating system must generate audit records for successful/unsuccessful uses of the chsh command. |
| 1.139 | UBTU-22-654040: The operating system must generate audit records for successful/unsuccessful uses of the crontab command. |
| 1.140 | UBTU-22-654045: The operating system must generate audit records for successful/unsuccessful attempts to use the fdisk command. |
| 1.141 | UBTU-22-654050: The operating system must generate audit records for successful/unsuccessful uses of the gpasswd command. |
| 1.142 | UBTU-22-654055: The operating system must generate audit records for successful/unsuccessful attempts to use the kmod command. |
| 1.143 | UBTU-22-654060: The operating system must generate audit records for successful/unsuccessful attempts to use modprobe command. |
| 1.144 | UBTU-22-654065: The operating system must generate audit records for successful/unsuccessful uses of the mount command. |
| 1.145 | UBTU-22-654070: The operating system must generate audit records for successful/unsuccessful uses of the newgrp command. |
| 1.146 | UBTU-22-654075: The operating system must generate audit records for successful/unsuccessful uses of the pam_timestamp_check command. |
| 1.147 | UBTU-22-654080: The operating system must generate audit records for successful/unsuccessful uses of the passwd command. |
| 1.148 | UBTU-22-654085: The operating system must generate audit records for successful/unsuccessful uses of the setfacl command. |
| 1.149 | UBTU-22-654090: The operating system must generate audit records for successful/unsuccessful uses of the ssh-agent command. |
| 1.150 | UBTU-22-654095: The operating system must generate audit records for successful/unsuccessful uses of the ssh-keysign command. |
| 1.151 | UBTU-22-654100: The operating system must generate audit records for successful/unsuccessful uses of the su command. |
| 1.152 | UBTU-22-654105: The operating system LTS must generate audit records for successful/unsuccessful uses of the sudo command. |
| 1.153 | UBTU-22-654110: The operating system must generate audit records for successful/unsuccessful uses of the sudoedit command. |
| 1.154 | UBTU-22-654115: The operating system must generate audit records for successful/unsuccessful uses of the umount command. |
| 1.155 | UBTU-22-654120: The operating system must generate audit records for successful/unsuccessful uses of the unix_update command. |
| 1.156 | UBTU-22-654125: The operating system must generate audit records for successful/unsuccessful uses of the usermod command. |
| 1.157 | UBTU-22-654130: The operating system must generate audit records for all account creations, modifications, disabling, and termination events that affect /etc/group. |
| 1.158 | UBTU-22-654135: The operating system must generate audit records for all account creations, modifications, disabling, and termination events that affect /etc/gshadow. |
| 1.159 | UBTU-22-654140: The operating system must generate audit records for all account creations, modifications, disabling, and termination events that affect /etc/opasswd. |
| 1.160 | UBTU-22-654145: The operating system must generate audit records for all account creations, modifications, disabling, and termination events that affect /etc/passwd. |
| 1.161 | UBTU-22-654150: The operating system must generate audit records for all account creations, modifications, disabling, and termination events that affect /etc/shadow. |
| 1.162 | UBTU-22-654155: The operating system must generate audit records for successful/unsuccessful uses of the chmod, fchmod, and fchmodat system calls. |
| 1.163 | UBTU-22-654160: The operating system must generate audit records for successful/unsuccessful uses of the chown, fchown, fchownat, and lchown system calls. |
| 1.164 | UBTU-22-654165: The operating system must generate audit records for successful/unsuccessful uses of the creat, open, openat, open_by_handle_at, truncate, and ftruncate system calls. |
| 1.165 | UBTU-22-654170: The operating system must generate audit records for successful/unsuccessful uses of the delete_module system call. |
| 1.166 | UBTU-22-654175: The operating system must generate audit records for successful/unsuccessful uses of the init_module and finit_module system calls. |
| 1.167 | UBTU-22-654180: The operating system must generate audit records for any use of the setxattr, fsetxattr, lsetxattr, removexattr, fremovexattr, and lremovexattr system calls. |
| 1.168 | UBTU-22-654185: The operating system must generate audit records for any successful/unsuccessful use of unlink, unlinkat, rename, renameat, and rmdir system calls. |
| 1.169 | UBTU-22-654190: The operating system must generate audit records for all events that affect the systemd journal files. |
| 1.170 | UBTU-22-654195: The operating system must generate audit records for the /var/log/btmp file. |
| 1.171 | UBTU-22-654200: The operating system must generate audit records for the /var/log/wtmp file. |
| 1.172 | UBTU-22-654205: The operating system must generate audit records for the /var/run/utmp file. |
| 1.173 | UBTU-22-654210: The operating system must generate audit records for the use and modification of faillog file. |
| 1.174 | UBTU-22-654215: The operating system must generate audit records for the use and modification of the lastlog file. |
| 1.175 | UBTU-22-654220: The operating system must generate audit records when successful/unsuccessful attempts to modify the /etc/sudoers file occur. |
| 1.176 | UBTU-22-654225: The operating system must generate audit records when successful/unsuccessful attempts to modify the /etc/sudoers.d directory occur. |
| 1.177 | UBTU-22-654230: The operating system must prevent all software from executing at higher privilege levels than users executing the software and the audit system must be configured to audit the executio |
| 1.178 | UBTU-22-654235: The operating system must generate audit records for privileged activities, nonlocal maintenance, diagnostic sessions and other system-level access. |

</details>
