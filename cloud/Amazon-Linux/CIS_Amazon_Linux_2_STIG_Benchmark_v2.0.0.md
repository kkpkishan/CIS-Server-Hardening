# Cloud deployment notes: CIS Amazon Linux 2 STIG Benchmark v2.0.0

How to apply this benchmark on **AWS, Azure and Google Cloud** VMs: which recommendations apply as written, which need cloud-specific settings, and which conflict with a cloud feature. Read [the cloud guide](../README.md) first for the statuses, the hardening workflow and the platform reference.

Source: [`extracted/Amazon-Linux/CIS_Amazon_Linux_2_STIG_Benchmark_v2.0.0`](../../extracted/Amazon-Linux/CIS_Amazon_Linux_2_STIG_Benchmark_v2.0.0/README.md) · 380 recommendations · machine-readable: [`CIS_Amazon_Linux_2_STIG_Benchmark_v2.0.0.json`](CIS_Amazon_Linux_2_STIG_Benchmark_v2.0.0.json)

| Status | AWS | Azure | Google Cloud |
|---|---|---|---|
| **Skip**: do not apply on this cloud | 0 | 1 | 0 |
| **Conditional**: apply unless the workload condition is true | 10 | 10 | 10 |
| **Image/launch**: do at image build / instance launch | 10 | 10 | 10 |
| **Adjust**: apply with cloud-specific settings | 87 | 87 | 87 |
| **N/A**: the hardware/component does not exist on cloud VMs; harmless to apply | 12 | 12 | 12 |
| **Apply**: apply as written | 261 | 260 | 261 |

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
| 1.1.1.2 | Ensure mounting of squashfs filesystems is disabled | Conditional | Conditional | Conditional | [squashfs kernel module (snaps)](#kmod-squashfs) |
| 1.1.1.3 | Ensure mounting of udf filesystems is disabled | Apply | Skip | Apply | [udf kernel module (Azure provisioning)](#kmod-udf) |
| 1.1.3 | Ensure noexec option set on /tmp partition | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 1.1.4 | Ensure nodev option set on /tmp partition | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 1.1.5 | Ensure nosuid option set on /tmp partition | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 1.1.6 | Ensure /dev/shm is configured | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 1.1.7 | Ensure noexec option set on /dev/shm partition | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 1.1.8 | Ensure nodev option set on /dev/shm partition | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 1.1.9 | Ensure nosuid option set on /dev/shm partition | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 1.1.10 | Ensure separate partition exists for /var | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.11 | Ensure separate partition exists for /var/tmp | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.12 | Ensure /var/tmp partition includes the noexec option | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.13 | Ensure /var/tmp partition includes the nodev option | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.14 | Ensure /var/tmp partition includes the nosuid option | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.15 | Ensure separate partition exists for /var/log | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.16 | Ensure separate partition exists for /var/log/audit | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.17 | Ensure separate partition exists for /home | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.18 | Ensure /home partition includes the nodev option | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.20 | Ensure removable media partitions include noexec option | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.1.21 | Ensure nodev option set on removable media partitions | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.1.22 | Ensure nosuid option set on removable media partitions | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.1.28 | Disable USB Storage | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.3.1 | Ensure AIDE is installed | Adjust | Adjust | Adjust | [AIDE file integrity](#aide) |
| 1.3.2 | Ensure filesystem integrity is regularly checked | Adjust | Adjust | Adjust | [AIDE file integrity](#aide) |
| 1.3.3 | Ensure AIDE is configured to verify ACLs | Adjust | Adjust | Adjust | [AIDE file integrity](#aide) |
| 1.3.4 | Ensure AIDE is configured to verify XATTRS | Adjust | Adjust | Adjust | [AIDE file integrity](#aide) |
| 1.3.5 | Ensure AIDE is configured to use FIPS 140-2 | Adjust | Adjust | Adjust | [AIDE file integrity](#aide) |
| 1.4.1 | Ensure bootloader password is set | Adjust | Adjust | Adjust | [Root password, single-user mode and bootloader password](#root-recovery) |
| 1.4.3 | Ensure authentication required for single user mode | Adjust | Adjust | Adjust | [Root password, single-user mode and bootloader password](#root-recovery) |
| 1.4.4 | Ensure boot loader does not allow removable media | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.4.5 | Ensure version 7.2 or newer booted with a BIOS have a unique name for the grub superusers account | Adjust | Adjust | Adjust | [Root password, single-user mode and bootloader password](#root-recovery) |
| 1.4.6 | Ensure version 7.2 or newer booted with UEFI have a unique name for the grub superusers account | Adjust | Adjust | Adjust | [Root password, single-user mode and bootloader password](#root-recovery) |
| 1.5.9 | Ensure NIST FIPS-validated cryptography is configured | Image/launch | Image/launch | Image/launch | [FIPS mode](#fips) |
| 1.6.1.2 | Ensure SELinux is not disabled in bootloader configuration | Adjust | Adjust | Adjust | [Kernel boot parameters (audit=1, audit_backlog_limit, SELinux/AppArmor, ...)](#kernel-cmdline) |
| 1.6.1.6 | Ensure no unconfined services exist | Adjust | Adjust | Adjust | [Unconfined services (SELinux)](#mac-unconfined) |
| 1.8.1 | Ensure GDM login banner is configured | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.8.2 | Ensure Standard Mandatory DoD Notice and Consent Banner displayed via a graphical user logon | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.8.3 | Ensure GDM session lock is enabled | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.8.5 | Ensure users must authenticate users using MFA via a graphical user logon | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.8.15 | Ensure graphical user interface automounter is disabled | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.10 | Ensure required packages for multifactor authentication are installed | Adjust | Adjust | Adjust | [Smart card / multifactor login (STIG)](#mfa-smartcard) |
| 2.2.1.2 | Ensure chrony is configured | Adjust | Adjust | Adjust | [Time synchronization server](#time-sync) |
| 2.2.1.3 | Ensure ntp is configured | Adjust | Adjust | Adjust | [Time synchronization server](#time-sync) |
| 2.2.2 | Ensure X11 Server components are not installed | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 2.2.17 | Ensure nfs-utils is not installed or the nfs-server service is masked | Conditional | Conditional | Conditional | [NFS client and rpcbind](#nfs-client) |
| 2.2.18 | Ensure rpcbind is not installed or the rpcbind services are masked | Conditional | Conditional | Conditional | [NFS client and rpcbind](#nfs-client) |
| 3.1.1 | Disable IPv6 | Conditional | Conditional | Conditional | [Disable IPv6](#ipv6-disable) |
| 3.1.2 | Ensure wireless interfaces are disabled | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 3.2.1 | Ensure IP forwarding is disabled | Conditional | Conditional | Conditional | [IP forwarding](#ip-forwarding) |
| 3.3.8 | Ensure Reverse Path Filtering is enabled | Conditional | Conditional | Conditional | [Reverse path filtering](#rp-filter) |
| 3.3.10 | Ensure IPv6 router advertisements are not accepted | Conditional | Conditional | Conditional | [IPv6 router advertisements](#ipv6-ra) |
| 3.5.1.4 | Ensure firewalld service enabled and running | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.5.1.5 | Ensure firewalld default zone is set | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.5.1.7 | Ensure firewalld drops unnecessary services and ports | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.5.2.4 | Ensure iptables are flushed with nftables | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.5.2.5 | Ensure an nftables table exists | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.5.2.6 | Ensure nftables base chains exist | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.5.2.7 | Ensure nftables loopback traffic is configured | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.5.2.8 | Ensure nftables outbound and established connections are configured | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.5.2.9 | Ensure nftables default deny firewall policy | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.5.2.10 | Ensure nftables service is enabled | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.5.2.11 | Ensure nftables rules are permanent | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.5.3.2.1 | Ensure iptables loopback traffic is configured | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.5.3.2.2 | Ensure iptables outbound and established connections are configured | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.5.3.2.3 | Ensure iptables rules exist for all open ports | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.5.3.2.4 | Ensure iptables default deny firewall policy | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.5.3.2.5 | Ensure iptables rules are saved | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.5.3.2.6 | Ensure iptables is enabled and running | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.5.3.3.1 | Ensure ip6tables loopback traffic is configured | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.5.3.3.2 | Ensure ip6tables outbound and established connections are configured | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.5.3.3.3 | Ensure ip6tables firewall rules exist for all open ports | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.5.3.3.4 | Ensure ip6tables default deny firewall policy | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.5.3.3.5 | Ensure ip6tables rules are saved | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.5.3.3.6 | Ensure ip6tables is enabled and running | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 4.1.1.3 | Ensure auditing for processes that start prior to auditd is enabled | Adjust | Adjust | Adjust | [Kernel boot parameters (audit=1, audit_backlog_limit, SELinux/AppArmor, ...)](#kernel-cmdline) |
| 4.1.2.2 | Ensure audit logs are not automatically deleted | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 4.1.2.3 | Ensure audit system is set to single when the disk is full. | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 4.1.2.5 | Ensure system is disabled when audit logs are full | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 4.1.2.7 | Ensure audit_backlog_limit is sufficient | Adjust | Adjust | Adjust | [Kernel boot parameters (audit=1, audit_backlog_limit, SELinux/AppArmor, ...)](#kernel-cmdline) |
| 4.1.2.8 | Ensure audit logs are stored on a different system. | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 4.1.2.11 | Ensure off-load of audit logs. | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 4.1.2.13 | Ensure off-loaded audit logs are labeled. | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 4.2.1.5 | Ensure rsyslog is configured to send logs to a remote log host | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 4.2.1.6 | Ensure remote rsyslog messages are only accepted on designated log hosts. | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 5.2.4 | Ensure users must provide password for escalation | Conditional | Conditional | Conditional | [sudo password requirement (NOPASSWD)](#sudo-password) |
| 5.2.8 | Ensure users password required for privilege escalation when using sudo | Conditional | Conditional | Conditional | [sudo password requirement (NOPASSWD)](#sudo-password) |
| 5.3.4 | Ensure permissions on SSH private host key files are configured | Adjust | Adjust | Adjust | [SSH host key files](#ssh-host-keys) |
| 5.3.5 | Ensure permissions on SSH public host key files are configured | Adjust | Adjust | Adjust | [SSH host key files](#ssh-host-keys) |
| 5.3.6 | Ensure SSH access is limited | Adjust | Adjust | Adjust | [sshd AllowUsers / AllowGroups](#sshd-access) |
| 5.3.7 | Ensure SSH LogLevel is appropriate | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.3.8 | Ensure SSH X11 forwarding is disabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.3.9 | Ensure SSH MaxAuthTries is set to 4 or less | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.3.10 | Ensure SSH IgnoreRhosts is enabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.3.11 | Ensure SSH HostbasedAuthentication is disabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.3.12 | Ensure SSH root login is disabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.3.13 | Ensure SSH PermitEmptyPasswords is disabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.3.14 | Ensure SSH PermitUserEnvironment is disabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.3.16 | Ensure only FIPS 140-2 ciphers are used for SSH | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.3.19 | Ensure SSH Idle Timeout Interval is configured | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.3.20 | Ensure SSH LoginGraceTime is set to one minute or less | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.3.21 | Ensure SSH warning banner is configured | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.3.22 | Ensure SSH PAM is enabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.3.23 | Ensure SSH AllowTcpForwarding is disabled | Conditional | Conditional | Conditional | [SSH port forwarding](#sshd-forwarding) |
| 5.3.24 | Ensure SSH MaxStartups is configured | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.3.25 | Ensure SSH MaxSessions is limited | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.3.28 | Ensure SSH IgnoreUserKnownHosts is enabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.3.29 | Ensure SSH Protocol is set to 2 | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.3.30 | Ensure SSH does not permit GSSAPI | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.3.31 | Ensure SSH does not permit Kerberos authentication | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.3.32 | Ensure SSH performs checks of home directory configuration files | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.3.33 | Ensure SSH uses privilege separation | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.3.34 | Ensure SSH compressions setting is delayed | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.3.35 | Ensure SSH X11UseLocalhost is enabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.4.9 | Ensure multifactor authentication for access to privileged accounts | Adjust | Adjust | Adjust | [Smart card / multifactor login (STIG)](#mfa-smartcard) |
| 5.4.13 | Ensure lockout for unsuccessful root logon attempts | Adjust | Adjust | Adjust | [Account lockout that includes root](#faillock-root) |
| 5.5.1.1 | Ensure password expiration is 365 days or less | Adjust | Adjust | Adjust | [Password expiry and inactivity for key-only cloud users](#password-aging) |
| 5.5.1.4 | Ensure inactive password lock is 30 days or less | Adjust | Adjust | Adjust | [Password expiry and inactivity for key-only cloud users](#password-aging) |
| 5.5.1.7 | Ensure password expiration is 60 Day maximum for new users | Adjust | Adjust | Adjust | [Password expiry and inactivity for key-only cloud users](#password-aging) |
| 5.5.1.8 | Ensure password expiration is 60 Day maximum for existing passwords | Adjust | Adjust | Adjust | [Password expiry and inactivity for key-only cloud users](#password-aging) |
| 5.5.1.9 | Ensure inactive password lock is 0 days | Adjust | Adjust | Adjust | [Password expiry and inactivity for key-only cloud users](#password-aging) |

## What to do, by rule

### /tmp and /dev/shm mounts and their options

<a id="tmp-shm-mount"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud images have a single root volume, so /tmp is usually a directory on `/`, not a partition. /dev/shm is always a tmpfs mount.

**How:**

- Mount /tmp as tmpfs with systemd: `systemctl enable tmp.mount` (copy it from /usr/share/systemd/tmp.mount on Debian/Ubuntu) and a drop-in `/etc/systemd/system/tmp.mount.d/options.conf` with `[Mount]` `Options=mode=1777,strictatime,nosuid,nodev,noexec,size=1G`. Check first with `findmnt /tmp`: some cloud images already mount /tmp as tmpfs and only need the options.
- tmpfs uses RAM: size it for small instances (t3.micro, B1s, e2-micro). For a large /tmp attach a data disk (EBS / Managed Disk / Persistent Disk) and mount it with `nofail`.
- /dev/shm: add `tmpfs /dev/shm tmpfs defaults,rw,nosuid,nodev,noexec,relatime 0 0` to /etc/fstab and `mount -o remount /dev/shm`.
- `noexec` on /tmp breaks installers and agents that run files from /tmp (the AWS CLI v2 installer, some vendor agents and package scriptlets): test them, and point them at another TMPDIR if needed. cloud-init user-data scripts run from /var/lib/cloud and are not affected.

Recommendations: 1.1.3, 1.1.4, 1.1.5, 1.1.6, 1.1.7, 1.1.8, 1.1.9

### Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options

<a id="separate-volumes"></a>AWS: **Image/launch** · Azure: **Image/launch** · Google Cloud: **Image/launch**

**Why:** A running cloud instance has one root volume; the partitions cannot be created in place.

**How:**

- Build the golden image with an LVM layout (Packer, EC2 Image Builder, Azure Image Builder, a GCP image pipeline): one volume group on the root disk with logical volumes for /var, /var/tmp, /var/log, /var/log/audit and /home, mounted with the CIS options (`nodev,nosuid,noexec` as each control says).
- Or attach data disks at launch and let cloud-init (`disk_setup`, `fs_setup`, `mounts`) create and mount them. Use UUID or LABEL in /etc/fstab (NVMe device names change on Nitro instances) and `nofail,x-systemd.device-timeout=10` so the instance still boots if a volume is missing.
- Azure: never use the temporary resource disk (/mnt, /dev/sdb1) for these paths, it is wiped on redeploy. GCP: use /dev/disk/by-id/google-<disk-name>.
- Size /var/log/audit for your retention and alarm on disk use (CloudWatch, Azure Monitor, Cloud Monitoring).

Recommendations: 1.1.10, 1.1.11, 1.1.12, 1.1.13, 1.1.14, 1.1.15, 1.1.16, 1.1.17, 1.1.18

### udf kernel module (Azure provisioning)

<a id="kmod-udf"></a>AWS: **Apply** · Azure: **Skip** · Google Cloud: **Apply**

**Why:** Azure delivers its provisioning data on a UDF-formatted virtual DVD; the CIS impact note itself says udf should not be disabled on Microsoft Azure.

**How:**

- Azure: do not install `install udf /bin/false` / `blacklist udf`; record the exception. Applying it to a VM that is later captured as an image breaks provisioning of every VM created from that image.
- AWS and Google Cloud: apply as written.

Recommendations: 1.1.1.3

### squashfs kernel module (snaps)

<a id="kmod-squashfs"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Uses snaps (e.g. the amazon-ssm-agent snap on Ubuntu AMIs) (`cis_uses_snaps: true`)

**Why:** Snaps are squashfs images. On Ubuntu cloud images the AWS SSM Agent (and other tools) are installed as snaps; blocking squashfs stops them from mounting.

**How:**

- Check `snap list`. If snaps are in use keep squashfs and record the exception, or replace the snaps with .deb packages first (e.g. install amazon-ssm-agent from the .deb).
- Amazon Linux, RHEL, Rocky, SUSE, Debian without snaps: apply as written.

Recommendations: 1.1.1.2

### IP forwarding

<a id="ip-forwarding"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Runs containers or Kubernetes (Docker, containerd, EKS/AKS/GKE nodes) (`cis_container_host: true`); or Routes or NATs traffic (NAT instance, VPN gateway, firewall appliance) (`cis_routes_traffic: true`)

**Why:** Kubernetes and Docker networking, NAT instances and VPN/firewall appliances need net.ipv4.ip_forward=1 (and IPv6 forwarding for IPv6 pods).

**How:**

- Container hosts and routing appliances: keep forwarding on and record the exception; the cloud's security groups / NSGs / VPC firewall rules and network policies carry the control.
- AWS: a NAT instance also needs source/destination check disabled on the ENI. Azure: IP forwarding must be enabled on the NIC. GCP: `canIpForward` on the instance.
- Other servers: apply as written.

Recommendations: 3.2.1

### Reverse path filtering

<a id="rp-filter"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Has several network interfaces or asymmetric routing (secondary ENI / NIC) (`cis_multi_nic: true`); or Runs containers or Kubernetes (Docker, containerd, EKS/AKS/GKE nodes) (`cis_container_host: true`)

**Why:** Strict mode (1) drops replies that arrive on a different interface than the route back: instances with secondary ENIs/NICs and asymmetric routes, and Kubernetes nodes (the AWS VPC CNI sets eth0 to loose mode, rp_filter=2).

**How:**

- Multi-NIC instances and Kubernetes nodes: use loose mode `net.ipv4.conf.all.rp_filter = 2` (and the per-interface values the CNI sets); record that the CIS audit expects 1.
- Single-NIC servers: apply as written.

Recommendations: 3.3.8

### IPv6 router advertisements

<a id="ipv6-ra"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Uses IPv6 (dual-stack or IPv6-only subnet) (`cis_ipv6_enabled: true`)

**Why:** In cloud VPCs/VNets the IPv6 default route comes from router advertisements (CIS AL2023 notes that amazon-ec2-net-utils takes it from RAs); accept_ra=0 removes IPv6 routing.

**How:**

- IPv6 in use: keep accept_ra on the cloud interfaces (or configure static IPv6 routes) and record the exception.
- IPv4-only subnets: apply as written.

Recommendations: 3.3.10

### Disable IPv6

<a id="ipv6-disable"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Uses IPv6 (dual-stack or IPv6-only subnet) (`cis_ipv6_enabled: true`)

**Why:** IPv6-only and dual-stack subnets, the EC2 IPv6 metadata endpoint (fd00:ec2::254) and IPv6 Kubernetes clusters need IPv6.

**How:**

- Disable IPv6 only on IPv4-only workloads; prefer the newer CIS approach (identify IPv6 status and harden it rather than disable it).

Recommendations: 3.1.1

### Host firewall policy (firewalld / nftables / iptables / ufw)

<a id="host-firewall"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** A default-deny host firewall that does not allow the cloud platform endpoints and the management path cuts off SSH, the instance agents, DNS and time sync. Container runtimes and kube-proxy write their own iptables/nftables rules, which 'flush' controls remove.

**How:**

- Allow the management path before switching to default deny: SSH from the admin/bastion ranges (EC2 Instance Connect, Azure Bastion subnet, GCP IAP 35.235.240.0/20), or rely on SSM Session Manager / Azure Run Command / serial console.
- Allow outbound to the platform endpoints (see the endpoint table in cloud/README.md): instance metadata 169.254.169.254, DHCP (UDP 67/68), DNS and NTP.
- AWS: also 169.254.169.123 (time), 169.254.169.253 (DNS) and HTTPS to SSM/CloudWatch endpoints. Azure: 168.63.129.16 (WireServer: agent, DNS, health probes; TCP 80/32526, UDP/TCP 53). GCP: health-check ranges 35.191.0.0/16 and 130.211.0.0/22 inbound for load balancers.
- Container hosts: do not flush rules managed by Docker/kube-proxy/the CNI; use the security group / NSG / VPC firewall plus Kubernetes network policies, and record the exception.
- Security groups, NSGs and VPC firewall rules are the first network layer; the host firewall is defence in depth, not a replacement.

Recommendations: 3.5.1.4, 3.5.1.5, 3.5.1.7, 3.5.2.4, 3.5.2.5, 3.5.2.6, 3.5.2.7, 3.5.2.8, 3.5.2.9, 3.5.2.10, 3.5.2.11, 3.5.3.2.1, 3.5.3.2.2, 3.5.3.2.3, 3.5.3.2.4, 3.5.3.2.5, 3.5.3.2.6, 3.5.3.3.1, 3.5.3.3.2, 3.5.3.3.3, 3.5.3.3.4, 3.5.3.3.5, 3.5.3.3.6

### Time synchronization server

<a id="time-sync"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Each cloud provides a local, highly available time source; CIS asks for an 'authorized' server.

**How:**

- AWS: Amazon Time Sync Service `server 169.254.169.123 prefer iburst` (IPv6 fd00:ec2::123); on instances with the PTP hardware clock add `refclock PHC /dev/ptp0 poll 0 delay 0.000010 prefer` (CIS AL2023 mentions this). Amazon Linux ships this by default.
- Azure: use the host clock through PTP: `refclock PHC /dev/ptp_hyperv poll 3 dpoll -2 offset 0` (Azure images ship it); NTP servers as a second source.
- Google Cloud: `server metadata.google.internal iburst` (169.254.169.254).
- Put the provider source in the authorized-timeserver list the CIS audit checks.

Recommendations: 2.2.1.2, 2.2.1.3

### sshd settings and cloud-init

<a id="sshd-config"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** cloud-init writes sshd settings at first boot (e.g. /etc/ssh/sshd_config.d/50-cloud-init.conf with PasswordAuthentication) and sshd uses the first value it reads for a keyword, so a CIS value written later in the files is ignored.

**How:**

- Write the CIS sshd settings to a drop-in that is read first, e.g. `/etc/ssh/sshd_config.d/00-cis.conf` (the `Include` line must be at the top of sshd_config), or above the Include line; check the effective value with `sshd -T`.
- Set the matching cloud-init options so they do not fight the hardening: `ssh_pwauth: false`, `disable_root: true`.
- Keep the provider login paths working: EC2 Instance Connect and GCP OS Login add an `AuthorizedKeysCommand`; Azure and GCP agents manage `authorized_keys`.

Recommendations: 5.3.7, 5.3.8, 5.3.9, 5.3.10, 5.3.11, 5.3.12, 5.3.13, 5.3.14, 5.3.16, 5.3.19, 5.3.20, 5.3.21, 5.3.22, 5.3.24, 5.3.25, 5.3.28, 5.3.29, 5.3.30, 5.3.31, 5.3.32, 5.3.33, 5.3.34, 5.3.35

### sshd AllowUsers / AllowGroups

<a id="sshd-access"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** The cloud creates the login users: ec2-user / ubuntu / admin on AWS, the admin user chosen at creation on Azure, users from metadata SSH keys or OS Login on Google Cloud. A list that leaves them out locks everyone out.

**How:**

- Prefer `AllowGroups` with a group that the provisioning adds users to, and add the default user to it in the image or with cloud-init (`groups:`).
- AWS: include the AMI default user and `ssm-user` is not needed (Session Manager does not use sshd). Azure: include the deployment admin user / the Microsoft Entra login groups. Google Cloud: include `google-sudoers` members or the OS Login users.
- Test from a second session before closing the first one; keep the serial console as a recovery path.

Recommendations: 5.3.6

### SSH port forwarding

<a id="sshd-forwarding"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Is an SSH bastion/jump host or needs SSH port forwarding (ProxyJump, IDE remote) (`cis_ssh_forwarding_needed: true`)

**Why:** Bastion/jump hosts (ProxyJump uses TCP forwarding), database tunnels and IDE remote sessions need forwarding. SSM Session Manager port forwarding and GCP IAP TCP forwarding do not use sshd forwarding.

**How:**

- Bastions: allow forwarding only there (a `Match Group` block) and record the exception; elsewhere apply as written. Consider replacing bastions with SSM Session Manager, Azure Bastion or IAP.

Recommendations: 5.3.23

### SSH host key files

<a id="ssh-host-keys"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** cloud-init deletes and regenerates SSH host keys on the first boot of every instance, so permissions set in the image are not what the running instance has.

**How:**

- Re-apply and audit these controls after first boot (Ansible from user-data, SSM State Manager, Azure Machine Configuration, GCP OS Config), not only at image build.

Recommendations: 5.3.4, 5.3.5

### sudo password requirement (NOPASSWD)

<a id="sudo-password"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Admins log in with SSH keys only and have no password (the cloud default) (`cis_admins_have_passwords: false`)

**Why:** Cloud default users log in with SSH keys, have no password and get passwordless sudo from the platform: /etc/sudoers.d/90-cloud-init-users (ec2-user, ubuntu, ...), /etc/sudoers.d/ssm-agent-users (SSM Session Manager), the google-sudoers group / OS Login admin role. Removing NOPASSWD leaves nobody able to use sudo, and Ansible `become` fails.

**How:**

- Either give the admin accounts passwords (stored in Secrets Manager / Key Vault / Secret Manager) and pass them to Ansible as `ansible_become_password`, then remove NOPASSWD;
- or keep NOPASSWD for one automation/admin group, remove it everywhere else, and record the exception. Do this in the image and re-check after first boot, because cloud-init writes its sudoers file when it creates the user.

Recommendations: 5.2.4, 5.2.8

### Password expiry and inactivity for key-only cloud users

<a id="password-aging"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** cloud-init and the guest agents create users with useradd, so they get PASS_MAX_DAYS and the inactivity lock from login.defs / useradd defaults. When that (unused) password ages out, PAM's account check refuses or forces a password change even for SSH-key logins (CIS AL2023 notes this for ec2-user).

**How:**

- Apply the policy to accounts that have passwords. For key-only users keep the password field locked (`!` or `*`) and clear the aging: `chage -M 99999 -I -1 <user>`; the CIS audit only checks accounts with a password hash.
- Or give these users passwords and include them in normal rotation.

Recommendations: 5.5.1.1, 5.5.1.4, 5.5.1.7, 5.5.1.8, 5.5.1.9

### Root password, single-user mode and bootloader password

<a id="root-recovery"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud images ship with root locked; the serial console (EC2 Serial Console, Azure Serial Console, GCP serial port) is the recovery path, and emergency mode then needs the root password and GRUB editing needs the bootloader password.

**How:**

- Generate a unique root and GRUB password per image or instance, store them in Secrets Manager / Key Vault / Secret Manager, and document the break-glass procedure.
- Keep the provider console arguments on the kernel command line (e.g. console=ttyS0) when editing GRUB.

Recommendations: 1.4.1, 1.4.3, 1.4.5, 1.4.6

### Kernel boot parameters (audit=1, audit_backlog_limit, SELinux/AppArmor, ...)

<a id="kernel-cmdline"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud images add their own kernel arguments, and Ubuntu cloud images override GRUB_CMDLINE_LINUX_DEFAULT from /etc/default/grub.d/50-cloudimg-settings.cfg, so edits to /etc/default/grub alone have no effect there.

**How:**

- RHEL family / Amazon Linux: `grubby --update-kernel ALL --args 'audit=1 audit_backlog_limit=8192'`.
- Ubuntu/Debian cloud images: add a later file, e.g. /etc/default/grub.d/99-cis.cfg that appends to `GRUB_CMDLINE_LINUX`, then `update-grub`; keep the console arguments.
- Reboot and check /proc/cmdline. Bake it into the image so every instance boots with it.

Recommendations: 1.6.1.2, 4.1.1.3, 4.1.2.7

### auditd action when the disk is full

<a id="audit-disk-full"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** `single` or `halt` on a full audit disk makes a cloud instance unreachable or stopped (an Auto Scaling group then replaces it), and `keep_logs` fills the disk.

**How:**

- Give /var/log/audit its own volume (see separate-volumes), alarm on its free space, and ship audit logs off the instance (CloudWatch agent, Azure Monitor Agent, Google Ops Agent, or rsyslog/audisp-remote).
- Then decide per risk: keep the CIS values (accepting the outage) or use `SYSLOG`/`SUSPEND` with alerting, and record the decision.

Recommendations: 4.1.2.2, 4.1.2.3, 4.1.2.5

### Remote log host / log off-loading

<a id="remote-logging"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** On cloud the usual collector is the provider's log service, which CIS checks do not recognise.

**How:**

- Either point rsyslog / systemd-journal-upload / audisp at your central collector (as CIS checks), or use CloudWatch agent / Azure Monitor Agent / Google Ops Agent and record it as the compensating control.
- Allow the collector endpoint in the host firewall.

Recommendations: 4.1.2.8, 4.1.2.11, 4.1.2.13, 4.2.1.5, 4.2.1.6

### AIDE file integrity

<a id="aide"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** A database built in the image does not match the instance after cloud-init and the agents change files on first boot; agent updates then raise alerts every day.

**How:**

- Initialise the database after first boot (or re-baseline it) and exclude paths the platform changes: /var/lib/cloud, /var/log, /var/lib/amazon/ssm, /var/lib/waagent, /var/lib/google, /etc/sudoers.d/90-cloud-init-users.
- Run the check off-peak: on burstable instances (t3, B-series, e2) a full scan uses CPU credits. Send the report to your log service.

Recommendations: 1.3.1, 1.3.2, 1.3.3, 1.3.4, 1.3.5

### NFS client and rpcbind

<a id="nfs-client"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Mounts NFS shares (Amazon EFS, Azure Files NFS, Azure NetApp Files, Filestore) (`cis_uses_nfs: true`)

**Why:** Amazon EFS (amazon-efs-utils), Azure Files NFS / Azure NetApp Files and Filestore mounts need the NFS client package; NFSv3 mounts (some Filestore and NetApp volumes) also need rpcbind for locking.

**How:**

- NFS clients: keep nfs-utils / nfs-common and mask only `nfs-server`; keep rpcbind only for NFSv3 mounts. Other servers: apply as written.

Recommendations: 2.2.17, 2.2.18

### Unconfined services (SELinux)

<a id="mac-unconfined"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud agents (amazon-ssm-agent, waagent, google-guest-agent) run unconfined on most images.

**How:**

- Review and record them as accepted, or confine them (AWS publishes an SELinux policy for the SSM agent, see CIS AL2023).

Recommendations: 1.6.1.6

### FIPS mode

<a id="fips"></a>AWS: **Image/launch** · Azure: **Image/launch** · Google Cloud: **Image/launch**

**Why:** FIPS mode must be enabled before keys are generated and needs a reboot.

**How:**

- Use the provider's FIPS images or enable FIPS at image build (`fips-mode-setup --enable`, reboot), then use the provider's FIPS endpoints for API calls.

Recommendations: 1.5.9

### Account lockout that includes root

<a id="faillock-root"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** On a cloud VM the serial console root login is the last recovery path; locking root after failed attempts can block it.

**How:**

- Set `root_unlock_time` (e.g. 60 s) and keep the root password in the secret store.

Recommendations: 5.4.13

### Smart card / multifactor login (STIG)

<a id="mfa-smartcard"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud VMs have no smart card reader on a console; administrators reach them over SSH, the agent shell or the serial console.

**How:**

- Put the multifactor step in front of the VM: IAM Identity Center/IAM with MFA for SSM Session Manager and EC2 Instance Connect, Microsoft Entra ID login with MFA (Conditional Access) on Azure, OS Login with 2-step verification on Google Cloud; or SSH certificates from a CA that requires MFA.
- Install the PIV/PKCS#11 packages only where users really sign in with smart cards (VDI), and record the compensating control elsewhere.

Recommendations: 1.10, 5.4.9

### Hardware that cloud VMs do not have

<a id="no-hardware"></a>AWS: **N/A** · Azure: **N/A** · Google Cloud: **N/A**

**Why:** Cloud VMs have no Wi-Fi, Bluetooth or USB devices and server images have no desktop.

**How:**

- Harmless to apply; the audit passes because the component is absent.

Recommendations: 1.1.20, 1.1.21, 1.1.22, 1.1.28, 1.4.4, 1.8.1, 1.8.2, 1.8.3, 1.8.5, 1.8.15, 2.2.2, 3.1.2

## Recommendations that apply as written (260)

No cloud-specific handling is needed for these on AWS, Azure or Google Cloud.

<details><summary>Show the list</summary>

| ID | Title |
|---|---|
| 1.1.1.1 | Ensure mounting of cramfs filesystems is disabled |
| 1.1.2 | Ensure /tmp is configured |
| 1.1.19 | Ensure nosuid is set on users' home directories. |
| 1.1.23 | Ensure noexec option is configured for NFS. |
| 1.1.24 | Ensure nosuid option is set for NFS |
| 1.1.25 | Ensure sticky bit is set on all world-writable directories |
| 1.1.26 | Ensure all world-writable directories are group-owned. |
| 1.1.27 | Disable Automounting |
| 1.2.1 | Ensure GPG keys are configured |
| 1.2.2 | Ensure package manager repositories are configured |
| 1.2.3 | Ensure gpgcheck is globally activated |
| 1.2.4 | Ensure software packages have been digitally signed by a Certificate Authority (CA) |
| 1.2.5 | Ensure removal of software components after update |
| 1.2.6 | Ensure the version of the operating system is an active vendor supported release |
| 1.4.2 | Ensure permissions on bootloader config are configured |
| 1.5.1 | Ensure core dumps are restricted |
| 1.5.2 | Ensure XD/NX support is enabled |
| 1.5.3 | Ensure address space layout randomization (ASLR) is enabled |
| 1.5.4 | Ensure prelink is not installed |
| 1.5.5 | Ensure number of concurrent sessions is limited |
| 1.5.6 | Ensure the Ctrl-Alt-Delete key sequence is disabled. |
| 1.5.7 | Ensure kernel core dumps are disabled. |
| 1.5.8 | Ensure DNS is servers are configured |
| 1.6.1.1 | Ensure SELinux is installed |
| 1.6.1.3 | Ensure SELinux policy is configured |
| 1.6.1.4 | Ensure the SELinux mode is enforcing or permissive |
| 1.6.1.5 | Ensure the SELinux mode is enforcing |
| 1.6.1.7 | Ensure SETroubleshoot is not installed |
| 1.6.1.8 | Ensure the MCS Translation Service (mcstrans) is not installed |
| 1.6.1.9 | Ensure non-privileged users are prevented from executing privileged functions |
| 1.6.1.10 | Ensure system device files are labeled. |
| 1.7.1 | Ensure message of the day is configured properly |
| 1.7.2 | Ensure local login warning banner is configured properly |
| 1.7.3 | Ensure the Standard Mandatory DoD Notice and Consent Banner are configured |
| 1.7.4 | Ensure remote login warning banner is configured properly |
| 1.7.5 | Ensure permissions on /etc/motd are configured |
| 1.7.6 | Ensure permissions on /etc/issue are configured |
| 1.7.7 | Ensure permissions on /etc/issue.net are configured |
| 1.7.8 | Ensure the Standard Mandatory DoD Notice and Consent Banner are configured |
| 1.8.4 | Ensure the graphical user Ctrl-Alt-Delete key sequence is disabled |
| 1.8.6 | Ensure GNOME Screensaver period of inactivity is configured |
| 1.8.7 | Ensure screensaver lock-enabled is set |
| 1.8.8 | Ensure overriding the screensaver lock-delay setting is prevented |
| 1.8.9 | Ensure session idle-delay settings is enforced |
| 1.8.10 | Ensure GNOME Idle activation is set |
| 1.8.11 | Ensure the screensaver idle-activation-enabled setting |
| 1.8.12 | Ensure GNOME Lock Delay is configured |
| 1.8.13 | Ensure automatic logon via GUI is not allowed |
| 1.8.14 | Ensure unrestricted logon is not allowed |
| 1.9 | Ensure updates, patches, and additional security software are installed |
| 1.11 | Ensure anti-virus is installed and running |
| 1.12 | Ensure host-based intrusion detection tool is used |
| 2.1.1 | Ensure xinetd is not installed |
| 2.2.1.1 | Ensure time synchronization is in use |
| 2.2.1.4 | Ensure internal information system clocks are synchronizing |
| 2.2.3 | Ensure Avahi Server is not installed |
| 2.2.4 | Ensure CUPS is not installed |
| 2.2.5 | Ensure DHCP Server is not installed |
| 2.2.6 | Ensure LDAP server is not installed |
| 2.2.7 | Ensure DNS Server is not installed |
| 2.2.8 | Ensure FTP Server is not installed |
| 2.2.9 | Ensure HTTP server is not installed |
| 2.2.10 | Ensure IMAP and POP3 server is not installed |
| 2.2.11 | Ensure Samba is not installed |
| 2.2.12 | Ensure HTTP Proxy Server is not installed |
| 2.2.13 | Ensure net-snmp is not installed |
| 2.2.14 | Ensure NIS server is not installed |
| 2.2.15 | Ensure telnet-server is not installed |
| 2.2.16 | Ensure mail transfer agent is configured for local-only mode |
| 2.2.19 | Ensure rsync is not installed or the rsyncd service is masked |
| 2.2.20 | Ensure the rsh package has been removed |
| 2.2.21 | Ensure the TFTP server has not been installed |
| 2.2.22 | Ensure TFTP daemon is configured to operate in secure mode |
| 2.2.23 | Ensure default SNMP community strings don't exist |
| 2.2.24 | Ensure NFS is configured to use RPCSEC_GSS |
| 2.2.25 | Ensure unrestricted mail relaying is prevented |
| 2.2.26 | Ensure ldap_tls_cacert is set for LDAP. |
| 2.2.27 | Ensure ldap_id_use_start_tls is set for LDAP. |
| 2.2.28 | Ensure ldap_tls_reqcert is set for LDAP |
| 2.3.1 | Ensure NIS Client is not installed |
| 2.3.2 | Ensure rsh client is not installed |
| 2.3.3 | Ensure talk client is not installed |
| 2.3.4 | Ensure telnet client is not installed |
| 2.3.5 | Ensure LDAP client is not installed |
| 2.4 | Ensure nonessential services are removed or masked |
| 3.2.2 | Ensure packet redirect sending is disabled |
| 3.3.1 | Ensure source routed packets are not accepted |
| 3.3.2 | Ensure ICMP redirects are not accepted |
| 3.3.3 | Ensure network interfaces are not in promiscuous mode |
| 3.3.4 | Ensure secure ICMP redirects are not accepted |
| 3.3.5 | Ensure suspicious packets are logged |
| 3.3.6 | Ensure broadcast ICMP requests are ignored |
| 3.3.7 | Ensure bogus ICMP responses are ignored |
| 3.3.9 | Ensure TCP SYN Cookies is enabled |
| 3.4.1 | Ensure DCCP is disabled |
| 3.4.2 | Ensure SCTP is disabled |
| 3.5.1.1 | Ensure firewalld is installed |
| 3.5.1.2 | Ensure iptables-services not installed with firewalld |
| 3.5.1.3 | Ensure nftables either not installed or masked with firewalld |
| 3.5.1.6 | Ensure network interfaces are assigned to appropriate zone |
| 3.5.2.1 | Ensure nftables is installed |
| 3.5.2.2 | Ensure firewalld is either not installed or masked with nftables |
| 3.5.2.3 | Ensure iptables-services not installed with nftables |
| 3.5.3.1.1 | Ensure iptables packages are installed |
| 3.5.3.1.2 | Ensure nftables is not installed with iptables |
| 3.5.3.1.3 | Ensure firewalld is either not installed or masked with iptables |
| 3.5.4 | Ensure IP tunnels are not configured |
| 4.1.1.1 | Ensure auditd is installed |
| 4.1.1.2 | Ensure auditd service is enabled and running |
| 4.1.2.1 | Ensure audit log storage size is configured |
| 4.1.2.4 | Ensure system notification is sent out when volume is 75% full |
| 4.1.2.6 | Ensure audit system action is defined for sending errors |
| 4.1.2.9 | Ensure audit logs on separate system are encrypted. |
| 4.1.2.10 | Ensure the auditing processing failures are handled. |
| 4.1.2.12 | Ensure action is taken when audisp-remote buffer is full |
| 4.1.3.1 | Ensure events that modify date and time information are collected |
| 4.1.3.2 | Ensure system administrator command executions (sudo) are collected |
| 4.1.3.3 | Ensure session initiation information is collected |
| 4.1.3.4 | Ensure events that modify the system's Mandatory Access Controls are collected |
| 4.1.3.5 | Ensure events that modify the system's network environment are collected |
| 4.1.3.6 | Ensure successful file system mounts are collected |
| 4.1.3.7 | Ensure kernel module loading and unloading is collected |
| 4.1.3.8 | Ensure changes to system administration scope (sudoers) is collected |
| 4.1.3.9 | Ensure file deletion events by users are collected |
| 4.1.3.10 | Ensure use of privileged commands is collected |
| 4.1.3.11 | Ensure unsuccessful unauthorized file access attempts are collected |
| 4.1.3.12 | Ensure discretionary access control permission modification events are collected |
| 4.1.3.13 | Ensure login and logout events are collected |
| 4.1.3.14 | Ensure events that modify user/group information are collected |
| 4.1.3.15 | Ensure all uses of the passwd command are audited. |
| 4.1.3.16 | Ensure auditing of the unix_chkpwd command |
| 4.1.3.17 | Ensure audit of the gpasswd command |
| 4.1.3.18 | Ensure audit all uses of chage |
| 4.1.3.19 | Ensure audit all uses of the chsh command. |
| 4.1.3.20 | Ensure audit the umount command |
| 4.1.3.21 | Ensure audit of postdrop command |
| 4.1.3.22 | Ensure audit of postqueue command. |
| 4.1.3.23 | Ensure audit ssh-keysign command. |
| 4.1.3.24 | Ensure audit of crontab command |
| 4.1.3.25 | Ensure audit of kmod command |
| 4.1.3.26 | Ensure audit of the rmdir syscall |
| 4.1.3.27 | Ensure audit of unlink syscall |
| 4.1.3.28 | Ensure audit unlinkat syscall |
| 4.1.3.29 | Ensure audit pam_timestamp_check command |
| 4.1.3.30 | Ensure audit of the finit_module syscall |
| 4.1.3.31 | Ensure audit of the create_module syscall |
| 4.1.3.32 | Ensure auditing of all privileged functions |
| 4.1.3.33 | Ensure audit of semanage command |
| 4.1.3.34 | Ensure audit of the setsebool command. |
| 4.1.3.35 | Ensure audit of the chcon command |
| 4.1.3.36 | Ensure audit of the userhelper command |
| 4.1.3.37 | Ensure audit of the mount command and syscall |
| 4.1.3.38 | Ensure audit of the su command |
| 4.1.3.39 | Ensure audit of setfiles command |
| 4.1.3.40 | Ensure audit all uses of the newgrp command |
| 4.1.3.41 | Ensure the audit configuration is immutable |
| 4.1.4.1 | Ensure Audit logs are owned by root and mode 0600 or less permissive |
| 4.2.1.1 | Ensure rsyslog is installed |
| 4.2.1.2 | Ensure rsyslog Service is enabled and running |
| 4.2.1.3 | Ensure rsyslog default file permissions configured |
| 4.2.1.4 | Ensure logging is configured |
| 4.2.2.1 | Ensure journald is configured to send logs to rsyslog |
| 4.2.2.2 | Ensure journald is configured to compress large log files |
| 4.2.2.3 | Ensure journald is configured to write logfiles to persistent disk |
| 4.2.3 | Ensure logrotate is configured |
| 4.2.4 | Ensure permissions on all logfiles are configured |
| 5.1.1 | Ensure cron daemon is enabled and running |
| 5.1.2 | Ensure permissions on /etc/crontab are configured |
| 5.1.3 | Ensure permissions on /etc/cron.hourly are configured |
| 5.1.4 | Ensure permissions on /etc/cron.daily are configured |
| 5.1.5 | Ensure permissions on /etc/cron.weekly are configured |
| 5.1.6 | Ensure permissions on /etc/cron.monthly are configured |
| 5.1.7 | Ensure permissions on /etc/cron.d are configured |
| 5.1.8 | Ensure cron is restricted to authorized users |
| 5.1.9 | Ensure at is restricted to authorized users |
| 5.2.1 | Ensure sudo is installed |
| 5.2.2 | Ensure sudo commands use pty |
| 5.2.3 | Ensure sudo log file exists |
| 5.2.5 | Ensure users must re-authenticate for privilege escalation |
| 5.2.6 | Ensure the sudoers file restricts sudo access to authorized personnel |
| 5.2.7 | Ensure sudo authentication timeout is configured |
| 5.3.1 | Ensure SSH is installed |
| 5.3.2 | Ensure SSH is running |
| 5.3.3 | Ensure permissions on /etc/ssh/sshd_config are configured |
| 5.3.15 | Ensure only strong Ciphers are used |
| 5.3.17 | Ensure only strong MAC algorithms are used |
| 5.3.18 | Ensure only strong Key Exchange algorithms are used |
| 5.3.26 | Ensure RSA rhosts authentication is not allowed |
| 5.3.27 | Ensure Printlastlog is enabled |
| 5.3.36 | Ensure no ".shosts" files exist on the system |
| 5.3.37 | Ensure no "shosts.equiv" files exist on the system |
| 5.4.1 | Ensure password creation requirements are configured |
| 5.4.2 | Ensure lockout for failed password attempts is configured |
| 5.4.3 | Ensure password hashing algorithm is SHA-512 |
| 5.4.4 | Ensure password reuse is limited |
| 5.4.5 | Ensure system-auth is used when changing passwords |
| 5.4.6 | Ensure no accounts are configured with blank or null passwords |
| 5.4.7 | Ensure minimum and maximum requirements are set for password changes |
| 5.4.8 | Ensure date and time of last successful logon |
| 5.4.10 | Ensure certificate status checking for PKI authentication |
| 5.4.11 | Ensure password prohibited reuse is at a minimum 5 |
| 5.4.12 | Ensure accounts lock for a minimum of 15 minutes after three unsuccessful logon attempts within a 15-minute timeframe |
| 5.5.1.2 | Ensure minimum days between password changes is configured |
| 5.5.1.3 | Ensure password expiration warning days is 7 or more |
| 5.5.1.5 | Ensure all users last password change date is in the past |
| 5.5.1.6 | Ensure shadow file is configured to use only encrypted representations of passwords |
| 5.5.1.10 | Ensure delay between logon prompts on failure |
| 5.5.2 | Ensure system accounts are secured |
| 5.5.3 | Ensure default group for the root account is GID 0 |
| 5.5.4 | Ensure default user shell timeout is configured |
| 5.5.5 | Ensure default user umask is configured |
| 5.5.6 | Ensure user and group account administration utilities are configured to store only encrypted representations of passwords |
| 5.5.7 | Ensure multi-factor authentication is enable for users |
| 5.5.8 | Ensure Default user umask is 077 |
| 5.5.9 | Ensure local interactive user accounts umask is 077 |
| 5.5.10 | Ensure upon user creation a home directory is assigned. |
| 5.6 | Ensure root login is restricted to system console |
| 5.7 | Ensure access to the su command is restricted |
| 6.1.1 | Audit system file permissions |
| 6.1.2 | Ensure permissions on /etc/passwd are configured |
| 6.1.3 | Ensure permissions on /etc/passwd- are configured |
| 6.1.4 | Ensure permissions on /etc/shadow are configured |
| 6.1.5 | Ensure permissions on /etc/shadow- are configured |
| 6.1.6 | Ensure permissions on /etc/gshadow- are configured |
| 6.1.7 | Ensure permissions on /etc/gshadow are configured |
| 6.1.8 | Ensure permissions on /etc/group are configured |
| 6.1.9 | Ensure permissions on /etc/group- are configured |
| 6.1.10 | Ensure no world writable files exist |
| 6.1.11 | Ensure no unowned files or directories exist |
| 6.1.12 | Ensure no ungrouped files or directories exist |
| 6.1.13 | Audit SUID executables |
| 6.1.14 | Audit SGID executables |
| 6.1.15 | Ensure the file permissions ownership and group membership of system files and commands match the vendor values |
| 6.1.16 | Ensure all world-writable directorys are owned by root, sys, bin, or an application User Identifier |
| 6.2.1 | Ensure accounts in /etc/passwd use shadowed passwords |
| 6.2.2 | Ensure /etc/shadow password fields are not empty |
| 6.2.3 | Ensure all groups in /etc/passwd exist in /etc/group |
| 6.2.4 | Ensure shadow group is empty |
| 6.2.5 | Ensure no duplicate user names exist |
| 6.2.6 | Ensure no duplicate group names exist |
| 6.2.7 | Ensure no duplicate UIDs exist |
| 6.2.8 | Ensure no duplicate GIDs exist |
| 6.2.9 | Ensure root is the only UID 0 account |
| 6.2.10 | Ensure root PATH Integrity |
| 6.2.11 | Ensure all users' home directories exist |
| 6.2.12 | Ensure users own their home directories |
| 6.2.13 | Ensure users' home directories permissions are 750 or more restrictive |
| 6.2.14 | Ensure users' dot files are not group or world writable |
| 6.2.15 | Ensure no users have .forward files |
| 6.2.16 | Ensure no users have .netrc files |
| 6.2.17 | Ensure no users have .rhosts files |
| 6.2.18 | Ensure there are no unnecessary accounts |
| 6.2.19 | Ensure all local interactive user home directories are group- owned |
| 6.2.20 | Ensure that all files and directories contained in local interactive user home directories are owned by the user |
| 6.2.21 | Ensure local interactive user is a member of the group owner. |
| 6.2.22 | Ensure users' files and directories within the home directory permissions are 750 or more restrictive |
| 6.2.23 | Ensure local interactive users' dot files for are owned by the user or root. |
| 6.2.24 | Ensure local interactive users' dot files are group-owned by the users group or root. |
| 6.2.25 | Ensure users' dot files have 0740 or less set. |
| 6.2.26 | Ensure local interactive users' dot files executable paths resolve to the users home directory. |

</details>
