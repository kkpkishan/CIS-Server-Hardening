# Variables

Every setting of the two roles, with its default and comment, copied from the roles' `defaults/main.yml`. Set them in the inventory (`group_vars`, `host_vars`) or with `-e`.

The most used:

| Variable | Default | Purpose |
|---|---|---|
| `cis_level` | 1 | 1 or 2 (2 includes 1) |
| `cis_profile` | server | Linux: server or workstation |
| `cis_platform` | asked | aws, azure, gcp, onprem: cloud-safe settings |
| `cis_interactive` | true | ask the questions; false for unattended runs |
| `cis_reboot` | false | allow reboots (moving /var) |
| `cis_banner_text` | security warning | login banner (SSH, console, GDM, Windows) |
| `cis_allowed_services` | [] | services CIS calls unneeded that this server needs |
| `cis_partition_devices` / `cis_partition_lvm_disk` | none | disks for missing partitions |
| `cis_firewall_allow_ports` | [] | extra inbound ports |
| `cis_sshd_allow_users` / `cis_sshd_allow_groups` | detected | who may log in over SSH |
| `cis_skip_controls` / `cis_only_controls` | [] | control ids (prefixes allowed) |
| `cis_windows_keep_ansible_access` | true | Windows access guards |

## cis_linux

```yaml
---
# cis_linux role defaults. Override in inventory group_vars/host_vars.
# Every variable is described in docs/VARIABLES.md.

# ----------------------------------------------------------------- run mode
# apply: fix what is not compliant.  audit: change nothing, report only
# (playbooks/scan.yml sets audit).
cis_mode: apply

# Ask questions (cloud or on-prem, missing partitions, running services,
# final confirmation) when values are not set in the inventory. Set false for
# CI/AWX runs: then nothing is asked and safe defaults are used.
cis_interactive: true
cis_confirm: true

# ----------------------------------------------------------------- selection
cis_level: 1                 # 1 or 2 (2 includes level 1)
cis_profile: server          # server or workstation
cis_benchmark: auto          # auto, or a slug from vars/benchmarks/index.json
cis_use_stig_benchmark: false  # auto-select the CIS STIG benchmark when one exists
cis_only_controls: []        # e.g. ["5.1", "6.2.3.4"] (prefixes allowed)
cis_skip_controls: []        # e.g. ["1.1.1.6"]

# ----------------------------------------------------------------- platform
# aws | azure | gcp | onprem. Undefined: detected, then confirmed by a
# question when cis_interactive is true.
# cis_platform: aws

# Workload conditions (cloud/README.md). auto = detected on the host.
cis_container_host: auto     # docker/containerd/podman/kubelet present
cis_routes_traffic: auto     # ip_forward already on (router, NAT, VPN)
cis_multi_nic: auto          # more than one network interface with IPv4
cis_ipv6_enabled: auto       # global IPv6 address configured
cis_uefi_boot: auto          # /sys/firmware/efi exists
cis_uses_snaps: auto         # snaps installed (needs squashfs)
cis_uses_nfs: auto           # NFS mounts present (needs rpcbind)
cis_ssh_forwarding: false    # bastion/jump host: keep SSH forwarding
cis_key_only_admins: auto    # login user has no password (cloud default)

# ----------------------------------------------------------------- safety net
# Before changing sshd, PAM, sudo or the firewall a rollback job is armed. If
# Ansible cannot log in again afterwards, the job restores the backed-up files
# after cis_rollback_minutes.
cis_safety_net: true
cis_rollback_minutes: 10
cis_backup_dir: /var/backups/cis-hardening
cis_state_dir: /var/lib/cis-hardening
cis_reboot: false            # allow the role to reboot when a change needs it

# ----------------------------------------------------------------- partitions
# Missing separate partitions (/home, /var, /var/tmp, /var/log,
# /var/log/audit) are only created on a disk YOU give. Data is copied, then
# the new filesystem is mounted with the CIS options and `nofail`.
#   cis_partition_devices:
#     /var/log: /dev/disk/by-id/nvme-Amazon_Elastic_Block_Store_vol0abc
#     /var/log/audit: /dev/nvme2n1
# or one disk split with LVM:
#   cis_partition_lvm_disk: /dev/nvme1n1
cis_partition_devices: {}
cis_partition_lvm_disk: ""
cis_partition_lvm_vg: vg_cis
cis_partition_lvm_sizes:      # percent of the volume group
  /home: 15
  /var: 30
  /var/tmp: 10
  /var/log: 20
  /var/log/audit: 20
cis_partition_fstype: auto   # auto: xfs on RedHat family, ext4 elsewhere
cis_partition_force: false   # true: format a device that already has a filesystem
# services stopped while /var/log or /var is switched to the new disk
cis_partition_stop_services: []
# /tmp when it is not a separate mount: tmpfs | skip
cis_tmp_mode: tmpfs
cis_tmp_size: "2G"           # tmpfs size limit (RAM); use a % like "25%" if preferred

# ----------------------------------------------------------------- banners
cis_banner_text: |
  ********************************************************************
  *                     AUTHORIZED ACCESS ONLY                       *
  ********************************************************************
  This system is for the use of authorized users only. All activity
  on this system is monitored and recorded. Unauthorized access or
  use is prohibited and may lead to disciplinary action and civil and
  criminal penalties. By continuing you consent to this monitoring.
  Disconnect IMMEDIATELY if you are not an authorized user.
  ********************************************************************
cis_disable_dynamic_motd: true   # Ubuntu/Debian update-motd scripts show OS details

# ----------------------------------------------------------------- services
# Services that CIS says should not be in use but that this server needs.
# They are left running and reported as FAIL (kept by policy).
cis_allowed_services: []
# Stop and mask services that are RUNNING now. false: only services that are
# installed but not running are masked; running ones are reported.
cis_stop_running_services: false
cis_remove_unused_packages: false   # also remove the packages of masked services
cis_pkg_remove_dependents: false    # allow removals that also remove other packages
cis_keep_packages: []               # never remove these

# ----------------------------------------------------------------- ssh
cis_sshd_config_mode: auto     # auto | block (top of sshd_config) | dropin
cis_sshd_allow_users: []       # explicit AllowUsers; empty = current login users
cis_sshd_allow_groups: []      # use AllowGroups instead of AllowUsers
cis_sshd_allow_users_extra: [] # added to the detected list
cis_ssh_allow_root_lockout: false  # apply PermitRootLogin no even when Ansible logs in as root
cis_sshd_overrides: {}         # e.g. {MaxAuthTries: 3, ClientAliveInterval: 300}
cis_sshd_listen_addresses: []  # enforce ListenAddress (control is manual otherwise)
cis_sshd_ciphers: [aes256-gcm@openssh.com, aes128-gcm@openssh.com, aes256-ctr, aes192-ctr, aes128-ctr]
cis_sshd_macs: [hmac-sha2-512-etm@openssh.com, hmac-sha2-256-etm@openssh.com, umac-128-etm@openssh.com, hmac-sha2-512, hmac-sha2-256]
cis_sshd_kex: [mlkem768x25519-sha256, sntrup761x25519-sha512, sntrup761x25519-sha512@openssh.com, curve25519-sha256, curve25519-sha256@libssh.org, ecdh-sha2-nistp521, ecdh-sha2-nistp384, ecdh-sha2-nistp256, diffie-hellman-group-exchange-sha256, diffie-hellman-group16-sha512, diffie-hellman-group18-sha512, diffie-hellman-group14-sha256]
cis_sshd_pq_kex: [mlkem768x25519-sha256, sntrup761x25519-sha512, sntrup761x25519-sha512@openssh.com]

# ----------------------------------------------------------------- sudo / su
cis_sudo_logfile: /var/log/sudo.log
cis_sudo_timeout: 15
# Remove NOPASSWD / !authenticate. Needs a sudo password for every admin and
# for Ansible (ansible_become_password). Off by default: cloud users have none.
cis_sudo_require_password: false
cis_su_group: sugroup

# ----------------------------------------------------------------- PAM / passwords
cis_pass_max_days: 365
cis_pass_min_days: 1
cis_pass_warn_age: 7
cis_inactive_days: 45
cis_encrypt_method: auto       # auto: YESCRYPT where CIS asks for it, else SHA512
cis_faillock_deny: 5
cis_faillock_unlock_time: 900
cis_pwquality_minlen: 14
cis_pwquality_minclass: 4
cis_pwhistory_remember: 24
# Cloud: users that log in only with SSH keys (locked password) get their
# password aging cleared, so an expired, unused password never blocks login.
cis_keyonly_users_no_aging: auto   # auto = true on cloud platforms
cis_authselect_force: false     # RHEL family: select a new authselect profile when none is active
cis_shell_timeout: 900
cis_umask: "027"

# ----------------------------------------------------------------- accounts / files
cis_system_accounts_keep_shell: []  # system accounts that keep a login shell
cis_fix_home_dirs: true
cis_fix_dot_files: true
cis_remove_risky_dotfiles: false    # delete .rhosts/.forward (default: report)
cis_fix_shadow_group: false
cis_fix_world_writable_files: false # chmod o-w on world-writable files (dirs always get +t)
cis_fs_scan: true                   # run the filesystem scans (world-writable, unowned, SUID)
cis_fs_scan_timeout: 1800
cis_cron_allow_users: []            # added to /etc/cron.allow (users with crontabs are kept)
cis_at_allow_users: []

# ----------------------------------------------------------------- logging / audit
cis_logging_method: auto       # auto | rsyslog | journald
cis_rsyslog_remote_host: ""    # e.g. logs.example.com
cis_rsyslog_remote_port: 514
cis_rsyslog_remote_protocol: tcp
cis_rsyslog_is_log_server: false
cis_auditd_max_log_file: 32
# On cloud instances single/halt make the server unreachable when the audit
# disk fills up. true: use SUSPEND/SYSLOG there and report it as ADJUSTED.
cis_auditd_cloud_safe: true
cis_audit_backlog_limit: 8192
cis_audit_keep_b32: auto

# ----------------------------------------------------------------- boot
# GRUB superuser password (PBKDF2 hash from grub-mkpasswd-pbkdf2 /
# grub2-setpassword). Keep it in Ansible Vault. Empty: control is reported.
cis_grub_user: root
cis_grub_password_hash: ""

# ----------------------------------------------------------------- MAC
cis_apparmor_enforce_all: false   # L2 'all profiles enforcing'
cis_selinux_enforce: auto         # auto: only when no AVC denials were logged

# ----------------------------------------------------------------- time
cis_time_daemon: auto          # auto | chrony | timesyncd
cis_time_servers: []           # empty: provider source on cloud, kept on-prem

# ----------------------------------------------------------------- firewall
cis_firewall: true             # manage the host firewall
cis_firewall_tool: auto        # auto | ufw | firewalld | nftables | iptables
cis_firewall_allow_ports: []   # extra inbound, e.g. ["443/tcp", "8080/tcp"]
cis_firewall_allow_listening: true  # allow ports that are listening now (no outage)
cis_firewall_allow_sources: [] # restrict SSH to these CIDRs (empty: any)
cis_firewall_outbound: allow   # allow | deny (deny opens DNS, NTP, HTTP(S), metadata)
cis_firewall_allow_out: []     # extra outbound with outbound=deny, e.g. ["10.0.0.0/8"]

# ----------------------------------------------------------------- packages / repos
cis_repo_gpgcheck: false       # repo_gpgcheck=1 breaks repos without signed metadata

# ----------------------------------------------------------------- MTA
cis_mta_is_relay: false

# ----------------------------------------------------------------- AIDE
cis_aide_init: true
cis_aide_excludes: [/var/lib/docker, /var/lib/containerd, /var/lib/kubelet, /var/lib/cloud, /var/lib/amazon, /var/lib/waagent, /var/lib/google, /var/lib/snapd, /var/log/journal]
cis_aide_hour: 5

# ----------------------------------------------------------------- CIS audit commands
cis_run_cis_audit: true        # run the benchmark's own audit commands for evidence
cis_audit_timeout: 300         # seconds per command

# ----------------------------------------------------------------- report
cis_report_dir: "{{ playbook_dir }}/../reports"
cis_report_formats: [json, csv, html, md]
```

## cis_windows

```yaml
---
# cis_windows role defaults. Full list: docs/VARIABLES.md

cis_mode: apply                 # apply | audit
cis_interactive: true
cis_confirm: true
cis_level: 1                    # 1 or 2
cis_benchmark: auto             # or a slug from vars/benchmarks/index.json
cis_windows_edition: auto       # auto: Stand-alone benchmark for workgroup servers when one exists | standalone | domain
cis_use_stig_benchmark: false
cis_windows_next_generation: false  # NG profile (VBS / Credential Guard): needs supported hardware
cis_windows_bitlocker: false        # BL profile
cis_only_controls: []
cis_skip_controls: []

# cis_platform: aws | azure | gcp | onprem   (asked when not set)

# Workload conditions (cloud/README.md)
cis_not_domain_joined: auto     # auto: from the domain role
cis_ansible_winrm: auto         # auto: true when Ansible connects over WinRM/PSRP
cis_rdp_needed: true
cis_stored_net_creds: false     # scheduled tasks / services that keep network credentials

# Access guards: settings that would lock Ansible or RDP out are adjusted
# (reported as ADJUSTED). Set false only for a final lock-down run when you
# manage the server some other way (domain account, console, SSM).
cis_windows_keep_ansible_access: true
cis_windows_rdp_needed: "{{ cis_rdp_needed }}"
# true only when the firewall rules you need (RDP, WinRM, apps) come from
# Group Policy; otherwise "Apply local firewall rules: No" blocks them.
cis_windows_firewall_gpo_rules: false

# Logon banner (Interactive logon: Message title / text)
cis_banner_title: "AUTHORIZED ACCESS ONLY"
cis_banner_text: >-
  This system is for the use of authorized users only. All activity on this
  system is monitored and recorded. Unauthorized access or use is prohibited
  and may lead to disciplinary action and civil and criminal penalties. By
  continuing you consent to this monitoring. Disconnect IMMEDIATELY if you are
  not an authorized user.

# Renames (opt-in). Cloud: rename AFTER first boot, never in the image
# (EC2Launch v2 / Azure VMAccess use the name "Administrator"; see
# cloud/README.md). Update ansible_user afterwards when you rename the
# account Ansible logs in with.
cis_windows_admin_name: ""
cis_windows_guest_name: ""

cis_report_dir: "{{ playbook_dir }}/../reports"
cis_report_formats: [json, csv, html, md]
```
