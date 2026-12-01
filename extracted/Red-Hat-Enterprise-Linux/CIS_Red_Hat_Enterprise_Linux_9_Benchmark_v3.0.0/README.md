# CIS Red Hat Enterprise Linux 9 Benchmark v3.0.0

Source PDF: `CIS_Red_Hat_Enterprise_Linux_9_Benchmark_v3.0.0.pdf` · released 08-28-2026

| | |
|---|---|
| Recommendations | 352 |
| Automated / Manual | 329 / 23 |
| Level 1 / Level 2 | 257 / 95 |
| Word coverage | 165,116 / 165,116 words of the PDF |
| Validation | **PASS** (0 errors, 0 warnings; see `validation.json`) |
| CIS code that does not run as printed | 0 blocks, corrected copy added next to each |
| Misprinted headings repaired | 0 recommendations |
| In the Summary Table, missing from the PDF body | none |

Machine-readable: `benchmark.json` (all fields, code blocks with roles) · `index.csv`

## Chapters

- [1 Initial Setup](chapters/01-initial-setup.md)
- [2 Services](chapters/02-services.md)
- [3 Network](chapters/03-network.md)
- [4 Host Based Firewall](chapters/04-host-based-firewall.md)
- [5 Access Control](chapters/05-access-control.md)
- [6 Logging and Auditing](chapters/06-logging-and-auditing.md)
- [7 System Maintenance](chapters/07-system-maintenance.md)

## Target technology

This document provides prescriptive guidance for establishing a secure configuration posture for Red Hat Enterprise Linux 9 systems running on x86_64 platforms.

This guide was developed and tested against Red Hat Enterprise Linux 9.8

The guidance within broadly assumes that operations are being performed as the `root` user, and executed under the default Bash version for the applicable distribution. Operations performed using `sudo` instead of the `root` user, or executed under another shell, may produce unexpected results, or fail to make the intended changes to the system. Non-root users may not be able to access certain areas of the system, especially after remediation has been performed. It is advisable to verify `root` users path integrity and the integrity of any programs being run prior to execution of commands and scripts included in this benchmark.

The default prompt for the `root` user is `#`, and as such all sample commands will have `#` as an additional indication that it is to be executed as `root`.

To obtain the latest version of this guide, please visit http://workbench.cisecurity.org. If you have questions, comments, or have identified ways to improve this guide, please write us at feedback@cisecurity.org.

## Profile definitions

The following configuration profiles are defined by this Benchmark:

- **Level 1 - Server**

Items in this profile intend to:

`o` be practical and prudent; `o` provide a clear security benefit; and `o` not inhibit the utility of the technology beyond acceptable means.

This profile is intended for servers.

- **Level 2 - Server**

This profile extends the "Level 1 - Server" profile. Items in this profile exhibit one or more of the following characteristics:

`o` are intended for environments or use cases where security is paramount. `o` acts as defense in depth measure. `o` may negatively inhibit the utility or performance of the technology.

This profile is intended for servers.

- **Level 1 - Workstation**

Items in this profile intend to:

`o` be practical and prudent; `o` provide a clear security benefit; and `o` not inhibit the utility of the technology beyond acceptable means.

This profile is intended for workstations.

- **Level 2 - Workstation**

This profile extends the "Level 1 - Workstation" profile. Items in this profile exhibit one or more of the following characteristics:

`o` are intended for environments or use cases where security is paramount. `o` acts as defense in depth measure. `o` may negatively inhibit the utility or performance of the technology.

This profile is intended for workstations.

## Recommendations

| ID | Title | Status | Profile |
|---|---|---|---|
| [1.1.1.1](chapters/01-initial-setup.md#rec-1-1-1-1) | Ensure cramfs kernel module is not available | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.1.2](chapters/01-initial-setup.md#rec-1-1-1-2) | Ensure freevxfs kernel module is not available | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.1.3](chapters/01-initial-setup.md#rec-1-1-1-3) | Ensure hfs kernel module is not available | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.1.4](chapters/01-initial-setup.md#rec-1-1-1-4) | Ensure hfsplus kernel module is not available | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.1.5](chapters/01-initial-setup.md#rec-1-1-1-5) | Ensure jffs2 kernel module is not available | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.1.6](chapters/01-initial-setup.md#rec-1-1-1-6) | Ensure overlay kernel module is not available | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.1.1.7](chapters/01-initial-setup.md#rec-1-1-1-7) | Ensure squashfs kernel module is not available | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.1.1.8](chapters/01-initial-setup.md#rec-1-1-1-8) | Ensure udf kernel module is not available | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.1.1.9](chapters/01-initial-setup.md#rec-1-1-1-9) | Ensure firewire-core kernel module is not available | Automated | Level 1 - Server, Level 2 - Workstation |
| [1.1.1.10](chapters/01-initial-setup.md#rec-1-1-1-10) | Ensure usb-storage kernel module is not available | Automated | Level 1 - Server, Level 2 - Workstation |
| [1.1.1.11](chapters/01-initial-setup.md#rec-1-1-1-11) | Ensure unused filesystems kernel modules are not available | Manual | Level 1 - Server, Level 1 - Workstation |
| [1.1.2.1.1](chapters/01-initial-setup.md#rec-1-1-2-1-1) | Ensure /tmp is tmpfs or a separate partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.2.1.2](chapters/01-initial-setup.md#rec-1-1-2-1-2) | Ensure nodev option set on /tmp partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.2.1.3](chapters/01-initial-setup.md#rec-1-1-2-1-3) | Ensure nosuid option set on /tmp partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.2.1.4](chapters/01-initial-setup.md#rec-1-1-2-1-4) | Ensure noexec option set on /tmp partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.2.2.1](chapters/01-initial-setup.md#rec-1-1-2-2-1) | Ensure /dev/shm is tmpfs or a separate partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.2.2.2](chapters/01-initial-setup.md#rec-1-1-2-2-2) | Ensure nodev option set on /dev/shm partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.2.2.3](chapters/01-initial-setup.md#rec-1-1-2-2-3) | Ensure nosuid option set on /dev/shm partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.2.2.4](chapters/01-initial-setup.md#rec-1-1-2-2-4) | Ensure noexec option set on /dev/shm partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.2.3.1](chapters/01-initial-setup.md#rec-1-1-2-3-1) | Ensure separate partition exists for /home | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.1.2.3.2](chapters/01-initial-setup.md#rec-1-1-2-3-2) | Ensure nodev option set on /home partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.2.3.3](chapters/01-initial-setup.md#rec-1-1-2-3-3) | Ensure nosuid option set on /home partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.2.4.1](chapters/01-initial-setup.md#rec-1-1-2-4-1) | Ensure separate partition exists for /var | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.1.2.4.2](chapters/01-initial-setup.md#rec-1-1-2-4-2) | Ensure nodev option set on /var partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.2.4.3](chapters/01-initial-setup.md#rec-1-1-2-4-3) | Ensure nosuid option set on /var partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.2.5.1](chapters/01-initial-setup.md#rec-1-1-2-5-1) | Ensure separate partition exists for /var/tmp | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.1.2.5.2](chapters/01-initial-setup.md#rec-1-1-2-5-2) | Ensure nodev option set on /var/tmp partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.2.5.3](chapters/01-initial-setup.md#rec-1-1-2-5-3) | Ensure nosuid option set on /var/tmp partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.2.5.4](chapters/01-initial-setup.md#rec-1-1-2-5-4) | Ensure noexec option set on /var/tmp partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.2.6.1](chapters/01-initial-setup.md#rec-1-1-2-6-1) | Ensure separate partition exists for /var/log | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.1.2.6.2](chapters/01-initial-setup.md#rec-1-1-2-6-2) | Ensure nodev option set on /var/log partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.2.6.3](chapters/01-initial-setup.md#rec-1-1-2-6-3) | Ensure nosuid option set on /var/log partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.2.6.4](chapters/01-initial-setup.md#rec-1-1-2-6-4) | Ensure noexec option set on /var/log partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.2.7.1](chapters/01-initial-setup.md#rec-1-1-2-7-1) | Ensure separate partition exists for /var/log/audit | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.1.2.7.2](chapters/01-initial-setup.md#rec-1-1-2-7-2) | Ensure nodev option set on /var/log/audit partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.2.7.3](chapters/01-initial-setup.md#rec-1-1-2-7-3) | Ensure nosuid option set on /var/log/audit partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.2.7.4](chapters/01-initial-setup.md#rec-1-1-2-7-4) | Ensure noexec option set on /var/log/audit partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.2.1.1](chapters/01-initial-setup.md#rec-1-2-1-1) | Ensure GPG keys are configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [1.2.1.2](chapters/01-initial-setup.md#rec-1-2-1-2) | Ensure gpgcheck is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.2.1.3](chapters/01-initial-setup.md#rec-1-2-1-3) | Ensure repo_gpgcheck is configured | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.2.1.4](chapters/01-initial-setup.md#rec-1-2-1-4) | Ensure package manager repositories are configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [1.2.1.5](chapters/01-initial-setup.md#rec-1-2-1-5) | Ensure weak dependencies are configured | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.2.2.1](chapters/01-initial-setup.md#rec-1-2-2-1) | Ensure updates, patches, and additional security software are installed | Manual | Level 1 - Server, Level 1 - Workstation |
| [1.3.1.1](chapters/01-initial-setup.md#rec-1-3-1-1) | Ensure SELinux is installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.3.1.2](chapters/01-initial-setup.md#rec-1-3-1-2) | Ensure SELinux is not disabled in bootloader configuration | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.3.1.3](chapters/01-initial-setup.md#rec-1-3-1-3) | Ensure SELinux policy is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.3.1.4](chapters/01-initial-setup.md#rec-1-3-1-4) | Ensure the SELinux mode is not disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.3.1.5](chapters/01-initial-setup.md#rec-1-3-1-5) | Ensure the SELinux mode is enforcing | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.3.1.6](chapters/01-initial-setup.md#rec-1-3-1-6) | Ensure no unconfined services exist | Manual | Level 2 - Server, Level 2 - Workstation |
| [1.3.1.7](chapters/01-initial-setup.md#rec-1-3-1-7) | Ensure the MCS Translation Service (mcstrans) is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.3.1.8](chapters/01-initial-setup.md#rec-1-3-1-8) | Ensure SETroubleshoot is not installed | Automated | Level 1 - Server |
| [1.4.1](chapters/01-initial-setup.md#rec-1-4-1) | Ensure bootloader password is set | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.4.2](chapters/01-initial-setup.md#rec-1-4-2) | Ensure access to bootloader config is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.4.3](chapters/01-initial-setup.md#rec-1-4-3) | Ensure authentication is required when booting into rescue mode | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.4.4](chapters/01-initial-setup.md#rec-1-4-4) | Ensure authentication is required when booting into emergency mode | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.4.5](chapters/01-initial-setup.md#rec-1-4-5) | Ensure systemd ability to spawn an interactive boot process is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.5.1](chapters/01-initial-setup.md#rec-1-5-1) | Ensure fs.protected_hardlinks is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.5.2](chapters/01-initial-setup.md#rec-1-5-2) | Ensure fs.protected_symlinks is configured | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.5.3](chapters/01-initial-setup.md#rec-1-5-3) | Ensure fs.suid_dumpable is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.5.4](chapters/01-initial-setup.md#rec-1-5-4) | Ensure kernel.dmesg_restrict is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.5.5](chapters/01-initial-setup.md#rec-1-5-5) | Ensure kernel.kptr_restrict is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.5.6](chapters/01-initial-setup.md#rec-1-5-6) | Ensure kernel.randomize_va_space is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.5.7](chapters/01-initial-setup.md#rec-1-5-7) | Ensure kernel.yama.ptrace_scope is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.5.8](chapters/01-initial-setup.md#rec-1-5-8) | Ensure core file size is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.5.9](chapters/01-initial-setup.md#rec-1-5-9) | Ensure systemd-coredump ProcessSizeMax is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.5.10](chapters/01-initial-setup.md#rec-1-5-10) | Ensure systemd-coredump Storage is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.6.1](chapters/01-initial-setup.md#rec-1-6-1) | Ensure system wide crypto policy is not legacy | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.6.2](chapters/01-initial-setup.md#rec-1-6-2) | Ensure system wide crypto policy disables sha1 hash and signature support | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.6.3](chapters/01-initial-setup.md#rec-1-6-3) | Ensure system wide crypto policy macs are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.6.4](chapters/01-initial-setup.md#rec-1-6-4) | Ensure system wide crypto policy disables cbc for ssh | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.6.5](chapters/01-initial-setup.md#rec-1-6-5) | Ensure system wide crypto policy disables chacha20- poly1305 for ssh | Manual | Level 1 - Server, Level 1 - Workstation |
| [1.6.6](chapters/01-initial-setup.md#rec-1-6-6) | Ensure system wide crypto policy disables EtM for ssh | Manual | Level 1 - Server, Level 1 - Workstation |
| [1.6.7](chapters/01-initial-setup.md#rec-1-6-7) | Ensure system wide crypto policy enables post-quantum algorithms | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.7.1](chapters/01-initial-setup.md#rec-1-7-1) | Ensure /etc/motd is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.7.2](chapters/01-initial-setup.md#rec-1-7-2) | Ensure /etc/issue is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.7.3](chapters/01-initial-setup.md#rec-1-7-3) | Ensure /etc/issue.net is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.7.4](chapters/01-initial-setup.md#rec-1-7-4) | Ensure access to /etc/motd is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.7.5](chapters/01-initial-setup.md#rec-1-7-5) | Ensure access to /etc/issue is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.7.6](chapters/01-initial-setup.md#rec-1-7-6) | Ensure access to /etc/issue.net is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.8.1](chapters/01-initial-setup.md#rec-1-8-1) | Ensure GDM login banner is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.8.2](chapters/01-initial-setup.md#rec-1-8-2) | Ensure GDM disable-user-list is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.8.3](chapters/01-initial-setup.md#rec-1-8-3) | Ensure GDM screen lock is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.8.4](chapters/01-initial-setup.md#rec-1-8-4) | Ensure GDM automount is configured | Automated | Level 1 - Server, Level 2 - Workstation |
| [1.8.5](chapters/01-initial-setup.md#rec-1-8-5) | Ensure GDM autorun-never is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.8.6](chapters/01-initial-setup.md#rec-1-8-6) | Ensure XDMCP is not enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.8.7](chapters/01-initial-setup.md#rec-1-8-7) | Ensure Wayland is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.1](chapters/02-services.md#rec-2-1-1) | Ensure autofs services are not in use | Automated | Level 1 - Server, Level 2 - Workstation |
| [2.1.2](chapters/02-services.md#rec-2-1-2) | Ensure avahi daemon services are not in use | Automated | Level 1 - Server, Level 2 - Workstation |
| [2.1.3](chapters/02-services.md#rec-2-1-3) | Ensure cockpit web services are not in use | Automated | Level 2 - Server, Level 2 - Workstation |
| [2.1.4](chapters/02-services.md#rec-2-1-4) | Ensure dhcp server services are not in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.5](chapters/02-services.md#rec-2-1-5) | Ensure dns server services are not in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.6](chapters/02-services.md#rec-2-1-6) | Ensure dnsmasq services are not in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.7](chapters/02-services.md#rec-2-1-7) | Ensure samba file server services are not in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.8](chapters/02-services.md#rec-2-1-8) | Ensure ftp server services are not in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.9](chapters/02-services.md#rec-2-1-9) | Ensure message access server services are not in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.10](chapters/02-services.md#rec-2-1-10) | Ensure network file system services are not in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.11](chapters/02-services.md#rec-2-1-11) | Ensure print server services are not in use | Automated | Level 1 - Server |
| [2.1.12](chapters/02-services.md#rec-2-1-12) | Ensure rpcbind services are not in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.13](chapters/02-services.md#rec-2-1-13) | Ensure rsync services are not in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.14](chapters/02-services.md#rec-2-1-14) | Ensure snmp services are not in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.15](chapters/02-services.md#rec-2-1-15) | Ensure telnet server services are not in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.16](chapters/02-services.md#rec-2-1-16) | Ensure tftp server services are not in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.17](chapters/02-services.md#rec-2-1-17) | Ensure web proxy server services are not in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.18](chapters/02-services.md#rec-2-1-18) | Ensure web server services are not in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.19](chapters/02-services.md#rec-2-1-19) | Ensure mail transfer agents are configured for local-only mode | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.20](chapters/02-services.md#rec-2-1-20) | Ensure a graphical user interface is not in use | Automated | Level 2 - Server |
| [2.1.21](chapters/02-services.md#rec-2-1-21) | Ensure X window server services are not in use | Automated | Level 2 - Server |
| [2.1.22](chapters/02-services.md#rec-2-1-22) | Ensure Xwayland is not in use | Automated | Level 2 - Server |
| [2.1.23](chapters/02-services.md#rec-2-1-23) | Ensure only approved services are listening on a network interface | Manual | Level 1 - Server, Level 1 - Workstation |
| [2.2.1](chapters/02-services.md#rec-2-2-1) | Ensure ftp client is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.2](chapters/02-services.md#rec-2-2-2) | Ensure ldap client is not installed | Automated | Level 2 - Server, Level 2 - Workstation |
| [2.2.3](chapters/02-services.md#rec-2-2-3) | Ensure telnet client is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.4](chapters/02-services.md#rec-2-2-4) | Ensure tftp client is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.3.1](chapters/02-services.md#rec-2-3-1) | Ensure time synchronization is in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.3.2](chapters/02-services.md#rec-2-3-2) | Ensure chrony is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.3.3](chapters/02-services.md#rec-2-3-3) | Ensure chrony is not run as the root user | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.4.1.1](chapters/02-services.md#rec-2-4-1-1) | Ensure cron daemon is enabled and active | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.4.1.2](chapters/02-services.md#rec-2-4-1-2) | Ensure access to /etc/crontab is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.4.1.3](chapters/02-services.md#rec-2-4-1-3) | Ensure access to /etc/cron.hourly is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.4.1.4](chapters/02-services.md#rec-2-4-1-4) | Ensure access to /etc/cron.daily is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.4.1.5](chapters/02-services.md#rec-2-4-1-5) | Ensure access to /etc/cron.weekly is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.4.1.6](chapters/02-services.md#rec-2-4-1-6) | Ensure access to /etc/cron.monthly is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.4.1.7](chapters/02-services.md#rec-2-4-1-7) | Ensure access to /etc/cron.yearly is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.4.1.8](chapters/02-services.md#rec-2-4-1-8) | Ensure access to /etc/cron.d is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.4.1.9](chapters/02-services.md#rec-2-4-1-9) | Ensure access to crontab is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.4.2.1](chapters/02-services.md#rec-2-4-2-1) | Ensure access to at is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.1.1](chapters/03-network.md#rec-3-1-1) | Ensure IPv6 status is identified | Manual | Level 1 - Server, Level 1 - Workstation |
| [3.1.2](chapters/03-network.md#rec-3-1-2) | Ensure wireless interfaces are not available | Automated | Level 1 - Server |
| [3.1.3](chapters/03-network.md#rec-3-1-3) | Ensure bluetooth services are not in use | Automated | Level 1 - Server, Level 2 - Workstation |
| [3.2.1](chapters/03-network.md#rec-3-2-1) | Ensure dccp kernel module is not available | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.2.2](chapters/03-network.md#rec-3-2-2) | Ensure tipc kernel module is not available | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.2.3](chapters/03-network.md#rec-3-2-3) | Ensure rds kernel module is not available | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.2.4](chapters/03-network.md#rec-3-2-4) | Ensure sctp kernel module is not available | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.2.5](chapters/03-network.md#rec-3-2-5) | Ensure atm kernel module is not available | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.2.6](chapters/03-network.md#rec-3-2-6) | Ensure can kernel module is not available | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.1.1](chapters/03-network.md#rec-3-3-1-1) | Ensure net.ipv4.ip_forward is configured | Automated | Level 1 - Workstation, Level 2 - Server |
| [3.3.1.2](chapters/03-network.md#rec-3-3-1-2) | Ensure net.ipv4.conf.all.forwarding is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.1.3](chapters/03-network.md#rec-3-3-1-3) | Ensure net.ipv4.conf.default.forwarding is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.1.4](chapters/03-network.md#rec-3-3-1-4) | Ensure net.ipv4.conf.all.send_redirects is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.1.5](chapters/03-network.md#rec-3-3-1-5) | Ensure net.ipv4.conf.default.send_redirects is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.1.6](chapters/03-network.md#rec-3-3-1-6) | Ensure net.ipv4.icmp_ignore_bogus_error_responses is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.1.7](chapters/03-network.md#rec-3-3-1-7) | Ensure net.ipv4.icmp_echo_ignore_broadcasts is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.1.8](chapters/03-network.md#rec-3-3-1-8) | Ensure net.ipv4.conf.all.accept_redirects is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.1.9](chapters/03-network.md#rec-3-3-1-9) | Ensure net.ipv4.conf.default.accept_redirects is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.1.10](chapters/03-network.md#rec-3-3-1-10) | Ensure net.ipv4.conf.all.secure_redirects is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.1.11](chapters/03-network.md#rec-3-3-1-11) | Ensure net.ipv4.conf.default.secure_redirects is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.1.12](chapters/03-network.md#rec-3-3-1-12) | Ensure net.ipv4.conf.all.rp_filter is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.1.13](chapters/03-network.md#rec-3-3-1-13) | Ensure net.ipv4.conf.default.rp_filter is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.1.14](chapters/03-network.md#rec-3-3-1-14) | Ensure net.ipv4.conf.all.accept_source_route is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.1.15](chapters/03-network.md#rec-3-3-1-15) | Ensure net.ipv4.conf.default.accept_source_route is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.1.16](chapters/03-network.md#rec-3-3-1-16) | Ensure net.ipv4.conf.all.log_martians is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.1.17](chapters/03-network.md#rec-3-3-1-17) | Ensure net.ipv4.conf.default.log_martians is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.1.18](chapters/03-network.md#rec-3-3-1-18) | Ensure net.ipv4.tcp_syncookies is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.1.19](chapters/03-network.md#rec-3-3-1-19) | Ensure net.ipv4.conf.all.route_localnet is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.1.20](chapters/03-network.md#rec-3-3-1-20) | Ensure net.ipv4.conf.default.route_localnet is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.2.1](chapters/03-network.md#rec-3-3-2-1) | Ensure net.ipv6.conf.all.forwarding is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.2.2](chapters/03-network.md#rec-3-3-2-2) | Ensure net.ipv6.conf.default.forwarding is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.2.3](chapters/03-network.md#rec-3-3-2-3) | Ensure net.ipv6.conf.all.accept_redirects is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.2.4](chapters/03-network.md#rec-3-3-2-4) | Ensure net.ipv6.conf.default.accept_redirects is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.2.5](chapters/03-network.md#rec-3-3-2-5) | Ensure net.ipv6.conf.all.accept_source_route is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.2.6](chapters/03-network.md#rec-3-3-2-6) | Ensure net.ipv6.conf.default.accept_source_route is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.2.7](chapters/03-network.md#rec-3-3-2-7) | Ensure net.ipv6.conf.all.accept_ra is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.2.8](chapters/03-network.md#rec-3-3-2-8) | Ensure net.ipv6.conf.default.accept_ra is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.1.1](chapters/04-host-based-firewall.md#rec-4-1-1) | Ensure firewalld is installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.1.2](chapters/04-host-based-firewall.md#rec-4-1-2) | Ensure firewalld backend is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.1.3](chapters/04-host-based-firewall.md#rec-4-1-3) | Ensure firewalld.service is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.1.4](chapters/04-host-based-firewall.md#rec-4-1-4) | Ensure firewalld active zone target is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.1.5](chapters/04-host-based-firewall.md#rec-4-1-5) | Ensure firewalld loopback traffic is configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [4.1.6](chapters/04-host-based-firewall.md#rec-4-1-6) | Ensure firewalld loopback source address traffic is configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [4.1.7](chapters/04-host-based-firewall.md#rec-4-1-7) | Ensure firewalld services and ports are configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [4.1.8](chapters/04-host-based-firewall.md#rec-4-1-8) | Ensure firewalld default zone is set to drop | Manual | Level 2 - Server, Level 2 - Workstation |
| [4.1.9](chapters/04-host-based-firewall.md#rec-4-1-9) | Ensure conflicting firewall utilities are not in use with firewalld | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.1.10](chapters/04-host-based-firewall.md#rec-4-1-10) | Ensure firewalld logs denied packets | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.11](chapters/04-host-based-firewall.md#rec-4-1-11) | Ensure firewalld blocks ICMP timestamp requests and replies | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.1.1](chapters/05-access-control.md#rec-5-1-1) | Ensure access to /etc/ssh/sshd_config is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.2](chapters/05-access-control.md#rec-5-1-2) | Ensure access to /etc/ssh/sshd_config.d/ directory is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.3](chapters/05-access-control.md#rec-5-1-3) | Ensure access to SSH private host key files is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.4](chapters/05-access-control.md#rec-5-1-4) | Ensure access to SSH public host key files is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.5](chapters/05-access-control.md#rec-5-1-5) | Ensure sshd Ciphers are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.6](chapters/05-access-control.md#rec-5-1-6) | Ensure sshd KexAlgorithms is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.7](chapters/05-access-control.md#rec-5-1-7) | Ensure sshd MACs are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.8](chapters/05-access-control.md#rec-5-1-8) | Ensure sshd access is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.9](chapters/05-access-control.md#rec-5-1-9) | Ensure sshd Banner is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.10](chapters/05-access-control.md#rec-5-1-10) | Ensure sshd ClientAliveInterval and ClientAliveCountMax are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.11](chapters/05-access-control.md#rec-5-1-11) | Ensure sshd DisableForwarding is enabled | Automated | Level 1 - Workstation, Level 2 - Server |
| [5.1.12](chapters/05-access-control.md#rec-5-1-12) | Ensure sshd GSSAPIAuthentication is disabled | Automated | Level 1 - Workstation, Level 2 - Server |
| [5.1.13](chapters/05-access-control.md#rec-5-1-13) | Ensure sshd HostbasedAuthentication is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.14](chapters/05-access-control.md#rec-5-1-14) | Ensure sshd IgnoreRhosts is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.15](chapters/05-access-control.md#rec-5-1-15) | Ensure sshd LoginGraceTime is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.16](chapters/05-access-control.md#rec-5-1-16) | Ensure sshd LogLevel is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.17](chapters/05-access-control.md#rec-5-1-17) | Ensure sshd MaxAuthTries is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.18](chapters/05-access-control.md#rec-5-1-18) | Ensure sshd MaxStartups is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.19](chapters/05-access-control.md#rec-5-1-19) | Ensure sshd MaxSessions is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.20](chapters/05-access-control.md#rec-5-1-20) | Ensure sshd PermitEmptyPasswords is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.21](chapters/05-access-control.md#rec-5-1-21) | Ensure sshd PermitRootLogin is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.22](chapters/05-access-control.md#rec-5-1-22) | Ensure sshd PermitUserEnvironment is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.23](chapters/05-access-control.md#rec-5-1-23) | Ensure sshd UsePAM is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.1](chapters/05-access-control.md#rec-5-2-1) | Ensure sudo is installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.2](chapters/05-access-control.md#rec-5-2-2) | Ensure access on sudoers configuration files is configured | Automated | Level 1 - Server |
| [5.2.3](chapters/05-access-control.md#rec-5-2-3) | Ensure access on the /etc/sudoers.d directory is configured | Automated | Level 1 - Server |
| [5.2.4](chapters/05-access-control.md#rec-5-2-4) | Ensure sudo commands use pty | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.5](chapters/05-access-control.md#rec-5-2-5) | Ensure sudo log file exists | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.6](chapters/05-access-control.md#rec-5-2-6) | Ensure users must provide password for escalation | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.2.7](chapters/05-access-control.md#rec-5-2-7) | Ensure re-authentication for privilege escalation is not disabled globally | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.8](chapters/05-access-control.md#rec-5-2-8) | Ensure sudo pwfeedback is configured | Automated | Level 1 - Server |
| [5.2.9](chapters/05-access-control.md#rec-5-2-9) | Ensure sudo visiblepw is configured | Automated | Level 1 - Server |
| [5.2.10](chapters/05-access-control.md#rec-5-2-10) | Ensure sudo timestamp_timeout is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.11](chapters/05-access-control.md#rec-5-2-11) | Ensure sudo timestamp_type is configured | Automated | Level 1 - Server |
| [5.2.12](chapters/05-access-control.md#rec-5-2-12) | Ensure access to the su command is restricted | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.1.1](chapters/05-access-control.md#rec-5-3-1-1) | Ensure latest version of pam is installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.1.2](chapters/05-access-control.md#rec-5-3-1-2) | Ensure latest version of authselect is installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.1.3](chapters/05-access-control.md#rec-5-3-1-3) | Ensure latest version of libpwquality is installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.2.1](chapters/05-access-control.md#rec-5-3-2-1) | Ensure PAM is managed by an active authselect profile | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.2.2](chapters/05-access-control.md#rec-5-3-2-2) | Ensure pam_faillock module is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.2.3](chapters/05-access-control.md#rec-5-3-2-3) | Ensure pam_pwquality module is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.2.4](chapters/05-access-control.md#rec-5-3-2-4) | Ensure pam_pwhistory module is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.2.5](chapters/05-access-control.md#rec-5-3-2-5) | Ensure pam_unix module is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.3.1.1](chapters/05-access-control.md#rec-5-3-3-1-1) | Ensure password failed attempts lockout is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.3.1.2](chapters/05-access-control.md#rec-5-3-3-1-2) | Ensure password unlock time is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.3.1.3](chapters/05-access-control.md#rec-5-3-3-1-3) | Ensure password failed attempts lockout includes root account | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.3.3.2.1](chapters/05-access-control.md#rec-5-3-3-2-1) | Ensure password number of changed characters is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.3.2.2](chapters/05-access-control.md#rec-5-3-3-2-2) | Ensure password length is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.3.2.3](chapters/05-access-control.md#rec-5-3-3-2-3) | Ensure password complexity is configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [5.3.3.2.4](chapters/05-access-control.md#rec-5-3-3-2-4) | Ensure password same consecutive characters is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.3.2.5](chapters/05-access-control.md#rec-5-3-3-2-5) | Ensure password maximum sequential characters is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.3.2.6](chapters/05-access-control.md#rec-5-3-3-2-6) | Ensure password dictionary check is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.3.2.7](chapters/05-access-control.md#rec-5-3-3-2-7) | Ensure password quality is enforced for the root user | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.3.3.1](chapters/05-access-control.md#rec-5-3-3-3-1) | Ensure password history remember is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.3.3.2](chapters/05-access-control.md#rec-5-3-3-3-2) | Ensure password history is enforced for the root user | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.3.3.3](chapters/05-access-control.md#rec-5-3-3-3-3) | Ensure pam_pwhistory includes use_authtok | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.3.4.1](chapters/05-access-control.md#rec-5-3-3-4-1) | Ensure pam_unix does not include nullok | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.3.4.2](chapters/05-access-control.md#rec-5-3-3-4-2) | Ensure pam_unix does not include remember | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.3.4.3](chapters/05-access-control.md#rec-5-3-3-4-3) | Ensure pam_unix includes a strong password hashing algorithm | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.3.4.4](chapters/05-access-control.md#rec-5-3-3-4-4) | Ensure pam_unix includes use_authtok | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.1.1](chapters/05-access-control.md#rec-5-4-1-1) | Ensure password expiration is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.1.2](chapters/05-access-control.md#rec-5-4-1-2) | Ensure minimum password days is configured | Manual | Level 2 - Server, Level 2 - Workstation |
| [5.4.1.3](chapters/05-access-control.md#rec-5-4-1-3) | Ensure password expiration warning days is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.1.4](chapters/05-access-control.md#rec-5-4-1-4) | Ensure strong password hashing algorithm is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.1.5](chapters/05-access-control.md#rec-5-4-1-5) | Ensure inactive password lock is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.1.6](chapters/05-access-control.md#rec-5-4-1-6) | Ensure all users last password change date is in the past | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.2.1](chapters/05-access-control.md#rec-5-4-2-1) | Ensure root is the only UID 0 account | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.2.2](chapters/05-access-control.md#rec-5-4-2-2) | Ensure root is the only GID 0 account | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.2.3](chapters/05-access-control.md#rec-5-4-2-3) | Ensure group root is the only GID 0 group | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.2.4](chapters/05-access-control.md#rec-5-4-2-4) | Ensure root account access is controlled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.2.5](chapters/05-access-control.md#rec-5-4-2-5) | Ensure root path integrity | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.2.6](chapters/05-access-control.md#rec-5-4-2-6) | Ensure root user umask is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.2.7](chapters/05-access-control.md#rec-5-4-2-7) | Ensure system accounts do not have a valid login shell | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.2.8](chapters/05-access-control.md#rec-5-4-2-8) | Ensure accounts without a valid login shell are locked | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.3.1](chapters/05-access-control.md#rec-5-4-3-1) | Ensure nologin is not listed in /etc/shells | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.4.3.2](chapters/05-access-control.md#rec-5-4-3-2) | Ensure default user shell timeout is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.3.3](chapters/05-access-control.md#rec-5-4-3-3) | Ensure default user umask is configured in /etc/login.defs | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.3.4](chapters/05-access-control.md#rec-5-4-3-4) | Ensure default user umask is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.1.1](chapters/06-logging-and-auditing.md#rec-6-1-1-1) | Ensure journald service is active | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.1.2](chapters/06-logging-and-auditing.md#rec-6-1-1-2) | Ensure systemd-journal-remote is not in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.1.3](chapters/06-logging-and-auditing.md#rec-6-1-1-3) | Ensure journald is configured to send logs to rsyslog | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.1.4](chapters/06-logging-and-auditing.md#rec-6-1-1-4) | Ensure journald log file rotation is configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [6.1.1.5](chapters/06-logging-and-auditing.md#rec-6-1-1-5) | Ensure journald log file access is configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [6.1.2.1](chapters/06-logging-and-auditing.md#rec-6-1-2-1) | Ensure rsyslog is installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.2.2](chapters/06-logging-and-auditing.md#rec-6-1-2-2) | Ensure rsyslog service is enabled and active | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.2.3](chapters/06-logging-and-auditing.md#rec-6-1-2-3) | Ensure rsyslog log file creation mode is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.2.4](chapters/06-logging-and-auditing.md#rec-6-1-2-4) | Ensure access to rsyslog configuration files is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.2.5](chapters/06-logging-and-auditing.md#rec-6-1-2-5) | Ensure access to the /etc/rsyslog.d directory is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.2.6](chapters/06-logging-and-auditing.md#rec-6-1-2-6) | Ensure access to the rsyslog work directory is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.2.7](chapters/06-logging-and-auditing.md#rec-6-1-2-7) | Ensure rsyslog is not configured as a log server | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.2.8](chapters/06-logging-and-auditing.md#rec-6-1-2-8) | Ensure rsyslog logging rules are configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [6.1.2.9](chapters/06-logging-and-auditing.md#rec-6-1-2-9) | Ensure rsyslog is configured to send logs to a remote log host | Manual | Level 1 - Server, Level 1 - Workstation |
| [6.1.2.10](chapters/06-logging-and-auditing.md#rec-6-1-2-10) | Ensure a rsyslog TLS network stream driver is installed | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.1.2.11](chapters/06-logging-and-auditing.md#rec-6-1-2-11) | Ensure rsyslog network forwarding uses TLS | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.1.2.12](chapters/06-logging-and-auditing.md#rec-6-1-2-12) | Ensure rsyslog TLS CA certificate is configured | Manual | Level 2 - Server, Level 2 - Workstation |
| [6.1.2.13](chapters/06-logging-and-auditing.md#rec-6-1-2-13) | Ensure rsyslog TLS client certificate is configured | Manual | Level 2 - Server, Level 2 - Workstation |
| [6.1.2.14](chapters/06-logging-and-auditing.md#rec-6-1-2-14) | Ensure logrotate is configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [6.1.3.1](chapters/06-logging-and-auditing.md#rec-6-1-3-1) | Ensure access to all logfiles has been configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.1.1](chapters/06-logging-and-auditing.md#rec-6-2-1-1) | Ensure auditd packages are installed | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.1.2](chapters/06-logging-and-auditing.md#rec-6-2-1-2) | Ensure auditing for processes that start prior to auditd is enabled | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.1.3](chapters/06-logging-and-auditing.md#rec-6-2-1-3) | Ensure audit_backlog_limit is configured | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.1.4](chapters/06-logging-and-auditing.md#rec-6-2-1-4) | Ensure auditd service is enabled and active | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.2.1](chapters/06-logging-and-auditing.md#rec-6-2-2-1) | Ensure audit log storage size is configured | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.2.2](chapters/06-logging-and-auditing.md#rec-6-2-2-2) | Ensure audit logs are not automatically deleted | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.2.3](chapters/06-logging-and-auditing.md#rec-6-2-2-3) | Ensure system is disabled when audit logs are full | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.2.4](chapters/06-logging-and-auditing.md#rec-6-2-2-4) | Ensure system warns when audit logs are low on space | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.1](chapters/06-logging-and-auditing.md#rec-6-2-3-1) | Ensure modification of the /etc/sudoers file is collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.2](chapters/06-logging-and-auditing.md#rec-6-2-3-2) | Ensure actions as another user are always logged | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.3](chapters/06-logging-and-auditing.md#rec-6-2-3-3) | Ensure events that modify the sudo log file are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.4](chapters/06-logging-and-auditing.md#rec-6-2-3-4) | Ensure events that modify date and time information are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.5](chapters/06-logging-and-auditing.md#rec-6-2-3-5) | Ensure events that modify sethostname and setdomainname are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.6](chapters/06-logging-and-auditing.md#rec-6-2-3-6) | Ensure events that modify /etc/issue and /etc/issue.net are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.7](chapters/06-logging-and-auditing.md#rec-6-2-3-7) | Ensure events that modify /etc/hosts and /etc/hostname are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.8](chapters/06-logging-and-auditing.md#rec-6-2-3-8) | Ensure events that modify /etc/sysconfig/network and /etc/NetworkManager/system-connections/ are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.9](chapters/06-logging-and-auditing.md#rec-6-2-3-9) | Ensure events that modify /etc/NetworkManager directory are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.10](chapters/06-logging-and-auditing.md#rec-6-2-3-10) | Ensure use of privileged commands are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.11](chapters/06-logging-and-auditing.md#rec-6-2-3-11) | Ensure unsuccessful file access attempts are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.12](chapters/06-logging-and-auditing.md#rec-6-2-3-12) | Ensure events that modify /etc/group information are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.13](chapters/06-logging-and-auditing.md#rec-6-2-3-13) | Ensure events that modify /etc/passwd information are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.14](chapters/06-logging-and-auditing.md#rec-6-2-3-14) | Ensure events that modify /etc/shadow and /etc/gshadow are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.15](chapters/06-logging-and-auditing.md#rec-6-2-3-15) | Ensure events that modify /etc/security/opasswd are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.16](chapters/06-logging-and-auditing.md#rec-6-2-3-16) | Ensure events that modify /etc/nsswitch.conf file are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.17](chapters/06-logging-and-auditing.md#rec-6-2-3-17) | Ensure events that modify /etc/pam.conf and /etc/pam.d/ information are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.18](chapters/06-logging-and-auditing.md#rec-6-2-3-18) | Ensure discretionary access control permission modification events chmod,fchmod,fchmodat are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.19](chapters/06-logging-and-auditing.md#rec-6-2-3-19) | Ensure discretionary access control permission modification events chown,fchown,lchown,fchownat are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.20](chapters/06-logging-and-auditing.md#rec-6-2-3-20) | Ensure discretionary access control permission modification events setxattr,lsetxattr,fsetxattr,removexattr,lremovexattr,fremovexattr collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.21](chapters/06-logging-and-auditing.md#rec-6-2-3-21) | Ensure successful file system mounts are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.22](chapters/06-logging-and-auditing.md#rec-6-2-3-22) | Ensure session initiation information is collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.23](chapters/06-logging-and-auditing.md#rec-6-2-3-23) | Ensure login and logout events are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.24](chapters/06-logging-and-auditing.md#rec-6-2-3-24) | Ensure unlink file deletion events by users are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.25](chapters/06-logging-and-auditing.md#rec-6-2-3-25) | Ensure rename file deletion events by users are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.26](chapters/06-logging-and-auditing.md#rec-6-2-3-26) | Ensure events that modify the system's Mandatory Access Controls are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.27](chapters/06-logging-and-auditing.md#rec-6-2-3-27) | Ensure successful and unsuccessful attempts to use the chcon command are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.28](chapters/06-logging-and-auditing.md#rec-6-2-3-28) | Ensure successful and unsuccessful attempts to use the setfacl command are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.29](chapters/06-logging-and-auditing.md#rec-6-2-3-29) | Ensure successful and unsuccessful attempts to use the chacl command are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.30](chapters/06-logging-and-auditing.md#rec-6-2-3-30) | Ensure successful and unsuccessful attempts to use the usermod command are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.31](chapters/06-logging-and-auditing.md#rec-6-2-3-31) | Ensure kernel module loading unloading and modification is collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.32](chapters/06-logging-and-auditing.md#rec-6-2-3-32) | Ensure kernel "init_module" and "finit_module" loading unloading and modification is collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.33](chapters/06-logging-and-auditing.md#rec-6-2-3-33) | Ensure kernel "delete_module" loading unloading and modification is collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.34](chapters/06-logging-and-auditing.md#rec-6-2-3-34) | Ensure the audit configuration is loaded regardless of errors | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.35](chapters/06-logging-and-auditing.md#rec-6-2-3-35) | Ensure the audit configuration is immutable | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.3.36](chapters/06-logging-and-auditing.md#rec-6-2-3-36) | Ensure the running and on disk configuration is the same | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.4.1](chapters/06-logging-and-auditing.md#rec-6-2-4-1) | Ensure the audit log file directory mode is configured | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.4.2](chapters/06-logging-and-auditing.md#rec-6-2-4-2) | Ensure audit log files mode is configured | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.4.3](chapters/06-logging-and-auditing.md#rec-6-2-4-3) | Ensure audit log files owner is configured | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.4.4](chapters/06-logging-and-auditing.md#rec-6-2-4-4) | Ensure audit log files group owner is configured | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.4.5](chapters/06-logging-and-auditing.md#rec-6-2-4-5) | Ensure audit configuration files mode is configured | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.4.6](chapters/06-logging-and-auditing.md#rec-6-2-4-6) | Ensure audit configuration files owner is configured | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.4.7](chapters/06-logging-and-auditing.md#rec-6-2-4-7) | Ensure audit configuration files group owner is configured | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.4.8](chapters/06-logging-and-auditing.md#rec-6-2-4-8) | Ensure audit tools mode is configured | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.4.9](chapters/06-logging-and-auditing.md#rec-6-2-4-9) | Ensure audit tools owner is configured | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.2.4.10](chapters/06-logging-and-auditing.md#rec-6-2-4-10) | Ensure audit tools group owner is configured | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.3.1](chapters/06-logging-and-auditing.md#rec-6-3-1) | Ensure AIDE is installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.3.2](chapters/06-logging-and-auditing.md#rec-6-3-2) | Ensure filesystem integrity is regularly checked | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.3.3](chapters/06-logging-and-auditing.md#rec-6-3-3) | Ensure cryptographic mechanisms are used to protect the integrity of audit tools | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.3.4](chapters/06-logging-and-auditing.md#rec-6-3-4) | Ensure report_url is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.1.1](chapters/07-system-maintenance.md#rec-7-1-1) | Ensure access to /etc/passwd is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.1.2](chapters/07-system-maintenance.md#rec-7-1-2) | Ensure access to /etc/passwd- is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.1.3](chapters/07-system-maintenance.md#rec-7-1-3) | Ensure access to /etc/group is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.1.4](chapters/07-system-maintenance.md#rec-7-1-4) | Ensure access to /etc/group- is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.1.5](chapters/07-system-maintenance.md#rec-7-1-5) | Ensure access to /etc/shadow is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.1.6](chapters/07-system-maintenance.md#rec-7-1-6) | Ensure access to /etc/shadow- is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.1.7](chapters/07-system-maintenance.md#rec-7-1-7) | Ensure access to /etc/gshadow is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.1.8](chapters/07-system-maintenance.md#rec-7-1-8) | Ensure access to /etc/gshadow- is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.1.9](chapters/07-system-maintenance.md#rec-7-1-9) | Ensure access to /etc/shells is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.1.10](chapters/07-system-maintenance.md#rec-7-1-10) | Ensure access to /etc/security/opasswd is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.1.11](chapters/07-system-maintenance.md#rec-7-1-11) | Ensure world writable files and directories are secured | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.1.12](chapters/07-system-maintenance.md#rec-7-1-12) | Ensure no files or directories without an owner and a group exist | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.1.13](chapters/07-system-maintenance.md#rec-7-1-13) | Ensure SUID and SGID files are reviewed | Manual | Level 1 - Server, Level 1 - Workstation |
| [7.2.1](chapters/07-system-maintenance.md#rec-7-2-1) | Ensure accounts in /etc/passwd use shadowed passwords | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.2.2](chapters/07-system-maintenance.md#rec-7-2-2) | Ensure /etc/shadow password fields are not empty | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.2.3](chapters/07-system-maintenance.md#rec-7-2-3) | Ensure all groups in /etc/passwd exist in /etc/group | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.2.4](chapters/07-system-maintenance.md#rec-7-2-4) | Ensure no duplicate UIDs exist | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.2.5](chapters/07-system-maintenance.md#rec-7-2-5) | Ensure no duplicate GIDs exist | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.2.6](chapters/07-system-maintenance.md#rec-7-2-6) | Ensure no duplicate user names exist | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.2.7](chapters/07-system-maintenance.md#rec-7-2-7) | Ensure no duplicate group names exist | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.2.8](chapters/07-system-maintenance.md#rec-7-2-8) | Ensure local interactive user home directories are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.2.9](chapters/07-system-maintenance.md#rec-7-2-9) | Ensure local interactive user dot files access is configured | Automated | Level 1 - Server, Level 1 - Workstation |
