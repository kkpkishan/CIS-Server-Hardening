# Cloud deployment notes: CIS Red Hat Enterprise Linux 8 STIG Benchmark v2.0.0

How to apply this benchmark on **AWS, Azure and Google Cloud** VMs: which recommendations apply as written, which need cloud-specific settings, and which conflict with a cloud feature. Read [the cloud guide](../README.md) first for the statuses, the hardening workflow and the platform reference.

Source: [`extracted/Red-Hat-Enterprise-Linux/CIS_Red_Hat_Enterprise_Linux_8_STIG_Benchmark_v2.0.0`](../../extracted/Red-Hat-Enterprise-Linux/CIS_Red_Hat_Enterprise_Linux_8_STIG_Benchmark_v2.0.0/README.md) · 556 recommendations · machine-readable: [`CIS_Red_Hat_Enterprise_Linux_8_STIG_Benchmark_v2.0.0.json`](CIS_Red_Hat_Enterprise_Linux_8_STIG_Benchmark_v2.0.0.json)

| Status | AWS | Azure | Google Cloud |
|---|---|---|---|
| **Skip**: do not apply on this cloud | 0 | 1 | 0 |
| **Conditional**: apply unless the workload condition is true | 10 | 10 | 10 |
| **Image/launch**: do at image build / instance launch | 21 | 21 | 21 |
| **Adjust**: apply with cloud-specific settings | 99 | 99 | 99 |
| **N/A**: the hardware/component does not exist on cloud VMs; harmless to apply | 27 | 27 | 27 |
| **Apply**: apply as written | 399 | 398 | 399 |

## Workload conditions

`Conditional` recommendations depend on what the server does. Set these variables per host group in the Ansible inventory:

| Condition | Ansible variable |
|---|---|
| Runs containers or Kubernetes (Docker, containerd, EKS/AKS/GKE nodes) | `cis_container_host: true` |
| Uses IPv6 (dual-stack or IPv6-only subnet) | `cis_ipv6_enabled: true` |
| Admins log in with SSH keys only and have no password (the cloud default) | `cis_admins_have_passwords: false` |
| Has several network interfaces or asymmetric routing (secondary ENI / NIC) | `cis_multi_nic: true` |
| Routes or NATs traffic (NAT instance, VPN gateway, firewall appliance) | `cis_routes_traffic: true` |
| Is an SSH bastion/jump host or needs SSH port forwarding (ProxyJump, IDE remote) | `cis_ssh_forwarding_needed: true` |
| Mounts NFS shares (Amazon EFS, Azure Files NFS, Azure NetApp Files, Filestore) | `cis_uses_nfs: true` |
| Uses snaps (e.g. the amazon-ssm-agent snap on Ubuntu AMIs) | `cis_uses_snaps: true` |

## Recommendations that need attention on cloud

| ID | Title | AWS | Azure | GCP | Rule |
|---|---|---|---|---|---|
| 1.1.1.6 | Ensure overlayfs kernel module is not available | Conditional | Conditional | Conditional | [overlay / overlayfs kernel module (containers)](#kmod-overlay) |
| 1.1.1.7 | Ensure squashfs kernel module is not available | Conditional | Conditional | Conditional | [squashfs kernel module (snaps)](#kmod-squashfs) |
| 1.1.1.8 | Ensure udf kernel module is not available | Apply | Skip | Apply | [udf kernel module (Azure provisioning)](#kmod-udf) |
| 1.1.1.9 | Ensure usb-storage kernel module is not available | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.1.2.1.1 | Ensure /tmp is a separate partition | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 1.1.2.1.2 | Ensure nodev option set on /tmp partition | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 1.1.2.1.3 | Ensure nosuid option set on /tmp partition | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 1.1.2.1.4 | Ensure noexec option set on /tmp partition | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 1.1.2.2.1 | Ensure /dev/shm is a separate partition | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 1.1.2.2.2 | Ensure nodev option set on /dev/shm partition | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 1.1.2.2.3 | Ensure nosuid option set on /dev/shm partition | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 1.1.2.2.4 | Ensure noexec option set on /dev/shm partition | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 1.1.2.3.1 | Ensure separate partition exists for /home | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.2.3.2 | Ensure nodev option set on /home partition | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.2.3.3 | Ensure nosuid option set on /home partition | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.2.3.4 | Ensure a separate file system/partition has been created for non-privileged local interactive user home directories | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.2.4.1 | Ensure separate partition exists for /var | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.2.4.2 | Ensure nodev option set on /var partition | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.2.4.3 | Ensure nosuid option set on /var partition | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.2.5.1 | Ensure separate partition exists for /var/tmp | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.2.5.2 | Ensure nodev option set on /var/tmp partition | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.2.5.3 | Ensure nosuid option set on /var/tmp partition | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.2.5.4 | Ensure noexec option set on /var/tmp partition | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.2.6.1 | Ensure separate partition exists for /var/log | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.2.6.2 | Ensure nodev option set on /var/log partition | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.2.6.3 | Ensure nosuid option set on /var/log partition | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.2.6.4 | Ensure noexec option set on /var/log partition | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.2.7.1 | Ensure separate partition exists for /var/log/audit | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.2.7.2 | Ensure nodev option set on /var/log/audit partition | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.2.7.3 | Ensure nosuid option set on /var/log/audit partition | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.2.7.4 | Ensure noexec option set on /var/log/audit partition | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.2.11.1 | Ensure nodev option set on removable media partitions | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.1.2.11.2 | Ensure nosuid option set on removable media partitions | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.1.2.11.3 | Ensure noexec option set on removable media partitions | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.1.2.12 | Ensure all non-root local partitions are mounted with the "nodev" option | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.3.1.2 | Ensure SELinux is not disabled in bootloader configuration | Adjust | Adjust | Adjust | [Kernel boot parameters (audit=1, audit_backlog_limit, SELinux/AppArmor, ...)](#kernel-cmdline) |
| 1.3.1.6 | Ensure no unconfined services exist | Adjust | Adjust | Adjust | [Unconfined services (SELinux)](#mac-unconfined) |
| 1.4.1 | Ensure bootloader password is set | Adjust | Adjust | Adjust | [Root password, single-user mode and bootloader password](#root-recovery) |
| 1.4.4 | Ensure the operating system requires authentication upon booting into emergency mode | Adjust | Adjust | Adjust | [Root password, single-user mode and bootloader password](#root-recovery) |
| 1.4.8 | Ensure GRUB 2 is configured to enable page poisoning to mitigate use-after-free vulnerabilities | Adjust | Adjust | Adjust | [Kernel boot parameters (audit=1, audit_backlog_limit, SELinux/AppArmor, ...)](#kernel-cmdline) |
| 1.4.9 | Ensure GRUB 2 is configured to enable poisoning of SLUB/SLAB objects to mitigate use-after-free vulnerabilities | Adjust | Adjust | Adjust | [Kernel boot parameters (audit=1, audit_backlog_limit, SELinux/AppArmor, ...)](#kernel-cmdline) |
| 1.4.10 | Ensure GRUB 2 is configured to disable vsyscalls | Adjust | Adjust | Adjust | [Kernel boot parameters (audit=1, audit_backlog_limit, SELinux/AppArmor, ...)](#kernel-cmdline) |
| 1.6.8 | Ensure system-wide crypto policy is FIPS | Image/launch | Image/launch | Image/launch | [FIPS mode](#fips) |
| 1.6.11 | Ensure the operating system implements certificate status checking for multifactor authentication | Adjust | Adjust | Adjust | [Smart card / multifactor login (STIG)](#mfa-smartcard) |
| 1.8.2 | Ensure GDM login banner is configured | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.8.3 | Ensure GDM disable-user-list option is enabled | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.8.4 | Ensure GDM screen locks when the user is idle | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.8.5 | Ensure GDM screen locks cannot be overridden | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.8.6 | Ensure GDM automatic mounting of removable media is disabled | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.8.7 | Ensure GDM disabling automatic mounting of removable media is not overridden | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.8.8 | Ensure the operating system does not allow an unattended or automatic logon to the system via a graphical user interface | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.8.9 | Ensure GDM autorun-never is enabled | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.8.10 | Ensure the operating system is not configured to reboot the system when Ctrl-Alt-Delete is pressed when using a graphical user interface | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.8.11 | Ensure GDM autorun-never is not overridden | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.8.12 | Ensure the operating system initiates a session lock a for graphical user interfaces when the screensaver is activated | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.8.14 | Ensure the operating system disables the user logon list for graphical user interfaces | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.8.15 | Ensure GDM login banner displays the Mandatory DoD Notice and Consent Banner | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.8.16 | Ensure the operating system prevents users from overriding the session idle-delay setting for the graphical user interface | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.8.17 | Ensure the operating system prevents users from overriding the screensaver lock-enabled setting for the graphical user interface | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.8.18 | Ensure the operating system initiates a session lock for all connection types using smartcard when the smartcard is removed | Adjust | Adjust | Adjust | [Smart card / multifactor login (STIG)](#mfa-smartcard) |
| 1.12 | Ensure the operating system accepts PIV credentials | Adjust | Adjust | Adjust | [Smart card / multifactor login (STIG)](#mfa-smartcard) |
| 1.13 | Ensure the operating system has the packages required for multifactor authentication | Adjust | Adjust | Adjust | [Smart card / multifactor login (STIG)](#mfa-smartcard) |
| 2.1.11 | Ensure rpcbind services are not in use | Conditional | Conditional | Conditional | [NFS client and rpcbind](#nfs-client) |
| 2.1.20 | Ensure X window server services are not in use | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 2.3.2 | Ensure chrony is configured | Adjust | Adjust | Adjust | [Time synchronization server](#time-sync) |
| 2.3.4 | Ensure the operating system is securely comparing internal information system clocks at least every 24 hours with an NTP server | Adjust | Adjust | Adjust | [Time synchronization server](#time-sync) |
| 2.5.1 | Ensure USBGuard is installed on the operating system | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 2.5.2 | Ensure USBGuard has a policy configured | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 2.5.3 | Ensure the operating system enables Linux audit logging of the USBGuard daemon | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 2.5.4 | Ensure the usbguard service is enabled and active | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 3.1.2 | Ensure wireless interfaces are disabled | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 3.1.3 | Ensure bluetooth services are not in use | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 3.2.6 | Ensure bluetooth kernel module is not available | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 3.3.1 | Ensure ip forwarding is disabled | Conditional | Conditional | Conditional | [IP forwarding](#ip-forwarding) |
| 3.3.7 | Ensure reverse path filtering is enabled | Conditional | Conditional | Conditional | [Reverse path filtering](#rp-filter) |
| 3.3.11 | Ensure ipv6 router advertisements are not accepted | Conditional | Conditional | Conditional | [IPv6 router advertisements](#ipv6-ra) |
| 3.3.12 | Ensure net.ipv4.conf.all.forwarding is disabled | Conditional | Conditional | Conditional | [IP forwarding](#ip-forwarding) |
| 4.1.1.1 | Ensure nftables base chains exist | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 4.1.1.2 | Ensure host based firewall loopback traffic is configured | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 4.1.1.3 | Ensure firewalld drops unnecessary services and ports | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 4.1.1.4 | Ensure nftables established connections are configured | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 4.1.1.5 | Ensure nftables default deny firewall policy | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 4.1.2 | Ensure the firewall is configured to remove unnecessary use of functions, ports, protocols, and/or services | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 4.1.3 | Ensure firewalld service is enabled and running | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 4.1.6 | Ensure "nftables" is configured to allow rate limits on any connection to the system | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 4.1.8 | Ensure "firewalld" is configured to employ a deny-all, allow- by-exception policy for allowing connections to other systems | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 5.1.3 | Ensure permissions on SSH private host key files are configured | Adjust | Adjust | Adjust | [SSH host key files](#ssh-host-keys) |
| 5.1.4 | Ensure permissions on SSH public host key files are configured | Adjust | Adjust | Adjust | [SSH host key files](#ssh-host-keys) |
| 5.1.5 | Ensure sshd access is configured | Adjust | Adjust | Adjust | [sshd AllowUsers / AllowGroups](#sshd-access) |
| 5.1.6 | Ensure sshd Banner is configured | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.7 | Ensure sshd Ciphers are configured | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.8 | Ensure sshd ClientAliveInterval and ClientAliveCountMax are configured | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.9 | Ensure sshd DisableForwarding is enabled | Conditional | Conditional | Conditional | [SSH port forwarding](#sshd-forwarding) |
| 5.1.10 | Ensure sshd GSSAPIAuthentication is disabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.11 | Ensure sshd HostbasedAuthentication is disabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.12 | Ensure sshd IgnoreRhosts is enabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.13 | Ensure sshd KexAlgorithms is configured | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.14 | Ensure sshd LoginGraceTime is configured | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.15 | Ensure sshd LogLevel is configured | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.16 | Ensure sshd MACs are configured | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.17 | Ensure sshd MaxAuthTries is configured | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.18 | Ensure sshd MaxSessions is configured | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.19 | Ensure sshd MaxStartups is configured | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.20 | Ensure sshd PermitEmptyPasswords is disabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.21 | Ensure sshd PermitRootLogin is disabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.22 | Ensure sshd PermitUserEnvironment is disabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.23 | Ensure sshd UsePAM is enabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.25 | Ensure sshd X11Forwarding is disabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.26 | Ensure sshd ClientAliveInterval is configured | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.27 | Ensure sshd ClientAliveCountMax is configured | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.28 | Ensure the SSH server is configured to use only MACs employing FIPS 140-2-approved algorithms | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.29 | Ensure the SSH server is configured to use only ciphers employing FIPS 140-2-approved algorithms | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.30 | Ensure sshd is configured to use only FIPS-validated key exchange algorithms | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.31 | Ensure the SSH server uses strong entropy | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.32 | Ensure sshd StrictModes is enabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.33 | Ensure sshd Banner is configured to display the Standard Mandatory DoD Notice and Consent Banner | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.34 | Ensure sshd IgnoreUserKnownHosts is enabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.35 | Ensure sshd X11UseLocalhost is enabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.36 | Ensure sshd KerberosAuthentication is disabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.37 | Ensure sshd RekeyLimit is configured | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.38 | Ensure sshd PrintLastLog is enabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.2.5 | Ensure users must provide password for escalation | Conditional | Conditional | Conditional | [sudo password requirement (NOPASSWD)](#sudo-password) |
| 5.2.8 | Ensure the sudoers security policy is configured to use the invoking user's password for privilege escalation | Conditional | Conditional | Conditional | [sudo password requirement (NOPASSWD)](#sudo-password) |
| 5.3.3.1.3 | Ensure password failed attempts lockout includes root account | Adjust | Adjust | Adjust | [Account lockout that includes root](#faillock-root) |
| 5.3.3.1.16 | Ensure even_deny_root is set on the pam_faillock module | Adjust | Adjust | Adjust | [Account lockout that includes root](#faillock-root) |
| 5.3.3.1.17 | Ensure even_deny_root is set in /etc/security/faillock.conf | Adjust | Adjust | Adjust | [Account lockout that includes root](#faillock-root) |
| 5.3.3.6.1 | Ensure the operating system uses multifactor authentication for local access to accounts | Adjust | Adjust | Adjust | [Smart card / multifactor login (STIG)](#mfa-smartcard) |
| 5.4.1.1 | Ensure password expiration is configured | Adjust | Adjust | Adjust | [Password expiry and inactivity for key-only cloud users](#password-aging) |
| 5.4.1.5 | Ensure inactive password lock is configured | Adjust | Adjust | Adjust | [Password expiry and inactivity for key-only cloud users](#password-aging) |
| 5.4.3.5 | Ensure the account identifiers (individuals, groups, roles, and devices) are disabled after 35 days of inactivity | Adjust | Adjust | Adjust | [Password expiry and inactivity for key-only cloud users](#password-aging) |
| 5.4.3.7 | Ensure the operating system enforces a 60-day maximum password lifetime for new user accounts | Adjust | Adjust | Adjust | [Password expiry and inactivity for key-only cloud users](#password-aging) |
| 6.1.1 | Ensure AIDE is installed | Adjust | Adjust | Adjust | [AIDE file integrity](#aide) |
| 6.1.2 | Ensure filesystem integrity is regularly checked | Adjust | Adjust | Adjust | [AIDE file integrity](#aide) |
| 6.1.3 | Ensure cryptographic mechanisms are used to protect the integrity of audit tools | Adjust | Adjust | Adjust | [AIDE file integrity](#aide) |
| 6.1.4 | Ensure AIDE is configured to use cryptographic mechanisms to protect the integrity of audit tools | Adjust | Adjust | Adjust | [AIDE file integrity](#aide) |
| 6.1.5 | Ensure the file integrity tool is configured to verify ACLs | Adjust | Adjust | Adjust | [AIDE file integrity](#aide) |
| 6.1.6 | Ensure the file integrity tool is configured to verify extended attributes | Adjust | Adjust | Adjust | [AIDE file integrity](#aide) |
| 6.2.1.2.1 | Ensure systemd-journal-remote is installed | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 6.2.1.2.2 | Ensure systemd-journal-remote authentication is configured | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 6.2.1.2.4 | Ensure systemd-journal-remote service is not in use | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 6.2.2.7 | Ensure rsyslog is configured to send logs to a remote log host | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 6.2.2.12 | Ensure the operating system has the packages required for encrypting offloaded audit logs | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 6.2.2.13 | Ensure the operating system authenticates the remote logging server for off-loading audit logs | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 6.2.2.14 | Ensure the operating system encrypts audit records off- loaded onto a different system or media from the system being audited | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 6.2.2.15 | Ensure the audit system off-loads audit records onto a different system or media from the system being audited | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 6.2.3.8 | Ensure administrators are notified if an audit processing failure occurs by modifying /etc/aliases | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 6.3.1.2 | Ensure auditing for processes that start prior to auditd is enabled | Adjust | Adjust | Adjust | [Kernel boot parameters (audit=1, audit_backlog_limit, SELinux/AppArmor, ...)](#kernel-cmdline) |
| 6.3.1.3 | Ensure audit_backlog_limit is sufficient | Adjust | Adjust | Adjust | [Kernel boot parameters (audit=1, audit_backlog_limit, SELinux/AppArmor, ...)](#kernel-cmdline) |
| 6.3.1.5 | Ensure the operating system allocates a sufficient audit_backlog_limit to capture processes that start prior to the audit daemon | Adjust | Adjust | Adjust | [Kernel boot parameters (audit=1, audit_backlog_limit, SELinux/AppArmor, ...)](#kernel-cmdline) |
| 6.3.1.7 | Ensure the operating system's audit daemon is configured to label all off-loaded audit logs | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 6.3.2.2 | Ensure audit logs are not automatically deleted | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 6.3.2.3 | Ensure system is disabled when audit logs are full | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 6.3.2.4 | Ensure system warns when audit logs are low on space | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 6.3.2.5 | Ensure the operating system allocates audit record storage capacity | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 6.3.2.6 | Ensure the SA and ISSO are notified in the event of an audit processing failure | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 6.3.2.7 | Ensure the operating system notifies the SA and ISSO when allocated audit record storage volume reaches 75 percent | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 6.3.2.8 | Ensure the operating system takes action when allocated audit record storage volume reaches 75 percent of the repository maximum audit record storage capacity | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 6.3.2.9 | Ensure the audit system is configured to take an appropriate action when the internal event queue is full | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |

## What to do, by rule

### /tmp and /dev/shm mounts and their options

<a id="tmp-shm-mount"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud images have a single root volume, so /tmp is usually a directory on `/`, not a partition. /dev/shm is always a tmpfs mount.

**How:**

- Mount /tmp as tmpfs with systemd: `systemctl enable tmp.mount` (copy it from /usr/share/systemd/tmp.mount on Debian/Ubuntu) and a drop-in `/etc/systemd/system/tmp.mount.d/options.conf` with `[Mount]` `Options=mode=1777,strictatime,nosuid,nodev,noexec,size=1G`. Check first with `findmnt /tmp`: some cloud images already mount /tmp as tmpfs and only need the options.
- tmpfs uses RAM: size it for small instances (t3.micro, B1s, e2-micro). For a large /tmp attach a data disk (EBS / Managed Disk / Persistent Disk) and mount it with `nofail`.
- /dev/shm: add `tmpfs /dev/shm tmpfs defaults,rw,nosuid,nodev,noexec,relatime 0 0` to /etc/fstab and `mount -o remount /dev/shm`.
- `noexec` on /tmp breaks installers and agents that run files from /tmp (the AWS CLI v2 installer, some vendor agents and package scriptlets): test them, and point them at another TMPDIR if needed. cloud-init user-data scripts run from /var/lib/cloud and are not affected.

Recommendations: 1.1.2.1.1, 1.1.2.1.2, 1.1.2.1.3, 1.1.2.1.4, 1.1.2.2.1, 1.1.2.2.2, 1.1.2.2.3, 1.1.2.2.4

### Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options

<a id="separate-volumes"></a>AWS: **Image/launch** · Azure: **Image/launch** · Google Cloud: **Image/launch**

**Why:** A running cloud instance has one root volume; the partitions cannot be created in place.

**How:**

- Build the golden image with an LVM layout (Packer, EC2 Image Builder, Azure Image Builder, a GCP image pipeline): one volume group on the root disk with logical volumes for /var, /var/tmp, /var/log, /var/log/audit and /home, mounted with the CIS options (`nodev,nosuid,noexec` as each control says).
- Or attach data disks at launch and let cloud-init (`disk_setup`, `fs_setup`, `mounts`) create and mount them. Use UUID or LABEL in /etc/fstab (NVMe device names change on Nitro instances) and `nofail,x-systemd.device-timeout=10` so the instance still boots if a volume is missing.
- Azure: never use the temporary resource disk (/mnt, /dev/sdb1) for these paths, it is wiped on redeploy. GCP: use /dev/disk/by-id/google-<disk-name>.
- Size /var/log/audit for your retention and alarm on disk use (CloudWatch, Azure Monitor, Cloud Monitoring).

Recommendations: 1.1.2.3.1, 1.1.2.3.2, 1.1.2.3.3, 1.1.2.3.4, 1.1.2.4.1, 1.1.2.4.2, 1.1.2.4.3, 1.1.2.5.1, 1.1.2.5.2, 1.1.2.5.3, 1.1.2.5.4, 1.1.2.6.1, 1.1.2.6.2, 1.1.2.6.3, 1.1.2.6.4, 1.1.2.7.1, 1.1.2.7.2, 1.1.2.7.3, 1.1.2.7.4, 1.1.2.12

### udf kernel module (Azure provisioning)

<a id="kmod-udf"></a>AWS: **Apply** · Azure: **Skip** · Google Cloud: **Apply**

**Why:** Azure delivers its provisioning data on a UDF-formatted virtual DVD; the CIS impact note itself says udf should not be disabled on Microsoft Azure.

**How:**

- Azure: do not install `install udf /bin/false` / `blacklist udf`; record the exception. Applying it to a VM that is later captured as an image breaks provisioning of every VM created from that image.
- AWS and Google Cloud: apply as written.

Recommendations: 1.1.1.8

CIS's own cloud notes in these recommendations:

> **1.1.1.8:** Microsoft Azure requires the usage of `udf`.
> **1.1.1.8:** `udf` **should not** be disabled on systems run on Microsoft Azure.

### squashfs kernel module (snaps)

<a id="kmod-squashfs"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Uses snaps (e.g. the amazon-ssm-agent snap on Ubuntu AMIs) (`cis_uses_snaps: true`)

**Why:** Snaps are squashfs images. On Ubuntu cloud images the AWS SSM Agent (and other tools) are installed as snaps; blocking squashfs stops them from mounting.

**How:**

- Check `snap list`. If snaps are in use keep squashfs and record the exception, or replace the snaps with .deb packages first (e.g. install amazon-ssm-agent from the .deb).
- Amazon Linux, RHEL, Rocky, SUSE, Debian without snaps: apply as written.

Recommendations: 1.1.1.7

### overlay / overlayfs kernel module (containers)

<a id="kmod-overlay"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Runs containers or Kubernetes (Docker, containerd, EKS/AKS/GKE nodes) (`cis_container_host: true`)

**Why:** Docker, containerd and Kubernetes nodes (EKS, AKS, GKE) store container layers on overlayfs.

**How:**

- Container hosts: keep overlay and record the exception. Other servers: apply as written.

Recommendations: 1.1.1.6

### IP forwarding

<a id="ip-forwarding"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Runs containers or Kubernetes (Docker, containerd, EKS/AKS/GKE nodes) (`cis_container_host: true`); or Routes or NATs traffic (NAT instance, VPN gateway, firewall appliance) (`cis_routes_traffic: true`)

**Why:** Kubernetes and Docker networking, NAT instances and VPN/firewall appliances need net.ipv4.ip_forward=1 (and IPv6 forwarding for IPv6 pods).

**How:**

- Container hosts and routing appliances: keep forwarding on and record the exception; the cloud's security groups / NSGs / VPC firewall rules and network policies carry the control.
- AWS: a NAT instance also needs source/destination check disabled on the ENI. Azure: IP forwarding must be enabled on the NIC. GCP: `canIpForward` on the instance.
- Other servers: apply as written.

Recommendations: 3.3.1, 3.3.12

### Reverse path filtering

<a id="rp-filter"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Has several network interfaces or asymmetric routing (secondary ENI / NIC) (`cis_multi_nic: true`); or Runs containers or Kubernetes (Docker, containerd, EKS/AKS/GKE nodes) (`cis_container_host: true`)

**Why:** Strict mode (1) drops replies that arrive on a different interface than the route back: instances with secondary ENIs/NICs and asymmetric routes, and Kubernetes nodes (the AWS VPC CNI sets eth0 to loose mode, rp_filter=2).

**How:**

- Multi-NIC instances and Kubernetes nodes: use loose mode `net.ipv4.conf.all.rp_filter = 2` (and the per-interface values the CNI sets); record that the CIS audit expects 1.
- Single-NIC servers: apply as written.

Recommendations: 3.3.7

### IPv6 router advertisements

<a id="ipv6-ra"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Uses IPv6 (dual-stack or IPv6-only subnet) (`cis_ipv6_enabled: true`)

**Why:** In cloud VPCs/VNets the IPv6 default route comes from router advertisements (CIS AL2023 notes that amazon-ec2-net-utils takes it from RAs); accept_ra=0 removes IPv6 routing.

**How:**

- IPv6 in use: keep accept_ra on the cloud interfaces (or configure static IPv6 routes) and record the exception.
- IPv4-only subnets: apply as written.

Recommendations: 3.3.11

### Host firewall policy (firewalld / nftables / iptables / ufw)

<a id="host-firewall"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** A default-deny host firewall that does not allow the cloud platform endpoints and the management path cuts off SSH, the instance agents, DNS and time sync. Container runtimes and kube-proxy write their own iptables/nftables rules, which 'flush' controls remove.

**How:**

- Allow the management path before switching to default deny: SSH from the admin/bastion ranges (EC2 Instance Connect, Azure Bastion subnet, GCP IAP 35.235.240.0/20), or rely on SSM Session Manager / Azure Run Command / serial console.
- Allow outbound to the platform endpoints (see the endpoint table in cloud/README.md): instance metadata 169.254.169.254, DHCP (UDP 67/68), DNS and NTP.
- AWS: also 169.254.169.123 (time), 169.254.169.253 (DNS) and HTTPS to SSM/CloudWatch endpoints. Azure: 168.63.129.16 (WireServer: agent, DNS, health probes; TCP 80/32526, UDP/TCP 53). GCP: health-check ranges 35.191.0.0/16 and 130.211.0.0/22 inbound for load balancers.
- Container hosts: do not flush rules managed by Docker/kube-proxy/the CNI; use the security group / NSG / VPC firewall plus Kubernetes network policies, and record the exception.
- Security groups, NSGs and VPC firewall rules are the first network layer; the host firewall is defence in depth, not a replacement.

Recommendations: 4.1.1.1, 4.1.1.2, 4.1.1.3, 4.1.1.4, 4.1.1.5, 4.1.2, 4.1.3, 4.1.6, 4.1.8

### Time synchronization server

<a id="time-sync"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Each cloud provides a local, highly available time source; CIS asks for an 'authorized' server.

**How:**

- AWS: Amazon Time Sync Service `server 169.254.169.123 prefer iburst` (IPv6 fd00:ec2::123); on instances with the PTP hardware clock add `refclock PHC /dev/ptp0 poll 0 delay 0.000010 prefer` (CIS AL2023 mentions this). Amazon Linux ships this by default.
- Azure: use the host clock through PTP: `refclock PHC /dev/ptp_hyperv poll 3 dpoll -2 offset 0` (Azure images ship it); NTP servers as a second source.
- Google Cloud: `server metadata.google.internal iburst` (169.254.169.254).
- Put the provider source in the authorized-timeserver list the CIS audit checks.

Recommendations: 2.3.2, 2.3.4

### sshd settings and cloud-init

<a id="sshd-config"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** cloud-init writes sshd settings at first boot (e.g. /etc/ssh/sshd_config.d/50-cloud-init.conf with PasswordAuthentication) and sshd uses the first value it reads for a keyword, so a CIS value written later in the files is ignored.

**How:**

- Write the CIS sshd settings to a drop-in that is read first, e.g. `/etc/ssh/sshd_config.d/00-cis.conf` (the `Include` line must be at the top of sshd_config), or above the Include line; check the effective value with `sshd -T`.
- Set the matching cloud-init options so they do not fight the hardening: `ssh_pwauth: false`, `disable_root: true`.
- Keep the provider login paths working: EC2 Instance Connect and GCP OS Login add an `AuthorizedKeysCommand`; Azure and GCP agents manage `authorized_keys`.

Recommendations: 5.1.6, 5.1.7, 5.1.8, 5.1.10, 5.1.11, 5.1.12, 5.1.13, 5.1.14, 5.1.15, 5.1.16, 5.1.17, 5.1.18, 5.1.19, 5.1.20, 5.1.21, 5.1.22, 5.1.23, 5.1.25, 5.1.26, 5.1.27, 5.1.28, 5.1.29, 5.1.30, 5.1.31, 5.1.32, 5.1.33, 5.1.34, 5.1.35, 5.1.36, 5.1.37, 5.1.38

### sshd AllowUsers / AllowGroups

<a id="sshd-access"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** The cloud creates the login users: ec2-user / ubuntu / admin on AWS, the admin user chosen at creation on Azure, users from metadata SSH keys or OS Login on Google Cloud. A list that leaves them out locks everyone out.

**How:**

- Prefer `AllowGroups` with a group that the provisioning adds users to, and add the default user to it in the image or with cloud-init (`groups:`).
- AWS: include the AMI default user and `ssm-user` is not needed (Session Manager does not use sshd). Azure: include the deployment admin user / the Microsoft Entra login groups. Google Cloud: include `google-sudoers` members or the OS Login users.
- Test from a second session before closing the first one; keep the serial console as a recovery path.

Recommendations: 5.1.5

### SSH port forwarding

<a id="sshd-forwarding"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Is an SSH bastion/jump host or needs SSH port forwarding (ProxyJump, IDE remote) (`cis_ssh_forwarding_needed: true`)

**Why:** Bastion/jump hosts (ProxyJump uses TCP forwarding), database tunnels and IDE remote sessions need forwarding. SSM Session Manager port forwarding and GCP IAP TCP forwarding do not use sshd forwarding.

**How:**

- Bastions: allow forwarding only there (a `Match Group` block) and record the exception; elsewhere apply as written. Consider replacing bastions with SSM Session Manager, Azure Bastion or IAP.

Recommendations: 5.1.9

### SSH host key files

<a id="ssh-host-keys"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** cloud-init deletes and regenerates SSH host keys on the first boot of every instance, so permissions set in the image are not what the running instance has.

**How:**

- Re-apply and audit these controls after first boot (Ansible from user-data, SSM State Manager, Azure Machine Configuration, GCP OS Config), not only at image build.

Recommendations: 5.1.3, 5.1.4

### sudo password requirement (NOPASSWD)

<a id="sudo-password"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Admins log in with SSH keys only and have no password (the cloud default) (`cis_admins_have_passwords: false`)

**Why:** Cloud default users log in with SSH keys, have no password and get passwordless sudo from the platform: /etc/sudoers.d/90-cloud-init-users (ec2-user, ubuntu, ...), /etc/sudoers.d/ssm-agent-users (SSM Session Manager), the google-sudoers group / OS Login admin role. Removing NOPASSWD leaves nobody able to use sudo, and Ansible `become` fails.

**How:**

- Either give the admin accounts passwords (stored in Secrets Manager / Key Vault / Secret Manager) and pass them to Ansible as `ansible_become_password`, then remove NOPASSWD;
- or keep NOPASSWD for one automation/admin group, remove it everywhere else, and record the exception. Do this in the image and re-check after first boot, because cloud-init writes its sudoers file when it creates the user.

Recommendations: 5.2.5, 5.2.8

### Password expiry and inactivity for key-only cloud users

<a id="password-aging"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** cloud-init and the guest agents create users with useradd, so they get PASS_MAX_DAYS and the inactivity lock from login.defs / useradd defaults. When that (unused) password ages out, PAM's account check refuses or forces a password change even for SSH-key logins (CIS AL2023 notes this for ec2-user).

**How:**

- Apply the policy to accounts that have passwords. For key-only users keep the password field locked (`!` or `*`) and clear the aging: `chage -M 99999 -I -1 <user>`; the CIS audit only checks accounts with a password hash.
- Or give these users passwords and include them in normal rotation.

Recommendations: 5.4.1.1, 5.4.1.5, 5.4.3.5, 5.4.3.7

### Root password, single-user mode and bootloader password

<a id="root-recovery"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud images ship with root locked; the serial console (EC2 Serial Console, Azure Serial Console, GCP serial port) is the recovery path, and emergency mode then needs the root password and GRUB editing needs the bootloader password.

**How:**

- Generate a unique root and GRUB password per image or instance, store them in Secrets Manager / Key Vault / Secret Manager, and document the break-glass procedure.
- Keep the provider console arguments on the kernel command line (e.g. console=ttyS0) when editing GRUB.

Recommendations: 1.4.1, 1.4.4

### Kernel boot parameters (audit=1, audit_backlog_limit, SELinux/AppArmor, ...)

<a id="kernel-cmdline"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud images add their own kernel arguments, and Ubuntu cloud images override GRUB_CMDLINE_LINUX_DEFAULT from /etc/default/grub.d/50-cloudimg-settings.cfg, so edits to /etc/default/grub alone have no effect there.

**How:**

- RHEL family / Amazon Linux: `grubby --update-kernel ALL --args 'audit=1 audit_backlog_limit=8192'`.
- Ubuntu/Debian cloud images: add a later file, e.g. /etc/default/grub.d/99-cis.cfg that appends to `GRUB_CMDLINE_LINUX`, then `update-grub`; keep the console arguments.
- Reboot and check /proc/cmdline. Bake it into the image so every instance boots with it.

Recommendations: 1.3.1.2, 1.4.8, 1.4.9, 1.4.10, 6.3.1.2, 6.3.1.3, 6.3.1.5

### auditd action when the disk is full

<a id="audit-disk-full"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** `single` or `halt` on a full audit disk makes a cloud instance unreachable or stopped (an Auto Scaling group then replaces it), and `keep_logs` fills the disk.

**How:**

- Give /var/log/audit its own volume (see separate-volumes), alarm on its free space, and ship audit logs off the instance (CloudWatch agent, Azure Monitor Agent, Google Ops Agent, or rsyslog/audisp-remote).
- Then decide per risk: keep the CIS values (accepting the outage) or use `SYSLOG`/`SUSPEND` with alerting, and record the decision.

Recommendations: 6.2.3.8, 6.3.2.2, 6.3.2.3, 6.3.2.4, 6.3.2.5, 6.3.2.6, 6.3.2.7, 6.3.2.8, 6.3.2.9

### Remote log host / log off-loading

<a id="remote-logging"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** On cloud the usual collector is the provider's log service, which CIS checks do not recognise.

**How:**

- Either point rsyslog / systemd-journal-upload / audisp at your central collector (as CIS checks), or use CloudWatch agent / Azure Monitor Agent / Google Ops Agent and record it as the compensating control.
- Allow the collector endpoint in the host firewall.

Recommendations: 6.2.1.2.1, 6.2.1.2.2, 6.2.1.2.4, 6.2.2.7, 6.2.2.12, 6.2.2.13, 6.2.2.14, 6.2.2.15, 6.3.1.7

### AIDE file integrity

<a id="aide"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** A database built in the image does not match the instance after cloud-init and the agents change files on first boot; agent updates then raise alerts every day.

**How:**

- Initialise the database after first boot (or re-baseline it) and exclude paths the platform changes: /var/lib/cloud, /var/log, /var/lib/amazon/ssm, /var/lib/waagent, /var/lib/google, /etc/sudoers.d/90-cloud-init-users.
- Run the check off-peak: on burstable instances (t3, B-series, e2) a full scan uses CPU credits. Send the report to your log service.

Recommendations: 6.1.1, 6.1.2, 6.1.3, 6.1.4, 6.1.5, 6.1.6

### NFS client and rpcbind

<a id="nfs-client"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Mounts NFS shares (Amazon EFS, Azure Files NFS, Azure NetApp Files, Filestore) (`cis_uses_nfs: true`)

**Why:** Amazon EFS (amazon-efs-utils), Azure Files NFS / Azure NetApp Files and Filestore mounts need the NFS client package; NFSv3 mounts (some Filestore and NetApp volumes) also need rpcbind for locking.

**How:**

- NFS clients: keep nfs-utils / nfs-common and mask only `nfs-server`; keep rpcbind only for NFSv3 mounts. Other servers: apply as written.

Recommendations: 2.1.11

### Unconfined services (SELinux)

<a id="mac-unconfined"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud agents (amazon-ssm-agent, waagent, google-guest-agent) run unconfined on most images.

**How:**

- Review and record them as accepted, or confine them (AWS publishes an SELinux policy for the SSM agent, see CIS AL2023).

Recommendations: 1.3.1.6

### FIPS mode

<a id="fips"></a>AWS: **Image/launch** · Azure: **Image/launch** · Google Cloud: **Image/launch**

**Why:** FIPS mode must be enabled before keys are generated and needs a reboot.

**How:**

- Use the provider's FIPS images or enable FIPS at image build (`fips-mode-setup --enable`, reboot), then use the provider's FIPS endpoints for API calls.

Recommendations: 1.6.8

### Account lockout that includes root

<a id="faillock-root"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** On a cloud VM the serial console root login is the last recovery path; locking root after failed attempts can block it.

**How:**

- Set `root_unlock_time` (e.g. 60 s) and keep the root password in the secret store.

Recommendations: 5.3.3.1.3, 5.3.3.1.16, 5.3.3.1.17

### Smart card / multifactor login (STIG)

<a id="mfa-smartcard"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud VMs have no smart card reader on a console; administrators reach them over SSH, the agent shell or the serial console.

**How:**

- Put the multifactor step in front of the VM: IAM Identity Center/IAM with MFA for SSM Session Manager and EC2 Instance Connect, Microsoft Entra ID login with MFA (Conditional Access) on Azure, OS Login with 2-step verification on Google Cloud; or SSH certificates from a CA that requires MFA.
- Install the PIV/PKCS#11 packages only where users really sign in with smart cards (VDI), and record the compensating control elsewhere.

Recommendations: 1.6.11, 1.8.18, 1.12, 1.13, 5.3.3.6.1

### Hardware that cloud VMs do not have

<a id="no-hardware"></a>AWS: **N/A** · Azure: **N/A** · Google Cloud: **N/A**

**Why:** Cloud VMs have no Wi-Fi, Bluetooth or USB devices and server images have no desktop.

**How:**

- Harmless to apply; the audit passes because the component is absent.

Recommendations: 1.1.1.9, 1.1.2.11.1, 1.1.2.11.2, 1.1.2.11.3, 1.8.2, 1.8.3, 1.8.4, 1.8.5, 1.8.6, 1.8.7, 1.8.8, 1.8.9, 1.8.10, 1.8.11, 1.8.12, 1.8.14, 1.8.15, 1.8.16, 1.8.17, 2.1.20, 2.5.1, 2.5.2, 2.5.3, 2.5.4, 3.1.2, 3.1.3, 3.2.6

## Recommendations that apply as written (398)

No cloud-specific handling is needed for these on AWS, Azure or Google Cloud.

<details><summary>Show the list</summary>

| ID | Title |
|---|---|
| 1.1.1.1 | Ensure cramfs kernel module is not available |
| 1.1.1.2 | Ensure freevxfs kernel module is not available |
| 1.1.1.3 | Ensure hfs kernel module is not available |
| 1.1.1.4 | Ensure hfsplus kernel module is not available |
| 1.1.1.5 | Ensure jffs2 kernel module is not available |
| 1.1.1.10 | Ensure unused filesystems kernel modules are not available |
| 1.1.1.11 | Ensure the operating system disables the ability to load the firewire-core kernel module |
| 1.1.1.12 | Ensure a camera is not installed |
| 1.1.2.3.5 | Ensure file systems that contain user home directories are mounted with the nosuid option |
| 1.1.2.3.6 | Ensure file systems that contain user home directories are mounted with the "noexec" option |
| 1.1.2.8.1 | Ensure the "/boot" directory is mounted with the "nosuid" option |
| 1.1.2.9.1 | Ensure the "/boot/efi" directory is mounted with the "nosuid" option |
| 1.1.2.10.1 | Ensure file systems that are being NFS-imported are mounted with the "nodev" option |
| 1.1.2.10.2 | Ensure file systems being imported via NFS are mounted with the "nosuid" option |
| 1.1.2.10.3 | Ensure file systems being imported via NFS are mounted with the "noexec" option |
| 1.1.3.1 | Ensure all information at rest is encrypted |
| 1.2.1.1 | Ensure GPG keys are configured |
| 1.2.1.2 | Ensure gpgcheck is globally activated |
| 1.2.1.3 | Ensure repo_gpgcheck is globally activated |
| 1.2.1.4 | Ensure package manager repositories are configured |
| 1.2.1.5 | Ensure DNF is configured to perform a signature check on local packages |
| 1.2.1.6 | Ensure cryptographic verification of vendor software packages |
| 1.2.2.1 | Ensure updates, patches, and additional security software are installed |
| 1.2.2.2 | Ensure vendor packaged system security patches and updates are installed |
| 1.2.2.3 | Ensure Operating System is a vendor-supported release |
| 1.2.2.4 | Ensure the operating system removes all software components after updated versions have been installed |
| 1.3.1.1 | Ensure SELinux is installed |
| 1.3.1.3 | Ensure SELinux policy is configured |
| 1.3.1.4 | Ensure the SELinux mode is not disabled |
| 1.3.1.5 | Ensure the SELinux mode is enforcing |
| 1.3.1.7 | Ensure the MCS Translation Service (mcstrans) is not installed |
| 1.3.1.8 | Ensure the operating system has the policycoreutils package installed |
| 1.3.1.9 | Ensure SETroubleshoot is not installed |
| 1.3.1.10 | Ensure SELinux prevents nonprivileged users from executing privileged functions |
| 1.3.1.11 | Ensure SELinux targeted policy is configured |
| 1.4.2 | Ensure access to bootloader config is configured |
| 1.4.3 | Ensure the operating system requires authentication for rescue mode |
| 1.4.5 | Ensure a unique name is set as the superusers account (BIOS) |
| 1.4.6 | Ensure a unique name is set as the superusers account (UEFI) |
| 1.4.7 | Ensure the operating system is not configured to reboot the system when Ctrl-Alt-Delete is pressed seven times within two seconds |
| 1.5.1 | Ensure address space layout randomization is enabled |
| 1.5.2 | Ensure ptrace_scope is restricted |
| 1.5.3 | Ensure core dump backtraces are disabled |
| 1.5.4 | Ensure core dump storage is disabled |
| 1.5.5 | Ensure the storing of core dumps is disabled |
| 1.5.6 | Ensure the operating system is not configured to acquire save or process core dumps |
| 1.5.7 | Ensure kernel core dumps are disabled unless needed |
| 1.5.8 | Ensure the operating system enables hardening for the BPF JIT |
| 1.5.9 | Ensure kernel page-table isolation is enabled |
| 1.5.10 | Ensure the NX (no-execution) bit flag is set on the system |
| 1.5.11 | Ensure the operating system disables the use of user namespaces |
| 1.5.12 | Ensure kernel image loading is disabled |
| 1.5.13 | Ensure the operating system is configured to enable DAC on symlinks |
| 1.5.14 | Ensure the operating system is configured to boot to the command line |
| 1.5.15 | Ensure the operating system is configured to enable DAC on hardlinks |
| 1.5.16 | Ensure the operating system restricts exposed kernel pointer addresses access |
| 1.5.17 | Ensure the operating system is configured to restrict access to the kernel message buffer |
| 1.5.18 | Ensure the operating system disables core dumps for all users |
| 1.5.19 | Ensure the operating system is configured to prevent kernel profiling by unprivileged users |
| 1.5.20 | Ensure the operating system restricts usage of ptrace to descendant processes |
| 1.5.21 | Ensure the operating system prevents privilege escalation through the kernel by disabling access to the bpf syscall |
| 1.5.22 | Ensure the operating system is not configured to reboot the system when Ctrl-Alt-Delete is pressed |
| 1.5.23 | Ensure the operating system implements the Endpoint Security for Linux Threat Prevention tool |
| 1.6.1 | Ensure system wide crypto policy is not set to legacy |
| 1.6.2 | Ensure system wide crypto policy is not set in sshd configuration |
| 1.6.3 | Ensure system wide crypto policy disables sha1 hash and signature support |
| 1.6.4 | Ensure system wide crypto policy disables macs less than 128 bits |
| 1.6.5 | Ensure system wide crypto policy disables cbc for ssh |
| 1.6.6 | Ensure system wide crypto policy disables chacha20- poly1305 for ssh |
| 1.6.7 | Ensure system wide crypto policy disables EtM for ssh |
| 1.6.9 | Ensure PKI-based authentication has valid certificates |
| 1.6.10 | Ensure system-wide crypto policies are in effect |
| 1.6.12 | Ensure the OpenSSL library is configured to use only ciphers employing FIPS 140-2-approved algorithms |
| 1.6.13 | Ensure the OpenSSL library is configured to use only DoD- approved TLS encryption |
| 1.6.14 | Ensure the GnuTLS library is configured to only allow DoD- approved SSL/TLS Versions |
| 1.7.1 | Ensure message of the day is configured properly |
| 1.7.2 | Ensure local login warning banner is configured properly |
| 1.7.3 | Ensure remote login warning banner is configured properly |
| 1.7.4 | Ensure access to /etc/motd is configured |
| 1.7.5 | Ensure access to /etc/issue is configured |
| 1.7.6 | Ensure access to /etc/issue.net is configured |
| 1.7.7 | Ensure the operating system displays the Standard Mandatory DoD Notice and Consent Banner before granting access to the operating system via a command line user logon |
| 1.8.1 | Ensure GNOME Display Manager is removed |
| 1.8.13 | Ensure XDMCP is not enabled |
| 1.8.19 | Ensure the operating system enables a user's session lock until that user re-establishes access |
| 1.9 | Ensure the "tmux" package installed |
| 1.10 | Ensure the system has the packages required to enable the hardware random number generator entropy gatherer service |
| 1.11 | Ensure the mailx package is installed |
| 2.1.1 | Ensure autofs services are not in use |
| 2.1.2 | Ensure avahi daemon services are not in use |
| 2.1.3 | Ensure dhcp server services are not in use |
| 2.1.4 | Ensure dns server services are not in use |
| 2.1.5 | Ensure dnsmasq services are not in use |
| 2.1.6 | Ensure ftp server services are not in use |
| 2.1.7 | Ensure message access server services are not in use |
| 2.1.8 | Ensure network file system services are not in use |
| 2.1.9 | Ensure nis server services are not in use |
| 2.1.10 | Ensure print server services are not in use |
| 2.1.12 | Ensure rsync services are not in use |
| 2.1.13 | Ensure samba file server services are not in use |
| 2.1.14 | Ensure snmp services are not in use |
| 2.1.15 | Ensure telnet server services are not in use |
| 2.1.16 | Ensure tftp server services are not in use |
| 2.1.17 | Ensure web proxy server services are not in use |
| 2.1.18 | Ensure web server services are not in use |
| 2.1.19 | Ensure xinetd services are not in use |
| 2.1.21 | Ensure only approved services are listening on a network interface |
| 2.1.22 | Ensure automated bug reporting tools are not installed |
| 2.1.23 | Ensure mail transfer agents are configured for local-only mode |
| 2.1.24 | Ensure the sendmail package is not installed |
| 2.1.25 | Ensure the rsh-server package is not installed |
| 2.1.26 | Ensure system daemons are prevented from using Kerberos for authentication |
| 2.1.27 | Ensure the operating system is configured to mask the debug-shell systemd service |
| 2.1.28 | Ensure the gssproxy package has not been installed on the system |
| 2.1.29 | Ensure the iprutils package has not been installed on the system |
| 2.1.30 | Ensure the krb5-server package has not been installed on the system |
| 2.1.31 | Ensure a TFTP server has not been installed on the system |
| 2.1.32 | Ensure the tuned package has not been installed on the system |
| 2.1.33 | Ensure the operating system has enabled the hardware random number generator entropy gatherer service |
| 2.1.34 | Ensure the operating system is configured to prevent unrestricted mail relaying |
| 2.1.35 | Ensure the TFTP daemon is configured to operate in secure mode |
| 2.2.1 | Ensure ftp client is not installed |
| 2.2.2 | Ensure ldap client is not installed |
| 2.2.3 | Ensure nis client is not installed |
| 2.2.4 | Ensure telnet client is not installed |
| 2.2.5 | Ensure tftp client is not installed |
| 2.2.6 | Ensure krb5-workstation is not installed |
| 2.3.1 | Ensure time synchronization is in use |
| 2.3.3 | Ensure chrony is not run as the root user |
| 2.3.5 | Ensure the operating system disables network management of the chrony daemon |
| 2.3.6 | Ensure the operating system disables the chrony daemon from acting as a server |
| 2.4.1.1 | Ensure cron daemon is enabled and active |
| 2.4.1.2 | Ensure permissions on /etc/crontab are configured |
| 2.4.1.3 | Ensure permissions on /etc/cron.hourly are configured |
| 2.4.1.4 | Ensure permissions on /etc/cron.daily are configured |
| 2.4.1.5 | Ensure permissions on /etc/cron.weekly are configured |
| 2.4.1.6 | Ensure permissions on /etc/cron.monthly are configured |
| 2.4.1.7 | Ensure permissions on /etc/cron.d are configured |
| 2.4.1.8 | Ensure crontab is restricted to authorized users |
| 2.4.2.1 | Ensure at is restricted to authorized users |
| 2.6.1 | Ensure fapolicyd is installed |
| 2.6.2 | Ensure fapolicyd employs a deny-all, permit-by-exception policy |
| 2.6.3 | Ensure fapolicyd is enabled and running |
| 3.1.1 | Ensure IPv6 status is identified |
| 3.1.4 | Ensure network interfaces are not in promiscuous mode |
| 3.2.1 | Ensure dccp kernel module is not available |
| 3.2.2 | Ensure tipc kernel module is not available |
| 3.2.3 | Ensure rds kernel module is not available |
| 3.2.4 | Ensure sctp kernel module is not available |
| 3.2.5 | Ensure atm kernel module is not available |
| 3.2.7 | Ensure can kernel module is not available |
| 3.3.2 | Ensure packet redirect sending is disabled |
| 3.3.3 | Ensure bogus icmp responses are ignored |
| 3.3.4 | Ensure broadcast icmp requests are ignored |
| 3.3.5 | Ensure icmp redirects are not accepted |
| 3.3.6 | Ensure secure icmp redirects are not accepted |
| 3.3.8 | Ensure source routed packets are not accepted |
| 3.3.9 | Ensure suspicious packets are logged |
| 3.3.10 | Ensure tcp syn cookies is enabled |
| 3.4 | Ensure at least two name servers are configured if using DNS resolution |
| 4.1.4 | Ensure nftables is installed |
| 4.1.5 | Ensure a single firewall configuration utility is in use |
| 4.1.7 | Ensure "firewalld" is installed |
| 5.1.1 | Ensure openssh-server is installed |
| 5.1.2 | Ensure permissions on /etc/ssh/sshd_config are configured |
| 5.1.24 | Ensure sshd private key files have a passcode |
| 5.1.39 | Ensure SSH is loaded and active |
| 5.2.1 | Ensure sudo is installed |
| 5.2.2 | Ensure the sudoers file has the default include directory |
| 5.2.3 | Ensure sudo commands use pty |
| 5.2.4 | Ensure sudo log file exists |
| 5.2.6 | Ensure the sudoers file restricts sudo access to authorized personnel |
| 5.2.7 | Ensure re-authentication for privilege escalation is not disabled globally |
| 5.2.9 | Ensure sudo timestamp_timeout is configured |
| 5.2.10 | Ensure access to the su command is restricted |
| 5.2.11 | Ensure pam_succeed_if does not exist in /etc/pam.d/sudo |
| 5.3.1.1 | Ensure latest version of pam is installed |
| 5.3.1.2 | Ensure latest version of authselect is installed |
| 5.3.2.1 | Ensure active authselect profile includes pam modules |
| 5.3.2.2 | Ensure pam_faillock module is enabled |
| 5.3.2.3 | Ensure pam_pwquality module is enabled |
| 5.3.2.4 | Ensure pam_pwhistory module is enabled |
| 5.3.2.5 | Ensure pam_unix module is enabled |
| 5.3.3.1.1 | Ensure password failed attempts lockout is configured |
| 5.3.3.1.2 | Ensure password unlock time is configured |
| 5.3.3.1.4 | Ensure deny is configured on the pam_faillock module |
| 5.3.3.1.5 | Ensure deny is configured in /etc/security/faillock.conf |
| 5.3.3.1.6 | Ensure fail_interval is configured on the pam_faillock module |
| 5.3.3.1.7 | Ensure fail_interval is configured in /etc/security/faillock.conf |
| 5.3.3.1.8 | Ensure unlock_time is configured on the pam_faillock module |
| 5.3.3.1.9 | Ensure unlock_time is configured in /etc/security/faillock.conf |
| 5.3.3.1.10 | Ensure dir is configured on the pam_faillock module |
| 5.3.3.1.11 | Ensure dir is configured in /etc/security/faillock.conf |
| 5.3.3.1.12 | Ensure silent is set on the pam_faillock module |
| 5.3.3.1.13 | Ensure silent is set in /etc/security/faillock.conf |
| 5.3.3.1.14 | Ensure audit is set on the pam_faillock module |
| 5.3.3.1.15 | Ensure audit is set in /etc/security/faillock.conf |
| 5.3.3.1.18 | Ensure the use of a non-default faillock tally directory while SELinux enforces a targeted policy |
| 5.3.3.1.19 | Ensure the use of a non-default faillock tally directory on the pam_faillock module while SELinux enforces a targeted policy |
| 5.3.3.2.1 | Ensure password number of changed characters is configured |
| 5.3.3.2.2 | Ensure password length is configured |
| 5.3.3.2.3 | Ensure password complexity is configured |
| 5.3.3.2.4 | Ensure password same consecutive characters is configured |
| 5.3.3.2.5 | Ensure password maximum sequential characters is configured |
| 5.3.3.2.6 | Ensure password dictionary check is enabled |
| 5.3.3.2.7 | Ensure password quality is enforced for the root user |
| 5.3.3.2.8 | Ensure the operating system enforces a minimum 15- character password length |
| 5.3.3.2.9 | Ensure ucredit is configured in /etc/security/pwquality.conf |
| 5.3.3.2.10 | Ensure lcredit is configured in /etc/security/pwquality.conf |
| 5.3.3.2.11 | Ensure dcredit is configured in /etc/security/pwquality.conf |
| 5.3.3.2.12 | Ensure ocredit is configured in /etc/security/pwquality.conf |
| 5.3.3.2.13 | Ensure maxclassrepeat is configured in /etc/security/pwquality.conf |
| 5.3.3.2.14 | Ensure minclass is configured in /etc/security/pwquality.conf |
| 5.3.3.2.15 | Ensure difok is configured in /etc/security/pwquality.conf |
| 5.3.3.2.16 | Ensure dictcheck is configured |
| 5.3.3.2.17 | Ensure retry is configured on the pam_pwquality module in /etc/pam.d/system-auth |
| 5.3.3.2.18 | Ensure retry is configured on the pam_pwquality module in /etc/pam.d/password-auth |
| 5.3.3.2.19 | Ensure retry is configured in /etc/security/pwquality.conf |
| 5.3.3.3.1 | Ensure password history remember is configured |
| 5.3.3.3.2 | Ensure password history is enforced for the root user |
| 5.3.3.3.3 | Ensure pam_pwhistory includes use_authtok |
| 5.3.3.3.4 | Ensure remember is configured on the pam_pwhistory module in /etc/pam.d/password-auth |
| 5.3.3.3.5 | Ensure remember is configured on the pam_pwhistory module in /etc/pam.d/system-auth |
| 5.3.3.4.1 | Ensure pam_unix does not include nullok |
| 5.3.3.4.2 | Ensure pam_unix does not include remember |
| 5.3.3.4.3 | Ensure pam_unix includes a strong password hashing algorithm |
| 5.3.3.4.4 | Ensure pam_unix includes use_authtok |
| 5.3.3.4.5 | Ensure pam_unix includes a FIPS 140-2 approved hashing algorithm |
| 5.3.3.5.1 | Ensure the date and time of the last successful account logon upon logon is displayed |
| 5.3.3.6.2 | Ensure SSSD prohibits the use of cached authentications after one day |
| 5.3.3.6.3 | Ensure the certificate of the user or group is mapped to the corresponding user or group in the "sssd.conf" file |
| 5.4.1.2 | Ensure minimum password days is configured |
| 5.4.1.3 | Ensure password expiration warning days is configured |
| 5.4.1.4 | Ensure strong password hashing algorithm is configured |
| 5.4.1.6 | Ensure all users last password change date is in the past |
| 5.4.1.7 | Ensure passwords use FIPS 140-2 approved cryptographic hashing algorithm |
| 5.4.1.8 | Ensure minimum number of hashing rounds is configured |
| 5.4.1.9 | Ensure existing passwords use FIPS 140-2 approved cryptographic hashing algorithm |
| 5.4.1.10 | Ensure temporary accounts have been provisioned with an expiration date of 72 hours |
| 5.4.1.11 | Ensure fail_delay is configured |
| 5.4.1.12 | Ensure pass_min_len is configured |
| 5.4.1.13 | Ensure the maximum time period for existing passwords is restricted to 60 days |
| 5.4.2.1 | Ensure root is the only UID 0 account |
| 5.4.2.2 | Ensure root is the only GID 0 account |
| 5.4.2.3 | Ensure group root is the only GID 0 group |
| 5.4.2.4 | Ensure root account access is controlled |
| 5.4.2.5 | Ensure root path integrity |
| 5.4.2.6 | Ensure root user umask is configured |
| 5.4.2.7 | Ensure system accounts do not have a valid login shell |
| 5.4.2.8 | Ensure accounts without a valid login shell are locked |
| 5.4.2.9 | Ensure all accounts on the system are assigned to an active system, application, or user account |
| 5.4.3.1 | Ensure nologin is not listed in /etc/shells |
| 5.4.3.2 | Ensure default user shell timeout is configured |
| 5.4.3.3 | Ensure default user umask is configured |
| 5.4.3.4 | Ensure emergency accounts have been provisioned with an expiration date of 72 hours |
| 5.4.3.6 | Ensure the operating system defines default permissions for all authenticated users in such a way that the user can only read and modify their own files |
| 5.4.3.8 | Ensure the umask default for installed shells is "077" |
| 5.4.3.9 | Ensure the default umask for all local interactive users is "077" |
| 5.4.3.10 | Ensure the operating system initiates a session lock after 15 minutes of inactivity |
| 5.4.3.11 | Ensure the operating system prevents users from disabling the tmux terminal multiplexer |
| 5.4.3.12 | Ensure the operating system's shell initialization file is configured to start each shell with the tmux terminal multiplexer |
| 5.4.3.13 | Ensure the operating system enables the user to initiate a session lock |
| 5.4.3.14 | Ensure the number of concurrent sessions is configured |
| 5.4.3.15 | Ensure all local interactive users are assigned a home directory upon creation |
| 5.4.3.16 | Ensure StopIdleSessionSec is configured |
| 6.2.1.1.1 | Ensure journald service is enabled and active |
| 6.2.1.1.2 | Ensure journald log file access is configured |
| 6.2.1.1.3 | Ensure journald log file rotation is configured |
| 6.2.1.1.4 | Ensure journald ForwardToSyslog is disabled |
| 6.2.1.1.5 | Ensure journald Storage is configured |
| 6.2.1.1.6 | Ensure journald Compress is configured |
| 6.2.1.2.3 | Ensure systemd-journal-upload is enabled and active |
| 6.2.2.1 | Ensure rsyslog is installed |
| 6.2.2.2 | Ensure rsyslog service is enabled and active |
| 6.2.2.3 | Ensure all remote access methods are monitored |
| 6.2.2.4 | Ensure journald is configured to send logs to rsyslog |
| 6.2.2.5 | Ensure rsyslog log file creation mode is configured |
| 6.2.2.6 | Ensure rsyslog logging is configured |
| 6.2.2.8 | Ensure rsyslog is not configured to receive logs from a remote client |
| 6.2.2.9 | Ensure logrotate is configured |
| 6.2.2.10 | Ensure rsyslog is configured to log cron events |
| 6.2.2.11 | Ensure the rsyslog service is enabled and active |
| 6.2.3.1 | Ensure access to all logfiles has been configured |
| 6.2.3.2 | Ensure /var/log/messages mode is configured |
| 6.2.3.3 | Ensure /var/log/messages owner is configured |
| 6.2.3.4 | Ensure /var/log/messages group owner is configured |
| 6.2.3.5 | Ensure /var/log is mode is configured |
| 6.2.3.6 | Ensure /var/log owner is configured |
| 6.2.3.7 | Ensure /var/log group owner is configured |
| 6.3.1.1 | Ensure auditd packages are installed |
| 6.3.1.4 | Ensure auditd service is enabled and active |
| 6.3.1.6 | Ensure the operating system's audit daemon is configured to include local events |
| 6.3.1.8 | Ensure the operating system's audit daemon is configured to resolve audit information before writing to disk |
| 6.3.2.1 | Ensure audit log storage size is configured |
| 6.3.3.1 | Ensure changes to system administration scope (sudoers) is collected |
| 6.3.3.2 | Ensure actions as another user are always logged |
| 6.3.3.3 | Ensure events that modify the sudo log file are collected |
| 6.3.3.4 | Ensure events that modify date and time information are collected |
| 6.3.3.5 | Ensure events that modify the system's network environment are collected |
| 6.3.3.6 | Ensure use of privileged commands are collected |
| 6.3.3.7 | Ensure unsuccessful file access attempts are collected |
| 6.3.3.8 | Ensure events that modify user/group information are collected |
| 6.3.3.9 | Ensure discretionary access control permission modification events are collected |
| 6.3.3.10 | Ensure successful file system mounts are collected |
| 6.3.3.11 | Ensure session initiation information is collected |
| 6.3.3.12 | Ensure login and logout events are collected |
| 6.3.3.13 | Ensure file deletion events by users are collected |
| 6.3.3.14 | Ensure events that modify the system's Mandatory Access Controls are collected |
| 6.3.3.15 | Ensure successful and unsuccessful attempts to use the chcon command are collected |
| 6.3.3.16 | Ensure successful and unsuccessful attempts to use the setfacl command are collected |
| 6.3.3.17 | Ensure successful and unsuccessful attempts to use the chacl command are collected |
| 6.3.3.18 | Ensure successful and unsuccessful attempts to use the usermod command are collected |
| 6.3.3.19 | Ensure kernel module loading unloading and modification is collected |
| 6.3.3.20 | Ensure the audit configuration is immutable |
| 6.3.3.21 | Ensure the running and on disk configuration is the same |
| 6.3.3.22 | Ensure successful and unsuccessful attempts to use the su command are collected |
| 6.3.3.23 | Ensure successful and unsuccessful attempts to use the sudo command are collected |
| 6.3.3.24 | Ensure successful and unsuccessful attempts to use the chsh command are collected |
| 6.3.3.25 | Ensure successful and unsuccessful attempts to use the crontab command are collected |
| 6.3.3.26 | Ensure successful and unsuccessful attempts to use the gpasswd command are collected |
| 6.3.3.27 | Ensure successful and unsuccessful attempts to use the newgrp command are collected |
| 6.3.3.28 | Ensure successful and unsuccessful attempts to use the pam_timestamp_check command are collected |
| 6.3.3.29 | Ensure successful and unsuccessful attempts to use the ssh-keysign command are collected |
| 6.3.3.30 | Ensure successful and unsuccessful attempts to use the unix_chkpwd command are collected |
| 6.3.3.31 | Ensure successful and unsuccessful attempts to use the setsebool command are collected |
| 6.3.3.32 | Ensure successful and unsuccessful attempts to use the userhelper command are collected |
| 6.3.3.33 | Ensure successful and unsuccessful attempts to use the setfiles command are collected |
| 6.3.3.34 | Ensure successful and unsuccessful attempts to use the semanage command are collected |
| 6.3.3.35 | Ensure successful and unsuccessful attempts to use the postqueue command are collected |
| 6.3.3.36 | Ensure successful and unsuccessful attempts to use the postdrop command are collected |
| 6.3.3.37 | Ensure successful and unsuccessful attempts to use the unix_update command are collected |
| 6.3.3.38 | Ensure successful and unsuccessful attempts to use the umount command are collected |
| 6.3.3.39 | Ensure successful and unsuccessful attempts to use the mount command are collected |
| 6.3.3.40 | Ensure successful and unsuccessful attempts to use the ssh-agent command are collected |
| 6.3.3.41 | Ensure successful and unsuccessful attempts to use the passwd command are collected |
| 6.3.3.42 | Ensure successful and unsuccessful attempts to use the chage command are collected |
| 6.3.3.43 | Ensure the audit system prevents unauthorized changes to logon UIDs |
| 6.3.3.44 | Ensure successful and unsuccessful modifications to the faillock file are collected |
| 6.3.4.1 | Ensure the audit log file directory mode is configured |
| 6.3.4.2 | Ensure audit log files mode is configured |
| 6.3.4.3 | Ensure audit log files owner is configured |
| 6.3.4.4 | Ensure audit log files group owner is configured |
| 6.3.4.5 | Ensure audit configuration files mode is configured |
| 6.3.4.6 | Ensure audit configuration files owner is configured |
| 6.3.4.7 | Ensure audit configuration files group owner is configured |
| 6.3.4.8 | Ensure audit tools mode is configured |
| 6.3.4.9 | Ensure audit tools owner is configured |
| 6.3.4.10 | Ensure audit tools group owner is configured |
| 6.3.4.11 | Ensure the audit logs are group-owned by root |
| 6.3.4.12 | Ensure audit tools are mode 0755 or more restrictive |
| 6.3.4.13 | Ensure the audit tools are owned by root |
| 6.3.4.14 | Ensure audit tools are group owned by root |
| 6.3.4.15 | Ensure the audit log file directories are mode 0700 or more restrictive |
| 6.3.4.16 | Ensure the audit log file directory is owned by root |
| 6.3.4.17 | Ensure audit log files group owner is root |
| 6.3.4.18 | Ensure audit log files are mode 0600 or more restrictive |
| 7.1.1 | Ensure permissions on /etc/passwd are configured |
| 7.1.2 | Ensure permissions on /etc/passwd- are configured |
| 7.1.3 | Ensure permissions on /etc/group are configured |
| 7.1.4 | Ensure permissions on /etc/group- are configured |
| 7.1.5 | Ensure permissions on /etc/shadow are configured |
| 7.1.6 | Ensure permissions on /etc/shadow- are configured |
| 7.1.7 | Ensure permissions on /etc/gshadow are configured |
| 7.1.8 | Ensure permissions on /etc/gshadow- are configured |
| 7.1.9 | Ensure permissions on /etc/shells are configured |
| 7.1.10 | Ensure permissions on /etc/security/opasswd are configured |
| 7.1.11 | Ensure world writable files and directories are secured |
| 7.1.12 | Ensure no files or directories without an owner and a group exist |
| 7.1.13 | Ensure SUID and SGID files are reviewed |
| 7.1.14 | Ensure there are no ".shosts" files on the operating system |
| 7.1.15 | Ensure there are no "shosts.equiv" files on the operating system |
| 7.1.16 | Ensure system-wide shared library directories have mode 755 or less permissive |
| 7.1.17 | Ensure system-wide shared library directories must be owned by root |
| 7.1.18 | Ensure the system-wide shared library directories are group-owned by root or a system account |
| 7.1.19 | Ensure world-writable directories owner is configured |
| 7.1.20 | Ensure world-writable directories group-owner is configured |
| 7.1.21 | Ensure local initialization files do not execute world- writable programs |
| 7.1.22 | Ensure the /bin /sbin /usr/bin /usr/sbin /usr/local/bin and /usr/local/sbin directories are mode 0755 or more restrictive |
| 7.1.23 | Ensure the /bin /sbin /usr/bin /usr/sbin /usr/local/bin and /usr/local/sbin directories are owned by root |
| 7.1.24 | Ensure the /bin /sbin /usr/bin /usr/sbin /usr/local/bin and /usr/local/sbin directories are group-owned by root |
| 7.1.25 | Ensure the system-wide shared library files are mode 0755 or more restrictive |
| 7.1.26 | Ensure the system-wide shared library files are owned by root |
| 7.1.27 | Ensure the system-wide shared library files are group- owned by root |
| 7.2.1 | Ensure accounts in /etc/passwd use shadowed passwords |
| 7.2.2 | Ensure /etc/shadow password fields are not empty |
| 7.2.3 | Ensure all groups in /etc/passwd exist in /etc/group |
| 7.2.4 | Ensure shadow group is empty |
| 7.2.5 | Ensure no duplicate UIDs exist |
| 7.2.6 | Ensure no duplicate GIDs exist |
| 7.2.7 | Ensure no duplicate user names exist |
| 7.2.8 | Ensure no duplicate group names exist |
| 7.2.9 | Ensure local interactive user home directories are configured |
| 7.2.10 | Ensure local interactive user dot files access is configured |
| 7.2.11 | Ensure all files and directories in the local interactive user home directory are group-owned by a group that the user is a member of |
| 7.2.12 | Ensure all files and directories in a local interactive user home directory are mode 0750 or more restrictive |
| 7.2.13 | Ensure all local initialization files are mode 0740 or more restrictive |
| 7.2.14 | Ensure local interactive user home directories group-owner is their primary GID |
| 7.2.15 | Ensure file executable search path statements do not share sensitive home directory information |

</details>
