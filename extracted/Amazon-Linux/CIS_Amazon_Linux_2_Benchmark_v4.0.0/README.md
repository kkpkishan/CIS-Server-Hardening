# CIS Amazon Linux 2 Benchmark v4.0.0

Source PDF: `CIS_Amazon_Linux_2_Benchmark_v4.0.0.pdf` · released 03-26-2026

| | |
|---|---|
| Recommendations | 287 |
| Assessment status | not stated in this PDF |
| Level 1 / Level 2 | 225 / 62 |
| Word coverage | 123,708 / 123,708 words of the PDF |
| Validation | **PASS_WITH_WARNINGS** (0 errors, 1 warnings; see `validation.json`) |
| CIS code that does not run as printed | 1 blocks, corrected copy added next to each |
| Misprinted headings repaired | 0 recommendations |
| In the Summary Table, missing from the PDF body | none |

Machine-readable: `benchmark.json` (all fields, code blocks with roles) · `index.csv`

## Chapters

- [1 Initial Setup](chapters/01-initial-setup.md)
- [2 Services](chapters/02-services.md)
- [3 Network](chapters/03-network.md)
- [4 Host Based Firewall](chapters/04-host-based-firewall.md)
- [5 Access, Authentication and Authorization](chapters/05-access-authentication-and-authorization.md)
- [6 Logging and Auditing](chapters/06-logging-and-auditing.md)
- [7 System Maintenance](chapters/07-system-maintenance.md)

## Target technology

**This is the final release of the CIS Benchmark for Amazon Linux 2 (AL2). AL2 will** **reach its end of life (EOL) and end of standard support on June 30, 2026. CIS** **encourages you to migrate to a more recent, supported version of this** **technology.**

This document provides prescriptive guidance for establishing a secure configuration posture for Amazon Linux 2 running on x86_64 platforms.

This guide was developed and tested against Amazon Linux 2 Kernel-5.10

The guidance within broadly assumes that operations are being performed as the `root` user, and executed under the default Bash version for the applicable distribution. Operations performed using `sudo` instead of the `root` user, or executed under another shell, may produce unexpected results, or fail to make the intended changes to the system. Non-root users may not be able to access certain areas of the system, especially after remediation has been performed. It is advisable to verify `root` users path integrity and the integrity of any programs being run prior to execution of commands and scripts included in this benchmark.

The default prompt for the `root` user is `#`, and as such all sample commands will have `#` as an additional indication that it is to be executed as `root`.

To obtain the latest version of this guide, please visit http://workbench.cisecurity.org. If you have questions, comments, or have identified ways to improve this guide, please write us at feedback@cisecurity.org.

## Profile definitions

The following configuration profiles are defined by this Benchmark:

- **Level 1 - Server**

Items in this profile are intended to:

`o` be practical and prudent. `o` provide a clear security benefit; and `o` not inhibit the utility of the technology beyond acceptable means.

This profile is intended for servers.

- **Level 2 - Server**

This profile extends the "Level 1 - Server" profile. Items in this profile exhibit one or more of the following characteristics:

`o` are intended for environments or use cases where security is paramount. `o` acts as defense in depth measure. `o` may negatively inhibit the utility or performance of the technology.

This profile is intended for servers.

## Recommendations

| ID | Title | Status | Profile |
|---|---|---|---|
| [1.1.1.1](chapters/01-initial-setup.md#rec-1-1-1-1) | Ensure cramfs kernel module is not available |  | Level 1 - Server |
| [1.1.1.2](chapters/01-initial-setup.md#rec-1-1-1-2) | Ensure hfs kernel module is not available |  | Level 1 - Server |
| [1.1.1.3](chapters/01-initial-setup.md#rec-1-1-1-3) | Ensure hfsplus kernel module is not available |  | Level 1 - Server |
| [1.1.1.4](chapters/01-initial-setup.md#rec-1-1-1-4) | Ensure overlay kernel module is not available |  | Level 1 - Server |
| [1.1.1.5](chapters/01-initial-setup.md#rec-1-1-1-5) | Ensure squashfs kernel module is not available |  | Level 1 - Server |
| [1.1.1.6](chapters/01-initial-setup.md#rec-1-1-1-6) | Ensure udf kernel module is not available |  | Level 1 - Server |
| [1.1.1.7](chapters/01-initial-setup.md#rec-1-1-1-7) | Ensure unused filesystems kernel modules are not available |  | Level 1 - Server |
| [1.1.2.1.1](chapters/01-initial-setup.md#rec-1-1-2-1-1) | Ensure /tmp is tmpfs or a separate partition |  | Level 1 - Server |
| [1.1.2.1.2](chapters/01-initial-setup.md#rec-1-1-2-1-2) | Ensure nodev option set on /tmp partition |  | Level 1 - Server |
| [1.1.2.1.3](chapters/01-initial-setup.md#rec-1-1-2-1-3) | Ensure nosuid option set on /tmp partition |  | Level 1 - Server |
| [1.1.2.1.4](chapters/01-initial-setup.md#rec-1-1-2-1-4) | Ensure noexec option set on /tmp partition |  | Level 1 - Server |
| [1.1.2.2.1](chapters/01-initial-setup.md#rec-1-1-2-2-1) | Ensure /dev/shm is tmpfs |  | Level 1 - Server |
| [1.1.2.2.2](chapters/01-initial-setup.md#rec-1-1-2-2-2) | Ensure nodev option set on /dev/shm partition |  | Level 1 - Server |
| [1.1.2.2.3](chapters/01-initial-setup.md#rec-1-1-2-2-3) | Ensure nosuid option set on /dev/shm partition |  | Level 1 - Server |
| [1.1.2.2.4](chapters/01-initial-setup.md#rec-1-1-2-2-4) | Ensure noexec option set on /dev/shm partition |  | Level 1 - Server |
| [1.1.2.3.1](chapters/01-initial-setup.md#rec-1-1-2-3-1) | Ensure separate partition exists for /home |  | Level 2 - Server |
| [1.1.2.3.2](chapters/01-initial-setup.md#rec-1-1-2-3-2) | Ensure nodev option set on /home partition |  | Level 1 - Server |
| [1.1.2.3.3](chapters/01-initial-setup.md#rec-1-1-2-3-3) | Ensure nosuid option set on /home partition |  | Level 1 - Server |
| [1.1.2.4.1](chapters/01-initial-setup.md#rec-1-1-2-4-1) | Ensure separate partition exists for /var |  | Level 2 - Server |
| [1.1.2.4.2](chapters/01-initial-setup.md#rec-1-1-2-4-2) | Ensure nodev option set on /var partition |  | Level 1 - Server |
| [1.1.2.4.3](chapters/01-initial-setup.md#rec-1-1-2-4-3) | Ensure nosuid option set on /var partition |  | Level 1 - Server |
| [1.1.2.5.1](chapters/01-initial-setup.md#rec-1-1-2-5-1) | Ensure separate partition exists for /var/tmp |  | Level 2 - Server |
| [1.1.2.5.2](chapters/01-initial-setup.md#rec-1-1-2-5-2) | Ensure nodev option set on /var/tmp partition |  | Level 1 - Server |
| [1.1.2.5.3](chapters/01-initial-setup.md#rec-1-1-2-5-3) | Ensure nosuid option set on /var/tmp partition |  | Level 1 - Server |
| [1.1.2.5.4](chapters/01-initial-setup.md#rec-1-1-2-5-4) | Ensure noexec option set on /var/tmp partition |  | Level 1 - Server |
| [1.1.2.6.1](chapters/01-initial-setup.md#rec-1-1-2-6-1) | Ensure separate partition exists for /var/log |  | Level 2 - Server |
| [1.1.2.6.2](chapters/01-initial-setup.md#rec-1-1-2-6-2) | Ensure nodev option set on /var/log partition |  | Level 1 - Server |
| [1.1.2.6.3](chapters/01-initial-setup.md#rec-1-1-2-6-3) | Ensure nosuid option set on /var/log partition |  | Level 1 - Server |
| [1.1.2.6.4](chapters/01-initial-setup.md#rec-1-1-2-6-4) | Ensure noexec option set on /var/log partition |  | Level 1 - Server |
| [1.1.2.7.1](chapters/01-initial-setup.md#rec-1-1-2-7-1) | Ensure separate partition exists for /var/log/audit |  | Level 1 - Server |
| [1.1.2.7.2](chapters/01-initial-setup.md#rec-1-1-2-7-2) | Ensure nodev option set on /var/log/audit partition |  | Level 1 - Server |
| [1.1.2.7.3](chapters/01-initial-setup.md#rec-1-1-2-7-3) | Ensure nosuid option set on /var/log/audit partition |  | Level 1 - Server |
| [1.1.2.7.4](chapters/01-initial-setup.md#rec-1-1-2-7-4) | Ensure noexec option set on /var/log/audit partition |  | Level 1 - Server |
| [1.2.1](chapters/01-initial-setup.md#rec-1-2-1) | Ensure GPG keys are configured |  | Level 1 - Server |
| [1.2.2](chapters/01-initial-setup.md#rec-1-2-2) | Ensure gpgcheck is globally activated |  | Level 1 - Server |
| [1.2.3](chapters/01-initial-setup.md#rec-1-2-3) | Ensure repo_gpgcheck is globally activated |  | Level 2 - Server |
| [1.2.4](chapters/01-initial-setup.md#rec-1-2-4) | Ensure package manager repositories are configured |  | Level 1 - Server |
| [1.2.5](chapters/01-initial-setup.md#rec-1-2-5) | Ensure updates, patches, and additional security software are installed |  | Level 1 - Server |
| [1.3.1](chapters/01-initial-setup.md#rec-1-3-1) | Ensure authentication required for single user mode |  | Level 1 - Server |
| [1.4.1.1](chapters/01-initial-setup.md#rec-1-4-1-1) | Ensure SELinux is installed |  | Level 1 - Server |
| [1.4.1.2](chapters/01-initial-setup.md#rec-1-4-1-2) | Ensure SELinux is not disabled in bootloader configuration |  | Level 1 - Server |
| [1.4.1.3](chapters/01-initial-setup.md#rec-1-4-1-3) | Ensure SELinux policy is configured |  | Level 1 - Server |
| [1.4.1.4](chapters/01-initial-setup.md#rec-1-4-1-4) | Ensure the SELinux mode is not disabled |  | Level 1 - Server |
| [1.4.1.5](chapters/01-initial-setup.md#rec-1-4-1-5) | Ensure the SELinux mode is enforcing |  | Level 2 - Server |
| [1.4.1.6](chapters/01-initial-setup.md#rec-1-4-1-6) | Ensure no unconfined services exist |  | Level 2 - Server |
| [1.4.1.7](chapters/01-initial-setup.md#rec-1-4-1-7) | Ensure the MCS Translation Service (mcstrans) is not installed |  | Level 1 - Server |
| [1.5.1](chapters/01-initial-setup.md#rec-1-5-1) | Ensure core file size is configured |  | Level 1 - Server |
| [1.5.2](chapters/01-initial-setup.md#rec-1-5-2) | Ensure fs.protected_hardlinks is configured |  | Level 1 - Server |
| [1.5.3](chapters/01-initial-setup.md#rec-1-5-3) | Ensure fs.protected_symlinks is configured |  | Level 1 - Server |
| [1.5.4](chapters/01-initial-setup.md#rec-1-5-4) | Ensure fs.suid_dumpable is configured |  | Level 1 - Server |
| [1.5.5](chapters/01-initial-setup.md#rec-1-5-5) | Ensure kernel.dmesg_restrict is configured |  | Level 1 - Server |
| [1.5.6](chapters/01-initial-setup.md#rec-1-5-6) | Ensure kernel.kptr_restrict is configured |  | Level 1 - Server |
| [1.5.7](chapters/01-initial-setup.md#rec-1-5-7) | Ensure kernel.yama.ptrace_scope is configured |  | Level 1 - Server |
| [1.5.8](chapters/01-initial-setup.md#rec-1-5-8) | Ensure kernel.randomize_va_space is configured |  | Level 1 - Server |
| [1.5.9](chapters/01-initial-setup.md#rec-1-5-9) | Ensure systemd-coredump ProcessSizeMax is configured |  | Level 1 - Server |
| [1.5.10](chapters/01-initial-setup.md#rec-1-5-10) | Ensure systemd-coredump Storage is configured |  | Level 1 - Server |
| [1.6.1](chapters/01-initial-setup.md#rec-1-6-1) | Ensure message of the day is configured properly |  | Level 1 - Server |
| [1.6.2](chapters/01-initial-setup.md#rec-1-6-2) | Ensure local login warning banner is configured properly |  | Level 1 - Server |
| [1.6.3](chapters/01-initial-setup.md#rec-1-6-3) | Ensure remote login warning banner is configured properly |  | Level 1 - Server |
| [1.6.4](chapters/01-initial-setup.md#rec-1-6-4) | Ensure access to /etc/motd is configured |  | Level 1 - Server |
| [1.6.5](chapters/01-initial-setup.md#rec-1-6-5) | Ensure access to /etc/issue is configured |  | Level 1 - Server |
| [1.6.6](chapters/01-initial-setup.md#rec-1-6-6) | Ensure access to /etc/issue.net is configured |  | Level 1 - Server |
| [2.1.1](chapters/02-services.md#rec-2-1-1) | Ensure time synchronization is in use |  | Level 1 - Server |
| [2.1.2](chapters/02-services.md#rec-2-1-2) | Ensure chrony is configured |  | Level 1 - Server |
| [2.1.3](chapters/02-services.md#rec-2-1-3) | Ensure chrony is not run as the root user |  | Level 1 - Server |
| [2.2.1](chapters/02-services.md#rec-2-2-1) | Ensure autofs services are not in use |  | Level 1 - Server |
| [2.2.2](chapters/02-services.md#rec-2-2-2) | Ensure avahi daemon services are not in use |  | Level 1 - Server |
| [2.2.3](chapters/02-services.md#rec-2-2-3) | Ensure dhcp server services are not in use |  | Level 1 - Server |
| [2.2.4](chapters/02-services.md#rec-2-2-4) | Ensure dns server services are not in use |  | Level 1 - Server |
| [2.2.5](chapters/02-services.md#rec-2-2-5) | Ensure dnsmasq services are not in use |  | Level 1 - Server |
| [2.2.6](chapters/02-services.md#rec-2-2-6) | Ensure samba file server services are not in use |  | Level 1 - Server |
| [2.2.7](chapters/02-services.md#rec-2-2-7) | Ensure ftp server services are not in use |  | Level 1 - Server |
| [2.2.8](chapters/02-services.md#rec-2-2-8) | Ensure message access server services are not in use |  | Level 1 - Server |
| [2.2.9](chapters/02-services.md#rec-2-2-9) | Ensure network file system services are not in use |  | Level 1 - Server |
| [2.2.10](chapters/02-services.md#rec-2-2-10) | Ensure nis server services are not in use |  | Level 1 - Server |
| [2.2.11](chapters/02-services.md#rec-2-2-11) | Ensure print server services are not in use |  | Level 1 - Server |
| [2.2.12](chapters/02-services.md#rec-2-2-12) | Ensure rpcbind services are not in use |  | Level 1 - Server |
| [2.2.13](chapters/02-services.md#rec-2-2-13) | Ensure rsync services are not in use |  | Level 1 - Server |
| [2.2.14](chapters/02-services.md#rec-2-2-14) | Ensure snmp services are not in use |  | Level 1 - Server |
| [2.2.15](chapters/02-services.md#rec-2-2-15) | Ensure telnet server services are not in use |  | Level 1 - Server |
| [2.2.16](chapters/02-services.md#rec-2-2-16) | Ensure tftp server services are not in use |  | Level 1 - Server |
| [2.2.17](chapters/02-services.md#rec-2-2-17) | Ensure web proxy server services are not in use |  | Level 1 - Server |
| [2.2.18](chapters/02-services.md#rec-2-2-18) | Ensure web server services are not in use |  | Level 1 - Server |
| [2.2.19](chapters/02-services.md#rec-2-2-19) | Ensure xinetd services are not in use |  | Level 1 - Server |
| [2.2.20](chapters/02-services.md#rec-2-2-20) | Ensure X window server services are not in use |  | Level 2 - Server |
| [2.2.21](chapters/02-services.md#rec-2-2-21) | Ensure mail transfer agents are configured for local-only mode |  | Level 1 - Server |
| [2.2.22](chapters/02-services.md#rec-2-2-22) | Ensure only approved services are listening on a network interface |  | Level 1 - Server |
| [2.3.1](chapters/02-services.md#rec-2-3-1) | Ensure ftp client is not installed |  | Level 1 - Server |
| [2.3.2](chapters/02-services.md#rec-2-3-2) | Ensure ldap client is not installed |  | Level 2 - Server |
| [2.3.3](chapters/02-services.md#rec-2-3-3) | Ensure nis client is not installed |  | Level 1 - Server |
| [2.3.4](chapters/02-services.md#rec-2-3-4) | Ensure telnet client is not installed |  | Level 1 - Server |
| [2.3.5](chapters/02-services.md#rec-2-3-5) | Ensure tftp client is not installed |  | Level 1 - Server |
| [3.1.1](chapters/03-network.md#rec-3-1-1) | Ensure IPv6 status is identified |  | Level 1 - Server |
| [3.1.2](chapters/03-network.md#rec-3-1-2) | Ensure wireless interfaces are not available |  | Level 1 - Server |
| [3.1.3](chapters/03-network.md#rec-3-1-3) | Ensure bluetooth services are not in use |  | Level 1 - Server |
| [3.2.1](chapters/03-network.md#rec-3-2-1) | Ensure can kernel module is not available |  | Level 1 - Server |
| [3.2.2](chapters/03-network.md#rec-3-2-2) | Ensure sctp kernel module is not available |  | Level 1 - Server |
| [3.2.3](chapters/03-network.md#rec-3-2-3) | Ensure tipc kernel module is not available |  | Level 1 - Server |
| [3.3.1.1](chapters/03-network.md#rec-3-3-1-1) | Ensure net.ipv4.ip_forward is configured |  | Level 1 - Server |
| [3.3.1.2](chapters/03-network.md#rec-3-3-1-2) | Ensure net.ipv4.conf.all.forwarding is configured |  | Level 1 - Server |
| [3.3.1.3](chapters/03-network.md#rec-3-3-1-3) | Ensure net.ipv4.conf.default.forwarding is configured |  | Level 1 - Server |
| [3.3.1.4](chapters/03-network.md#rec-3-3-1-4) | Ensure net.ipv4.conf.all.send_redirects is configured |  | Level 1 - Server |
| [3.3.1.5](chapters/03-network.md#rec-3-3-1-5) | Ensure net.ipv4.conf.default.send_redirects is configured |  | Level 1 - Server |
| [3.3.1.6](chapters/03-network.md#rec-3-3-1-6) | Ensure net.ipv4.icmp_ignore_bogus_error_responses is configured |  | Level 1 - Server |
| [3.3.1.7](chapters/03-network.md#rec-3-3-1-7) | Ensure net.ipv4.icmp_echo_ignore_broadcasts is configured |  | Level 1 - Server |
| [3.3.1.8](chapters/03-network.md#rec-3-3-1-8) | Ensure net.ipv4.conf.all.accept_redirects is configured |  | Level 1 - Server |
| [3.3.1.9](chapters/03-network.md#rec-3-3-1-9) | Ensure net.ipv4.conf.default.accept_redirects is configured |  | Level 1 - Server |
| [3.3.1.10](chapters/03-network.md#rec-3-3-1-10) | Ensure net.ipv4.conf.all.secure_redirects is configured |  | Level 1 - Server |
| [3.3.1.11](chapters/03-network.md#rec-3-3-1-11) | Ensure net.ipv4.conf.default.secure_redirects is configured |  | Level 1 - Server |
| [3.3.1.12](chapters/03-network.md#rec-3-3-1-12) | Ensure net.ipv4.conf.all.rp_filter is configured |  | Level 1 - Server |
| [3.3.1.13](chapters/03-network.md#rec-3-3-1-13) | Ensure net.ipv4.conf.default.rp_filter is configured |  | Level 1 - Server |
| [3.3.1.14](chapters/03-network.md#rec-3-3-1-14) | Ensure net.ipv4.conf.all.accept_source_route is configured |  | Level 1 - Server |
| [3.3.1.15](chapters/03-network.md#rec-3-3-1-15) | Ensure net.ipv4.conf.default.accept_source_route is configured |  | Level 1 - Server |
| [3.3.1.16](chapters/03-network.md#rec-3-3-1-16) | Ensure net.ipv4.conf.all.log_martians is configured |  | Level 1 - Server |
| [3.3.1.17](chapters/03-network.md#rec-3-3-1-17) | Ensure net.ipv4.conf.default.log_martians is configured |  | Level 1 - Server |
| [3.3.1.18](chapters/03-network.md#rec-3-3-1-18) | Ensure net.ipv4.tcp_syncookies is configured |  | Level 1 - Server |
| [3.3.2.1](chapters/03-network.md#rec-3-3-2-1) | Ensure net.ipv6.conf.all.forwarding is configured |  | Level 1 - Server |
| [3.3.2.2](chapters/03-network.md#rec-3-3-2-2) | Ensure net.ipv6.conf.default.forwarding is configured |  | Level 1 - Server |
| [3.3.2.3](chapters/03-network.md#rec-3-3-2-3) | Ensure net.ipv6.conf.all.accept_redirects is configured |  | Level 1 - Server |
| [3.3.2.4](chapters/03-network.md#rec-3-3-2-4) | Ensure net.ipv6.conf.default.accept_redirects is configured |  | Level 1 - Server |
| [3.3.2.5](chapters/03-network.md#rec-3-3-2-5) | Ensure net.ipv6.conf.all.accept_source_route is configured |  | Level 1 - Server |
| [3.3.2.6](chapters/03-network.md#rec-3-3-2-6) | Ensure net.ipv6.conf.default.accept_source_route is configured |  | Level 1 - Server |
| [3.3.2.7](chapters/03-network.md#rec-3-3-2-7) | Ensure net.ipv6.conf.all.accept_ra is configured |  | Level 1 - Server |
| [3.3.2.8](chapters/03-network.md#rec-3-3-2-8) | Ensure net.ipv6.conf.default.accept_ra is configured |  | Level 1 - Server |
| [4.1.1](chapters/04-host-based-firewall.md#rec-4-1-1) | Ensure firewalld is installed |  | Level 2 - Server |
| [4.1.2](chapters/04-host-based-firewall.md#rec-4-1-2) | Ensure firewalld.service state is configured |  | Level 2 - Server |
| [4.1.3](chapters/04-host-based-firewall.md#rec-4-1-3) | Ensure network interface zone is configured |  | Level 2 - Server |
| [4.1.4](chapters/04-host-based-firewall.md#rec-4-1-4) | Ensure firewalld active zone target is configured |  | Level 2 - Server |
| [4.1.5](chapters/04-host-based-firewall.md#rec-4-1-5) | Ensure firewalld loopback traffic is configured |  | Level 2 - Server |
| [4.1.6](chapters/04-host-based-firewall.md#rec-4-1-6) | Ensure firewalld loopback source address traffic is configured |  | Level 2 - Server |
| [4.1.7](chapters/04-host-based-firewall.md#rec-4-1-7) | Ensure firewalld services and ports are configured |  | Level 2 - Server |
| [4.1.8](chapters/04-host-based-firewall.md#rec-4-1-8) | Configure firewall to drop all traffic |  | Level 2 - Server |
| [5.1.1.1](chapters/05-access-authentication-and-authorization.md#rec-5-1-1-1) | Ensure cron daemon is enabled and active |  | Level 1 - Server |
| [5.1.1.2](chapters/05-access-authentication-and-authorization.md#rec-5-1-1-2) | Ensure access to /etc/crontab is configured |  | Level 1 - Server |
| [5.1.1.3](chapters/05-access-authentication-and-authorization.md#rec-5-1-1-3) | Ensure access to /etc/cron.hourly is configured |  | Level 1 - Server |
| [5.1.1.4](chapters/05-access-authentication-and-authorization.md#rec-5-1-1-4) | Ensure access to /etc/cron.daily is configured |  | Level 1 - Server |
| [5.1.1.5](chapters/05-access-authentication-and-authorization.md#rec-5-1-1-5) | Ensure access to /etc/cron.weekly is configured |  | Level 1 - Server |
| [5.1.1.6](chapters/05-access-authentication-and-authorization.md#rec-5-1-1-6) | Ensure access to /etc/cron.monthly is configured |  | Level 1 - Server |
| [5.1.1.7](chapters/05-access-authentication-and-authorization.md#rec-5-1-1-7) | Ensure access to /etc/cron.d is configured |  | Level 1 - Server |
| [5.1.1.8](chapters/05-access-authentication-and-authorization.md#rec-5-1-1-8) | Ensure access to crontab is configured |  | Level 1 - Server |
| [5.1.2.1](chapters/05-access-authentication-and-authorization.md#rec-5-1-2-1) | Ensure access to at is configured |  | Level 1 - Server |
| [5.2.1](chapters/05-access-authentication-and-authorization.md#rec-5-2-1) | Ensure access to /etc/ssh/sshd_config is configured |  | Level 1 - Server |
| [5.2.2](chapters/05-access-authentication-and-authorization.md#rec-5-2-2) | Ensure access to SSH private host key files is configured |  | Level 1 - Server |
| [5.2.3](chapters/05-access-authentication-and-authorization.md#rec-5-2-3) | Ensure access to SSH public host key files is configured |  | Level 1 - Server |
| [5.2.4](chapters/05-access-authentication-and-authorization.md#rec-5-2-4) | Ensure sshd access is configured |  | Level 1 - Server |
| [5.2.5](chapters/05-access-authentication-and-authorization.md#rec-5-2-5) | Ensure sshd Banner is configured |  | Level 1 - Server |
| [5.2.6](chapters/05-access-authentication-and-authorization.md#rec-5-2-6) | Ensure sshd Ciphers are configured |  | Level 1 - Server |
| [5.2.7](chapters/05-access-authentication-and-authorization.md#rec-5-2-7) | Ensure sshd ClientAliveInterval and ClientAliveCountMax are configured |  | Level 1 - Server |
| [5.2.8](chapters/05-access-authentication-and-authorization.md#rec-5-2-8) | Ensure sshd DisableForwarding is enabled |  | Level 2 - Server |
| [5.2.9](chapters/05-access-authentication-and-authorization.md#rec-5-2-9) | Ensure sshd GSSAPIAuthentication is disabled |  | Level 2 - Server |
| [5.2.10](chapters/05-access-authentication-and-authorization.md#rec-5-2-10) | Ensure sshd HostbasedAuthentication is disabled |  | Level 1 - Server |
| [5.2.11](chapters/05-access-authentication-and-authorization.md#rec-5-2-11) | Ensure sshd IgnoreRhosts is enabled |  | Level 1 - Server |
| [5.2.12](chapters/05-access-authentication-and-authorization.md#rec-5-2-12) | Ensure sshd KexAlgorithms is configured |  | Level 1 - Server |
| [5.2.13](chapters/05-access-authentication-and-authorization.md#rec-5-2-13) | Ensure sshd LoginGraceTime is configured |  | Level 1 - Server |
| [5.2.14](chapters/05-access-authentication-and-authorization.md#rec-5-2-14) | Ensure sshd LogLevel is configured |  | Level 1 - Server |
| [5.2.15](chapters/05-access-authentication-and-authorization.md#rec-5-2-15) | Ensure sshd MACs are configured |  | Level 1 - Server |
| [5.2.16](chapters/05-access-authentication-and-authorization.md#rec-5-2-16) | Ensure sshd MaxAuthTries is configured |  | Level 1 - Server |
| [5.2.17](chapters/05-access-authentication-and-authorization.md#rec-5-2-17) | Ensure sshd MaxSessions is configured |  | Level 1 - Server |
| [5.2.18](chapters/05-access-authentication-and-authorization.md#rec-5-2-18) | Ensure sshd MaxStartups is configured |  | Level 1 - Server |
| [5.2.19](chapters/05-access-authentication-and-authorization.md#rec-5-2-19) | Ensure sshd PermitEmptyPasswords is disabled |  | Level 1 - Server |
| [5.2.20](chapters/05-access-authentication-and-authorization.md#rec-5-2-20) | Ensure sshd PermitRootLogin is disabled |  | Level 1 - Server |
| [5.2.21](chapters/05-access-authentication-and-authorization.md#rec-5-2-21) | Ensure sshd PermitUserEnvironment is disabled |  | Level 1 - Server |
| [5.2.22](chapters/05-access-authentication-and-authorization.md#rec-5-2-22) | Ensure sshd UsePAM is enabled |  | Level 1 - Server |
| [5.3.1](chapters/05-access-authentication-and-authorization.md#rec-5-3-1) | Ensure sudo is installed |  | Level 1 - Server |
| [5.3.2](chapters/05-access-authentication-and-authorization.md#rec-5-3-2) | Ensure sudo commands use pty |  | Level 1 - Server |
| [5.3.3](chapters/05-access-authentication-and-authorization.md#rec-5-3-3) | Ensure sudo log file exists |  | Level 1 - Server |
| [5.3.4](chapters/05-access-authentication-and-authorization.md#rec-5-3-4) | Ensure users must provide password for escalation |  | Level 2 - Server |
| [5.3.5](chapters/05-access-authentication-and-authorization.md#rec-5-3-5) | Ensure re-authentication for privilege escalation is not disabled globally |  | Level 1 - Server |
| [5.3.6](chapters/05-access-authentication-and-authorization.md#rec-5-3-6) | Ensure sudo authentication timeout is configured correctly |  | Level 1 - Server |
| [5.3.7](chapters/05-access-authentication-and-authorization.md#rec-5-3-7) | Ensure access to the su command is restricted |  | Level 1 - Server |
| [5.4.1.1](chapters/05-access-authentication-and-authorization.md#rec-5-4-1-1) | Ensure latest version of pam is installed |  | Level 1 - Server |
| [5.4.1.2](chapters/05-access-authentication-and-authorization.md#rec-5-4-1-2) | Ensure libpwquality is installed |  | Level 1 - Server |
| [5.4.2.1.1](chapters/05-access-authentication-and-authorization.md#rec-5-4-2-1-1) | Ensure pam_faillock module is enabled |  | Level 1 - Server |
| [5.4.2.1.2](chapters/05-access-authentication-and-authorization.md#rec-5-4-2-1-2) | Ensure password failed attempts lockout is configured |  | Level 1 - Server |
| [5.4.2.1.3](chapters/05-access-authentication-and-authorization.md#rec-5-4-2-1-3) | Ensure password unlock time is configured |  | Level 1 - Server |
| [5.4.2.1.4](chapters/05-access-authentication-and-authorization.md#rec-5-4-2-1-4) | Ensure password failed attempts lockout includes root account |  | Level 2 - Server |
| [5.4.2.2.1](chapters/05-access-authentication-and-authorization.md#rec-5-4-2-2-1) | Ensure pam_pwquality module is enabled |  | Level 1 - Server |
| [5.4.2.2.2](chapters/05-access-authentication-and-authorization.md#rec-5-4-2-2-2) | Ensure password number of changed characters is configured |  | Level 1 - Server |
| [5.4.2.2.3](chapters/05-access-authentication-and-authorization.md#rec-5-4-2-2-3) | Ensure password length is configured |  | Level 1 - Server |
| [5.4.2.2.4](chapters/05-access-authentication-and-authorization.md#rec-5-4-2-2-4) | Ensure password complexity is configured |  | Level 1 - Server |
| [5.4.2.2.5](chapters/05-access-authentication-and-authorization.md#rec-5-4-2-2-5) | Ensure password same consecutive characters is configured |  | Level 1 - Server |
| [5.4.2.2.6](chapters/05-access-authentication-and-authorization.md#rec-5-4-2-2-6) | Ensure password dictionary check is enabled |  | Level 1 - Server |
| [5.4.2.3.1](chapters/05-access-authentication-and-authorization.md#rec-5-4-2-3-1) | Ensure pam_pwhistory module is enabled |  | Level 1 - Server |
| [5.4.2.3.2](chapters/05-access-authentication-and-authorization.md#rec-5-4-2-3-2) | Ensure password history remember is configured |  | Level 1 - Server |
| [5.4.2.3.3](chapters/05-access-authentication-and-authorization.md#rec-5-4-2-3-3) | Ensure password history is enforced for the root user |  | Level 1 - Server |
| [5.4.2.3.4](chapters/05-access-authentication-and-authorization.md#rec-5-4-2-3-4) | Ensure pam_pwhistory includes use_authtok |  | Level 1 - Server |
| [5.4.2.4.1](chapters/05-access-authentication-and-authorization.md#rec-5-4-2-4-1) | Ensure pam_unix does not include nullok |  | Level 1 - Server |
| [5.4.2.4.2](chapters/05-access-authentication-and-authorization.md#rec-5-4-2-4-2) | Ensure pam_unix does not include remember |  | Level 1 - Server |
| [5.4.2.4.3](chapters/05-access-authentication-and-authorization.md#rec-5-4-2-4-3) | Ensure pam_unix includes a strong password hashing algorithm |  | Level 1 - Server |
| [5.4.2.4.4](chapters/05-access-authentication-and-authorization.md#rec-5-4-2-4-4) | Ensure pam_unix includes use_authtok |  | Level 1 - Server |
| [5.5.1.1](chapters/05-access-authentication-and-authorization.md#rec-5-5-1-1) | Ensure password expiration is configured |  | Level 1 - Server |
| [5.5.1.2](chapters/05-access-authentication-and-authorization.md#rec-5-5-1-2) | Ensure minimum password days is configured |  | Level 1 - Server |
| [5.5.1.3](chapters/05-access-authentication-and-authorization.md#rec-5-5-1-3) | Ensure password expiration warning days is configured |  | Level 1 - Server |
| [5.5.1.4](chapters/05-access-authentication-and-authorization.md#rec-5-5-1-4) | Ensure strong password hashing algorithm is configured |  | Level 1 - Server |
| [5.5.1.5](chapters/05-access-authentication-and-authorization.md#rec-5-5-1-5) | Ensure inactive password lock is configured |  | Level 1 - Server |
| [5.5.1.6](chapters/05-access-authentication-and-authorization.md#rec-5-5-1-6) | Ensure all users last password change date is in the past |  | Level 1 - Server |
| [5.5.2.1](chapters/05-access-authentication-and-authorization.md#rec-5-5-2-1) | Ensure root is the only UID 0 account |  | Level 1 - Server |
| [5.5.2.2](chapters/05-access-authentication-and-authorization.md#rec-5-5-2-2) | Ensure root is the only GID 0 account |  | Level 1 - Server |
| [5.5.2.3](chapters/05-access-authentication-and-authorization.md#rec-5-5-2-3) | Ensure group root is the only GID 0 group |  | Level 1 - Server |
| [5.5.2.4](chapters/05-access-authentication-and-authorization.md#rec-5-5-2-4) | Ensure root account access is controlled |  | Level 1 - Server |
| [5.5.2.5](chapters/05-access-authentication-and-authorization.md#rec-5-5-2-5) | Ensure root path integrity |  | Level 1 - Server |
| [5.5.2.6](chapters/05-access-authentication-and-authorization.md#rec-5-5-2-6) | Ensure root user umask is configured |  | Level 1 - Server |
| [5.5.2.7](chapters/05-access-authentication-and-authorization.md#rec-5-5-2-7) | Ensure system accounts do not have a valid login shell |  | Level 1 - Server |
| [5.5.2.8](chapters/05-access-authentication-and-authorization.md#rec-5-5-2-8) | Ensure accounts without a valid login shell are locked |  | Level 1 - Server |
| [5.5.3.1](chapters/05-access-authentication-and-authorization.md#rec-5-5-3-1) | Ensure nologin is not listed in /etc/shells |  | Level 2 - Server |
| [5.5.3.2](chapters/05-access-authentication-and-authorization.md#rec-5-5-3-2) | Ensure default user shell timeout is configured |  | Level 1 - Server |
| [5.5.3.3](chapters/05-access-authentication-and-authorization.md#rec-5-5-3-3) | Ensure default user umask is configured |  | Level 1 - Server |
| [6.1.1.1](chapters/06-logging-and-auditing.md#rec-6-1-1-1) | Ensure journald service is active |  | Level 1 - Server |
| [6.1.1.2](chapters/06-logging-and-auditing.md#rec-6-1-1-2) | Ensure systemd-journal-remote service is not in use |  | Level 1 - Server |
| [6.1.1.3](chapters/06-logging-and-auditing.md#rec-6-1-1-3) | Ensure journald Compress is configured |  | Level 1 - Server |
| [6.1.1.4](chapters/06-logging-and-auditing.md#rec-6-1-1-4) | Ensure journald Storage is configured |  | Level 1 - Server |
| [6.1.1.5](chapters/06-logging-and-auditing.md#rec-6-1-1-5) | Ensure journald ForwardToSyslog is configured |  | Level 1 - Server |
| [6.1.1.6](chapters/06-logging-and-auditing.md#rec-6-1-1-6) | Ensure journald log file rotation is configured |  | Level 1 - Server |
| [6.1.1.7](chapters/06-logging-and-auditing.md#rec-6-1-1-7) | Ensure journald log file access is configured |  | Level 1 - Server |
| [6.1.2.1](chapters/06-logging-and-auditing.md#rec-6-1-2-1) | Ensure rsyslog is installed |  | Level 1 - Server |
| [6.1.2.2](chapters/06-logging-and-auditing.md#rec-6-1-2-2) | Ensure rsyslog service is enabled and active |  | Level 1 - Server |
| [6.1.2.3](chapters/06-logging-and-auditing.md#rec-6-1-2-3) | Ensure rsyslog log file creation mode is configured |  | Level 1 - Server |
| [6.1.2.4](chapters/06-logging-and-auditing.md#rec-6-1-2-4) | Ensure rsyslog logging is configured |  | Level 1 - Server |
| [6.1.2.5](chapters/06-logging-and-auditing.md#rec-6-1-2-5) | Ensure rsyslog is configured to send logs to a remote log host |  | Level 1 - Server |
| [6.1.2.6](chapters/06-logging-and-auditing.md#rec-6-1-2-6) | Ensure rsyslog is not configured to receive logs from a remote client |  | Level 1 - Server |
| [6.1.2.7](chapters/06-logging-and-auditing.md#rec-6-1-2-7) | Ensure logrotate is configured |  | Level 1 - Server |
| [6.1.3.1](chapters/06-logging-and-auditing.md#rec-6-1-3-1) | Ensure access to all logfiles has been configured |  | Level 1 - Server |
| [6.2.1.1](chapters/06-logging-and-auditing.md#rec-6-2-1-1) | Ensure auditd packages are installed |  | Level 2 - Server |
| [6.2.1.2](chapters/06-logging-and-auditing.md#rec-6-2-1-2) | Ensure auditing for processes that start prior to auditd is enabled |  | Level 2 - Server |
| [6.2.1.3](chapters/06-logging-and-auditing.md#rec-6-2-1-3) | Ensure audit_backlog_limit is sufficient |  | Level 2 - Server |
| [6.2.1.4](chapters/06-logging-and-auditing.md#rec-6-2-1-4) | Ensure auditd service is enabled and active |  | Level 2 - Server |
| [6.2.2.1](chapters/06-logging-and-auditing.md#rec-6-2-2-1) | Ensure audit log storage size is configured |  | Level 2 - Server |
| [6.2.2.2](chapters/06-logging-and-auditing.md#rec-6-2-2-2) | Ensure audit logs are not automatically deleted |  | Level 2 - Server |
| [6.2.2.3](chapters/06-logging-and-auditing.md#rec-6-2-2-3) | Ensure system is disabled when audit logs are full |  | Level 2 - Server |
| [6.2.2.4](chapters/06-logging-and-auditing.md#rec-6-2-2-4) | Ensure system warns when audit logs are low on space |  | Level 2 - Server |
| [6.2.3.1](chapters/06-logging-and-auditing.md#rec-6-2-3-1) | Ensure changes to system administration scope (sudoers) is collected |  | Level 2 - Server |
| [6.2.3.2](chapters/06-logging-and-auditing.md#rec-6-2-3-2) | Ensure actions as another user are always logged |  | Level 2 - Server |
| [6.2.3.3](chapters/06-logging-and-auditing.md#rec-6-2-3-3) | Ensure events that modify the sudo log file are collected |  | Level 2 - Server |
| [6.2.3.4](chapters/06-logging-and-auditing.md#rec-6-2-3-4) | Ensure events that modify date and time information are collected |  | Level 2 - Server |
| [6.2.3.5](chapters/06-logging-and-auditing.md#rec-6-2-3-5) | Ensure events that modify the system's network environment are collected |  | Level 2 - Server |
| [6.2.3.6](chapters/06-logging-and-auditing.md#rec-6-2-3-6) | Ensure use of privileged commands are collected |  | Level 2 - Server |
| [6.2.3.7](chapters/06-logging-and-auditing.md#rec-6-2-3-7) | Ensure unsuccessful file access attempts are collected |  | Level 2 - Server |
| [6.2.3.8](chapters/06-logging-and-auditing.md#rec-6-2-3-8) | Ensure events that modify user/group information are collected |  | Level 2 - Server |
| [6.2.3.9](chapters/06-logging-and-auditing.md#rec-6-2-3-9) | Ensure discretionary access control permission modification events are collected |  | Level 2 - Server |
| [6.2.3.10](chapters/06-logging-and-auditing.md#rec-6-2-3-10) | Ensure successful file system mounts are collected |  | Level 2 - Server |
| [6.2.3.11](chapters/06-logging-and-auditing.md#rec-6-2-3-11) | Ensure session initiation information is collected |  | Level 2 - Server |
| [6.2.3.12](chapters/06-logging-and-auditing.md#rec-6-2-3-12) | Ensure login and logout events are collected |  | Level 2 - Server |
| [6.2.3.13](chapters/06-logging-and-auditing.md#rec-6-2-3-13) | Ensure file deletion events by users are collected |  | Level 2 - Server |
| [6.2.3.14](chapters/06-logging-and-auditing.md#rec-6-2-3-14) | Ensure events that modify the system's Mandatory Access Controls are collected |  | Level 2 - Server |
| [6.2.3.15](chapters/06-logging-and-auditing.md#rec-6-2-3-15) | Ensure successful and unsuccessful attempts to use the chcon command are collected |  | Level 2 - Server |
| [6.2.3.16](chapters/06-logging-and-auditing.md#rec-6-2-3-16) | Ensure successful and unsuccessful attempts to use the setfacl command are collected |  | Level 2 - Server |
| [6.2.3.17](chapters/06-logging-and-auditing.md#rec-6-2-3-17) | Ensure successful and unsuccessful attempts to use the chacl command are collected |  | Level 2 - Server |
| [6.2.3.18](chapters/06-logging-and-auditing.md#rec-6-2-3-18) | Ensure successful and unsuccessful attempts to use the usermod command are collected |  | Level 2 - Server |
| [6.2.3.19](chapters/06-logging-and-auditing.md#rec-6-2-3-19) | Ensure kernel module loading unloading and modification is collected |  | Level 2 - Server |
| [6.2.3.20](chapters/06-logging-and-auditing.md#rec-6-2-3-20) | Ensure the audit configuration is loaded regardless of errors |  | Level 2 - Server |
| [6.2.3.21](chapters/06-logging-and-auditing.md#rec-6-2-3-21) | Ensure the audit configuration is immutable |  | Level 2 - Server |
| [6.2.3.22](chapters/06-logging-and-auditing.md#rec-6-2-3-22) | Ensure the running and on disk configuration is the same |  | Level 2 - Server |
| [6.2.4.1](chapters/06-logging-and-auditing.md#rec-6-2-4-1) | Ensure the audit log file directory mode is configured |  | Level 2 - Server |
| [6.2.4.2](chapters/06-logging-and-auditing.md#rec-6-2-4-2) | Ensure audit log files mode is configured |  | Level 2 - Server |
| [6.2.4.3](chapters/06-logging-and-auditing.md#rec-6-2-4-3) | Ensure audit log files owner is configured |  | Level 2 - Server |
| [6.2.4.4](chapters/06-logging-and-auditing.md#rec-6-2-4-4) | Ensure audit log files group owner is configured |  | Level 2 - Server |
| [6.2.4.5](chapters/06-logging-and-auditing.md#rec-6-2-4-5) | Ensure audit configuration files mode is configured |  | Level 2 - Server |
| [6.2.4.6](chapters/06-logging-and-auditing.md#rec-6-2-4-6) | Ensure audit configuration files owner is configured |  | Level 2 - Server |
| [6.2.4.7](chapters/06-logging-and-auditing.md#rec-6-2-4-7) | Ensure audit configuration files group owner is configured |  | Level 2 - Server |
| [6.2.4.8](chapters/06-logging-and-auditing.md#rec-6-2-4-8) | Ensure audit tools mode is configured |  | Level 2 - Server |
| [6.2.4.9](chapters/06-logging-and-auditing.md#rec-6-2-4-9) | Ensure audit tools owner is configured |  | Level 2 - Server |
| [6.2.4.10](chapters/06-logging-and-auditing.md#rec-6-2-4-10) | Ensure audit tools group owner is configured |  | Level 2 - Server |
| [6.3.1](chapters/06-logging-and-auditing.md#rec-6-3-1) | Ensure AIDE is installed |  | Level 1 - Server |
| [6.3.2](chapters/06-logging-and-auditing.md#rec-6-3-2) | Ensure filesystem integrity is regularly checked |  | Level 1 - Server |
| [6.3.3](chapters/06-logging-and-auditing.md#rec-6-3-3) | Ensure cryptographic mechanisms are used to protect the integrity of audit tools |  | Level 1 - Server |
| [7.1.1](chapters/07-system-maintenance.md#rec-7-1-1) | Ensure access to /etc/passwd is configured |  | Level 1 - Server |
| [7.1.2](chapters/07-system-maintenance.md#rec-7-1-2) | Ensure access to /etc/passwd- is configured |  | Level 1 - Server |
| [7.1.3](chapters/07-system-maintenance.md#rec-7-1-3) | Ensure access to /etc/group is configured |  | Level 1 - Server |
| [7.1.4](chapters/07-system-maintenance.md#rec-7-1-4) | Ensure access to /etc/group- is configured |  | Level 1 - Server |
| [7.1.5](chapters/07-system-maintenance.md#rec-7-1-5) | Ensure access to /etc/shadow is configured |  | Level 1 - Server |
| [7.1.6](chapters/07-system-maintenance.md#rec-7-1-6) | Ensure access to /etc/shadow- is configured |  | Level 1 - Server |
| [7.1.7](chapters/07-system-maintenance.md#rec-7-1-7) | Ensure access to /etc/gshadow is configured |  | Level 1 - Server |
| [7.1.8](chapters/07-system-maintenance.md#rec-7-1-8) | Ensure access to /etc/gshadow- is configured |  | Level 1 - Server |
| [7.1.9](chapters/07-system-maintenance.md#rec-7-1-9) | Ensure access to /etc/shells is configured |  | Level 1 - Server |
| [7.1.10](chapters/07-system-maintenance.md#rec-7-1-10) | Ensure access to /etc/security/opasswd is configured |  | Level 1 - Server |
| [7.1.11](chapters/07-system-maintenance.md#rec-7-1-11) | Ensure world writable files and directories are secured |  | Level 1 - Server |
| [7.1.12](chapters/07-system-maintenance.md#rec-7-1-12) | Ensure no files or directories without an owner and a group exist |  | Level 1 - Server |
| [7.1.13](chapters/07-system-maintenance.md#rec-7-1-13) | Ensure SUID and SGID files are reviewed |  | Level 1 - Server |
| [7.2.1](chapters/07-system-maintenance.md#rec-7-2-1) | Ensure accounts in /etc/passwd use shadowed passwords |  | Level 1 - Server |
| [7.2.2](chapters/07-system-maintenance.md#rec-7-2-2) | Ensure /etc/shadow password fields are not empty |  | Level 1 - Server |
| [7.2.3](chapters/07-system-maintenance.md#rec-7-2-3) | Ensure all groups in /etc/passwd exist in /etc/group |  | Level 1 - Server |
| [7.2.4](chapters/07-system-maintenance.md#rec-7-2-4) | Ensure no duplicate UIDs exist |  | Level 1 - Server |
| [7.2.5](chapters/07-system-maintenance.md#rec-7-2-5) | Ensure no duplicate GIDs exist |  | Level 1 - Server |
| [7.2.6](chapters/07-system-maintenance.md#rec-7-2-6) | Ensure no duplicate user names exist |  | Level 1 - Server |
| [7.2.7](chapters/07-system-maintenance.md#rec-7-2-7) | Ensure no duplicate group names exist |  | Level 1 - Server |
| [7.2.8](chapters/07-system-maintenance.md#rec-7-2-8) | Ensure local interactive user home directories are configured |  | Level 1 - Server |
| [7.2.9](chapters/07-system-maintenance.md#rec-7-2-9) | Ensure local interactive user dot files access is configured |  | Level 1 - Server |
