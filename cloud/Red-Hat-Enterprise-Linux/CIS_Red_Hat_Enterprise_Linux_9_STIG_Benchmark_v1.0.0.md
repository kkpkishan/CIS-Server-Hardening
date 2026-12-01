# Cloud deployment notes: CIS Red Hat Enterprise Linux 9 STIG Benchmark v1.0.0

How to apply this benchmark on **AWS, Azure and Google Cloud** VMs: which recommendations apply as written, which need cloud-specific settings, and which conflict with a cloud feature. Read [the cloud guide](../README.md) first for the statuses, the hardening workflow and the platform reference.

Source: [`extracted/Red-Hat-Enterprise-Linux/CIS_Red_Hat_Enterprise_Linux_9_STIG_Benchmark_v1.0.0`](../../extracted/Red-Hat-Enterprise-Linux/CIS_Red_Hat_Enterprise_Linux_9_STIG_Benchmark_v1.0.0/README.md) · 452 recommendations · machine-readable: [`CIS_Red_Hat_Enterprise_Linux_9_STIG_Benchmark_v1.0.0.json`](CIS_Red_Hat_Enterprise_Linux_9_STIG_Benchmark_v1.0.0.json)

| Status | AWS | Azure | Google Cloud |
|---|---|---|---|
| **Conditional**: apply unless the workload condition is true | 9 | 9 | 9 |
| **Image/launch**: do at image build / instance launch | 16 | 16 | 16 |
| **Adjust**: apply with cloud-specific settings | 73 | 73 | 73 |
| **N/A**: the hardware/component does not exist on cloud VMs; harmless to apply | 25 | 25 | 25 |
| **Apply**: apply as written | 329 | 329 | 329 |

## Workload conditions

`Conditional` recommendations depend on what the server does. Set these variables per host group in the Ansible inventory:

| Condition | Ansible variable |
|---|---|
| Runs containers or Kubernetes (Docker, containerd, EKS/AKS/GKE nodes) | `cis_container_host: true` |
| Uses IPv6 (dual-stack or IPv6-only subnet) | `cis_ipv6_enabled: true` |
| Admins log in with SSH keys only and have no password (the cloud default) | `cis_admins_have_passwords: false` |
| Has several network interfaces or asymmetric routing (secondary ENI / NIC) | `cis_multi_nic: true` |
| Routes or NATs traffic (NAT instance, VPN gateway, firewall appliance) | `cis_routes_traffic: true` |
| Mounts NFS shares (Amazon EFS, Azure Files NFS, Azure NetApp Files, Filestore) | `cis_uses_nfs: true` |

## Recommendations that need attention on cloud

| ID | Title | AWS | Azure | GCP | Rule |
|---|---|---|---|---|---|
| 1.1 | RHEL-09-171011: RHEL 9 must display the Standard Mandatory DOD Notice and Consent Banner before granting local or remote access to the system via a graphical user logon. | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.11 | RHEL-09-212010: RHEL 9 must require a boot loader superuser password. | Adjust | Adjust | Adjust | [Root password, single-user mode and bootloader password](#root-recovery) |
| 1.13 | RHEL-09-212020: RHEL 9 must require a unique superusers name upon booting into single-user and maintenance modes. | Adjust | Adjust | Adjust | [Root password, single-user mode and bootloader password](#root-recovery) |
| 1.20 | RHEL-09-212055: RHEL 9 must enable auditing of processes that start prior to the audit daemon. | Adjust | Adjust | Adjust | [Kernel boot parameters (audit=1, audit_backlog_limit, SELinux/AppArmor, ...)](#kernel-cmdline) |
| 1.52 | RHEL-09-215025: RHEL 9 must not have the nfs-utils package installed. | Conditional | Conditional | Conditional | [NFS client and rpcbind](#nfs-client) |
| 1.72 | RHEL-09-231020: RHEL 9 must use a separate file system for /var. | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.73 | RHEL-09-231025: RHEL 9 must use a separate file system for /var/log. | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.74 | RHEL-09-231030: RHEL 9 must use a separate file system for the system audit data path. | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.75 | RHEL-09-231035: RHEL 9 must use a separate file system for /var/tmp. | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.83 | RHEL-09-231080: RHEL 9 must prevent code from being executed on file systems that are used with removable media. | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.84 | RHEL-09-231085: RHEL 9 must prevent special devices on file systems that are used with removable media. | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.85 | RHEL-09-231090: RHEL 9 must prevent files with the setuid and setgid bit set from being executed on file systems that are used with removable media. | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.89 | RHEL-09-231110: RHEL 9 must mount /dev/shm with the nodev option. | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 1.90 | RHEL-09-231115: RHEL 9 must mount /dev/shm with the noexec option. | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 1.91 | RHEL-09-231120: RHEL 9 must mount /dev/shm with the nosuid option. | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 1.92 | RHEL-09-231125: RHEL 9 must mount /tmp with the nodev option. | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 1.93 | RHEL-09-231130: RHEL 9 must mount /tmp with the noexec option. | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 1.94 | RHEL-09-231135: RHEL 9 must mount /tmp with the nosuid option. | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 1.95 | RHEL-09-231140: RHEL 9 must mount /var with the nodev option. | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.96 | RHEL-09-231145: RHEL 9 must mount /var/log with the nodev option. | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.97 | RHEL-09-231150: RHEL 9 must mount /var/log with the noexec option. | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.98 | RHEL-09-231155: RHEL 9 must mount /var/log with the nosuid option. | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.99 | RHEL-09-231160: RHEL 9 must mount /var/log/audit with the nodev option. | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.100 | RHEL-09-231165: RHEL 9 must mount /var/log/audit with the noexec option. | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.101 | RHEL-09-231170: RHEL 9 must mount /var/log/audit with the nosuid option. | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.102 | RHEL-09-231175: RHEL 9 must mount /var/tmp with the nodev option. | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.103 | RHEL-09-231180: RHEL 9 must mount /var/tmp with the noexec option. | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.104 | RHEL-09-231185: RHEL 9 must mount /var/tmp with the nosuid option. | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.107 | RHEL-09-231200: RHEL 9 must prevent special devices on non-root local partitions. | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.164 | RHEL-09-251020: A RHEL 9 firewall must employ a deny-all, allow-by-exception policy for allowing connections to other systems. | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 1.171 | RHEL-09-252020: RHEL 9 must securely compare internal information system clocks at least every 24 hours. | Adjust | Adjust | Adjust | [Time synchronization server](#time-sync) |
| 1.174 | RHEL-09-252035: RHEL 9 systems using Domain Name Servers (DNS) resolution must have at least two name servers configured. | N/A | N/A | N/A | [Not applicable on cloud (CIS note)](#cis-cloud-na) |
| 1.187 | RHEL-09-253035: RHEL 9 must use reverse path filtering on all IPv4 interfaces. | Conditional | Conditional | Conditional | [Reverse path filtering](#rp-filter) |
| 1.195 | RHEL-09-253075: RHEL 9 must not enable IPv4 packet forwarding unless the system is a router. | Conditional | Conditional | Conditional | [IP forwarding](#ip-forwarding) |
| 1.196 | RHEL-09-254010: RHEL 9 must not accept router advertisements on all IPv6 interfaces. | Conditional | Conditional | Conditional | [IPv6 router advertisements](#ipv6-ra) |
| 1.199 | RHEL-09-254025: RHEL 9 must not enable IPv6 packet forwarding unless the system is a router. | Conditional | Conditional | Conditional | [IP forwarding](#ip-forwarding) |
| 1.200 | RHEL-09-254030: RHEL 9 must not accept router advertisements on all IPv6 interfaces by default. | Conditional | Conditional | Conditional | [IPv6 router advertisements](#ipv6-ra) |
| 1.205 | RHEL-09-255020: RHEL 9 must have the openssh-clients package installed. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.207 | RHEL-09-255030: RHEL 9 must log SSH connection attempts and failures to the server. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.208 | RHEL-09-255035: RHEL 9 SSHD must accept public key authentication. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.209 | RHEL-09-255040: RHEL 9 SSHD must not allow blank passwords. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.210 | RHEL-09-255045: RHEL 9 must not permit direct logons to the root account using remote access via SSH. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.211 | RHEL-09-255050: RHEL 9 must enable the Pluggable Authentication Module (PAM) interface for SSHD. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.212 | RHEL-09-255055: RHEL 9 SSH daemon must be configured to use system-wide crypto policies | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.213 | RHEL-09-255060: RHEL 9 must implement DOD-approved encryption ciphers to protect the confidentiality of SSH connections. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.214 | RHEL-09-255064: The RHEL 9 SSH client must be configured to use only DOD-approved encryption ciphers employing FIPS 140-3 validated cryptographic hash algorithms to protect the confidentiality of SSH client connections. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.215 | RHEL-09-255065: The RHEL 9 SSH server must be configured to use only DOD-approved encryption ciphers employing FIPS 140-3 validated cryptographic hash algorithms to protect the confidentiality of SSH server connections. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.216 | RHEL-09-255070: The RHEL 9 SSH client must be configured to use only DOD-approved Message Authentication Codes (MACs) employing FIPS 140-3 validated cryptographic hash algorithms to protect the confidentiality of SSH client connections. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.217 | RHEL-09-255075: The RHEL 9 SSH server must be configured to use only Message Authentication Codes (MACs) employing FIPS 140-3 validated cryptographic hash algorithms to protect the confidentiality of SSH server connections. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.218 | RHEL-09-255080: RHEL 9 must not allow a noncertificate trusted host SSH logon to the system. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.219 | RHEL-09-255085: RHEL 9 must not allow users to override SSH environment variables. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.220 | RHEL-09-255090: RHEL 9 must force a frequent session key renegotiation for SSH connections to the server. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.221 | RHEL-09-255095: RHEL 9 must be configured so that all network connections associated with SSH traffic terminate after becoming unresponsive. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.222 | RHEL-09-255100: RHEL 9 must be configured so that all network connections associated with SSH traffic are terminated after 10 minutes of becoming unresponsive. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.225 | RHEL-09-255115: RHEL 9 SSH server configuration files' permissions must not be modified. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.226 | RHEL-09-255120: RHEL 9 SSH private host key files must have mode 0640 or less permissive. | Adjust | Adjust | Adjust | [SSH host key files](#ssh-host-keys) |
| 1.227 | RHEL-09-255125: RHEL 9 SSH public host key files must have mode 0644 or less permissive. | Adjust | Adjust | Adjust | [SSH host key files](#ssh-host-keys) |
| 1.228 | RHEL-09-255130: RHEL 9 SSH daemon must not allow compression or must only allow compression after successful authentication. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.229 | RHEL-09-255135: RHEL 9 SSH daemon must not allow GSSAPI authentication. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.230 | RHEL-09-255140: RHEL 9 SSH daemon must not allow Kerberos authentication. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.231 | RHEL-09-255145: RHEL 9 SSH daemon must not allow rhosts authentication. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.232 | RHEL-09-255150: RHEL 9 SSH daemon must not allow known hosts authentication. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.233 | RHEL-09-255155: RHEL 9 SSH daemon must disable remote X connections for interactive users. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.234 | RHEL-09-255160: RHEL 9 SSH daemon must perform strict mode checking of home directory configuration files. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.235 | RHEL-09-255165: RHEL 9 SSH daemon must display the date and time of the last successful account logon upon an SSH logon. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.236 | RHEL-09-255175: RHEL 9 SSH daemon must prevent remote hosts from connecting to the proxy display. | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 1.237 | RHEL-09-271010: RHEL 9 must display the Standard Mandatory DOD Notice and Consent Banner before granting local or remote access to the system via a graphical user logon. | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.238 | RHEL-09-271015: RHEL 9 must prevent a user from overriding the banner-message-enable setting for the graphical user interface. | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.239 | RHEL-09-271020: RHEL 9 must disable the graphical user interface automount function unless required. | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.240 | RHEL-09-271025: RHEL 9 must prevent a user from overriding the disabling of the graphical user interface automount function. | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.241 | RHEL-09-271030: RHEL 9 must disable the graphical user interface autorun function unless required. | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.242 | RHEL-09-271035: RHEL 9 must prevent a user from overriding the disabling of the graphical user interface autorun function. | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.243 | RHEL-09-271040: RHEL 9 must not allow unattended or automatic logon via the graphical user interface. | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.244 | RHEL-09-271045: RHEL 9 must be able to initiate directly a session lock for all connection types using smart card when the smart card is removed. | Adjust | Adjust | Adjust | [Smart card / multifactor login (STIG)](#mfa-smartcard) |
| 1.245 | RHEL-09-271050: RHEL 9 must prevent a user from overriding the disabling of the graphical user smart card removal action. | Adjust | Adjust | Adjust | [Smart card / multifactor login (STIG)](#mfa-smartcard) |
| 1.247 | RHEL-09-271060: RHEL 9 must prevent a user from overriding the screensaver lock-enabled setting for the graphical user interface. | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.249 | RHEL-09-271070: RHEL 9 must prevent a user from overriding the session idle-delay setting for the graphical user interface. | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.250 | RHEL-09-271075: RHEL 9 must initiate a session lock for graphical user interfaces when the screensaver is activated. | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.251 | RHEL-09-271080: RHEL 9 must prevent a user from overriding the session lock-delay setting for the graphical user interface. | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.255 | RHEL-09-271100: RHEL 9 must prevent a user from overriding the disable-restart-buttons setting for the graphical user interface. | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.257 | RHEL-09-271110: RHEL 9 must prevent a user from overriding the Ctrl-Alt-Del sequence settings for the graphical user interface. | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.258 | RHEL-09-271115: RHEL 9 must disable the user list at logon for graphical user interfaces. | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.259 | RHEL-09-291010: RHEL 9 must be configured to disable USB mass storage. | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.260 | RHEL-09-291015: RHEL 9 must have the USBGuard package installed. | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.261 | RHEL-09-291020: RHEL 9 must have the USBGuard package enabled. | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.262 | RHEL-09-291025: RHEL 9 must enable Linux audit logging for the USBGuard daemon. | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.264 | RHEL-09-291035: RHEL 9 Bluetooth must be disabled. | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.265 | RHEL-09-291040: RHEL 9 wireless network adapters must be disabled. | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.266 | RHEL-09-411010: RHEL 9 user account passwords for new users or password changes must have a 60-day maximum password lifetime restriction in /etc/login.defs. | Adjust | Adjust | Adjust | [Password expiry and inactivity for key-only cloud users](#password-aging) |
| 1.267 | RHEL-09-411015: RHEL 9 user account passwords must have a 60-day maximum password lifetime restriction. | Adjust | Adjust | Adjust | [Password expiry and inactivity for key-only cloud users](#password-aging) |
| 1.274 | RHEL-09-411050: RHEL 9 must disable account identifiers (individuals, groups, roles, and devices) after 35 days of inactivity. | Adjust | Adjust | Adjust | [Password expiry and inactivity for key-only cloud users](#password-aging) |
| 1.306 | RHEL-09-432020: RHEL 9 must use the invoking user's password for privilege escalation when using "sudo". | Conditional | Conditional | Conditional | [sudo password requirement (NOPASSWD)](#sudo-password) |
| 1.307 | RHEL-09-432025: RHEL 9 must require users to reauthenticate for privilege escalation. | Conditional | Conditional | Conditional | [sudo password requirement (NOPASSWD)](#sudo-password) |
| 1.326 | RHEL-09-611085: RHEL 9 must require users to provide a password for privilege escalation. | Conditional | Conditional | Conditional | [sudo password requirement (NOPASSWD)](#sudo-password) |
| 1.339 | RHEL-09-611160: RHEL 9 must use the common access card (CAC) smart card driver. | Adjust | Adjust | Adjust | [Smart card / multifactor login (STIG)](#mfa-smartcard) |
| 1.340 | RHEL-09-611165: RHEL 9 must enable certificate based smart card authentication. | Adjust | Adjust | Adjust | [Smart card / multifactor login (STIG)](#mfa-smartcard) |
| 1.341 | RHEL-09-611170: RHEL 9 must implement certificate status checking for multifactor authentication. | Adjust | Adjust | Adjust | [Smart card / multifactor login (STIG)](#mfa-smartcard) |
| 1.344 | RHEL-09-611185: RHEL 9 must have the opensc package installed. | Adjust | Adjust | Adjust | [Smart card / multifactor login (STIG)](#mfa-smartcard) |
| 1.346 | RHEL-09-611195: RHEL 9 must require authentication to access emergency mode. | Adjust | Adjust | Adjust | [Root password, single-user mode and bootloader password](#root-recovery) |
| 1.347 | RHEL-09-611200: RHEL 9 must require authentication to access single-user mode. | Adjust | Adjust | Adjust | [Root password, single-user mode and bootloader password](#root-recovery) |
| 1.351 | RHEL-09-651010: RHEL 9 must have the AIDE package installed. | Adjust | Adjust | Adjust | [AIDE file integrity](#aide) |
| 1.353 | RHEL-09-651020: RHEL 9 must use a file integrity tool that is configured to use FIPS 140-3-approved cryptographic hashes for validating file contents and directories. | Adjust | Adjust | Adjust | [AIDE file integrity](#aide) |
| 1.354 | RHEL-09-651025: RHEL 9 must use cryptographic mechanisms to protect the integrity of audit tools. | Adjust | Adjust | Adjust | [AIDE file integrity](#aide) |
| 1.355 | RHEL-09-651030: RHEL 9 must be configured so that the file integrity tool verifies Access Control Lists (ACLs). | Adjust | Adjust | Adjust | [AIDE file integrity](#aide) |
| 1.356 | RHEL-09-651035: RHEL 9 must be configured so that the file integrity tool verifies extended attributes. | Adjust | Adjust | Adjust | [AIDE file integrity](#aide) |
| 1.358 | RHEL-09-652015: RHEL 9 must have the packages required for encrypting offloaded audit logs installed. | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 1.362 | RHEL-09-652040: RHEL 9 must authenticate the remote logging server for offloading audit logs via rsyslog. | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 1.363 | RHEL-09-652045: RHEL 9 must encrypt the transfer of audit records offloaded onto a different system or media from the system being audited via rsyslog. | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 1.364 | RHEL-09-652050: RHEL 9 must encrypt via the gtls driver the transfer of audit records offloaded onto a different system or media from the system being audited via rsyslog. | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 1.365 | RHEL-09-652055: RHEL 9 must be configured to forward audit records via TCP to a different system or media from the system being audited via rsyslog. | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 1.370 | RHEL-09-653025: RHEL 9 audit system must take appropriate action when the audit storage volume is full. | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 1.371 | RHEL-09-653030: RHEL 9 must allocate audit record storage capacity to store at least one week's worth of audit records. | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 1.372 | RHEL-09-653035: RHEL 9 must take action when allocated audit record storage volume reaches 75 percent of the repository maximum audit record storage capacity. | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 1.373 | RHEL-09-653040: RHEL 9 must notify the system administrator (SA) and information system security officer (ISSO) (at a minimum) when allocated audit record storage volume 75 percent utilization. | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 1.374 | RHEL-09-653045: RHEL 9 must take action when allocated audit record storage volume reaches 95 percent of the audit record storage capacity. | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 1.375 | RHEL-09-653050: RHEL 9 must take action when allocated audit record storage volume reaches 95 percent of the repository maximum audit record storage capacity. | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 1.377 | RHEL-09-653060: RHEL 9 must label all offloaded audit logs before sending them to the central log server. | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 1.378 | RHEL-09-653065: RHEL 9 must take appropriate action when the internal event queue is full. | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 1.379 | RHEL-09-653070: RHEL 9 System Administrator (SA) and/or information system security officer (ISSO) (at a minimum) must be alerted of an audit processing failure event. | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 1.389 | RHEL-09-653120: RHEL 9 must allocate an audit_backlog_limit of sufficient size to capture processes that start prior to the audit daemon. | Adjust | Adjust | Adjust | [Kernel boot parameters (audit=1, audit_backlog_limit, SELinux/AppArmor, ...)](#kernel-cmdline) |
| 1.390 | RHEL-09-653125: RHEL 9 must have mail aliases to notify the information system security officer (ISSO) and system administrator (SA) (at a minimum) in the event of an audit processing failure. | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 1.443 | RHEL-09-654265: RHEL 9 must take appropriate action when a critical audit processing failure occurs. | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 1.446 | RHEL-09-671010: RHEL 9 must enable FIPS mode. | Image/launch | Image/launch | Image/launch | [FIPS mode](#fips) |

## What to do, by rule

### /tmp and /dev/shm mounts and their options

<a id="tmp-shm-mount"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud images have a single root volume, so /tmp is usually a directory on `/`, not a partition. /dev/shm is always a tmpfs mount.

**How:**

- Mount /tmp as tmpfs with systemd: `systemctl enable tmp.mount` (copy it from /usr/share/systemd/tmp.mount on Debian/Ubuntu) and a drop-in `/etc/systemd/system/tmp.mount.d/options.conf` with `[Mount]` `Options=mode=1777,strictatime,nosuid,nodev,noexec,size=1G`. Check first with `findmnt /tmp`: some cloud images already mount /tmp as tmpfs and only need the options.
- tmpfs uses RAM: size it for small instances (t3.micro, B1s, e2-micro). For a large /tmp attach a data disk (EBS / Managed Disk / Persistent Disk) and mount it with `nofail`.
- /dev/shm: add `tmpfs /dev/shm tmpfs defaults,rw,nosuid,nodev,noexec,relatime 0 0` to /etc/fstab and `mount -o remount /dev/shm`.
- `noexec` on /tmp breaks installers and agents that run files from /tmp (the AWS CLI v2 installer, some vendor agents and package scriptlets): test them, and point them at another TMPDIR if needed. cloud-init user-data scripts run from /var/lib/cloud and are not affected.

Recommendations: 1.89, 1.90, 1.91, 1.92, 1.93, 1.94

### Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options

<a id="separate-volumes"></a>AWS: **Image/launch** · Azure: **Image/launch** · Google Cloud: **Image/launch**

**Why:** A running cloud instance has one root volume; the partitions cannot be created in place.

**How:**

- Build the golden image with an LVM layout (Packer, EC2 Image Builder, Azure Image Builder, a GCP image pipeline): one volume group on the root disk with logical volumes for /var, /var/tmp, /var/log, /var/log/audit and /home, mounted with the CIS options (`nodev,nosuid,noexec` as each control says).
- Or attach data disks at launch and let cloud-init (`disk_setup`, `fs_setup`, `mounts`) create and mount them. Use UUID or LABEL in /etc/fstab (NVMe device names change on Nitro instances) and `nofail,x-systemd.device-timeout=10` so the instance still boots if a volume is missing.
- Azure: never use the temporary resource disk (/mnt, /dev/sdb1) for these paths, it is wiped on redeploy. GCP: use /dev/disk/by-id/google-<disk-name>.
- Size /var/log/audit for your retention and alarm on disk use (CloudWatch, Azure Monitor, Cloud Monitoring).

Recommendations: 1.72, 1.73, 1.74, 1.75, 1.95, 1.96, 1.97, 1.98, 1.99, 1.100, 1.101, 1.102, 1.103, 1.104, 1.107

### IP forwarding

<a id="ip-forwarding"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Runs containers or Kubernetes (Docker, containerd, EKS/AKS/GKE nodes) (`cis_container_host: true`); or Routes or NATs traffic (NAT instance, VPN gateway, firewall appliance) (`cis_routes_traffic: true`)

**Why:** Kubernetes and Docker networking, NAT instances and VPN/firewall appliances need net.ipv4.ip_forward=1 (and IPv6 forwarding for IPv6 pods).

**How:**

- Container hosts and routing appliances: keep forwarding on and record the exception; the cloud's security groups / NSGs / VPC firewall rules and network policies carry the control.
- AWS: a NAT instance also needs source/destination check disabled on the ENI. Azure: IP forwarding must be enabled on the NIC. GCP: `canIpForward` on the instance.
- Other servers: apply as written.

Recommendations: 1.195, 1.199

### Reverse path filtering

<a id="rp-filter"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Has several network interfaces or asymmetric routing (secondary ENI / NIC) (`cis_multi_nic: true`); or Runs containers or Kubernetes (Docker, containerd, EKS/AKS/GKE nodes) (`cis_container_host: true`)

**Why:** Strict mode (1) drops replies that arrive on a different interface than the route back: instances with secondary ENIs/NICs and asymmetric routes, and Kubernetes nodes (the AWS VPC CNI sets eth0 to loose mode, rp_filter=2).

**How:**

- Multi-NIC instances and Kubernetes nodes: use loose mode `net.ipv4.conf.all.rp_filter = 2` (and the per-interface values the CNI sets); record that the CIS audit expects 1.
- Single-NIC servers: apply as written.

Recommendations: 1.187

### IPv6 router advertisements

<a id="ipv6-ra"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Uses IPv6 (dual-stack or IPv6-only subnet) (`cis_ipv6_enabled: true`)

**Why:** In cloud VPCs/VNets the IPv6 default route comes from router advertisements (CIS AL2023 notes that amazon-ec2-net-utils takes it from RAs); accept_ra=0 removes IPv6 routing.

**How:**

- IPv6 in use: keep accept_ra on the cloud interfaces (or configure static IPv6 routes) and record the exception.
- IPv4-only subnets: apply as written.

Recommendations: 1.196, 1.200

### Host firewall policy (firewalld / nftables / iptables / ufw)

<a id="host-firewall"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** A default-deny host firewall that does not allow the cloud platform endpoints and the management path cuts off SSH, the instance agents, DNS and time sync. Container runtimes and kube-proxy write their own iptables/nftables rules, which 'flush' controls remove.

**How:**

- Allow the management path before switching to default deny: SSH from the admin/bastion ranges (EC2 Instance Connect, Azure Bastion subnet, GCP IAP 35.235.240.0/20), or rely on SSM Session Manager / Azure Run Command / serial console.
- Allow outbound to the platform endpoints (see the endpoint table in cloud/README.md): instance metadata 169.254.169.254, DHCP (UDP 67/68), DNS and NTP.
- AWS: also 169.254.169.123 (time), 169.254.169.253 (DNS) and HTTPS to SSM/CloudWatch endpoints. Azure: 168.63.129.16 (WireServer: agent, DNS, health probes; TCP 80/32526, UDP/TCP 53). GCP: health-check ranges 35.191.0.0/16 and 130.211.0.0/22 inbound for load balancers.
- Container hosts: do not flush rules managed by Docker/kube-proxy/the CNI; use the security group / NSG / VPC firewall plus Kubernetes network policies, and record the exception.
- Security groups, NSGs and VPC firewall rules are the first network layer; the host firewall is defence in depth, not a replacement.

Recommendations: 1.164

### Time synchronization server

<a id="time-sync"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Each cloud provides a local, highly available time source; CIS asks for an 'authorized' server.

**How:**

- AWS: Amazon Time Sync Service `server 169.254.169.123 prefer iburst` (IPv6 fd00:ec2::123); on instances with the PTP hardware clock add `refclock PHC /dev/ptp0 poll 0 delay 0.000010 prefer` (CIS AL2023 mentions this). Amazon Linux ships this by default.
- Azure: use the host clock through PTP: `refclock PHC /dev/ptp_hyperv poll 3 dpoll -2 offset 0` (Azure images ship it); NTP servers as a second source.
- Google Cloud: `server metadata.google.internal iburst` (169.254.169.254).
- Put the provider source in the authorized-timeserver list the CIS audit checks.

Recommendations: 1.171

### sshd settings and cloud-init

<a id="sshd-config"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** cloud-init writes sshd settings at first boot (e.g. /etc/ssh/sshd_config.d/50-cloud-init.conf with PasswordAuthentication) and sshd uses the first value it reads for a keyword, so a CIS value written later in the files is ignored.

**How:**

- Write the CIS sshd settings to a drop-in that is read first, e.g. `/etc/ssh/sshd_config.d/00-cis.conf` (the `Include` line must be at the top of sshd_config), or above the Include line; check the effective value with `sshd -T`.
- Set the matching cloud-init options so they do not fight the hardening: `ssh_pwauth: false`, `disable_root: true`.
- Keep the provider login paths working: EC2 Instance Connect and GCP OS Login add an `AuthorizedKeysCommand`; Azure and GCP agents manage `authorized_keys`.

Recommendations: 1.205, 1.207, 1.208, 1.209, 1.210, 1.211, 1.212, 1.213, 1.214, 1.215, 1.216, 1.217, 1.218, 1.219, 1.220, 1.221, 1.222, 1.225, 1.228, 1.229, 1.230, 1.231, 1.232, 1.233, 1.234, 1.235, 1.236

### SSH host key files

<a id="ssh-host-keys"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** cloud-init deletes and regenerates SSH host keys on the first boot of every instance, so permissions set in the image are not what the running instance has.

**How:**

- Re-apply and audit these controls after first boot (Ansible from user-data, SSM State Manager, Azure Machine Configuration, GCP OS Config), not only at image build.

Recommendations: 1.226, 1.227

### sudo password requirement (NOPASSWD)

<a id="sudo-password"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Admins log in with SSH keys only and have no password (the cloud default) (`cis_admins_have_passwords: false`)

**Why:** Cloud default users log in with SSH keys, have no password and get passwordless sudo from the platform: /etc/sudoers.d/90-cloud-init-users (ec2-user, ubuntu, ...), /etc/sudoers.d/ssm-agent-users (SSM Session Manager), the google-sudoers group / OS Login admin role. Removing NOPASSWD leaves nobody able to use sudo, and Ansible `become` fails.

**How:**

- Either give the admin accounts passwords (stored in Secrets Manager / Key Vault / Secret Manager) and pass them to Ansible as `ansible_become_password`, then remove NOPASSWD;
- or keep NOPASSWD for one automation/admin group, remove it everywhere else, and record the exception. Do this in the image and re-check after first boot, because cloud-init writes its sudoers file when it creates the user.

Recommendations: 1.306, 1.307, 1.326

### Password expiry and inactivity for key-only cloud users

<a id="password-aging"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** cloud-init and the guest agents create users with useradd, so they get PASS_MAX_DAYS and the inactivity lock from login.defs / useradd defaults. When that (unused) password ages out, PAM's account check refuses or forces a password change even for SSH-key logins (CIS AL2023 notes this for ec2-user).

**How:**

- Apply the policy to accounts that have passwords. For key-only users keep the password field locked (`!` or `*`) and clear the aging: `chage -M 99999 -I -1 <user>`; the CIS audit only checks accounts with a password hash.
- Or give these users passwords and include them in normal rotation.

Recommendations: 1.266, 1.267, 1.274

### Root password, single-user mode and bootloader password

<a id="root-recovery"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud images ship with root locked; the serial console (EC2 Serial Console, Azure Serial Console, GCP serial port) is the recovery path, and emergency mode then needs the root password and GRUB editing needs the bootloader password.

**How:**

- Generate a unique root and GRUB password per image or instance, store them in Secrets Manager / Key Vault / Secret Manager, and document the break-glass procedure.
- Keep the provider console arguments on the kernel command line (e.g. console=ttyS0) when editing GRUB.

Recommendations: 1.11, 1.13, 1.346, 1.347

### Kernel boot parameters (audit=1, audit_backlog_limit, SELinux/AppArmor, ...)

<a id="kernel-cmdline"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud images add their own kernel arguments, and Ubuntu cloud images override GRUB_CMDLINE_LINUX_DEFAULT from /etc/default/grub.d/50-cloudimg-settings.cfg, so edits to /etc/default/grub alone have no effect there.

**How:**

- RHEL family / Amazon Linux: `grubby --update-kernel ALL --args 'audit=1 audit_backlog_limit=8192'`.
- Ubuntu/Debian cloud images: add a later file, e.g. /etc/default/grub.d/99-cis.cfg that appends to `GRUB_CMDLINE_LINUX`, then `update-grub`; keep the console arguments.
- Reboot and check /proc/cmdline. Bake it into the image so every instance boots with it.

Recommendations: 1.20, 1.389

### auditd action when the disk is full

<a id="audit-disk-full"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** `single` or `halt` on a full audit disk makes a cloud instance unreachable or stopped (an Auto Scaling group then replaces it), and `keep_logs` fills the disk.

**How:**

- Give /var/log/audit its own volume (see separate-volumes), alarm on its free space, and ship audit logs off the instance (CloudWatch agent, Azure Monitor Agent, Google Ops Agent, or rsyslog/audisp-remote).
- Then decide per risk: keep the CIS values (accepting the outage) or use `SYSLOG`/`SUSPEND` with alerting, and record the decision.

Recommendations: 1.370, 1.371, 1.372, 1.373, 1.374, 1.375, 1.378, 1.379, 1.390, 1.443

### Remote log host / log off-loading

<a id="remote-logging"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** On cloud the usual collector is the provider's log service, which CIS checks do not recognise.

**How:**

- Either point rsyslog / systemd-journal-upload / audisp at your central collector (as CIS checks), or use CloudWatch agent / Azure Monitor Agent / Google Ops Agent and record it as the compensating control.
- Allow the collector endpoint in the host firewall.

Recommendations: 1.358, 1.362, 1.363, 1.364, 1.365, 1.377

### AIDE file integrity

<a id="aide"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** A database built in the image does not match the instance after cloud-init and the agents change files on first boot; agent updates then raise alerts every day.

**How:**

- Initialise the database after first boot (or re-baseline it) and exclude paths the platform changes: /var/lib/cloud, /var/log, /var/lib/amazon/ssm, /var/lib/waagent, /var/lib/google, /etc/sudoers.d/90-cloud-init-users.
- Run the check off-peak: on burstable instances (t3, B-series, e2) a full scan uses CPU credits. Send the report to your log service.

Recommendations: 1.351, 1.353, 1.354, 1.355, 1.356

### NFS client and rpcbind

<a id="nfs-client"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Mounts NFS shares (Amazon EFS, Azure Files NFS, Azure NetApp Files, Filestore) (`cis_uses_nfs: true`)

**Why:** Amazon EFS (amazon-efs-utils), Azure Files NFS / Azure NetApp Files and Filestore mounts need the NFS client package; NFSv3 mounts (some Filestore and NetApp volumes) also need rpcbind for locking.

**How:**

- NFS clients: keep nfs-utils / nfs-common and mask only `nfs-server`; keep rpcbind only for NFSv3 mounts. Other servers: apply as written.

Recommendations: 1.52

### FIPS mode

<a id="fips"></a>AWS: **Image/launch** · Azure: **Image/launch** · Google Cloud: **Image/launch**

**Why:** FIPS mode must be enabled before keys are generated and needs a reboot.

**How:**

- Use the provider's FIPS images or enable FIPS at image build (`fips-mode-setup --enable`, reboot), then use the provider's FIPS endpoints for API calls.

Recommendations: 1.446

### Smart card / multifactor login (STIG)

<a id="mfa-smartcard"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud VMs have no smart card reader on a console; administrators reach them over SSH, the agent shell or the serial console.

**How:**

- Put the multifactor step in front of the VM: IAM Identity Center/IAM with MFA for SSM Session Manager and EC2 Instance Connect, Microsoft Entra ID login with MFA (Conditional Access) on Azure, OS Login with 2-step verification on Google Cloud; or SSH certificates from a CA that requires MFA.
- Install the PIV/PKCS#11 packages only where users really sign in with smart cards (VDI), and record the compensating control elsewhere.

Recommendations: 1.244, 1.245, 1.339, 1.340, 1.341, 1.344

### Hardware that cloud VMs do not have

<a id="no-hardware"></a>AWS: **N/A** · Azure: **N/A** · Google Cloud: **N/A**

**Why:** Cloud VMs have no Wi-Fi, Bluetooth or USB devices and server images have no desktop.

**How:**

- Harmless to apply; the audit passes because the component is absent.

Recommendations: 1.1, 1.83, 1.84, 1.85, 1.237, 1.238, 1.239, 1.240, 1.241, 1.242, 1.243, 1.247, 1.249, 1.250, 1.251, 1.255, 1.257, 1.258, 1.259, 1.260, 1.261, 1.262, 1.264, 1.265

### Not applicable on cloud (CIS note)

<a id="cis-cloud-na"></a>AWS: **N/A** · Azure: **N/A** · Google Cloud: **N/A**

**Why:** The benchmark itself marks the control Not Applicable when the cloud provides one highly available DNS address.

**How:**

- Use the provider resolver (AWS VPC+2 / 169.254.169.253, Azure 168.63.129.16, GCP 169.254.169.254).

Recommendations: 1.174

CIS's own cloud notes in these recommendations:

> **1.174:** Note: If the system is running in a cloud platform and the cloud provider gives a single, highly available IP address for DNS configuration, this control is Not Applicable.

## Recommendations that apply as written (329)

No cloud-specific handling is needed for these on AWS, Azure or Google Cloud.

<details><summary>Show the list</summary>

| ID | Title |
|---|---|
| 1.2 | RHEL-09-211010: RHEL 9 must be a vendor-supported release. |
| 1.3 | RHEL-09-211015: RHEL 9 vendor packaged system security patches and updates must be installed and up to date. |
| 1.4 | RHEL-09-211020: RHEL 9 must display the Standard Mandatory DOD Notice and Consent Banner before granting local or remote access to the system via a command line user logon. |
| 1.5 | RHEL-09-211030: The graphical display manager must not be the default target on RHEL 9 unless approved. |
| 1.6 | RHEL-09-211035: RHEL 9 must enable the hardware random number generator entropy gatherer service. |
| 1.7 | RHEL-09-211040: RHEL 9 systemd-journald service must be enabled. |
| 1.8 | RHEL-09-211045: The systemd Ctrl-Alt-Delete burst key sequence in RHEL 9 must be disabled. |
| 1.9 | RHEL-09-211050: The x86 Ctrl-Alt-Delete key sequence must be disabled on RHEL 9. |
| 1.10 | RHEL-09-211055: RHEL 9 debug-shell systemd service must be disabled. |
| 1.12 | RHEL-09-212015: RHEL 9 must disable the ability of systemd to spawn an interactive boot process. |
| 1.14 | RHEL-09-212025: RHEL 9 /boot/grub2/grub.cfg file must be group-owned by root. |
| 1.15 | RHEL-09-212030: RHEL 9 /boot/grub2/grub.cfg file must be owned by root. |
| 1.16 | RHEL-09-212035: RHEL 9 must disable virtual system calls. |
| 1.17 | RHEL-09-212040: RHEL 9 must clear the page allocator to prevent use-after-free attacks. |
| 1.18 | RHEL-09-212045: RHEL 9 must clear memory when it is freed to prevent use-after-free attacks. |
| 1.19 | RHEL-09-212050: RHEL 9 must enable mitigations against processor-based vulnerabilities. |
| 1.21 | RHEL-09-213010: RHEL 9 must restrict access to the kernel message buffer. |
| 1.22 | RHEL-09-213015: RHEL 9 must prevent kernel profiling by nonprivileged users. |
| 1.23 | RHEL-09-213020: RHEL 9 must prevent the loading of a new kernel for later execution. |
| 1.24 | RHEL-09-213025: RHEL 9 must restrict exposed kernel pointer addresses access. |
| 1.25 | RHEL-09-213030: RHEL 9 must enable kernel parameters to enforce discretionary access control on hardlinks. |
| 1.26 | RHEL-09-213035: RHEL 9 must enable kernel parameters to enforce discretionary access control on symlinks. |
| 1.27 | RHEL-09-213040: RHEL 9 must disable the kernel.core_pattern. |
| 1.28 | RHEL-09-213045: RHEL 9 must be configured to disable the Asynchronous Transfer Mode kernel module. |
| 1.29 | RHEL-09-213050: RHEL 9 must be configured to disable the Controller Area Network kernel module. |
| 1.30 | RHEL-09-213055: RHEL 9 must be configured to disable the FireWire kernel module. |
| 1.31 | RHEL-09-213060: RHEL 9 must disable the Stream Control Transmission Protocol (SCTP) kernel module. |
| 1.32 | RHEL-09-213065: RHEL 9 must disable the Transparent Inter Process Communication (TIPC) kernel module. |
| 1.33 | RHEL-09-213070: RHEL 9 must implement address space layout randomization (ASLR) to protect its memory from unauthorized code execution. |
| 1.34 | RHEL-09-213075: RHEL 9 must disable access to network bpf system call from nonprivileged processes. |
| 1.35 | RHEL-09-213080: RHEL 9 must restrict usage of ptrace to descendant processes. |
| 1.36 | RHEL-09-213085: RHEL 9 must disable core dump backtraces. |
| 1.37 | RHEL-09-213090: RHEL 9 must disable storing core dumps. |
| 1.38 | RHEL-09-213095: RHEL 9 must disable core dumps for all users. |
| 1.39 | RHEL-09-213100: RHEL 9 must disable acquiring, saving, and processing core dumps. |
| 1.40 | RHEL-09-213105: RHEL 9 must disable the use of user namespaces. |
| 1.41 | RHEL-09-213110: RHEL 9 must implement nonexecutable data to protect its memory from unauthorized code execution. |
| 1.42 | RHEL-09-213115: The kdump service on RHEL 9 must be disabled. |
| 1.43 | RHEL-09-214010: RHEL 9 must ensure cryptographic verification of vendor software packages. |
| 1.44 | RHEL-09-214015: RHEL 9 must check the GPG signature of software packages originating from external software repositories before installation. |
| 1.45 | RHEL-09-214020: RHEL 9 must check the GPG signature of locally installed software packages before installation. |
| 1.46 | RHEL-09-214025: RHEL 9 must have GPG signature verification enabled for all software repositories. |
| 1.47 | RHEL-09-214030: RHEL 9 must be configured so that the cryptographic hashes of system files match vendor values. |
| 1.48 | RHEL-09-214035: RHEL 9 must remove all software components after updated versions have been installed. |
| 1.49 | RHEL-09-215010: RHEL 9 subscription-manager package must be installed. |
| 1.50 | RHEL-09-215015: RHEL 9 must not have a File Transfer Protocol (FTP) server package installed. |
| 1.51 | RHEL-09-215020: RHEL 9 must not have the sendmail package installed. |
| 1.53 | RHEL-09-215030: RHEL 9 must not have the ypserv package installed. |
| 1.54 | RHEL-09-215035: RHEL 9 must not have the rsh-server package installed. |
| 1.55 | RHEL-09-215040: RHEL 9 must not have the telnet-server package installed. |
| 1.56 | RHEL-09-215045: RHEL 9 must not have the gssproxy package installed. |
| 1.57 | RHEL-09-215050: RHEL 9 must not have the iprutils package installed. |
| 1.58 | RHEL-09-215055: RHEL 9 must not have the tuned package installed. |
| 1.59 | RHEL-09-215060: RHEL 9 must not have a Trivial File Transfer Protocol (TFTP) server package installed. |
| 1.60 | RHEL-09-215065: RHEL 9 must not have the quagga package installed. |
| 1.61 | RHEL-09-215070: A graphical display manager must not be installed on RHEL 9 unless approved. |
| 1.62 | RHEL-09-215075: RHEL 9 must have the openssl-pkcs11 package installed. |
| 1.63 | RHEL-09-215080: RHEL 9 must have the gnutls-utils package installed. |
| 1.64 | RHEL-09-215085: RHEL 9 must have the nss-tools package installed. |
| 1.65 | RHEL-09-215090: RHEL 9 must have the rng-tools package installed. |
| 1.66 | RHEL-09-215095: RHEL 9 must have the s-nail package installed. |
| 1.67 | RHEL-09-215100: RHEL 9 must have the crypto-policies package installed. |
| 1.68 | RHEL-09-215101: RHEL 9 must have the Postfix package installed. |
| 1.69 | RHEL-09-215105: RHEL 9 must implement a FIPS 140-3 compliant systemwide cryptographic policy. |
| 1.70 | RHEL-09-231010: A separate RHEL 9 file system must be used for user home directories (such as /home or an equivalent). |
| 1.71 | RHEL-09-231015: RHEL 9 must use a separate file system for /tmp. |
| 1.76 | RHEL-09-231040: RHEL 9 file system automount function must be disabled unless required. |
| 1.77 | RHEL-09-231045: RHEL 9 must prevent device files from being interpreted on file systems that contain user home directories. |
| 1.78 | RHEL-09-231050: RHEL 9 must prevent files with the setuid and setgid bit set from being executed on file systems that contain user home directories. |
| 1.79 | RHEL-09-231055: RHEL 9 must prevent code from being executed on file systems that contain user home directories. |
| 1.80 | RHEL-09-231065: RHEL 9 must prevent special devices on file systems that are imported via Network File System (NFS). |
| 1.81 | RHEL-09-231070: RHEL 9 must prevent code from being executed on file systems that are imported via Network File System (NFS). |
| 1.82 | RHEL-09-231075: RHEL 9 must prevent files with the setuid and setgid bit set from being executed on file systems that are imported via Network File System (NFS). |
| 1.86 | RHEL-09-231095: RHEL 9 must mount /boot with the nodev option. |
| 1.87 | RHEL-09-231100: RHEL 9 must prevent files with the setuid and setgid bit set from being executed on the /boot directory. |
| 1.88 | RHEL-09-231105: RHEL 9 must prevent files with the setuid and setgid bit set from being executed on the /boot/efi directory. |
| 1.105 | RHEL-09-231190: RHEL 9 local disk partitions must implement cryptographic mechanisms to prevent unauthorized disclosure or modification of all information that requires at rest protection. |
| 1.106 | RHEL-09-231195: RHEL 9 must disable mounting of cramfs. |
| 1.108 | RHEL-09-232010: RHEL 9 system commands must have mode 755 or less permissive. |
| 1.109 | RHEL-09-232015: RHEL 9 library directories must have mode 755 or less permissive. |
| 1.110 | RHEL-09-232020: RHEL 9 library files must have mode 755 or less permissive. |
| 1.111 | RHEL-09-232025: RHEL 9 /var/log directory must have mode 0755 or less permissive. |
| 1.112 | RHEL-09-232030: RHEL 9 /var/log/messages file must have mode 0640 or less permissive. |
| 1.113 | RHEL-09-232035: RHEL 9 audit tools must have a mode of 0755 or less permissive. |
| 1.114 | RHEL-09-232040: RHEL 9 permissions of cron configuration files and directories must not be modified from the operating system defaults. |
| 1.115 | RHEL-09-232045: All RHEL 9 local initialization files must have mode 0740 or less permissive. |
| 1.116 | RHEL-09-232050: All RHEL 9 local interactive user home directories must have mode 0750 or less permissive. |
| 1.117 | RHEL-09-232055: RHEL 9 /etc/group file must have mode 0644 or less permissive to prevent unauthorized access. |
| 1.118 | RHEL-09-232060: RHEL 9 /etc/group- file must have mode 0644 or less permissive to prevent unauthorized access. |
| 1.119 | RHEL-09-232065: RHEL 9 /etc/gshadow file must have mode 0000 or less permissive to prevent unauthorized access. |
| 1.120 | RHEL-09-232070: RHEL 9 /etc/gshadow- file must have mode 0000 or less permissive to prevent unauthorized access. |
| 1.121 | RHEL-09-232075: RHEL 9 /etc/passwd file must have mode 0644 or less permissive to prevent unauthorized access. |
| 1.122 | RHEL-09-232080: RHEL 9 /etc/passwd- file must have mode 0644 or less permissive to prevent unauthorized access. |
| 1.123 | RHEL-09-232085: RHEL 9 /etc/shadow- file must have mode 0000 or less permissive to prevent unauthorized access. |
| 1.124 | RHEL-09-232090: RHEL 9 /etc/group file must be owned by root. |
| 1.125 | RHEL-09-232095: RHEL 9 /etc/group file must be group-owned by root. |
| 1.126 | RHEL-09-232100: RHEL 9 /etc/group- file must be owned by root. |
| 1.127 | RHEL-09-232103: RHEL 9 "/etc/audit/" must be owned by root. |
| 1.128 | RHEL-09-232104: RHEL 9 "/etc/audit/" must be group-owned by root. |
| 1.129 | RHEL-09-232105: RHEL 9 /etc/group- file must be group-owned by root. |
| 1.130 | RHEL-09-232110: RHEL 9 /etc/gshadow file must be owned by root. |
| 1.131 | RHEL-09-232115: RHEL 9 /etc/gshadow file must be group-owned by root. |
| 1.132 | RHEL-09-232120: RHEL 9 /etc/gshadow- file must be owned by root. |
| 1.133 | RHEL-09-232125: RHEL 9 /etc/gshadow- file must be group-owned by root. |
| 1.134 | RHEL-09-232130: RHEL 9 /etc/passwd file must be owned by root. |
| 1.135 | RHEL-09-232135: RHEL 9 /etc/passwd file must be group-owned by root. |
| 1.136 | RHEL-09-232140: RHEL 9 /etc/passwd- file must be owned by root. |
| 1.137 | RHEL-09-232145: RHEL 9 /etc/passwd- file must be group-owned by root. |
| 1.138 | RHEL-09-232150: RHEL 9 /etc/shadow file must be owned by root. |
| 1.139 | RHEL-09-232155: RHEL 9 /etc/shadow file must be group-owned by root. |
| 1.140 | RHEL-09-232160: RHEL 9 /etc/shadow- file must be owned by root. |
| 1.141 | RHEL-09-232165: RHEL 9 /etc/shadow- file must be group-owned by root. |
| 1.142 | RHEL-09-232170: RHEL 9 /var/log directory must be owned by root. |
| 1.143 | RHEL-09-232175: RHEL 9 /var/log directory must be group-owned by root. |
| 1.144 | RHEL-09-232180: RHEL 9 /var/log/messages file must be owned by root. |
| 1.145 | RHEL-09-232185: RHEL 9 /var/log/messages file must be group-owned by root. |
| 1.146 | RHEL-09-232190: RHEL 9 system commands must be owned by root. |
| 1.147 | RHEL-09-232195: RHEL 9 system commands must be group-owned by root or a system account. |
| 1.148 | RHEL-09-232200: RHEL 9 library files must be owned by root. |
| 1.149 | RHEL-09-232205: RHEL 9 library files must be group-owned by root or a system account. |
| 1.150 | RHEL-09-232210: RHEL 9 library directories must be owned by root. |
| 1.151 | RHEL-09-232215: RHEL 9 library directories must be group-owned by root or a system account. |
| 1.152 | RHEL-09-232220: RHEL 9 audit tools must be owned by root. |
| 1.153 | RHEL-09-232225: RHEL 9 audit tools must be group-owned by root. |
| 1.154 | RHEL-09-232230: RHEL 9 cron configuration files directory must be owned by root. |
| 1.155 | RHEL-09-232235: RHEL 9 cron configuration files directory must be group-owned by root. |
| 1.156 | RHEL-09-232240: All RHEL 9 world-writable directories must be owned by root, sys, bin, or an application user. |
| 1.157 | RHEL-09-232245: A sticky bit must be set on all RHEL 9 public directories. |
| 1.158 | RHEL-09-232250: All RHEL 9 local files and directories must have a valid group owner. |
| 1.159 | RHEL-09-232255: All RHEL 9 local files and directories must have a valid owner. |
| 1.160 | RHEL-09-232260: RHEL 9 must be configured so that all system device files are correctly labeled to prevent unauthorized modification. |
| 1.161 | RHEL-09-232270: RHEL 9 /etc/shadow file must have mode 0000 to prevent unauthorized access. |
| 1.162 | RHEL-09-251010: RHEL 9 must have the firewalld package installed. |
| 1.163 | RHEL-09-251015: The firewalld service on RHEL 9 must be active. |
| 1.165 | RHEL-09-251030: RHEL 9 must protect against or limit the effects of denial-of-service (DoS) attacks by ensuring rate-limiting measures on impacted network interfaces are implemented. |
| 1.166 | RHEL-09-251035: RHEL 9 must be configured to prohibit or restrict the use of functions, ports, protocols, and/or services, as defined in the Ports, Protocols, and Services Management (PPSM) Category A |
| 1.167 | RHEL-09-251040: RHEL 9 network interfaces must not be in promiscuous mode. |
| 1.168 | RHEL-09-251045: RHEL 9 must enable hardening for the Berkeley Packet Filter just-in-time compiler. |
| 1.169 | RHEL-09-252010: RHEL 9 must have the chrony package installed. |
| 1.170 | RHEL-09-252015: RHEL 9 chronyd service must be enabled. |
| 1.172 | RHEL-09-252025: RHEL 9 must disable the chrony daemon from acting as a server. |
| 1.173 | RHEL-09-252030: RHEL 9 must disable network management of the chrony daemon. |
| 1.175 | RHEL-09-252040: RHEL 9 must configure a DNS processing mode in Network Manager. |
| 1.176 | RHEL-09-252045: RHEL 9 must not have unauthorized IP tunnels configured. |
| 1.177 | RHEL-09-252050: RHEL 9 must be configured to prevent unrestricted mail relaying. |
| 1.178 | RHEL-09-252060: RHEL 9 must forward mail from postmaster to the root account using a postfix alias. |
| 1.179 | RHEL-09-252065: RHEL 9 libreswan package must be installed. |
| 1.180 | RHEL-09-252070: There must be no shosts.equiv files on RHEL 9. |
| 1.181 | RHEL-09-252075: There must be no .shosts files on RHEL 9. |
| 1.182 | RHEL-09-253010: RHEL 9 must be configured to use TCP syncookies. |
| 1.183 | RHEL-09-253015: RHEL 9 must ignore Internet Protocol version 4 (IPv4) Internet Control Message Protocol (ICMP) redirect messages. |
| 1.184 | RHEL-09-253020: RHEL 9 must not forward Internet Protocol version 4 (IPv4) source-routed packets. |
| 1.185 | RHEL-09-253025: RHEL 9 must log IPv4 packets with impossible addresses. |
| 1.186 | RHEL-09-253030: RHEL 9 must log IPv4 packets with impossible addresses by default. |
| 1.188 | RHEL-09-253040: RHEL 9 must prevent IPv4 Internet Control Message Protocol (ICMP) redirect messages from being accepted. |
| 1.189 | RHEL-09-253045: RHEL 9 must not forward IPv4 source-routed packets by default. |
| 1.190 | RHEL-09-253050: RHEL 9 must use a reverse-path filter for IPv4 network traffic when possible by default. |
| 1.191 | RHEL-09-253055: RHEL 9 must not respond to Internet Control Message Protocol (ICMP) echoes sent to a broadcast address. |
| 1.192 | RHEL-09-253060: RHEL 9 must limit the number of bogus Internet Control Message Protocol (ICMP) response errors logs. |
| 1.193 | RHEL-09-253065: RHEL 9 must not send Internet Control Message Protocol (ICMP) redirects. |
| 1.194 | RHEL-09-253070: RHEL 9 must not allow interfaces to perform Internet Control Message Protocol (ICMP) redirects by default. |
| 1.197 | RHEL-09-254015: RHEL 9 must ignore IPv6 Internet Control Message Protocol (ICMP) redirect messages. |
| 1.198 | RHEL-09-254020: RHEL 9 must not forward IPv6 source-routed packets. |
| 1.201 | RHEL-09-254035: RHEL 9 must prevent IPv6 Internet Control Message Protocol (ICMP) redirect messages from being accepted. |
| 1.202 | RHEL-09-254040: RHEL 9 must not forward IPv6 source-routed packets by default. |
| 1.203 | RHEL-09-255010: All RHEL 9 networked systems must have SSH installed. |
| 1.204 | RHEL-09-255015: All RHEL 9 networked systems must have and implement SSH to protect the confidentiality and integrity of transmitted and received information, as well as information during preparation |
| 1.206 | RHEL-09-255025: RHEL 9 must display the Standard Mandatory DOD Notice and Consent Banner before granting local or remote access to the system via a SSH logon. |
| 1.223 | RHEL-09-255105: RHEL 9 SSH server configuration file must be group-owned by root. |
| 1.224 | RHEL-09-255110: RHEL 9 SSH server configuration file must be owned by root. |
| 1.246 | RHEL-09-271055: RHEL 9 must enable a user session lock until that user re-establishes access using established identification and authentication procedures for graphical user sessions. |
| 1.248 | RHEL-09-271065: RHEL 9 must automatically lock graphical user sessions after 15 minutes of inactivity. |
| 1.252 | RHEL-09-271085: RHEL 9 must conceal, via the session lock, information previously visible on the display with a publicly viewable image. |
| 1.253 | RHEL-09-271090: RHEL 9 effective dconf policy must match the policy keyfiles. |
| 1.254 | RHEL-09-271095: RHEL 9 must disable the ability of a user to restart the system from the login screen. |
| 1.256 | RHEL-09-271105: RHEL 9 must disable the ability of a user to accidentally press Ctrl-Alt-Del and cause a system to shut down or reboot. |
| 1.263 | RHEL-09-291030: RHEL 9 must block unauthorized peripherals before establishing a connection. |
| 1.268 | RHEL-09-411020: All RHEL 9 local interactive user accounts must be assigned a home directory upon creation. |
| 1.269 | RHEL-09-411025: RHEL 9 must set the umask value to 077 for all local interactive user accounts. |
| 1.270 | RHEL-09-411030: RHEL 9 duplicate User IDs (UIDs) must not exist for interactive users. |
| 1.271 | RHEL-09-411035: RHEL 9 system accounts must not have an interactive login shell. |
| 1.272 | RHEL-09-411040: RHEL 9 must automatically expire temporary accounts within 72 hours. |
| 1.273 | RHEL-09-411045: All RHEL 9 interactive users must have a primary group that exists. |
| 1.275 | RHEL-09-411055: Executable search paths within the initialization files of all local interactive RHEL 9 users must only contain paths that resolve to the system default or the users home directory. |
| 1.276 | RHEL-09-411060: All RHEL 9 local interactive users must have a home directory assigned in the /etc/passwd file. |
| 1.277 | RHEL-09-411065: All RHEL 9 local interactive user home directories defined in the /etc/passwd file must exist. |
| 1.278 | RHEL-09-411070: All RHEL 9 local interactive user home directories must be group-owned by the home directory owner's primary group. |
| 1.279 | RHEL-09-411075: RHEL 9 must automatically lock an account when three unsuccessful logon attempts occur. |
| 1.280 | RHEL-09-411080: RHEL 9 must automatically lock the root account until the root account is released by an administrator when three unsuccessful logon attempts occur during a 15-minute time period. |
| 1.281 | RHEL-09-411085: RHEL 9 must automatically lock an account when three unsuccessful logon attempts occur during a 15-minute time period. |
| 1.282 | RHEL-09-411090: RHEL 9 must maintain an account lock until the locked account is released by an administrator. |
| 1.283 | RHEL-09-411095: RHEL 9 must not have unauthorized accounts. |
| 1.284 | RHEL-09-411100: The root account must be the only account having unrestricted access to RHEL 9 system. |
| 1.285 | RHEL-09-411105: RHEL 9 must ensure account lockouts persist. |
| 1.286 | RHEL-09-411110: RHEL 9 groups must have unique Group ID (GID). |
| 1.287 | RHEL-09-411115: Local RHEL 9 initialization files must not execute world-writable programs. |
| 1.288 | RHEL-09-412035: RHEL 9 must automatically exit interactive command shell user sessions after 10 minutes of inactivity. |
| 1.289 | RHEL-09-412040: RHEL 9 must limit the number of concurrent sessions to ten for all accounts and/or account types. |
| 1.290 | RHEL-09-412045: RHEL 9 must log username information when unsuccessful logon attempts occur. |
| 1.291 | RHEL-09-412050: RHEL 9 must enforce a delay of at least four seconds between logon prompts following a failed logon attempt. |
| 1.292 | RHEL-09-412055: RHEL 9 must define default permissions for the bash shell. |
| 1.293 | RHEL-09-412060: RHEL 9 must define default permissions for the c shell. |
| 1.294 | RHEL-09-412065: RHEL 9 must define default permissions for all authenticated users in such a way that the user can only read and modify their own files. |
| 1.295 | RHEL-09-412070: RHEL 9 must define default permissions for the system default profile. |
| 1.296 | RHEL-09-412075: RHEL 9 must display the date and time of the last successful account logon upon logon. |
| 1.297 | RHEL-09-412080: RHEL 9 must terminate idle user sessions. |
| 1.298 | RHEL-09-431010: RHEL 9 must use a Linux Security Module configured to enforce limits on system services. |
| 1.299 | RHEL-09-431015: RHEL 9 must enable the SELinux targeted policy. |
| 1.300 | RHEL-09-431016: RHEL 9 must elevate the SELinux context when an administrator calls the sudo command. |
| 1.301 | RHEL-09-431020: RHEL 9 must configure SELinux context type to allow the use of a nondefault faillock tally directory. |
| 1.302 | RHEL-09-431025: RHEL 9 must have policycoreutils package installed. |
| 1.303 | RHEL-09-431030: RHEL 9 policycoreutils-python-utils package must be installed. |
| 1.304 | RHEL-09-432010: RHEL 9 must have the sudo package installed. |
| 1.305 | RHEL-09-432015: RHEL 9 must require reauthentication when using the "sudo" command. |
| 1.308 | RHEL-09-432030: RHEL 9 must restrict privilege elevation to authorized personnel. |
| 1.309 | RHEL-09-432035: RHEL 9 must restrict the use of the "su" command. |
| 1.310 | RHEL-09-433010: RHEL 9 fapolicy module must be installed. |
| 1.311 | RHEL-09-433015: RHEL 9 fapolicy module must be enabled. |
| 1.312 | RHEL-09-433016: The RHEL 9 fapolicy module must be configured to employ a deny-all, permit-by-exception policy to allow the execution of authorized software programs. |
| 1.313 | RHEL-09-611010: RHEL 9 must ensure the password complexity module in the system-auth file is configured for three retries or less. |
| 1.314 | RHEL-09-611025: RHEL 9 must not allow blank or null passwords. |
| 1.315 | RHEL-09-611030: RHEL 9 must configure the use of the pam_faillock.so module in the /etc/pam.d/system-auth file. |
| 1.316 | RHEL-09-611035: RHEL 9 must configure the use of the pam_faillock.so module in the /etc/pam.d/password-auth file. |
| 1.317 | RHEL-09-611040: RHEL 9 must ensure the password complexity module is enabled in the password-auth file. |
| 1.318 | RHEL-09-611045: RHEL 9 must ensure the password complexity module is enabled in the system-auth file. |
| 1.319 | RHEL-09-611050: RHEL 9 password-auth must be configured to use a sufficient number of hashing rounds. |
| 1.320 | RHEL-09-611055: RHEL 9 system-auth must be configured to use a sufficient number of hashing rounds. |
| 1.321 | RHEL-09-611060: RHEL 9 must enforce password complexity rules for the root account. |
| 1.322 | RHEL-09-611065: RHEL 9 must enforce password complexity by requiring that at least one lowercase character be used. |
| 1.323 | RHEL-09-611070: RHEL 9 must enforce password complexity by requiring that at least one numeric character be used. |
| 1.324 | RHEL-09-611075: RHEL 9 passwords for new users or password changes must have a 24 hours minimum password lifetime restriction in /etc/login.defs. |
| 1.325 | RHEL-09-611080: RHEL 9 passwords must have a 24 hours minimum password lifetime restriction in /etc/shadow. |
| 1.327 | RHEL-09-611090: RHEL 9 passwords must be created with a minimum of 15 characters. |
| 1.328 | RHEL-09-611100: RHEL 9 must enforce password complexity by requiring that at least one special character be used. |
| 1.329 | RHEL-09-611105: RHEL 9 must prevent the use of dictionary words for passwords. |
| 1.330 | RHEL-09-611110: RHEL 9 must enforce password complexity by requiring that at least one uppercase character be used. |
| 1.331 | RHEL-09-611115: RHEL 9 must require the change of at least eight characters when passwords are changed. |
| 1.332 | RHEL-09-611120: RHEL 9 must require the maximum number of repeating characters of the same character class be limited to four when passwords are changed. |
| 1.333 | RHEL-09-611125: RHEL 9 must require the maximum number of repeating characters be limited to three when passwords are changed. |
| 1.334 | RHEL-09-611130: RHEL 9 must require the change of at least four character classes when passwords are changed. |
| 1.335 | RHEL-09-611135: RHEL 9 must be configured so that user and group account administration utilities are configured to store only encrypted representations of passwords. |
| 1.336 | RHEL-09-611140: RHEL 9 must be configured to use the shadow file to store only encrypted representations of passwords. |
| 1.337 | RHEL-09-611145: RHEL 9 must not be configured to bypass password requirements for privilege escalation. |
| 1.338 | RHEL-09-611155: RHEL 9 must not have accounts configured with blank or null passwords. |
| 1.342 | RHEL-09-611175: RHEL 9 must have the pcsc-lite package installed. |
| 1.343 | RHEL-09-611180: The pcscd service on RHEL 9 must be active. |
| 1.345 | RHEL-09-611190: RHEL 9, for PKI-based authentication, must enforce authorized access to the corresponding private key. |
| 1.348 | RHEL-09-631010: RHEL 9, for PKI-based authentication, must validate certificates by constructing a certification path (which includes status information) to an accepted trust anchor. |
| 1.349 | RHEL-09-631015: RHEL 9 must map the authenticated identity to the user or group account for PKI-based authentication. |
| 1.350 | RHEL-09-631020: RHEL 9 must prohibit the use of cached authenticators after one day. |
| 1.352 | RHEL-09-651015: RHEL 9 must routinely check the baseline configuration for unauthorized changes and notify the system administrator when anomalies in the operation of any security functions are discov |
| 1.357 | RHEL-09-652010: RHEL 9 must have the rsyslog package installed. |
| 1.359 | RHEL-09-652020: The rsyslog service on RHEL 9 must be active. |
| 1.360 | RHEL-09-652025: RHEL 9 must be configured so that the rsyslog daemon does not accept log messages from other servers unless the server is being used for log aggregation. |
| 1.361 | RHEL-09-652030: All RHEL 9 remote access methods must be monitored. |
| 1.366 | RHEL-09-652060: RHEL 9 must use cron logging. |
| 1.367 | RHEL-09-653010: RHEL 9 audit package must be installed. |
| 1.368 | RHEL-09-653015: RHEL 9 audit service must be enabled. |
| 1.369 | RHEL-09-653020: RHEL 9 audit system must take appropriate action when an error writing to the audit storage volume occurs. |
| 1.376 | RHEL-09-653055: RHEL 9 audit system must take appropriate action when the audit files have reached maximum size. |
| 1.380 | RHEL-09-653075: RHEL 9 audit system must audit local events. |
| 1.381 | RHEL-09-653080: RHEL 9 audit logs must be group-owned by root or by a restricted logging group to prevent unauthorized read access. |
| 1.382 | RHEL-09-653085: RHEL 9 audit log directory must be owned by root to prevent unauthorized read access. |
| 1.383 | RHEL-09-653090: RHEL 9 audit logs file must have mode 0600 or less permissive to prevent unauthorized access to the audit log. |
| 1.384 | RHEL-09-653095: RHEL 9 must periodically flush audit records to disk to prevent the loss of audit records. |
| 1.385 | RHEL-09-653100: RHEL 9 must produce audit records containing information to establish the identity of any individual or process associated with the event. |
| 1.386 | RHEL-09-653105: RHEL 9 must write audit records to disk. |
| 1.387 | RHEL-09-653110: RHEL 9 must allow only the information system security manager (ISSM) (or individuals or roles appointed by the ISSM) to select which auditable events are to be audited. |
| 1.388 | RHEL-09-653115: RHEL 9 /etc/audit/auditd.conf file must have 0640 or less permissive to prevent unauthorized access. |
| 1.391 | RHEL-09-653130: RHEL 9 audispd-plugins package must be installed. |
| 1.392 | RHEL-09-654010: RHEL 9 must audit uses of the "execve" system call. |
| 1.393 | RHEL-09-654015: RHEL 9 must audit all uses of the chmod, fchmod, and fchmodat system calls. |
| 1.394 | RHEL-09-654020: RHEL 9 must audit all uses of the chown, fchown, fchownat, and lchown system calls. |
| 1.395 | RHEL-09-654025: RHEL 9 must audit all uses of the setxattr, fsetxattr, lsetxattr, removexattr, fremovexattr, and lremovexattr system calls. |
| 1.396 | RHEL-09-654030: RHEL 9 must audit all uses of umount system calls. |
| 1.397 | RHEL-09-654035: RHEL 9 must audit all uses of the chacl command. |
| 1.398 | RHEL-09-654040: RHEL 9 must audit all uses of the setfacl command. |
| 1.399 | RHEL-09-654045: RHEL 9 must audit all uses of the chcon command. |
| 1.400 | RHEL-09-654050: RHEL 9 must audit all uses of the semanage command. |
| 1.401 | RHEL-09-654055: RHEL 9 must audit all uses of the setfiles command. |
| 1.402 | RHEL-09-654060: RHEL 9 must audit all uses of the setsebool command. |
| 1.403 | RHEL-09-654065: RHEL 9 must audit all uses of the rename, unlink, rmdir, renameat, and unlinkat system calls. |
| 1.404 | RHEL-09-654070: RHEL 9 must audit all uses of the truncate, ftruncate, creat, open, openat, and open_by_handle_at system calls. |
| 1.405 | RHEL-09-654075: RHEL 9 must audit all uses of the delete_module system call. |
| 1.406 | RHEL-09-654080: RHEL 9 must audit all uses of the init_module and finit_module system calls. |
| 1.407 | RHEL-09-654085: RHEL 9 must audit all uses of the chage command. |
| 1.408 | RHEL-09-654090: RHEL 9 must audit all uses of the chsh command. |
| 1.409 | RHEL-09-654095: RHEL 9 must audit all uses of the crontab command. |
| 1.410 | RHEL-09-654100: RHEL 9 must audit all uses of the gpasswd command. |
| 1.411 | RHEL-09-654105: RHEL 9 must audit all uses of the kmod command. |
| 1.412 | RHEL-09-654110: RHEL 9 must audit all uses of the newgrp command. |
| 1.413 | RHEL-09-654115: RHEL 9 must audit all uses of the pam_timestamp_check command. |
| 1.414 | RHEL-09-654120: RHEL 9 must audit all uses of the passwd command. |
| 1.415 | RHEL-09-654125: RHEL 9 must audit all uses of the postdrop command. |
| 1.416 | RHEL-09-654130: RHEL 9 must audit all uses of the postqueue command. |
| 1.417 | RHEL-09-654135: RHEL 9 must audit all uses of the ssh-agent command. |
| 1.418 | RHEL-09-654140: RHEL 9 must audit all uses of the ssh-keysign command. |
| 1.419 | RHEL-09-654145: RHEL 9 must audit all uses of the su command. |
| 1.420 | RHEL-09-654150: RHEL 9 must audit all uses of the sudo command. |
| 1.421 | RHEL-09-654155: RHEL 9 must audit all uses of the sudoedit command. |
| 1.422 | RHEL-09-654160: RHEL 9 must audit all uses of the unix_chkpwd command. |
| 1.423 | RHEL-09-654165: RHEL 9 must audit all uses of the unix_update command. |
| 1.424 | RHEL-09-654170: RHEL 9 must audit all uses of the userhelper command. |
| 1.425 | RHEL-09-654175: RHEL 9 must audit all uses of the usermod command. |
| 1.426 | RHEL-09-654180: RHEL 9 must audit all uses of the mount command. |
| 1.427 | RHEL-09-654185: Successful/unsuccessful uses of the init command in RHEL 9 must generate an audit record. |
| 1.428 | RHEL-09-654190: Successful/unsuccessful uses of the poweroff command in RHEL 9 must generate an audit record. |
| 1.429 | RHEL-09-654195: Successful/unsuccessful uses of the reboot command in RHEL 9 must generate an audit record. |
| 1.430 | RHEL-09-654200: Successful/unsuccessful uses of the shutdown command in RHEL 9 must generate an audit record. |
| 1.431 | RHEL-09-654205: Successful/unsuccessful uses of the umount system call in RHEL 9 must generate an audit record. |
| 1.432 | RHEL-09-654210: Successful/unsuccessful uses of the umount2 system call in RHEL 9 must generate an audit record. |
| 1.433 | RHEL-09-654215: RHEL 9 must generate audit records for all account creations, modifications, disabling, and termination events that affect /etc/sudoers. |
| 1.434 | RHEL-09-654220: RHEL 9 must generate audit records for all account creations, modifications, disabling, and termination events that affect /etc/sudoers.d/ directory. |
| 1.435 | RHEL-09-654225: RHEL 9 must generate audit records for all account creations, modifications, disabling, and termination events that affect /etc/group. |
| 1.436 | RHEL-09-654230: RHEL 9 must generate audit records for all account creations, modifications, disabling, and termination events that affect /etc/gshadow. |
| 1.437 | RHEL-09-654235: RHEL 9 must generate audit records for all account creations, modifications, disabling, and termination events that affect /etc/opasswd. |
| 1.438 | RHEL-09-654240: RHEL 9 must generate audit records for all account creations, modifications, disabling, and termination events that affect /etc/passwd. |
| 1.439 | RHEL-09-654245: RHEL 9 must generate audit records for all account creations, modifications, disabling, and termination events that affect /etc/shadow. |
| 1.440 | RHEL-09-654250: RHEL 9 must generate audit records for all account creations, modifications, disabling, and termination events that affect /var/log/faillock. |
| 1.441 | RHEL-09-654255: RHEL 9 must generate audit records for all account creations, modifications, disabling, and termination events that affect /var/log/lastlog. |
| 1.442 | RHEL-09-654260: RHEL 9 must generate audit records for all account creations, modifications, disabling, and termination events that affect /var/log/tallylog. |
| 1.444 | RHEL-09-654270: RHEL 9 audit system must protect logon UIDs from unauthorized change. |
| 1.445 | RHEL-09-654275: RHEL 9 audit system must protect auditing rules from unauthorized change. |
| 1.447 | RHEL-09-671015: RHEL 9 must employ FIPS 140-3 approved cryptographic hashing algorithms for all stored passwords. |
| 1.448 | RHEL-09-671020: RHEL 9 IP tunnels must use FIPS 140-3 approved cryptographic algorithms. |
| 1.449 | RHEL-09-671025: RHEL 9 pam_unix.so module must be configured in the password-auth file to use a FIPS 140-3 approved cryptographic hashing algorithm for system authentication. |
| 1.450 | RHEL-09-672020: RHEL 9 cryptographic policy must not be overridden. |
| 1.451 | RHEL-09-672025: RHEL 9 must use mechanisms meeting the requirements of applicable federal laws, executive orders, directives, policies, regulations, standards, and guidance for authentication to a cry |
| 1.452 | RHEL-09-672050: RHEL 9 must implement DOD-approved encryption in the bind package. |

</details>
