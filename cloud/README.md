# CIS hardening on AWS, Azure and Google Cloud

The CIS Benchmarks are written for any server. On a cloud VM some recommendations
need a different method (there is one root disk, cloud-init writes sshd and sudo
settings, the provider supplies time, DNS and metadata endpoints), and a few break
a platform feature if applied as written (udf on Azure, vfat on UEFI instances,
removing passwordless sudo from key-only users, denying network logon to local
accounts on workgroup Windows VMs).

This folder lists, for **every extracted benchmark**, which recommendations those
are, the status on each cloud, and how to implement them. It is generated from
`extracted/` by `tools/cloud_review/cloud_review.py` using the rules in
`tools/cloud_review/cloud_rules.py`; the JSON files are meant to drive the
Ansible roles (skip lists and cloud variables per host group).

The text is engineering guidance, not CIS text. CIS's own cloud remarks are
quoted separately in each benchmark file. Check provider specifics against the
provider's current documentation, and record every deviation from the benchmark
as an exception with its compensating control.

## Statuses

| Status | Meaning |
|---|---|
| Apply | apply as written |
| Adjust | apply, using the cloud-specific settings or method given |
| Conditional | apply, unless the workload condition is true (container host, IPv6, NFS client, workgroup VM, ...); then follow the rule |
| Skip | do not apply on this cloud: it breaks a platform feature; use the alternative given |
| Image/launch | do it when the image is built or the instance is created (disk layout, FIPS, vTPM) |
| N/A | the hardware/component does not exist on cloud VMs; applying it changes nothing |

## Workflow for cloud images

1. **Build the image** (Packer, EC2 Image Builder, Azure Image Builder, a GCP image
   pipeline) from the provider's base image and run the CIS role there, with
   `cis_cloud: aws|azure|gcp`. Do the *Image/launch* items here: LVM disk layout,
   kernel command line, bootloader and root passwords (from the secret store), FIPS.
2. **First boot**: cloud-init / the guest agent creates the login user and its sudoers
   file, regenerates SSH host keys and may write sshd settings. Run the role again
   after that (user-data `ansible-pull`, AWS SSM State Manager, Azure Machine
   Configuration, GCP OS Config) for the per-instance items: SSH host key
   permissions, sudoers, password aging of the cloud user, AIDE initialisation.
3. **Keep a break-glass path**: serial console (EC2 Serial Console, Azure Serial
   Console, GCP serial port) with the root password in the secret store, plus the
   agent-based shell (SSM Session Manager, Azure Run Command, IAP).
4. **Scan continuously** and compare with this list: CIS-CAT, Amazon Inspector CIS
   scans, Microsoft Defender for Cloud, Security Command Center.

## Choosing the benchmark edition on Windows

The Member Server (MS) and Domain Controller (DC) profiles assume an Active
Directory domain: they deny network and RDP logon to local accounts and rely on
LAPS. A workgroup cloud VM (not domain-joined) should use the CIS **Stand-alone**
benchmark for its Windows version (2019, 2022 and 2025 are extracted here), or
join a managed directory (AWS Managed Microsoft AD, Microsoft Entra Domain
Services, Managed Service for Microsoft AD on GCP) and use the MS profile.

## Platform reference

| | AWS | Azure | Google Cloud |
|---|---|---|---|
| Instance metadata | 169.254.169.254 (IMDSv2), fd00:ec2::254 | 169.254.169.254 | 169.254.169.254 (metadata.google.internal) |
| Platform endpoint | - | 168.63.129.16 (WireServer: VM agent, DNS, health probes) | - |
| DNS resolver | VPC base +2, 169.254.169.253 | 168.63.129.16 | 169.254.169.254 |
| Time source | 169.254.169.123 / fd00:ec2::123; PTP clock /dev/ptp0 on supported instances | host clock: /dev/ptp_hyperv (Linux), VMICTimeProvider (Windows) | metadata.google.internal |
| Linux provisioning | cloud-init (+ amazon-ec2-net-utils on Amazon Linux) | cloud-init or WALinuxAgent | google-guest-agent (cloud-init on some images) |
| Linux login user | ec2-user (Amazon Linux, RHEL, SUSE), ubuntu, admin (Debian), rocky | admin user named at creation | users from metadata SSH keys or OS Login |
| Passwordless sudo from | /etc/sudoers.d/90-cloud-init-users, /etc/sudoers.d/ssm-agent-users | /etc/sudoers.d/waagent or 90-cloud-init-users | google-sudoers group, OS Login admin role |
| Access without open SSH/RDP | SSM Session Manager, EC2 Instance Connect, EC2 Serial Console | Azure Bastion, Run Command, Serial Console | IAP TCP forwarding, serial console |
| Windows provisioning | EC2Launch v2 | Azure VM Agent | GCE Windows agent |
| Patching | Systems Manager Patch Manager | Azure Update Manager | VM Manager OS patch management |
| Log shipping | CloudWatch agent | Azure Monitor Agent | Ops Agent |
| Secrets | Secrets Manager | Key Vault | Secret Manager |
| UEFI / Secure Boot / vTPM | UEFI AMIs, NitroTPM | Gen2 VMs, Trusted Launch | Shielded VM |

## Workload conditions (Ansible variables)

| Condition | Ansible variable |
|---|---|
| Runs containers or Kubernetes (Docker, containerd, EKS/AKS/GKE nodes) | `cis_container_host: true` |
| Routes or NATs traffic (NAT instance, VPN gateway, firewall appliance) | `cis_routes_traffic: true` |
| Has several network interfaces or asymmetric routing (secondary ENI / NIC) | `cis_multi_nic: true` |
| Uses IPv6 (dual-stack or IPv6-only subnet) | `cis_ipv6_enabled: true` |
| Boots with UEFI, so /boot/efi is a vfat file system (check /sys/firmware/efi) | `cis_uefi_boot: true` |
| Uses snaps (e.g. the amazon-ssm-agent snap on Ubuntu AMIs) | `cis_uses_snaps: true` |
| Mounts NFS shares (Amazon EFS, Azure Files NFS, Azure NetApp Files, Filestore) | `cis_uses_nfs: true` |
| Is an SSH bastion/jump host or needs SSH port forwarding (ProxyJump, IDE remote) | `cis_ssh_forwarding_needed: true` |
| Admins log in with SSH keys only and have no password (the cloud default) | `cis_admins_have_passwords: false` |
| Windows VM is not joined to an AD domain (workgroup / stand-alone) | `cis_domain_joined: false` |
| Managed with Ansible over WinRM | `ansible_connection: winrm` |
| Administrators need RDP (direct, Fleet Manager, Azure Bastion, IAP) | `cis_rdp_needed: true` |
| Stores network credentials (cmdkey for Azure Files, scheduled tasks) | `cis_stored_network_credentials: true` |

## Linux rules

### /tmp and /dev/shm mounts and their options

<a id="tmp-shm-mount"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud images have a single root volume, so /tmp is usually a directory on `/`, not a partition. /dev/shm is always a tmpfs mount.

**How:**

- Mount /tmp as tmpfs with systemd: `systemctl enable tmp.mount` (copy it from /usr/share/systemd/tmp.mount on Debian/Ubuntu) and a drop-in `/etc/systemd/system/tmp.mount.d/options.conf` with `[Mount]` `Options=mode=1777,strictatime,nosuid,nodev,noexec,size=1G`. Check first with `findmnt /tmp`: some cloud images already mount /tmp as tmpfs and only need the options.
- tmpfs uses RAM: size it for small instances (t3.micro, B1s, e2-micro). For a large /tmp attach a data disk (EBS / Managed Disk / Persistent Disk) and mount it with `nofail`.
- /dev/shm: add `tmpfs /dev/shm tmpfs defaults,rw,nosuid,nodev,noexec,relatime 0 0` to /etc/fstab and `mount -o remount /dev/shm`.
- `noexec` on /tmp breaks installers and agents that run files from /tmp (the AWS CLI v2 installer, some vendor agents and package scriptlets): test them, and point them at another TMPDIR if needed. cloud-init user-data scripts run from /var/lib/cloud and are not affected.

Matches 316 recommendations in 43 benchmarks.

### Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options

<a id="separate-volumes"></a>AWS: **Image/launch** · Azure: **Image/launch** · Google Cloud: **Image/launch**

**Why:** A running cloud instance has one root volume; the partitions cannot be created in place.

**How:**

- Build the golden image with an LVM layout (Packer, EC2 Image Builder, Azure Image Builder, a GCP image pipeline): one volume group on the root disk with logical volumes for /var, /var/tmp, /var/log, /var/log/audit and /home, mounted with the CIS options (`nodev,nosuid,noexec` as each control says).
- Or attach data disks at launch and let cloud-init (`disk_setup`, `fs_setup`, `mounts`) create and mount them. Use UUID or LABEL in /etc/fstab (NVMe device names change on Nitro instances) and `nofail,x-systemd.device-timeout=10` so the instance still boots if a volume is missing.
- Azure: never use the temporary resource disk (/mnt, /dev/sdb1) for these paths, it is wiped on redeploy. GCP: use /dev/disk/by-id/google-<disk-name>.
- Size /var/log/audit for your retention and alarm on disk use (CloudWatch, Azure Monitor, Cloud Monitoring).

Matches 586 recommendations in 43 benchmarks.

### udf kernel module (Azure provisioning)

<a id="kmod-udf"></a>AWS: **Apply** · Azure: **Skip** · Google Cloud: **Apply**

**Why:** Azure delivers its provisioning data on a UDF-formatted virtual DVD; the CIS impact note itself says udf should not be disabled on Microsoft Azure.

**How:**

- Azure: do not install `install udf /bin/false` / `blacklist udf`; record the exception. Applying it to a VM that is later captured as an image breaks provisioning of every VM created from that image.
- AWS and Google Cloud: apply as written.

Matches 43 recommendations in 43 benchmarks.

### FAT / vfat file systems (UEFI boot partition)

<a id="kmod-vfat"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Boots with UEFI, so /boot/efi is a vfat file system (check /sys/firmware/efi) (`cis_uefi_boot: true`)

**Why:** UEFI instances mount the EFI system partition (/boot/efi) as vfat: Graviton and UEFI AMIs on AWS, Gen2 VMs on Azure, all current images on Google Cloud. Blocking vfat stops /boot/efi from mounting and the instance boots into emergency mode.

**How:**

- If `/sys/firmware/efi` exists: keep vfat available and limit it to /boot/efi (the newer CIS wording is 'is limited'); do not add `install vfat /bin/false`.
- BIOS-boot instances: apply as written.

Matches 9 recommendations in 9 benchmarks.

### squashfs kernel module (snaps)

<a id="kmod-squashfs"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Uses snaps (e.g. the amazon-ssm-agent snap on Ubuntu AMIs) (`cis_uses_snaps: true`)

**Why:** Snaps are squashfs images. On Ubuntu cloud images the AWS SSM Agent (and other tools) are installed as snaps; blocking squashfs stops them from mounting.

**How:**

- Check `snap list`. If snaps are in use keep squashfs and record the exception, or replace the snaps with .deb packages first (e.g. install amazon-ssm-agent from the .deb).
- Amazon Linux, RHEL, Rocky, SUSE, Debian without snaps: apply as written.

Matches 39 recommendations in 39 benchmarks.

### overlay / overlayfs kernel module (containers)

<a id="kmod-overlay"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Runs containers or Kubernetes (Docker, containerd, EKS/AKS/GKE nodes) (`cis_container_host: true`)

**Why:** Docker, containerd and Kubernetes nodes (EKS, AKS, GKE) store container layers on overlayfs.

**How:**

- Container hosts: keep overlay and record the exception. Other servers: apply as written.

Matches 19 recommendations in 19 benchmarks.

### IP forwarding

<a id="ip-forwarding"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Runs containers or Kubernetes (Docker, containerd, EKS/AKS/GKE nodes) (`cis_container_host: true`); or Routes or NATs traffic (NAT instance, VPN gateway, firewall appliance) (`cis_routes_traffic: true`)

**Why:** Kubernetes and Docker networking, NAT instances and VPN/firewall appliances need net.ipv4.ip_forward=1 (and IPv6 forwarding for IPv6 pods).

**How:**

- Container hosts and routing appliances: keep forwarding on and record the exception; the cloud's security groups / NSGs / VPC firewall rules and network policies carry the control.
- AWS: a NAT instance also needs source/destination check disabled on the ENI. Azure: IP forwarding must be enabled on the NIC. GCP: `canIpForward` on the instance.
- Other servers: apply as written.

Matches 106 recommendations in 43 benchmarks.

### Reverse path filtering

<a id="rp-filter"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Has several network interfaces or asymmetric routing (secondary ENI / NIC) (`cis_multi_nic: true`); or Runs containers or Kubernetes (Docker, containerd, EKS/AKS/GKE nodes) (`cis_container_host: true`)

**Why:** Strict mode (1) drops replies that arrive on a different interface than the route back: instances with secondary ENIs/NICs and asymmetric routes, and Kubernetes nodes (the AWS VPC CNI sets eth0 to loose mode, rp_filter=2).

**How:**

- Multi-NIC instances and Kubernetes nodes: use loose mode `net.ipv4.conf.all.rp_filter = 2` (and the per-interface values the CNI sets); record that the CIS audit expects 1.
- Single-NIC servers: apply as written.

Matches 53 recommendations in 38 benchmarks.

### IPv6 router advertisements

<a id="ipv6-ra"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Uses IPv6 (dual-stack or IPv6-only subnet) (`cis_ipv6_enabled: true`)

**Why:** In cloud VPCs/VNets the IPv6 default route comes from router advertisements (CIS AL2023 notes that amazon-ec2-net-utils takes it from RAs); accept_ra=0 removes IPv6 routing.

**How:**

- IPv6 in use: keep accept_ra on the cloud interfaces (or configure static IPv6 routes) and record the exception.
- IPv4-only subnets: apply as written.

Matches 59 recommendations in 43 benchmarks.

### Disable IPv6

<a id="ipv6-disable"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Uses IPv6 (dual-stack or IPv6-only subnet) (`cis_ipv6_enabled: true`)

**Why:** IPv6-only and dual-stack subnets, the EC2 IPv6 metadata endpoint (fd00:ec2::254) and IPv6 Kubernetes clusters need IPv6.

**How:**

- Disable IPv6 only on IPv4-only workloads; prefer the newer CIS approach (identify IPv6 status and harden it rather than disable it).

Matches 19 recommendations in 19 benchmarks.

### Host firewall policy (firewalld / nftables / iptables / ufw)

<a id="host-firewall"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** A default-deny host firewall that does not allow the cloud platform endpoints and the management path cuts off SSH, the instance agents, DNS and time sync. Container runtimes and kube-proxy write their own iptables/nftables rules, which 'flush' controls remove.

**How:**

- Allow the management path before switching to default deny: SSH from the admin/bastion ranges (EC2 Instance Connect, Azure Bastion subnet, GCP IAP 35.235.240.0/20), or rely on SSM Session Manager / Azure Run Command / serial console.
- Allow outbound to the platform endpoints (see the endpoint table in cloud/README.md): instance metadata 169.254.169.254, DHCP (UDP 67/68), DNS and NTP.
- AWS: also 169.254.169.123 (time), 169.254.169.253 (DNS) and HTTPS to SSM/CloudWatch endpoints. Azure: 168.63.129.16 (WireServer: agent, DNS, health probes; TCP 80/32526, UDP/TCP 53). GCP: health-check ranges 35.191.0.0/16 and 130.211.0.0/22 inbound for load balancers.
- Container hosts: do not flush rules managed by Docker/kube-proxy/the CNI; use the security group / NSG / VPC firewall plus Kubernetes network policies, and record the exception.
- Security groups, NSGs and VPC firewall rules are the first network layer; the host firewall is defence in depth, not a replacement.

Matches 386 recommendations in 46 benchmarks.

### Time synchronization server

<a id="time-sync"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Each cloud provides a local, highly available time source; CIS asks for an 'authorized' server.

**How:**

- AWS: Amazon Time Sync Service `server 169.254.169.123 prefer iburst` (IPv6 fd00:ec2::123); on instances with the PTP hardware clock add `refclock PHC /dev/ptp0 poll 0 delay 0.000010 prefer` (CIS AL2023 mentions this). Amazon Linux ships this by default.
- Azure: use the host clock through PTP: `refclock PHC /dev/ptp_hyperv poll 3 dpoll -2 offset 0` (Azure images ship it); NTP servers as a second source.
- Google Cloud: `server metadata.google.internal iburst` (169.254.169.254).
- Put the provider source in the authorized-timeserver list the CIS audit checks.

Matches 89 recommendations in 46 benchmarks.

### sshd settings and cloud-init

<a id="sshd-config"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** cloud-init writes sshd settings at first boot (e.g. /etc/ssh/sshd_config.d/50-cloud-init.conf with PasswordAuthentication) and sshd uses the first value it reads for a keyword, so a CIS value written later in the files is ignored.

**How:**

- Write the CIS sshd settings to a drop-in that is read first, e.g. `/etc/ssh/sshd_config.d/00-cis.conf` (the `Include` line must be at the top of sshd_config), or above the Include line; check the effective value with `sshd -T`.
- Set the matching cloud-init options so they do not fight the hardening: `ssh_pwauth: false`, `disable_root: true`.
- Keep the provider login paths working: EC2 Instance Connect and GCP OS Login add an `AuthorizedKeysCommand`; Azure and GCP agents manage `authorized_keys`.

Matches 713 recommendations in 45 benchmarks.

### sshd AllowUsers / AllowGroups

<a id="sshd-access"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** The cloud creates the login users: ec2-user / ubuntu / admin on AWS, the admin user chosen at creation on Azure, users from metadata SSH keys or OS Login on Google Cloud. A list that leaves them out locks everyone out.

**How:**

- Prefer `AllowGroups` with a group that the provisioning adds users to, and add the default user to it in the image or with cloud-init (`groups:`).
- AWS: include the AMI default user and `ssm-user` is not needed (Session Manager does not use sshd). Azure: include the deployment admin user / the Microsoft Entra login groups. Google Cloud: include `google-sudoers` members or the OS Login users.
- Test from a second session before closing the first one; keep the serial console as a recovery path.

Matches 42 recommendations in 42 benchmarks.

### SSH port forwarding

<a id="sshd-forwarding"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Is an SSH bastion/jump host or needs SSH port forwarding (ProxyJump, IDE remote) (`cis_ssh_forwarding_needed: true`)

**Why:** Bastion/jump hosts (ProxyJump uses TCP forwarding), database tunnels and IDE remote sessions need forwarding. SSM Session Manager port forwarding and GCP IAP TCP forwarding do not use sshd forwarding.

**How:**

- Bastions: allow forwarding only there (a `Match Group` block) and record the exception; elsewhere apply as written. Consider replacing bastions with SSM Session Manager, Azure Bastion or IAP.

Matches 32 recommendations in 32 benchmarks.

### SSH host key files

<a id="ssh-host-keys"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** cloud-init deletes and regenerates SSH host keys on the first boot of every instance, so permissions set in the image are not what the running instance has.

**How:**

- Re-apply and audit these controls after first boot (Ansible from user-data, SSM State Manager, Azure Machine Configuration, GCP OS Config), not only at image build.

Matches 67 recommendations in 34 benchmarks.

### sudo password requirement (NOPASSWD)

<a id="sudo-password"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Admins log in with SSH keys only and have no password (the cloud default) (`cis_admins_have_passwords: false`)

**Why:** Cloud default users log in with SSH keys, have no password and get passwordless sudo from the platform: /etc/sudoers.d/90-cloud-init-users (ec2-user, ubuntu, ...), /etc/sudoers.d/ssm-agent-users (SSM Session Manager), the google-sudoers group / OS Login admin role. Removing NOPASSWD leaves nobody able to use sudo, and Ansible `become` fails.

**How:**

- Either give the admin accounts passwords (stored in Secrets Manager / Key Vault / Secret Manager) and pass them to Ansible as `ansible_become_password`, then remove NOPASSWD;
- or keep NOPASSWD for one automation/admin group, remove it everywhere else, and record the exception. Do this in the image and re-check after first boot, because cloud-init writes its sudoers file when it creates the user.

Matches 33 recommendations in 28 benchmarks.

### Password expiry and inactivity for key-only cloud users

<a id="password-aging"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** cloud-init and the guest agents create users with useradd, so they get PASS_MAX_DAYS and the inactivity lock from login.defs / useradd defaults. When that (unused) password ages out, PAM's account check refuses or forces a password change even for SSH-key logins (CIS AL2023 notes this for ec2-user).

**How:**

- Apply the policy to accounts that have passwords. For key-only users keep the password field locked (`!` or `*`) and clear the aging: `chage -M 99999 -I -1 <user>`; the CIS audit only checks accounts with a password hash.
- Or give these users passwords and include them in normal rotation.

Matches 101 recommendations in 45 benchmarks.

### Root password, single-user mode and bootloader password

<a id="root-recovery"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud images ship with root locked; the serial console (EC2 Serial Console, Azure Serial Console, GCP serial port) is the recovery path, and emergency mode then needs the root password and GRUB editing needs the bootloader password.

**How:**

- Generate a unique root and GRUB password per image or instance, store them in Secrets Manager / Key Vault / Secret Manager, and document the break-glass procedure.
- Keep the provider console arguments on the kernel command line (e.g. console=ttyS0) when editing GRUB.

Matches 76 recommendations in 45 benchmarks.

### Kernel boot parameters (audit=1, audit_backlog_limit, SELinux/AppArmor, ...)

<a id="kernel-cmdline"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud images add their own kernel arguments, and Ubuntu cloud images override GRUB_CMDLINE_LINUX_DEFAULT from /etc/default/grub.d/50-cloudimg-settings.cfg, so edits to /etc/default/grub alone have no effect there.

**How:**

- RHEL family / Amazon Linux: `grubby --update-kernel ALL --args 'audit=1 audit_backlog_limit=8192'`.
- Ubuntu/Debian cloud images: add a later file, e.g. /etc/default/grub.d/99-cis.cfg that appends to `GRUB_CMDLINE_LINUX`, then `update-grub`; keep the console arguments.
- Reboot and check /proc/cmdline. Bake it into the image so every instance boots with it.

Matches 118 recommendations in 43 benchmarks.

### auditd action when the disk is full

<a id="audit-disk-full"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** `single` or `halt` on a full audit disk makes a cloud instance unreachable or stopped (an Auto Scaling group then replaces it), and `keep_logs` fills the disk.

**How:**

- Give /var/log/audit its own volume (see separate-volumes), alarm on its free space, and ship audit logs off the instance (CloudWatch agent, Azure Monitor Agent, Google Ops Agent, or rsyslog/audisp-remote).
- Then decide per risk: keep the CIS values (accepting the outage) or use `SYSLOG`/`SUSPEND` with alerting, and record the decision.

Matches 131 recommendations in 45 benchmarks.

### Remote log host / log off-loading

<a id="remote-logging"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** On cloud the usual collector is the provider's log service, which CIS checks do not recognise.

**How:**

- Either point rsyslog / systemd-journal-upload / audisp at your central collector (as CIS checks), or use CloudWatch agent / Azure Monitor Agent / Google Ops Agent and record it as the compensating control.
- Allow the collector endpoint in the host firewall.

Matches 142 recommendations in 45 benchmarks.

### AIDE file integrity

<a id="aide"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** A database built in the image does not match the instance after cloud-init and the agents change files on first boot; agent updates then raise alerts every day.

**How:**

- Initialise the database after first boot (or re-baseline it) and exclude paths the platform changes: /var/lib/cloud, /var/log, /var/lib/amazon/ssm, /var/lib/waagent, /var/lib/google, /etc/sudoers.d/90-cloud-init-users.
- Run the check off-peak: on burstable instances (t3, B-series, e2) a full scan uses CPU credits. Send the report to your log service.

Matches 132 recommendations in 45 benchmarks.

### NFS client and rpcbind

<a id="nfs-client"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Mounts NFS shares (Amazon EFS, Azure Files NFS, Azure NetApp Files, Filestore) (`cis_uses_nfs: true`)

**Why:** Amazon EFS (amazon-efs-utils), Azure Files NFS / Azure NetApp Files and Filestore mounts need the NFS client package; NFSv3 mounts (some Filestore and NetApp volumes) also need rpcbind for locking.

**How:**

- NFS clients: keep nfs-utils / nfs-common and mask only `nfs-server`; keep rpcbind only for NFSv3 mounts. Other servers: apply as written.

Matches 49 recommendations in 43 benchmarks.

### TCP wrappers (/etc/hosts.allow, /etc/hosts.deny)

<a id="tcp-wrappers"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** `ALL: ALL` in hosts.deny blocks sshd (when built with libwrap) from every address not in hosts.allow, including the cloud management paths.

**How:**

- List the admin, bastion, EC2 Instance Connect, Azure Bastion and GCP IAP (35.235.240.0/20) ranges in hosts.allow before writing hosts.deny.

Matches 22 recommendations in 11 benchmarks.

### Unconfined services (SELinux)

<a id="mac-unconfined"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud agents (amazon-ssm-agent, waagent, google-guest-agent) run unconfined on most images.

**How:**

- Review and record them as accepted, or confine them (AWS publishes an SELinux policy for the SSM agent, see CIS AL2023).

Matches 20 recommendations in 20 benchmarks.

### FIPS mode

<a id="fips"></a>AWS: **Image/launch** · Azure: **Image/launch** · Google Cloud: **Image/launch**

**Why:** FIPS mode must be enabled before keys are generated and needs a reboot.

**How:**

- Use the provider's FIPS images or enable FIPS at image build (`fips-mode-setup --enable`, reboot), then use the provider's FIPS endpoints for API calls.

Matches 7 recommendations in 7 benchmarks.

### Account lockout that includes root

<a id="faillock-root"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** On a cloud VM the serial console root login is the last recovery path; locking root after failed attempts can block it.

**How:**

- Set `root_unlock_time` (e.g. 60 s) and keep the root password in the secret store.

Matches 22 recommendations in 20 benchmarks.

### Smart card / multifactor login (STIG)

<a id="mfa-smartcard"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud VMs have no smart card reader on a console; administrators reach them over SSH, the agent shell or the serial console.

**How:**

- Put the multifactor step in front of the VM: IAM Identity Center/IAM with MFA for SSM Session Manager and EC2 Instance Connect, Microsoft Entra ID login with MFA (Conditional Access) on Azure, OS Login with 2-step verification on Google Cloud; or SSH certificates from a CA that requires MFA.
- Install the PIV/PKCS#11 packages only where users really sign in with smart cards (VDI), and record the compensating control elsewhere.

Matches 29 recommendations in 8 benchmarks.

### Hardware that cloud VMs do not have

<a id="no-hardware"></a>AWS: **N/A** · Azure: **N/A** · Google Cloud: **N/A**

**Why:** Cloud VMs have no Wi-Fi, Bluetooth or USB devices and server images have no desktop.

**How:**

- Harmless to apply; the audit passes because the component is absent.

Matches 397 recommendations in 45 benchmarks.

### Not applicable on cloud (CIS note)

<a id="cis-cloud-na"></a>AWS: **N/A** · Azure: **N/A** · Google Cloud: **N/A**

**Why:** The benchmark itself marks the control Not Applicable when the cloud provides one highly available DNS address.

**How:**

- Use the provider resolver (AWS VPC+2 / 169.254.169.253, Azure 168.63.129.16, GCP 169.254.169.254).

Matches 1 recommendations in 1 benchmarks.

## Windows Server rules

### Deny network / RDP logon to local accounts

<a id="win-deny-local-accounts"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Windows VM is not joined to an AD domain (workgroup / stand-alone) (`cis_domain_joined: false`)

**Why:** On a workgroup VM every administrator is a local account, so this blocks RDP and network logons (WinRM, SMB admin shares). CIS's own caution: a standalone or cloud-hosted (Azure) system configured this way cannot be administered remotely.

**How:**

- Non-domain-joined VMs: use the CIS Stand-alone benchmark for these settings (it has no 'Local account' entry), or leave 'Local account' out and record the exception.
- Domain-joined VMs (AWS Managed Microsoft AD, Microsoft Entra Domain Services, Managed Microsoft AD on GCP): apply as written.

Matches 51 recommendations in 25 benchmarks.

### Built-in Administrator account disabled

<a id="win-admin-disabled"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Apply**

**When it conflicts:** Windows VM is not joined to an AD domain (workgroup / stand-alone) (`cis_domain_joined: false`)

**Why:** AWS: the launch password ('Get Windows password') belongs to the built-in Administrator, and EC2Launch enables that account when an instance starts from a Sysprep'd AMI (EC2Launch v2 unattend.xml runs `net user Administrator /ACTIVE:YES`; EC2Launch v1 sets the password with `/ACTIVE:YES`). The CIS policy then disables it again at the next Group Policy refresh, leaving a workgroup VM with no administrator. Google Cloud: the built-in Administrator is already disabled by default; access uses accounts created by `reset-windows-password`.

**How:**

- AWS (workgroup VMs): create and test another administrator first (user data or Ansible), store its password in Secrets Manager, then apply. Recovery: SSM Run Command, or EC2Rescue through Systems Manager, which can re-enable the local Administrator.
- Azure (workgroup VMs): VMAccess 'Reset password' enables a disabled account and can add a new local admin, so it remains the recovery path (not on domain controllers).
- Google Cloud: apply as written; it is the image default.
- Domain-joined VMs: apply as written.

**Sources:** [AWS: Create an AMI using Windows Sysprep with EC2Launch v2 (unattend.xml commands)](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/sysprep-using-ec2launchv2.html) · [AWS: Reset the Windows admin password with EC2Launch v2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ResettingAdminPassword_EC2Launchv2.html) · [Microsoft: Reset Remote Desktop Services or its administrator password in a Windows VM](https://learn.microsoft.com/en-us/troubleshoot/azure/virtual-machines/windows/reset-rdp) · [Google Cloud: Manage accounts and credentials on Windows VMs](https://cloud.google.com/compute/docs/instances/windows/generating-credentials)

Matches 15 recommendations in 15 benchmarks.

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

Matches 33 recommendations in 33 benchmarks.

### Firewall: ignore locally created rules

<a id="win-firewall-local-rules"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** With 'Apply local firewall rules = No' only rules delivered by policy count; rules created on the VM (RDP, the WinRM listener for Ansible, OpenSSH, agent rules) are ignored. A non-domain cloud VM usually has its network in the Public profile.

**How:**

- Define the RDP / WinRM (5986) / SSH and agent rules in the same policy (GPO or local security policy import) before applying; check the profile with `Get-NetConnectionProfile`.

Matches 52 recommendations in 28 benchmarks.

### Firewall on, inbound blocked

<a id="win-firewall-inbound"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Block-by-default needs explicit allow rules for the management path and the platform endpoints.

**How:**

- Allow RDP/WinRM/SSH only from the admin/bastion ranges (or use SSM / Azure Run Command / IAP), and outbound to 169.254.169.254 (metadata); Azure also 168.63.129.16 (VM agent).
- Security groups / NSGs / VPC firewall rules remain the first layer.

Matches 187 recommendations in 33 benchmarks.

### WinRM service management and remote shell disabled

<a id="win-winrm-off"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Managed with Ansible over WinRM (`ansible_connection: winrm`)

**Why:** Ansible's WinRM connection uses the WinRM service and the remote shell (WinRS); both settings stop it.

**How:**

- Manage these VMs with Ansible over OpenSSH, or through AWS SSM / Azure Run Command, then apply as written; otherwise record the exception for the Ansible management hosts only.

Matches 51 recommendations in 27 benchmarks.

### WinRM authentication and encryption

<a id="win-winrm-auth"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Basic authentication and unencrypted traffic are turned off.

**How:**

- Ansible: use an HTTPS listener (5986) with NTLM, Kerberos or certificate authentication (`ansible_winrm_transport: ntlm|kerberos|certificate`), not Basic over HTTP.

Matches 155 recommendations in 31 benchmarks.

### Remote Desktop disabled

<a id="win-rdp-off"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Administrators need RDP (direct, Fleet Manager, Azure Bastion, IAP) (`cis_rdp_needed: true`)

**Why:** AWS Fleet Manager RDP, Azure Bastion and IAP Desktop all use RDP.

**How:**

- Keep RDP where it is the admin path (restricted by security group / NSG), or move to SSM Session Manager / Azure Run Command / PowerShell over SSH and apply as written.

Matches 2 recommendations in 1 benchmarks.

### Virtualization-based security, Credential Guard, TPM

<a id="win-vbs"></a>AWS: **Image/launch** · Azure: **Image/launch** · Google Cloud: **Image/launch**

**Why:** VBS needs UEFI, Secure Boot and a virtual TPM. The CIS text notes Credential Guard and Device Guard were not supported on Azure IaaS VMs when it was written.

**How:**

- Choose VM types that provide them: AWS UEFI Secure Boot + NitroTPM instances, Azure Trusted Launch (Gen2) VMs, GCP Shielded VMs; enable them when the instance is created.
- Where the platform cannot provide them, record the controls (NG profile) as not achievable.

Matches 97 recommendations in 14 benchmarks.

### Disable IPv6 (DisabledComponents 0xff)

<a id="win-ipv6-disable"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Uses IPv6 (dual-stack or IPv6-only subnet) (`cis_ipv6_enabled: true`)

**Why:** Dual-stack and IPv6-only subnets and the IPv6 metadata endpoint need IPv6.

**How:**

- Apply only on IPv4-only VMs.

Matches 29 recommendations in 29 benchmarks.

### Windows time source

<a id="win-time"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Each cloud provides the time source.

**How:**

- AWS: 169.254.169.123 (EC2Launch sets it). Azure: the Hyper-V time provider (VMICTimeProvider) plus time.windows.com. GCP: metadata.google.internal. Domain members: NT5DS (domain hierarchy) as CIS says.

Matches 33 recommendations in 29 benchmarks.

### Automatic Updates schedule

<a id="win-updates"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** A daily Windows Update schedule competes with the cloud patch service and its maintenance windows and reboots.

**How:**

- Use one orchestrator: AWS Systems Manager Patch Manager, Azure Update Manager or GCP VM Manager OS patch management, and set Automatic Updates to match it (record the deviation).

Matches 103 recommendations in 32 benchmarks.

### LAPS

<a id="win-laps"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Windows VM is not joined to an AD domain (workgroup / stand-alone) (`cis_domain_joined: false`)

**Why:** CIS notes that Windows LAPS does not support standalone computers: they must be joined to AD or Microsoft Entra ID.

**How:**

- Domain/Entra-joined VMs: apply. Workgroup VMs: rotate the local admin password with the cloud (EC2Launch + Secrets Manager rotation, Azure Key Vault, GCP Secret Manager) and record it as the compensating control.

Matches 132 recommendations in 23 benchmarks.

### No stored network credentials

<a id="win-stored-creds"></a>AWS: **Conditional** · Azure: **Conditional** · Google Cloud: **Conditional**

**When it conflicts:** Stores network credentials (cmdkey for Azure Files, scheduled tasks) (`cis_stored_network_credentials: true`)

**Why:** Persistent Azure Files mounts store the storage key with cmdkey, and scheduled tasks may store credentials; this setting blocks both.

**How:**

- Use identity-based access (AD/Entra Kerberos for Azure Files, gMSA for tasks) and apply as written; otherwise record the exception.

Matches 30 recommendations in 30 benchmarks.

### Account lockout including the Administrator

<a id="win-lockout"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** An internet-exposed RDP port lets anyone lock the only admin account.

**How:**

- Do not expose RDP to the internet (Bastion / Fleet Manager / IAP, security groups); keep a break-glass path (SSM Run Command, Azure Run Command, serial console SAC).

Matches 53 recommendations in 33 benchmarks.

### PowerShell transcription and script block logging

<a id="win-ps-logging"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Cloud agents run PowerShell (EC2Launch user data, SSM Run Command, Azure Run Command and extensions); their scripts and any secrets in them end up in the logs.

**How:**

- Write transcripts to a protected folder, forward them to the log service, and keep secrets out of user data and Run Command parameters.

Matches 35 recommendations in 20 benchmarks.

### Hardware that cloud VMs do not have

<a id="win-no-hardware"></a>AWS: **N/A** · Azure: **N/A** · Google Cloud: **N/A**

**Why:** Cloud VMs do not sleep and have no camera, Bluetooth or removable drives.

**How:**

- Harmless to apply.

Matches 203 recommendations in 34 benchmarks.

## Benchmarks

Recommendations needing attention = everything except *Apply*.

| OS | Benchmark | Recommendations | Need attention (AWS / Azure / GCP) | Skip on |
|---|---|---|---|---|
| Amazon Linux | [CIS Amazon Linux 2014.09-2015.03 v1.1.0](Amazon-Linux/CIS_Amazon_Linux_2014.09-2015.03_Benchmark_v1.1.0_ARCHIVE.md) | 202 | 46 / 47 / 46 | Azure |
| Amazon Linux | [CIS Amazon Linux 2014.09 Benchmark v1.0.0](Amazon-Linux/CIS_Amazon_Linux_2014.09_Benchmark_v1.0.0.md) | 202 | 46 / 47 / 46 | Azure |
| Amazon Linux | [CIS Amazon Linux 2023 Benchmark v2.0.0](Amazon-Linux/CIS_Amazon_Linux_2023_Benchmark_v2.0.0.md) | 342 | 96 / 97 / 96 | Azure |
| Amazon Linux | [CIS Amazon Linux 2 Benchmark v4.0.0](Amazon-Linux/CIS_Amazon_Linux_2_Benchmark_v4.0.0.md) | 287 | 86 / 87 / 86 | Azure |
| Amazon Linux | [CIS Amazon Linux 2 STIG Benchmark v2.0.0](Amazon-Linux/CIS_Amazon_Linux_2_STIG_Benchmark_v2.0.0.md) | 380 | 119 / 120 / 119 | Azure |
| Amazon Linux | [CIS Amazon Linux 2 STIG Benchmark v2.0.1](Amazon-Linux/CIS_Amazon_Linux_2_STIG_Benchmark_v2.0.1.md) | 380 | 119 / 120 / 119 | Azure |
| Amazon Linux | [CIS Amazon Linux Benchmark v2.0.0](Amazon-Linux/CIS_Amazon_Linux_Benchmark_v2.0.0_ARCHIVE.md) | 215 | 57 / 58 / 57 | Azure |
| Amazon Linux | [CIS Amazon Linux Benchmark v2.1.0](Amazon-Linux/CIS_Amazon_Linux_Benchmark_v2.1.0_ARCHIVE.md) | 216 | 57 / 58 / 57 | Azure |
| Bottlerocket | [CIS Bottlerocket Benchmark v1.0.0](Bottlerocket/CIS_BottleRocket_Benchmark_V1.0.0_PDF.md) | 28 | 7 / 8 / 7 | Azure |
| Debian Linux | [CIS Debian Linux 10 Benchmark v1.0.0](Debian-Linux/CIS_Debian_Linux_10_Benchmark_v1.0.0_ARCHIVE.md) | 235 | 78 / 79 / 78 | Azure |
| Debian Linux | [CIS Debian Linux 10 Benchmark v2.0.0](Debian-Linux/CIS_Debian_Linux_10_Benchmark_v2.0.0_ARCHIVE.md) | 285 | 101 / 102 / 101 | Azure |
| Debian Linux | [CIS Debian Linux 11 Benchmark v1.0.0](Debian-Linux/CIS_Debian_Linux_11_Benchmark_v1.0.0_ARCHIVE.md) | 279 | 100 / 101 / 100 | Azure |
| Debian Linux | [CIS Debian Linux 11 Benchmark v2.0.0](Debian-Linux/CIS_Debian_Linux_11_Benchmark_v2.0.0.md) | 300 | 106 / 107 / 106 | Azure |
| Debian Linux | [CIS Debian Linux 11 STIG Benchmark v1.0.0](Debian-Linux/CIS_Debian_Linux_11_STIG_Benchmark_v1.0.0_FINAL_UPDATE.md) | 387 | 116 / 117 / 116 | Azure |
| Debian Linux | [CIS Debian Linux 12 Benchmark v2.0.0](Debian-Linux/CIS_Debian_Linux_12_Benchmark_v2.0.0.md) | 333 | 91 / 92 / 91 | Azure |
| Debian Linux | [CIS Debian Linux 13 Benchmark v1.1.0](Debian-Linux/CIS_Debian_Linux_13_Benchmark_v1.1.0.md) | 350 | 90 / 91 / 90 | Azure |
| Debian Linux | [CIS Debian Linux 9 Benchmark v1.0.1](Debian-Linux/CIS_Debian_Linux_9_Benchmark_v1.0.1_ARCHIVE.md) | 218 | 67 / 68 / 67 | Azure |
| Microsoft Windows Server | [CIS Azure Compute Microsoft Windows Server 2019 Benchmark v1.0.0](Microsoft-Windows-Server/CIS_Azure_Compute_Microsoft_Windows_Server_2019_Benchmark_v1.0.0.-ARCHIVE.md) | 250 | 22 / 22 / 21 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2003 Benchmark [imported] v3.1.0](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2003_Benchmark_imported_v3.1.0_ARCHIVE.md) | 220 | 8 / 8 / 7 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2008 (non-R2) Benchmark v3.3.0](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2008_(non-R2)_Benchmark_v3.3.0_ARCHIVE.md) | 317 | 36 / 36 / 34 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2008 R2 Benchmark v3.2.0](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2008_R2_Benchmark_v3.2.0_ARCHIVE.md) | 327 | 35 / 35 / 33 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2008 R2 Benchmark v3.3.0](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2008_R2_Benchmark_v3.3.0_ARCHIVE.md) | 336 | 37 / 37 / 35 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2008 (non-R2) Benchmark v3.0.0](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2008_non-R2_Benchmark_v3.0.0.md) | 293 | 32 / 32 / 30 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2012 (non-R2) Benchmark v2.4.0](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2012_(non-R2)_Benchmark_v2.4.0_ARCHIVE.md) | 354 | 38 / 38 / 36 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2012 (non-R2) Benchmark v3.0.0](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2012_(non-R2)_Benchmark_v3.0.0_ARCHIVE.md) | 355 | 39 / 39 / 38 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2012 v 1.0.0 0 1 - 3 1 - 2013](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2012_Benchmark_v1.0.0_ARCHIVE.md) | 245 | 9 / 9 / 8 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2012 R2 v1.0.0](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2012_R2_Benchmark_v1.0.0.md) | 215 | 17 / 17 / 16 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2012 R2 v1.1.0](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2012_R2_Benchmark_v1.1.0.md) | 238 | 22 / 22 / 21 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2012 R2 v2.0.0](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2012_R2_Benchmark_v2.0.0.md) | 301 | 28 / 28 / 26 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2012 R2 v2.1.0](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2012_R2_Benchmark_v2.1.0.md) | 309 | 32 / 32 / 30 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2012 R2 Benchmark v2.2.0](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2012_R2_Benchmark_v2.2.0.md) | 318 | 34 / 34 / 32 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2012 R2 Benchmark v2.2.1](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2012_R2_Benchmark_v2.2.1_ARCHIVE.md) | 321 | 35 / 35 / 33 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2012 R2 Benchmark v2.3.0](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2012_R2_Benchmark_v2.3.0_ARCHIVE.md) | 329 | 35 / 35 / 33 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2012 R2 Benchmark v2.4.0](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2012_R2_Benchmark_v2.4.0_ARCHIVE.md) | 348 | 37 / 37 / 35 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2012 R2 Benchmark v2.5.0](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2012_R2_Benchmark_v2.5.0_ARCHIVE.md) | 354 | 37 / 37 / 35 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2012 R2 Benchmark v2.6.0](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2012_R2_Benchmark_v2.6.0_ARCHIVE.md) | 359 | 39 / 39 / 37 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2012 R2 Benchmark v3.0.0](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2012_R2_Benchmark_v3.0.0_ARCHIVE.md) | 363 | 40 / 40 / 39 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2012 (non-R2) Benchmark v2.0.0](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2012_non-R2_Benchmark_v2.0.0.md) | 312 | 33 / 33 / 31 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2016 Benchmark v4.0.0](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2016_Benchmark_v4.0.0.md) | 422 | 49 / 49 / 48 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2016 STIG Benchmark v3.0.0](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2016_STIG_Benchmark_v3.0.0.md) | 521 | 55 / 55 / 54 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2019 Benchmark v5.0.1](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2019_Benchmark_v5.0.1.md) | 400 | 51 / 51 / 50 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2019 STIG Benchmark v3.0.0](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2019_STIG_Benchmark_v3.0.0.md) | 528 | 57 / 57 / 56 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2019 Stand-alone v2.0.0](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2019_Stand-alone_v2.0.0.md) | 356 | 39 / 39 / 38 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2019 Stand-alone v4.0.0](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2019_Stand-alone_v4.0.0.md) | 363 | 42 / 42 / 41 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2022 Benchmark v5.1.0](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2022_Benchmark_v5.1.0.md) | 408 | 51 / 51 / 50 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2022 STIG Benchmark v1.0.0](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2022_STIG_Benchmark_v1.0.0-ARCHIVE.md) | 533 | 55 / 55 / 54 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2022 STIG Benchmark v2.0.0](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2022_STIG_Benchmark_v2.0.0.md) | 540 | 58 / 58 / 57 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2022 Stand-alone Benchmark v2.0.0](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2022_Stand-alone_Benchmark_v2.0.0.md) | 342 | 36 / 36 / 35 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2022 Stand-alone Benchmark v2.0.1](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2022_Stand-alone_Benchmark_v2.0.1.md) | 342 | 36 / 36 / 35 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2025 Benchmark v2.1.1](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2025_Benchmark_v2.1.1.md) | 428 | 51 / 51 / 50 | - |
| Microsoft Windows Server | [CIS Microsoft Windows Server 2025 Stand-alone v2.0.0](Microsoft-Windows-Server/CIS_Microsoft_Windows_Server_2025_Stand-alone_v2.0.0.md) | 361 | 36 / 36 / 35 | - |
| Red Hat Enterprise Linux | [CIS Red Hat Enterprise Linux 10 Benchmark v1.0.1](Red-Hat-Enterprise-Linux/CIS_Red_Hat_Enterprise_Linux_10_Benchmark_v1.0.1.md) | 328 | 92 / 93 / 92 | Azure |
| Red Hat Enterprise Linux | [CIS Red Hat Enterprise Linux 8 Benchmark v4.0.0](Red-Hat-Enterprise-Linux/CIS_Red_Hat_Enterprise_Linux_8_Benchmark_v4.0.0.md) | 322 | 94 / 95 / 94 | Azure |
| Red Hat Enterprise Linux | [CIS Red Hat Enterprise Linux 8 STIG Benchmark v2.0.0](Red-Hat-Enterprise-Linux/CIS_Red_Hat_Enterprise_Linux_8_STIG_Benchmark_v2.0.0.md) | 556 | 157 / 158 / 157 | Azure |
| Red Hat Enterprise Linux | [CIS Red Hat Enterprise Linux 9 Benchmark v3.0.0](Red-Hat-Enterprise-Linux/CIS_Red_Hat_Enterprise_Linux_9_Benchmark_v3.0.0.md) | 352 | 96 / 97 / 96 | Azure |
| Red Hat Enterprise Linux | [CIS Red Hat Enterprise Linux 9 STIG Benchmark v1.0.0](Red-Hat-Enterprise-Linux/CIS_Red_Hat_Enterprise_Linux_9_STIG_Benchmark_v1.0.0.md) | 452 | 123 / 123 / 123 | - |
| Rocky Linux | [CIS Rocky Linux 10 Benchmark v1.0.0](Rocky-Linux/CIS_Rocky_Linux_10_Benchmark_v1.0.0.md) | 328 | 92 / 93 / 92 | Azure |
| Rocky Linux | [CIS Rocky Linux 8 Benchmark v3.0.0](Rocky-Linux/CIS_Rocky_Linux_8_Benchmark_v3.0.0.md) | 322 | 94 / 95 / 94 | Azure |
| Rocky Linux | [CIS Rocky Linux 9 Benchmark v3.0.0](Rocky-Linux/CIS_Rocky_Linux_9_Benchmark_v3.0.0.md) | 352 | 96 / 97 / 96 | Azure |
| SUSE Linux Enterprise Server | [CIS SUSE Linux Enterprise 11 Benchmark v2.1.1](SUSE-Linux-Enterprise-Server/CIS_SUSE_Linux_Enterprise_11_Benchmark_v2.1.1.md) | 222 | 63 / 64 / 63 | Azure |
| SUSE Linux Enterprise Server | [CIS SUSE Linux Enterprise 12 Benchmark v2.0.0](SUSE-Linux-Enterprise-Server/CIS_SUSE_Linux_Enterprise_12_Benchmark_v2.0.0.md) | 221 | 64 / 65 / 64 | Azure |
| SUSE Linux Enterprise Server | [CIS SUSE Linux Enterprise 12 Benchmark v3.0.0](SUSE-Linux-Enterprise-Server/CIS_SUSE_Linux_Enterprise_12_Benchmark_v3.0.0_ARCHIVE.md) | 214 | 70 / 71 / 70 | Azure |
| SUSE Linux Enterprise Server | [CIS SUSE Linux Enterprise 12 Benchmark v3.1.0](SUSE-Linux-Enterprise-Server/CIS_SUSE_Linux_Enterprise_12_Benchmark_v3.1.0_ARCHIVE.md) | 214 | 70 / 71 / 70 | Azure |
| SUSE Linux Enterprise Server | [CIS SUSE Linux Enterprise 12 Benchmark v3.2.0](SUSE-Linux-Enterprise-Server/CIS_SUSE_Linux_Enterprise_12_Benchmark_v3.2.0.md) | 214 | 73 / 74 / 73 | Azure |
| SUSE Linux Enterprise Server | [CIS SUSE Linux Enterprise 12 Benchmark v3.2.1](SUSE-Linux-Enterprise-Server/CIS_SUSE_Linux_Enterprise_12_Benchmark_v3.2.1.md) | 214 | 70 / 71 / 70 | Azure |
| SUSE Linux Enterprise Server | [CIS SUSE Linux Enterprise 15 Benchmark v3.0.0](SUSE-Linux-Enterprise-Server/CIS_SUSE_Linux_Enterprise_15_Benchmark_v3.0.0.md) | 325 | 91 / 92 / 91 | Azure |
| SUSE Linux Enterprise Server | [CIS SUSE Linux Enterprise 16 Benchmark v1.0.0](SUSE-Linux-Enterprise-Server/CIS_SUSE_Linux_Enterprise_16_Benchmark_v1.0.0.md) | 336 | 94 / 95 / 94 | Azure |
| SUSE Linux Enterprise Server | [CIS SUSE Linux Enterprise Server 12 v1.0.0](SUSE-Linux-Enterprise-Server/CIS_SUSE_Linux_Enterprise_Server_12_Benchmark_v1.0.0_ARCHIVE.md) | 193 | 45 / 46 / 45 | Azure |
| Ubuntu Linux | [CIS Ubuntu 12.04 LTS Server Benchmark v1.1.0](Ubuntu-Linux/CIS_Ubuntu_12.04_LTS_Server_Benchmark_v1.1.0_ARCHIVE.md) | 182 | 46 / 47 / 46 | Azure |
| Ubuntu Linux | [CIS Ubuntu Linux 14.04 LTS Benchmark v2.1.0](Ubuntu-Linux/CIS_Ubuntu_Linux_14.04_LTS_Benchmark_v2.1.0_ARCHIVE.md) | 220 | 61 / 62 / 61 | Azure |
| Ubuntu Linux | [CIS Ubuntu Linux 16.04 LTS Benchmark v2.0.0](Ubuntu-Linux/CIS_Ubuntu_Linux_16.04_LTS_Benchmark_v2.0.0_ARCHIVE.md) | 243 | 84 / 85 / 84 | Azure |
| Ubuntu Linux | [CIS Ubuntu Linux 18.04 LTS Benchmark v2.0.1](Ubuntu-Linux/CIS_Ubuntu_Linux_18.04_LTS_Benchmark_v2.0.1_ARCHIVE.md) | 241 | 80 / 81 / 80 | Azure |
| Ubuntu Linux | [CIS Ubuntu Linux 18.04 LTS Benchmark v2.2.0](Ubuntu-Linux/CIS_Ubuntu_Linux_18.04_LTS_Benchmark_v2.2.0.md) | 282 | 102 / 103 / 102 | Azure |
| Ubuntu Linux | [CIS Ubuntu Linux 20.04 LTS Benchmark v3.0.0](Ubuntu-Linux/CIS_Ubuntu_Linux_20.04_LTS_Benchmark_v3.0.0.md) | 313 | 106 / 107 / 106 | Azure |
| Ubuntu Linux | [CIS Ubuntu Linux 20.04 LTS STIG Benchmark v2.0.0](Ubuntu-Linux/CIS_Ubuntu_Linux_20.04_LTS_STIG_Benchmark_v2.0.0.md) | 389 | 117 / 118 / 117 | Azure |
| Ubuntu Linux | [CIS Ubuntu Linux 22.04 LTS Benchmark v3.0.0](Ubuntu-Linux/CIS_Ubuntu_Linux_22.04_LTS_Benchmark_v3.0.0.md) | 306 | 93 / 94 / 93 | Azure |
| Ubuntu Linux | [CIS Ubuntu Linux 22.04 LTS STIG Benchmark v1.0.0](Ubuntu-Linux/CIS_Ubuntu_Linux_22.04_LTS_STIG_Benchmark_v1.0.0.md) | 179 | 38 / 38 / 38 | - |
| Ubuntu Linux | [CIS Ubuntu Linux 24.04 LTS Benchmark v2.0.0](Ubuntu-Linux/CIS_Ubuntu_Linux_24.04_LTS_Benchmark_v2.0.0.md) | 332 | 91 / 92 / 91 | Azure |
| Ubuntu Linux | [CIS Ubuntu Linux 24.04 LTS STIG Benchmark v1.0.0](Ubuntu-Linux/CIS_Ubuntu_Linux_24.04_LTS_STIG_Benchmark_v1.0.0.md) | 188 | 41 / 41 / 41 | - |
| Ubuntu Linux | [CIS Ubuntu Linux 26.04 LTS Benchmark v1.0.0](Ubuntu-Linux/CIS_Ubuntu_Linux_26.04_LTS_Benchmark_v1.0.0.md) | 350 | 90 / 91 / 90 | Azure |
