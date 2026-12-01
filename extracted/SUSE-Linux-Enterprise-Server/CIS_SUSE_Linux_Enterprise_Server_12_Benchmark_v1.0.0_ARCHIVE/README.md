# CIS SUSE Linux Enterprise Server 12 v1.0.0

Source PDF: `CIS_SUSE_Linux_Enterprise_Server_12_Benchmark_v1.0.0_ARCHIVE.pdf` · released 07-06-2015

| | |
|---|---|
| Recommendations | 193 |
| Assessment status | not stated in this PDF |
| Level 1 / Level 2 | 153 / 40 |
| Word coverage | 29,208 / 29,208 words of the PDF |
| Validation | **PASS_WITH_WARNINGS** (0 errors, 1 warnings; see `validation.json`) |
| CIS code that does not run as printed | 0 blocks, corrected copy added next to each |
| Misprinted headings repaired | 0 recommendations |
| In the Summary Table, missing from the PDF body | none |

Machine-readable: `benchmark.json` (all fields, code blocks with roles) · `index.csv`

## Chapters

- [1 Patching and Software Updates](chapters/01-patching-and-software-updates.md)
- [2 Filesystem Configuration](chapters/02-filesystem-configuration.md)
- [3 Secure Boot Settings](chapters/03-secure-boot-settings.md)
- [4 Additional Process Hardening](chapters/04-additional-process-hardening.md)
- [5 OS Services](chapters/05-os-services.md)
- [6 Special Purpose Services](chapters/06-special-purpose-services.md)
- [7 Network Configuration and Firewalls](chapters/07-network-configuration-and-firewalls.md)
- [8 Logging and Auditing](chapters/08-logging-and-auditing.md)
- [9 System Access, Authentication and Authorization](chapters/09-system-access-authentication-and-authorization.md)
- [10 User Accounts and Environment](chapters/10-user-accounts-and-environment.md)
- [11 Warning Banners](chapters/11-warning-banners.md)
- [12 Verify System File Permissions](chapters/12-verify-system-file-permissions.md)
- [13 Review User and Group Settings](chapters/13-review-user-and-group-settings.md)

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
| [1.1](chapters/01-patching-and-software-updates.md#rec-1-1) | Install Updates, Patches and Additional Security Software | Not Scored |   Level 1 |
| [2.1](chapters/02-filesystem-configuration.md#rec-2-1) | Create Separate Partition for /tmp | Scored |   Level 2 |
| [2.2](chapters/02-filesystem-configuration.md#rec-2-2) | Set nodev option for /tmp Partition | Scored |   Level 2 |
| [2.3](chapters/02-filesystem-configuration.md#rec-2-3) | Set nosuid option for /tmp Partition | Scored |   Level 2 |
| [2.4](chapters/02-filesystem-configuration.md#rec-2-4) | Set noexec option for /tmp Partition | Scored |   Level 2 |
| [2.5](chapters/02-filesystem-configuration.md#rec-2-5) | Create Separate Partition for /var | Scored |   Level 2 |
| [2.6](chapters/02-filesystem-configuration.md#rec-2-6) | Bind Mount the /var/tmp directory to /tmp | Scored |   Level 1 |
| [2.7](chapters/02-filesystem-configuration.md#rec-2-7) | Create Separate Partition for /var/log | Scored |   Level 2 |
| [2.8](chapters/02-filesystem-configuration.md#rec-2-8) | Create Separate Partition for /var/log/audit | Scored |   Level 2 |
| [2.9](chapters/02-filesystem-configuration.md#rec-2-9) | Create Separate Partition for /home | Scored |   Level 2 |
| [2.10](chapters/02-filesystem-configuration.md#rec-2-10) | Add nodev Option to /home | Scored |   Level 2 |
| [2.11](chapters/02-filesystem-configuration.md#rec-2-11) | Add nodev Option to Removable Media Partitions | Not Scored |   Level 1 |
| [2.12](chapters/02-filesystem-configuration.md#rec-2-12) | Add noexec Option to Removable Media Partitions | Not Scored |   Level 1 |
| [2.13](chapters/02-filesystem-configuration.md#rec-2-13) | Add nosuid Option to Removable Media Partitions | Not Scored |   Level 1 |
| [2.14](chapters/02-filesystem-configuration.md#rec-2-14) | Add nodev Option to /dev/shm Partition | Scored |   Level 1 |
| [2.15](chapters/02-filesystem-configuration.md#rec-2-15) | Add nosuid Option to /dev/shm Partition | Scored |   Level 1 |
| [2.16](chapters/02-filesystem-configuration.md#rec-2-16) | Add noexec Option to /dev/shm Partition | Scored |   Level 1 |
| [2.17](chapters/02-filesystem-configuration.md#rec-2-17) | Set Sticky Bit on All World-Writable Directories | Scored |   Level 1 |
| [2.18](chapters/02-filesystem-configuration.md#rec-2-18) | Disable Mounting of cramfs Filesystems | Not Scored |   Level 2 |
| [2.19](chapters/02-filesystem-configuration.md#rec-2-19) | Disable Mounting of freevxfs Filesystems | Not Scored |   Level 2 |
| [2.20](chapters/02-filesystem-configuration.md#rec-2-20) | Disable Mounting of jffs2 Filesystems | Not Scored |   Level 2 |
| [2.21](chapters/02-filesystem-configuration.md#rec-2-21) | Disable Mounting of hfs Filesystems | Not Scored |   Level 2 |
| [2.22](chapters/02-filesystem-configuration.md#rec-2-22) | Disable Mounting of hfsplus Filesystems | Not Scored |   Level 2 |
| [2.23](chapters/02-filesystem-configuration.md#rec-2-23) | Disable Mounting of squashfs Filesystems | Not Scored |   Level 2 |
| [2.24](chapters/02-filesystem-configuration.md#rec-2-24) | Disable Mounting of udf Filesystems | Not Scored |   Level 2 |
| [2.25](chapters/02-filesystem-configuration.md#rec-2-25) | Disable Automounting | Scored |   Level 1 |
| [3.1](chapters/03-secure-boot-settings.md#rec-3-1) | Set User/Group Owner on bootloader config | Scored |   Level 1 |
| [3.2](chapters/03-secure-boot-settings.md#rec-3-2) | Set Permissions on bootloader config | Scored |   Level 1 |
| [3.3](chapters/03-secure-boot-settings.md#rec-3-3) | Set Boot Loader Password | Scored |   Level 1 |
| [4.1](chapters/04-additional-process-hardening.md#rec-4-1) | Restrict Core Dumps | Scored |   Level 1 |
| [4.2](chapters/04-additional-process-hardening.md#rec-4-2) | Enable XD/NX Support on 32-bit x86 Systems | Not Scored |   Level 1 |
| [4.3](chapters/04-additional-process-hardening.md#rec-4-3) | Enable Randomized Virtual Memory Region Placement | Scored |   Level 1 |
| [4.4](chapters/04-additional-process-hardening.md#rec-4-4) | Disable Prelink | Scored |   Level 1 |
| [4.5](chapters/04-additional-process-hardening.md#rec-4-5) | Activate AppArmor | Scored |   Level 2 |
| [5.1.1](chapters/05-os-services.md#rec-5-1-1) | Ensure NIS Server is not enabled | Scored |   Level 1 |
| [5.1.2](chapters/05-os-services.md#rec-5-1-2) | Ensure NIS Client is not installed | Scored |   Level 1 |
| [5.1.3](chapters/05-os-services.md#rec-5-1-3) | Ensure rsh server is not enabled | Scored |   Level 1 |
| [5.1.4](chapters/05-os-services.md#rec-5-1-4) | Ensure rsh client is not installed | Scored |   Level 1 |
| [5.1.5](chapters/05-os-services.md#rec-5-1-5) | Ensure talk server is not enabled | Scored |   Level 1 |
| [5.1.6](chapters/05-os-services.md#rec-5-1-6) | Ensure talk client is not installed | Scored |   Level 1 |
| [5.1.7](chapters/05-os-services.md#rec-5-1-7) | Ensure telnet server is not enabled | Scored |   Level 1 |
| [5.1.8](chapters/05-os-services.md#rec-5-1-8) | Ensure tftp-server is not enabled | Scored |   Level 1 |
| [5.1.9](chapters/05-os-services.md#rec-5-1-9) | Ensure xinetd is not enabled | Scored |   Level 1 |
| [5.2](chapters/05-os-services.md#rec-5-2) | Ensure chargen-udp is not enabled | Scored |   Level 1 |
| [5.3](chapters/05-os-services.md#rec-5-3) | Ensure chargen is not enabled | Scored |   Level 1 |
| [5.4](chapters/05-os-services.md#rec-5-4) | Ensure daytime-udp is not enabled | Scored |   Level 1 |
| [5.5](chapters/05-os-services.md#rec-5-5) | Ensure daytime is not enabled | Scored |   Level 1 |
| [5.6](chapters/05-os-services.md#rec-5-6) | Ensure echo-udp is not enabled | Scored |   Level 1 |
| [5.7](chapters/05-os-services.md#rec-5-7) | Ensure echo is not enabled | Scored |   Level 1 |
| [5.8](chapters/05-os-services.md#rec-5-8) | Ensure discard-udp is not enabled | Scored |   Level 1 |
| [5.9](chapters/05-os-services.md#rec-5-9) | Ensure discard is not enabled | Scored |   Level 1 |
| [5.10](chapters/05-os-services.md#rec-5-10) | Ensure time-udp is not enabled | Scored |   Level 1 |
| [5.11](chapters/05-os-services.md#rec-5-11) | Ensure time is not enabled | Scored |   Level 1 |
| [6.1](chapters/06-special-purpose-services.md#rec-6-1) | Ensure X Windows is not installed | Scored |   Level 1 |
| [6.2](chapters/06-special-purpose-services.md#rec-6-2) | Ensure Avahi Server is not enabled | Scored |   Level 1 |
| [6.3](chapters/06-special-purpose-services.md#rec-6-3) | Ensure print server is not enabled | Not Scored |   Level 1 |
| [6.4](chapters/06-special-purpose-services.md#rec-6-4) | Ensure DHCP Server is not enabled | Scored |   Level 1 |
| [6.5](chapters/06-special-purpose-services.md#rec-6-5) | Configure Network Time Protocol (NTP) | Scored |   Level 1 |
| [6.6](chapters/06-special-purpose-services.md#rec-6-6) | Ensure LDAP is not enabled | Not Scored |   Level 1 |
| [6.7](chapters/06-special-purpose-services.md#rec-6-7) | Ensure NFS and RPC are not enabled | Not Scored |   Level 1 |
| [6.8](chapters/06-special-purpose-services.md#rec-6-8) | Ensure DNS Server is not enabled | Not Scored |   Level 1 |
| [6.9](chapters/06-special-purpose-services.md#rec-6-9) | Ensure FTP Server is not enabled | Not Scored |   Level 1 |
| [6.10](chapters/06-special-purpose-services.md#rec-6-10) | Ensure HTTP Server is not enabled | Not Scored |   Level 1 |
| [6.11](chapters/06-special-purpose-services.md#rec-6-11) | Ensure IMAP and POP server is not enabled | Not Scored |   Level 1 |
| [6.12](chapters/06-special-purpose-services.md#rec-6-12) | Ensure Samba is not enabled | Not Scored |   Level 1 |
| [6.13](chapters/06-special-purpose-services.md#rec-6-13) | Ensure HTTP Proxy Server is not enabled | Not Scored |   Level 1 |
| [6.14](chapters/06-special-purpose-services.md#rec-6-14) | Ensure SNMP Server is not enabled | Not Scored |   Level 1 |
| [6.15](chapters/06-special-purpose-services.md#rec-6-15) | Configure Mail Transfer Agent for Local-Only Mode | Scored |   Level 1 |
| [6.16](chapters/06-special-purpose-services.md#rec-6-16) | Ensure rsync service is not enabled | Scored |   Level 1 |
| [6.17](chapters/06-special-purpose-services.md#rec-6-17) | Ensure Biosdevname is not enabled | Scored |   Level 1 |
| [7.1.1](chapters/07-network-configuration-and-firewalls.md#rec-7-1-1) | Disable IP Forwarding | Scored |   Level 1 |
| [7.1.2](chapters/07-network-configuration-and-firewalls.md#rec-7-1-2) | Disable Send Packet Redirects | Scored |   Level 1 |
| [7.2.1](chapters/07-network-configuration-and-firewalls.md#rec-7-2-1) | Disable Source Routed Packet Acceptance | Scored |   Level 1 |
| [7.2.2](chapters/07-network-configuration-and-firewalls.md#rec-7-2-2) | Disable ICMP Redirect Acceptance | Scored |   Level 1 |
| [7.2.3](chapters/07-network-configuration-and-firewalls.md#rec-7-2-3) | Disable Secure ICMP Redirect Acceptance | Scored |   Level 1 |
| [7.2.4](chapters/07-network-configuration-and-firewalls.md#rec-7-2-4) | Log Suspicious Packets | Scored |   Level 1 |
| [7.2.5](chapters/07-network-configuration-and-firewalls.md#rec-7-2-5) | Enable Ignore Broadcast Requests | Scored |   Level 1 |
| [7.2.6](chapters/07-network-configuration-and-firewalls.md#rec-7-2-6) | Enable Bad Error Message Protection | Scored |   Level 1 |
| [7.2.7](chapters/07-network-configuration-and-firewalls.md#rec-7-2-7) | Enable RFC-recommended Source Route Validation | Scored |   Level 1 |
| [7.2.8](chapters/07-network-configuration-and-firewalls.md#rec-7-2-8) | Enable TCP SYN Cookies | Scored |   Level 1 |
| [7.3.1](chapters/07-network-configuration-and-firewalls.md#rec-7-3-1) | Disable IPv6 Router Advertisements | Not Scored |   Level 1 |
| [7.3.2](chapters/07-network-configuration-and-firewalls.md#rec-7-3-2) | Disable IPv6 Redirect Acceptance | Not Scored |   Level 1 |
| [7.3.3](chapters/07-network-configuration-and-firewalls.md#rec-7-3-3) | Disable IPv6 | Not Scored |   Level 1 |
| [7.4.1](chapters/07-network-configuration-and-firewalls.md#rec-7-4-1) | Install TCP Wrappers | Scored |   Level 1 |
| [7.4.2](chapters/07-network-configuration-and-firewalls.md#rec-7-4-2) | Create /etc/hosts.allow | Not Scored |   Level 1 |
| [7.4.3](chapters/07-network-configuration-and-firewalls.md#rec-7-4-3) | Verify Permissions on /etc/hosts.allow | Scored |   Level 1 |
| [7.4.4](chapters/07-network-configuration-and-firewalls.md#rec-7-4-4) | Create /etc/hosts.deny | Not Scored |   Level 1 |
| [7.4.5](chapters/07-network-configuration-and-firewalls.md#rec-7-4-5) | Verify Permissions on /etc/hosts.deny | Scored |   Level 1 |
| [7.5.1](chapters/07-network-configuration-and-firewalls.md#rec-7-5-1) | Disable DCCP | Not Scored |   Level 1 |
| [7.5.2](chapters/07-network-configuration-and-firewalls.md#rec-7-5-2) | Disable SCTP | Not Scored |   Level 1 |
| [7.5.3](chapters/07-network-configuration-and-firewalls.md#rec-7-5-3) | Disable RDS | Not Scored |   Level 1 |
| [7.5.4](chapters/07-network-configuration-and-firewalls.md#rec-7-5-4) | Disable TIPC | Not Scored |   Level 1 |
| [7.6](chapters/07-network-configuration-and-firewalls.md#rec-7-6) | Deactivate Wireless Interfaces | Not Scored |   Level 1 |
| [7.7](chapters/07-network-configuration-and-firewalls.md#rec-7-7) | SuSEfirewall2 is active | Scored |   Level 1 |
| [7.8](chapters/07-network-configuration-and-firewalls.md#rec-7-8) | Limit access to trusted networks | Not Scored |   Level 1 |
| [8.1.1.1](chapters/08-logging-and-auditing.md#rec-8-1-1-1) | Configure Audit Log Storage Size | Not Scored |   Level 2 |
| [8.1.1.2](chapters/08-logging-and-auditing.md#rec-8-1-1-2) | Disable System on Audit Log Full | Not Scored |   Level 2 |
| [8.1.1.3](chapters/08-logging-and-auditing.md#rec-8-1-1-3) | Keep All Auditing Information | Scored |   Level 2 |
| [8.1.2](chapters/08-logging-and-auditing.md#rec-8-1-2) | Enable auditd Service | Scored |   Level 2 |
| [8.1.3](chapters/08-logging-and-auditing.md#rec-8-1-3) | Enable Auditing for Processes That Start Prior to auditd | Scored |   Level 2 |
| [8.1.4](chapters/08-logging-and-auditing.md#rec-8-1-4) | Record Events That Modify Date and Time Information | Scored |   Level 2 |
| [8.1.5](chapters/08-logging-and-auditing.md#rec-8-1-5) | Record Events That Modify User/Group Information | Scored |   Level 2 |
| [8.1.6](chapters/08-logging-and-auditing.md#rec-8-1-6) | Record Events That Modify the System's Network Environment | Scored |   Level 2 |
| [8.1.7](chapters/08-logging-and-auditing.md#rec-8-1-7) | Record Events That Modify the System's Mandatory Access Controls | Scored |   Level 2 |
| [8.1.8](chapters/08-logging-and-auditing.md#rec-8-1-8) | Collect Login and Logout Events | Scored |   Level 2 |
| [8.1.9](chapters/08-logging-and-auditing.md#rec-8-1-9) | Collect Session Initiation Information | Scored |   Level 2 |
| [8.1.10](chapters/08-logging-and-auditing.md#rec-8-1-10) | Collect Discretionary Access Control Permission Modification Events | Scored |   Level 2 |
| [8.1.11](chapters/08-logging-and-auditing.md#rec-8-1-11) | Collect Unsuccessful Unauthorized Access Attempts to Files | Scored |   Level 2 |
| [8.1.12](chapters/08-logging-and-auditing.md#rec-8-1-12) | Collect Use of Privileged Commands | Scored |   Level 2 |
| [8.1.13](chapters/08-logging-and-auditing.md#rec-8-1-13) | Collect Successful File System Mounts | Scored |   Level 2 |
| [8.1.14](chapters/08-logging-and-auditing.md#rec-8-1-14) | Collect File Deletion Events by User | Scored |   Level 2 |
| [8.1.15](chapters/08-logging-and-auditing.md#rec-8-1-15) | Collect Changes to System Administration Scope (sudoers) | Scored |   Level 2 |
| [8.1.16](chapters/08-logging-and-auditing.md#rec-8-1-16) | Collect System Administrator Actions (sudolog) | Scored |   Level 2 |
| [8.1.17](chapters/08-logging-and-auditing.md#rec-8-1-17) | Collect Kernel Module Loading and Unloading | Scored |   Level 2 |
| [8.1.18](chapters/08-logging-and-auditing.md#rec-8-1-18) | Make the Audit Configuration Immutable | Scored |   Level 2 |
| [8.2.1](chapters/08-logging-and-auditing.md#rec-8-2-1) | Install the rsyslog package | Scored |   Level 1 |
| [8.2.2](chapters/08-logging-and-auditing.md#rec-8-2-2) | Ensure the rsyslog Service is activated | Scored |   Level 1 |
| [8.2.3](chapters/08-logging-and-auditing.md#rec-8-2-3) | Configure /etc/rsyslog.conf | Not Scored |   Level 1 |
| [8.2.4](chapters/08-logging-and-auditing.md#rec-8-2-4) | Create and Set Permissions on rsyslog Log Files | Scored |   Level 1 |
| [8.2.5](chapters/08-logging-and-auditing.md#rec-8-2-5) | Configure rsyslog to Send Logs to a Remote Log Host | Scored |   Level 1 |
| [8.2.6](chapters/08-logging-and-auditing.md#rec-8-2-6) | Accept Remote rsyslog Messages Only on Designated Log Hosts | Not Scored |   Level 1 |
| [8.3.1](chapters/08-logging-and-auditing.md#rec-8-3-1) | Install AIDE | Scored |   Level 2 |
| [8.3.2](chapters/08-logging-and-auditing.md#rec-8-3-2) | Implement Periodic Execution of File Integrity | Scored |   Level 2 |
| [8.4](chapters/08-logging-and-auditing.md#rec-8-4) | Configure logrotate | Not Scored |   Level 1 |
| [9.1.1](chapters/09-system-access-authentication-and-authorization.md#rec-9-1-1) | Enable cron Daemon | Scored |   Level 1 |
| [9.1.2](chapters/09-system-access-authentication-and-authorization.md#rec-9-1-2) | Set User/Group Owner and Permission on /etc/crontab | Scored |   Level 1 |
| [9.1.3](chapters/09-system-access-authentication-and-authorization.md#rec-9-1-3) | Set User/Group Owner and Permission on /etc/cron.hourly | Scored |   Level 1 |
| [9.1.4](chapters/09-system-access-authentication-and-authorization.md#rec-9-1-4) | Set User/Group Owner and Permission on /etc/cron.daily | Scored |   Level 1 |
| [9.1.5](chapters/09-system-access-authentication-and-authorization.md#rec-9-1-5) | Set User/Group Owner and Permission on /etc/cron.weekly | Scored |   Level 1 |
| [9.1.6](chapters/09-system-access-authentication-and-authorization.md#rec-9-1-6) | Set User/Group Owner and Permission on /etc/cron.monthly | Scored |   Level 1 |
| [9.1.7](chapters/09-system-access-authentication-and-authorization.md#rec-9-1-7) | Set User/Group Owner and Permission on /etc/cron.d | Scored |   Level 1 |
| [9.1.8](chapters/09-system-access-authentication-and-authorization.md#rec-9-1-8) | Restrict at/cron to Authorized Users | Scored |   Level 1 |
| [9.2.1](chapters/09-system-access-authentication-and-authorization.md#rec-9-2-1) | Set SSH Protocol to 2 | Scored |   Level 1 |
| [9.2.2](chapters/09-system-access-authentication-and-authorization.md#rec-9-2-2) | Set LogLevel to INFO | Scored |   Level 1 |
| [9.2.3](chapters/09-system-access-authentication-and-authorization.md#rec-9-2-3) | Set Permissions on /etc/ssh/sshd_config | Scored |   Level 1 |
| [9.2.4](chapters/09-system-access-authentication-and-authorization.md#rec-9-2-4) | Disable SSH X11 Forwarding | Scored |   Level 1 |
| [9.2.5](chapters/09-system-access-authentication-and-authorization.md#rec-9-2-5) | Set SSH MaxAuthTries to 4 or Less | Scored |   Level 1 |
| [9.2.6](chapters/09-system-access-authentication-and-authorization.md#rec-9-2-6) | Set SSH IgnoreRhosts to Yes | Scored |   Level 1 |
| [9.2.7](chapters/09-system-access-authentication-and-authorization.md#rec-9-2-7) | Set SSH HostbasedAuthentication to No | Scored |   Level 1 |
| [9.2.8](chapters/09-system-access-authentication-and-authorization.md#rec-9-2-8) | Disable SSH Root Login | Scored |   Level 1 |
| [9.2.9](chapters/09-system-access-authentication-and-authorization.md#rec-9-2-9) | Set SSH PermitEmptyPasswords to No | Scored |   Level 1 |
| [9.2.10](chapters/09-system-access-authentication-and-authorization.md#rec-9-2-10) | Do Not Allow Users to Set Environment Options | Scored |   Level 1 |
| [9.2.11](chapters/09-system-access-authentication-and-authorization.md#rec-9-2-11) | Use Only Approved Cipher in Counter Mode | Scored |   Level 1 |
| [9.2.12](chapters/09-system-access-authentication-and-authorization.md#rec-9-2-12) | Set Idle Timeout Interval for User Login | Scored |   Level 1 |
| [9.2.13](chapters/09-system-access-authentication-and-authorization.md#rec-9-2-13) | Limit Access via SSH | Scored |   Level 1 |
| [9.2.14](chapters/09-system-access-authentication-and-authorization.md#rec-9-2-14) | Set SSH Banner | Scored |   Level 1 |
| [9.3.1](chapters/09-system-access-authentication-and-authorization.md#rec-9-3-1) | Set Password Creation Requirement Parameters Using pam_cracklib | Scored |   Level 1 |
| [9.3.2](chapters/09-system-access-authentication-and-authorization.md#rec-9-3-2) | Set Lockout for Failed Password Attempts | Not Scored |   Level 1 |
| [9.3.3](chapters/09-system-access-authentication-and-authorization.md#rec-9-3-3) | Limit Password Reuse | Scored |   Level 1 |
| [9.4](chapters/09-system-access-authentication-and-authorization.md#rec-9-4) | Restrict root Login to System Console | Not Scored |   Level 1 |
| [9.5](chapters/09-system-access-authentication-and-authorization.md#rec-9-5) | Restrict Access to the su Command | Scored |   Level 1 |
| [10.1.1](chapters/10-user-accounts-and-environment.md#rec-10-1-1) | Set Password Expiration Days | Scored |   Level 1 |
| [10.1.2](chapters/10-user-accounts-and-environment.md#rec-10-1-2) | Set Password Change Minimum Number of Days | Scored |   Level 1 |
| [10.1.3](chapters/10-user-accounts-and-environment.md#rec-10-1-3) | Set Password Expiring Warning Days | Scored |   Level 1 |
| [10.2](chapters/10-user-accounts-and-environment.md#rec-10-2) | Disable System Accounts | Scored |   Level 1 |
| [10.3](chapters/10-user-accounts-and-environment.md#rec-10-3) | Set Default Group for root Account | Scored |   Level 1 |
| [10.4](chapters/10-user-accounts-and-environment.md#rec-10-4) | Set Default umask for Users | Scored |   Level 1 |
| [10.5](chapters/10-user-accounts-and-environment.md#rec-10-5) | Lock Inactive User Accounts | Scored |   Level 1 |
| [11.1](chapters/11-warning-banners.md#rec-11-1) | Set Warning Banner for Standard Login Services | Scored |   Level 1 |
| [11.2](chapters/11-warning-banners.md#rec-11-2) | Remove OS Information from Login Warning Banners | Scored |   Level 1 |
| [11.3](chapters/11-warning-banners.md#rec-11-3) | Set Graphical Warning Banner | Not Scored |   Level 1 |
| [12.1](chapters/12-verify-system-file-permissions.md#rec-12-1) | Verify System File Permissions | Not Scored |   Level 2 |
| [12.2](chapters/12-verify-system-file-permissions.md#rec-12-2) | Verify Permissions on /etc/passwd | Scored |   Level 1 |
| [12.3](chapters/12-verify-system-file-permissions.md#rec-12-3) | Verify Permissions on /etc/shadow | Scored |   Level 1 |
| [12.4](chapters/12-verify-system-file-permissions.md#rec-12-4) | Verify Permissions on /etc/group | Scored |   Level 1 |
| [12.5](chapters/12-verify-system-file-permissions.md#rec-12-5) | Verify User/Group Ownership on /etc/passwd | Scored |   Level 1 |
| [12.6](chapters/12-verify-system-file-permissions.md#rec-12-6) | Verify User/Group Ownership on /etc/shadow | Scored |   Level 1 |
| [12.7](chapters/12-verify-system-file-permissions.md#rec-12-7) | Verify User/Group Ownership on /etc/group | Scored |   Level 1 |
| [12.8](chapters/12-verify-system-file-permissions.md#rec-12-8) | Find World Writable Files | Not Scored |   Level 1 |
| [12.9](chapters/12-verify-system-file-permissions.md#rec-12-9) | Find Un-owned Files and Directories | Scored |   Level 1 |
| [12.10](chapters/12-verify-system-file-permissions.md#rec-12-10) | Find Un-grouped Files and Directories | Scored |   Level 1 |
| [12.11](chapters/12-verify-system-file-permissions.md#rec-12-11) | Find SUID System Executables | Not Scored |   Level 1 |
| [12.12](chapters/12-verify-system-file-permissions.md#rec-12-12) | Find SGID System Executables | Not Scored |   Level 1 |
| [13.1](chapters/13-review-user-and-group-settings.md#rec-13-1) | Ensure Password Fields are Not Empty | Scored |   Level 1 |
| [13.2](chapters/13-review-user-and-group-settings.md#rec-13-2) | Verify No Legacy "+" Entries Exist in /etc/passwd File | Scored |   Level 1 |
| [13.3](chapters/13-review-user-and-group-settings.md#rec-13-3) | Verify No Legacy "+" Entries Exist in /etc/shadow File | Scored |   Level 1 |
| [13.4](chapters/13-review-user-and-group-settings.md#rec-13-4) | Verify No Legacy "+" Entries Exist in /etc/group File | Scored |   Level 1 |
| [13.5](chapters/13-review-user-and-group-settings.md#rec-13-5) | Verify No UID 0 Accounts Exist Other Than root | Scored |   Level 1 |
| [13.6](chapters/13-review-user-and-group-settings.md#rec-13-6) | Ensure root PATH Integrity | Scored |   Level 1 |
| [13.7](chapters/13-review-user-and-group-settings.md#rec-13-7) | Check Permissions on User Home Directories | Scored |   Level 1 |
| [13.8](chapters/13-review-user-and-group-settings.md#rec-13-8) | Check User Dot File Permissions | Scored |   Level 1 |
| [13.9](chapters/13-review-user-and-group-settings.md#rec-13-9) | Check Permissions on User .netrc Files | Scored |   Level 1 |
| [13.10](chapters/13-review-user-and-group-settings.md#rec-13-10) | Check for Presence of User .rhosts Files | Scored |   Level 1 |
| [13.11](chapters/13-review-user-and-group-settings.md#rec-13-11) | Check Groups in /etc/passwd | Scored |   Level 1 |
| [13.12](chapters/13-review-user-and-group-settings.md#rec-13-12) | Check That Users Are Assigned Valid Home Directories | Scored |   Level 1 |
| [13.13](chapters/13-review-user-and-group-settings.md#rec-13-13) | Check User Home Directory Ownership | Scored |   Level 1 |
| [13.14](chapters/13-review-user-and-group-settings.md#rec-13-14) | Check for Duplicate UIDs | Scored |   Level 1 |
| [13.15](chapters/13-review-user-and-group-settings.md#rec-13-15) | Check for Duplicate GIDs | Scored |   Level 1 |
| [13.16](chapters/13-review-user-and-group-settings.md#rec-13-16) | Check for Duplicate User Names | Scored |   Level 1 |
| [13.17](chapters/13-review-user-and-group-settings.md#rec-13-17) | Check for Duplicate Group Names | Scored |   Level 1 |
| [13.18](chapters/13-review-user-and-group-settings.md#rec-13-18) | Check for Presence of User .netrc Files | Scored |   Level 1 |
| [13.19](chapters/13-review-user-and-group-settings.md#rec-13-19) | Check for Presence of User .forward Files | Scored |   Level 1 |
| [13.20](chapters/13-review-user-and-group-settings.md#rec-13-20) | Ensure shadow group is empty | Scored |   Level 1 |
