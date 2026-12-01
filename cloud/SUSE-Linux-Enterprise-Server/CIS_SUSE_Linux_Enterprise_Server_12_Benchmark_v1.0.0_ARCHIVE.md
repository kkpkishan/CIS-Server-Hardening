# Cloud deployment notes: CIS SUSE Linux Enterprise Server 12 v1.0.0

How to apply this benchmark on **AWS, Azure and Google Cloud** VMs: which recommendations apply as written, which need cloud-specific settings, and which conflict with a cloud feature. Read [the cloud guide](../README.md) first for the statuses, the hardening workflow and the platform reference.

Source: [`extracted/SUSE-Linux-Enterprise-Server/CIS_SUSE_Linux_Enterprise_Server_12_Benchmark_v1.0.0_ARCHIVE`](../../extracted/SUSE-Linux-Enterprise-Server/CIS_SUSE_Linux_Enterprise_Server_12_Benchmark_v1.0.0_ARCHIVE/README.md) · 193 recommendations · machine-readable: [`CIS_SUSE_Linux_Enterprise_Server_12_Benchmark_v1.0.0_ARCHIVE.json`](CIS_SUSE_Linux_Enterprise_Server_12_Benchmark_v1.0.0_ARCHIVE.json)

| Status | AWS | Azure | Google Cloud |
|---|---|---|---|
| **Skip**: do not apply on this cloud | 0 | 1 | 0 |
| **Conditional**: apply unless the workload condition is true | 5 | 5 | 5 |
| **Image/launch**: do at image build / instance launch | 5 | 5 | 5 |
| **Adjust**: apply with cloud-specific settings | 30 | 30 | 30 |
| **N/A**: the hardware/component does not exist on cloud VMs; harmless to apply | 5 | 5 | 5 |
| **Apply**: apply as written | 148 | 147 | 148 |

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
| 2.1 | Create Separate Partition for /tmp | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 2.2 | Set nodev option for /tmp Partition | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 2.3 | Set nosuid option for /tmp Partition | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 2.4 | Set noexec option for /tmp Partition | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 2.5 | Create Separate Partition for /var | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 2.7 | Create Separate Partition for /var/log | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 2.8 | Create Separate Partition for /var/log/audit | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 2.9 | Create Separate Partition for /home | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 2.10 | Add nodev Option to /home | Image/launch | Image/launch | Image/launch | [Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options](#separate-volumes) |
| 2.11 | Add nodev Option to Removable Media Partitions | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 2.12 | Add noexec Option to Removable Media Partitions | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 2.13 | Add nosuid Option to Removable Media Partitions | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 2.14 | Add nodev Option to /dev/shm Partition | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 2.15 | Add nosuid Option to /dev/shm Partition | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 2.16 | Add noexec Option to /dev/shm Partition | Adjust | Adjust | Adjust | [/tmp and /dev/shm mounts and their options](#tmp-shm-mount) |
| 2.23 | Disable Mounting of squashfs Filesystems | Conditional | Conditional | Conditional | [squashfs kernel module (snaps)](#kmod-squashfs) |
| 2.24 | Disable Mounting of udf Filesystems | Apply | Skip | Apply | [udf kernel module (Azure provisioning)](#kmod-udf) |
| 3.3 | Set Boot Loader Password | Adjust | Adjust | Adjust | [Root password, single-user mode and bootloader password](#root-recovery) |
| 6.1 | Ensure X Windows is not installed | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 6.5 | Configure Network Time Protocol (NTP) | Adjust | Adjust | Adjust | [Time synchronization server](#time-sync) |
| 6.7 | Ensure NFS and RPC are not enabled | Conditional | Conditional | Conditional | [NFS client and rpcbind](#nfs-client) |
| 7.1.1 | Disable IP Forwarding | Conditional | Conditional | Conditional | [IP forwarding](#ip-forwarding) |
| 7.3.1 | Disable IPv6 Router Advertisements | Conditional | Conditional | Conditional | [IPv6 router advertisements](#ipv6-ra) |
| 7.3.3 | Disable IPv6 | Conditional | Conditional | Conditional | [Disable IPv6](#ipv6-disable) |
| 7.4.2 | Create /etc/hosts.allow | Adjust | Adjust | Adjust | [TCP wrappers (/etc/hosts.allow, /etc/hosts.deny)](#tcp-wrappers) |
| 7.4.4 | Create /etc/hosts.deny | Adjust | Adjust | Adjust | [TCP wrappers (/etc/hosts.allow, /etc/hosts.deny)](#tcp-wrappers) |
| 7.6 | Deactivate Wireless Interfaces | N/A | N/A | N/A | [Hardware that cloud VMs do not have](#no-hardware) |
| 7.7 | SuSEfirewall2 is active | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 8.1.1.2 | Disable System on Audit Log Full | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 8.1.1.3 | Keep All Auditing Information | Adjust | Adjust | Adjust | [auditd action when the disk is full](#audit-disk-full) |
| 8.1.3 | Enable Auditing for Processes That Start Prior to auditd | Adjust | Adjust | Adjust | [Kernel boot parameters (audit=1, audit_backlog_limit, SELinux/AppArmor, ...)](#kernel-cmdline) |
| 8.2.5 | Configure rsyslog to Send Logs to a Remote Log Host | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 8.2.6 | Accept Remote rsyslog Messages Only on Designated Log Hosts | Adjust | Adjust | Adjust | [Remote log host / log off-loading](#remote-logging) |
| 8.3.1 | Install AIDE | Adjust | Adjust | Adjust | [AIDE file integrity](#aide) |
| 8.3.2 | Implement Periodic Execution of File Integrity | Adjust | Adjust | Adjust | [AIDE file integrity](#aide) |
| 9.2.1 | Set SSH Protocol to 2 | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 9.2.4 | Disable SSH X11 Forwarding | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 9.2.5 | Set SSH MaxAuthTries to 4 or Less | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 9.2.6 | Set SSH IgnoreRhosts to Yes | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 9.2.7 | Set SSH HostbasedAuthentication to No | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 9.2.8 | Disable SSH Root Login | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 9.2.9 | Set SSH PermitEmptyPasswords to No | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 9.2.13 | Limit Access via SSH | Adjust | Adjust | Adjust | [sshd AllowUsers / AllowGroups](#sshd-access) |
| 9.2.14 | Set SSH Banner | Adjust | Adjust | Adjust | [sshd settings and cloud-init](#sshd-config) |
| 10.1.1 | Set Password Expiration Days | Adjust | Adjust | Adjust | [Password expiry and inactivity for key-only cloud users](#password-aging) |
| 10.5 | Lock Inactive User Accounts | Adjust | Adjust | Adjust | [Password expiry and inactivity for key-only cloud users](#password-aging) |

## What to do, by rule

### /tmp and /dev/shm mounts and their options

<a id="tmp-shm-mount"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud images have a single root volume, so /tmp is usually a directory on `/`, not a partition. /dev/shm is always a tmpfs mount.

**How:**

- Mount /tmp as tmpfs with systemd: `systemctl enable tmp.mount` (copy it from /usr/share/systemd/tmp.mount on Debian/Ubuntu) and a drop-in `/etc/systemd/system/tmp.mount.d/options.conf` with `[Mount]` `Options=mode=1777,strictatime,nosuid,nodev,noexec,size=1G`. Check first with `findmnt /tmp`: some cloud images already mount /tmp as tmpfs and only need the options.
- tmpfs uses RAM: size it for small instances (t3.micro, B1s, e2-micro). For a large /tmp attach a data disk (EBS / Managed Disk / Persistent Disk) and mount it with `nofail`.
- /dev/shm: add `tmpfs /dev/shm tmpfs defaults,rw,nosuid,nodev,noexec,relatime 0 0` to /etc/fstab and `mount -o remount /dev/shm`.
- `noexec` on /tmp breaks installers and agents that run files from /tmp (the AWS CLI v2 installer, some vendor agents and package scriptlets): test them, and point them at another TMPDIR if needed. cloud-init user-data scripts run from /var/lib/cloud and are not affected.

Recommendations: 2.1, 2.2, 2.3, 2.4, 2.14, 2.15, 2.16

### Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options

<a id="separate-volumes"></a>AWS: **Image/launch** · Azure: **Image/launch** · Google Cloud: **Image/launch**

**Why:** A running cloud instance has one root volume; the partitions cannot be created in place.

**How:**

- Build the golden image with an LVM layout (Packer, EC2 Image Builder, Azure Image Builder, a GCP image pipeline): one volume group on the root disk with logical volumes for /var, /var/tmp, /var/log, /var/log/audit and /home, mounted with the CIS options (`nodev,nosuid,noexec` as each control says).
- Or attach data disks at launch and let cloud-init (`disk_setup`, `fs_setup`, `mounts`) create and mount them. Use UUID or LABEL in /etc/fstab (NVMe device names change on Nitro instances) and `nofail,x-systemd.device-timeout=10` so the instance still boots if a volume is missing.
- Azure: never use the temporary resource disk (/mnt, /dev/sdb1) for these paths, it is wiped on redeploy. GCP: use /dev/disk/by-id/google-<disk-name>.
- Size /var/log/audit for your retention and alarm on disk use (CloudWatch, Azure Monitor, Cloud Monitoring).

Recommendations: 2.5, 2.7, 2.8, 2.9, 2.10

### udf kernel module (Azure provisioning)

<a id="kmod-udf"></a>AWS: **Apply** · Azure: **Skip** · Google Cloud: **Apply**

**Why:** Azure delivers its provisioning data on a UDF-formatted virtual DVD; the CIS impact note itself says udf should not be disabled on Microsoft Azure.

**How:**

- Azure: do not install `install udf /bin/false` / `blacklist udf`; record the exception. Applying it to a VM that is later captured as an image breaks provisioning of every VM created from that image.
- AWS and Google Cloud: apply as written.

Recommendations: 2.24

### squashfs kernel module (snaps)

<a id="kmod-squashfs"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Uses snaps (e.g. the amazon-ssm-agent snap on Ubuntu AMIs) (`cis_uses_snaps: true`)

**Why:** Snaps are squashfs images. On Ubuntu cloud images the AWS SSM Agent (and other tools) are installed as snaps; blocking squashfs stops them from mounting.

**How:**

- Check `snap list`. If snaps are in use keep squashfs and record the exception, or replace the snaps with .deb packages first (e.g. install amazon-ssm-agent from the .deb).
- Amazon Linux, RHEL, Rocky, SUSE, Debian without snaps: apply as written.

Recommendations: 2.23

### IP forwarding

<a id="ip-forwarding"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Runs containers or Kubernetes (Docker, containerd, EKS/AKS/GKE nodes) (`cis_container_host: true`); or Routes or NATs traffic (NAT instance, VPN gateway, firewall appliance) (`cis_routes_traffic: true`)

**Why:** Kubernetes and Docker networking, NAT instances and VPN/firewall appliances need net.ipv4.ip_forward=1 (and IPv6 forwarding for IPv6 pods).

**How:**

- Container hosts and routing appliances: keep forwarding on and record the exception; the cloud's security groups / NSGs / VPC firewall rules and network policies carry the control.
- AWS: a NAT instance also needs source/destination check disabled on the ENI. Azure: IP forwarding must be enabled on the NIC. GCP: `canIpForward` on the instance.
- Other servers: apply as written.

Recommendations: 7.1.1

### IPv6 router advertisements

<a id="ipv6-ra"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Uses IPv6 (dual-stack or IPv6-only subnet) (`cis_ipv6_enabled: true`)

**Why:** In cloud VPCs/VNets the IPv6 default route comes from router advertisements (CIS AL2023 notes that amazon-ec2-net-utils takes it from RAs); accept_ra=0 removes IPv6 routing.

**How:**

- IPv6 in use: keep accept_ra on the cloud interfaces (or configure static IPv6 routes) and record the exception.
- IPv4-only subnets: apply as written.

Recommendations: 7.3.1

### Disable IPv6

<a id="ipv6-disable"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Uses IPv6 (dual-stack or IPv6-only subnet) (`cis_ipv6_enabled: true`)

**Why:** IPv6-only and dual-stack subnets, the EC2 IPv6 metadata endpoint (fd00:ec2::254) and IPv6 Kubernetes clusters need IPv6.

**How:**

- Disable IPv6 only on IPv4-only workloads; prefer the newer CIS approach (identify IPv6 status and harden it rather than disable it).

Recommendations: 7.3.3

### Host firewall policy (firewalld / nftables / iptables / ufw)

<a id="host-firewall"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** A default-deny host firewall that does not allow the cloud platform endpoints and the management path cuts off SSH, the instance agents, DNS and time sync. Container runtimes and kube-proxy write their own iptables/nftables rules, which 'flush' controls remove.

**How:**

- Allow the management path before switching to default deny: SSH from the admin/bastion ranges (EC2 Instance Connect, Azure Bastion subnet, GCP IAP 35.235.240.0/20), or rely on SSM Session Manager / Azure Run Command / serial console.
- Allow outbound to the platform endpoints (see the endpoint table in cloud/README.md): instance metadata 169.254.169.254, DHCP (UDP 67/68), DNS and NTP.
- AWS: also 169.254.169.123 (time), 169.254.169.253 (DNS) and HTTPS to SSM/CloudWatch endpoints. Azure: 168.63.129.16 (WireServer: agent, DNS, health probes; TCP 80/32526, UDP/TCP 53). GCP: health-check ranges 35.191.0.0/16 and 130.211.0.0/22 inbound for load balancers.
- Container hosts: do not flush rules managed by Docker/kube-proxy/the CNI; use the security group / NSG / VPC firewall plus Kubernetes network policies, and record the exception.
- Security groups, NSGs and VPC firewall rules are the first network layer; the host firewall is defence in depth, not a replacement.

Recommendations: 7.7

### Time synchronization server

<a id="time-sync"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Each cloud provides a local, highly available time source; CIS asks for an 'authorized' server.

**How:**

- AWS: Amazon Time Sync Service `server 169.254.169.123 prefer iburst` (IPv6 fd00:ec2::123); on instances with the PTP hardware clock add `refclock PHC /dev/ptp0 poll 0 delay 0.000010 prefer` (CIS AL2023 mentions this). Amazon Linux ships this by default.
- Azure: use the host clock through PTP: `refclock PHC /dev/ptp_hyperv poll 3 dpoll -2 offset 0` (Azure images ship it); NTP servers as a second source.
- Google Cloud: `server metadata.google.internal iburst` (169.254.169.254).
- Put the provider source in the authorized-timeserver list the CIS audit checks.

Recommendations: 6.5

### sshd settings and cloud-init

<a id="sshd-config"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** cloud-init writes sshd settings at first boot (e.g. /etc/ssh/sshd_config.d/50-cloud-init.conf with PasswordAuthentication) and sshd uses the first value it reads for a keyword, so a CIS value written later in the files is ignored.

**How:**

- Write the CIS sshd settings to a drop-in that is read first, e.g. `/etc/ssh/sshd_config.d/00-cis.conf` (the `Include` line must be at the top of sshd_config), or above the Include line; check the effective value with `sshd -T`.
- Set the matching cloud-init options so they do not fight the hardening: `ssh_pwauth: false`, `disable_root: true`.
- Keep the provider login paths working: EC2 Instance Connect and GCP OS Login add an `AuthorizedKeysCommand`; Azure and GCP agents manage `authorized_keys`.

Recommendations: 9.2.1, 9.2.4, 9.2.5, 9.2.6, 9.2.7, 9.2.8, 9.2.9, 9.2.14

### sshd AllowUsers / AllowGroups

<a id="sshd-access"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** The cloud creates the login users: ec2-user / ubuntu / admin on AWS, the admin user chosen at creation on Azure, users from metadata SSH keys or OS Login on Google Cloud. A list that leaves them out locks everyone out.

**How:**

- Prefer `AllowGroups` with a group that the provisioning adds users to, and add the default user to it in the image or with cloud-init (`groups:`).
- AWS: include the AMI default user and `ssm-user` is not needed (Session Manager does not use sshd). Azure: include the deployment admin user / the Microsoft Entra login groups. Google Cloud: include `google-sudoers` members or the OS Login users.
- Test from a second session before closing the first one; keep the serial console as a recovery path.

Recommendations: 9.2.13

### Password expiry and inactivity for key-only cloud users

<a id="password-aging"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** cloud-init and the guest agents create users with useradd, so they get PASS_MAX_DAYS and the inactivity lock from login.defs / useradd defaults. When that (unused) password ages out, PAM's account check refuses or forces a password change even for SSH-key logins (CIS AL2023 notes this for ec2-user).

**How:**

- Apply the policy to accounts that have passwords. For key-only users keep the password field locked (`!` or `*`) and clear the aging: `chage -M 99999 -I -1 <user>`; the CIS audit only checks accounts with a password hash.
- Or give these users passwords and include them in normal rotation.

Recommendations: 10.1.1, 10.5

### Root password, single-user mode and bootloader password

<a id="root-recovery"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud images ship with root locked; the serial console (EC2 Serial Console, Azure Serial Console, GCP serial port) is the recovery path, and emergency mode then needs the root password and GRUB editing needs the bootloader password.

**How:**

- Generate a unique root and GRUB password per image or instance, store them in Secrets Manager / Key Vault / Secret Manager, and document the break-glass procedure.
- Keep the provider console arguments on the kernel command line (e.g. console=ttyS0) when editing GRUB.

Recommendations: 3.3

### Kernel boot parameters (audit=1, audit_backlog_limit, SELinux/AppArmor, ...)

<a id="kernel-cmdline"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud images add their own kernel arguments, and Ubuntu cloud images override GRUB_CMDLINE_LINUX_DEFAULT from /etc/default/grub.d/50-cloudimg-settings.cfg, so edits to /etc/default/grub alone have no effect there.

**How:**

- RHEL family / Amazon Linux: `grubby --update-kernel ALL --args 'audit=1 audit_backlog_limit=8192'`.
- Ubuntu/Debian cloud images: add a later file, e.g. /etc/default/grub.d/99-cis.cfg that appends to `GRUB_CMDLINE_LINUX`, then `update-grub`; keep the console arguments.
- Reboot and check /proc/cmdline. Bake it into the image so every instance boots with it.

Recommendations: 8.1.3

### auditd action when the disk is full

<a id="audit-disk-full"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** `single` or `halt` on a full audit disk makes a cloud instance unreachable or stopped (an Auto Scaling group then replaces it), and `keep_logs` fills the disk.

**How:**

- Give /var/log/audit its own volume (see separate-volumes), alarm on its free space, and ship audit logs off the instance (CloudWatch agent, Azure Monitor Agent, Google Ops Agent, or rsyslog/audisp-remote).
- Then decide per risk: keep the CIS values (accepting the outage) or use `SYSLOG`/`SUSPEND` with alerting, and record the decision.

Recommendations: 8.1.1.2, 8.1.1.3

### Remote log host / log off-loading

<a id="remote-logging"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** On cloud the usual collector is the provider's log service, which CIS checks do not recognise.

**How:**

- Either point rsyslog / systemd-journal-upload / audisp at your central collector (as CIS checks), or use CloudWatch agent / Azure Monitor Agent / Google Ops Agent and record it as the compensating control.
- Allow the collector endpoint in the host firewall.

Recommendations: 8.2.5, 8.2.6

### AIDE file integrity

<a id="aide"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** A database built in the image does not match the instance after cloud-init and the agents change files on first boot; agent updates then raise alerts every day.

**How:**

- Initialise the database after first boot (or re-baseline it) and exclude paths the platform changes: /var/lib/cloud, /var/log, /var/lib/amazon/ssm, /var/lib/waagent, /var/lib/google, /etc/sudoers.d/90-cloud-init-users.
- Run the check off-peak: on burstable instances (t3, B-series, e2) a full scan uses CPU credits. Send the report to your log service.

Recommendations: 8.3.1, 8.3.2

### NFS client and rpcbind

<a id="nfs-client"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Mounts NFS shares (Amazon EFS, Azure Files NFS, Azure NetApp Files, Filestore) (`cis_uses_nfs: true`)

**Why:** Amazon EFS (amazon-efs-utils), Azure Files NFS / Azure NetApp Files and Filestore mounts need the NFS client package; NFSv3 mounts (some Filestore and NetApp volumes) also need rpcbind for locking.

**How:**

- NFS clients: keep nfs-utils / nfs-common and mask only `nfs-server`; keep rpcbind only for NFSv3 mounts. Other servers: apply as written.

Recommendations: 6.7

### TCP wrappers (/etc/hosts.allow, /etc/hosts.deny)

<a id="tcp-wrappers"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** `ALL: ALL` in hosts.deny blocks sshd (when built with libwrap) from every address not in hosts.allow, including the cloud management paths.

**How:**

- List the admin, bastion, EC2 Instance Connect, Azure Bastion and GCP IAP (35.235.240.0/20) ranges in hosts.allow before writing hosts.deny.

Recommendations: 7.4.2, 7.4.4

### Hardware that cloud VMs do not have

<a id="no-hardware"></a>AWS: **N/A** · Azure: **N/A** · Google Cloud: **N/A**

**Why:** Cloud VMs have no Wi-Fi, Bluetooth or USB devices and server images have no desktop.

**How:**

- Harmless to apply; the audit passes because the component is absent.

Recommendations: 2.11, 2.12, 2.13, 6.1, 7.6

## Recommendations that apply as written (147)

No cloud-specific handling is needed for these on AWS, Azure or Google Cloud.

<details><summary>Show the list</summary>

| ID | Title |
|---|---|
| 1.1 | Install Updates, Patches and Additional Security Software |
| 2.6 | Bind Mount the /var/tmp directory to /tmp |
| 2.17 | Set Sticky Bit on All World-Writable Directories |
| 2.18 | Disable Mounting of cramfs Filesystems |
| 2.19 | Disable Mounting of freevxfs Filesystems |
| 2.20 | Disable Mounting of jffs2 Filesystems |
| 2.21 | Disable Mounting of hfs Filesystems |
| 2.22 | Disable Mounting of hfsplus Filesystems |
| 2.25 | Disable Automounting |
| 3.1 | Set User/Group Owner on bootloader config |
| 3.2 | Set Permissions on bootloader config |
| 4.1 | Restrict Core Dumps |
| 4.2 | Enable XD/NX Support on 32-bit x86 Systems |
| 4.3 | Enable Randomized Virtual Memory Region Placement |
| 4.4 | Disable Prelink |
| 4.5 | Activate AppArmor |
| 5.1.1 | Ensure NIS Server is not enabled |
| 5.1.2 | Ensure NIS Client is not installed |
| 5.1.3 | Ensure rsh server is not enabled |
| 5.1.4 | Ensure rsh client is not installed |
| 5.1.5 | Ensure talk server is not enabled |
| 5.1.6 | Ensure talk client is not installed |
| 5.1.7 | Ensure telnet server is not enabled |
| 5.1.8 | Ensure tftp-server is not enabled |
| 5.1.9 | Ensure xinetd is not enabled |
| 5.2 | Ensure chargen-udp is not enabled |
| 5.3 | Ensure chargen is not enabled |
| 5.4 | Ensure daytime-udp is not enabled |
| 5.5 | Ensure daytime is not enabled |
| 5.6 | Ensure echo-udp is not enabled |
| 5.7 | Ensure echo is not enabled |
| 5.8 | Ensure discard-udp is not enabled |
| 5.9 | Ensure discard is not enabled |
| 5.10 | Ensure time-udp is not enabled |
| 5.11 | Ensure time is not enabled |
| 6.2 | Ensure Avahi Server is not enabled |
| 6.3 | Ensure print server is not enabled |
| 6.4 | Ensure DHCP Server is not enabled |
| 6.6 | Ensure LDAP is not enabled |
| 6.8 | Ensure DNS Server is not enabled |
| 6.9 | Ensure FTP Server is not enabled |
| 6.10 | Ensure HTTP Server is not enabled |
| 6.11 | Ensure IMAP and POP server is not enabled |
| 6.12 | Ensure Samba is not enabled |
| 6.13 | Ensure HTTP Proxy Server is not enabled |
| 6.14 | Ensure SNMP Server is not enabled |
| 6.15 | Configure Mail Transfer Agent for Local-Only Mode |
| 6.16 | Ensure rsync service is not enabled |
| 6.17 | Ensure Biosdevname is not enabled |
| 7.1.2 | Disable Send Packet Redirects |
| 7.2.1 | Disable Source Routed Packet Acceptance |
| 7.2.2 | Disable ICMP Redirect Acceptance |
| 7.2.3 | Disable Secure ICMP Redirect Acceptance |
| 7.2.4 | Log Suspicious Packets |
| 7.2.5 | Enable Ignore Broadcast Requests |
| 7.2.6 | Enable Bad Error Message Protection |
| 7.2.7 | Enable RFC-recommended Source Route Validation |
| 7.2.8 | Enable TCP SYN Cookies |
| 7.3.2 | Disable IPv6 Redirect Acceptance |
| 7.4.1 | Install TCP Wrappers |
| 7.4.3 | Verify Permissions on /etc/hosts.allow |
| 7.4.5 | Verify Permissions on /etc/hosts.deny |
| 7.5.1 | Disable DCCP |
| 7.5.2 | Disable SCTP |
| 7.5.3 | Disable RDS |
| 7.5.4 | Disable TIPC |
| 7.8 | Limit access to trusted networks |
| 8.1.1.1 | Configure Audit Log Storage Size |
| 8.1.2 | Enable auditd Service |
| 8.1.4 | Record Events That Modify Date and Time Information |
| 8.1.5 | Record Events That Modify User/Group Information |
| 8.1.6 | Record Events That Modify the System's Network Environment |
| 8.1.7 | Record Events That Modify the System's Mandatory Access Controls |
| 8.1.8 | Collect Login and Logout Events |
| 8.1.9 | Collect Session Initiation Information |
| 8.1.10 | Collect Discretionary Access Control Permission Modification Events |
| 8.1.11 | Collect Unsuccessful Unauthorized Access Attempts to Files |
| 8.1.12 | Collect Use of Privileged Commands |
| 8.1.13 | Collect Successful File System Mounts |
| 8.1.14 | Collect File Deletion Events by User |
| 8.1.15 | Collect Changes to System Administration Scope (sudoers) |
| 8.1.16 | Collect System Administrator Actions (sudolog) |
| 8.1.17 | Collect Kernel Module Loading and Unloading |
| 8.1.18 | Make the Audit Configuration Immutable |
| 8.2.1 | Install the rsyslog package |
| 8.2.2 | Ensure the rsyslog Service is activated |
| 8.2.3 | Configure /etc/rsyslog.conf |
| 8.2.4 | Create and Set Permissions on rsyslog Log Files |
| 8.4 | Configure logrotate |
| 9.1.1 | Enable cron Daemon |
| 9.1.2 | Set User/Group Owner and Permission on /etc/crontab |
| 9.1.3 | Set User/Group Owner and Permission on /etc/cron.hourly |
| 9.1.4 | Set User/Group Owner and Permission on /etc/cron.daily |
| 9.1.5 | Set User/Group Owner and Permission on /etc/cron.weekly |
| 9.1.6 | Set User/Group Owner and Permission on /etc/cron.monthly |
| 9.1.7 | Set User/Group Owner and Permission on /etc/cron.d |
| 9.1.8 | Restrict at/cron to Authorized Users |
| 9.2.2 | Set LogLevel to INFO |
| 9.2.3 | Set Permissions on /etc/ssh/sshd_config |
| 9.2.10 | Do Not Allow Users to Set Environment Options |
| 9.2.11 | Use Only Approved Cipher in Counter Mode |
| 9.2.12 | Set Idle Timeout Interval for User Login |
| 9.3.1 | Set Password Creation Requirement Parameters Using pam_cracklib |
| 9.3.2 | Set Lockout for Failed Password Attempts |
| 9.3.3 | Limit Password Reuse |
| 9.4 | Restrict root Login to System Console |
| 9.5 | Restrict Access to the su Command |
| 10.1.2 | Set Password Change Minimum Number of Days |
| 10.1.3 | Set Password Expiring Warning Days |
| 10.2 | Disable System Accounts |
| 10.3 | Set Default Group for root Account |
| 10.4 | Set Default umask for Users |
| 11.1 | Set Warning Banner for Standard Login Services |
| 11.2 | Remove OS Information from Login Warning Banners |
| 11.3 | Set Graphical Warning Banner |
| 12.1 | Verify System File Permissions |
| 12.2 | Verify Permissions on /etc/passwd |
| 12.3 | Verify Permissions on /etc/shadow |
| 12.4 | Verify Permissions on /etc/group |
| 12.5 | Verify User/Group Ownership on /etc/passwd |
| 12.6 | Verify User/Group Ownership on /etc/shadow |
| 12.7 | Verify User/Group Ownership on /etc/group |
| 12.8 | Find World Writable Files |
| 12.9 | Find Un-owned Files and Directories |
| 12.10 | Find Un-grouped Files and Directories |
| 12.11 | Find SUID System Executables |
| 12.12 | Find SGID System Executables |
| 13.1 | Ensure Password Fields are Not Empty |
| 13.2 | Verify No Legacy "+" Entries Exist in /etc/passwd File |
| 13.3 | Verify No Legacy "+" Entries Exist in /etc/shadow File |
| 13.4 | Verify No Legacy "+" Entries Exist in /etc/group File |
| 13.5 | Verify No UID 0 Accounts Exist Other Than root |
| 13.6 | Ensure root PATH Integrity |
| 13.7 | Check Permissions on User Home Directories |
| 13.8 | Check User Dot File Permissions |
| 13.9 | Check Permissions on User .netrc Files |
| 13.10 | Check for Presence of User .rhosts Files |
| 13.11 | Check Groups in /etc/passwd |
| 13.12 | Check That Users Are Assigned Valid Home Directories |
| 13.13 | Check User Home Directory Ownership |
| 13.14 | Check for Duplicate UIDs |
| 13.15 | Check for Duplicate GIDs |
| 13.16 | Check for Duplicate User Names |
| 13.17 | Check for Duplicate Group Names |
| 13.18 | Check for Presence of User .netrc Files |
| 13.19 | Check for Presence of User .forward Files |
| 13.20 | Ensure shadow group is empty |

</details>
