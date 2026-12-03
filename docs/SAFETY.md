# How the roles avoid breaking a server

Hardening fails in predictable ways: an SSH or PAM change that locks everyone out, a firewall that drops the management path, a service the application needs being stopped, a disk change that stops the boot. Each of these has a guard. Every guard that leaves a control non-compliant reports it as FAIL or ADJUSTED with the reason, so nothing is hidden.

## Linux

| Risk | Guard |
|---|---|
| SSH, PAM, sudo, crypto policy or firewall change locks you out | **Rollback job.** Before these changes the role backs up `/etc/ssh`, `/etc/pam.d`, `/etc/security`, sudoers, authselect, pam-configs and the firewall config, and arms a `systemd-run` timer (`cis_rollback_minutes`, default 10). After the changes it opens a **new** SSH connection and runs a sudo command. Only if that works is the timer cancelled; otherwise the files are restored automatically and sshd is reloaded. If the backup cannot be made, these changes are not made at all. Log: `/var/log/cis-rollback.log`. |
| sshd values are ignored or rejected | The settings go in a block at the top of `sshd_config` (sshd uses the first value it reads, so cloud-init's `50-cloud-init.conf` cannot override it). The file is validated with `sshd -t` before it is saved. Algorithms are limited to what this OpenSSH supports. A value that is already stricter than CIS is kept. |
| `AllowUsers` locks users out | The list holds the user Ansible logs in with and every local user with a login shell (UID ≥ UID_MIN), or your `cis_sshd_allow_users` / `cis_sshd_allow_groups`. On GCP OS Login / Azure AD login (users created on demand) it is not set unless you give a group. |
| `PermitRootLogin no` while Ansible logs in as root | Not applied (FAIL with the reason) unless `cis_ssh_allow_root_lockout: true`. |
| Removing `NOPASSWD` breaks sudo / Ansible | Only with `cis_sudo_require_password: true`: cloud users have no password. |
| PAM stack broken | Only the distribution tools are used (`pam-auth-update` profiles with the CIS content, `authselect` features). Systems without them are checked and reported; PAM files are never edited by hand. |
| Password expiry locks key-only users (cloud) | Aging is applied only to accounts with a password hash. Users without a password hash never get an expiry: users with no last-change date are skipped, and on cloud key-only users have their aging cleared (cloud rule password-aging). |
| Firewall drops SSH or the application | Before default-deny the role allows the SSH port(s), every port listening on a non-loopback address now (`cis_firewall_allow_listening`) and `cis_firewall_allow_ports`. Outbound stays open (`cis_firewall_outbound: allow`, reported ADJUSTED). Container hosts: routed traffic and Docker/kube-proxy rules are not touched. ufw is stopped from resetting the CIS sysctl values. |
| A needed service is stopped | Services that are **running** are left running unless you name them in the question or set `cis_stop_running_services`; `cis_allowed_services` are always kept. Installed-but-idle services are masked (reversible), not removed. |
| Package removal takes other packages with it | A dry run (`apt-get -s remove` / `rpm -e --test`) checks first; if other packages would go too, nothing is removed and the control says which. |
| Kernel module in use | Modules backing a mounted filesystem (vfat for /boot/efi, squashfs for snaps, overlay for containers) are not disabled; cloud rules skip udf on Azure, overlay on container hosts. |
| Kernel parameter breaks routing | ip_forward is kept when it is already on (router/VPN/NAT) or on container hosts; rp_filter on multi-NIC/Kubernetes; accept_ra where IPv6 is used (cloud rules). |
| Disk full halts a cloud instance (auditd) | On cloud `disk_full_action`/`admin_space_left_action` become SUSPEND, reported ADJUSTED (`cis_auditd_cloud_safe: false` to use the CIS values). |
| Partition move breaks the boot | Data is copied before switching. The fstab line has `nofail`. /var switches only with a reboot you allow. See [PARTITIONS.md](PARTITIONS.md). |
| /tmp hidden during the run | /tmp is switched to tmpfs at once with its content copied, and only when no program has a socket in it. |
| SELinux enforcing breaks applications | Disabled becomes permissive and the filesystem is relabelled at the next boot. Enforcing is set only when no AVC denial was logged this week (`cis_selinux_enforce: auto`). |
| AppArmor enforce breaks applications | Profiles in complain mode are put in enforce only with `cis_apparmor_enforce_all: true`. |
| GRUB password stops the boot | The bootloader password is set only with `cis_grub_password_hash`, and normal boot stays unrestricted (`--unrestricted` / BLS default), so only editing a boot entry needs it. |
| One failing step stops everything | Each part runs on its own: a failure is recorded as ERROR for its controls and the run continues, then the report is written. |

## Windows

| Risk | Guard (`cis_windows_keep_ansible_access: true`) |
|---|---|
| "Deny access to this computer from the network: Local account" cuts Ansible (WinRM uses a network logon) | The local-account SIDs are left out (ADJUSTED) when Ansible connects with a local account. |
| "Deny log on through RDS: Local account" locks admins out of RDP | Left out while `cis_windows_rdp_needed` is true on a workgroup/cloud server. |
| WinRM shell / service disabled | Not applied while Ansible uses WinRM/PSRP. |
| WinRM Basic / unencrypted disabled | Not applied only when Ansible itself uses Basic or unencrypted HTTP. |
| UAC remote restrictions (`LocalAccountTokenFilterPolicy`, `FilterAdministratorToken`) | Not applied when they would strip admin rights from the account Ansible uses. |
| Disabling the built-in Administrator | Not applied when Ansible logs in as it. |
| "Apply local firewall rules: No" | Not applied unless `cis_windows_firewall_gpo_rules: true`. Otherwise the local RDP/WinRM rules would be ignored and the server would be cut off. |
| Renaming Administrator (cloud) | Opt-in (`cis_windows_admin_name`), after first boot: EC2Launch v2 and Azure VMAccess use the name Administrator. |
| LAPS / domain-only settings on workgroup servers | Skipped by the cloud rules when the server is not domain joined. |

For a final lock-down, when you manage the server through a domain account, SSM or the console, run with `-e cis_windows_keep_ansible_access=false`.
