# CIS SUSE Linux Enterprise 12 Benchmark v3.0.0

Source PDF: `CIS_SUSE_Linux_Enterprise_12_Benchmark_v3.0.0_ARCHIVE.pdf` · released 04-27-2021

| | |
|---|---|
| Recommendations | 214 |
| Automated / Manual | 195 / 19 |
| Level 1 / Level 2 | 176 / 38 |
| Word coverage | 56,784 / 56,784 words of the PDF |
| Validation | **PASS_WITH_WARNINGS** (0 errors, 2 warnings; see `validation.json`) |
| CIS code that does not run as printed | 1 blocks, corrected copy added next to each |
| Misprinted headings repaired | 0 recommendations |
| In the Summary Table, missing from the PDF body | none |

Machine-readable: `benchmark.json` (all fields, code blocks with roles) · `index.csv`

## Chapters

- [1 Initial Setup](chapters/01-initial-setup.md)
- [2 Services](chapters/02-services.md)
- [3 Network Configuration](chapters/03-network-configuration.md)
- [4 Logging and Auditing](chapters/04-logging-and-auditing.md)
- [5 Access, Authentication and Authorization](chapters/05-access-authentication-and-authorization.md)
- [6 System Maintenance](chapters/06-system-maintenance.md)

## Recommendations

| ID | Title | Status | Profile |
|---|---|---|---|
| [1.1.1.1](chapters/01-initial-setup.md#rec-1-1-1-1) | Ensure mounting of squashfs filesystems is disabled | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.1.1.2](chapters/01-initial-setup.md#rec-1-1-1-2) | Ensure mounting of udf filesystems is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.2](chapters/01-initial-setup.md#rec-1-1-2) | Ensure /tmp is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.3](chapters/01-initial-setup.md#rec-1-1-3) | Ensure noexec option set on /tmp partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.4](chapters/01-initial-setup.md#rec-1-1-4) | Ensure nodev option set on /tmp partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.5](chapters/01-initial-setup.md#rec-1-1-5) | Ensure nosuid option set on /tmp partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.6](chapters/01-initial-setup.md#rec-1-1-6) | Ensure /dev/shm is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.7](chapters/01-initial-setup.md#rec-1-1-7) | Ensure noexec option set on /dev/shm partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.8](chapters/01-initial-setup.md#rec-1-1-8) | Ensure nodev option set on /dev/shm partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.9](chapters/01-initial-setup.md#rec-1-1-9) | Ensure nosuid option set on /dev/shm partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.10](chapters/01-initial-setup.md#rec-1-1-10) | Ensure separate partition exists for /var | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.1.11](chapters/01-initial-setup.md#rec-1-1-11) | Ensure separate partition exists for /var/tmp | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.1.12](chapters/01-initial-setup.md#rec-1-1-12) | Ensure noexec option set on /var/tmp partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.13](chapters/01-initial-setup.md#rec-1-1-13) | Ensure nodev option set on /var/tmp partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.14](chapters/01-initial-setup.md#rec-1-1-14) | Ensure nosuid option set on /var/tmp partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.15](chapters/01-initial-setup.md#rec-1-1-15) | Ensure separate partition exists for /var/log | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.1.16](chapters/01-initial-setup.md#rec-1-1-16) | Ensure separate partition exists for /var/log/audit | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.1.17](chapters/01-initial-setup.md#rec-1-1-17) | Ensure separate partition exists for /home | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.1.18](chapters/01-initial-setup.md#rec-1-1-18) | Ensure nodev option set on /home partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.19](chapters/01-initial-setup.md#rec-1-1-19) | Ensure noexec option set on removable media partitions | Manual | Level 1 - Server, Level 1 - Workstation |
| [1.1.20](chapters/01-initial-setup.md#rec-1-1-20) | Ensure nodev option set on removable media partitions | Manual | Level 1 - Server, Level 1 - Workstation |
| [1.1.21](chapters/01-initial-setup.md#rec-1-1-21) | Ensure nosuid option set on removable media partitions | Manual | Level 1 - Server, Level 1 - Workstation |
| [1.1.22](chapters/01-initial-setup.md#rec-1-1-22) | Ensure sticky bit is set on all world-writable directories | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.23](chapters/01-initial-setup.md#rec-1-1-23) | Disable Automounting | Automated | Level 1 - Server, Level 2 - Workstation |
| [1.2.1](chapters/01-initial-setup.md#rec-1-2-1) | Ensure GPG keys are configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [1.2.2](chapters/01-initial-setup.md#rec-1-2-2) | Ensure package manager repositories are configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [1.2.3](chapters/01-initial-setup.md#rec-1-2-3) | Ensure gpgcheck is globally activated | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.3.1](chapters/01-initial-setup.md#rec-1-3-1) | Ensure AIDE is installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.3.2](chapters/01-initial-setup.md#rec-1-3-2) | Ensure filesystem integrity is regularly checked | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.4.1](chapters/01-initial-setup.md#rec-1-4-1) | Ensure bootloader password is set | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.4.2](chapters/01-initial-setup.md#rec-1-4-2) | Ensure permissions on bootloader config are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.4.3](chapters/01-initial-setup.md#rec-1-4-3) | Ensure authentication required for single user mode | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.5.1](chapters/01-initial-setup.md#rec-1-5-1) | Ensure core dumps are restricted | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.5.2](chapters/01-initial-setup.md#rec-1-5-2) | Ensure XD/NX support is enabled | Manual | Level 1 - Server, Level 1 - Workstation |
| [1.5.3](chapters/01-initial-setup.md#rec-1-5-3) | Ensure address space layout randomization (ASLR) is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.5.4](chapters/01-initial-setup.md#rec-1-5-4) | Ensure prelink is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.6.1.1](chapters/01-initial-setup.md#rec-1-6-1-1) | Ensure AppArmor is installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.6.1.2](chapters/01-initial-setup.md#rec-1-6-1-2) | Ensure AppArmor is enabled in the bootloader configuration | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.6.1.3](chapters/01-initial-setup.md#rec-1-6-1-3) | Ensure all AppArmor Profiles are in enforce or complain mode | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.6.1.4](chapters/01-initial-setup.md#rec-1-6-1-4) | Ensure all AppArmor Profiles are enforcing | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.7.1.1](chapters/01-initial-setup.md#rec-1-7-1-1) | Ensure message of the day is configured properly | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.7.1.2](chapters/01-initial-setup.md#rec-1-7-1-2) | Ensure local login warning banner is configured properly | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.7.1.3](chapters/01-initial-setup.md#rec-1-7-1-3) | Ensure remote login warning banner is configured properly | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.7.1.4](chapters/01-initial-setup.md#rec-1-7-1-4) | Ensure permissions on /etc/motd are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.7.1.5](chapters/01-initial-setup.md#rec-1-7-1-5) | Ensure permissions on /etc/issue are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.7.1.6](chapters/01-initial-setup.md#rec-1-7-1-6) | Ensure permissions on /etc/issue.net are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.8](chapters/01-initial-setup.md#rec-1-8) | Ensure updates, patches, and additional security software are installed | Manual | Level 1 - Server, Level 1 - Workstation |
| [1.9](chapters/01-initial-setup.md#rec-1-9) | Ensure GDM is removed or login is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.1](chapters/02-services.md#rec-2-1-1) | Ensure xinetd is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.1.1](chapters/02-services.md#rec-2-2-1-1) | Ensure time synchronization is in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.1.2](chapters/02-services.md#rec-2-2-1-2) | Ensure systemd-timesyncd is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.1.3](chapters/02-services.md#rec-2-2-1-3) | Ensure chrony is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.1.4](chapters/02-services.md#rec-2-2-1-4) | Ensure ntp is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.2](chapters/02-services.md#rec-2-2-2) | Ensure X11 Server components are not installed | Automated | Level 1 - Server |
| [2.2.3](chapters/02-services.md#rec-2-2-3) | Ensure Avahi Server is not installed | Automated | Level 1 - Server, Level 2 - Workstation |
| [2.2.4](chapters/02-services.md#rec-2-2-4) | Ensure CUPS is not installed | Automated | Level 1 - Server |
| [2.2.5](chapters/02-services.md#rec-2-2-5) | Ensure DHCP Server is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.6](chapters/02-services.md#rec-2-2-6) | Ensure LDAP server is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.7](chapters/02-services.md#rec-2-2-7) | Ensure DNS Server is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.8](chapters/02-services.md#rec-2-2-8) | Ensure FTP Server is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.9](chapters/02-services.md#rec-2-2-9) | Ensure HTTP server is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.10](chapters/02-services.md#rec-2-2-10) | Ensure IMAP and POP3 server is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.11](chapters/02-services.md#rec-2-2-11) | Ensure Samba is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.12](chapters/02-services.md#rec-2-2-12) | Ensure HTTP Proxy Server is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.13](chapters/02-services.md#rec-2-2-13) | Ensure net-snmp is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.14](chapters/02-services.md#rec-2-2-14) | Ensure NIS server is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.15](chapters/02-services.md#rec-2-2-15) | Ensure telnet-server is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.16](chapters/02-services.md#rec-2-2-16) | Ensure nfs-utils is not installed or the nfs-server service is masked | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.17](chapters/02-services.md#rec-2-2-17) | Ensure rpcbind is not installed or the rpcbind services are masked | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.18](chapters/02-services.md#rec-2-2-18) | Ensure rsync is not installed or the rsyncd service is masked | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.19](chapters/02-services.md#rec-2-2-19) | Ensure mail transfer agent is configured for local-only mode | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.3.1](chapters/02-services.md#rec-2-3-1) | Ensure NIS Client is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.3.2](chapters/02-services.md#rec-2-3-2) | Ensure rsh client is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.3.3](chapters/02-services.md#rec-2-3-3) | Ensure talk client is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.3.4](chapters/02-services.md#rec-2-3-4) | Ensure telnet client is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.3.5](chapters/02-services.md#rec-2-3-5) | Ensure LDAP client is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.4](chapters/02-services.md#rec-2-4) | Ensure nonessential services are removed or masked | Manual | Level 1 - Server, Level 1 - Workstation |
| [3.1.1](chapters/03-network-configuration.md#rec-3-1-1) | Disable IPv6 | Manual | Level 2 - Server, Level 2 - Workstation |
| [3.1.2](chapters/03-network-configuration.md#rec-3-1-2) | Ensure wireless interfaces are disabled | Manual | Level 1 - Server, Level 2 - Workstation |
| [3.2.1](chapters/03-network-configuration.md#rec-3-2-1) | Ensure IP forwarding is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.2.2](chapters/03-network-configuration.md#rec-3-2-2) | Ensure packet redirect sending is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.1](chapters/03-network-configuration.md#rec-3-3-1) | Ensure source routed packets are not accepted | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.2](chapters/03-network-configuration.md#rec-3-3-2) | Ensure ICMP redirects are not accepted | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.3](chapters/03-network-configuration.md#rec-3-3-3) | Ensure secure ICMP redirects are not accepted | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.4](chapters/03-network-configuration.md#rec-3-3-4) | Ensure suspicious packets are logged | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.5](chapters/03-network-configuration.md#rec-3-3-5) | Ensure broadcast ICMP requests are ignored | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.6](chapters/03-network-configuration.md#rec-3-3-6) | Ensure bogus ICMP responses are ignored | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.7](chapters/03-network-configuration.md#rec-3-3-7) | Ensure Reverse Path Filtering is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.8](chapters/03-network-configuration.md#rec-3-3-8) | Ensure TCP SYN Cookies is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.9](chapters/03-network-configuration.md#rec-3-3-9) | Ensure IPv6 router advertisements are not accepted | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.4.1](chapters/03-network-configuration.md#rec-3-4-1) | Ensure DCCP is disabled | Automated | Level 2 - Server, Level 2 - Workstation |
| [3.4.2](chapters/03-network-configuration.md#rec-3-4-2) | Ensure SCTP is disabled | Automated | Level 2 - Server, Level 2 - Workstation |
| [3.5.1.1](chapters/03-network-configuration.md#rec-3-5-1-1) | Ensure iptables package is installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.5.2.1](chapters/03-network-configuration.md#rec-3-5-2-1) | Ensure loopback traffic is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.5.2.2](chapters/03-network-configuration.md#rec-3-5-2-2) | Ensure outbound and established connections are configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [3.5.2.3](chapters/03-network-configuration.md#rec-3-5-2-3) | Ensure firewall rules exist for all open ports | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.5.2.4](chapters/03-network-configuration.md#rec-3-5-2-4) | Ensure default deny firewall policy | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.5.3.1](chapters/03-network-configuration.md#rec-3-5-3-1) | Ensure IPv6 loopback traffic is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.5.3.2](chapters/03-network-configuration.md#rec-3-5-3-2) | Ensure IPv6 outbound and established connections are configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [3.5.3.3](chapters/03-network-configuration.md#rec-3-5-3-3) | Ensure IPv6 firewall rules exist for all open ports | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.5.3.4](chapters/03-network-configuration.md#rec-3-5-3-4) | Ensure IPv6 default deny firewall policy | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.1.1.1](chapters/04-logging-and-auditing.md#rec-4-1-1-1) | Ensure auditd is installed | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.1.2](chapters/04-logging-and-auditing.md#rec-4-1-1-2) | Ensure auditd service is enabled and running | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.1.3](chapters/04-logging-and-auditing.md#rec-4-1-1-3) | Ensure auditing for processes that start prior to auditd is enabled | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.2.1](chapters/04-logging-and-auditing.md#rec-4-1-2-1) | Ensure audit log storage size is configured | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.2.2](chapters/04-logging-and-auditing.md#rec-4-1-2-2) | Ensure audit logs are not automatically deleted | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.2.3](chapters/04-logging-and-auditing.md#rec-4-1-2-3) | Ensure system is disabled when audit logs are full | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.2.4](chapters/04-logging-and-auditing.md#rec-4-1-2-4) | Ensure audit_backlog_limit is sufficient | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.3](chapters/04-logging-and-auditing.md#rec-4-1-3) | Ensure events that modify date and time information are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.4](chapters/04-logging-and-auditing.md#rec-4-1-4) | Ensure events that modify user/group information are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.5](chapters/04-logging-and-auditing.md#rec-4-1-5) | Ensure events that modify the system's network environment are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.6](chapters/04-logging-and-auditing.md#rec-4-1-6) | Ensure events that modify the system's Mandatory Access Controls are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.7](chapters/04-logging-and-auditing.md#rec-4-1-7) | Ensure login and logout events are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.8](chapters/04-logging-and-auditing.md#rec-4-1-8) | Ensure session initiation information is collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.9](chapters/04-logging-and-auditing.md#rec-4-1-9) | Ensure discretionary access control permission modification events are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.10](chapters/04-logging-and-auditing.md#rec-4-1-10) | Ensure unsuccessful unauthorized file access attempts are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.11](chapters/04-logging-and-auditing.md#rec-4-1-11) | Ensure use of privileged commands is collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.12](chapters/04-logging-and-auditing.md#rec-4-1-12) | Ensure successful file system mounts are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.13](chapters/04-logging-and-auditing.md#rec-4-1-13) | Ensure file deletion events by users are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.14](chapters/04-logging-and-auditing.md#rec-4-1-14) | Ensure changes to system administration scope (sudoers) is collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.15](chapters/04-logging-and-auditing.md#rec-4-1-15) | Ensure system administrator command executions (sudo) are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.16](chapters/04-logging-and-auditing.md#rec-4-1-16) | Ensure kernel module loading and unloading is collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.17](chapters/04-logging-and-auditing.md#rec-4-1-17) | Ensure the audit configuration is immutable | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.2.1.1](chapters/04-logging-and-auditing.md#rec-4-2-1-1) | Ensure rsyslog is installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.2.1.2](chapters/04-logging-and-auditing.md#rec-4-2-1-2) | Ensure rsyslog Service is enabled and running | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.2.1.3](chapters/04-logging-and-auditing.md#rec-4-2-1-3) | Ensure rsyslog default file permissions configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.2.1.4](chapters/04-logging-and-auditing.md#rec-4-2-1-4) | Ensure logging is configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [4.2.1.5](chapters/04-logging-and-auditing.md#rec-4-2-1-5) | Ensure rsyslog is configured to send logs to a remote log host | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.2.1.6](chapters/04-logging-and-auditing.md#rec-4-2-1-6) | Ensure remote rsyslog messages are only accepted on designated log hosts. | Manual | Level 1 - Server, Level 1 - Workstation |
| [4.2.2.1](chapters/04-logging-and-auditing.md#rec-4-2-2-1) | Ensure journald is configured to send logs to rsyslog | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.2.2.2](chapters/04-logging-and-auditing.md#rec-4-2-2-2) | Ensure journald is configured to compress large log files | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.2.2.3](chapters/04-logging-and-auditing.md#rec-4-2-2-3) | Ensure journald is configured to write logfiles to persistent disk | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.2.3](chapters/04-logging-and-auditing.md#rec-4-2-3) | Ensure permissions on all logfiles are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.2.4](chapters/04-logging-and-auditing.md#rec-4-2-4) | Ensure logrotate is configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [5.1.1](chapters/05-access-authentication-and-authorization.md#rec-5-1-1) | Ensure sudo is installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.2](chapters/05-access-authentication-and-authorization.md#rec-5-1-2) | Ensure sudo commands use pty | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.3](chapters/05-access-authentication-and-authorization.md#rec-5-1-3) | Ensure sudo log file exists | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.1](chapters/05-access-authentication-and-authorization.md#rec-5-2-1) | Ensure cron daemon is enabled and running | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.2](chapters/05-access-authentication-and-authorization.md#rec-5-2-2) | Ensure permissions on /etc/crontab are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.3](chapters/05-access-authentication-and-authorization.md#rec-5-2-3) | Ensure permissions on /etc/cron.hourly are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.4](chapters/05-access-authentication-and-authorization.md#rec-5-2-4) | Ensure permissions on /etc/cron.daily are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.5](chapters/05-access-authentication-and-authorization.md#rec-5-2-5) | Ensure permissions on /etc/cron.weekly are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.6](chapters/05-access-authentication-and-authorization.md#rec-5-2-6) | Ensure permissions on /etc/cron.monthly are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.7](chapters/05-access-authentication-and-authorization.md#rec-5-2-7) | Ensure permissions on /etc/cron.d are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.8](chapters/05-access-authentication-and-authorization.md#rec-5-2-8) | Ensure cron is restricted to authorized users | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.9](chapters/05-access-authentication-and-authorization.md#rec-5-2-9) | Ensure at is restricted to authorized users | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.1](chapters/05-access-authentication-and-authorization.md#rec-5-3-1) | Ensure permissions on /etc/ssh/sshd_config are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.2](chapters/05-access-authentication-and-authorization.md#rec-5-3-2) | Ensure permissions on SSH private host key files are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.3](chapters/05-access-authentication-and-authorization.md#rec-5-3-3) | Ensure permissions on SSH public host key files are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.4](chapters/05-access-authentication-and-authorization.md#rec-5-3-4) | Ensure SSH Protocol is set to 2 | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.5](chapters/05-access-authentication-and-authorization.md#rec-5-3-5) | Ensure SSH access is limited | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.6](chapters/05-access-authentication-and-authorization.md#rec-5-3-6) | Ensure SSH LogLevel is appropriate | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.7](chapters/05-access-authentication-and-authorization.md#rec-5-3-7) | Ensure SSH X11 forwarding is disabled | Automated | Level 1 - Workstation, Level 2 - Server |
| [5.3.8](chapters/05-access-authentication-and-authorization.md#rec-5-3-8) | Ensure SSH MaxAuthTries is set to 4 or less | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.9](chapters/05-access-authentication-and-authorization.md#rec-5-3-9) | Ensure SSH IgnoreRhosts is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.10](chapters/05-access-authentication-and-authorization.md#rec-5-3-10) | Ensure SSH HostbasedAuthentication is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.11](chapters/05-access-authentication-and-authorization.md#rec-5-3-11) | Ensure SSH root login is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.12](chapters/05-access-authentication-and-authorization.md#rec-5-3-12) | Ensure SSH PermitEmptyPasswords is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.13](chapters/05-access-authentication-and-authorization.md#rec-5-3-13) | Ensure SSH PermitUserEnvironment is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.14](chapters/05-access-authentication-and-authorization.md#rec-5-3-14) | Ensure only strong Ciphers are used | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.15](chapters/05-access-authentication-and-authorization.md#rec-5-3-15) | Ensure only strong MAC algorithms are used | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.16](chapters/05-access-authentication-and-authorization.md#rec-5-3-16) | Ensure only strong Key Exchange algorithms are used | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.17](chapters/05-access-authentication-and-authorization.md#rec-5-3-17) | Ensure SSH Idle Timeout Interval is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.18](chapters/05-access-authentication-and-authorization.md#rec-5-3-18) | Ensure SSH LoginGraceTime is set to one minute or less | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.19](chapters/05-access-authentication-and-authorization.md#rec-5-3-19) | Ensure SSH warning banner is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.20](chapters/05-access-authentication-and-authorization.md#rec-5-3-20) | Ensure SSH PAM is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.21](chapters/05-access-authentication-and-authorization.md#rec-5-3-21) | Ensure SSH AllowTcpForwarding is disabled | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.3.22](chapters/05-access-authentication-and-authorization.md#rec-5-3-22) | Ensure SSH MaxStartups is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.23](chapters/05-access-authentication-and-authorization.md#rec-5-3-23) | Ensure SSH MaxSessions is limited | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.1](chapters/05-access-authentication-and-authorization.md#rec-5-4-1) | Ensure password creation requirements are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.2](chapters/05-access-authentication-and-authorization.md#rec-5-4-2) | Ensure lockout for failed password attempts is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.3](chapters/05-access-authentication-and-authorization.md#rec-5-4-3) | Ensure password reuse is limited | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.5.1.1](chapters/05-access-authentication-and-authorization.md#rec-5-5-1-1) | Ensure password hashing algorithm is SHA-512 | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.5.1.2](chapters/05-access-authentication-and-authorization.md#rec-5-5-1-2) | Ensure password expiration is 365 days or less | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.5.1.3](chapters/05-access-authentication-and-authorization.md#rec-5-5-1-3) | Ensure minimum days between password changes is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.5.1.4](chapters/05-access-authentication-and-authorization.md#rec-5-5-1-4) | Ensure password expiration warning days is 7 or more | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.5.1.5](chapters/05-access-authentication-and-authorization.md#rec-5-5-1-5) | Ensure inactive password lock is 30 days or less | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.5.1.6](chapters/05-access-authentication-and-authorization.md#rec-5-5-1-6) | Ensure all users last password change date is in the past | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.5.2](chapters/05-access-authentication-and-authorization.md#rec-5-5-2) | Ensure system accounts are secured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.5.3](chapters/05-access-authentication-and-authorization.md#rec-5-5-3) | Ensure default group for the root account is GID 0 | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.5.4](chapters/05-access-authentication-and-authorization.md#rec-5-5-4) | Ensure default user shell timeout is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.5.5](chapters/05-access-authentication-and-authorization.md#rec-5-5-5) | Ensure default user umask is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.6](chapters/05-access-authentication-and-authorization.md#rec-5-6) | Ensure root login is restricted to system console | Manual | Level 1 - Server, Level 1 - Workstation |
| [5.7](chapters/05-access-authentication-and-authorization.md#rec-5-7) | Ensure access to the su command is restricted | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.1](chapters/06-system-maintenance.md#rec-6-1-1) | Audit system file permissions | Manual | Level 2 - Server, Level 2 - Workstation |
| [6.1.2](chapters/06-system-maintenance.md#rec-6-1-2) | Ensure permissions on /etc/passwd are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.3](chapters/06-system-maintenance.md#rec-6-1-3) | Ensure permissions on /etc/shadow are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.4](chapters/06-system-maintenance.md#rec-6-1-4) | Ensure permissions on /etc/group are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.5](chapters/06-system-maintenance.md#rec-6-1-5) | Ensure permissions on /etc/passwd- are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.6](chapters/06-system-maintenance.md#rec-6-1-6) | Ensure permissions on /etc/shadow- are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.7](chapters/06-system-maintenance.md#rec-6-1-7) | Ensure permissions on /etc/group- are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.8](chapters/06-system-maintenance.md#rec-6-1-8) | Ensure no world writable files exist | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.9](chapters/06-system-maintenance.md#rec-6-1-9) | Ensure no unowned files or directories exist | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.10](chapters/06-system-maintenance.md#rec-6-1-10) | Ensure no ungrouped files or directories exist | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.11](chapters/06-system-maintenance.md#rec-6-1-11) | Audit SUID executables | Manual | Level 1 - Server, Level 1 - Workstation |
| [6.1.12](chapters/06-system-maintenance.md#rec-6-1-12) | Audit SGID executables | Manual | Level 1 - Server, Level 1 - Workstation |
| [6.2.1](chapters/06-system-maintenance.md#rec-6-2-1) | Ensure accounts in /etc/passwd use shadowed passwords | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.2](chapters/06-system-maintenance.md#rec-6-2-2) | Ensure /etc/shadow password fields are not empty | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.3](chapters/06-system-maintenance.md#rec-6-2-3) | Ensure root is the only UID 0 account | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.4](chapters/06-system-maintenance.md#rec-6-2-4) | Ensure root PATH Integrity | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.5](chapters/06-system-maintenance.md#rec-6-2-5) | Ensure all users' home directories exist | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.6](chapters/06-system-maintenance.md#rec-6-2-6) | Ensure users' home directories permissions are 750 or more restrictive | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.7](chapters/06-system-maintenance.md#rec-6-2-7) | Ensure users own their home directories | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.8](chapters/06-system-maintenance.md#rec-6-2-8) | Ensure users' dot files are not group or world writable | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.9](chapters/06-system-maintenance.md#rec-6-2-9) | Ensure no users have .forward files | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.10](chapters/06-system-maintenance.md#rec-6-2-10) | Ensure no users have .netrc files | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.11](chapters/06-system-maintenance.md#rec-6-2-11) | Ensure users' .netrc Files are not group or world accessible | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.12](chapters/06-system-maintenance.md#rec-6-2-12) | Ensure no users have .rhosts files | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.13](chapters/06-system-maintenance.md#rec-6-2-13) | Ensure all groups in /etc/passwd exist in /etc/group | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.14](chapters/06-system-maintenance.md#rec-6-2-14) | Ensure no duplicate UIDs exist | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.15](chapters/06-system-maintenance.md#rec-6-2-15) | Ensure no duplicate GIDs exist | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.16](chapters/06-system-maintenance.md#rec-6-2-16) | Ensure no duplicate user names exist | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.17](chapters/06-system-maintenance.md#rec-6-2-17) | Ensure no duplicate group names exist | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.18](chapters/06-system-maintenance.md#rec-6-2-18) | Ensure shadow group is empty | Automated | Level 1 - Server, Level 1 - Workstation |
