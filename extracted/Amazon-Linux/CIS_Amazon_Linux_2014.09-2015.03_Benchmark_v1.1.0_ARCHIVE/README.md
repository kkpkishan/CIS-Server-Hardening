# CIS Amazon Linux 2014.09-2015.03 v1.1.0

Source PDF: `CIS_Amazon_Linux_2014.09-2015.03_Benchmark_v1.1.0_ARCHIVE.pdf` · released 07-06-2015

| | |
|---|---|
| Recommendations | 202 |
| Assessment status | not stated in this PDF |
| Level 1 / Level 2 | 162 / 40 |
| Word coverage | 31,573 / 31,573 words of the PDF |
| Validation | **PASS** (0 errors, 0 warnings; see `validation.json`) |
| CIS code that does not run as printed | 0 blocks, corrected copy added next to each |
| Misprinted headings repaired | 0 recommendations |
| In the Summary Table, missing from the PDF body | none |

Machine-readable: `benchmark.json` (all fields, code blocks with roles) · `index.csv`

## Chapters

- [1 Install Updates, Patches and Additional Security Software](chapters/01-install-updates-patches-and-additional-security-software.md)
- [2 OS Services](chapters/02-os-services.md)
- [3 Special Purpose Services](chapters/03-special-purpose-services.md)
- [4 Network Configuration and Firewalls](chapters/04-network-configuration-and-firewalls.md)
- [5 Logging and Auditing](chapters/05-logging-and-auditing.md)
- [6 System Access, Authentication and Authorization](chapters/06-system-access-authentication-and-authorization.md)
- [7 User Accounts and Environment](chapters/07-user-accounts-and-environment.md)
- [8 Warning Banners](chapters/08-warning-banners.md)
- [9 System Maintenance](chapters/09-system-maintenance.md)

## Profile definitions

The following configuration profiles are defined by this Benchmark:

 **Level 1**

Items in this profile intend to:

`o` be practical and prudent; `o` provide a clear security benefit; and `o` not inhibit the utility of the technology beyond acceptable means.

 **Level 2**

This profile extends the "Level 1" profile. Items in this profile exhibit one or more of the following characteristics:

`o` are intended for environments or use cases where security is paramount. `o` acts as defense in depth measure. `o` may negatively inhibit the utility or performance of the technology.

## Recommendations

| ID | Title | Status | Profile |
|---|---|---|---|
| [1.1.1](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-1-1) | Create Separate Partition for /tmp | Scored |   Level 1 |
| [1.1.2](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-1-2) | Set nodev option for /tmp Partition | Scored |   Level 1 |
| [1.1.3](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-1-3) | Set nosuid option for /tmp Partition | Scored |   Level 1 |
| [1.1.4](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-1-4) | Set noexec option for /tmp Partition | Scored |   Level 1 |
| [1.1.5](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-1-5) | Create Separate Partition for /var | Scored |   Level 1 |
| [1.1.6](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-1-6) | Bind Mount the /var/tmp directory to /tmp | Scored |   Level 1 |
| [1.1.7](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-1-7) | Create Separate Partition for /var/log | Scored |   Level 1 |
| [1.1.8](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-1-8) | Create Separate Partition for /var/log/audit | Scored |   Level 1 |
| [1.1.9](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-1-9) | Create Separate Partition for /home | Scored |   Level 1 |
| [1.1.10](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-1-10) | Add nodev Option to /home | Scored |   Level 1 |
| [1.1.11](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-1-11) | Add nodev Option to Removable Media Partitions | Not Scored |   Level 1 |
| [1.1.12](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-1-12) | Add noexec Option to Removable Media Partitions | Not Scored |   Level 1 |
| [1.1.13](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-1-13) | Add nosuid Option to Removable Media Partitions | Not Scored |   Level 1 |
| [1.1.14](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-1-14) | Add nodev Option to /dev/shm Partition | Scored |   Level 1 |
| [1.1.15](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-1-15) | Add nosuid Option to /dev/shm Partition | Scored |   Level 1 |
| [1.1.16](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-1-16) | Add noexec Option to /dev/shm Partition | Scored |   Level 1 |
| [1.1.17](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-1-17) | Set Sticky Bit on All World-Writable Directories | Scored |   Level 1 |
| [1.1.18](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-1-18) | Disable Mounting of cramfs Filesystems | Not Scored |   Level 2 |
| [1.1.19](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-1-19) | Disable Mounting of freevxfs Filesystems | Not Scored |   Level 2 |
| [1.1.20](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-1-20) | Disable Mounting of jffs2 Filesystems | Not Scored |   Level 2 |
| [1.1.21](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-1-21) | Disable Mounting of hfs Filesystems | Not Scored |   Level 2 |
| [1.1.22](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-1-22) | Disable Mounting of hfsplus Filesystems | Not Scored |   Level 2 |
| [1.1.23](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-1-23) | Disable Mounting of squashfs Filesystems | Not Scored |   Level 2 |
| [1.1.24](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-1-24) | Disable Mounting of udf Filesystems | Not Scored |   Level 2 |
| [1.2.1](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-2-1) | Verify Amazon GPG Key is Installed | Scored |   Level 1 |
| [1.2.2](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-2-2) | Verify that gpgcheck is Globally Activated | Scored |   Level 1 |
| [1.2.3](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-2-3) | Obtain Software Package Updates with yum | Not Scored |   Level 1 |
| [1.2.4](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-2-4) | Verify Package Integrity Using RPM | Not Scored |   Level 1 |
| [1.3.1](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-3-1) | Install AIDE | Scored |   Level 2 |
| [1.3.2](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-3-2) | Implement Periodic Execution of File Integrity | Scored |   Level 2 |
| [1.4.1](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-4-1) | Enable SELinux in /etc/grub.conf | Scored |   Level 2 |
| [1.4.2](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-4-2) | Set the SELinux State | Scored |   Level 2 |
| [1.4.3](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-4-3) | Set the SELinux Policy | Scored |   Level 2 |
| [1.4.4](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-4-4) | Remove SETroubleshoot | Scored |   Level 2 |
| [1.4.5](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-4-5) | Remove MCS Translation Service (mcstrans) | Scored |   Level 2 |
| [1.4.6](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-4-6) | Check for Unconfined Daemons | Scored |   Level 2 |
| [1.4.7](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-4-7) | Install SELinux | Scored |   Level 2 |
| [1.5.1](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-5-1) | Set User/Group Owner on /etc/grub.conf | Scored |   Level 1 |
| [1.5.2](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-5-2) | Set Permissions on /etc/grub.conf | Scored |   Level 1 |
| [1.5.3](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-5-3) | Set Boot Loader Password | Scored |   Level 1 |
| [1.6.1](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-6-1) | Restrict Core Dumps | Scored |   Level 1 |
| [1.6.2](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-6-2) | Enable Randomized Virtual Memory Region Placement | Scored |   Level 1 |
| [1.7](chapters/01-install-updates-patches-and-additional-security-software.md#rec-1-7) | Use the Latest OS Release | Not Scored |   Level 1 |
| [2.1.1](chapters/02-os-services.md#rec-2-1-1) | Remove telnet-server | Scored |   Level 1 |
| [2.1.2](chapters/02-os-services.md#rec-2-1-2) | Remove telnet Clients | Scored |   Level 1 |
| [2.1.3](chapters/02-os-services.md#rec-2-1-3) | Remove rsh-server | Scored |   Level 1 |
| [2.1.4](chapters/02-os-services.md#rec-2-1-4) | Remove rsh | Scored |   Level 1 |
| [2.1.5](chapters/02-os-services.md#rec-2-1-5) | Remove NIS Client | Scored |   Level 1 |
| [2.1.6](chapters/02-os-services.md#rec-2-1-6) | Remove NIS Server | Scored |   Level 1 |
| [2.1.7](chapters/02-os-services.md#rec-2-1-7) | Remove tftp | Scored |   Level 1 |
| [2.1.8](chapters/02-os-services.md#rec-2-1-8) | Remove tftp-server | Scored |   Level 1 |
| [2.1.9](chapters/02-os-services.md#rec-2-1-9) | Remove talk | Scored |   Level 1 |
| [2.1.10](chapters/02-os-services.md#rec-2-1-10) | Remove talk-server | Scored |   Level 1 |
| [2.1.11](chapters/02-os-services.md#rec-2-1-11) | Remove xinetd | Scored |   Level 2 |
| [2.1.12](chapters/02-os-services.md#rec-2-1-12) | Disable chargen-dgram | Scored |   Level 1 |
| [2.1.13](chapters/02-os-services.md#rec-2-1-13) | Disable chargen-stream | Scored |   Level 1 |
| [2.1.14](chapters/02-os-services.md#rec-2-1-14) | Disable daytime-dgram | Scored |   Level 1 |
| [2.1.15](chapters/02-os-services.md#rec-2-1-15) | Disable daytime-stream | Scored |   Level 1 |
| [2.1.16](chapters/02-os-services.md#rec-2-1-16) | Disable echo-dgram | Scored |   Level 1 |
| [2.1.17](chapters/02-os-services.md#rec-2-1-17) | Disable echo-stream | Scored |   Level 1 |
| [2.1.18](chapters/02-os-services.md#rec-2-1-18) | Disable tcpmux-server | Scored |   Level 1 |
| [3.1](chapters/03-special-purpose-services.md#rec-3-1) | Set Daemon umask | Scored |   Level 1 |
| [3.2](chapters/03-special-purpose-services.md#rec-3-2) | Remove the X Window System | Scored |   Level 1 |
| [3.3](chapters/03-special-purpose-services.md#rec-3-3) | Disable Avahi Server | Scored |   Level 1 |
| [3.4](chapters/03-special-purpose-services.md#rec-3-4) | Disable Print Server - CUPS | Not Scored |   Level 1 |
| [3.5](chapters/03-special-purpose-services.md#rec-3-5) | Remove DHCP Server | Scored |   Level 1 |
| [3.6](chapters/03-special-purpose-services.md#rec-3-6) | Configure Network Time Protocol (NTP) | Scored |   Level 1 |
| [3.7](chapters/03-special-purpose-services.md#rec-3-7) | Remove LDAP | Not Scored |   Level 1 |
| [3.8](chapters/03-special-purpose-services.md#rec-3-8) | Disable NFS and RPC | Not Scored |   Level 1 |
| [3.9](chapters/03-special-purpose-services.md#rec-3-9) | Remove DNS Server | Not Scored |   Level 1 |
| [3.10](chapters/03-special-purpose-services.md#rec-3-10) | Remove FTP Server | Not Scored |   Level 1 |
| [3.11](chapters/03-special-purpose-services.md#rec-3-11) | Remove HTTP Server | Not Scored |   Level 1 |
| [3.12](chapters/03-special-purpose-services.md#rec-3-12) | Remove Dovecot (IMAP and POP3 services) | Not Scored |   Level 1 |
| [3.13](chapters/03-special-purpose-services.md#rec-3-13) | Remove Samba | Not Scored |   Level 1 |
| [3.14](chapters/03-special-purpose-services.md#rec-3-14) | Remove HTTP Proxy Server | Not Scored |   Level 1 |
| [3.15](chapters/03-special-purpose-services.md#rec-3-15) | Remove SNMP Server | Not Scored |   Level 1 |
| [3.16](chapters/03-special-purpose-services.md#rec-3-16) | Configure Mail Transfer Agent for Local-Only Mode | Scored |   Level 1 |
| [4.1.1](chapters/04-network-configuration-and-firewalls.md#rec-4-1-1) | Disable IP Forwarding | Scored |   Level 1 |
| [4.1.2](chapters/04-network-configuration-and-firewalls.md#rec-4-1-2) | Disable Send Packet Redirects | Scored |   Level 1 |
| [4.2.1](chapters/04-network-configuration-and-firewalls.md#rec-4-2-1) | Disable Source Routed Packet Acceptance | Scored |   Level 1 |
| [4.2.2](chapters/04-network-configuration-and-firewalls.md#rec-4-2-2) | Disable ICMP Redirect Acceptance | Scored |   Level 1 |
| [4.2.3](chapters/04-network-configuration-and-firewalls.md#rec-4-2-3) | Disable Secure ICMP Redirect Acceptance | Scored |   Level 2 |
| [4.2.4](chapters/04-network-configuration-and-firewalls.md#rec-4-2-4) | Log Suspicious Packets | Scored |   Level 1 |
| [4.2.5](chapters/04-network-configuration-and-firewalls.md#rec-4-2-5) | Enable Ignore Broadcast Requests | Scored |   Level 1 |
| [4.2.6](chapters/04-network-configuration-and-firewalls.md#rec-4-2-6) | Enable Bad Error Message Protection | Scored |   Level 1 |
| [4.2.7](chapters/04-network-configuration-and-firewalls.md#rec-4-2-7) | Enable RFC-recommended Source Route Validation | Scored |   Level 2 |
| [4.2.8](chapters/04-network-configuration-and-firewalls.md#rec-4-2-8) | Enable TCP SYN Cookies | Scored |   Level 1 |
| [4.3.1.1](chapters/04-network-configuration-and-firewalls.md#rec-4-3-1-1) | Disable IPv6 Router Advertisements | Not Scored |   Level 1 |
| [4.3.1.2](chapters/04-network-configuration-and-firewalls.md#rec-4-3-1-2) | Disable IPv6 Redirect Acceptance | Not Scored |   Level 1 |
| [4.3.2](chapters/04-network-configuration-and-firewalls.md#rec-4-3-2) | Disable IPv6 | Not Scored |   Level 1 |
| [4.4.1](chapters/04-network-configuration-and-firewalls.md#rec-4-4-1) | Install TCP Wrappers | Not Scored |   Level 1 |
| [4.4.2](chapters/04-network-configuration-and-firewalls.md#rec-4-4-2) | Create /etc/hosts.allow | Not Scored |   Level 1 |
| [4.4.3](chapters/04-network-configuration-and-firewalls.md#rec-4-4-3) | Verify Permissions on /etc/hosts.allow | Scored |   Level 1 |
| [4.4.4](chapters/04-network-configuration-and-firewalls.md#rec-4-4-4) | Create /etc/hosts.deny | Not Scored |   Level 1 |
| [4.4.5](chapters/04-network-configuration-and-firewalls.md#rec-4-4-5) | Verify Permissions on /etc/hosts.deny | Scored |   Level 1 |
| [4.5.1](chapters/04-network-configuration-and-firewalls.md#rec-4-5-1) | Disable DCCP | Not Scored |   Level 1 |
| [4.5.2](chapters/04-network-configuration-and-firewalls.md#rec-4-5-2) | Disable SCTP | Not Scored |   Level 1 |
| [4.5.3](chapters/04-network-configuration-and-firewalls.md#rec-4-5-3) | Disable RDS | Not Scored |   Level 1 |
| [4.5.4](chapters/04-network-configuration-and-firewalls.md#rec-4-5-4) | Disable TIPC | Not Scored |   Level 1 |
| [4.6](chapters/04-network-configuration-and-firewalls.md#rec-4-6) | Enable iptables | Scored |   Level 1 |
| [5.1.1](chapters/05-logging-and-auditing.md#rec-5-1-1) | Install the rsyslog package | Scored |   Level 1 |
| [5.1.2](chapters/05-logging-and-auditing.md#rec-5-1-2) | Activate the rsyslog Service | Scored |   Level 1 |
| [5.1.3](chapters/05-logging-and-auditing.md#rec-5-1-3) | Configure /etc/rsyslog.conf | Not Scored |   Level 1 |
| [5.1.4](chapters/05-logging-and-auditing.md#rec-5-1-4) | Create and Set Permissions on rsyslog Log Files | Scored |   Level 1 |
| [5.1.5](chapters/05-logging-and-auditing.md#rec-5-1-5) | Configure rsyslog to Send Logs to a Remote Log Host | Scored |   Level 1 |
| [5.1.6](chapters/05-logging-and-auditing.md#rec-5-1-6) | Accept Remote rsyslog Messages Only on Designated Log Hosts | Not Scored |   Level 1 |
| [5.2.1.1](chapters/05-logging-and-auditing.md#rec-5-2-1-1) | Configure Audit Log Storage Size | Not Scored |   Level 2 |
| [5.2.1.2](chapters/05-logging-and-auditing.md#rec-5-2-1-2) | Disable System on Audit Log Full | Not Scored |   Level 2 |
| [5.2.1.3](chapters/05-logging-and-auditing.md#rec-5-2-1-3) | Keep All Auditing Information | Scored |   Level 2 |
| [5.2.2](chapters/05-logging-and-auditing.md#rec-5-2-2) | Enable auditd Service | Scored |   Level 2 |
| [5.2.3](chapters/05-logging-and-auditing.md#rec-5-2-3) | Enable Auditing for Processes That Start Prior to auditd | Scored |   Level 2 |
| [5.2.4](chapters/05-logging-and-auditing.md#rec-5-2-4) | Record Events That Modify Date and Time Information | Scored |   Level 2 |
| [5.2.5](chapters/05-logging-and-auditing.md#rec-5-2-5) | Record Events That Modify User/Group Information | Scored |   Level 2 |
| [5.2.6](chapters/05-logging-and-auditing.md#rec-5-2-6) | Record Events That Modify the System's Network Environment | Scored |   Level 2 |
| [5.2.7](chapters/05-logging-and-auditing.md#rec-5-2-7) | Record Events That Modify the System's Mandatory Access Controls | Scored |   Level 2 |
| [5.2.8](chapters/05-logging-and-auditing.md#rec-5-2-8) | Collect Login and Logout Events | Scored |   Level 2 |
| [5.2.9](chapters/05-logging-and-auditing.md#rec-5-2-9) | Collect Session Initiation Information | Scored |   Level 2 |
| [5.2.10](chapters/05-logging-and-auditing.md#rec-5-2-10) | Collect Discretionary Access Control Permission Modification Events | Scored |   Level 2 |
| [5.2.11](chapters/05-logging-and-auditing.md#rec-5-2-11) | Collect Unsuccessful Unauthorized Access Attempts to Files | Scored |   Level 2 |
| [5.2.12](chapters/05-logging-and-auditing.md#rec-5-2-12) | Collect Use of Privileged Commands | Scored |   Level 2 |
| [5.2.13](chapters/05-logging-and-auditing.md#rec-5-2-13) | Collect Successful File System Mounts | Scored |   Level 2 |
| [5.2.14](chapters/05-logging-and-auditing.md#rec-5-2-14) | Collect File Deletion Events by User | Scored |   Level 2 |
| [5.2.15](chapters/05-logging-and-auditing.md#rec-5-2-15) | Collect Changes to System Administration Scope (sudoers) | Scored |   Level 2 |
| [5.2.16](chapters/05-logging-and-auditing.md#rec-5-2-16) | Collect System Administrator Actions (sudolog) | Scored |   Level 2 |
| [5.2.17](chapters/05-logging-and-auditing.md#rec-5-2-17) | Collect Kernel Module Loading and Unloading | Scored |   Level 2 |
| [5.2.18](chapters/05-logging-and-auditing.md#rec-5-2-18) | Make the Audit Configuration Immutable | Scored |   Level 2 |
| [5.3](chapters/05-logging-and-auditing.md#rec-5-3) | Configure logrotate | Not Scored |   Level 1 |
| [6.1.1](chapters/06-system-access-authentication-and-authorization.md#rec-6-1-1) | Enable anacron Daemon | Scored |   Level 1 |
| [6.1.2](chapters/06-system-access-authentication-and-authorization.md#rec-6-1-2) | Enable crond Daemon | Scored |   Level 1 |
| [6.1.3](chapters/06-system-access-authentication-and-authorization.md#rec-6-1-3) | Set User/Group Owner and Permission on /etc/anacrontab | Scored |   Level 1 |
| [6.1.4](chapters/06-system-access-authentication-and-authorization.md#rec-6-1-4) | Set User/Group Owner and Permission on /etc/crontab | Scored |   Level 1 |
| [6.1.5](chapters/06-system-access-authentication-and-authorization.md#rec-6-1-5) | Set User/Group Owner and Permission on /etc/cron.hourly | Scored |   Level 1 |
| [6.1.6](chapters/06-system-access-authentication-and-authorization.md#rec-6-1-6) | Set User/Group Owner and Permission on /etc/cron.daily | Scored |   Level 1 |
| [6.1.7](chapters/06-system-access-authentication-and-authorization.md#rec-6-1-7) | Set User/Group Owner and Permission on /etc/cron.weekly | Scored |   Level 1 |
| [6.1.8](chapters/06-system-access-authentication-and-authorization.md#rec-6-1-8) | Set User/Group Owner and Permission on /etc/cron.monthly | Scored |   Level 1 |
| [6.1.9](chapters/06-system-access-authentication-and-authorization.md#rec-6-1-9) | Set User/Group Owner and Permission on /etc/cron.d | Scored |   Level 1 |
| [6.1.10](chapters/06-system-access-authentication-and-authorization.md#rec-6-1-10) | Restrict at Daemon | Scored |   Level 1 |
| [6.1.11](chapters/06-system-access-authentication-and-authorization.md#rec-6-1-11) | Restrict at/cron to Authorized Users | Scored |   Level 1 |
| [6.2.1](chapters/06-system-access-authentication-and-authorization.md#rec-6-2-1) | Set SSH Protocol to 2 | Scored |   Level 1 |
| [6.2.2](chapters/06-system-access-authentication-and-authorization.md#rec-6-2-2) | Set LogLevel to INFO | Scored |   Level 1 |
| [6.2.3](chapters/06-system-access-authentication-and-authorization.md#rec-6-2-3) | Set Permissions on /etc/ssh/sshd_config | Scored |   Level 1 |
| [6.2.4](chapters/06-system-access-authentication-and-authorization.md#rec-6-2-4) | Disable SSH X11 Forwarding | Scored |   Level 1 |
| [6.2.5](chapters/06-system-access-authentication-and-authorization.md#rec-6-2-5) | Set SSH MaxAuthTries to 4 or Less | Scored |   Level 1 |
| [6.2.6](chapters/06-system-access-authentication-and-authorization.md#rec-6-2-6) | Set SSH IgnoreRhosts to Yes | Scored |   Level 1 |
| [6.2.7](chapters/06-system-access-authentication-and-authorization.md#rec-6-2-7) | Set SSH HostbasedAuthentication to No | Scored |   Level 1 |
| [6.2.8](chapters/06-system-access-authentication-and-authorization.md#rec-6-2-8) | Disable SSH Root Login | Scored |   Level 1 |
| [6.2.9](chapters/06-system-access-authentication-and-authorization.md#rec-6-2-9) | Set SSH PermitEmptyPasswords to No | Scored |   Level 1 |
| [6.2.10](chapters/06-system-access-authentication-and-authorization.md#rec-6-2-10) | Do Not Allow Users to Set Environment Options | Scored |   Level 1 |
| [6.2.11](chapters/06-system-access-authentication-and-authorization.md#rec-6-2-11) | Use Only Approved Cipher in Counter Mode | Scored |   Level 1 |
| [6.2.12](chapters/06-system-access-authentication-and-authorization.md#rec-6-2-12) | Set Idle Timeout Interval for User Login | Scored |   Level 1 |
| [6.2.13](chapters/06-system-access-authentication-and-authorization.md#rec-6-2-13) | Limit Access via SSH | Scored |   Level 1 |
| [6.2.14](chapters/06-system-access-authentication-and-authorization.md#rec-6-2-14) | Set SSH Banner | Scored |   Level 1 |
| [6.3.1](chapters/06-system-access-authentication-and-authorization.md#rec-6-3-1) | Upgrade Password Hashing Algorithm to SHA-512 | Scored |   Level 1 |
| [6.3.2](chapters/06-system-access-authentication-and-authorization.md#rec-6-3-2) | Set Password Creation Requirement Parameters Using pam_cracklib | Scored |   Level 1 |
| [6.3.3](chapters/06-system-access-authentication-and-authorization.md#rec-6-3-3) | Set Lockout for Failed Password Attempts | Not Scored |   Level 1 |
| [6.3.4](chapters/06-system-access-authentication-and-authorization.md#rec-6-3-4) | Limit Password Reuse | Scored |   Level 1 |
| [6.4](chapters/06-system-access-authentication-and-authorization.md#rec-6-4) | Restrict root Login to System Console | Not Scored |   Level 1 |
| [6.5](chapters/06-system-access-authentication-and-authorization.md#rec-6-5) | Restrict Access to the su Command | Scored |   Level 1 |
| [7.1.1](chapters/07-user-accounts-and-environment.md#rec-7-1-1) | Set Password Expiration Days | Scored |   Level 1 |
| [7.1.2](chapters/07-user-accounts-and-environment.md#rec-7-1-2) | Set Password Change Minimum Number of Days | Scored |   Level 1 |
| [7.1.3](chapters/07-user-accounts-and-environment.md#rec-7-1-3) | Set Password Expiring Warning Days | Scored |   Level 1 |
| [7.2](chapters/07-user-accounts-and-environment.md#rec-7-2) | Disable System Accounts | Scored |   Level 1 |
| [7.3](chapters/07-user-accounts-and-environment.md#rec-7-3) | Set Default Group for root Account | Scored |   Level 1 |
| [7.4](chapters/07-user-accounts-and-environment.md#rec-7-4) | Set Default umask for Users | Scored |   Level 1 |
| [7.5](chapters/07-user-accounts-and-environment.md#rec-7-5) | Lock Inactive User Accounts | Scored |   Level 1 |
| [8.1](chapters/08-warning-banners.md#rec-8-1) | Set Warning Banner for Standard Login Services | Scored |   Level 1 |
| [8.2](chapters/08-warning-banners.md#rec-8-2) | Remove OS Information from Login Warning Banners | Scored |   Level 1 |
| [8.3](chapters/08-warning-banners.md#rec-8-3) | Set GNOME Warning Banner | Not Scored |   Level 1 |
| [9.1.1](chapters/09-system-maintenance.md#rec-9-1-1) | Verify System File Permissions | Not Scored |   Level 2 |
| [9.1.2](chapters/09-system-maintenance.md#rec-9-1-2) | Verify Permissions on /etc/passwd | Scored |   Level 1 |
| [9.1.3](chapters/09-system-maintenance.md#rec-9-1-3) | Verify Permissions on /etc/shadow | Scored |   Level 1 |
| [9.1.4](chapters/09-system-maintenance.md#rec-9-1-4) | Verify Permissions on /etc/gshadow | Scored |   Level 1 |
| [9.1.5](chapters/09-system-maintenance.md#rec-9-1-5) | Verify Permissions on /etc/group | Scored |   Level 1 |
| [9.1.6](chapters/09-system-maintenance.md#rec-9-1-6) | Verify User/Group Ownership on /etc/passwd | Scored |   Level 1 |
| [9.1.7](chapters/09-system-maintenance.md#rec-9-1-7) | Verify User/Group Ownership on /etc/shadow | Scored |   Level 1 |
| [9.1.8](chapters/09-system-maintenance.md#rec-9-1-8) | Verify User/Group Ownership on /etc/gshadow | Scored |   Level 1 |
| [9.1.9](chapters/09-system-maintenance.md#rec-9-1-9) | Verify User/Group Ownership on /etc/group | Scored |   Level 1 |
| [9.1.10](chapters/09-system-maintenance.md#rec-9-1-10) | Find World Writable Files | Not Scored |   Level 1 |
| [9.1.11](chapters/09-system-maintenance.md#rec-9-1-11) | Find Un-owned Files and Directories | Scored |   Level 1 |
| [9.1.12](chapters/09-system-maintenance.md#rec-9-1-12) | Find Un-grouped Files and Directories | Scored |   Level 1 |
| [9.1.13](chapters/09-system-maintenance.md#rec-9-1-13) | Find SUID System Executables | Not Scored |   Level 1 |
| [9.1.14](chapters/09-system-maintenance.md#rec-9-1-14) | Find SGID System Executables | Not Scored |   Level 1 |
| [9.2.1](chapters/09-system-maintenance.md#rec-9-2-1) | Ensure Password Fields are Not Empty | Scored |   Level 1 |
| [9.2.2](chapters/09-system-maintenance.md#rec-9-2-2) | Verify No Legacy "+" Entries Exist in /etc/passwd File | Scored |   Level 1 |
| [9.2.3](chapters/09-system-maintenance.md#rec-9-2-3) | Verify No Legacy "+" Entries Exist in /etc/shadow File | Scored |   Level 1 |
| [9.2.4](chapters/09-system-maintenance.md#rec-9-2-4) | Verify No Legacy "+" Entries Exist in /etc/group File | Scored |   Level 1 |
| [9.2.5](chapters/09-system-maintenance.md#rec-9-2-5) | Verify No UID 0 Accounts Exist Other Than root | Scored |   Level 1 |
| [9.2.6](chapters/09-system-maintenance.md#rec-9-2-6) | Ensure root PATH Integrity | Scored |   Level 1 |
| [9.2.7](chapters/09-system-maintenance.md#rec-9-2-7) | Check Permissions on User Home Directories | Scored |   Level 1 |
| [9.2.8](chapters/09-system-maintenance.md#rec-9-2-8) | Check User Dot File Permissions | Scored |   Level 1 |
| [9.2.9](chapters/09-system-maintenance.md#rec-9-2-9) | Check Permissions on User .netrc Files | Scored |   Level 1 |
| [9.2.10](chapters/09-system-maintenance.md#rec-9-2-10) | Check for Presence of User .rhosts Files | Scored |   Level 1 |
| [9.2.11](chapters/09-system-maintenance.md#rec-9-2-11) | Check Groups in /etc/passwd | Scored |   Level 1 |
| [9.2.12](chapters/09-system-maintenance.md#rec-9-2-12) | Check That Users Are Assigned Valid Home Directories | Scored |   Level 1 |
| [9.2.13](chapters/09-system-maintenance.md#rec-9-2-13) | Check User Home Directory Ownership | Scored |   Level 1 |
| [9.2.14](chapters/09-system-maintenance.md#rec-9-2-14) | Check for Duplicate UIDs | Scored |   Level 1 |
| [9.2.15](chapters/09-system-maintenance.md#rec-9-2-15) | Check for Duplicate GIDs | Scored |   Level 1 |
| [9.2.16](chapters/09-system-maintenance.md#rec-9-2-16) | Check That Reserved UIDs Are Assigned to System Accounts | Scored |   Level 1 |
| [9.2.17](chapters/09-system-maintenance.md#rec-9-2-17) | Check for Duplicate User Names | Scored |   Level 1 |
| [9.2.18](chapters/09-system-maintenance.md#rec-9-2-18) | Check for Duplicate Group Names | Scored |   Level 1 |
| [9.2.19](chapters/09-system-maintenance.md#rec-9-2-19) | Check for Presence of User .netrc Files | Scored |   Level 1 |
| [9.2.20](chapters/09-system-maintenance.md#rec-9-2-20) | Check for Presence of User .forward Files | Scored |   Level 1 |
