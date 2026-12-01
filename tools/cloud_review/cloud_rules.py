"""
Cloud rules: which CIS recommendations need different handling when the server
runs on AWS, Azure or Google Cloud, and how to implement them there.

Each rule matches recommendations by title (and, where useful, by the
`derived` facts of the extraction) and gives a status per cloud:

  APPLY         apply as written
  ADJUST        apply, with the cloud-specific settings or method in `how`
  CONDITIONAL   apply unless the workload condition in `when` is true; then use `how`
  SKIP          do not apply on that cloud (it breaks a platform feature); use `how`
  IMAGE         do it when the image is built or the instance is launched
  NOT_RELEVANT  the hardware or component does not exist on cloud VMs; harmless to apply

The text is guidance for writing the Ansible roles; check it against your
provider's current documentation.
"""
from __future__ import annotations

CLOUDS = ("aws", "azure", "gcp")
CLOUD_NAMES = {"aws": "AWS", "azure": "Azure", "gcp": "Google Cloud"}
STATUS_ORDER = ["SKIP", "CONDITIONAL", "IMAGE", "ADJUST", "NOT_RELEVANT", "APPLY"]  # most to least severe
STATUS_TEXT = {
    "APPLY": "apply as written",
    "ADJUST": "apply with cloud-specific settings",
    "CONDITIONAL": "apply unless the workload condition is true",
    "SKIP": "do not apply on this cloud",
    "IMAGE": "do at image build / instance launch",
    "NOT_RELEVANT": "the hardware/component does not exist on cloud VMs; harmless to apply",
}

# Workload conditions -> Ansible variable that the roles will use.
CONDITIONS = {
    "container_host": ("Runs containers or Kubernetes (Docker, containerd, EKS/AKS/GKE nodes)",
                       "cis_container_host: true"),
    "routes_traffic": ("Routes or NATs traffic (NAT instance, VPN gateway, firewall appliance)",
                       "cis_routes_traffic: true"),
    "multi_nic": ("Has several network interfaces or asymmetric routing (secondary ENI / NIC)",
                  "cis_multi_nic: true"),
    "ipv6_enabled": ("Uses IPv6 (dual-stack or IPv6-only subnet)", "cis_ipv6_enabled: true"),
    "uefi_boot": ("Boots with UEFI, so /boot/efi is a vfat file system (check /sys/firmware/efi)",
                  "cis_uefi_boot: true"),
    "uses_snaps": ("Uses snaps (e.g. the amazon-ssm-agent snap on Ubuntu AMIs)", "cis_uses_snaps: true"),
    "uses_nfs": ("Mounts NFS shares (Amazon EFS, Azure Files NFS, Azure NetApp Files, Filestore)",
                 "cis_uses_nfs: true"),
    "ssh_forwarding": ("Is an SSH bastion/jump host or needs SSH port forwarding (ProxyJump, IDE remote)",
                       "cis_ssh_forwarding_needed: true"),
    "key_only_admins": ("Admins log in with SSH keys only and have no password (the cloud default)",
                        "cis_admins_have_passwords: false"),
    "not_domain_joined": ("Windows VM is not joined to an AD domain (workgroup / stand-alone)",
                          "cis_domain_joined: false"),
    "ansible_winrm": ("Managed with Ansible over WinRM", "ansible_connection: winrm"),
    "rdp_needed": ("Administrators need RDP (direct, Fleet Manager, Azure Bastion, IAP)", "cis_rdp_needed: true"),
    "stored_net_creds": ("Stores network credentials (cmdkey for Azure Files, scheduled tasks)",
                         "cis_stored_network_credentials: true"),
}


def st(aws, azure=None, gcp=None):
    return {"aws": aws, "azure": azure or aws, "gcp": gcp or aws}


# --------------------------------------------------------------------------- #
# Linux
# --------------------------------------------------------------------------- #
LINUX_RULES = [
    {
        "id": "tmp-shm-mount",
        "name": "/tmp and /dev/shm mounts and their options",
        "title": r"(?<!/var)/tmp\b.*(partition|tmpfs|nodev|nosuid|noexec)|(nodev|nosuid|noexec)\b.*(?<!/var)/tmp\b"
                 r"|/dev/shm|/run/shm|separate partition (exists )?for /tmp",
        "status": st("ADJUST"),
        "why": "Cloud images have a single root volume, so /tmp is usually a directory on `/`, not a "
               "partition. /dev/shm is always a tmpfs mount.",
        "how": [
            "Mount /tmp as tmpfs with systemd: `systemctl enable tmp.mount` (copy it from "
            "/usr/share/systemd/tmp.mount on Debian/Ubuntu) and a drop-in "
            "`/etc/systemd/system/tmp.mount.d/options.conf` with "
            "`[Mount]` `Options=mode=1777,strictatime,nosuid,nodev,noexec,size=1G`. Check first with "
            "`findmnt /tmp`: some cloud images already mount /tmp as tmpfs and only need the options.",
            "tmpfs uses RAM: size it for small instances (t3.micro, B1s, e2-micro). For a large /tmp "
            "attach a data disk (EBS / Managed Disk / Persistent Disk) and mount it with `nofail`.",
            "/dev/shm: add `tmpfs /dev/shm tmpfs defaults,rw,nosuid,nodev,noexec,relatime 0 0` to "
            "/etc/fstab and `mount -o remount /dev/shm`.",
            "`noexec` on /tmp breaks installers and agents that run files from /tmp (the AWS CLI v2 "
            "installer, some vendor agents and package scriptlets): test them, and point them at another "
            "TMPDIR if needed. cloud-init user-data scripts run from /var/lib/cloud and are not affected.",
        ],
    },
    {
        "id": "separate-volumes",
        "name": "Separate partitions (/var, /var/tmp, /var/log, /var/log/audit, /home) and their options",
        "title": r"separate partition|separate file ?system|Create Separate Partition"
                 r"|(/var|/home)\b.*(nodev|nosuid|noexec)|(nodev|nosuid|noexec)\b.*(/var|/home)\b"
                 r"|non-root local partitions",
        "exclude": r"(?<!/var)/tmp\b(?!/)|/dev/shm|/run/shm",
        "status": st("IMAGE"),
        "why": "A running cloud instance has one root volume; the partitions cannot be created in place.",
        "how": [
            "Build the golden image with an LVM layout (Packer, EC2 Image Builder, Azure Image Builder, "
            "a GCP image pipeline): one volume group on the root disk with logical volumes for /var, "
            "/var/tmp, /var/log, /var/log/audit and /home, mounted with the CIS options "
            "(`nodev,nosuid,noexec` as each control says).",
            "Or attach data disks at launch and let cloud-init (`disk_setup`, `fs_setup`, `mounts`) "
            "create and mount them. Use UUID or LABEL in /etc/fstab (NVMe device names change on Nitro "
            "instances) and `nofail,x-systemd.device-timeout=10` so the instance still boots if a "
            "volume is missing.",
            "Azure: never use the temporary resource disk (/mnt, /dev/sdb1) for these paths, it is wiped "
            "on redeploy. GCP: use /dev/disk/by-id/google-<disk-name>.",
            "Size /var/log/audit for your retention and alarm on disk use (CloudWatch, Azure Monitor, "
            "Cloud Monitoring).",
        ],
    },
    {
        "id": "kmod-udf",
        "name": "udf kernel module (Azure provisioning)",
        "title": r"\budf\b",
        "kmod": ["udf"],
        "status": st("APPLY", "SKIP", "APPLY"),
        "why": "Azure delivers its provisioning data on a UDF-formatted virtual DVD; the CIS impact note "
               "itself says udf should not be disabled on Microsoft Azure.",
        "how": [
            "Azure: do not install `install udf /bin/false` / `blacklist udf`; record the exception. "
            "Applying it to a VM that is later captured as an image breaks provisioning of every VM "
            "created from that image.",
            "AWS and Google Cloud: apply as written.",
        ],
    },
    {
        "id": "kmod-vfat",
        "name": "FAT / vfat file systems (UEFI boot partition)",
        "title": r"\bFAT\b|\bvfat\b",
        "kmod": ["vfat", "fat", "msdos"],
        "status": st("CONDITIONAL"),
        "when": ["uefi_boot"],
        "why": "UEFI instances mount the EFI system partition (/boot/efi) as vfat: Graviton and UEFI AMIs "
               "on AWS, Gen2 VMs on Azure, all current images on Google Cloud. Blocking vfat stops "
               "/boot/efi from mounting and the instance boots into emergency mode.",
        "how": [
            "If `/sys/firmware/efi` exists: keep vfat available and limit it to /boot/efi (the newer CIS "
            "wording is 'is limited'); do not add `install vfat /bin/false`.",
            "BIOS-boot instances: apply as written.",
        ],
    },
    {
        "id": "kmod-squashfs",
        "name": "squashfs kernel module (snaps)",
        "title": r"squashfs",
        "kmod": ["squashfs"],
        "status": st("CONDITIONAL"),
        "when": ["uses_snaps"],
        "why": "Snaps are squashfs images. On Ubuntu cloud images the AWS SSM Agent (and other tools) are "
               "installed as snaps; blocking squashfs stops them from mounting.",
        "how": [
            "Check `snap list`. If snaps are in use keep squashfs and record the exception, or replace the "
            "snaps with .deb packages first (e.g. install amazon-ssm-agent from the .deb).",
            "Amazon Linux, RHEL, Rocky, SUSE, Debian without snaps: apply as written.",
        ],
    },
    {
        "id": "kmod-overlay",
        "name": "overlay / overlayfs kernel module (containers)",
        "title": r"overlay",
        "kmod": ["overlay", "overlayfs"],
        "status": st("CONDITIONAL"),
        "when": ["container_host"],
        "why": "Docker, containerd and Kubernetes nodes (EKS, AKS, GKE) store container layers on "
               "overlayfs.",
        "how": ["Container hosts: keep overlay and record the exception. Other servers: apply as written."],
    },
    {
        "id": "ip-forwarding",
        "name": "IP forwarding",
        "title": r"IP forwarding|ip_forward|\.forwarding\b|force_forwarding|packet forwarding",
        "status": st("CONDITIONAL"),
        "when": ["container_host", "routes_traffic"],
        "why": "Kubernetes and Docker networking, NAT instances and VPN/firewall appliances need "
               "net.ipv4.ip_forward=1 (and IPv6 forwarding for IPv6 pods).",
        "how": [
            "Container hosts and routing appliances: keep forwarding on and record the exception; the "
            "cloud's security groups / NSGs / VPC firewall rules and network policies carry the control.",
            "AWS: a NAT instance also needs source/destination check disabled on the ENI. "
            "Azure: IP forwarding must be enabled on the NIC. GCP: `canIpForward` on the instance.",
            "Other servers: apply as written.",
        ],
    },
    {
        "id": "rp-filter",
        "name": "Reverse path filtering",
        "title": r"reverse path|rp_filter",
        "status": st("CONDITIONAL"),
        "when": ["multi_nic", "container_host"],
        "why": "Strict mode (1) drops replies that arrive on a different interface than the route back: "
               "instances with secondary ENIs/NICs and asymmetric routes, and Kubernetes nodes (the AWS "
               "VPC CNI sets eth0 to loose mode, rp_filter=2).",
        "how": [
            "Multi-NIC instances and Kubernetes nodes: use loose mode `net.ipv4.conf.all.rp_filter = 2` "
            "(and the per-interface values the CNI sets); record that the CIS audit expects 1.",
            "Single-NIC servers: apply as written.",
        ],
    },
    {
        "id": "ipv6-ra",
        "name": "IPv6 router advertisements",
        "title": r"router advertisement|accept_ra",
        "status": st("CONDITIONAL"),
        "when": ["ipv6_enabled"],
        "why": "In cloud VPCs/VNets the IPv6 default route comes from router advertisements (CIS AL2023 "
               "notes that amazon-ec2-net-utils takes it from RAs); accept_ra=0 removes IPv6 routing.",
        "how": [
            "IPv6 in use: keep accept_ra on the cloud interfaces (or configure static IPv6 routes) and "
            "record the exception.",
            "IPv4-only subnets: apply as written.",
        ],
    },
    {
        "id": "ipv6-disable",
        "name": "Disable IPv6",
        "title": r"^(Disable IPv6|Ensure IPv6 is disabled)$|must disable IPv6|IPv6 (protocol )?is disabled",
        "status": st("CONDITIONAL"),
        "when": ["ipv6_enabled"],
        "why": "IPv6-only and dual-stack subnets, the EC2 IPv6 metadata endpoint (fd00:ec2::254) and "
               "IPv6 Kubernetes clusters need IPv6.",
        "how": ["Disable IPv6 only on IPv4-only workloads; prefer the newer CIS approach (identify IPv6 "
                "status and harden it rather than disable it)."],
    },
    {
        "id": "host-firewall",
        "name": "Host firewall policy (firewalld / nftables / iptables / ufw)",
        "title": r"default deny|drop all|default zone|zone target|loopback|outbound|established connections"
                 r"|open ports|services and ports|flushed|base chains|table exists|rules are (permanent|saved)"
                 r"|rate.limit|deny-all|incoming default|outgoing default|routed default|drops unnecessary"
                 r"|blocks ICMP|Firewall is active|firewalld\.service|Enable iptables|enabled and running"
                 r"|ufw service is enabled|nftables service is enabled|iptables is enabled|SuSEfirewall2 is active"
                 r"|unnecessary use of functions, ports|logs denied packets|enable and run the Uncomplicated"
                 r"|application firewall enabled|deny-all, allow-by-exception",
        "require": r"firewall|nftables|iptables|ip6tables|\bufw\b|chain|IPv[46] (default deny|loopback|outbound|firewall)",
        "status": st("ADJUST"),
        "why": "A default-deny host firewall that does not allow the cloud platform endpoints and the "
               "management path cuts off SSH, the instance agents, DNS and time sync. Container runtimes "
               "and kube-proxy write their own iptables/nftables rules, which 'flush' controls remove.",
        "how": [
            "Allow the management path before switching to default deny: SSH from the admin/bastion "
            "ranges (EC2 Instance Connect, Azure Bastion subnet, GCP IAP 35.235.240.0/20), or rely on "
            "SSM Session Manager / Azure Run Command / serial console.",
            "Allow outbound to the platform endpoints (see the endpoint table in cloud/README.md): "
            "instance metadata 169.254.169.254, DHCP (UDP 67/68), DNS and NTP.",
            "AWS: also 169.254.169.123 (time), 169.254.169.253 (DNS) and HTTPS to SSM/CloudWatch "
            "endpoints. Azure: 168.63.129.16 (WireServer: agent, DNS, health probes; TCP 80/32526, "
            "UDP/TCP 53). GCP: health-check ranges 35.191.0.0/16 and 130.211.0.0/22 inbound for load "
            "balancers.",
            "Container hosts: do not flush rules managed by Docker/kube-proxy/the CNI; use the security "
            "group / NSG / VPC firewall plus Kubernetes network policies, and record the exception.",
            "Security groups, NSGs and VPC firewall rules are the first network layer; the host firewall "
            "is defence in depth, not a replacement.",
        ],
    },
    {
        "id": "time-sync",
        "name": "Time synchronization server",
        "title": r"(chrony|ntp|timesyncd).*(configured|authorized|timeserver)|Configure Network Time"
                 r"|compar\w* internal information system clocks|synchronize internal information system clocks"
                 r"|authoritative time source",
        "exclude": r"run as|running as|user _chrony|access control|acting as a server|network management",
        "status": st("ADJUST"),
        "why": "Each cloud provides a local, highly available time source; CIS asks for an 'authorized' "
               "server.",
        "how": [
            "AWS: Amazon Time Sync Service `server 169.254.169.123 prefer iburst` (IPv6 fd00:ec2::123); "
            "on instances with the PTP hardware clock add `refclock PHC /dev/ptp0 poll 0 delay 0.000010 "
            "prefer` (CIS AL2023 mentions this). Amazon Linux ships this by default.",
            "Azure: use the host clock through PTP: `refclock PHC /dev/ptp_hyperv poll 3 dpoll -2 offset 0` "
            "(Azure images ship it); NTP servers as a second source.",
            "Google Cloud: `server metadata.google.internal iburst` (169.254.169.254).",
            "Put the provider source in the authorized-timeserver list the CIS audit checks.",
        ],
    },
    {
        "id": "sshd-config",
        "name": "sshd settings and cloud-init",
        "title": r"\bsshd?\b|\bSSH\b|OpenSSH",
        "exclude": r"(private|public) host key|access is (configured|limited)|AllowUsers|AllowGroups"
                   r"|DisableForwarding|AllowTcpForwarding|Limit Access via SSH|sshd_config|crypto policy"
                   r"|attempts to use|uses of the|audit ssh|is installed|is running|loaded and active|access to "
                   r"|key files|ssh-agent|ssh-keysign|is not installed|configuration file must|owned by"
                   r"|have SSH installed|SSH to protect|implement SSH|generate audit records",
        "status": st("ADJUST"),
        "why": "cloud-init writes sshd settings at first boot (e.g. /etc/ssh/sshd_config.d/50-cloud-init.conf "
               "with PasswordAuthentication) and sshd uses the first value it reads for a keyword, so a "
               "CIS value written later in the files is ignored.",
        "how": [
            "Write the CIS sshd settings to a drop-in that is read first, e.g. "
            "`/etc/ssh/sshd_config.d/00-cis.conf` (the `Include` line must be at the top of "
            "sshd_config), or above the Include line; check the effective value with `sshd -T`.",
            "Set the matching cloud-init options so they do not fight the hardening: "
            "`ssh_pwauth: false`, `disable_root: true`.",
            "Keep the provider login paths working: EC2 Instance Connect and GCP OS Login add an "
            "`AuthorizedKeysCommand`; Azure and GCP agents manage `authorized_keys`.",
        ],
    },
    {
        "id": "sshd-access",
        "name": "sshd AllowUsers / AllowGroups",
        "title": r"access is (configured|limited)|AllowUsers|AllowGroups|Limit Access via SSH|ssh access",
        "require": r"ssh",
        "status": st("ADJUST"),
        "why": "The cloud creates the login users: ec2-user / ubuntu / admin on AWS, the admin user chosen "
               "at creation on Azure, users from metadata SSH keys or OS Login on Google Cloud. A list "
               "that leaves them out locks everyone out.",
        "how": [
            "Prefer `AllowGroups` with a group that the provisioning adds users to, and add the default "
            "user to it in the image or with cloud-init (`groups:`).",
            "AWS: include the AMI default user and `ssm-user` is not needed (Session Manager does not use "
            "sshd). Azure: include the deployment admin user / the Microsoft Entra login groups. "
            "Google Cloud: include `google-sudoers` members or the OS Login users.",
            "Test from a second session before closing the first one; keep the serial console as a "
            "recovery path.",
        ],
    },
    {
        "id": "sshd-forwarding",
        "name": "SSH port forwarding",
        "title": r"DisableForwarding|AllowTcpForwarding",
        "status": st("CONDITIONAL"),
        "when": ["ssh_forwarding"],
        "why": "Bastion/jump hosts (ProxyJump uses TCP forwarding), database tunnels and IDE remote "
               "sessions need forwarding. SSM Session Manager port forwarding and GCP IAP TCP forwarding "
               "do not use sshd forwarding.",
        "how": ["Bastions: allow forwarding only there (a `Match Group` block) and record the exception; "
                "elsewhere apply as written. Consider replacing bastions with SSM Session Manager, Azure "
                "Bastion or IAP."],
    },
    {
        "id": "ssh-host-keys",
        "name": "SSH host key files",
        "title": r"(private|public) host key|SSH key files",
        "status": st("ADJUST"),
        "why": "cloud-init deletes and regenerates SSH host keys on the first boot of every instance, so "
               "permissions set in the image are not what the running instance has.",
        "how": ["Re-apply and audit these controls after first boot (Ansible from user-data, SSM State "
                "Manager, Azure Machine Configuration, GCP OS Config), not only at image build."],
    },
    {
        "id": "sudo-password",
        "name": "sudo password requirement (NOPASSWD)",
        "title": r"password for (privilege )?escalation|provide password|password required for privilege"
                 r"|invoking user's password|reauthenticate for privilege escalation",
        "status": st("CONDITIONAL"),
        "when": ["key_only_admins"],
        "why": "Cloud default users log in with SSH keys, have no password and get passwordless sudo from "
               "the platform: /etc/sudoers.d/90-cloud-init-users (ec2-user, ubuntu, ...), "
               "/etc/sudoers.d/ssm-agent-users (SSM Session Manager), the google-sudoers group / OS Login "
               "admin role. Removing NOPASSWD leaves nobody able to use sudo, and Ansible `become` fails.",
        "how": [
            "Either give the admin accounts passwords (stored in Secrets Manager / Key Vault / Secret "
            "Manager) and pass them to Ansible as `ansible_become_password`, then remove NOPASSWD;",
            "or keep NOPASSWD for one automation/admin group, remove it everywhere else, and record the "
            "exception. Do this in the image and re-check after first boot, because cloud-init writes "
            "its sudoers file when it creates the user.",
        ],
    },
    {
        "id": "password-aging",
        "name": "Password expiry and inactivity for key-only cloud users",
        "title": r"password expiration|Password Expiration Days|inactive password lock|Lock Inactive User"
                 r"|password expir.*(new users|existing)|maximum password lifetime|days of inactivity",
        "exclude": r"warning",
        "status": st("ADJUST"),
        "why": "cloud-init and the guest agents create users with useradd, so they get PASS_MAX_DAYS and "
               "the inactivity lock from login.defs / useradd defaults. When that (unused) password ages "
               "out, PAM's account check refuses or forces a password change even for SSH-key logins "
               "(CIS AL2023 notes this for ec2-user).",
        "how": [
            "Apply the policy to accounts that have passwords. For key-only users keep the password "
            "field locked (`!` or `*`) and clear the aging: `chage -M 99999 -I -1 <user>`; the CIS audit "
            "only checks accounts with a password hash.",
            "Or give these users passwords and include them in normal rotation.",
        ],
    },
    {
        "id": "root-recovery",
        "name": "Root password, single-user mode and bootloader password",
        "title": r"single.user (mode|and maintenance)|maintenance mode|emergency mode|root password is set"
                 r"|bootloader password|boot loader (superuser )?password|grub superusers|Set Boot Loader Password",
        "status": st("ADJUST"),
        "why": "Cloud images ship with root locked; the serial console (EC2 Serial Console, Azure Serial "
               "Console, GCP serial port) is the recovery path, and emergency mode then needs the root "
               "password and GRUB editing needs the bootloader password.",
        "how": [
            "Generate a unique root and GRUB password per image or instance, store them in Secrets "
            "Manager / Key Vault / Secret Manager, and document the break-glass procedure.",
            "Keep the provider console arguments on the kernel command line (e.g. console=ttyS0) when "
            "editing GRUB.",
        ],
    },
    {
        "id": "kernel-cmdline",
        "name": "Kernel boot parameters (audit=1, audit_backlog_limit, SELinux/AppArmor, ...)",
        "title": r"bootloader configuration|in the bootloader|audit_backlog_limit|prior to auditd"
                 r"|start prior to the audit daemon|GRUB 2 is configured|in /etc/grub\.conf|vsyscall"
                 r"|page poisoning|SLUB",
        "exclude": r"permissions|access to bootloader|password",
        "status": st("ADJUST"),
        "why": "Cloud images add their own kernel arguments, and Ubuntu cloud images override "
               "GRUB_CMDLINE_LINUX_DEFAULT from /etc/default/grub.d/50-cloudimg-settings.cfg, so edits to "
               "/etc/default/grub alone have no effect there.",
        "how": [
            "RHEL family / Amazon Linux: `grubby --update-kernel ALL --args 'audit=1 audit_backlog_limit=8192'`.",
            "Ubuntu/Debian cloud images: add a later file, e.g. /etc/default/grub.d/99-cis.cfg that "
            "appends to `GRUB_CMDLINE_LINUX`, then `update-grub`; keep the console arguments.",
            "Reboot and check /proc/cmdline. Bake it into the image so every instance boots with it.",
        ],
    },
    {
        "id": "audit-disk-full",
        "name": "auditd action when the disk is full",
        "title": r"audit logs are full|Audit Log Full|when the disk is full|not automatically deleted"
                 r"|Keep All Auditing Information|low on space|internal event queue is full|upon audit failure"
                 r"|audit processing failure|audit record storage|storage volume (is full|reaches)",
        "status": st("ADJUST"),
        "why": "`single` or `halt` on a full audit disk makes a cloud instance unreachable or stopped (an "
               "Auto Scaling group then replaces it), and `keep_logs` fills the disk.",
        "how": [
            "Give /var/log/audit its own volume (see separate-volumes), alarm on its free space, and ship "
            "audit logs off the instance (CloudWatch agent, Azure Monitor Agent, Google Ops Agent, or "
            "rsyslog/audisp-remote).",
            "Then decide per risk: keep the CIS values (accepting the outage) or use `SYSLOG`/`SUSPEND` "
            "with alerting, and record the decision.",
        ],
    },
    {
        "id": "remote-logging",
        "name": "Remote log host / log off-loading",
        "title": r"remote log host|designated log hosts|journal-remote|off-load|offload|different system"
                 r"|event multiplexor|remote logging server|journal_upload",
        "status": st("ADJUST"),
        "why": "On cloud the usual collector is the provider's log service, which CIS checks do not "
               "recognise.",
        "how": [
            "Either point rsyslog / systemd-journal-upload / audisp at your central collector (as CIS "
            "checks), or use CloudWatch agent / Azure Monitor Agent / Google Ops Agent and record it as "
            "the compensating control.",
            "Allow the collector endpoint in the host firewall.",
        ],
    },
    {
        "id": "aide",
        "name": "AIDE file integrity",
        "title": r"\bAIDE\b|file integrity|filesystem integrity|integrity of audit tools|Periodic Execution of File Integrity",
        "status": st("ADJUST"),
        "why": "A database built in the image does not match the instance after cloud-init and the agents "
               "change files on first boot; agent updates then raise alerts every day.",
        "how": [
            "Initialise the database after first boot (or re-baseline it) and exclude paths the "
            "platform changes: /var/lib/cloud, /var/log, /var/lib/amazon/ssm, /var/lib/waagent, "
            "/var/lib/google, /etc/sudoers.d/90-cloud-init-users.",
            "Run the check off-peak: on burstable instances (t3, B-series, e2) a full scan uses CPU "
            "credits. Send the report to your log service.",
        ],
    },
    {
        "id": "nfs-client",
        "name": "NFS client and rpcbind",
        "title": r"\bNFS\b.*(not installed|not enabled|RPC)|nfs-utils|rpcbind|Disable NFS",
        "exclude": r"mounted with|RPCSEC_GSS",
        "status": st("CONDITIONAL"),
        "when": ["uses_nfs"],
        "why": "Amazon EFS (amazon-efs-utils), Azure Files NFS / Azure NetApp Files and Filestore mounts "
               "need the NFS client package; NFSv3 mounts (some Filestore and NetApp volumes) also need "
               "rpcbind for locking.",
        "how": ["NFS clients: keep nfs-utils / nfs-common and mask only `nfs-server`; keep rpcbind only for "
                "NFSv3 mounts. Other servers: apply as written."],
    },
    {
        "id": "tcp-wrappers",
        "name": "TCP wrappers (/etc/hosts.allow, /etc/hosts.deny)",
        "title": r"(Create|configured).*hosts\.(allow|deny)|hosts\.(allow|deny) is configured",
        "exclude": r"permissions",
        "status": st("ADJUST"),
        "why": "`ALL: ALL` in hosts.deny blocks sshd (when built with libwrap) from every address not in "
               "hosts.allow, including the cloud management paths.",
        "how": ["List the admin, bastion, EC2 Instance Connect, Azure Bastion and GCP IAP (35.235.240.0/20) "
                "ranges in hosts.allow before writing hosts.deny."],
    },
    {
        "id": "mac-unconfined",
        "name": "Unconfined services (SELinux)",
        "title": r"unconfined (services|daemons)|Check for Unconfined",
        "status": st("ADJUST"),
        "why": "Cloud agents (amazon-ssm-agent, waagent, google-guest-agent) run unconfined on most images.",
        "how": ["Review and record them as accepted, or confine them (AWS publishes an SELinux policy for "
                "the SSM agent, see CIS AL2023)."],
    },
    {
        "id": "fips",
        "name": "FIPS mode",
        "title": r"FIPS mode|crypto policy is FIPS|NIST FIPS-validated cryptography",
        "status": st("IMAGE"),
        "why": "FIPS mode must be enabled before keys are generated and needs a reboot.",
        "how": ["Use the provider's FIPS images or enable FIPS at image build (`fips-mode-setup --enable`, "
                "reboot), then use the provider's FIPS endpoints for API calls."],
    },
    {
        "id": "faillock-root",
        "name": "Account lockout that includes root",
        "title": r"lockout includes root|even_deny_root|unsuccessful root logon",
        "status": st("ADJUST"),
        "why": "On a cloud VM the serial console root login is the last recovery path; locking root after "
               "failed attempts can block it.",
        "how": ["Set `root_unlock_time` (e.g. 60 s) and keep the root password in the secret store."],
    },
    {
        "id": "mfa-smartcard",
        "name": "Smart card / multifactor login (STIG)",
        "title": r"smart ?card|multifactor|\bPIV\b|pam_pkcs11|opensc|certificate status checking for multifactor",
        "status": st("ADJUST"),
        "why": "Cloud VMs have no smart card reader on a console; administrators reach them over SSH, the "
               "agent shell or the serial console.",
        "how": [
            "Put the multifactor step in front of the VM: IAM Identity Center/IAM with MFA for SSM Session "
            "Manager and EC2 Instance Connect, Microsoft Entra ID login with MFA (Conditional Access) on "
            "Azure, OS Login with 2-step verification on Google Cloud; or SSH certificates from a CA that "
            "requires MFA.",
            "Install the PIV/PKCS#11 packages only where users really sign in with smart cards (VDI), and "
            "record the compensating control elsewhere.",
        ],
    },
    {
        "id": "no-hardware",
        "name": "Hardware that cloud VMs do not have",
        "title": r"wireless|bluetooth|usb|removable media|\bGDM\b|X Window|X11 server|Xorg|Deactivate Wireless"
                 r"|graphical (user logon|session|user interface)",
        "exclude": r"X11 ?forwarding|X11Forwarding",
        "status": st("NOT_RELEVANT"),
        "why": "Cloud VMs have no Wi-Fi, Bluetooth or USB devices and server images have no desktop.",
        "how": ["Harmless to apply; the audit passes because the component is absent."],
    },
    {
        "id": "cis-cloud-na",
        "name": "Not applicable on cloud (CIS note)",
        "text": r"running in a cloud platform and the cloud provider gives a single, highly available IP address",
        "status": st("NOT_RELEVANT"),
        "why": "The benchmark itself marks the control Not Applicable when the cloud provides one highly "
               "available DNS address.",
        "how": ["Use the provider resolver (AWS VPC+2 / 169.254.169.253, Azure 168.63.129.16, GCP "
                "169.254.169.254)."],
    },
]

# --------------------------------------------------------------------------- #
# Windows
# --------------------------------------------------------------------------- #
WINDOWS_RULES = [
    {
        "id": "win-deny-local-accounts",
        "name": "Deny network / RDP logon to local accounts",
        "title": r"Deny (access to this computer from the network|log on through (Remote Desktop|Terminal) Services)"
                 r".*Local account",
        "status": st("CONDITIONAL"),
        "when": ["not_domain_joined"],
        "why": "On a workgroup VM every administrator is a local account, so this blocks RDP and network "
               "logons (WinRM, SMB admin shares). CIS's own caution: a standalone or cloud-hosted (Azure) "
               "system configured this way cannot be administered remotely.",
        "how": [
            "Non-domain-joined VMs: use the CIS Stand-alone benchmark for these settings (it has no "
            "'Local account' entry), or leave 'Local account' out and record the exception.",
            "Domain-joined VMs (AWS Managed Microsoft AD, Microsoft Entra Domain Services, Managed "
            "Microsoft AD on GCP): apply as written.",
        ],
    },
    {
        "id": "win-admin-disabled",
        "name": "Built-in Administrator account disabled",
        "title": r"Administrator account status",
        "status": st("CONDITIONAL", "CONDITIONAL", "APPLY"),
        "when": ["not_domain_joined"],
        "why": "AWS: the launch password ('Get Windows password') belongs to the built-in Administrator, and "
               "EC2Launch enables that account when an instance starts from a Sysprep'd AMI (EC2Launch v2 "
               "unattend.xml runs `net user Administrator /ACTIVE:YES`; EC2Launch v1 sets the password with "
               "`/ACTIVE:YES`). The CIS policy then disables it again at the next Group Policy refresh, "
               "leaving a workgroup VM with no administrator. Google Cloud: the built-in Administrator is "
               "already disabled by default; access uses accounts created by `reset-windows-password`.",
        "how": [
            "AWS (workgroup VMs): create and test another administrator first (user data or Ansible), store "
            "its password in Secrets Manager, then apply. Recovery: SSM Run Command, or EC2Rescue through "
            "Systems Manager, which can re-enable the local Administrator.",
            "Azure (workgroup VMs): VMAccess 'Reset password' enables a disabled account and can add a new "
            "local admin, so it remains the recovery path (not on domain controllers).",
            "Google Cloud: apply as written; it is the image default.",
            "Domain-joined VMs: apply as written.",
        ],
        "sources": [
            ("AWS: Create an AMI using Windows Sysprep with EC2Launch v2 (unattend.xml commands)",
             "https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/sysprep-using-ec2launchv2.html"),
            ("AWS: Reset the Windows admin password with EC2Launch v2",
             "https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ResettingAdminPassword_EC2Launchv2.html"),
            ("Microsoft: Reset Remote Desktop Services or its administrator password in a Windows VM",
             "https://learn.microsoft.com/en-us/troubleshoot/azure/virtual-machines/windows/reset-rdp"),
            ("Google Cloud: Manage accounts and credentials on Windows VMs",
             "https://cloud.google.com/compute/docs/instances/windows/generating-credentials"),
        ],
    },
    {
        "id": "win-admin-rename",
        "name": "Rename the Administrator account",
        "title": r"Rename administrator account",
        "status": st("ADJUST", "ADJUST", "APPLY"),
        "why": "AWS: when an instance boots from a Sysprep'd AMI, the EC2Launch v2 unattend.xml runs "
               "`net user Administrator /ACTIVE:YES ...` and `EC2Launch.exe internal randomize-password "
               "--username Administrator`, by name. An account renamed inside the image no longer matches "
               "these steps, and EC2 Image Builder users report Sysprep/AWSTOE failures after renaming it "
               "during the build. Renaming does not change the account's SID or password (Microsoft), so a "
               "rename done after EC2Launch has set the password keeps the 'Get Windows password' value "
               "valid. EC2Launch v1 (Windows Server 2016/2019) finds the built-in administrator by its "
               "-500 SID and prints its current name with the encrypted password. Azure: the admin user is "
               "named at deployment; VMAccess 'Reset password' with a name that does not exist adds a new "
               "local admin. Google Cloud: the built-in Administrator is disabled by default and not used "
               "for access.",
        "how": [
            "AWS: keep the built-in Administrator untouched in the AMI and the Image Builder pipeline. "
            "Apply the rename after first boot, once EC2Launch has set the password: from user data (runs "
            "after the setAdminAccount task), SSM State Manager, Ansible or a domain GPO. Log in with the "
            "new name and the password from 'Get Windows password' (the console's RDP dialog may "
            "still suggest 'Administrator').",
            "AWS: the EC2Launch v2 password reset (deleting `.run-once`) re-runs setAdminAccount for the "
            "name in agent-config.yml (default `Administrator`). After a rename, either set "
            "`setAdminAccount` `name:` to the new name, or use SSM Run Command / EC2Rescue to reset the "
            "password.",
            "AWS, if the rename must be baked into the AMI: EC2Launch v2 has a documented option to change "
            "the administrator user name (`setAdminAccount` `name:`). AWS does not document how it "
            "interacts with the unattend.xml steps above, so verify once: build the AMI with the name set, "
            "launch with a key pair, retrieve the password, RDP with the new name, and check "
            "`Get-LocalUser | Where-Object SID -like '*-500'` and that no second 'Administrator' account "
            "was created.",
            "Azure: apply. Record the new name; VMAccess reset must use it to reset that account (another "
            "name creates an extra admin account). Not supported on domain controllers.",
            "Google Cloud: apply as written.",
        ],
        "sources": [
            ("AWS: Create an AMI using Windows Sysprep with EC2Launch v2 (unattend.xml commands)",
             "https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/sysprep-using-ec2launchv2.html"),
            ("AWS: EC2Launch v2 task definitions (setAdminAccount name, PreReady stage)",
             "https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2launch-v2-task-definitions.html"),
            ("AWS What's New, Jul 2020: EC2Launch v2 can change the local administrator's username",
             "https://aws.amazon.com/about-aws/whats-new/2020/07/introducing-ec2-launch-v2-simplify-customizing-windows-instances"),
            ("AWS: Reset the Windows admin password with EC2Launch v2",
             "https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ResettingAdminPassword_EC2Launchv2.html"),
            ("AWS re:Post (community experts): renaming the local admin in EC2 Image Builder",
             "https://repost.aws/questions/QU1LTdW0KERAOdOCbcCxQU1A/renaming-local-admin-account-using-ec2-image-builder-for-windows-11-images"),
            ("EC2Launch v1 scripts (community mirror): Set-AdminAccount selects the SID ending in -500",
             "https://github.com/grephq/Amazon-EC2-Windows/blob/master/Module/Scripts/Set-AdminAccount.ps1"),
            ("Microsoft: Local accounts (a renamed Administrator keeps its SID)",
             "https://learn.microsoft.com/en-us/windows/security/identity-protection/access-control/local-accounts"),
            ("Microsoft: Reset Remote Desktop Services or its administrator password in a Windows VM",
             "https://learn.microsoft.com/en-us/troubleshoot/azure/virtual-machines/windows/reset-rdp"),
            ("Google Cloud: Manage accounts and credentials on Windows VMs",
             "https://cloud.google.com/compute/docs/instances/windows/generating-credentials"),
        ],
    },
    {
        "id": "win-firewall-local-rules",
        "name": "Firewall: ignore locally created rules",
        "title": r"Apply local (firewall|connection security) rules.*'No'",
        "status": st("ADJUST"),
        "why": "With 'Apply local firewall rules = No' only rules delivered by policy count; rules created "
               "on the VM (RDP, the WinRM listener for Ansible, OpenSSH, agent rules) are ignored. A "
               "non-domain cloud VM usually has its network in the Public profile.",
        "how": ["Define the RDP / WinRM (5986) / SSH and agent rules in the same policy (GPO or local "
                "security policy import) before applying; check the profile with "
                "`Get-NetConnectionProfile`."],
    },
    {
        "id": "win-firewall-inbound",
        "name": "Firewall on, inbound blocked",
        "title": r"Firewall: (Domain|Private|Public): (Firewall state|Inbound connections)",
        "status": st("ADJUST"),
        "why": "Block-by-default needs explicit allow rules for the management path and the platform "
               "endpoints.",
        "how": [
            "Allow RDP/WinRM/SSH only from the admin/bastion ranges (or use SSM / Azure Run Command / "
            "IAP), and outbound to 169.254.169.254 (metadata); Azure also 168.63.129.16 (VM agent).",
            "Security groups / NSGs / VPC firewall rules remain the first layer.",
        ],
    },
    {
        "id": "win-winrm-off",
        "name": "WinRM service management and remote shell disabled",
        "title": r"Allow remote server management through WinRM|Allow Remote Shell Access",
        "status": st("CONDITIONAL"),
        "when": ["ansible_winrm"],
        "why": "Ansible's WinRM connection uses the WinRM service and the remote shell (WinRS); both "
               "settings stop it.",
        "how": ["Manage these VMs with Ansible over OpenSSH, or through AWS SSM / Azure Run Command, then "
                "apply as written; otherwise record the exception for the Ansible management hosts only."],
    },
    {
        "id": "win-winrm-auth",
        "name": "WinRM authentication and encryption",
        "title": r"Allow Basic authentication|Allow unencrypted traffic|Disallow Digest authentication",
        "section": r"WinRM",
        "status": st("ADJUST"),
        "why": "Basic authentication and unencrypted traffic are turned off.",
        "how": ["Ansible: use an HTTPS listener (5986) with NTLM, Kerberos or certificate authentication "
                "(`ansible_winrm_transport: ntlm|kerberos|certificate`), not Basic over HTTP."],
    },
    {
        "id": "win-rdp-off",
        "name": "Remote Desktop disabled",
        "title": r"Allow users to connect remotely (by )?using Remote Desktop Services|Disable remote Desktop Sharing",
        "status": st("CONDITIONAL"),
        "when": ["rdp_needed"],
        "why": "AWS Fleet Manager RDP, Azure Bastion and IAP Desktop all use RDP.",
        "how": ["Keep RDP where it is the admin path (restricted by security group / NSG), or move to "
                "SSM Session Manager / Azure Run Command / PowerShell over SSH and apply as written."],
    },
    {
        "id": "win-vbs",
        "name": "Virtualization-based security, Credential Guard, TPM",
        "title": r"Virtualization Based Security|Credential Guard|Secure Launch|Trusted Platform Module|\bTPM\b",
        "status": st("IMAGE"),
        "why": "VBS needs UEFI, Secure Boot and a virtual TPM. The CIS text notes Credential Guard and "
               "Device Guard were not supported on Azure IaaS VMs when it was written.",
        "how": [
            "Choose VM types that provide them: AWS UEFI Secure Boot + NitroTPM instances, Azure Trusted "
            "Launch (Gen2) VMs, GCP Shielded VMs; enable them when the instance is created.",
            "Where the platform cannot provide them, record the controls (NG profile) as not achievable.",
        ],
    },
    {
        "id": "win-ipv6-disable",
        "name": "Disable IPv6 (DisabledComponents 0xff)",
        "title": r"Disable IPv6|DisabledComponents",
        "status": st("CONDITIONAL"),
        "when": ["ipv6_enabled"],
        "why": "Dual-stack and IPv6-only subnets and the IPv6 metadata endpoint need IPv6.",
        "how": ["Apply only on IPv4-only VMs."],
    },
    {
        "id": "win-time",
        "name": "Windows time source",
        "title": r"Windows NTP Client",
        "status": st("ADJUST"),
        "why": "Each cloud provides the time source.",
        "how": ["AWS: 169.254.169.123 (EC2Launch sets it). Azure: the Hyper-V time provider (VMICTimeProvider) "
                "plus time.windows.com. GCP: metadata.google.internal. Domain members: NT5DS (domain "
                "hierarchy) as CIS says."],
    },
    {
        "id": "win-updates",
        "name": "Automatic Updates schedule",
        "title": r"Automatic Updates|auto-restart",
        "status": st("ADJUST"),
        "why": "A daily Windows Update schedule competes with the cloud patch service and its maintenance "
               "windows and reboots.",
        "how": ["Use one orchestrator: AWS Systems Manager Patch Manager, Azure Update Manager or GCP VM "
                "Manager OS patch management, and set Automatic Updates to match it (record the deviation)."],
    },
    {
        "id": "win-laps",
        "name": "LAPS",
        "title": r"\bLAPS\b|password backup directory|Password Settings:|Post-authentication actions"
                 r"|Enable password encryption|password expiration time longer than required",
        "status": st("CONDITIONAL"),
        "when": ["not_domain_joined"],
        "why": "CIS notes that Windows LAPS does not support standalone computers: they must be joined to "
               "AD or Microsoft Entra ID.",
        "how": ["Domain/Entra-joined VMs: apply. Workgroup VMs: rotate the local admin password with the "
                "cloud (EC2Launch + Secrets Manager rotation, Azure Key Vault, GCP Secret Manager) and "
                "record it as the compensating control."],
    },
    {
        "id": "win-stored-creds",
        "name": "No stored network credentials",
        "title": r"Do not allow storage of passwords and credentials for network authentication",
        "status": st("CONDITIONAL"),
        "when": ["stored_net_creds"],
        "why": "Persistent Azure Files mounts store the storage key with cmdkey, and scheduled tasks may "
               "store credentials; this setting blocks both.",
        "how": ["Use identity-based access (AD/Entra Kerberos for Azure Files, gMSA for tasks) and apply "
                "as written; otherwise record the exception."],
    },
    {
        "id": "win-lockout",
        "name": "Account lockout including the Administrator",
        "title": r"Allow Administrator account lockout|Account lockout threshold",
        "status": st("ADJUST"),
        "why": "An internet-exposed RDP port lets anyone lock the only admin account.",
        "how": ["Do not expose RDP to the internet (Bastion / Fleet Manager / IAP, security groups); keep a "
                "break-glass path (SSM Run Command, Azure Run Command, serial console SAC)."],
    },
    {
        "id": "win-ps-logging",
        "name": "PowerShell transcription and script block logging",
        "title": r"PowerShell (Transcription|Script Block Logging)' is set to 'Enabled'",
        "status": st("ADJUST"),
        "why": "Cloud agents run PowerShell (EC2Launch user data, SSM Run Command, Azure Run Command and "
               "extensions); their scripts and any secrets in them end up in the logs.",
        "how": ["Write transcripts to a protected folder, forward them to the log service, and keep secrets "
                "out of user data and Run Command parameters."],
    },
    {
        "id": "win-no-hardware",
        "name": "Hardware that cloud VMs do not have",
        "title": r"wakes|connected.standby|on battery|plugged in|Camera|removable|Bluetooth|device metadata"
                 r"|format and eject",
        "status": st("NOT_RELEVANT"),
        "why": "Cloud VMs do not sleep and have no camera, Bluetooth or removable drives.",
        "how": ["Harmless to apply."],
    },
]
