# Cloud deployment notes: CIS Ubuntu Linux 20.04 LTS STIG Benchmark v2.0.0

How to apply this benchmark on **AWS, Azure and Google Cloud** VMs: which recommendations apply as written, which need cloud-specific settings, and which conflict with a cloud feature. Read [the cloud guide](../README.md) first for the statuses, the hardening workflow and the platform reference.

Source: [`extracted/Ubuntu-Linux/CIS_Ubuntu_Linux_20.04_LTS_STIG_Benchmark_v2.0.0`](../../extracted/Ubuntu-Linux/CIS_Ubuntu_Linux_20.04_LTS_STIG_Benchmark_v2.0.0/README.md) · 389 recommendations · machine-readable: [`CIS_Ubuntu_Linux_20.04_LTS_STIG_Benchmark_v2.0.0.json`](CIS_Ubuntu_Linux_20.04_LTS_STIG_Benchmark_v2.0.0.json)

| Status | AWS | Azure | Google Cloud |
|---|---|---|---|
| **Skip**: do not apply on this cloud | 0 | 1 | 0 |
| **Conditional**: apply unless the workload condition is true | 8 | 8 | 8 |
| **Image/launch**: do at image build / instance launch | 19 | 19 | 19 |
| **Adjust**: apply with cloud-specific settings | 77 | 77 | 77 |
| **N/A**: the hardware/component does not exist on cloud VMs; harmless to apply | 13 | 13 | 13 |
| **Apply**: apply as written | 272 | 271 | 272 |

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
| 1.3.1 | Ensure bootloader password is set | Adjust | Adjust | Adjust | [Root password, single-user mode and bootloader password](#root-recovery) |
| 1.3.3 | Ensure authentication required for single user mode | Adjust | Adjust | Adjust | [Root password, single-user mode and bootloader password](#root-recovery) |
| 1.5.1.2 | Ensure AppArmor is enabled in the bootloader configuration | Adjust | Adjust | Adjust | [Kernel boot parameters (audit=1, audit_backlog_limit, SELinux/AppArmor, ...)](#kernel-cmdline) |
| 1.7.2 | Ensure GDM login banner is configured | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.7.3 | Ensure GDM disable-user-list option is enabled | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.7.4 | Ensure GDM screen locks when the user is idle | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.7.5 | Ensure GDM screen locks cannot be overridden | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.7.6 | Ensure GDM automatic mounting of removable media is disabled | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.7.8 | Ensure GDM disabling automatic mounting of removable media is not overridden | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.7.9 | Ensure GDM autorun-never is enabled | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.7.10 | Ensure GDM autorun-never is not overridden | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.7.12 | Ensure Standard Mandatory DoD Notice and Consent Banner displayed via a graphical user logon | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.9.1 | Ensure FIPS mode is enabled | Image/launch | Image/launch | Image/launch | [FIPS mode](#fips) |
| 2.1.2.1 | Ensure chrony is configured with authorized timeserver | Adjust | Adjust | Adjust | [Time synchronization server](#time-sync) |
| 2.1.3.1 | Ensure systemd-timesyncd configured with authorized timeserver | Adjust | Adjust | Adjust | [Time synchronization server](#time-sync) |
| 2.1.4.2 | Ensure ntp is configured with authorized timeserver | Adjust | Adjust | Adjust | [Time synchronization server](#time-sync) |
| 2.1.5 | Ensure system clocks are synchronize to the authoritative time source when the time difference is greater than one second | Adjust | Adjust | Adjust | [Time synchronization server](#time-sync) |
| 2.2.1 | Ensure X Window System is not installed | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 2.2.6 | Ensure NFS is not installed | Conditional | Conditional | Conditional | [NFS client and rpcbind](#nfs-client) |
| 3.1.2 | Ensure wireless interfaces are disabled | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 3.1.3 | Ensure bluetooth services are not in use | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 3.3.1 | Ensure ip forwarding is disabled | Conditional | Conditional | Conditional | [IP forwarding](#ip-forwarding) |
| 3.3.7 | Ensure reverse path filtering is enabled | Conditional | Conditional | Conditional | [Reverse path filtering](#rp-filter) |
| 3.3.11 | Ensure ipv6 router advertisements are not accepted | Conditional | Conditional | Conditional | [IPv6 router advertisements](#ipv6-ra) |
| 3.4.1.3 | Ensure ufw service is enabled | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.4.1.4 | Ensure ufw loopback traffic is configured | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.4.1.5 | Ensure ufw outbound connections are configured | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.4.1.6 | Ensure ufw firewall rules exist for all open ports | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.4.1.7 | Ensure ufw default deny firewall policy | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.4.1.8 | Ensure UFW rate-limits impacted network interfaces | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.4.2.3 | Ensure iptables are flushed with nftables | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.4.2.4 | Ensure a nftables table exists | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.4.2.5 | Ensure nftables base chains exist | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.4.2.6 | Ensure nftables loopback traffic is configured | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.4.2.7 | Ensure nftables outbound and established connections are configured | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.4.2.8 | Ensure nftables default deny firewall policy | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.4.2.9 | Ensure nftables service is enabled | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.4.2.10 | Ensure nftables rules are permanent | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.4.3.2.1 | Ensure iptables default deny firewall policy | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.4.3.2.2 | Ensure iptables loopback traffic is configured | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.4.3.2.3 | Ensure iptables outbound and established connections are configured | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.4.3.2.4 | Ensure iptables firewall rules exist for all open ports | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.4.3.3.1 | Ensure ip6tables default deny firewall policy | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.4.3.3.2 | Ensure ip6tables loopback traffic is configured | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.4.3.3.3 | Ensure ip6tables outbound and established connections are configured | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.4.3.3.4 | Ensure ip6tables firewall rules exist for all open ports | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 4.2.3 | Ensure permissions on SSH private host key files are configured | Adjust | Adjust | Adjust | [SSH host key files](#ssh-host-keys) |
| 4.2.4 | Ensure permissions on SSH public host key files are configured | Adjust | Adjust | Adjust | [SSH host key files](#ssh-host-keys) |
| 4.2.5 | Ensure SSH access is limited | Adjust | Adjust | Adjust | [sshd AllowUsers / AllowGroups](#sshd-access) |
| 4.2.6 | Ensure SSH LogLevel is appropriate | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 4.2.7 | Ensure SSH PAM is enabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 4.2.8 | Ensure SSH root login is disabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 4.2.9 | Ensure SSH HostbasedAuthentication is disabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 4.2.10 | Ensure SSH PermitEmptyPasswords is disabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 4.2.11 | Ensure SSH PermitUserEnvironment is disabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 4.2.12 | Ensure SSH IgnoreRhosts is enabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 4.2.13 | Ensure SSH X11 forwarding is disabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 4.2.17 | Ensure SSH AllowTcpForwarding is disabled | Conditional | Conditional | Conditional | [SSH port forwarding](#sshd-forwarding) |
| 4.2.18 | Ensure SSH warning banner is configured | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 4.2.19 | Ensure SSH MaxAuthTries is set to 4 or less | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 4.2.20 | Ensure SSH MaxStartups is configured | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 4.2.21 | Ensure SSH LoginGraceTime is set to one minute or less | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 4.2.22 | Ensure SSH MaxSessions is set to 10 or less | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 4.2.23 | Ensure SSH Idle Timeout Interval is configured | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 4.2.24 | Ensure network connections associated with SSH traffic are terminated after a period of inactivity | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 4.2.25 | Ensure network connections associated with SSH traffic are terminated at the end of the session or 10 minutes of inactivity | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 4.3.5 | Ensure users must provide password for privilege escalation | Conditional | Conditional | Conditional | [sudo password requirement (NOPASSWD)](#sudo-password) |
| 4.4.6.2 | Ensure the opensc-pcks11 is installed | Adjust | Adjust | Adjust | [Smart card / multifactor login (STIG)](#mfa-smartcard) |
| 4.4.6.4 | Ensure smart card logins for multifactor authentication for local and network access | Adjust | Adjust | Adjust | [Smart card / multifactor login (STIG)](#mfa-smartcard) |
| 4.5.1.2 | Ensure password expiration is 365 days or less | Adjust | Adjust | Adjust | [Password expiry and inactivity for key-only cloud users](#password-aging) |
| 4.5.1.4 | Ensure inactive password lock is 30 days or less | Adjust | Adjust | Adjust | [Password expiry and inactivity for key-only cloud users](#password-aging) |
| 4.5.1.9 | Ensure password expiration is 60 days or less | Adjust | Adjust | Adjust | [Password expiry and inactivity for key-only cloud users](#password-aging) |
| 5.1.1.1.1 | Ensure systemd-journal-remote is installed | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 5.1.1.1.2 | Ensure systemd-journal-remote is configured | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 5.1.1.1.3 | Ensure systemd-journal-remote is enabled | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 5.1.2.6 | Ensure rsyslog is configured to send logs to a remote log host | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 5.2.1.3 | Ensure auditing for processes that start prior to auditd is enabled | Adjust | Adjust | Adjust | [Kernel boot parameters (audit=1, audit_backlog_limit, SELinux/AppArmor, ...)](#kernel-cmdline) |
| 5.2.1.4 | Ensure audit_backlog_limit is sufficient | Adjust | Adjust | Adjust | [Kernel boot parameters (audit=1, audit_backlog_limit, SELinux/AppArmor, ...)](#kernel-cmdline) |
| 5.2.2.2 | Ensure audit logs are not automatically deleted | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 5.2.2.3 | Ensure system is disabled when audit logs are full | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 5.2.2.4 | Ensure crontab scrip running to offload audit events of standalone systems | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 5.2.2.5 | Ensure shut down by default upon audit failure | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 5.2.2.6 | Ensure security personnel are notified when storage volume reaches 75 percent utilization | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 5.2.2.8 | Ensure audit event multiplexor is configured to off-load audit logs onto a different system or storage media from the system being audited | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 5.3.1 | Ensure AIDE is installed | Adjust | Adjust | Adjust | [AIDE file integrity](#aide) |
| 5.3.2 | Ensure aide script to check file integrity is the default | Adjust | Adjust | Adjust | [AIDE file integrity](#aide) |
| 5.3.3 | Ensure filesystem integrity is regularly checked | Adjust | Adjust | Adjust | [AIDE file integrity](#aide) |
| 5.3.5 | Ensure cryptographic mechanisms are used to protect the integrity of audit tools | Adjust | Adjust | Adjust | [AIDE file integrity](#aide) |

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

Recommendations: 1.1.2.3.1, 1.1.2.3.2, 1.1.2.3.3, 1.1.2.4.1, 1.1.2.4.2, 1.1.2.4.3, 1.1.2.5.1, 1.1.2.5.2, 1.1.2.5.3, 1.1.2.5.4, 1.1.2.6.1, 1.1.2.6.2, 1.1.2.6.3, 1.1.2.6.4, 1.1.2.7.1, 1.1.2.7.2, 1.1.2.7.3, 1.1.2.7.4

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

Recommendations: 3.3.1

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

Recommendations: 3.4.1.3, 3.4.1.4, 3.4.1.5, 3.4.1.6, 3.4.1.7, 3.4.1.8, 3.4.2.3, 3.4.2.4, 3.4.2.5, 3.4.2.6, 3.4.2.7, 3.4.2.8, 3.4.2.9, 3.4.2.10, 3.4.3.2.1, 3.4.3.2.2, 3.4.3.2.3, 3.4.3.2.4, 3.4.3.3.1, 3.4.3.3.2, 3.4.3.3.3, 3.4.3.3.4

### Time synchronization server

<a id="time-sync"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Each cloud provides a local, highly available time source; CIS asks for an 'authorized' server.

**How:**

- AWS: Amazon Time Sync Service `server 169.254.169.123 prefer iburst` (IPv6 fd00:ec2::123); on instances with the PTP hardware clock add `refclock PHC /dev/ptp0 poll 0 delay 0.000010 prefer` (CIS AL2023 mentions this). Amazon Linux ships this by default.
- Azure: use the host clock through PTP: `refclock PHC /dev/ptp_hyperv poll 3 dpoll -2 offset 0` (Azure images ship it); NTP servers as a second source.
- Google Cloud: `server metadata.google.internal iburst` (169.254.169.254).
- Put the provider source in the authorized-timeserver list the CIS audit checks.

Recommendations: 2.1.2.1, 2.1.3.1, 2.1.4.2, 2.1.5

### sshd settings and cloud-init

<a id="sshd-config"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** cloud-init writes sshd settings at first boot (e.g. /etc/ssh/sshd_config.d/50-cloud-init.conf with PasswordAuthentication) and sshd uses the first value it reads for a keyword, so a CIS value written later in the files is ignored.

**How:**

- Write the CIS sshd settings to a drop-in that is read first, e.g. `/etc/ssh/sshd_config.d/00-cis.conf` (the `Include` line must be at the top of sshd_config), or above the Include line; check the effective value with `sshd -T`.
- Set the matching cloud-init options so they do not fight the hardening: `ssh_pwauth: false`, `disable_root: true`.
- Keep the provider login paths working: EC2 Instance Connect and GCP OS Login add an `AuthorizedKeysCommand`; Azure and GCP agents manage `authorized_keys`.

Recommendations: 4.2.6, 4.2.7, 4.2.8, 4.2.9, 4.2.10, 4.2.11, 4.2.12, 4.2.13, 4.2.18, 4.2.19, 4.2.20, 4.2.21, 4.2.22, 4.2.23, 4.2.24, 4.2.25

### sshd AllowUsers / AllowGroups

<a id="sshd-access"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** The cloud creates the login users: ec2-user / ubuntu / admin on AWS, the admin user chosen at creation on Azure, users from metadata SSH keys or OS Login on Google Cloud. A list that leaves them out locks everyone out.

**How:**

- Prefer `AllowGroups` with a group that the provisioning adds users to, and add the default user to it in the image or with cloud-init (`groups:`).
- AWS: include the AMI default user and `ssm-user` is not needed (Session Manager does not use sshd). Azure: include the deployment admin user / the Microsoft Entra login groups. Google Cloud: include `google-sudoers` members or the OS Login users.
- Test from a second session before closing the first one; keep the serial console as a recovery path.

Recommendations: 4.2.5

### SSH port forwarding

<a id="sshd-forwarding"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Is an SSH bastion/jump host or needs SSH port forwarding (ProxyJump, IDE remote) (`cis_ssh_forwarding_needed: true`)

**Why:** Bastion/jump hosts (ProxyJump uses TCP forwarding), database tunnels and IDE remote sessions need forwarding. SSM Session Manager port forwarding and GCP IAP TCP forwarding do not use sshd forwarding.

**How:**

- Bastions: allow forwarding only there (a `Match Group` block) and record the exception; elsewhere apply as written. Consider replacing bastions with SSM Session Manager, Azure Bastion or IAP.

Recommendations: 4.2.17

### SSH host key files

<a id="ssh-host-keys"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** cloud-init deletes and regenerates SSH host keys on the first boot of every instance, so permissions set in the image are not what the running instance has.

**How:**

- Re-apply and audit these controls after first boot (Ansible from user-data, SSM State Manager, Azure Machine Configuration, GCP OS Config), not only at image build.

Recommendations: 4.2.3, 4.2.4

### sudo password requirement (NOPASSWD)

<a id="sudo-password"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Admins log in with SSH keys only and have no password (the cloud default) (`cis_admins_have_passwords: false`)

**Why:** Cloud default users log in with SSH keys, have no password and get passwordless sudo from the platform: /etc/sudoers.d/90-cloud-init-users (ec2-user, ubuntu, ...), /etc/sudoers.d/ssm-agent-users (SSM Session Manager), the google-sudoers group / OS Login admin role. Removing NOPASSWD leaves nobody able to use sudo, and Ansible `become` fails.

**How:**

- Either give the admin accounts passwords (stored in Secrets Manager / Key Vault / Secret Manager) and pass them to Ansible as `ansible_become_password`, then remove NOPASSWD;
- or keep NOPASSWD for one automation/admin group, remove it everywhere else, and record the exception. Do this in the image and re-check after first boot, because cloud-init writes its sudoers file when it creates the user.

Recommendations: 4.3.5

### Password expiry and inactivity for key-only cloud users

<a id="password-aging"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** cloud-init and the guest agents create users with useradd, so they get PASS_MAX_DAYS and the inactivity lock from login.defs / useradd defaults. When that (unused) password ages out, PAM's account check refuses or forces a password change even for SSH-key logins (CIS AL2023 notes this for ec2-user).

**How:**

- Apply the policy to accounts that have passwords. For key-only users keep the password field locked (`!` or `*`) and clear the aging: `chage -M 99999 -I -1 <user>`; the CIS audit only checks accounts with a password hash.
- Or give these users passwords and include them in normal rotation.

Recommendations: 4.5.1.2, 4.5.1.4, 4.5.1.9

### Root password, single-user mode and bootloader password

<a id="root-recovery"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud images ship with root locked; the serial console (EC2 Serial Console, Azure Serial Console, GCP serial port) is the recovery path, and emergency mode then needs the root password and GRUB editing needs the bootloader password.

**How:**

- Generate a unique root and GRUB password per image or instance, store them in Secrets Manager / Key Vault / Secret Manager, and document the break-glass procedure.
- Keep the provider console arguments on the kernel command line (e.g. console=ttyS0) when editing GRUB.

Recommendations: 1.3.1, 1.3.3

### Kernel boot parameters (audit=1, audit_backlog_limit, SELinux/AppArmor, ...)

<a id="kernel-cmdline"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud images add their own kernel arguments, and Ubuntu cloud images override GRUB_CMDLINE_LINUX_DEFAULT from /etc/default/grub.d/50-cloudimg-settings.cfg, so edits to /etc/default/grub alone have no effect there.

**How:**

- RHEL family / Amazon Linux: `grubby --update-kernel ALL --args 'audit=1 audit_backlog_limit=8192'`.
- Ubuntu/Debian cloud images: add a later file, e.g. /etc/default/grub.d/99-cis.cfg that appends to `GRUB_CMDLINE_LINUX`, then `update-grub`; keep the console arguments.
- Reboot and check /proc/cmdline. Bake it into the image so every instance boots with it.

Recommendations: 1.5.1.2, 5.2.1.3, 5.2.1.4

### auditd action when the disk is full

<a id="audit-disk-full"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** `single` or `halt` on a full audit disk makes a cloud instance unreachable or stopped (an Auto Scaling group then replaces it), and `keep_logs` fills the disk.

**How:**

- Give /var/log/audit its own volume (see separate-volumes), alarm on its free space, and ship audit logs off the instance (CloudWatch agent, Azure Monitor Agent, Google Ops Agent, or rsyslog/audisp-remote).
- Then decide per risk: keep the CIS values (accepting the outage) or use `SYSLOG`/`SUSPEND` with alerting, and record the decision.

Recommendations: 5.2.2.2, 5.2.2.3, 5.2.2.5, 5.2.2.6

### Remote log host / log off-loading

<a id="remote-logging"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** On cloud the usual collector is the provider's log service, which CIS checks do not recognise.

**How:**

- Either point rsyslog / systemd-journal-upload / audisp at your central collector (as CIS checks), or use CloudWatch agent / Azure Monitor Agent / Google Ops Agent and record it as the compensating control.
- Allow the collector endpoint in the host firewall.

Recommendations: 5.1.1.1.1, 5.1.1.1.2, 5.1.1.1.3, 5.1.2.6, 5.2.2.4, 5.2.2.8

### AIDE file integrity

<a id="aide"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** A database built in the image does not match the instance after cloud-init and the agents change files on first boot; agent updates then raise alerts every day.

**How:**

- Initialise the database after first boot (or re-baseline it) and exclude paths the platform changes: /var/lib/cloud, /var/log, /var/lib/amazon/ssm, /var/lib/waagent, /var/lib/google, /etc/sudoers.d/90-cloud-init-users.
- Run the check off-peak: on burstable instances (t3, B-series, e2) a full scan uses CPU credits. Send the report to your log service.

Recommendations: 5.3.1, 5.3.2, 5.3.3, 5.3.5

### NFS client and rpcbind

<a id="nfs-client"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Mounts NFS shares (Amazon EFS, Azure Files NFS, Azure NetApp Files, Filestore) (`cis_uses_nfs: true`)

**Why:** Amazon EFS (amazon-efs-utils), Azure Files NFS / Azure NetApp Files and Filestore mounts need the NFS client package; NFSv3 mounts (some Filestore and NetApp volumes) also need rpcbind for locking.

**How:**

- NFS clients: keep nfs-utils / nfs-common and mask only `nfs-server`; keep rpcbind only for NFSv3 mounts. Other servers: apply as written.

Recommendations: 2.2.6

### FIPS mode

<a id="fips"></a>AWS: **Image/launch** · Azure: **Image/launch** · Google Cloud: **Image/launch**

**Why:** FIPS mode must be enabled before keys are generated and needs a reboot.

**How:**

- Use the provider's FIPS images or enable FIPS at image build (`fips-mode-setup --enable`, reboot), then use the provider's FIPS endpoints for API calls.

Recommendations: 1.9.1

### Smart card / multifactor login (STIG)

<a id="mfa-smartcard"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud VMs have no smart card reader on a console; administrators reach them over SSH, the agent shell or the serial console.

**How:**

- Put the multifactor step in front of the VM: IAM Identity Center/IAM with MFA for SSM Session Manager and EC2 Instance Connect, Microsoft Entra ID login with MFA (Conditional Access) on Azure, OS Login with 2-step verification on Google Cloud; or SSH certificates from a CA that requires MFA.
- Install the PIV/PKCS#11 packages only where users really sign in with smart cards (VDI), and record the compensating control elsewhere.

Recommendations: 4.4.6.2, 4.4.6.4

### Hardware that cloud VMs do not have

<a id="no-hardware"></a>AWS: **N/A** · Azure: **N/A** · Google Cloud: **N/A**

**Why:** Cloud VMs have no Wi-Fi, Bluetooth or USB devices and server images have no desktop.

**How:**

- Harmless to apply; the audit passes because the component is absent.

Recommendations: 1.1.1.9, 1.7.2, 1.7.3, 1.7.4, 1.7.5, 1.7.6, 1.7.8, 1.7.9, 1.7.10, 1.7.12, 2.2.1, 3.1.2, 3.1.3

## Recommendations that apply as written (271)

No cloud-specific handling is needed for these on AWS, Azure or Google Cloud.

<details><summary>Show the list</summary>

| ID | Title |
|---|---|
| 1.1.1.1 | Ensure cramfs kernel module is not available |
| 1.1.1.2 | Ensure freevxfs kernel module is not available |
| 1.1.1.3 | Ensure hfs kernel module is not available |
| 1.1.1.4 | Ensure hfsplus kernel module is not available |
| 1.1.1.5 | Ensure jffs2 kernel module is not available |
| 1.1.1.10 | Ensure data-at-rest encryption is enabled |
| 1.1.1.11 | Ensure data-at-rest employs cryptographic mechanisms to prevent unauthorized modification |
| 1.1.1.12 | Ensure sticky bit is set on all world-writable directories |
| 1.2.1 | Ensure updates, patches, and additional security software are installed |
| 1.2.2 | Ensure package manager repositories are configured |
| 1.2.3 | Ensure GPG keys are configured |
| 1.2.4 | Ensure apt is configured to prevent installation without verification of a recognized and approved digital signature |
| 1.2.5 | Ensure the Advance Package Tool removes all software components after updated versions have been installed |
| 1.3.2 | Ensure permissions on bootloader config are configured |
| 1.4.1 | Ensure XD/NX support is enabled |
| 1.4.2 | Ensure address space layout randomization (ASLR) is enabled |
| 1.4.3 | Ensure ptrace_scope is restricted |
| 1.4.4 | Ensure prelink is not installed |
| 1.4.5 | Ensure maxlogins is 10 or less |
| 1.4.6 | Ensure Automatic Error Reporting is not enabled |
| 1.4.7 | Ensure kdump service is not enabled |
| 1.4.8 | Ensure core dumps are restricted |
| 1.4.9 | Ensure the Ctrl-Alt-Delete key sequence is disabled |
| 1.4.10 | Ensure dmesg_restrict is enabled |
| 1.5.1.1 | Ensure AppArmor is installed |
| 1.5.1.3 | Ensure AppArmor is installed, enabled, and active |
| 1.5.1.4 | Ensure all AppArmor Profiles are in enforce or complain mode |
| 1.5.1.5 | Ensure all AppArmor Profiles are enforcing |
| 1.6.1 | Ensure message of the day is configured properly |
| 1.6.2 | Ensure local login warning banner is configured properly |
| 1.6.3 | Ensure remote login warning banner is configured properly |
| 1.6.4 | Ensure permissions on /etc/motd are configured |
| 1.6.5 | Ensure permissions on /etc/issue are configured |
| 1.6.6 | Ensure permissions on /etc/issue.net are configured |
| 1.7.1 | Ensure GNOME Display Manager is removed |
| 1.7.7 | Ensure user's session lock is enabled |
| 1.7.11 | Ensure XDCMP is not enabled |
| 1.7.13 | Ensure the graphical user Ctrl-Alt-Delete key sequence is disabled |
| 1.8.1 | Ensure vlock is installed |
| 1.8.2 | Ensure Endpoint Security for Linux Threat Prevention is installed |
| 2.1.1.1 | Ensure a single time synchronization daemon is in use |
| 2.1.2.2 | Ensure chrony is running as user _chrony |
| 2.1.2.3 | Ensure chrony is enabled and running |
| 2.1.3.2 | Ensure systemd-timesyncd is enabled and running |
| 2.1.4.1 | Ensure ntp access control is configured |
| 2.1.4.3 | Ensure ntp is running as user ntp |
| 2.1.4.4 | Ensure ntp is enabled and running |
| 2.1.6 | Ensure system clocks are synchronized with a time server designated for the appropriate DoD network |
| 2.1.7 | Ensure system timezone is set to UTC or GMT |
| 2.2.2 | Ensure Avahi Server is not installed |
| 2.2.3 | Ensure CUPS is not installed |
| 2.2.4 | Ensure DHCP Server is not installed |
| 2.2.5 | Ensure LDAP server is not installed |
| 2.2.7 | Ensure DNS Server is not installed |
| 2.2.8 | Ensure FTP Server is not installed |
| 2.2.9 | Ensure HTTP server is not installed |
| 2.2.10 | Ensure IMAP and POP3 server are not installed |
| 2.2.11 | Ensure Samba is not installed |
| 2.2.12 | Ensure HTTP Proxy Server is not installed |
| 2.2.13 | Ensure SNMP Server is not installed |
| 2.2.14 | Ensure NIS Server is not installed |
| 2.2.15 | Ensure dnsmasq is not installed |
| 2.2.16 | Ensure mail transfer agent is configured for local-only mode |
| 2.2.17 | Ensure telnetd is not installed |
| 2.2.18 | Ensure rsync service is either not installed or is masked |
| 2.2.19 | Ensure rsh-server is not installed |
| 2.3.1 | Ensure NIS Client is not installed |
| 2.3.2 | Ensure rsh client is not installed |
| 2.3.3 | Ensure talk client is not installed |
| 2.3.4 | Ensure telnet client is not installed |
| 2.3.5 | Ensure LDAP client is not installed |
| 2.3.6 | Ensure RPC is not installed |
| 2.4 | Ensure nonessential services are removed or masked |
| 3.1.1 | Ensure IPv6 status is identified |
| 3.2.1 | Ensure dccp kernel module is not available |
| 3.2.2 | Ensure sctp kernel module is not available |
| 3.2.3 | Ensure rds kernel module is not available |
| 3.2.4 | Ensure tipc kernel module is not available |
| 3.3.2 | Ensure packet redirect sending is disabled |
| 3.3.3 | Ensure bogus icmp responses are ignored |
| 3.3.4 | Ensure broadcast icmp requests are ignored |
| 3.3.5 | Ensure icmp redirects are not accepted |
| 3.3.6 | Ensure secure icmp redirects are not accepted |
| 3.3.8 | Ensure tcp syn Cookies is enabled |
| 3.3.9 | Ensure source routed packets are not accepted |
| 3.3.10 | Ensure suspicious packets are logged |
| 3.4.1.1 | Ensure ufw is installed |
| 3.4.1.2 | Ensure iptables-persistent is not installed with ufw |
| 3.4.2.1 | Ensure nftables is installed |
| 3.4.2.2 | Ensure ufw is uninstalled or disabled with nftables |
| 3.4.3.1.1 | Ensure iptables packages are installed |
| 3.4.3.1.2 | Ensure nftables is not installed with iptables |
| 3.4.3.1.3 | Ensure ufw is uninstalled or disabled with iptables |
| 4.1.1.1 | Ensure cron daemon is enabled and active |
| 4.1.1.2 | Ensure permissions on /etc/crontab are configured |
| 4.1.1.3 | Ensure permissions on /etc/cron.hourly are configured |
| 4.1.1.4 | Ensure permissions on /etc/cron.daily are configured |
| 4.1.1.5 | Ensure permissions on /etc/cron.weekly are configured |
| 4.1.1.6 | Ensure permissions on /etc/cron.monthly are configured |
| 4.1.1.7 | Ensure permissions on /etc/cron.d are configured |
| 4.1.1.8 | Ensure crontab is restricted to authorized users |
| 4.1.2.1 | Ensure at is restricted to authorized users |
| 4.2.1 | Ensure SSH is installed and active |
| 4.2.2 | Ensure permissions on /etc/ssh/sshd_config are configured |
| 4.2.14 | Ensure only strong Ciphers are used |
| 4.2.15 | Ensure only strong MAC algorithms are used |
| 4.2.16 | Ensure only strong Key Exchange algorithms are used |
| 4.2.26 | Ensure Standard Mandatory DoD Notice and Consent Banner displayed before granting any local or remote connection to the system |
| 4.2.27 | Ensure only FIPS validated MAC algorithms are used |
| 4.2.28 | Ensure only FIPS validated Ciphers are used |
| 4.2.29 | Ensure only FIPS validated Key Exchange algorithms are used |
| 4.2.30 | Ensure X11UseLocalhost is enabled |
| 4.3.1 | Ensure sudo is installed |
| 4.3.2 | Ensure sudo commands use pty |
| 4.3.3 | Ensure sudo log file exists |
| 4.3.4 | Ensure only users who need access to security functions are part of sudo group |
| 4.3.6 | Ensure re-authentication for privilege escalation is not disabled globally |
| 4.3.7 | Ensure sudo authentication timeout is configured correctly |
| 4.3.8 | Ensure access to the su command is restricted |
| 4.4.1.1 | Ensure new and changed passwords use pwquality |
| 4.4.1.2 | Ensure password creation requirements are configured |
| 4.4.1.3 | Ensure maximum number of same consecutive characters in a password is configured |
| 4.4.1.4 | Ensure the number of changed characters in a new password is configured |
| 4.4.1.5 | Ensure preventing the use of dictionary words for passwords is configured |
| 4.4.1.6 | Ensure password includes at least one upper-case character |
| 4.4.1.7 | Ensure password includes at least one lower-case character |
| 4.4.1.8 | Ensure password includes at least one numeric character |
| 4.4.1.9 | Ensure password includes at least one special character |
| 4.4.1.10 | Ensure change of at least 8 characters when passwords are changed |
| 4.4.1.11 | Ensure password is at least 15 characters |
| 4.4.2.1 | Ensure password reuse is limited |
| 4.4.3.1 | Ensure lockout for failed password attempts is configured |
| 4.4.3.2 | Ensure lockout for three or more failed password attempts is configured |
| 4.4.4.1 | Ensure strong password hashing algorithm is configured |
| 4.4.4.2 | Ensure pam modules do not include nullok |
| 4.4.5.1 | Ensure PAM prohibits the use of cached authentications after one day |
| 4.4.6.1 | Ensure the libpam-pkcs11 package is installed |
| 4.4.6.3 | Ensure authenticated identity is mapped to the user or group account for PKI-based authentication |
| 4.4.6.5 | Ensure certificates are validated by constructing a certification path to an accepted trust anchor |
| 4.4.6.6 | Ensure Personal Identity Verification credentials are electronically verified |
| 4.4.6.7 | Ensure PKI local cache of revocation data |
| 4.4.7.1 | Ensure last successful account logon is displayed upon logon |
| 4.4.8.1 | Ensure login delay after failed logon attempt |
| 4.4.9 | Ensure all current passwords uses the configured hashing algorithm |
| 4.5.1.1 | Ensure minimum days between password changes is configured |
| 4.5.1.3 | Ensure password expiration warning days is 7 or more |
| 4.5.1.5 | Ensure all users last password change date is in the past |
| 4.5.1.6 | Ensure ENCRYPT_METHOD is SHA512 |
| 4.5.1.7 | Ensure temporary accounts expiration time of 72 hours or less |
| 4.5.1.8 | Ensure root account is locked |
| 4.5.1.10 | Ensure emergency accounts are removed or disabled after 72 hours |
| 4.5.1.11 | Ensure immediate change to a permanent password |
| 4.5.2 | Ensure system accounts are secured |
| 4.5.3 | Ensure default group for the root account is GID 0 |
| 4.5.4 | Ensure default user umask is 027 or more restrictive |
| 4.5.5 | Ensure default user shell timeout is configured |
| 4.5.6 | Ensure default user umask is 077 or more restrictive |
| 4.5.7 | Ensure nologin is not listed in /etc/shells |
| 4.5.8 | Ensure default user shell timeout is 600 seconds or less |
| 4.6 | Ensure /etc/ssl/certs only contains certificate files whose sha256 fingerprint match the fingerprint of DoD PKI-established certificate authorities |
| 5.1.1.1.4 | Ensure journald is not configured to receive logs from a remote client |
| 5.1.1.2 | Ensure journald service is enabled |
| 5.1.1.3 | Ensure journald is configured to compress large log files |
| 5.1.1.4 | Ensure journald is configured to write logfiles to persistent disk |
| 5.1.1.5 | Ensure journald is not configured to send logs to rsyslog |
| 5.1.1.6 | Ensure journald log rotation is configured per site policy |
| 5.1.1.7 | Ensure journald default file permissions configured |
| 5.1.2.1 | Ensure rsyslog is installed |
| 5.1.2.2 | Ensure rsyslog service is enabled |
| 5.1.2.3 | Ensure journald is configured to send logs to rsyslog |
| 5.1.2.4 | Ensure rsyslog default file permissions are configured |
| 5.1.2.5 | Ensure logging is configured |
| 5.1.2.7 | Ensure remote access methods are monitored |
| 5.1.2.8 | Ensure rsyslog is not configured to receive logs from a remote client |
| 5.1.3.1 | Ensure /var/log is owned by root |
| 5.1.3.2 | Ensure /var/log is group-owned by syslog |
| 5.1.3.3 | Ensure /var/log is mode 0755 or more restrictive |
| 5.1.3.4 | Ensure all logfiles have appropriate access configured |
| 5.1.3.5 | Ensure /var/log/syslog is owned by syslog |
| 5.1.3.6 | Ensure /var/log/syslog is group-owned by adm |
| 5.1.3.7 | Ensure /var/log/syslog is 0640 or more restrictive |
| 5.2.1.1 | Ensure auditd is installed |
| 5.2.1.2 | Ensure auditd service is enabled and active |
| 5.2.2.1 | Ensure audit log storage size is configured |
| 5.2.2.7 | Ensure sufficient storage capacity to store at least one week worth of audit records |
| 5.2.3.1 | Ensure changes to system administration scope (sudoers) is collected |
| 5.2.3.2 | Ensure actions as another user are always logged |
| 5.2.3.3 | Ensure events that modify the sudo log file are collected |
| 5.2.3.4 | Ensure events that modify date and time information are collected |
| 5.2.3.5 | Ensure events that modify the system's network environment are collected |
| 5.2.3.6 | Ensure use of privileged commands are collected |
| 5.2.3.7 | Ensure unsuccessful file access attempts are collected |
| 5.2.3.8 | Ensure events that modify user/group information are collected |
| 5.2.3.9 | Ensure discretionary access control permission modification events are collected |
| 5.2.3.10 | Ensure successful file system mounts are collected |
| 5.2.3.11 | Ensure session initiation information is collected |
| 5.2.3.12 | Ensure login and logout events are collected |
| 5.2.3.13 | Ensure file deletion events by users are collected |
| 5.2.3.14 | Ensure events that modify the system's Mandatory Access Controls are collected |
| 5.2.3.15 | Ensure successful and unsuccessful attempts to use the chcon command are recorded |
| 5.2.3.16 | Ensure successful and unsuccessful attempts to use the setfacl command are recorded |
| 5.2.3.17 | Ensure successful and unsuccessful attempts to use the chacl command are recorded |
| 5.2.3.18 | Ensure successful and unsuccessful attempts to use the usermod command are recorded |
| 5.2.3.19 | Ensure kernel module loading unloading and modification is collected |
| 5.2.3.20 | Ensure successful and unsuccessful uses of the su command are collected |
| 5.2.3.21 | Ensure successful and unsuccessful uses of the chfn command are collected |
| 5.2.3.22 | Ensure successful and unsuccessful uses of the ssh- agent command are collected |
| 5.2.3.23 | Ensure successful and unsuccessful uses of the ssh- keysign command are collected |
| 5.2.3.24 | Ensure successful and unsuccessful attempts to use the fdisk command are recorded |
| 5.2.3.25 | Ensure successful and unsuccessful uses of the sudo command are recorded |
| 5.2.3.26 | Ensure successful and unsuccessful attempts to use the pam_timestamp_check command are recorded |
| 5.2.3.27 | Ensure successful and unsuccessful attempts to use the sudoedit command are recorded |
| 5.2.3.28 | Ensure successful and unsuccessful attempts to use the crontab command are recorded |
| 5.2.3.29 | Ensure successful and unsuccessful attempts to use the chsh command are recorded |
| 5.2.3.30 | Ensure successful and unsuccessful attempts to use the chage command are recorded |
| 5.2.3.31 | Ensure successful and unsuccessful attempts to use the newgrp command are recorded |
| 5.2.3.32 | Ensure successful and unsuccessful attempts to use the gpasswd command are recorded |
| 5.2.3.33 | Ensure successful and unsuccessful attempts to use the unix_update command are recorded |
| 5.2.3.34 | Ensure successful and unsuccessful attempts to use the apparmor_parser command are recorded |
| 5.2.3.35 | Ensure successful and unsuccessful attempts to use the passwd command are recorded |
| 5.2.3.36 | Ensure the running and on disk configuration is the same |
| 5.2.3.37 | Ensure the audit configuration is immutable |
| 5.2.4.1 | Ensure the audit log directory is 0750 or more restrictive |
| 5.2.4.2 | Ensure audit log files are mode 0640 or more restrictive |
| 5.2.4.3 | Ensure audit log files are mode 0600 or more restrictive |
| 5.2.4.4 | Ensure only authorized users own audit log files |
| 5.2.4.5 | Ensure only authorized groups own audit log files |
| 5.2.4.6 | Ensure audit configuration files are 640 or more restrictive |
| 5.2.4.7 | Ensure only authorized users own audit configuration files |
| 5.2.4.8 | Ensure only authorized groups own audit configuration files |
| 5.2.4.9 | Ensure audit tools are 755 or more restrictive |
| 5.2.4.10 | Ensure only authorized users own audit tools |
| 5.2.4.11 | Ensure only authorized groups own audit tools |
| 5.3.4 | Ensure System Administrator are notified of changes to the baseline configuration or anomalies |
| 6.1.1 | Ensure permissions on /etc/passwd are configured |
| 6.1.2 | Ensure permissions on /etc/passwd- are configured |
| 6.1.3 | Ensure permissions on /etc/group are configured |
| 6.1.4 | Ensure permissions on /etc/group- are configured |
| 6.1.5 | Ensure permissions on /etc/shadow are configured |
| 6.1.6 | Ensure permissions on /etc/shadow- are configured |
| 6.1.7 | Ensure permissions on /etc/gshadow are configured |
| 6.1.8 | Ensure permissions on /etc/gshadow- are configured |
| 6.1.9 | Ensure permissions on /etc/shells are configured |
| 6.1.10 | Ensure permissions on /etc/opasswd are configured |
| 6.1.11 | Ensure world writable files and directories are secured |
| 6.1.12 | Ensure no unowned or ungrouped files or directories exist |
| 6.1.13 | Ensure SUID and SGID files are reviewed |
| 6.1.14 | Ensure system command files are group-owned by root |
| 6.1.15 | Ensure system command files are owned by root |
| 6.1.16 | Ensure directories that contain system commands set to 0755 or more restrictive |
| 6.1.17 | Ensure system library directories are group-owned by root |
| 6.1.18 | Ensure system library files are group-owned by root |
| 6.1.19 | Ensure directories that contain system commands set to 0755 or more restrictive |
| 6.1.20 | Ensure system library directories are owned by root |
| 6.1.21 | Ensure directories that contain system commands are owned by root |
| 6.1.22 | Ensure system library files are owned by root |
| 6.1.23 | Ensure directories that contain system commands are group-owned by root |
| 6.1.24 | Ensure system library directories are 0755 or more restrictive |
| 6.1.25 | Ensure system library files are 0755 or more restrictive |
| 6.2.1 | Ensure accounts in /etc/passwd use shadowed passwords |
| 6.2.2 | Ensure /etc/shadow password fields are not empty |
| 6.2.3 | Ensure all groups in /etc/passwd exist in /etc/group |
| 6.2.4 | Ensure shadow group is empty |
| 6.2.5 | Ensure no duplicate UIDs exist |
| 6.2.6 | Ensure no duplicate GIDs exist |
| 6.2.7 | Ensure no duplicate user names exist |
| 6.2.8 | Ensure no duplicate group names exist |
| 6.2.9 | Ensure root PATH Integrity |
| 6.2.10 | Ensure root is the only UID 0 account |
| 6.2.11 | Ensure local interactive user home directories are configured |
| 6.2.12 | Ensure local interactive user dot files access is configured |

</details>
