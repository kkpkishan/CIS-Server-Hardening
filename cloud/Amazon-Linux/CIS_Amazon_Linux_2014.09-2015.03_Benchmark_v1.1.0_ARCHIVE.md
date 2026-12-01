# Cloud deployment notes: CIS Amazon Linux 2014.09-2015.03 v1.1.0

How to apply this benchmark on **AWS, Azure and Google Cloud** VMs: which recommendations apply as written, which need cloud-specific settings, and which conflict with a cloud feature. Read [the cloud guide](../README.md) first for the statuses, the hardening workflow and the platform reference.

Source: [`extracted/Amazon-Linux/CIS_Amazon_Linux_2014.09-2015.03_Benchmark_v1.1.0_ARCHIVE`](../../extracted/Amazon-Linux/CIS_Amazon_Linux_2014.09-2015.03_Benchmark_v1.1.0_ARCHIVE/README.md) · 202 recommendations · machine-readable: [`CIS_Amazon_Linux_2014.09-2015.03_Benchmark_v1.1.0_ARCHIVE.json`](CIS_Amazon_Linux_2014.09-2015.03_Benchmark_v1.1.0_ARCHIVE.json)

| Status | AWS | Azure | Google Cloud |
|---|---|---|---|
| **Skip**: do not apply on this cloud | 0 | 1 | 0 |
| **Conditional**: apply unless the workload condition is true | 5 | 5 | 5 |
| **Image/launch**: do at image build / instance launch | 5 | 5 | 5 |
| **Adjust**: apply with cloud-specific settings | 32 | 32 | 32 |
| **N/A**: the hardware/component does not exist on cloud VMs; harmless to apply | 4 | 4 | 4 |
| **Apply**: apply as written | 156 | 155 | 156 |

## Workload conditions

`Conditional` recommendations depend on what the server does. Set these variables per host group in the Ansible inventory:

| Condition | Ansible variable |
|---|---|
| Runs containers or Kubernetes (Docker, containerd, EKS/AKS/GKE nodes) | `cis_container_host: true` |
| Uses IPv6 (dual-stack or IPv6-only subnet) | `cis_ipv6_enabled: true` |
| Routes or NATs traffic (NAT instance, VPN gateway, firewall appliance) | `cis_routes_traffic: true` |
| Mounts NFS shares (Amazon EFS, Azure Files NFS, Azure NetApp Files, Filestore) | `cis_uses_nfs: true` |
| Uses snaps (e.g. the amazon-ssm-agent snap on Ubuntu AMIs) | `cis_uses_snaps: true` |

## Recommendations that need attention on cloud

| ID | Title | AWS | Azure | GCP | Rule |
|---|---|---|---|---|---|
| 1.1.1 | Create Separate Partition for /tmp | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 1.1.2 | Set nodev option for /tmp Partition | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 1.1.3 | Set nosuid option for /tmp Partition | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 1.1.4 | Set noexec option for /tmp Partition | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 1.1.5 | Create Separate Partition for /var | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.7 | Create Separate Partition for /var/log | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.8 | Create Separate Partition for /var/log/audit | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.9 | Create Separate Partition for /home | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.10 | Add nodev Option to /home | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 1.1.11 | Add nodev Option to Removable Media Partitions | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.1.12 | Add noexec Option to Removable Media Partitions | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.1.13 | Add nosuid Option to Removable Media Partitions | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 1.1.14 | Add nodev Option to /dev/shm Partition | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 1.1.15 | Add nosuid Option to /dev/shm Partition | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 1.1.16 | Add noexec Option to /dev/shm Partition | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 1.1.23 | Disable Mounting of squashfs Filesystems | Conditional | Conditional | Conditional | [squashfs kernel module (snaps)](#kmod-squashfs) |
| 1.1.24 | Disable Mounting of udf Filesystems | Apply | Skip | Apply | [udf kernel module (Azure provisioning)](#kmod-udf) |
| 1.3.1 | Install AIDE | Adjust | Adjust | Adjust | [AIDE file integrity](#aide) |
| 1.3.2 | Implement Periodic Execution of File Integrity | Adjust | Adjust | Adjust | [AIDE file integrity](#aide) |
| 1.4.1 | Enable SELinux in /etc/grub.conf | Adjust | Adjust | Adjust | [Kernel boot parameters (audit=1, audit_backlog_limit, SELinux/AppArmor, ...)](#kernel-cmdline) |
| 1.4.6 | Check for Unconfined Daemons | Adjust | Adjust | Adjust | [Unconfined services (SELinux)](#mac-unconfined) |
| 1.5.3 | Set Boot Loader Password | Adjust | Adjust | Adjust | [Root password, single-user mode and bootloader password](#root-recovery) |
| 3.2 | Remove the X Window System | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 3.6 | Configure Network Time Protocol (NTP) | Adjust | Adjust | Adjust | [Time synchronization server](#time-sync) |
| 3.8 | Disable NFS and RPC | Conditional | Conditional | Conditional | [NFS client and rpcbind](#nfs-client) |
| 4.1.1 | Disable IP Forwarding | Conditional | Conditional | Conditional | [IP forwarding](#ip-forwarding) |
| 4.3.1.1 | Disable IPv6 Router Advertisements | Conditional | Conditional | Conditional | [IPv6 router advertisements](#ipv6-ra) |
| 4.3.2 | Disable IPv6 | Conditional | Conditional | Conditional | [Disable IPv6](#ipv6-disable) |
| 4.4.2 | Create /etc/hosts.allow | Adjust | Adjust | Adjust | [TCP wrappers (/etc/hosts.allow, /etc/hosts.deny)](#tcp-wrappers) |
| 4.4.4 | Create /etc/hosts.deny | Adjust | Adjust | Adjust | [TCP wrappers (/etc/hosts.allow, /etc/hosts.deny)](#tcp-wrappers) |
| 4.6 | Enable iptables | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 5.1.5 | Configure rsyslog to Send Logs to a Remote Log Host | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 5.1.6 | Accept Remote rsyslog Messages Only on Designated Log Hosts | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 5.2.1.2 | Disable System on Audit Log Full | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 5.2.1.3 | Keep All Auditing Information | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 5.2.3 | Enable Auditing for Processes That Start Prior to auditd | Adjust | Adjust | Adjust | [Kernel boot parameters (audit=1, audit_backlog_limit, SELinux/AppArmor, ...)](#kernel-cmdline) |
| 6.2.1 | Set SSH Protocol to 2 | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 6.2.4 | Disable SSH X11 Forwarding | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 6.2.5 | Set SSH MaxAuthTries to 4 or Less | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 6.2.6 | Set SSH IgnoreRhosts to Yes | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 6.2.7 | Set SSH HostbasedAuthentication to No | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 6.2.8 | Disable SSH Root Login | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 6.2.9 | Set SSH PermitEmptyPasswords to No | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 6.2.13 | Limit Access via SSH | Adjust | Adjust | Adjust | [sshd AllowUsers / AllowGroups](#sshd-access) |
| 6.2.14 | Set SSH Banner | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 7.1.1 | Set Password Expiration Days | Adjust | Adjust | Adjust | [Password expiry and inactivity for key-only cloud users](#password-aging) |
| 7.5 | Lock Inactive User Accounts | Adjust | Adjust | Adjust | [Password expiry and inactivity for key-only cloud users](#password-aging) |

## What to do, by rule

### /tmp and /dev/shm mounts and their options

<a id="tmp-shm-mount"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud images have a single root volume, so /tmp is usually a directory on `/`, not a partition. /dev/shm is always a tmpfs mount.

**How:**

- Mount /tmp as tmpfs with systemd: `systemctl enable tmp.mount` (copy it from /usr/share/systemd/tmp.mount on Debian/Ubuntu) and a drop-in `/etc/systemd/system/tmp.mount.d/options.conf` with `[Mount]` `Options=mode=1777,strictatime,nosuid,nodev,noexec,size=1G`. Check first with `findmnt /tmp`: some cloud images already mount /tmp as tmpfs and only need the options.
- tmpfs uses RAM: size it for small instances (t3.micro, B1s, e2-micro). For a large /tmp attach a data disk (EBS / Managed Disk / Persistent Disk) and mount it with `nofail`.
- /dev/shm: add `tmpfs /dev/shm tmpfs defaults,rw,nosuid,nodev,noexec,relatime 0 0` to /etc/fstab and `mount -o remount /dev/shm`.
- `noexec` on /tmp breaks installers and agents that run files from /tmp (the AWS CLI v2 installer, some vendor agents and package scriptlets): test them, and point them at another TMPDIR if needed. cloud-init user-data scripts run from /var/lib/cloud and are not affected.

Recommendations: 1.1.1, 1.1.2, 1.1.3, 1.1.4, 1.1.14, 1.1.15, 1.1.16

### Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options

<a id="separate-volumes"></a>AWS: **Image/launch** · Azure: **Image/launch** · Google Cloud: **Image/launch**

**Why:** A running cloud instance has one root volume; the partitions cannot be created in place.

**How:**

- Build the golden image with an LVM layout (Packer, EC2 Image Builder, Azure Image Builder, a GCP image pipeline): one volume group on the root disk with logical volumes for /var, /var/tmp, /var/log, /var/log/audit and /home, mounted with the CIS options (`nodev,nosuid,noexec` as each control says).
- Or attach data disks at launch and let cloud-init (`disk_setup`, `fs_setup`, `mounts`) create and mount them. Use UUID or LABEL in /etc/fstab (NVMe device names change on Nitro instances) and `nofail,x-systemd.device-timeout=10` so the instance still boots if a volume is missing.
- Azure: never use the temporary resource disk (/mnt, /dev/sdb1) for these paths, it is wiped on redeploy. GCP: use /dev/disk/by-id/google-<disk-name>.
- Size /var/log/audit for your retention and alarm on disk use (CloudWatch, Azure Monitor, Cloud Monitoring).

Recommendations: 1.1.5, 1.1.7, 1.1.8, 1.1.9, 1.1.10

### udf kernel module (Azure provisioning)

<a id="kmod-udf"></a>AWS: **Apply** · Azure: **Skip** · Google Cloud: **Apply**

**Why:** Azure delivers its provisioning data on a UDF-formatted virtual DVD; the CIS impact note itself says udf should not be disabled on Microsoft Azure.

**How:**

- Azure: do not install `install udf /bin/false` / `blacklist udf`; record the exception. Applying it to a VM that is later captured as an image breaks provisioning of every VM created from that image.
- AWS and Google Cloud: apply as written.

Recommendations: 1.1.24

### squashfs kernel module (snaps)

<a id="kmod-squashfs"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Uses snaps (e.g. the amazon-ssm-agent snap on Ubuntu AMIs) (`cis_uses_snaps: true`)

**Why:** Snaps are squashfs images. On Ubuntu cloud images the AWS SSM Agent (and other tools) are installed as snaps; blocking squashfs stops them from mounting.

**How:**

- Check `snap list`. If snaps are in use keep squashfs and record the exception, or replace the snaps with .deb packages first (e.g. install amazon-ssm-agent from the .deb).
- Amazon Linux, RHEL, Rocky, SUSE, Debian without snaps: apply as written.

Recommendations: 1.1.23

### IP forwarding

<a id="ip-forwarding"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Runs containers or Kubernetes (Docker, containerd, EKS/AKS/GKE nodes) (`cis_container_host: true`); or Routes or NATs traffic (NAT instance, VPN gateway, firewall appliance) (`cis_routes_traffic: true`)

**Why:** Kubernetes and Docker networking, NAT instances and VPN/firewall appliances need net.ipv4.ip_forward=1 (and IPv6 forwarding for IPv6 pods).

**How:**

- Container hosts and routing appliances: keep forwarding on and record the exception; the cloud's security groups / NSGs / VPC firewall rules and network policies carry the control.
- AWS: a NAT instance also needs source/destination check disabled on the ENI. Azure: IP forwarding must be enabled on the NIC. GCP: `canIpForward` on the instance.
- Other servers: apply as written.

Recommendations: 4.1.1

### IPv6 router advertisements

<a id="ipv6-ra"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Uses IPv6 (dual-stack or IPv6-only subnet) (`cis_ipv6_enabled: true`)

**Why:** In cloud VPCs/VNets the IPv6 default route comes from router advertisements (CIS AL2023 notes that amazon-ec2-net-utils takes it from RAs); accept_ra=0 removes IPv6 routing.

**How:**

- IPv6 in use: keep accept_ra on the cloud interfaces (or configure static IPv6 routes) and record the exception.
- IPv4-only subnets: apply as written.

Recommendations: 4.3.1.1

### Disable IPv6

<a id="ipv6-disable"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Uses IPv6 (dual-stack or IPv6-only subnet) (`cis_ipv6_enabled: true`)

**Why:** IPv6-only and dual-stack subnets, the EC2 IPv6 metadata endpoint (fd00:ec2::254) and IPv6 Kubernetes clusters need IPv6.

**How:**

- Disable IPv6 only on IPv4-only workloads; prefer the newer CIS approach (identify IPv6 status and harden it rather than disable it).

Recommendations: 4.3.2

### Host firewall policy (firewalld / nftables / iptables / ufw)

<a id="host-firewall"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** A default-deny host firewall that does not allow the cloud platform endpoints and the management path cuts off SSH, the instance agents, DNS and time sync. Container runtimes and kube-proxy write their own iptables/nftables rules, which 'flush' controls remove.

**How:**

- Allow the management path before switching to default deny: SSH from the admin/bastion ranges (EC2 Instance Connect, Azure Bastion subnet, GCP IAP 35.235.240.0/20), or rely on SSM Session Manager / Azure Run Command / serial console.
- Allow outbound to the platform endpoints (see the endpoint table in cloud/README.md): instance metadata 169.254.169.254, DHCP (UDP 67/68), DNS and NTP.
- AWS: also 169.254.169.123 (time), 169.254.169.253 (DNS) and HTTPS to SSM/CloudWatch endpoints. Azure: 168.63.129.16 (WireServer: agent, DNS, health probes; TCP 80/32526, UDP/TCP 53). GCP: health-check ranges 35.191.0.0/16 and 130.211.0.0/22 inbound for load balancers.
- Container hosts: do not flush rules managed by Docker/kube-proxy/the CNI; use the security group / NSG / VPC firewall plus Kubernetes network policies, and record the exception.
- Security groups, NSGs and VPC firewall rules are the first network layer; the host firewall is defence in depth, not a replacement.

Recommendations: 4.6

### Time synchronization server

<a id="time-sync"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Each cloud provides a local, highly available time source; CIS asks for an 'authorized' server.

**How:**

- AWS: Amazon Time Sync Service `server 169.254.169.123 prefer iburst` (IPv6 fd00:ec2::123); on instances with the PTP hardware clock add `refclock PHC /dev/ptp0 poll 0 delay 0.000010 prefer` (CIS AL2023 mentions this). Amazon Linux ships this by default.
- Azure: use the host clock through PTP: `refclock PHC /dev/ptp_hyperv poll 3 dpoll -2 offset 0` (Azure images ship it); NTP servers as a second source.
- Google Cloud: `server metadata.google.internal iburst` (169.254.169.254).
- Put the provider source in the authorized-timeserver list the CIS audit checks.

Recommendations: 3.6

### sshd settings and cloud-init

<a id="sshd-config"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** cloud-init writes sshd settings at first boot (e.g. /etc/ssh/sshd_config.d/50-cloud-init.conf with PasswordAuthentication) and sshd uses the first value it reads for a keyword, so a CIS value written later in the files is ignored.

**How:**

- Write the CIS sshd settings to a drop-in that is read first, e.g. `/etc/ssh/sshd_config.d/00-cis.conf` (the `Include` line must be at the top of sshd_config), or above the Include line; check the effective value with `sshd -T`.
- Set the matching cloud-init options so they do not fight the hardening: `ssh_pwauth: false`, `disable_root: true`.
- Keep the provider login paths working: EC2 Instance Connect and GCP OS Login add an `AuthorizedKeysCommand`; Azure and GCP agents manage `authorized_keys`.

Recommendations: 6.2.1, 6.2.4, 6.2.5, 6.2.6, 6.2.7, 6.2.8, 6.2.9, 6.2.14

### sshd AllowUsers / AllowGroups

<a id="sshd-access"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** The cloud creates the login users: ec2-user / ubuntu / admin on AWS, the admin user chosen at creation on Azure, users from metadata SSH keys or OS Login on Google Cloud. A list that leaves them out locks everyone out.

**How:**

- Prefer `AllowGroups` with a group that the provisioning adds users to, and add the default user to it in the image or with cloud-init (`groups:`).
- AWS: include the AMI default user and `ssm-user` is not needed (Session Manager does not use sshd). Azure: include the deployment admin user / the Microsoft Entra login groups. Google Cloud: include `google-sudoers` members or the OS Login users.
- Test from a second session before closing the first one; keep the serial console as a recovery path.

Recommendations: 6.2.13

### Password expiry and inactivity for key-only cloud users

<a id="password-aging"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** cloud-init and the guest agents create users with useradd, so they get PASS_MAX_DAYS and the inactivity lock from login.defs / useradd defaults. When that (unused) password ages out, PAM's account check refuses or forces a password change even for SSH-key logins (CIS AL2023 notes this for ec2-user).

**How:**

- Apply the policy to accounts that have passwords. For key-only users keep the password field locked (`!` or `*`) and clear the aging: `chage -M 99999 -I -1 <user>`; the CIS audit only checks accounts with a password hash.
- Or give these users passwords and include them in normal rotation.

Recommendations: 7.1.1, 7.5

### Root password, single-user mode and bootloader password

<a id="root-recovery"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud images ship with root locked; the serial console (EC2 Serial Console, Azure Serial Console, GCP serial port) is the recovery path, and emergency mode then needs the root password and GRUB editing needs the bootloader password.

**How:**

- Generate a unique root and GRUB password per image or instance, store them in Secrets Manager / Key Vault / Secret Manager, and document the break-glass procedure.
- Keep the provider console arguments on the kernel command line (e.g. console=ttyS0) when editing GRUB.

Recommendations: 1.5.3

### Kernel boot parameters (audit=1, audit_backlog_limit, SELinux/AppArmor, ...)

<a id="kernel-cmdline"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud images add their own kernel arguments, and Ubuntu cloud images override GRUB_CMDLINE_LINUX_DEFAULT from /etc/default/grub.d/50-cloudimg-settings.cfg, so edits to /etc/default/grub alone have no effect there.

**How:**

- RHEL family / Amazon Linux: `grubby --update-kernel ALL --args 'audit=1 audit_backlog_limit=8192'`.
- Ubuntu/Debian cloud images: add a later file, e.g. /etc/default/grub.d/99-cis.cfg that appends to `GRUB_CMDLINE_LINUX`, then `update-grub`; keep the console arguments.
- Reboot and check /proc/cmdline. Bake it into the image so every instance boots with it.

Recommendations: 1.4.1, 5.2.3

### auditd action when the disk is full

<a id="audit-disk-full"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** `single` or `halt` on a full audit disk makes a cloud instance unreachable or stopped (an Auto Scaling group then replaces it), and `keep_logs` fills the disk.

**How:**

- Give /var/log/audit its own volume (see separate-volumes), alarm on its free space, and ship audit logs off the instance (CloudWatch agent, Azure Monitor Agent, Google Ops Agent, or rsyslog/audisp-remote).
- Then decide per risk: keep the CIS values (accepting the outage) or use `SYSLOG`/`SUSPEND` with alerting, and record the decision.

Recommendations: 5.2.1.2, 5.2.1.3

### Remote log host / log off-loading

<a id="remote-logging"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** On cloud the usual collector is the provider's log service, which CIS checks do not recognise.

**How:**

- Either point rsyslog / systemd-journal-upload / audisp at your central collector (as CIS checks), or use CloudWatch agent / Azure Monitor Agent / Google Ops Agent and record it as the compensating control.
- Allow the collector endpoint in the host firewall.

Recommendations: 5.1.5, 5.1.6

### AIDE file integrity

<a id="aide"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** A database built in the image does not match the instance after cloud-init and the agents change files on first boot; agent updates then raise alerts every day.

**How:**

- Initialise the database after first boot (or re-baseline it) and exclude paths the platform changes: /var/lib/cloud, /var/log, /var/lib/amazon/ssm, /var/lib/waagent, /var/lib/google, /etc/sudoers.d/90-cloud-init-users.
- Run the check off-peak: on burstable instances (t3, B-series, e2) a full scan uses CPU credits. Send the report to your log service.

Recommendations: 1.3.1, 1.3.2

### NFS client and rpcbind

<a id="nfs-client"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Mounts NFS shares (Amazon EFS, Azure Files NFS, Azure NetApp Files, Filestore) (`cis_uses_nfs: true`)

**Why:** Amazon EFS (amazon-efs-utils), Azure Files NFS / Azure NetApp Files and Filestore mounts need the NFS client package; NFSv3 mounts (some Filestore and NetApp volumes) also need rpcbind for locking.

**How:**

- NFS clients: keep nfs-utils / nfs-common and mask only `nfs-server`; keep rpcbind only for NFSv3 mounts. Other servers: apply as written.

Recommendations: 3.8

### TCP wrappers (/etc/hosts.allow, /etc/hosts.deny)

<a id="tcp-wrappers"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** `ALL: ALL` in hosts.deny blocks sshd (when built with libwrap) from every address not in hosts.allow, including the cloud management paths.

**How:**

- List the admin, bastion, EC2 Instance Connect, Azure Bastion and GCP IAP (35.235.240.0/20) ranges in hosts.allow before writing hosts.deny.

Recommendations: 4.4.2, 4.4.4

### Unconfined services (SELinux)

<a id="mac-unconfined"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud agents (amazon-ssm-agent, waagent, google-guest-agent) run unconfined on most images.

**How:**

- Review and record them as accepted, or confine them (AWS publishes an SELinux policy for the SSM agent, see CIS AL2023).

Recommendations: 1.4.6

### Hardware that cloud VMs do not have

<a id="no-hardware"></a>AWS: **N/A** · Azure: **N/A** · Google Cloud: **N/A**

**Why:** Cloud VMs have no Wi-Fi, Bluetooth or USB devices and server images have no desktop.

**How:**

- Harmless to apply; the audit passes because the component is absent.

Recommendations: 1.1.11, 1.1.12, 1.1.13, 3.2

## Recommendations that apply as written (155)

No cloud-specific handling is needed for these on AWS, Azure or Google Cloud.

<details><summary>Show the list</summary>

| ID | Title |
|---|---|
| 1.1.6 | Bind Mount the /var/tmp directory to /tmp |
| 1.1.17 | Set Sticky Bit on All World-Writable Directories |
| 1.1.18 | Disable Mounting of cramfs Filesystems |
| 1.1.19 | Disable Mounting of freevxfs Filesystems |
| 1.1.20 | Disable Mounting of jffs2 Filesystems |
| 1.1.21 | Disable Mounting of hfs Filesystems |
| 1.1.22 | Disable Mounting of hfsplus Filesystems |
| 1.2.1 | Verify Amazon GPG Key is Installed |
| 1.2.2 | Verify that gpgcheck is Globally Activated |
| 1.2.3 | Obtain Software Package Updates with yum |
| 1.2.4 | Verify Package Integrity Using RPM |
| 1.4.2 | Set the SELinux State |
| 1.4.3 | Set the SELinux Policy |
| 1.4.4 | Remove SETroubleshoot |
| 1.4.5 | Remove MCS Translation Service (mcstrans) |
| 1.4.7 | Install SELinux |
| 1.5.1 | Set User/Group Owner on /etc/grub.conf |
| 1.5.2 | Set Permissions on /etc/grub.conf |
| 1.6.1 | Restrict Core Dumps |
| 1.6.2 | Enable Randomized Virtual Memory Region Placement |
| 1.7 | Use the Latest OS Release |
| 2.1.1 | Remove telnet-server |
| 2.1.2 | Remove telnet Clients |
| 2.1.3 | Remove rsh-server |
| 2.1.4 | Remove rsh |
| 2.1.5 | Remove NIS Client |
| 2.1.6 | Remove NIS Server |
| 2.1.7 | Remove tftp |
| 2.1.8 | Remove tftp-server |
| 2.1.9 | Remove talk |
| 2.1.10 | Remove talk-server |
| 2.1.11 | Remove xinetd |
| 2.1.12 | Disable chargen-dgram |
| 2.1.13 | Disable chargen-stream |
| 2.1.14 | Disable daytime-dgram |
| 2.1.15 | Disable daytime-stream |
| 2.1.16 | Disable echo-dgram |
| 2.1.17 | Disable echo-stream |
| 2.1.18 | Disable tcpmux-server |
| 3.1 | Set Daemon umask |
| 3.3 | Disable Avahi Server |
| 3.4 | Disable Print Server - CUPS |
| 3.5 | Remove DHCP Server |
| 3.7 | Remove LDAP |
| 3.9 | Remove DNS Server |
| 3.10 | Remove FTP Server |
| 3.11 | Remove HTTP Server |
| 3.12 | Remove Dovecot (IMAP and POP3 services) |
| 3.13 | Remove Samba |
| 3.14 | Remove HTTP Proxy Server |
| 3.15 | Remove SNMP Server |
| 3.16 | Configure Mail Transfer Agent for Local-Only Mode |
| 4.1.2 | Disable Send Packet Redirects |
| 4.2.1 | Disable Source Routed Packet Acceptance |
| 4.2.2 | Disable ICMP Redirect Acceptance |
| 4.2.3 | Disable Secure ICMP Redirect Acceptance |
| 4.2.4 | Log Suspicious Packets |
| 4.2.5 | Enable Ignore Broadcast Requests |
| 4.2.6 | Enable Bad Error Message Protection |
| 4.2.7 | Enable RFC-recommended Source Route Validation |
| 4.2.8 | Enable TCP SYN Cookies |
| 4.3.1.2 | Disable IPv6 Redirect Acceptance |
| 4.4.1 | Install TCP Wrappers |
| 4.4.3 | Verify Permissions on /etc/hosts.allow |
| 4.4.5 | Verify Permissions on /etc/hosts.deny |
| 4.5.1 | Disable DCCP |
| 4.5.2 | Disable SCTP |
| 4.5.3 | Disable RDS |
| 4.5.4 | Disable TIPC |
| 5.1.1 | Install the rsyslog package |
| 5.1.2 | Activate the rsyslog Service |
| 5.1.3 | Configure /etc/rsyslog.conf |
| 5.1.4 | Create and Set Permissions on rsyslog Log Files |
| 5.2.1.1 | Configure Audit Log Storage Size |
| 5.2.2 | Enable auditd Service |
| 5.2.4 | Record Events That Modify Date and Time Information |
| 5.2.5 | Record Events That Modify User/Group Information |
| 5.2.6 | Record Events That Modify the System's Network Environment |
| 5.2.7 | Record Events That Modify the System's Mandatory Access Controls |
| 5.2.8 | Collect Login and Logout Events |
| 5.2.9 | Collect Session Initiation Information |
| 5.2.10 | Collect Discretionary Access Control Permission Modification Events |
| 5.2.11 | Collect Unsuccessful Unauthorized Access Attempts to Files |
| 5.2.12 | Collect Use of Privileged Commands |
| 5.2.13 | Collect Successful File System Mounts |
| 5.2.14 | Collect File Deletion Events by User |
| 5.2.15 | Collect Changes to System Administration Scope (sudoers) |
| 5.2.16 | Collect System Administrator Actions (sudolog) |
| 5.2.17 | Collect Kernel Module Loading and Unloading |
| 5.2.18 | Make the Audit Configuration Immutable |
| 5.3 | Configure logrotate |
| 6.1.1 | Enable anacron Daemon |
| 6.1.2 | Enable crond Daemon |
| 6.1.3 | Set User/Group Owner and Permission on /etc/anacrontab |
| 6.1.4 | Set User/Group Owner and Permission on /etc/crontab |
| 6.1.5 | Set User/Group Owner and Permission on /etc/cron.hourly |
| 6.1.6 | Set User/Group Owner and Permission on /etc/cron.daily |
| 6.1.7 | Set User/Group Owner and Permission on /etc/cron.weekly |
| 6.1.8 | Set User/Group Owner and Permission on /etc/cron.monthly |
| 6.1.9 | Set User/Group Owner and Permission on /etc/cron.d |
| 6.1.10 | Restrict at Daemon |
| 6.1.11 | Restrict at/cron to Authorized Users |
| 6.2.2 | Set LogLevel to INFO |
| 6.2.3 | Set Permissions on /etc/ssh/sshd_config |
| 6.2.10 | Do Not Allow Users to Set Environment Options |
| 6.2.11 | Use Only Approved Cipher in Counter Mode |
| 6.2.12 | Set Idle Timeout Interval for User Login |
| 6.3.1 | Upgrade Password Hashing Algorithm to SHA-512 |
| 6.3.2 | Set Password Creation Requirement Parameters Using pam_cracklib |
| 6.3.3 | Set Lockout for Failed Password Attempts |
| 6.3.4 | Limit Password Reuse |
| 6.4 | Restrict root Login to System Console |
| 6.5 | Restrict Access to the su Command |
| 7.1.2 | Set Password Change Minimum Number of Days |
| 7.1.3 | Set Password Expiring Warning Days |
| 7.2 | Disable System Accounts |
| 7.3 | Set Default Group for root Account |
| 7.4 | Set Default umask for Users |
| 8.1 | Set Warning Banner for Standard Login Services |
| 8.2 | Remove OS Information from Login Warning Banners |
| 8.3 | Set GNOME Warning Banner |
| 9.1.1 | Verify System File Permissions |
| 9.1.2 | Verify Permissions on /etc/passwd |
| 9.1.3 | Verify Permissions on /etc/shadow |
| 9.1.4 | Verify Permissions on /etc/gshadow |
| 9.1.5 | Verify Permissions on /etc/group |
| 9.1.6 | Verify User/Group Ownership on /etc/passwd |
| 9.1.7 | Verify User/Group Ownership on /etc/shadow |
| 9.1.8 | Verify User/Group Ownership on /etc/gshadow |
| 9.1.9 | Verify User/Group Ownership on /etc/group |
| 9.1.10 | Find World Writable Files |
| 9.1.11 | Find Un-owned Files and Directories |
| 9.1.12 | Find Un-grouped Files and Directories |
| 9.1.13 | Find SUID System Executables |
| 9.1.14 | Find SGID System Executables |
| 9.2.1 | Ensure Password Fields are Not Empty |
| 9.2.2 | Verify No Legacy "+" Entries Exist in /etc/passwd File |
| 9.2.3 | Verify No Legacy "+" Entries Exist in /etc/shadow File |
| 9.2.4 | Verify No Legacy "+" Entries Exist in /etc/group File |
| 9.2.5 | Verify No UID 0 Accounts Exist Other Than root |
| 9.2.6 | Ensure root PATH Integrity |
| 9.2.7 | Check Permissions on User Home Directories |
| 9.2.8 | Check User Dot File Permissions |
| 9.2.9 | Check Permissions on User .netrc Files |
| 9.2.10 | Check for Presence of User .rhosts Files |
| 9.2.11 | Check Groups in /etc/passwd |
| 9.2.12 | Check That Users Are Assigned Valid Home Directories |
| 9.2.13 | Check User Home Directory Ownership |
| 9.2.14 | Check for Duplicate UIDs |
| 9.2.15 | Check for Duplicate GIDs |
| 9.2.16 | Check That Reserved UIDs Are Assigned to System Accounts |
| 9.2.17 | Check for Duplicate User Names |
| 9.2.18 | Check for Duplicate Group Names |
| 9.2.19 | Check for Presence of User .netrc Files |
| 9.2.20 | Check for Presence of User .forward Files |

</details>
