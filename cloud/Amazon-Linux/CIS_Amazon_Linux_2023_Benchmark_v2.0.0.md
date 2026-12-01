# Cloud deployment notes: CIS Amazon Linux 2023 Benchmark v2.0.0

How to apply this benchmark on **AWS, Azure and Google Cloud** VMs: which recommendations apply as written, which need cloud-specific settings, and which conflict with a cloud feature. Read [the cloud guide](../README.md) first for the statuses, the hardening workflow and the platform reference.

Source: [`extracted/Amazon-Linux/CIS_Amazon_Linux_2023_Benchmark_v2.0.0`](../../extracted/Amazon-Linux/CIS_Amazon_Linux_2023_Benchmark_v2.0.0/README.md) · 342 recommendations · machine-readable: [`CIS_Amazon_Linux_2023_Benchmark_v2.0.0.json`](CIS_Amazon_Linux_2023_Benchmark_v2.0.0.json)

| Status | AWS | Azure | Google Cloud |
|---|---|---|---|
| **Skip**: do not apply on this cloud | 0 | 1 | 0 |
| **Conditional**: apply unless the workload condition is true | 15 | 15 | 15 |
| **Image/launch**: do at image build / instance launch | 18 | 18 | 18 |
| **Adjust**: apply with cloud-specific settings | 54 | 54 | 54 |
| **N/A**: the hardware/component does not exist on cloud VMs; harmless to apply | 9 | 9 | 9 |
| **Apply**: apply as written | 246 | 245 | 246 |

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
| 1.1.1.1 | Ensure overlay kernel module is not available | Conditional | Conditional | Conditional | [overlay / overlayfs kernel module (containers)](#kmod-overlay) |
| 1.1.1.2 | Ensure squashfs kernel module is not available | Conditional | Conditional | Conditional | [squashfs kernel module (snaps)](#kmod-squashfs) |
| 1.1.1.3 | Ensure udf kernel module is not available | Apply | Skip | Apply | [udf kernel module (Azure provisioning)](#kmod-udf) |
| 1.1.1.4 | Ensure usb-storage kernel module is not available | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.1.2.1.1 | Ensure /tmp is tmpfs or a separate partition | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 1.1.2.1.2 | Ensure nodev option set on /tmp partition | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 1.1.2.1.3 | Ensure nosuid option set on /tmp partition | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 1.1.2.1.4 | Ensure noexec option set on /tmp partition | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 1.1.2.2.1 | Ensure /dev/shm is tmpfs or a separate partition | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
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
| 1.3.1.2 | Ensure SELinux is not disabled in bootloader configuration | Adjust | Adjust | Adjust | [Kernel boot parameters (audit=1, audit_backlog_limit, SELinux/AppArmor, ...)](#kernel-cmdline) |
| 1.3.1.6 | Ensure no unconfined services exist | Adjust | Adjust | Adjust | [Unconfined services (SELinux)](#mac-unconfined) |
| 1.4.1 | Ensure bootloader password is set | Adjust | Adjust | Adjust | [Root password, single-user mode and bootloader password](#root-recovery) |
| 1.4.4 | Ensure authentication is required when booting into emergency mode | Adjust | Adjust | Adjust | [Root password, single-user mode and bootloader password](#root-recovery) |
| 1.8.1 | Ensure GDM login banner is configured | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.8.2 | Ensure GDM disable-user-list is configured | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.8.3 | Ensure GDM screen lock is configured | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.8.4 | Ensure GDM automount is configured | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.8.5 | Ensure GDM autorun-never is configured | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 2.1.10 | Ensure rpcbind services are not in use | Conditional | Conditional | Conditional | [NFS client and rpcbind](#nfs-client) |
| 2.1.18 | Ensure a graphical user interface is not in use | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 2.1.19 | Ensure X window server services are not in use | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 2.3.2 | Ensure chrony is configured | Adjust | Adjust | Adjust | [Time synchronization server](#time-sync) |
| 3.1.2 | Ensure bluetooth services are not in use | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 3.3.1.1 | Ensure net.ipv4.ip_forward is configured | Conditional | Conditional | Conditional | [IP forwarding](#ip-forwarding) |
| 3.3.1.2 | Ensure net.ipv4.conf.all.forwarding is configured | Conditional | Conditional | Conditional | [IP forwarding](#ip-forwarding) |
| 3.3.1.3 | Ensure net.ipv4.conf.default.forwarding is configured | Conditional | Conditional | Conditional | [IP forwarding](#ip-forwarding) |
| 3.3.1.12 | Ensure net.ipv4.conf.all.rp_filter is configured | Conditional | Conditional | Conditional | [Reverse path filtering](#rp-filter) |
| 3.3.1.13 | Ensure net.ipv4.conf.default.rp_filter is configured | Conditional | Conditional | Conditional | [Reverse path filtering](#rp-filter) |
| 3.3.2.1 | Ensure net.ipv6.conf force_forwarding is not enabled | Conditional | Conditional | Conditional | [IP forwarding](#ip-forwarding) |
| 3.3.2.2 | Ensure net.ipv6.conf.all.forwarding is configured | Conditional | Conditional | Conditional | [IP forwarding](#ip-forwarding) |
| 3.3.2.3 | Ensure net.ipv6.conf.default.forwarding is configured | Conditional | Conditional | Conditional | [IP forwarding](#ip-forwarding) |
| 3.3.2.8 | Ensure net.ipv6.conf.all.accept_ra is configured | Conditional | Conditional | Conditional | [IPv6 router advertisements](#ipv6-ra) |
| 3.3.2.9 | Ensure net.ipv6.conf.default.accept_ra is configured | Conditional | Conditional | Conditional | [IPv6 router advertisements](#ipv6-ra) |
| 4.1.3 | Ensure firewalld.service is configured | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 4.1.4 | Ensure firewalld active zone target is configured | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 4.1.5 | Ensure firewalld loopback traffic is configured | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 4.1.6 | Ensure firewalld loopback source address traffic is configured | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 4.1.7 | Ensure firewalld services and ports are configured | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 4.1.8 | Ensure firewalld default zone is set to drop | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 4.1.10 | Ensure firewalld logs denied packets | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 4.1.11 | Ensure firewalld blocks ICMP timestamp requests and replies | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 5.1.3 | Ensure access to SSH private host key files is configured | Adjust | Adjust | Adjust | [SSH host key files](#ssh-host-keys) |
| 5.1.4 | Ensure access to SSH public host key files is configured | Adjust | Adjust | Adjust | [SSH host key files](#ssh-host-keys) |
| 5.1.5 | Ensure sshd Ciphers are configured | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.6 | Ensure sshd KexAlgorithms is configured | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.7 | Ensure sshd MACs are configured | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.8 | Ensure sshd access is configured | Adjust | Adjust | Adjust | [sshd AllowUsers / AllowGroups](#sshd-access) |
| 5.1.9 | Ensure sshd Banner is configured | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.10 | Ensure sshd ClientAliveInterval and ClientAliveCountMax are configured | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.11 | Ensure sshd DisableForwarding is enabled | Conditional | Conditional | Conditional | [SSH port forwarding](#sshd-forwarding) |
| 5.1.12 | Ensure sshd GSSAPIAuthentication is disabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.13 | Ensure sshd HostbasedAuthentication is disabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.14 | Ensure sshd IgnoreRhosts is enabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.15 | Ensure sshd LoginGraceTime is configured | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.16 | Ensure sshd LogLevel is configured | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.17 | Ensure sshd MaxAuthTries is configured | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.18 | Ensure sshd MaxStartups is configured | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.19 | Ensure sshd MaxSessions is configured | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.20 | Ensure sshd PermitEmptyPasswords is disabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.21 | Ensure sshd PermitRootLogin is disabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.22 | Ensure sshd PermitUserEnvironment is disabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.1.23 | Ensure sshd UsePAM is enabled | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 5.2.6 | Ensure users must provide password for escalation | Conditional | Conditional | Conditional | [sudo password requirement (NOPASSWD)](#sudo-password) |
| 5.3.3.1.3 | Ensure password failed attempts lockout includes root account | Adjust | Adjust | Adjust | [Account lockout that includes root](#faillock-root) |
| 5.4.1.1 | Ensure password expiration is configured | Adjust | Adjust | Adjust | [Password expiry and inactivity for key-only cloud users](#password-aging) |
| 5.4.1.5 | Ensure inactive password lock is configured | Adjust | Adjust | Adjust | [Password expiry and inactivity for key-only cloud users](#password-aging) |
| 6.1.1.2 | Ensure systemd-journal-remote is not in use | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 6.1.2.9 | Ensure rsyslog is configured to send logs to a remote log host | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 6.2.1.2 | Ensure auditing for processes that start prior to auditd is enabled | Adjust | Adjust | Adjust | [Kernel boot parameters (audit=1, audit_backlog_limit, SELinux/AppArmor, ...)](#kernel-cmdline) |
| 6.2.1.3 | Ensure audit_backlog_limit is configured | Adjust | Adjust | Adjust | [Kernel boot parameters (audit=1, audit_backlog_limit, SELinux/AppArmor, ...)](#kernel-cmdline) |
| 6.2.2.2 | Ensure audit logs are not automatically deleted | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 6.2.2.3 | Ensure system is disabled when audit logs are full | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 6.2.2.4 | Ensure system warns when audit logs are low on space | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 6.3.1 | Ensure AIDE is installed | Adjust | Adjust | Adjust | [AIDE file integrity](#aide) |
| 6.3.2 | Ensure filesystem integrity is regularly checked | Adjust | Adjust | Adjust | [AIDE file integrity](#aide) |
| 6.3.3 | Ensure cryptographic mechanisms are used to protect the integrity of audit tools | Adjust | Adjust | Adjust | [AIDE file integrity](#aide) |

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

Recommendations: 1.1.1.3

### squashfs kernel module (snaps)

<a id="kmod-squashfs"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Uses snaps (e.g. the amazon-ssm-agent snap on Ubuntu AMIs) (`cis_uses_snaps: true`)

**Why:** Snaps are squashfs images. On Ubuntu cloud images the AWS SSM Agent (and other tools) are installed as snaps; blocking squashfs stops them from mounting.

**How:**

- Check `snap list`. If snaps are in use keep squashfs and record the exception, or replace the snaps with .deb packages first (e.g. install amazon-ssm-agent from the .deb).
- Amazon Linux, RHEL, Rocky, SUSE, Debian without snaps: apply as written.

Recommendations: 1.1.1.2

### overlay / overlayfs kernel module (containers)

<a id="kmod-overlay"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Runs containers or Kubernetes (Docker, containerd, EKS/AKS/GKE nodes) (`cis_container_host: true`)

**Why:** Docker, containerd and Kubernetes nodes (EKS, AKS, GKE) store container layers on overlayfs.

**How:**

- Container hosts: keep overlay and record the exception. Other servers: apply as written.

Recommendations: 1.1.1.1

### IP forwarding

<a id="ip-forwarding"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Runs containers or Kubernetes (Docker, containerd, EKS/AKS/GKE nodes) (`cis_container_host: true`); or Routes or NATs traffic (NAT instance, VPN gateway, firewall appliance) (`cis_routes_traffic: true`)

**Why:** Kubernetes and Docker networking, NAT instances and VPN/firewall appliances need net.ipv4.ip_forward=1 (and IPv6 forwarding for IPv6 pods).

**How:**

- Container hosts and routing appliances: keep forwarding on and record the exception; the cloud's security groups / NSGs / VPC firewall rules and network policies carry the control.
- AWS: a NAT instance also needs source/destination check disabled on the ENI. Azure: IP forwarding must be enabled on the NIC. GCP: `canIpForward` on the instance.
- Other servers: apply as written.

Recommendations: 3.3.1.1, 3.3.1.2, 3.3.1.3, 3.3.2.1, 3.3.2.2, 3.3.2.3

### Reverse path filtering

<a id="rp-filter"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Has several network interfaces or asymmetric routing (secondary ENI / NIC) (`cis_multi_nic: true`); or Runs containers or Kubernetes (Docker, containerd, EKS/AKS/GKE nodes) (`cis_container_host: true`)

**Why:** Strict mode (1) drops replies that arrive on a different interface than the route back: instances with secondary ENIs/NICs and asymmetric routes, and Kubernetes nodes (the AWS VPC CNI sets eth0 to loose mode, rp_filter=2).

**How:**

- Multi-NIC instances and Kubernetes nodes: use loose mode `net.ipv4.conf.all.rp_filter = 2` (and the per-interface values the CNI sets); record that the CIS audit expects 1.
- Single-NIC servers: apply as written.

Recommendations: 3.3.1.12, 3.3.1.13

### IPv6 router advertisements

<a id="ipv6-ra"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Uses IPv6 (dual-stack or IPv6-only subnet) (`cis_ipv6_enabled: true`)

**Why:** In cloud VPCs/VNets the IPv6 default route comes from router advertisements (CIS AL2023 notes that amazon-ec2-net-utils takes it from RAs); accept_ra=0 removes IPv6 routing.

**How:**

- IPv6 in use: keep accept_ra on the cloud interfaces (or configure static IPv6 routes) and record the exception.
- IPv4-only subnets: apply as written.

Recommendations: 3.3.2.8, 3.3.2.9

CIS's own cloud notes in these recommendations:

> **3.3.2.8:** On Amazon EC2, `amazon-ec2-net-utils` configures each interface to take its IPv6 default route from Router Advertisements, so setting `IPv6AcceptRA=no` for an interface removes its IPv6 default route unless a static route is configured.
> **3.3.2.9:** On Amazon EC2, `amazon-ec2-net-utils` configures each interface to take its IPv6 default route from Router Advertisements, so setting `IPv6AcceptRA=no` for an interface removes its IPv6 default route unless a static route is configured.

### Host firewall policy (firewalld / nftables / iptables / ufw)

<a id="host-firewall"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** A default-deny host firewall that does not allow the cloud platform endpoints and the management path cuts off SSH, the instance agents, DNS and time sync. Container runtimes and kube-proxy write their own iptables/nftables rules, which 'flush' controls remove.

**How:**

- Allow the management path before switching to default deny: SSH from the admin/bastion ranges (EC2 Instance Connect, Azure Bastion subnet, GCP IAP 35.235.240.0/20), or rely on SSM Session Manager / Azure Run Command / serial console.
- Allow outbound to the platform endpoints (see the endpoint table in cloud/README.md): instance metadata 169.254.169.254, DHCP (UDP 67/68), DNS and NTP.
- AWS: also 169.254.169.123 (time), 169.254.169.253 (DNS) and HTTPS to SSM/CloudWatch endpoints. Azure: 168.63.129.16 (WireServer: agent, DNS, health probes; TCP 80/32526, UDP/TCP 53). GCP: health-check ranges 35.191.0.0/16 and 130.211.0.0/22 inbound for load balancers.
- Container hosts: do not flush rules managed by Docker/kube-proxy/the CNI; use the security group / NSG / VPC firewall plus Kubernetes network policies, and record the exception.
- Security groups, NSGs and VPC firewall rules are the first network layer; the host firewall is defence in depth, not a replacement.

Recommendations: 4.1.3, 4.1.4, 4.1.5, 4.1.6, 4.1.7, 4.1.8, 4.1.10, 4.1.11

CIS's own cloud notes in these recommendations:

> **4.1.3:** On a cloud or Amazon EC2 instance, before enabling or reloading `firewalld` with a restrictive default zone, ensure the SSH management path is permitted in the active zone, or the session will be terminated and a headless instance may become unreachable.
> **4.1.3:** Recovery from a lockout requires the EC2 Serial Console or a change to the instance Security Group.
> **4.1.8:** On a cloud or Amazon EC2 instance, before enabling or reloading `firewalld` with a restrictive default zone, ensure the SSH management path is permitted in the active zone, or the session will be terminated and a headless instance may become unreachable.
> **4.1.8:** Recovery from a lockout requires the EC2 Serial Console or a change to the instance Security Group.

### Time synchronization server

<a id="time-sync"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Each cloud provides a local, highly available time source; CIS asks for an 'authorized' server.

**How:**

- AWS: Amazon Time Sync Service `server 169.254.169.123 prefer iburst` (IPv6 fd00:ec2::123); on instances with the PTP hardware clock add `refclock PHC /dev/ptp0 poll 0 delay 0.000010 prefer` (CIS AL2023 mentions this). Amazon Linux ships this by default.
- Azure: use the host clock through PTP: `refclock PHC /dev/ptp_hyperv poll 3 dpoll -2 offset 0` (Azure images ship it); NTP servers as a second source.
- Google Cloud: `server metadata.google.internal iburst` (169.254.169.254).
- Put the provider source in the authorized-timeserver list the CIS audit checks.

Recommendations: 2.3.2

CIS's own cloud notes in these recommendations:

> **2.3.2:** - The refclock directive specifies a hardware reference clock to be used as a time source, for example the precision time protocol (PTP) hardware clock that Amazon EC2 provides on supported instances.
> **2.3.2:** On Amazon EC2 instances that support the precision time protocol (PTP) hardware clock, the hardware clock can be added as a `refclock` source, either in `/etc/chrony.conf` or in a file with the `.conf` extension in `/etc/chrony.d/`.

### sshd settings and cloud-init

<a id="sshd-config"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** cloud-init writes sshd settings at first boot (e.g. /etc/ssh/sshd_config.d/50-cloud-init.conf with PasswordAuthentication) and sshd uses the first value it reads for a keyword, so a CIS value written later in the files is ignored.

**How:**

- Write the CIS sshd settings to a drop-in that is read first, e.g. `/etc/ssh/sshd_config.d/00-cis.conf` (the `Include` line must be at the top of sshd_config), or above the Include line; check the effective value with `sshd -T`.
- Set the matching cloud-init options so they do not fight the hardening: `ssh_pwauth: false`, `disable_root: true`.
- Keep the provider login paths working: EC2 Instance Connect and GCP OS Login add an `AuthorizedKeysCommand`; Azure and GCP agents manage `authorized_keys`.

Recommendations: 5.1.5, 5.1.6, 5.1.7, 5.1.9, 5.1.10, 5.1.12, 5.1.13, 5.1.14, 5.1.15, 5.1.16, 5.1.17, 5.1.18, 5.1.19, 5.1.20, 5.1.21, 5.1.22, 5.1.23

### sshd AllowUsers / AllowGroups

<a id="sshd-access"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** The cloud creates the login users: ec2-user / ubuntu / admin on AWS, the admin user chosen at creation on Azure, users from metadata SSH keys or OS Login on Google Cloud. A list that leaves them out locks everyone out.

**How:**

- Prefer `AllowGroups` with a group that the provisioning adds users to, and add the default user to it in the image or with cloud-init (`groups:`).
- AWS: include the AMI default user and `ssm-user` is not needed (Session Manager does not use sshd). Azure: include the deployment admin user / the Microsoft Entra login groups. Google Cloud: include `google-sudoers` members or the OS Login users.
- Test from a second session before closing the first one; keep the serial console as a recovery path.

Recommendations: 5.1.8

### SSH port forwarding

<a id="sshd-forwarding"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Is an SSH bastion/jump host or needs SSH port forwarding (ProxyJump, IDE remote) (`cis_ssh_forwarding_needed: true`)

**Why:** Bastion/jump hosts (ProxyJump uses TCP forwarding), database tunnels and IDE remote sessions need forwarding. SSM Session Manager port forwarding and GCP IAP TCP forwarding do not use sshd forwarding.

**How:**

- Bastions: allow forwarding only there (a `Match Group` block) and record the exception; elsewhere apply as written. Consider replacing bastions with SSM Session Manager, Azure Bastion or IAP.

Recommendations: 5.1.11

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

Recommendations: 5.2.6

CIS's own cloud notes in these recommendations:

> **5.2.6:** On Amazon EC2, cloud-init grants `ec2-user NOPASSWD:ALL` in `/etc/sudoers.d/90-cloud-init-users`, and `ec2-user` normally has no password (it logs in with an SSH key).
> **5.2.6:** `/etc/sudoers.d/90-cloud-init-users`, created by cloud-init, contains `ec2-user ALL=(ALL) NOPASSWD:ALL`.

### Password expiry and inactivity for key-only cloud users

<a id="password-aging"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** cloud-init and the guest agents create users with useradd, so they get PASS_MAX_DAYS and the inactivity lock from login.defs / useradd defaults. When that (unused) password ages out, PAM's account check refuses or forces a password change even for SSH-key logins (CIS AL2023 notes this for ec2-user).

**How:**

- Apply the policy to accounts that have passwords. For key-only users keep the password field locked (`!` or `*`) and clear the aging: `chage -M 99999 -I -1 <user>`; the CIS audit only checks accounts with a password hash.
- Or give these users passwords and include them in normal rotation.

Recommendations: 5.4.1.1, 5.4.1.5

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

Recommendations: 1.3.1.2, 6.2.1.2, 6.2.1.3

### auditd action when the disk is full

<a id="audit-disk-full"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** `single` or `halt` on a full audit disk makes a cloud instance unreachable or stopped (an Auto Scaling group then replaces it), and `keep_logs` fills the disk.

**How:**

- Give /var/log/audit its own volume (see separate-volumes), alarm on its free space, and ship audit logs off the instance (CloudWatch agent, Azure Monitor Agent, Google Ops Agent, or rsyslog/audisp-remote).
- Then decide per risk: keep the CIS values (accepting the outage) or use `SYSLOG`/`SUSPEND` with alerting, and record the decision.

Recommendations: 6.2.2.2, 6.2.2.3, 6.2.2.4

### Remote log host / log off-loading

<a id="remote-logging"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** On cloud the usual collector is the provider's log service, which CIS checks do not recognise.

**How:**

- Either point rsyslog / systemd-journal-upload / audisp at your central collector (as CIS checks), or use CloudWatch agent / Azure Monitor Agent / Google Ops Agent and record it as the compensating control.
- Allow the collector endpoint in the host firewall.

Recommendations: 6.1.1.2, 6.1.2.9

### AIDE file integrity

<a id="aide"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** A database built in the image does not match the instance after cloud-init and the agents change files on first boot; agent updates then raise alerts every day.

**How:**

- Initialise the database after first boot (or re-baseline it) and exclude paths the platform changes: /var/lib/cloud, /var/log, /var/lib/amazon/ssm, /var/lib/waagent, /var/lib/google, /etc/sudoers.d/90-cloud-init-users.
- Run the check off-peak: on burstable instances (t3, B-series, e2) a full scan uses CPU credits. Send the report to your log service.

Recommendations: 6.3.1, 6.3.2, 6.3.3

### NFS client and rpcbind

<a id="nfs-client"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Mounts NFS shares (Amazon EFS, Azure Files NFS, Azure NetApp Files, Filestore) (`cis_uses_nfs: true`)

**Why:** Amazon EFS (amazon-efs-utils), Azure Files NFS / Azure NetApp Files and Filestore mounts need the NFS client package; NFSv3 mounts (some Filestore and NetApp volumes) also need rpcbind for locking.

**How:**

- NFS clients: keep nfs-utils / nfs-common and mask only `nfs-server`; keep rpcbind only for NFSv3 mounts. Other servers: apply as written.

Recommendations: 2.1.10

### Unconfined services (SELinux)

<a id="mac-unconfined"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud agents (amazon-ssm-agent, waagent, google-guest-agent) run unconfined on most images.

**How:**

- Review and record them as accepted, or confine them (AWS publishes an SELinux policy for the SSM agent, see CIS AL2023).

Recommendations: 1.3.1.6

CIS's own cloud notes in these recommendations:

> **1.3.1.6:** AWS publishes one at https://github.com/aws/amazon-ssm-agent-selinux; review the limitations documented in its README before deploying it.

### Account lockout that includes root

<a id="faillock-root"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** On a cloud VM the serial console root login is the last recovery path; locking root after failed attempts can block it.

**How:**

- Set `root_unlock_time` (e.g. 60 s) and keep the root password in the secret store.

Recommendations: 5.3.3.1.3

### Hardware that cloud VMs do not have

<a id="no-hardware"></a>AWS: **N/A** · Azure: **N/A** · Google Cloud: **N/A**

**Why:** Cloud VMs have no Wi-Fi, Bluetooth or USB devices and server images have no desktop.

**How:**

- Harmless to apply; the audit passes because the component is absent.

Recommendations: 1.1.1.4, 1.8.1, 1.8.2, 1.8.3, 1.8.4, 1.8.5, 2.1.18, 2.1.19, 3.1.2

## Other cloud notes in this benchmark

These recommendations apply as written; their CIS text mentions a cloud platform:

> **1.2.1.3:** Ensure every unattended `dnf` command that refreshes metadata passes `-y`, so the repository signing-key import is accepted rather than declined; audit your automation (CI, image/container builds, cloud-init, cron) accordingly.

> **1.2.1.4:** For further information about Amazon Linux 2023 repositories and updates see: https://docs.aws.amazon.com/linux/al2023/ug/managing-repos-os-updates.html

> **1.3.1.5:** See the Remediation Procedure for the steps; AWS's transition guidance is linked in the References.

> **5.3.3.4.3:** On Amazon EC2, `ec2-user` normally has no password (it logs in with an SSH key); expiring it forces a password change at its next login, so set a password for it first or exclude it.

> **6.1.2.4:** On Amazon Linux 2023 the `cloud-init` package ships `/etc/rsyslog.d/21-cloudinit.conf` (mode 0644) even when rsyslog is not installed, so step 2 can return that file on a system without rsyslog.
> **6.1.2.4:** `/etc/rsyslog.conf` is mode 0644, owner root, group root (`rsyslog` package). `/etc/rsyslog.d/21-cloudinit.conf` is mode 0644, owner root, group root (`cloud-init` package, present without rsyslog).

> **6.1.2.5:** On Amazon Linux 2023, `/etc/rsyslog.d/` is also owned by the `cloud-init` package and is present even when rsyslog is not installed.
> **6.1.2.5:** `/etc/rsyslog.d/` is mode 0755, owner root, group root (owned by the `rsyslog` and `cloud-init` packages).

> **6.1.2.8:** The `cloud-init` drop-in `/etc/rsyslog.d/21-cloudinit.conf` routes its messages to `/var/log/cloud-init.log`.

> **6.1.3.1:** Cloud or agent logs: `cloud-init.log*`, `localmessages*`, `waagent.log*` `root` or `syslog` `root` or `adm` `0644`
> **6.1.3.1:** - Cloud or agent logs (`cloud-init.log*`, `localmessages*`, `waagent.log*`): mode `0644` or more restrictive.
> **6.1.3.1:** On a default Amazon Linux 2023 system, `/var/log/README` (the systemd documentation link) and the sysstat files `/var/log/sa/saDD` are mode 0644, owner root, group root (`/etc/sysconfig/sysstat` sets `UMASK=0022`); the dnf and hawkey logs are 0644 root:root; `wtmp` and `lastlog` are 0664 and `btmp` is 0660, group `utmp`; `cloud-init.log` and `cloud-init-output.log` are 0640 root:adm; journal files are 0640 root:systemd-journal; the chrony logs under `/var/log/chrony/` are 0644 chrony:chrony (`chronyd` runs with umask `0022`).

> **6.2.4.4:** On Amazon Linux 2023, cloud-init adds the default user `ec2-user` to `adm`, so use `log_group = adm` only where every member of `adm` may read the audit logs.

## Recommendations that apply as written (245)

No cloud-specific handling is needed for these on AWS, Azure or Google Cloud.

<details><summary>Show the list</summary>

| ID | Title |
|---|---|
| 1.1.1.5 | Ensure unused filesystems kernel modules are not available |
| 1.2.1.1 | Ensure GPG keys are configured |
| 1.2.1.2 | Ensure gpgcheck is configured |
| 1.2.1.3 | Ensure repo_gpgcheck is configured |
| 1.2.1.4 | Ensure package manager repositories are configured |
| 1.2.1.5 | Ensure weak dependencies are configured |
| 1.2.2.1 | Ensure updates, patches, and additional security software are installed |
| 1.3.1.1 | Ensure SELinux is installed |
| 1.3.1.3 | Ensure SELinux policy is configured |
| 1.3.1.4 | Ensure the SELinux mode is not disabled |
| 1.3.1.5 | Ensure the SELinux mode is enforcing |
| 1.3.1.7 | Ensure the MCS Translation Service (mcstrans) is not installed |
| 1.3.1.8 | Ensure SETroubleshoot is not installed |
| 1.4.2 | Ensure access to bootloader config is configured |
| 1.4.3 | Ensure authentication is required when booting into rescue mode |
| 1.4.5 | Ensure systemd ability to spawn an interactive boot process is disabled |
| 1.5.1 | Ensure fs.protected_hardlinks is configured |
| 1.5.2 | Ensure fs.protected_symlinks is configured |
| 1.5.3 | Ensure fs.suid_dumpable is configured |
| 1.5.4 | Ensure kernel.dmesg_restrict is configured |
| 1.5.5 | Ensure kernel.kptr_restrict is configured |
| 1.5.6 | Ensure kernel.randomize_va_space is configured |
| 1.5.7 | Ensure kernel.yama.ptrace_scope is configured |
| 1.5.8 | Ensure core file size is configured |
| 1.5.9 | Ensure systemd-coredump ProcessSizeMax is configured |
| 1.5.10 | Ensure systemd-coredump Storage is configured |
| 1.6.1 | Ensure system wide crypto policy is not legacy |
| 1.6.2 | Ensure system wide crypto policy disables sha1 hash and signature support |
| 1.6.3 | Ensure system wide crypto policy macs are configured |
| 1.6.4 | Ensure system wide crypto policy disables cbc for ssh |
| 1.6.5 | Ensure system wide crypto policy disables chacha20- poly1305 for ssh |
| 1.6.6 | Ensure system wide crypto policy disables EtM for ssh |
| 1.6.7 | Ensure system wide crypto policy enables post-quantum algorithms |
| 1.7.1 | Ensure /etc/motd is configured |
| 1.7.2 | Ensure /etc/issue is configured |
| 1.7.3 | Ensure /etc/issue.net is configured |
| 1.7.4 | Ensure access to /etc/motd is configured |
| 1.7.5 | Ensure access to /etc/issue is configured |
| 1.7.6 | Ensure access to /etc/issue.net is configured |
| 1.8.6 | Ensure XDMCP is not enabled |
| 1.8.7 | Ensure Wayland is configured |
| 2.1.1 | Ensure autofs services are not in use |
| 2.1.2 | Ensure avahi daemon services are not in use |
| 2.1.3 | Ensure dns server services are not in use |
| 2.1.4 | Ensure dnsmasq services are not in use |
| 2.1.5 | Ensure samba file server services are not in use |
| 2.1.6 | Ensure ftp server services are not in use |
| 2.1.7 | Ensure message access server services are not in use |
| 2.1.8 | Ensure network file system services are not in use |
| 2.1.9 | Ensure print server services are not in use |
| 2.1.11 | Ensure rsync services are not in use |
| 2.1.12 | Ensure snmp services are not in use |
| 2.1.13 | Ensure telnet server services are not in use |
| 2.1.14 | Ensure tftp server services are not in use |
| 2.1.15 | Ensure web proxy server services are not in use |
| 2.1.16 | Ensure web server services are not in use |
| 2.1.17 | Ensure mail transfer agents are configured for local-only mode |
| 2.1.20 | Ensure Xwayland is not in use |
| 2.1.21 | Ensure only approved services are listening on a network interface |
| 2.2.1 | Ensure ftp client is not installed |
| 2.2.2 | Ensure ldap client is not installed |
| 2.2.3 | Ensure telnet client is not installed |
| 2.2.4 | Ensure tftp client is not installed |
| 2.3.1 | Ensure time synchronization is in use |
| 2.3.3 | Ensure chrony is not run as the root user |
| 2.4.1.1 | Ensure cron daemon is enabled and active |
| 2.4.1.2 | Ensure access to /etc/crontab is configured |
| 2.4.1.3 | Ensure access to /etc/cron.hourly is configured |
| 2.4.1.4 | Ensure access to /etc/cron.daily is configured |
| 2.4.1.5 | Ensure access to /etc/cron.weekly is configured |
| 2.4.1.6 | Ensure access to /etc/cron.monthly is configured |
| 2.4.1.7 | Ensure access to /etc/cron.yearly is configured |
| 2.4.1.8 | Ensure access to /etc/cron.d is configured |
| 2.4.1.9 | Ensure access to crontab is configured |
| 2.4.2.1 | Ensure access to at is configured |
| 3.1.1 | Ensure IPv6 status is identified |
| 3.2.1 | Ensure rds kernel module is not available |
| 3.2.2 | Ensure sctp kernel module is not available |
| 3.2.3 | Ensure can kernel module is not available |
| 3.3.1.4 | Ensure net.ipv4.conf.all.send_redirects is configured |
| 3.3.1.5 | Ensure net.ipv4.conf.default.send_redirects is configured |
| 3.3.1.6 | Ensure net.ipv4.icmp_ignore_bogus_error_responses is configured |
| 3.3.1.7 | Ensure net.ipv4.icmp_echo_ignore_broadcasts is configured |
| 3.3.1.8 | Ensure net.ipv4.conf.all.accept_redirects is configured |
| 3.3.1.9 | Ensure net.ipv4.conf.default.accept_redirects is configured |
| 3.3.1.10 | Ensure net.ipv4.conf.all.secure_redirects is configured |
| 3.3.1.11 | Ensure net.ipv4.conf.default.secure_redirects is configured |
| 3.3.1.14 | Ensure net.ipv4.conf.all.accept_source_route is configured |
| 3.3.1.15 | Ensure net.ipv4.conf.default.accept_source_route is configured |
| 3.3.1.16 | Ensure net.ipv4.conf.all.log_martians is configured |
| 3.3.1.17 | Ensure net.ipv4.conf.default.log_martians is configured |
| 3.3.1.18 | Ensure net.ipv4.tcp_syncookies is configured |
| 3.3.1.19 | Ensure net.ipv4.conf.all.route_localnet is configured |
| 3.3.1.20 | Ensure net.ipv4.conf.default.route_localnet is configured |
| 3.3.2.4 | Ensure net.ipv6.conf.all.accept_redirects is configured |
| 3.3.2.5 | Ensure net.ipv6.conf.default.accept_redirects is configured |
| 3.3.2.6 | Ensure net.ipv6.conf.all.accept_source_route is configured |
| 3.3.2.7 | Ensure net.ipv6.conf.default.accept_source_route is configured |
| 4.1.1 | Ensure firewalld is installed |
| 4.1.2 | Ensure firewalld backend is configured |
| 4.1.9 | Ensure conflicting firewall utilities are not in use with firewalld |
| 5.1.1 | Ensure access to /etc/ssh/sshd_config is configured |
| 5.1.2 | Ensure access to /etc/ssh/sshd_config.d/ directory is configured |
| 5.2.1 | Ensure sudo is installed |
| 5.2.2 | Ensure access on sudoers configuration files is configured |
| 5.2.3 | Ensure access on the /etc/sudoers.d directory is configured |
| 5.2.4 | Ensure sudo commands use pty |
| 5.2.5 | Ensure sudo log file exists |
| 5.2.7 | Ensure re-authentication for privilege escalation is not disabled globally |
| 5.2.8 | Ensure sudo pwfeedback is configured |
| 5.2.9 | Ensure sudo visiblepw is configured |
| 5.2.10 | Ensure sudo timestamp_timeout is configured |
| 5.2.11 | Ensure sudo timestamp_type is configured |
| 5.2.12 | Ensure access to the su command is restricted |
| 5.3.1.1 | Ensure latest version of pam is installed |
| 5.3.1.2 | Ensure latest version of authselect is installed |
| 5.3.1.3 | Ensure latest version of libpwquality is installed |
| 5.3.2.1 | Ensure PAM is managed by an active authselect profile |
| 5.3.2.2 | Ensure pam_faillock module is enabled |
| 5.3.2.3 | Ensure pam_pwquality module is enabled |
| 5.3.2.4 | Ensure pam_pwhistory module is enabled |
| 5.3.2.5 | Ensure pam_unix module is enabled |
| 5.3.3.1.1 | Ensure password failed attempts lockout is configured |
| 5.3.3.1.2 | Ensure password unlock time is configured |
| 5.3.3.2.1 | Ensure password number of changed characters is configured |
| 5.3.3.2.2 | Ensure password length is configured |
| 5.3.3.2.3 | Ensure password complexity is configured |
| 5.3.3.2.4 | Ensure password same consecutive characters is configured |
| 5.3.3.2.5 | Ensure password maximum sequential characters is configured |
| 5.3.3.2.6 | Ensure password dictionary check is enabled |
| 5.3.3.2.7 | Ensure password quality is enforced for the root user |
| 5.3.3.3.1 | Ensure password history remember is configured |
| 5.3.3.3.2 | Ensure password history is enforced for the root user |
| 5.3.3.3.3 | Ensure pam_pwhistory includes use_authtok |
| 5.3.3.4.1 | Ensure pam_unix does not include nullok |
| 5.3.3.4.2 | Ensure pam_unix does not include remember |
| 5.3.3.4.3 | Ensure pam_unix includes a strong password hashing algorithm |
| 5.3.3.4.4 | Ensure pam_unix includes use_authtok |
| 5.4.1.2 | Ensure minimum password days is configured |
| 5.4.1.3 | Ensure password expiration warning days is configured |
| 5.4.1.4 | Ensure strong password hashing algorithm is configured |
| 5.4.1.6 | Ensure all users last password change date is in the past |
| 5.4.2.1 | Ensure root is the only UID 0 account |
| 5.4.2.2 | Ensure root is the only GID 0 account |
| 5.4.2.3 | Ensure group root is the only GID 0 group |
| 5.4.2.4 | Ensure root account access is controlled |
| 5.4.2.5 | Ensure root path integrity |
| 5.4.2.6 | Ensure root user umask is configured |
| 5.4.2.7 | Ensure system accounts do not have a valid login shell |
| 5.4.2.8 | Ensure accounts without a valid login shell are locked |
| 5.4.3.1 | Ensure nologin is not listed in /etc/shells |
| 5.4.3.2 | Ensure default user shell timeout is configured |
| 5.4.3.3 | Ensure default user umask is configured in /etc/login.defs |
| 5.4.3.4 | Ensure default user umask is configured |
| 6.1.1.1 | Ensure journald service is active |
| 6.1.1.3 | Ensure journald is configured to send logs to rsyslog |
| 6.1.1.4 | Ensure journald log file rotation is configured |
| 6.1.1.5 | Ensure journald log file access is configured |
| 6.1.2.1 | Ensure rsyslog is installed |
| 6.1.2.2 | Ensure rsyslog service is enabled and active |
| 6.1.2.3 | Ensure rsyslog log file creation mode is configured |
| 6.1.2.4 | Ensure access to rsyslog configuration files is configured |
| 6.1.2.5 | Ensure access to the /etc/rsyslog.d directory is configured |
| 6.1.2.6 | Ensure access to the rsyslog work directory is configured |
| 6.1.2.7 | Ensure rsyslog is not configured as a log server |
| 6.1.2.8 | Ensure rsyslog logging rules are configured |
| 6.1.2.10 | Ensure a rsyslog TLS network stream driver is installed |
| 6.1.2.11 | Ensure rsyslog network forwarding uses TLS |
| 6.1.2.12 | Ensure rsyslog TLS CA certificate is configured |
| 6.1.2.13 | Ensure rsyslog TLS client certificate is configured |
| 6.1.2.14 | Ensure logrotate is configured |
| 6.1.3.1 | Ensure access to all logfiles has been configured |
| 6.2.1.1 | Ensure auditd packages are installed |
| 6.2.1.4 | Ensure auditd service is enabled and active |
| 6.2.2.1 | Ensure audit log storage size is configured |
| 6.2.3.1 | Ensure modification of the /etc/sudoers file is collected |
| 6.2.3.2 | Ensure actions as another user are always logged |
| 6.2.3.3 | Ensure events that modify the sudo log file are collected |
| 6.2.3.4 | Ensure events that modify date and time information are collected |
| 6.2.3.5 | Ensure events that modify sethostname and setdomainname are collected |
| 6.2.3.6 | Ensure events that modify /etc/issue and /etc/issue.net are collected |
| 6.2.3.7 | Ensure events that modify /etc/hosts and /etc/hostname are collected |
| 6.2.3.8 | Ensure events that modify /etc/sysconfig/network and /etc/NetworkManager/system-connections/ are collected |
| 6.2.3.9 | Ensure events that modify the /etc/systemd/network directory are collected |
| 6.2.3.10 | Ensure use of privileged commands are collected |
| 6.2.3.11 | Ensure unsuccessful file access attempts are collected |
| 6.2.3.12 | Ensure events that modify /etc/group information are collected |
| 6.2.3.13 | Ensure events that modify /etc/passwd information are collected |
| 6.2.3.14 | Ensure events that modify /etc/shadow and /etc/gshadow are collected |
| 6.2.3.15 | Ensure events that modify /etc/security/opasswd are collected |
| 6.2.3.16 | Ensure events that modify /etc/nsswitch.conf file are collected |
| 6.2.3.17 | Ensure events that modify /etc/pam.conf and /etc/pam.d/ information are collected |
| 6.2.3.18 | Ensure discretionary access control permission modification events chmod,fchmod,fchmodat are collected |
| 6.2.3.19 | Ensure discretionary access control permission modification events chown,fchown,lchown,fchownat are collected |
| 6.2.3.20 | Ensure discretionary access control permission modification events setxattr,lsetxattr,fsetxattr,removexattr,lremovexattr,fremovexattr collected |
| 6.2.3.21 | Ensure successful file system mounts are collected |
| 6.2.3.22 | Ensure session initiation information is collected |
| 6.2.3.23 | Ensure login and logout events are collected |
| 6.2.3.24 | Ensure unlink file deletion events by users are collected |
| 6.2.3.25 | Ensure rename file deletion events by users are collected |
| 6.2.3.26 | Ensure events that modify the system's Mandatory Access Controls are collected |
| 6.2.3.27 | Ensure successful and unsuccessful attempts to use the chcon command are collected |
| 6.2.3.28 | Ensure successful and unsuccessful attempts to use the setfacl command are collected |
| 6.2.3.29 | Ensure successful and unsuccessful attempts to use the chacl command are collected |
| 6.2.3.30 | Ensure successful and unsuccessful attempts to use the usermod command are collected |
| 6.2.3.31 | Ensure kernel module loading unloading and modification is collected |
| 6.2.3.32 | Ensure kernel "init_module" and "finit_module" loading unloading and modification is collected |
| 6.2.3.33 | Ensure kernel "delete_module" loading unloading and modification is collected |
| 6.2.3.34 | Ensure the audit task list is configured |
| 6.2.3.35 | Ensure the audit configuration is loaded regardless of errors |
| 6.2.3.36 | Ensure the audit configuration is immutable |
| 6.2.3.37 | Ensure the running and on disk configuration is the same |
| 6.2.4.1 | Ensure the audit log file directory mode is configured |
| 6.2.4.2 | Ensure audit log files mode is configured |
| 6.2.4.3 | Ensure audit log files owner is configured |
| 6.2.4.4 | Ensure audit log files group owner is configured |
| 6.2.4.5 | Ensure audit configuration files mode is configured |
| 6.2.4.6 | Ensure audit configuration files owner is configured |
| 6.2.4.7 | Ensure audit configuration files group owner is configured |
| 6.2.4.8 | Ensure audit tools mode is configured |
| 6.2.4.9 | Ensure audit tools owner is configured |
| 6.2.4.10 | Ensure audit tools group owner is configured |
| 6.3.4 | Ensure report_url is configured |
| 7.1.1 | Ensure access to /etc/passwd is configured |
| 7.1.2 | Ensure access to /etc/passwd- is configured |
| 7.1.3 | Ensure access to /etc/group is configured |
| 7.1.4 | Ensure access to /etc/group- is configured |
| 7.1.5 | Ensure access to /etc/shadow is configured |
| 7.1.6 | Ensure access to /etc/shadow- is configured |
| 7.1.7 | Ensure access to /etc/gshadow is configured |
| 7.1.8 | Ensure access to /etc/gshadow- is configured |
| 7.1.9 | Ensure access to /etc/shells is configured |
| 7.1.10 | Ensure access to /etc/security/opasswd is configured |
| 7.1.11 | Ensure world writable files and directories are secured |
| 7.1.12 | Ensure no files or directories without an owner and a group exist |
| 7.1.13 | Ensure SUID and SGID files are reviewed |
| 7.2.1 | Ensure accounts in /etc/passwd use shadowed passwords |
| 7.2.2 | Ensure /etc/shadow password fields are not empty |
| 7.2.3 | Ensure all groups in /etc/passwd exist in /etc/group |
| 7.2.4 | Ensure no duplicate UIDs exist |
| 7.2.5 | Ensure no duplicate GIDs exist |
| 7.2.6 | Ensure no duplicate user names exist |
| 7.2.7 | Ensure no duplicate group names exist |
| 7.2.8 | Ensure local interactive user home directories are configured |
| 7.2.9 | Ensure local interactive user dot files access is configured |

</details>
