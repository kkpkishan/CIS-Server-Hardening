# CIS SUSE Linux Enterprise 11 Benchmark v2.1.1

Source PDF: `CIS_SUSE_Linux_Enterprise_11_Benchmark_v2.1.1.pdf` · released 02-22-2022

| | |
|---|---|
| Recommendations | 222 |
| Automated / Manual | 190 / 32 |
| Level 1 / Level 2 | 181 / 41 |
| Word coverage | 50,931 / 50,931 words of the PDF |
| Validation | **PASS_WITH_WARNINGS** (0 errors, 1 warnings; see `validation.json`) |
| CIS code that does not run as printed | 0 blocks, corrected copy added next to each |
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
| [1.1.1.1](chapters/01-initial-setup.md#rec-1-1-1-1) | Ensure mounting of cramfs filesystems is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.1.2](chapters/01-initial-setup.md#rec-1-1-1-2) | Ensure mounting of freevxfs filesystems is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.1.3](chapters/01-initial-setup.md#rec-1-1-1-3) | Ensure mounting of jffs2 filesystems is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.1.4](chapters/01-initial-setup.md#rec-1-1-1-4) | Ensure mounting of hfs filesystems is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.1.5](chapters/01-initial-setup.md#rec-1-1-1-5) | Ensure mounting of hfsplus filesystems is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.1.6](chapters/01-initial-setup.md#rec-1-1-1-6) | Ensure mounting of squashfs filesystems is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.1.7](chapters/01-initial-setup.md#rec-1-1-1-7) | Ensure mounting of udf filesystems is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.1.8](chapters/01-initial-setup.md#rec-1-1-1-8) | Ensure mounting of FAT filesystems is disabled | Automated | Level 2 - Workstation, Level 2 - Server |
| [1.1.2](chapters/01-initial-setup.md#rec-1-1-2) | Ensure separate partition exists for /tmp | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.1.3](chapters/01-initial-setup.md#rec-1-1-3) | Ensure nodev option set on /tmp partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.4](chapters/01-initial-setup.md#rec-1-1-4) | Ensure nosuid option set on /tmp partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.5](chapters/01-initial-setup.md#rec-1-1-5) | Ensure noexec option set on /tmp partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.6](chapters/01-initial-setup.md#rec-1-1-6) | Ensure separate partition exists for /var | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.1.7](chapters/01-initial-setup.md#rec-1-1-7) | Ensure separate partition exists for /var/tmp | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.1.8](chapters/01-initial-setup.md#rec-1-1-8) | Ensure nodev option set on /var/tmp partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.9](chapters/01-initial-setup.md#rec-1-1-9) | Ensure nosuid option set on /var/tmp partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.10](chapters/01-initial-setup.md#rec-1-1-10) | Ensure noexec option set on /var/tmp partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.11](chapters/01-initial-setup.md#rec-1-1-11) | Ensure separate partition exists for /var/log | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.1.12](chapters/01-initial-setup.md#rec-1-1-12) | Ensure separate partition exists for /var/log/audit | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.1.13](chapters/01-initial-setup.md#rec-1-1-13) | Ensure separate partition exists for /home | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.1.14](chapters/01-initial-setup.md#rec-1-1-14) | Ensure nodev option set on /home partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.15](chapters/01-initial-setup.md#rec-1-1-15) | Ensure nodev option set on /dev/shm partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.16](chapters/01-initial-setup.md#rec-1-1-16) | Ensure nosuid option set on /dev/shm partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.17](chapters/01-initial-setup.md#rec-1-1-17) | Ensure noexec option set on /dev/shm partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.18](chapters/01-initial-setup.md#rec-1-1-18) | Ensure nodev option set on removable media partitions | Manual | Level 1 - Server, Level 1 - Workstation |
| [1.1.19](chapters/01-initial-setup.md#rec-1-1-19) | Ensure nosuid option set on removable media partitions | Manual | Level 1 - Server, Level 1 - Workstation |
| [1.1.20](chapters/01-initial-setup.md#rec-1-1-20) | Ensure noexec option set on removable media partitions | Manual | Level 1 - Server, Level 1 - Workstation |
| [1.1.21](chapters/01-initial-setup.md#rec-1-1-21) | Ensure sticky bit is set on all world-writable directories | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.22](chapters/01-initial-setup.md#rec-1-1-22) | Disable Automounting | Automated | Level 1 - Server, Level 2 - Workstation |
| [1.2.1](chapters/01-initial-setup.md#rec-1-2-1) | Ensure package manager repositories are configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [1.2.2](chapters/01-initial-setup.md#rec-1-2-2) | Ensure GPG keys are configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [1.3.1](chapters/01-initial-setup.md#rec-1-3-1) | Ensure AIDE is installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.3.2](chapters/01-initial-setup.md#rec-1-3-2) | Ensure filesystem integrity is regularly checked | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.4.1](chapters/01-initial-setup.md#rec-1-4-1) | Ensure permissions on bootloader config are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.4.2](chapters/01-initial-setup.md#rec-1-4-2) | Ensure bootloader password is set | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.4.3](chapters/01-initial-setup.md#rec-1-4-3) | Ensure authentication required for single user mode | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.5.1](chapters/01-initial-setup.md#rec-1-5-1) | Ensure core dumps are restricted | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.5.2](chapters/01-initial-setup.md#rec-1-5-2) | Ensure XD/NX support is enabled | Manual | Level 1 - Server, Level 1 - Workstation |
| [1.5.3](chapters/01-initial-setup.md#rec-1-5-3) | Ensure address space layout randomization (ASLR) is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.5.4](chapters/01-initial-setup.md#rec-1-5-4) | Ensure prelink is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.6.1.1](chapters/01-initial-setup.md#rec-1-6-1-1) | Ensure SELinux is not disabled in bootloader configuration | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.6.1.2](chapters/01-initial-setup.md#rec-1-6-1-2) | Ensure the SELinux state is enforcing | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.6.1.3](chapters/01-initial-setup.md#rec-1-6-1-3) | Ensure SELinux policy is configured | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.6.1.4](chapters/01-initial-setup.md#rec-1-6-1-4) | Ensure SETroubleshoot is not installed | Automated | Level 2 - Server |
| [1.6.1.5](chapters/01-initial-setup.md#rec-1-6-1-5) | Ensure the MCS Translation Service (mcstrans) is not installed | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.6.1.6](chapters/01-initial-setup.md#rec-1-6-1-6) | Ensure no unconfined daemons exist | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.6.2.1](chapters/01-initial-setup.md#rec-1-6-2-1) | Ensure AppArmor is not disabled in bootloader configuration | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.6.2.2](chapters/01-initial-setup.md#rec-1-6-2-2) | Ensure all AppArmor Profiles are enforcing | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.6.3](chapters/01-initial-setup.md#rec-1-6-3) | Ensure SELinux or AppArmor are installed | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.7.1.1](chapters/01-initial-setup.md#rec-1-7-1-1) | Ensure message of the day is configured properly | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.7.1.2](chapters/01-initial-setup.md#rec-1-7-1-2) | Ensure local login warning banner is configured properly | Manual | Level 1 - Server, Level 1 - Workstation |
| [1.7.1.3](chapters/01-initial-setup.md#rec-1-7-1-3) | Ensure remote login warning banner is configured properly | Manual | Level 1 - Server, Level 1 - Workstation |
| [1.7.1.4](chapters/01-initial-setup.md#rec-1-7-1-4) | Ensure permissions on /etc/motd are configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [1.7.1.5](chapters/01-initial-setup.md#rec-1-7-1-5) | Ensure permissions on /etc/issue are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.7.1.6](chapters/01-initial-setup.md#rec-1-7-1-6) | Ensure permissions on /etc/issue.net are configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [1.7.2](chapters/01-initial-setup.md#rec-1-7-2) | Ensure GDM login banner is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.8](chapters/01-initial-setup.md#rec-1-8) | Ensure updates, patches, and additional security software are installed | Manual | Level 1 - Server, Level 1 - Workstation |
| [2.1.1](chapters/02-services.md#rec-2-1-1) | Ensure chargen services are not enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.2](chapters/02-services.md#rec-2-1-2) | Ensure daytime services are not enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.3](chapters/02-services.md#rec-2-1-3) | Ensure discard services are not enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.4](chapters/02-services.md#rec-2-1-4) | Ensure echo services are not enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.5](chapters/02-services.md#rec-2-1-5) | Ensure time services are not enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.6](chapters/02-services.md#rec-2-1-6) | Ensure rsh server is not enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.7](chapters/02-services.md#rec-2-1-7) | Ensure talk server is not enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.8](chapters/02-services.md#rec-2-1-8) | Ensure telnet server is not enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.9](chapters/02-services.md#rec-2-1-9) | Ensure tftp server is not enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.10](chapters/02-services.md#rec-2-1-10) | Ensure rsync service is not enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.11](chapters/02-services.md#rec-2-1-11) | Ensure xinetd is not enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.1.1](chapters/02-services.md#rec-2-2-1-1) | Ensure time synchronization is in use | Manual | Level 1 - Server, Level 1 - Workstation |
| [2.2.1.2](chapters/02-services.md#rec-2-2-1-2) | Ensure ntp is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.2](chapters/02-services.md#rec-2-2-2) | Ensure X Window System is not installed | Automated | Level 1 - Server |
| [2.2.3](chapters/02-services.md#rec-2-2-3) | Ensure Avahi Server is not enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.4](chapters/02-services.md#rec-2-2-4) | Ensure CUPS is not enabled | Automated | Level 1 - Server, Level 2 - Workstation |
| [2.2.5](chapters/02-services.md#rec-2-2-5) | Ensure DHCP Server is not enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.6](chapters/02-services.md#rec-2-2-6) | Ensure LDAP server is not enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.7](chapters/02-services.md#rec-2-2-7) | Ensure NFS and RPC are not enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.8](chapters/02-services.md#rec-2-2-8) | Ensure DNS Server is not enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.9](chapters/02-services.md#rec-2-2-9) | Ensure FTP Server is not enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.10](chapters/02-services.md#rec-2-2-10) | Ensure HTTP server is not enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.11](chapters/02-services.md#rec-2-2-11) | Ensure IMAP and POP3 server is not enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.12](chapters/02-services.md#rec-2-2-12) | Ensure Samba is not enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.13](chapters/02-services.md#rec-2-2-13) | Ensure HTTP Proxy Server is not enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.14](chapters/02-services.md#rec-2-2-14) | Ensure SNMP Server is not enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.15](chapters/02-services.md#rec-2-2-15) | Ensure mail transfer agent is configured for local-only mode | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.16](chapters/02-services.md#rec-2-2-16) | Ensure NIS Server is not enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.17](chapters/02-services.md#rec-2-2-17) | Ensure rsync service is not enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.3.1](chapters/02-services.md#rec-2-3-1) | Ensure NIS Client is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.3.2](chapters/02-services.md#rec-2-3-2) | Ensure rsh client is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.3.3](chapters/02-services.md#rec-2-3-3) | Ensure talk client is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.3.4](chapters/02-services.md#rec-2-3-4) | Ensure telnet client is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.3.5](chapters/02-services.md#rec-2-3-5) | Ensure LDAP client is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.1.1](chapters/03-network-configuration.md#rec-3-1-1) | Ensure IP forwarding is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.1.2](chapters/03-network-configuration.md#rec-3-1-2) | Ensure packet redirect sending is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.2.1](chapters/03-network-configuration.md#rec-3-2-1) | Ensure source routed packets are not accepted | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.2.2](chapters/03-network-configuration.md#rec-3-2-2) | Ensure ICMP redirects are not accepted | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.2.3](chapters/03-network-configuration.md#rec-3-2-3) | Ensure secure ICMP redirects are not accepted | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.2.4](chapters/03-network-configuration.md#rec-3-2-4) | Ensure suspicious packets are logged | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.2.5](chapters/03-network-configuration.md#rec-3-2-5) | Ensure broadcast ICMP requests are ignored | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.2.6](chapters/03-network-configuration.md#rec-3-2-6) | Ensure bogus ICMP responses are ignored | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.2.7](chapters/03-network-configuration.md#rec-3-2-7) | Ensure Reverse Path Filtering is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.2.8](chapters/03-network-configuration.md#rec-3-2-8) | Ensure TCP SYN Cookies is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.1](chapters/03-network-configuration.md#rec-3-3-1) | Ensure IPv6 router advertisements are not accepted | Manual | Level 1 - Server, Level 1 - Workstation |
| [3.3.2](chapters/03-network-configuration.md#rec-3-3-2) | Ensure IPv6 redirects are not accepted | Manual | Level 1 - Server, Level 1 - Workstation |
| [3.3.3](chapters/03-network-configuration.md#rec-3-3-3) | Ensure IPv6 is disabled | Manual | Level 1 - Server, Level 1 - Workstation |
| [3.4.1](chapters/03-network-configuration.md#rec-3-4-1) | Ensure TCP Wrappers is installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.4.2](chapters/03-network-configuration.md#rec-3-4-2) | Ensure /etc/hosts.allow is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.4.3](chapters/03-network-configuration.md#rec-3-4-3) | Ensure /etc/hosts.deny is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.4.4](chapters/03-network-configuration.md#rec-3-4-4) | Ensure permissions on /etc/hosts.allow are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.4.5](chapters/03-network-configuration.md#rec-3-4-5) | Ensure permissions on /etc/hosts.deny are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.5.1](chapters/03-network-configuration.md#rec-3-5-1) | Ensure DCCP is disabled | Manual | Level 1 - Server, Level 1 - Workstation |
| [3.5.2](chapters/03-network-configuration.md#rec-3-5-2) | Ensure SCTP is disabled | Manual | Level 1 - Server, Level 1 - Workstation |
| [3.5.3](chapters/03-network-configuration.md#rec-3-5-3) | Ensure RDS is disabled | Manual | Level 1 - Server, Level 1 - Workstation |
| [3.5.4](chapters/03-network-configuration.md#rec-3-5-4) | Ensure TIPC is disabled | Manual | Level 1 - Server, Level 1 - Workstation |
| [3.6.1](chapters/03-network-configuration.md#rec-3-6-1) | Ensure iptables is installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.6.2](chapters/03-network-configuration.md#rec-3-6-2) | Ensure default deny firewall policy | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.6.3](chapters/03-network-configuration.md#rec-3-6-3) | Ensure loopback traffic is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.6.4](chapters/03-network-configuration.md#rec-3-6-4) | Ensure outbound and established connections are configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [3.6.5](chapters/03-network-configuration.md#rec-3-6-5) | Ensure firewall rules exist for all open ports | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.7](chapters/03-network-configuration.md#rec-3-7) | Ensure wireless interfaces are disabled | Manual | Level 1 - Server, Level 2 - Workstation |
| [4.1.1.1](chapters/04-logging-and-auditing.md#rec-4-1-1-1) | Ensure audit log storage size is configured | Manual | Level 2 - Server, Level 2 - Workstation |
| [4.1.1.2](chapters/04-logging-and-auditing.md#rec-4-1-1-2) | Ensure system is disabled when audit logs are full | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.1.3](chapters/04-logging-and-auditing.md#rec-4-1-1-3) | Ensure audit logs are not automatically deleted | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.2](chapters/04-logging-and-auditing.md#rec-4-1-2) | Ensure auditd service is enabled | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.3](chapters/04-logging-and-auditing.md#rec-4-1-3) | Ensure auditing for processes that start prior to auditd is enabled | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.4](chapters/04-logging-and-auditing.md#rec-4-1-4) | Ensure events that modify date and time information are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.5](chapters/04-logging-and-auditing.md#rec-4-1-5) | Ensure events that modify user/group information are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.6](chapters/04-logging-and-auditing.md#rec-4-1-6) | Ensure events that modify the system's network environment are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.7](chapters/04-logging-and-auditing.md#rec-4-1-7) | Ensure events that modify the system's Mandatory Access Controls are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.8](chapters/04-logging-and-auditing.md#rec-4-1-8) | Ensure login and logout events are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.9](chapters/04-logging-and-auditing.md#rec-4-1-9) | Ensure session initiation information is collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.10](chapters/04-logging-and-auditing.md#rec-4-1-10) | Ensure discretionary access control permission modification events are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.11](chapters/04-logging-and-auditing.md#rec-4-1-11) | Ensure unsuccessful unauthorized file access attempts are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.12](chapters/04-logging-and-auditing.md#rec-4-1-12) | Ensure use of privileged commands is collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.13](chapters/04-logging-and-auditing.md#rec-4-1-13) | Ensure successful file system mounts are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.14](chapters/04-logging-and-auditing.md#rec-4-1-14) | Ensure file deletion events by users are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.15](chapters/04-logging-and-auditing.md#rec-4-1-15) | Ensure changes to system administration scope (sudoers) is collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.16](chapters/04-logging-and-auditing.md#rec-4-1-16) | Ensure system administrator actions (sudolog) are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.17](chapters/04-logging-and-auditing.md#rec-4-1-17) | Ensure kernel module loading and unloading is collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.1.18](chapters/04-logging-and-auditing.md#rec-4-1-18) | Ensure the audit configuration is immutable | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.2.1.1](chapters/04-logging-and-auditing.md#rec-4-2-1-1) | Ensure rsyslog Service is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.2.1.2](chapters/04-logging-and-auditing.md#rec-4-2-1-2) | Ensure logging is configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [4.2.1.3](chapters/04-logging-and-auditing.md#rec-4-2-1-3) | Ensure rsyslog default file permissions configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.2.1.4](chapters/04-logging-and-auditing.md#rec-4-2-1-4) | Ensure rsyslog is configured to send logs to a remote log host | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.2.1.5](chapters/04-logging-and-auditing.md#rec-4-2-1-5) | Ensure remote rsyslog messages are only accepted on designated log hosts. | Manual | Level 1 - Server, Level 1 - Workstation |
| [4.2.2.1](chapters/04-logging-and-auditing.md#rec-4-2-2-1) | Ensure syslog-ng service is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.2.2.2](chapters/04-logging-and-auditing.md#rec-4-2-2-2) | Ensure logging is configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [4.2.2.3](chapters/04-logging-and-auditing.md#rec-4-2-2-3) | Ensure syslog-ng default file permissions configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.2.2.4](chapters/04-logging-and-auditing.md#rec-4-2-2-4) | Ensure syslog-ng is configured to send logs to a remote log host | Manual | Level 1 - Server, Level 1 - Workstation |
| [4.2.2.5](chapters/04-logging-and-auditing.md#rec-4-2-2-5) | Ensure remote syslog-ng messages are only accepted on designated log hosts | Manual | Level 1 - Server, Level 1 - Workstation |
| [4.2.3](chapters/04-logging-and-auditing.md#rec-4-2-3) | Ensure rsyslog or syslog-ng is installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.2.4](chapters/04-logging-and-auditing.md#rec-4-2-4) | Ensure permissions on all logfiles are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.3](chapters/04-logging-and-auditing.md#rec-4-3) | Ensure logrotate is configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [5.1.1](chapters/05-access-authentication-and-authorization.md#rec-5-1-1) | Ensure cron daemon is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.2](chapters/05-access-authentication-and-authorization.md#rec-5-1-2) | Ensure permissions on /etc/crontab are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.3](chapters/05-access-authentication-and-authorization.md#rec-5-1-3) | Ensure permissions on /etc/cron.hourly are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.4](chapters/05-access-authentication-and-authorization.md#rec-5-1-4) | Ensure permissions on /etc/cron.daily are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.5](chapters/05-access-authentication-and-authorization.md#rec-5-1-5) | Ensure permissions on /etc/cron.weekly are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.6](chapters/05-access-authentication-and-authorization.md#rec-5-1-6) | Ensure permissions on /etc/cron.monthly are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.7](chapters/05-access-authentication-and-authorization.md#rec-5-1-7) | Ensure permissions on /etc/cron.d are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.8](chapters/05-access-authentication-and-authorization.md#rec-5-1-8) | Ensure at/cron is restricted to authorized users | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.1](chapters/05-access-authentication-and-authorization.md#rec-5-2-1) | Ensure permissions on /etc/ssh/sshd_config are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.2](chapters/05-access-authentication-and-authorization.md#rec-5-2-2) | Ensure SSH Protocol is set to 2 | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.3](chapters/05-access-authentication-and-authorization.md#rec-5-2-3) | Ensure SSH LogLevel is set to INFO | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.4](chapters/05-access-authentication-and-authorization.md#rec-5-2-4) | Ensure SSH X11 forwarding is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.5](chapters/05-access-authentication-and-authorization.md#rec-5-2-5) | Ensure SSH MaxAuthTries is set to 4 or less | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.6](chapters/05-access-authentication-and-authorization.md#rec-5-2-6) | Ensure SSH IgnoreRhosts is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.7](chapters/05-access-authentication-and-authorization.md#rec-5-2-7) | Ensure SSH HostbasedAuthentication is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.8](chapters/05-access-authentication-and-authorization.md#rec-5-2-8) | Ensure SSH root login is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.9](chapters/05-access-authentication-and-authorization.md#rec-5-2-9) | Ensure SSH PermitEmptyPasswords is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.10](chapters/05-access-authentication-and-authorization.md#rec-5-2-10) | Ensure SSH PermitUserEnvironment is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.11](chapters/05-access-authentication-and-authorization.md#rec-5-2-11) | Ensure only approved MAC algorithms are used | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.12](chapters/05-access-authentication-and-authorization.md#rec-5-2-12) | Ensure SSH Idle Timeout Interval is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.13](chapters/05-access-authentication-and-authorization.md#rec-5-2-13) | Ensure SSH LoginGraceTime is set to one minute or less | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.14](chapters/05-access-authentication-and-authorization.md#rec-5-2-14) | Ensure SSH access is limited | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.15](chapters/05-access-authentication-and-authorization.md#rec-5-2-15) | Ensure SSH warning banner is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.1](chapters/05-access-authentication-and-authorization.md#rec-5-3-1) | Ensure password creation requirements are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.2](chapters/05-access-authentication-and-authorization.md#rec-5-3-2) | Ensure lockout for failed password attempts is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.3](chapters/05-access-authentication-and-authorization.md#rec-5-3-3) | Ensure password reuse is limited | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.4](chapters/05-access-authentication-and-authorization.md#rec-5-3-4) | Ensure password hashing algorithm is SHA-512 | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.1.1](chapters/05-access-authentication-and-authorization.md#rec-5-4-1-1) | Ensure password expiration is 365 days or less | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.1.2](chapters/05-access-authentication-and-authorization.md#rec-5-4-1-2) | Ensure minimum days between password changes is 7 or more | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.1.3](chapters/05-access-authentication-and-authorization.md#rec-5-4-1-3) | Ensure password expiration warning days is 7 or more | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.1.4](chapters/05-access-authentication-and-authorization.md#rec-5-4-1-4) | Ensure inactive password lock is 30 days or less | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.1.5](chapters/05-access-authentication-and-authorization.md#rec-5-4-1-5) | Ensure all users last password change date is in the past | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.2](chapters/05-access-authentication-and-authorization.md#rec-5-4-2) | Ensure system accounts are non-login | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.3](chapters/05-access-authentication-and-authorization.md#rec-5-4-3) | Ensure default group for the root account is GID 0 | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.4](chapters/05-access-authentication-and-authorization.md#rec-5-4-4) | Ensure default user umask is 027 or more restrictive | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.5](chapters/05-access-authentication-and-authorization.md#rec-5-4-5) | Ensure default user shell timeout is 900 seconds or less | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.5](chapters/05-access-authentication-and-authorization.md#rec-5-5) | Ensure root login is restricted to system console | Manual | Level 1 - Server, Level 1 - Workstation |
| [5.6](chapters/05-access-authentication-and-authorization.md#rec-5-6) | Ensure access to the su command is restricted | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.1](chapters/06-system-maintenance.md#rec-6-1-1) | Audit system file permissions | Manual | Level 2 - Server, Level 2 - Workstation |
| [6.1.2](chapters/06-system-maintenance.md#rec-6-1-2) | Ensure permissions on /etc/passwd are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.3](chapters/06-system-maintenance.md#rec-6-1-3) | Ensure permissions on /etc/shadow are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.4](chapters/06-system-maintenance.md#rec-6-1-4) | Ensure permissions on /etc/group are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.5](chapters/06-system-maintenance.md#rec-6-1-5) | Ensure permissions on /etc/passwd.old are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.6](chapters/06-system-maintenance.md#rec-6-1-6) | Ensure permissions on /etc/shadow.old are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.7](chapters/06-system-maintenance.md#rec-6-1-7) | Ensure permissions on /etc/group.old are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.8](chapters/06-system-maintenance.md#rec-6-1-8) | Ensure no world writable files exist | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.9](chapters/06-system-maintenance.md#rec-6-1-9) | Ensure no unowned files or directories exist | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.10](chapters/06-system-maintenance.md#rec-6-1-10) | Ensure no ungrouped files or directories exist | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.11](chapters/06-system-maintenance.md#rec-6-1-11) | Audit SUID executables | Manual | Level 1 - Server, Level 1 - Workstation |
| [6.1.12](chapters/06-system-maintenance.md#rec-6-1-12) | Audit SGID executables | Manual | Level 1 - Server, Level 1 - Workstation |
| [6.2.1](chapters/06-system-maintenance.md#rec-6-2-1) | Ensure password fields are not empty | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.2](chapters/06-system-maintenance.md#rec-6-2-2) | Ensure no legacy "+" entries exist in /etc/passwd | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.3](chapters/06-system-maintenance.md#rec-6-2-3) | Ensure no legacy "+" entries exist in /etc/shadow | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.4](chapters/06-system-maintenance.md#rec-6-2-4) | Ensure no legacy "+" entries exist in /etc/group | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.5](chapters/06-system-maintenance.md#rec-6-2-5) | Ensure root is the only UID 0 account | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.6](chapters/06-system-maintenance.md#rec-6-2-6) | Ensure root PATH Integrity | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.7](chapters/06-system-maintenance.md#rec-6-2-7) | Ensure all users' home directories exist | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.8](chapters/06-system-maintenance.md#rec-6-2-8) | Ensure users' home directories permissions are 750 or more restrictive | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.9](chapters/06-system-maintenance.md#rec-6-2-9) | Ensure users own their home directories | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.10](chapters/06-system-maintenance.md#rec-6-2-10) | Ensure users' dot files are not group or world writable | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.11](chapters/06-system-maintenance.md#rec-6-2-11) | Ensure no users have .forward files | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.12](chapters/06-system-maintenance.md#rec-6-2-12) | Ensure no users have .netrc files | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.13](chapters/06-system-maintenance.md#rec-6-2-13) | Ensure users' .netrc Files are not group or world accessible | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.14](chapters/06-system-maintenance.md#rec-6-2-14) | Ensure no users have .rhosts files | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.15](chapters/06-system-maintenance.md#rec-6-2-15) | Ensure all groups in /etc/passwd exist in /etc/group | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.16](chapters/06-system-maintenance.md#rec-6-2-16) | Ensure no duplicate UIDs exist | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.17](chapters/06-system-maintenance.md#rec-6-2-17) | Ensure no duplicate GIDs exist | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.18](chapters/06-system-maintenance.md#rec-6-2-18) | Ensure no duplicate user names exist | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.19](chapters/06-system-maintenance.md#rec-6-2-19) | Ensure no duplicate group names exist | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.20](chapters/06-system-maintenance.md#rec-6-2-20) | Ensure shadow group is empty | Automated | Level 1 - Server, Level 1 - Workstation |
