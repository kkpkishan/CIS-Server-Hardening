# CIS Ubuntu Linux 20.04 LTS STIG Benchmark v2.0.0

Source PDF: `CIS_Ubuntu_Linux_20.04_LTS_STIG_Benchmark_v2.0.0.pdf` · released 08-31-2023

| | |
|---|---|
| Recommendations | 389 |
| Automated / Manual | 351 / 38 |
| Level 1 / Level 2 | 228 / 61 |
| Word coverage | 165,155 / 165,155 words of the PDF |
| Validation | **PASS_WITH_WARNINGS** (0 errors, 1 warnings; see `validation.json`) |
| CIS code that does not run as printed | 1 blocks, corrected copy added next to each |
| Misprinted headings repaired | 0 recommendations |
| In the Summary Table, missing from the PDF body | none |

Machine-readable: `benchmark.json` (all fields, code blocks with roles) · `index.csv`

## Chapters

- [1 Initial Setup](chapters/01-initial-setup.md)
- [2 Services](chapters/02-services.md)
- [3 Network](chapters/03-network.md)
- [4 Access, Authentication and Authorization](chapters/04-access-authentication-and-authorization.md)
- [5 Logging and Auditing](chapters/05-logging-and-auditing.md)
- [6 System Maintenance](chapters/06-system-maintenance.md)

## Profile definitions

The following configuration profiles are defined by this Benchmark:

- **Level 1 - Server** Items in this profile intend to: `o` be practical and prudent; `o` provide a clear security benefit; and `o` not inhibit the utility of the technology beyond acceptable means. This profile is intended for servers.

- **Level 2 - Server** This profile extends the "Level 1 - Server" profile. Items in this profile exhibit one or more of the following characteristics: `o` are intended for environments or use cases where security is paramount. `o` acts as defense in depth measure. `o` may negatively inhibit the utility or performance of the technology. This profile is intended for servers.

- **Level 1 - Workstation** Items in this profile intend to: `o` be practical and prudent; `o` provide a clear security benefit; and `o` not inhibit the utility of the technology beyond acceptable means. This profile is intended for workstations.

- **Level 2 - Workstation** This profile extends the "Level 1 - Workstation" profile. Items in this profile exhibit one or more of the following characteristics: `o` are intended for environments or use cases where security is paramount. `o` acts as defense in depth measure. `o` may negatively inhibit the utility or performance of the technology. This profile is intended for workstations.

- **STIG** Items in this profile exhibit one or more of the following characteristics: `o` are intended for environments or use cases where following STIG based security guidance is paramount. `o` acts as defense in depth measure. `o` may negatively inhibit the utility or performance of the technology. This profile is intended for servers and workstations.

## Recommendations

| ID | Title | Status | Profile |
|---|---|---|---|
| [1.1.1.1](chapters/01-initial-setup.md#rec-1-1-1-1) | Ensure cramfs kernel module is not available | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.1.2](chapters/01-initial-setup.md#rec-1-1-1-2) | Ensure freevxfs kernel module is not available | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.1.3](chapters/01-initial-setup.md#rec-1-1-1-3) | Ensure hfs kernel module is not available | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.1.4](chapters/01-initial-setup.md#rec-1-1-1-4) | Ensure hfsplus kernel module is not available | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.1.5](chapters/01-initial-setup.md#rec-1-1-1-5) | Ensure jffs2 kernel module is not available | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.1.6](chapters/01-initial-setup.md#rec-1-1-1-6) | Ensure overlayfs kernel module is not available | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.1.7](chapters/01-initial-setup.md#rec-1-1-1-7) | Ensure squashfs kernel module is not available | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.1.1.8](chapters/01-initial-setup.md#rec-1-1-1-8) | Ensure udf kernel module is not available | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.1.1.9](chapters/01-initial-setup.md#rec-1-1-1-9) | Ensure usb-storage kernel module is not available | Automated | Level 1 - Server, Level 2 - Workstation, STIG |
| [1.1.1.10](chapters/01-initial-setup.md#rec-1-1-1-10) | Ensure data-at-rest encryption is enabled | Manual | STIG |
| [1.1.1.11](chapters/01-initial-setup.md#rec-1-1-1-11) | Ensure data-at-rest employs cryptographic mechanisms to prevent unauthorized modification | Manual | STIG |
| [1.1.1.12](chapters/01-initial-setup.md#rec-1-1-1-12) | Ensure sticky bit is set on all world-writable directories | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [1.1.2.1.1](chapters/01-initial-setup.md#rec-1-1-2-1-1) | Ensure /tmp is a separate partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.2.1.2](chapters/01-initial-setup.md#rec-1-1-2-1-2) | Ensure nodev option set on /tmp partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.2.1.3](chapters/01-initial-setup.md#rec-1-1-2-1-3) | Ensure nosuid option set on /tmp partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.2.1.4](chapters/01-initial-setup.md#rec-1-1-2-1-4) | Ensure noexec option set on /tmp partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.2.2.1](chapters/01-initial-setup.md#rec-1-1-2-2-1) | Ensure /dev/shm is a separate partition | Automated | Level 1 - Server, Level 1 - Workstation |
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
| [1.2.1](chapters/01-initial-setup.md#rec-1-2-1) | Ensure updates, patches, and additional security software are installed | Manual | Level 1 - Server, Level 1 - Workstation |
| [1.2.2](chapters/01-initial-setup.md#rec-1-2-2) | Ensure package manager repositories are configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [1.2.3](chapters/01-initial-setup.md#rec-1-2-3) | Ensure GPG keys are configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [1.2.4](chapters/01-initial-setup.md#rec-1-2-4) | Ensure apt is configured to prevent installation without verification of a recognized and approved digital signature | Automated | STIG |
| [1.2.5](chapters/01-initial-setup.md#rec-1-2-5) | Ensure the Advance Package Tool removes all software components after updated versions have been installed | Automated | STIG |
| [1.3.1](chapters/01-initial-setup.md#rec-1-3-1) | Ensure bootloader password is set | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.3.2](chapters/01-initial-setup.md#rec-1-3-2) | Ensure permissions on bootloader config are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.3.3](chapters/01-initial-setup.md#rec-1-3-3) | Ensure authentication required for single user mode | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.4.1](chapters/01-initial-setup.md#rec-1-4-1) | Ensure XD/NX support is enabled | Manual | Level 1 - Server, Level 1 - Workstation, STIG |
| [1.4.2](chapters/01-initial-setup.md#rec-1-4-2) | Ensure address space layout randomization (ASLR) is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.4.3](chapters/01-initial-setup.md#rec-1-4-3) | Ensure ptrace_scope is restricted | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.4.4](chapters/01-initial-setup.md#rec-1-4-4) | Ensure prelink is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.4.5](chapters/01-initial-setup.md#rec-1-4-5) | Ensure maxlogins is 10 or less | Automated | STIG |
| [1.4.6](chapters/01-initial-setup.md#rec-1-4-6) | Ensure Automatic Error Reporting is not enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.4.7](chapters/01-initial-setup.md#rec-1-4-7) | Ensure kdump service is not enabled | Automated | STIG |
| [1.4.8](chapters/01-initial-setup.md#rec-1-4-8) | Ensure core dumps are restricted | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.4.9](chapters/01-initial-setup.md#rec-1-4-9) | Ensure the Ctrl-Alt-Delete key sequence is disabled | Automated | STIG |
| [1.4.10](chapters/01-initial-setup.md#rec-1-4-10) | Ensure dmesg_restrict is enabled | Automated | STIG |
| [1.5.1.1](chapters/01-initial-setup.md#rec-1-5-1-1) | Ensure AppArmor is installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.5.1.2](chapters/01-initial-setup.md#rec-1-5-1-2) | Ensure AppArmor is enabled in the bootloader configuration | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.5.1.3](chapters/01-initial-setup.md#rec-1-5-1-3) | Ensure AppArmor is installed, enabled, and active | Automated | STIG |
| [1.5.1.4](chapters/01-initial-setup.md#rec-1-5-1-4) | Ensure all AppArmor Profiles are in enforce or complain mode | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.5.1.5](chapters/01-initial-setup.md#rec-1-5-1-5) | Ensure all AppArmor Profiles are enforcing | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.6.1](chapters/01-initial-setup.md#rec-1-6-1) | Ensure message of the day is configured properly | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.6.2](chapters/01-initial-setup.md#rec-1-6-2) | Ensure local login warning banner is configured properly | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.6.3](chapters/01-initial-setup.md#rec-1-6-3) | Ensure remote login warning banner is configured properly | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.6.4](chapters/01-initial-setup.md#rec-1-6-4) | Ensure permissions on /etc/motd are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.6.5](chapters/01-initial-setup.md#rec-1-6-5) | Ensure permissions on /etc/issue are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.6.6](chapters/01-initial-setup.md#rec-1-6-6) | Ensure permissions on /etc/issue.net are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.7.1](chapters/01-initial-setup.md#rec-1-7-1) | Ensure GNOME Display Manager is removed | Automated | Level 2 - Server |
| [1.7.2](chapters/01-initial-setup.md#rec-1-7-2) | Ensure GDM login banner is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.7.3](chapters/01-initial-setup.md#rec-1-7-3) | Ensure GDM disable-user-list option is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.7.4](chapters/01-initial-setup.md#rec-1-7-4) | Ensure GDM screen locks when the user is idle | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [1.7.5](chapters/01-initial-setup.md#rec-1-7-5) | Ensure GDM screen locks cannot be overridden | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.7.6](chapters/01-initial-setup.md#rec-1-7-6) | Ensure GDM automatic mounting of removable media is disabled | Automated | Level 1 - Server, Level 2 - Workstation |
| [1.7.7](chapters/01-initial-setup.md#rec-1-7-7) | Ensure user's session lock is enabled | Automated | STIG |
| [1.7.8](chapters/01-initial-setup.md#rec-1-7-8) | Ensure GDM disabling automatic mounting of removable media is not overridden | Automated | Level 1 - Server, Level 2 - Workstation |
| [1.7.9](chapters/01-initial-setup.md#rec-1-7-9) | Ensure GDM autorun-never is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.7.10](chapters/01-initial-setup.md#rec-1-7-10) | Ensure GDM autorun-never is not overridden | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.7.11](chapters/01-initial-setup.md#rec-1-7-11) | Ensure XDCMP is not enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.7.12](chapters/01-initial-setup.md#rec-1-7-12) | Ensure Standard Mandatory DoD Notice and Consent Banner displayed via a graphical user logon | Manual | STIG |
| [1.7.13](chapters/01-initial-setup.md#rec-1-7-13) | Ensure the graphical user Ctrl-Alt-Delete key sequence is disabled | Automated | STIG |
| [1.8.1](chapters/01-initial-setup.md#rec-1-8-1) | Ensure vlock is installed | Automated | STIG |
| [1.8.2](chapters/01-initial-setup.md#rec-1-8-2) | Ensure Endpoint Security for Linux Threat Prevention is installed | Automated | STIG |
| [1.9.1](chapters/01-initial-setup.md#rec-1-9-1) | Ensure FIPS mode is enabled | Automated | STIG |
| [2.1.1.1](chapters/02-services.md#rec-2-1-1-1) | Ensure a single time synchronization daemon is in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.2.1](chapters/02-services.md#rec-2-1-2-1) | Ensure chrony is configured with authorized timeserver | Manual | Level 1 - Server, Level 1 - Workstation |
| [2.1.2.2](chapters/02-services.md#rec-2-1-2-2) | Ensure chrony is running as user _chrony | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.2.3](chapters/02-services.md#rec-2-1-2-3) | Ensure chrony is enabled and running | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.3.1](chapters/02-services.md#rec-2-1-3-1) | Ensure systemd-timesyncd configured with authorized timeserver | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.3.2](chapters/02-services.md#rec-2-1-3-2) | Ensure systemd-timesyncd is enabled and running | Manual | Level 1 - Server, Level 1 - Workstation |
| [2.1.4.1](chapters/02-services.md#rec-2-1-4-1) | Ensure ntp access control is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.4.2](chapters/02-services.md#rec-2-1-4-2) | Ensure ntp is configured with authorized timeserver | Manual | Level 1 - Server, Level 1 - Workstation |
| [2.1.4.3](chapters/02-services.md#rec-2-1-4-3) | Ensure ntp is running as user ntp | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.4.4](chapters/02-services.md#rec-2-1-4-4) | Ensure ntp is enabled and running | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.5](chapters/02-services.md#rec-2-1-5) | Ensure system clocks are synchronize to the authoritative time source when the time difference is greater than one second | Automated | STIG |
| [2.1.6](chapters/02-services.md#rec-2-1-6) | Ensure system clocks are synchronized with a time server designated for the appropriate DoD network | Automated | STIG |
| [2.1.7](chapters/02-services.md#rec-2-1-7) | Ensure system timezone is set to UTC or GMT | Automated | STIG |
| [2.2.1](chapters/02-services.md#rec-2-2-1) | Ensure X Window System is not installed | Automated | Level 2 - Server |
| [2.2.2](chapters/02-services.md#rec-2-2-2) | Ensure Avahi Server is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.3](chapters/02-services.md#rec-2-2-3) | Ensure CUPS is not installed | Automated | Level 1 - Server, Level 2 - Workstation |
| [2.2.4](chapters/02-services.md#rec-2-2-4) | Ensure DHCP Server is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.5](chapters/02-services.md#rec-2-2-5) | Ensure LDAP server is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.6](chapters/02-services.md#rec-2-2-6) | Ensure NFS is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.7](chapters/02-services.md#rec-2-2-7) | Ensure DNS Server is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.8](chapters/02-services.md#rec-2-2-8) | Ensure FTP Server is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.9](chapters/02-services.md#rec-2-2-9) | Ensure HTTP server is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.10](chapters/02-services.md#rec-2-2-10) | Ensure IMAP and POP3 server are not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.11](chapters/02-services.md#rec-2-2-11) | Ensure Samba is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.12](chapters/02-services.md#rec-2-2-12) | Ensure HTTP Proxy Server is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.13](chapters/02-services.md#rec-2-2-13) | Ensure SNMP Server is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.14](chapters/02-services.md#rec-2-2-14) | Ensure NIS Server is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.15](chapters/02-services.md#rec-2-2-15) | Ensure dnsmasq is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.16](chapters/02-services.md#rec-2-2-16) | Ensure mail transfer agent is configured for local-only mode | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.17](chapters/02-services.md#rec-2-2-17) | Ensure telnetd is not installed | Automated | STIG |
| [2.2.18](chapters/02-services.md#rec-2-2-18) | Ensure rsync service is either not installed or is masked | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.19](chapters/02-services.md#rec-2-2-19) | Ensure rsh-server is not installed | Automated | STIG |
| [2.3.1](chapters/02-services.md#rec-2-3-1) | Ensure NIS Client is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.3.2](chapters/02-services.md#rec-2-3-2) | Ensure rsh client is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.3.3](chapters/02-services.md#rec-2-3-3) | Ensure talk client is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.3.4](chapters/02-services.md#rec-2-3-4) | Ensure telnet client is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.3.5](chapters/02-services.md#rec-2-3-5) | Ensure LDAP client is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.3.6](chapters/02-services.md#rec-2-3-6) | Ensure RPC is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.4](chapters/02-services.md#rec-2-4) | Ensure nonessential services are removed or masked | Manual | Level 1 - Server, Level 1 - Workstation |
| [3.1.1](chapters/03-network.md#rec-3-1-1) | Ensure IPv6 status is identified | Manual | Level 1 - Server, Level 1 - Workstation |
| [3.1.2](chapters/03-network.md#rec-3-1-2) | Ensure wireless interfaces are disabled | Automated | Level 1 - Server, STIG |
| [3.1.3](chapters/03-network.md#rec-3-1-3) | Ensure bluetooth services are not in use | Automated | Level 1 - Server, Level 2 - Workstation |
| [3.2.1](chapters/03-network.md#rec-3-2-1) | Ensure dccp kernel module is not available | Automated | Level 2 - Server, Level 2 - Workstation |
| [3.2.2](chapters/03-network.md#rec-3-2-2) | Ensure sctp kernel module is not available | Automated | Level 2 - Server, Level 2 - Workstation |
| [3.2.3](chapters/03-network.md#rec-3-2-3) | Ensure rds kernel module is not available | Automated | Level 2 - Server, Level 2 - Workstation |
| [3.2.4](chapters/03-network.md#rec-3-2-4) | Ensure tipc kernel module is not available | Automated | Level 2 - Server, Level 2 - Workstation |
| [3.3.1](chapters/03-network.md#rec-3-3-1) | Ensure ip forwarding is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.2](chapters/03-network.md#rec-3-3-2) | Ensure packet redirect sending is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.3](chapters/03-network.md#rec-3-3-3) | Ensure bogus icmp responses are ignored | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.4](chapters/03-network.md#rec-3-3-4) | Ensure broadcast icmp requests are ignored | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.5](chapters/03-network.md#rec-3-3-5) | Ensure icmp redirects are not accepted | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.6](chapters/03-network.md#rec-3-3-6) | Ensure secure icmp redirects are not accepted | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.7](chapters/03-network.md#rec-3-3-7) | Ensure reverse path filtering is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.8](chapters/03-network.md#rec-3-3-8) | Ensure tcp syn Cookies is enabled | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [3.3.9](chapters/03-network.md#rec-3-3-9) | Ensure source routed packets are not accepted | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.10](chapters/03-network.md#rec-3-3-10) | Ensure suspicious packets are logged | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.11](chapters/03-network.md#rec-3-3-11) | Ensure ipv6 router advertisements are not accepted | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.4.1.1](chapters/03-network.md#rec-3-4-1-1) | Ensure ufw is installed | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [3.4.1.2](chapters/03-network.md#rec-3-4-1-2) | Ensure iptables-persistent is not installed with ufw | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.4.1.3](chapters/03-network.md#rec-3-4-1-3) | Ensure ufw service is enabled | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [3.4.1.4](chapters/03-network.md#rec-3-4-1-4) | Ensure ufw loopback traffic is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.4.1.5](chapters/03-network.md#rec-3-4-1-5) | Ensure ufw outbound connections are configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [3.4.1.6](chapters/03-network.md#rec-3-4-1-6) | Ensure ufw firewall rules exist for all open ports | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.4.1.7](chapters/03-network.md#rec-3-4-1-7) | Ensure ufw default deny firewall policy | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.4.1.8](chapters/03-network.md#rec-3-4-1-8) | Ensure UFW rate-limits impacted network interfaces | Manual | STIG |
| [3.4.2.1](chapters/03-network.md#rec-3-4-2-1) | Ensure nftables is installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.4.2.2](chapters/03-network.md#rec-3-4-2-2) | Ensure ufw is uninstalled or disabled with nftables | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.4.2.3](chapters/03-network.md#rec-3-4-2-3) | Ensure iptables are flushed with nftables | Manual | Level 1 - Server, Level 1 - Workstation |
| [3.4.2.4](chapters/03-network.md#rec-3-4-2-4) | Ensure a nftables table exists | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.4.2.5](chapters/03-network.md#rec-3-4-2-5) | Ensure nftables base chains exist | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.4.2.6](chapters/03-network.md#rec-3-4-2-6) | Ensure nftables loopback traffic is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.4.2.7](chapters/03-network.md#rec-3-4-2-7) | Ensure nftables outbound and established connections are configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [3.4.2.8](chapters/03-network.md#rec-3-4-2-8) | Ensure nftables default deny firewall policy | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.4.2.9](chapters/03-network.md#rec-3-4-2-9) | Ensure nftables service is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.4.2.10](chapters/03-network.md#rec-3-4-2-10) | Ensure nftables rules are permanent | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.4.3.1.1](chapters/03-network.md#rec-3-4-3-1-1) | Ensure iptables packages are installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.4.3.1.2](chapters/03-network.md#rec-3-4-3-1-2) | Ensure nftables is not installed with iptables | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.4.3.1.3](chapters/03-network.md#rec-3-4-3-1-3) | Ensure ufw is uninstalled or disabled with iptables | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.4.3.2.1](chapters/03-network.md#rec-3-4-3-2-1) | Ensure iptables default deny firewall policy | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.4.3.2.2](chapters/03-network.md#rec-3-4-3-2-2) | Ensure iptables loopback traffic is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.4.3.2.3](chapters/03-network.md#rec-3-4-3-2-3) | Ensure iptables outbound and established connections are configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [3.4.3.2.4](chapters/03-network.md#rec-3-4-3-2-4) | Ensure iptables firewall rules exist for all open ports | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.4.3.3.1](chapters/03-network.md#rec-3-4-3-3-1) | Ensure ip6tables default deny firewall policy | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.4.3.3.2](chapters/03-network.md#rec-3-4-3-3-2) | Ensure ip6tables loopback traffic is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.4.3.3.3](chapters/03-network.md#rec-3-4-3-3-3) | Ensure ip6tables outbound and established connections are configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [3.4.3.3.4](chapters/03-network.md#rec-3-4-3-3-4) | Ensure ip6tables firewall rules exist for all open ports | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.1.1.1](chapters/04-access-authentication-and-authorization.md#rec-4-1-1-1) | Ensure cron daemon is enabled and active | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.1.1.2](chapters/04-access-authentication-and-authorization.md#rec-4-1-1-2) | Ensure permissions on /etc/crontab are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.1.1.3](chapters/04-access-authentication-and-authorization.md#rec-4-1-1-3) | Ensure permissions on /etc/cron.hourly are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.1.1.4](chapters/04-access-authentication-and-authorization.md#rec-4-1-1-4) | Ensure permissions on /etc/cron.daily are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.1.1.5](chapters/04-access-authentication-and-authorization.md#rec-4-1-1-5) | Ensure permissions on /etc/cron.weekly are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.1.1.6](chapters/04-access-authentication-and-authorization.md#rec-4-1-1-6) | Ensure permissions on /etc/cron.monthly are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.1.1.7](chapters/04-access-authentication-and-authorization.md#rec-4-1-1-7) | Ensure permissions on /etc/cron.d are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.1.1.8](chapters/04-access-authentication-and-authorization.md#rec-4-1-1-8) | Ensure crontab is restricted to authorized users | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.1.2.1](chapters/04-access-authentication-and-authorization.md#rec-4-1-2-1) | Ensure at is restricted to authorized users | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.2.1](chapters/04-access-authentication-and-authorization.md#rec-4-2-1) | Ensure SSH is installed and active | Automated | STIG |
| [4.2.2](chapters/04-access-authentication-and-authorization.md#rec-4-2-2) | Ensure permissions on /etc/ssh/sshd_config are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.2.3](chapters/04-access-authentication-and-authorization.md#rec-4-2-3) | Ensure permissions on SSH private host key files are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.2.4](chapters/04-access-authentication-and-authorization.md#rec-4-2-4) | Ensure permissions on SSH public host key files are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.2.5](chapters/04-access-authentication-and-authorization.md#rec-4-2-5) | Ensure SSH access is limited | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.2.6](chapters/04-access-authentication-and-authorization.md#rec-4-2-6) | Ensure SSH LogLevel is appropriate | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.2.7](chapters/04-access-authentication-and-authorization.md#rec-4-2-7) | Ensure SSH PAM is enabled | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [4.2.8](chapters/04-access-authentication-and-authorization.md#rec-4-2-8) | Ensure SSH root login is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.2.9](chapters/04-access-authentication-and-authorization.md#rec-4-2-9) | Ensure SSH HostbasedAuthentication is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.2.10](chapters/04-access-authentication-and-authorization.md#rec-4-2-10) | Ensure SSH PermitEmptyPasswords is disabled | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [4.2.11](chapters/04-access-authentication-and-authorization.md#rec-4-2-11) | Ensure SSH PermitUserEnvironment is disabled | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [4.2.12](chapters/04-access-authentication-and-authorization.md#rec-4-2-12) | Ensure SSH IgnoreRhosts is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.2.13](chapters/04-access-authentication-and-authorization.md#rec-4-2-13) | Ensure SSH X11 forwarding is disabled | Automated | Level 1 - Workstation, Level 2 - Server, STIG |
| [4.2.14](chapters/04-access-authentication-and-authorization.md#rec-4-2-14) | Ensure only strong Ciphers are used | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.2.15](chapters/04-access-authentication-and-authorization.md#rec-4-2-15) | Ensure only strong MAC algorithms are used | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.2.16](chapters/04-access-authentication-and-authorization.md#rec-4-2-16) | Ensure only strong Key Exchange algorithms are used | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.2.17](chapters/04-access-authentication-and-authorization.md#rec-4-2-17) | Ensure SSH AllowTcpForwarding is disabled | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.2.18](chapters/04-access-authentication-and-authorization.md#rec-4-2-18) | Ensure SSH warning banner is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.2.19](chapters/04-access-authentication-and-authorization.md#rec-4-2-19) | Ensure SSH MaxAuthTries is set to 4 or less | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.2.20](chapters/04-access-authentication-and-authorization.md#rec-4-2-20) | Ensure SSH MaxStartups is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.2.21](chapters/04-access-authentication-and-authorization.md#rec-4-2-21) | Ensure SSH LoginGraceTime is set to one minute or less | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.2.22](chapters/04-access-authentication-and-authorization.md#rec-4-2-22) | Ensure SSH MaxSessions is set to 10 or less | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.2.23](chapters/04-access-authentication-and-authorization.md#rec-4-2-23) | Ensure SSH Idle Timeout Interval is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.2.24](chapters/04-access-authentication-and-authorization.md#rec-4-2-24) | Ensure network connections associated with SSH traffic are terminated after a period of inactivity | Automated | STIG |
| [4.2.25](chapters/04-access-authentication-and-authorization.md#rec-4-2-25) | Ensure network connections associated with SSH traffic are terminated at the end of the session or 10 minutes of inactivity | Automated | STIG |
| [4.2.26](chapters/04-access-authentication-and-authorization.md#rec-4-2-26) | Ensure Standard Mandatory DoD Notice and Consent Banner displayed before granting any local or remote connection to the system | Manual | STIG |
| [4.2.27](chapters/04-access-authentication-and-authorization.md#rec-4-2-27) | Ensure only FIPS validated MAC algorithms are used | Automated | STIG |
| [4.2.28](chapters/04-access-authentication-and-authorization.md#rec-4-2-28) | Ensure only FIPS validated Ciphers are used | Automated | STIG |
| [4.2.29](chapters/04-access-authentication-and-authorization.md#rec-4-2-29) | Ensure only FIPS validated Key Exchange algorithms are used | Automated | STIG |
| [4.2.30](chapters/04-access-authentication-and-authorization.md#rec-4-2-30) | Ensure X11UseLocalhost is enabled | Automated | STIG |
| [4.3.1](chapters/04-access-authentication-and-authorization.md#rec-4-3-1) | Ensure sudo is installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.3.2](chapters/04-access-authentication-and-authorization.md#rec-4-3-2) | Ensure sudo commands use pty | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.3.3](chapters/04-access-authentication-and-authorization.md#rec-4-3-3) | Ensure sudo log file exists | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [4.3.4](chapters/04-access-authentication-and-authorization.md#rec-4-3-4) | Ensure only users who need access to security functions are part of sudo group | Manual | STIG |
| [4.3.5](chapters/04-access-authentication-and-authorization.md#rec-4-3-5) | Ensure users must provide password for privilege escalation | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [4.3.6](chapters/04-access-authentication-and-authorization.md#rec-4-3-6) | Ensure re-authentication for privilege escalation is not disabled globally | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [4.3.7](chapters/04-access-authentication-and-authorization.md#rec-4-3-7) | Ensure sudo authentication timeout is configured correctly | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.3.8](chapters/04-access-authentication-and-authorization.md#rec-4-3-8) | Ensure access to the su command is restricted | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.4.1.1](chapters/04-access-authentication-and-authorization.md#rec-4-4-1-1) | Ensure new and changed passwords use pwquality | Automated | STIG |
| [4.4.1.2](chapters/04-access-authentication-and-authorization.md#rec-4-4-1-2) | Ensure password creation requirements are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.4.1.3](chapters/04-access-authentication-and-authorization.md#rec-4-4-1-3) | Ensure maximum number of same consecutive characters in a password is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.4.1.4](chapters/04-access-authentication-and-authorization.md#rec-4-4-1-4) | Ensure the number of changed characters in a new password is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.4.1.5](chapters/04-access-authentication-and-authorization.md#rec-4-4-1-5) | Ensure preventing the use of dictionary words for passwords is configured | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [4.4.1.6](chapters/04-access-authentication-and-authorization.md#rec-4-4-1-6) | Ensure password includes at least one upper-case character | Automated | STIG |
| [4.4.1.7](chapters/04-access-authentication-and-authorization.md#rec-4-4-1-7) | Ensure password includes at least one lower-case character | Automated | STIG |
| [4.4.1.8](chapters/04-access-authentication-and-authorization.md#rec-4-4-1-8) | Ensure password includes at least one numeric character | Automated | STIG |
| [4.4.1.9](chapters/04-access-authentication-and-authorization.md#rec-4-4-1-9) | Ensure password includes at least one special character | Automated | STIG |
| [4.4.1.10](chapters/04-access-authentication-and-authorization.md#rec-4-4-1-10) | Ensure change of at least 8 characters when passwords are changed | Automated | STIG |
| [4.4.1.11](chapters/04-access-authentication-and-authorization.md#rec-4-4-1-11) | Ensure password is at least 15 characters | Automated | STIG |
| [4.4.2.1](chapters/04-access-authentication-and-authorization.md#rec-4-4-2-1) | Ensure password reuse is limited | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [4.4.3.1](chapters/04-access-authentication-and-authorization.md#rec-4-4-3-1) | Ensure lockout for failed password attempts is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.4.3.2](chapters/04-access-authentication-and-authorization.md#rec-4-4-3-2) | Ensure lockout for three or more failed password attempts is configured | Automated | STIG |
| [4.4.4.1](chapters/04-access-authentication-and-authorization.md#rec-4-4-4-1) | Ensure strong password hashing algorithm is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.4.4.2](chapters/04-access-authentication-and-authorization.md#rec-4-4-4-2) | Ensure pam modules do not include nullok | Automated | STIG |
| [4.4.5.1](chapters/04-access-authentication-and-authorization.md#rec-4-4-5-1) | Ensure PAM prohibits the use of cached authentications after one day | Automated | STIG |
| [4.4.6.1](chapters/04-access-authentication-and-authorization.md#rec-4-4-6-1) | Ensure the libpam-pkcs11 package is installed | Automated | STIG |
| [4.4.6.2](chapters/04-access-authentication-and-authorization.md#rec-4-4-6-2) | Ensure the opensc-pcks11 is installed | Automated | STIG |
| [4.4.6.3](chapters/04-access-authentication-and-authorization.md#rec-4-4-6-3) | Ensure authenticated identity is mapped to the user or group account for PKI-based authentication | Automated | STIG |
| [4.4.6.4](chapters/04-access-authentication-and-authorization.md#rec-4-4-6-4) | Ensure smart card logins for multifactor authentication for local and network access | Automated | STIG |
| [4.4.6.5](chapters/04-access-authentication-and-authorization.md#rec-4-4-6-5) | Ensure certificates are validated by constructing a certification path to an accepted trust anchor | Automated | STIG |
| [4.4.6.6](chapters/04-access-authentication-and-authorization.md#rec-4-4-6-6) | Ensure Personal Identity Verification credentials are electronically verified | Automated | STIG |
| [4.4.6.7](chapters/04-access-authentication-and-authorization.md#rec-4-4-6-7) | Ensure PKI local cache of revocation data | Automated | STIG |
| [4.4.7.1](chapters/04-access-authentication-and-authorization.md#rec-4-4-7-1) | Ensure last successful account logon is displayed upon logon | Automated | STIG |
| [4.4.8.1](chapters/04-access-authentication-and-authorization.md#rec-4-4-8-1) | Ensure login delay after failed logon attempt | Automated | STIG |
| [4.4.9](chapters/04-access-authentication-and-authorization.md#rec-4-4-9) | Ensure all current passwords uses the configured hashing algorithm | Manual | Level 1 - Server, Level 1 - Workstation |
| [4.5.1.1](chapters/04-access-authentication-and-authorization.md#rec-4-5-1-1) | Ensure minimum days between password changes is configured | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [4.5.1.2](chapters/04-access-authentication-and-authorization.md#rec-4-5-1-2) | Ensure password expiration is 365 days or less | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.5.1.3](chapters/04-access-authentication-and-authorization.md#rec-4-5-1-3) | Ensure password expiration warning days is 7 or more | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.5.1.4](chapters/04-access-authentication-and-authorization.md#rec-4-5-1-4) | Ensure inactive password lock is 30 days or less | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [4.5.1.5](chapters/04-access-authentication-and-authorization.md#rec-4-5-1-5) | Ensure all users last password change date is in the past | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.5.1.6](chapters/04-access-authentication-and-authorization.md#rec-4-5-1-6) | Ensure ENCRYPT_METHOD is SHA512 | Automated | STIG |
| [4.5.1.7](chapters/04-access-authentication-and-authorization.md#rec-4-5-1-7) | Ensure temporary accounts expiration time of 72 hours or less | Manual | STIG |
| [4.5.1.8](chapters/04-access-authentication-and-authorization.md#rec-4-5-1-8) | Ensure root account is locked | Automated | STIG |
| [4.5.1.9](chapters/04-access-authentication-and-authorization.md#rec-4-5-1-9) | Ensure password expiration is 60 days or less | Automated | STIG |
| [4.5.1.10](chapters/04-access-authentication-and-authorization.md#rec-4-5-1-10) | Ensure emergency accounts are removed or disabled after 72 hours | Manual | STIG |
| [4.5.1.11](chapters/04-access-authentication-and-authorization.md#rec-4-5-1-11) | Ensure immediate change to a permanent password | Manual | STIG |
| [4.5.2](chapters/04-access-authentication-and-authorization.md#rec-4-5-2) | Ensure system accounts are secured | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.5.3](chapters/04-access-authentication-and-authorization.md#rec-4-5-3) | Ensure default group for the root account is GID 0 | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.5.4](chapters/04-access-authentication-and-authorization.md#rec-4-5-4) | Ensure default user umask is 027 or more restrictive | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.5.5](chapters/04-access-authentication-and-authorization.md#rec-4-5-5) | Ensure default user shell timeout is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.5.6](chapters/04-access-authentication-and-authorization.md#rec-4-5-6) | Ensure default user umask is 077 or more restrictive | Automated | STIG |
| [4.5.7](chapters/04-access-authentication-and-authorization.md#rec-4-5-7) | Ensure nologin is not listed in /etc/shells | Automated | Level 2 - Server, Level 2 - Workstation |
| [4.5.8](chapters/04-access-authentication-and-authorization.md#rec-4-5-8) | Ensure default user shell timeout is 600 seconds or less | Automated | STIG |
| [4.6](chapters/04-access-authentication-and-authorization.md#rec-4-6) | Ensure /etc/ssl/certs only contains certificate files whose sha256 fingerprint match the fingerprint of DoD PKI-established certificate authorities | Automated | STIG |
| [5.1.1.1.1](chapters/05-logging-and-auditing.md#rec-5-1-1-1-1) | Ensure systemd-journal-remote is installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.1.1.2](chapters/05-logging-and-auditing.md#rec-5-1-1-1-2) | Ensure systemd-journal-remote is configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [5.1.1.1.3](chapters/05-logging-and-auditing.md#rec-5-1-1-1-3) | Ensure systemd-journal-remote is enabled | Manual | Level 1 - Server, Level 1 - Workstation |
| [5.1.1.1.4](chapters/05-logging-and-auditing.md#rec-5-1-1-1-4) | Ensure journald is not configured to receive logs from a remote client | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.1.2](chapters/05-logging-and-auditing.md#rec-5-1-1-2) | Ensure journald service is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.1.3](chapters/05-logging-and-auditing.md#rec-5-1-1-3) | Ensure journald is configured to compress large log files | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.1.4](chapters/05-logging-and-auditing.md#rec-5-1-1-4) | Ensure journald is configured to write logfiles to persistent disk | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.1.5](chapters/05-logging-and-auditing.md#rec-5-1-1-5) | Ensure journald is not configured to send logs to rsyslog | Manual | Level 1 - Server, Level 1 - Workstation |
| [5.1.1.6](chapters/05-logging-and-auditing.md#rec-5-1-1-6) | Ensure journald log rotation is configured per site policy | Manual | Level 1 - Server, Level 1 - Workstation |
| [5.1.1.7](chapters/05-logging-and-auditing.md#rec-5-1-1-7) | Ensure journald default file permissions configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [5.1.2.1](chapters/05-logging-and-auditing.md#rec-5-1-2-1) | Ensure rsyslog is installed | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [5.1.2.2](chapters/05-logging-and-auditing.md#rec-5-1-2-2) | Ensure rsyslog service is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.2.3](chapters/05-logging-and-auditing.md#rec-5-1-2-3) | Ensure journald is configured to send logs to rsyslog | Manual | Level 1 - Server, Level 1 - Workstation |
| [5.1.2.4](chapters/05-logging-and-auditing.md#rec-5-1-2-4) | Ensure rsyslog default file permissions are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.2.5](chapters/05-logging-and-auditing.md#rec-5-1-2-5) | Ensure logging is configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [5.1.2.6](chapters/05-logging-and-auditing.md#rec-5-1-2-6) | Ensure rsyslog is configured to send logs to a remote log host | Manual | Level 1 - Server, Level 1 - Workstation |
| [5.1.2.7](chapters/05-logging-and-auditing.md#rec-5-1-2-7) | Ensure remote access methods are monitored | Automated | STIG |
| [5.1.2.8](chapters/05-logging-and-auditing.md#rec-5-1-2-8) | Ensure rsyslog is not configured to receive logs from a remote client | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.3.1](chapters/05-logging-and-auditing.md#rec-5-1-3-1) | Ensure /var/log is owned by root | Automated | STIG |
| [5.1.3.2](chapters/05-logging-and-auditing.md#rec-5-1-3-2) | Ensure /var/log is group-owned by syslog | Automated | STIG |
| [5.1.3.3](chapters/05-logging-and-auditing.md#rec-5-1-3-3) | Ensure /var/log is mode 0755 or more restrictive | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [5.1.3.4](chapters/05-logging-and-auditing.md#rec-5-1-3-4) | Ensure all logfiles have appropriate access configured | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [5.1.3.5](chapters/05-logging-and-auditing.md#rec-5-1-3-5) | Ensure /var/log/syslog is owned by syslog | Automated | STIG |
| [5.1.3.6](chapters/05-logging-and-auditing.md#rec-5-1-3-6) | Ensure /var/log/syslog is group-owned by adm | Automated | STIG |
| [5.1.3.7](chapters/05-logging-and-auditing.md#rec-5-1-3-7) | Ensure /var/log/syslog is 0640 or more restrictive | Automated | STIG |
| [5.2.1.1](chapters/05-logging-and-auditing.md#rec-5-2-1-1) | Ensure auditd is installed | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.2.1.2](chapters/05-logging-and-auditing.md#rec-5-2-1-2) | Ensure auditd service is enabled and active | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.2.1.3](chapters/05-logging-and-auditing.md#rec-5-2-1-3) | Ensure auditing for processes that start prior to auditd is enabled | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.2.1.4](chapters/05-logging-and-auditing.md#rec-5-2-1-4) | Ensure audit_backlog_limit is sufficient | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.2.2.1](chapters/05-logging-and-auditing.md#rec-5-2-2-1) | Ensure audit log storage size is configured | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.2.2.2](chapters/05-logging-and-auditing.md#rec-5-2-2-2) | Ensure audit logs are not automatically deleted | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.2.2.3](chapters/05-logging-and-auditing.md#rec-5-2-2-3) | Ensure system is disabled when audit logs are full | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.2.2.4](chapters/05-logging-and-auditing.md#rec-5-2-2-4) | Ensure crontab scrip running to offload audit events of standalone systems | Manual | STIG |
| [5.2.2.5](chapters/05-logging-and-auditing.md#rec-5-2-2-5) | Ensure shut down by default upon audit failure | Automated | STIG |
| [5.2.2.6](chapters/05-logging-and-auditing.md#rec-5-2-2-6) | Ensure security personnel are notified when storage volume reaches 75 percent utilization | Manual | STIG |
| [5.2.2.7](chapters/05-logging-and-auditing.md#rec-5-2-2-7) | Ensure sufficient storage capacity to store at least one week worth of audit records | Manual | STIG |
| [5.2.2.8](chapters/05-logging-and-auditing.md#rec-5-2-2-8) | Ensure audit event multiplexor is configured to off-load audit logs onto a different system or storage media from the system being audited | Automated | STIG |
| [5.2.3.1](chapters/05-logging-and-auditing.md#rec-5-2-3-1) | Ensure changes to system administration scope (sudoers) is collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.2.3.2](chapters/05-logging-and-auditing.md#rec-5-2-3-2) | Ensure actions as another user are always logged | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [5.2.3.3](chapters/05-logging-and-auditing.md#rec-5-2-3-3) | Ensure events that modify the sudo log file are collected | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [5.2.3.4](chapters/05-logging-and-auditing.md#rec-5-2-3-4) | Ensure events that modify date and time information are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.2.3.5](chapters/05-logging-and-auditing.md#rec-5-2-3-5) | Ensure events that modify the system's network environment are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.2.3.6](chapters/05-logging-and-auditing.md#rec-5-2-3-6) | Ensure use of privileged commands are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.2.3.7](chapters/05-logging-and-auditing.md#rec-5-2-3-7) | Ensure unsuccessful file access attempts are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.2.3.8](chapters/05-logging-and-auditing.md#rec-5-2-3-8) | Ensure events that modify user/group information are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.2.3.9](chapters/05-logging-and-auditing.md#rec-5-2-3-9) | Ensure discretionary access control permission modification events are collected | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [5.2.3.10](chapters/05-logging-and-auditing.md#rec-5-2-3-10) | Ensure successful file system mounts are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.2.3.11](chapters/05-logging-and-auditing.md#rec-5-2-3-11) | Ensure session initiation information is collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.2.3.12](chapters/05-logging-and-auditing.md#rec-5-2-3-12) | Ensure login and logout events are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.2.3.13](chapters/05-logging-and-auditing.md#rec-5-2-3-13) | Ensure file deletion events by users are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.2.3.14](chapters/05-logging-and-auditing.md#rec-5-2-3-14) | Ensure events that modify the system's Mandatory Access Controls are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.2.3.15](chapters/05-logging-and-auditing.md#rec-5-2-3-15) | Ensure successful and unsuccessful attempts to use the chcon command are recorded | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.2.3.16](chapters/05-logging-and-auditing.md#rec-5-2-3-16) | Ensure successful and unsuccessful attempts to use the setfacl command are recorded | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.2.3.17](chapters/05-logging-and-auditing.md#rec-5-2-3-17) | Ensure successful and unsuccessful attempts to use the chacl command are recorded | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.2.3.18](chapters/05-logging-and-auditing.md#rec-5-2-3-18) | Ensure successful and unsuccessful attempts to use the usermod command are recorded | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.2.3.19](chapters/05-logging-and-auditing.md#rec-5-2-3-19) | Ensure kernel module loading unloading and modification is collected | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [5.2.3.20](chapters/05-logging-and-auditing.md#rec-5-2-3-20) | Ensure successful and unsuccessful uses of the su command are collected | Automated | STIG |
| [5.2.3.21](chapters/05-logging-and-auditing.md#rec-5-2-3-21) | Ensure successful and unsuccessful uses of the chfn command are collected | Automated | STIG |
| [5.2.3.22](chapters/05-logging-and-auditing.md#rec-5-2-3-22) | Ensure successful and unsuccessful uses of the ssh- agent command are collected | Automated | STIG |
| [5.2.3.23](chapters/05-logging-and-auditing.md#rec-5-2-3-23) | Ensure successful and unsuccessful uses of the ssh- keysign command are collected | Automated | STIG |
| [5.2.3.24](chapters/05-logging-and-auditing.md#rec-5-2-3-24) | Ensure successful and unsuccessful attempts to use the fdisk command are recorded | Automated | STIG |
| [5.2.3.25](chapters/05-logging-and-auditing.md#rec-5-2-3-25) | Ensure successful and unsuccessful uses of the sudo command are recorded | Automated | STIG |
| [5.2.3.26](chapters/05-logging-and-auditing.md#rec-5-2-3-26) | Ensure successful and unsuccessful attempts to use the pam_timestamp_check command are recorded | Automated | STIG |
| [5.2.3.27](chapters/05-logging-and-auditing.md#rec-5-2-3-27) | Ensure successful and unsuccessful attempts to use the sudoedit command are recorded | Automated | STIG |
| [5.2.3.28](chapters/05-logging-and-auditing.md#rec-5-2-3-28) | Ensure successful and unsuccessful attempts to use the crontab command are recorded | Automated | STIG |
| [5.2.3.29](chapters/05-logging-and-auditing.md#rec-5-2-3-29) | Ensure successful and unsuccessful attempts to use the chsh command are recorded | Automated | STIG |
| [5.2.3.30](chapters/05-logging-and-auditing.md#rec-5-2-3-30) | Ensure successful and unsuccessful attempts to use the chage command are recorded | Automated | STIG |
| [5.2.3.31](chapters/05-logging-and-auditing.md#rec-5-2-3-31) | Ensure successful and unsuccessful attempts to use the newgrp command are recorded | Automated | STIG |
| [5.2.3.32](chapters/05-logging-and-auditing.md#rec-5-2-3-32) | Ensure successful and unsuccessful attempts to use the gpasswd command are recorded | Automated | STIG |
| [5.2.3.33](chapters/05-logging-and-auditing.md#rec-5-2-3-33) | Ensure successful and unsuccessful attempts to use the unix_update command are recorded | Automated | STIG |
| [5.2.3.34](chapters/05-logging-and-auditing.md#rec-5-2-3-34) | Ensure successful and unsuccessful attempts to use the apparmor_parser command are recorded | Automated | STIG |
| [5.2.3.35](chapters/05-logging-and-auditing.md#rec-5-2-3-35) | Ensure successful and unsuccessful attempts to use the passwd command are recorded | Automated | STIG |
| [5.2.3.36](chapters/05-logging-and-auditing.md#rec-5-2-3-36) | Ensure the running and on disk configuration is the same | Manual | Level 2 - Server, Level 2 - Workstation |
| [5.2.3.37](chapters/05-logging-and-auditing.md#rec-5-2-3-37) | Ensure the audit configuration is immutable | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.2.4.1](chapters/05-logging-and-auditing.md#rec-5-2-4-1) | Ensure the audit log directory is 0750 or more restrictive | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.2.4.2](chapters/05-logging-and-auditing.md#rec-5-2-4-2) | Ensure audit log files are mode 0640 or more restrictive | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.2.4.3](chapters/05-logging-and-auditing.md#rec-5-2-4-3) | Ensure audit log files are mode 0600 or more restrictive | Automated | STIG |
| [5.2.4.4](chapters/05-logging-and-auditing.md#rec-5-2-4-4) | Ensure only authorized users own audit log files | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [5.2.4.5](chapters/05-logging-and-auditing.md#rec-5-2-4-5) | Ensure only authorized groups own audit log files | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [5.2.4.6](chapters/05-logging-and-auditing.md#rec-5-2-4-6) | Ensure audit configuration files are 640 or more restrictive | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.2.4.7](chapters/05-logging-and-auditing.md#rec-5-2-4-7) | Ensure only authorized users own audit configuration files | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [5.2.4.8](chapters/05-logging-and-auditing.md#rec-5-2-4-8) | Ensure only authorized groups own audit configuration files | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [5.2.4.9](chapters/05-logging-and-auditing.md#rec-5-2-4-9) | Ensure audit tools are 755 or more restrictive | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.2.4.10](chapters/05-logging-and-auditing.md#rec-5-2-4-10) | Ensure only authorized users own audit tools | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.2.4.11](chapters/05-logging-and-auditing.md#rec-5-2-4-11) | Ensure only authorized groups own audit tools | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [5.3.1](chapters/05-logging-and-auditing.md#rec-5-3-1) | Ensure AIDE is installed | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [5.3.2](chapters/05-logging-and-auditing.md#rec-5-3-2) | Ensure aide script to check file integrity is the default | Manual | STIG |
| [5.3.3](chapters/05-logging-and-auditing.md#rec-5-3-3) | Ensure filesystem integrity is regularly checked | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.4](chapters/05-logging-and-auditing.md#rec-5-3-4) | Ensure System Administrator are notified of changes to the baseline configuration or anomalies | Automated | STIG |
| [5.3.5](chapters/05-logging-and-auditing.md#rec-5-3-5) | Ensure cryptographic mechanisms are used to protect the integrity of audit tools | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.1](chapters/06-system-maintenance.md#rec-6-1-1) | Ensure permissions on /etc/passwd are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.2](chapters/06-system-maintenance.md#rec-6-1-2) | Ensure permissions on /etc/passwd- are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.3](chapters/06-system-maintenance.md#rec-6-1-3) | Ensure permissions on /etc/group are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.4](chapters/06-system-maintenance.md#rec-6-1-4) | Ensure permissions on /etc/group- are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.5](chapters/06-system-maintenance.md#rec-6-1-5) | Ensure permissions on /etc/shadow are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.6](chapters/06-system-maintenance.md#rec-6-1-6) | Ensure permissions on /etc/shadow- are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.7](chapters/06-system-maintenance.md#rec-6-1-7) | Ensure permissions on /etc/gshadow are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.8](chapters/06-system-maintenance.md#rec-6-1-8) | Ensure permissions on /etc/gshadow- are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.9](chapters/06-system-maintenance.md#rec-6-1-9) | Ensure permissions on /etc/shells are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.10](chapters/06-system-maintenance.md#rec-6-1-10) | Ensure permissions on /etc/opasswd are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.11](chapters/06-system-maintenance.md#rec-6-1-11) | Ensure world writable files and directories are secured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.12](chapters/06-system-maintenance.md#rec-6-1-12) | Ensure no unowned or ungrouped files or directories exist | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.13](chapters/06-system-maintenance.md#rec-6-1-13) | Ensure SUID and SGID files are reviewed | Manual | Level 1 - Workstation, Level 1 - Server |
| [6.1.14](chapters/06-system-maintenance.md#rec-6-1-14) | Ensure system command files are group-owned by root | Automated | STIG |
| [6.1.15](chapters/06-system-maintenance.md#rec-6-1-15) | Ensure system command files are owned by root | Automated | STIG |
| [6.1.16](chapters/06-system-maintenance.md#rec-6-1-16) | Ensure directories that contain system commands set to 0755 or more restrictive | Automated | STIG |
| [6.1.17](chapters/06-system-maintenance.md#rec-6-1-17) | Ensure system library directories are group-owned by root | Automated | STIG |
| [6.1.18](chapters/06-system-maintenance.md#rec-6-1-18) | Ensure system library files are group-owned by root | Automated | STIG |
| [6.1.19](chapters/06-system-maintenance.md#rec-6-1-19) | Ensure directories that contain system commands set to 0755 or more restrictive | Automated | STIG |
| [6.1.20](chapters/06-system-maintenance.md#rec-6-1-20) | Ensure system library directories are owned by root | Automated | STIG |
| [6.1.21](chapters/06-system-maintenance.md#rec-6-1-21) | Ensure directories that contain system commands are owned by root | Automated | STIG |
| [6.1.22](chapters/06-system-maintenance.md#rec-6-1-22) | Ensure system library files are owned by root | Automated | STIG |
| [6.1.23](chapters/06-system-maintenance.md#rec-6-1-23) | Ensure directories that contain system commands are group-owned by root | Automated | STIG |
| [6.1.24](chapters/06-system-maintenance.md#rec-6-1-24) | Ensure system library directories are 0755 or more restrictive | Automated | STIG |
| [6.1.25](chapters/06-system-maintenance.md#rec-6-1-25) | Ensure system library files are 0755 or more restrictive | Automated | STIG |
| [6.2.1](chapters/06-system-maintenance.md#rec-6-2-1) | Ensure accounts in /etc/passwd use shadowed passwords | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.2](chapters/06-system-maintenance.md#rec-6-2-2) | Ensure /etc/shadow password fields are not empty | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [6.2.3](chapters/06-system-maintenance.md#rec-6-2-3) | Ensure all groups in /etc/passwd exist in /etc/group | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.4](chapters/06-system-maintenance.md#rec-6-2-4) | Ensure shadow group is empty | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.5](chapters/06-system-maintenance.md#rec-6-2-5) | Ensure no duplicate UIDs exist | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [6.2.6](chapters/06-system-maintenance.md#rec-6-2-6) | Ensure no duplicate GIDs exist | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.7](chapters/06-system-maintenance.md#rec-6-2-7) | Ensure no duplicate user names exist | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.8](chapters/06-system-maintenance.md#rec-6-2-8) | Ensure no duplicate group names exist | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.9](chapters/06-system-maintenance.md#rec-6-2-9) | Ensure root PATH Integrity | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.10](chapters/06-system-maintenance.md#rec-6-2-10) | Ensure root is the only UID 0 account | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.11](chapters/06-system-maintenance.md#rec-6-2-11) | Ensure local interactive user home directories are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.12](chapters/06-system-maintenance.md#rec-6-2-12) | Ensure local interactive user dot files access is configured | Automated | Level 1 - Server, Level 1 - Workstation |
