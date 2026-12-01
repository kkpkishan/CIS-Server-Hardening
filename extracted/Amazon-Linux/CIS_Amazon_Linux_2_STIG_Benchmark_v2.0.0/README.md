# CIS Amazon Linux 2 STIG Benchmark v2.0.0

Source PDF: `CIS_Amazon_Linux_2_STIG_Benchmark_v2.0.0.pdf` · released 11-29-2021

| | |
|---|---|
| Recommendations | 380 |
| Automated / Manual | 338 / 42 |
| Level 1 / Level 2 | 202 / 39 |
| Word coverage | 137,822 / 137,822 words of the PDF |
| Validation | **PASS_WITH_WARNINGS** (0 errors, 2 warnings; see `validation.json`) |
| CIS code that does not run as printed | 4 blocks, corrected copy added next to each |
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
| [1.1.1.1](chapters/01-initial-setup.md#rec-1-1-1-1) | Ensure mounting of cramfs filesystems is disabled | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [1.1.1.2](chapters/01-initial-setup.md#rec-1-1-1-2) | Ensure mounting of squashfs filesystems is disabled | Automated |   Level 2 - Server,   Level 2 - Workstation |
| [1.1.1.3](chapters/01-initial-setup.md#rec-1-1-1-3) | Ensure mounting of udf filesystems is disabled | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [1.1.2](chapters/01-initial-setup.md#rec-1-1-2) | Ensure /tmp is configured | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [1.1.3](chapters/01-initial-setup.md#rec-1-1-3) | Ensure noexec option set on /tmp partition | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [1.1.4](chapters/01-initial-setup.md#rec-1-1-4) | Ensure nodev option set on /tmp partition | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [1.1.5](chapters/01-initial-setup.md#rec-1-1-5) | Ensure nosuid option set on /tmp partition | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [1.1.6](chapters/01-initial-setup.md#rec-1-1-6) | Ensure /dev/shm is configured | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [1.1.7](chapters/01-initial-setup.md#rec-1-1-7) | Ensure noexec option set on /dev/shm partition | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [1.1.8](chapters/01-initial-setup.md#rec-1-1-8) | Ensure nodev option set on /dev/shm partition | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [1.1.9](chapters/01-initial-setup.md#rec-1-1-9) | Ensure nosuid option set on /dev/shm partition | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [1.1.10](chapters/01-initial-setup.md#rec-1-1-10) | Ensure separate partition exists for /var | Automated |   Level 2 - Server,   Level 2 - Workstation,   STIG |
| [1.1.11](chapters/01-initial-setup.md#rec-1-1-11) | Ensure separate partition exists for /var/tmp | Automated |   Level 2 - Server,   Level 2 - Workstation |
| [1.1.12](chapters/01-initial-setup.md#rec-1-1-12) | Ensure /var/tmp partition includes the noexec option | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [1.1.13](chapters/01-initial-setup.md#rec-1-1-13) | Ensure /var/tmp partition includes the nodev option | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [1.1.14](chapters/01-initial-setup.md#rec-1-1-14) | Ensure /var/tmp partition includes the nosuid option | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [1.1.15](chapters/01-initial-setup.md#rec-1-1-15) | Ensure separate partition exists for /var/log | Automated |   Level 2 - Server,   Level 2 - Workstation |
| [1.1.16](chapters/01-initial-setup.md#rec-1-1-16) | Ensure separate partition exists for /var/log/audit | Automated |   Level 2 - Server,   Level 2 - Workstation,   STIG |
| [1.1.17](chapters/01-initial-setup.md#rec-1-1-17) | Ensure separate partition exists for /home | Automated |   Level 2 - Server,   Level 2 - Workstation |
| [1.1.18](chapters/01-initial-setup.md#rec-1-1-18) | Ensure /home partition includes the nodev option | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [1.1.19](chapters/01-initial-setup.md#rec-1-1-19) | Ensure nosuid is set on users' home directories. | Automated |   STIG |
| [1.1.20](chapters/01-initial-setup.md#rec-1-1-20) | Ensure removable media partitions include noexec option | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [1.1.21](chapters/01-initial-setup.md#rec-1-1-21) | Ensure nodev option set on removable media partitions | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [1.1.22](chapters/01-initial-setup.md#rec-1-1-22) | Ensure nosuid option set on removable media partitions | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [1.1.23](chapters/01-initial-setup.md#rec-1-1-23) | Ensure noexec option is configured for NFS. | Automated |   STIG |
| [1.1.24](chapters/01-initial-setup.md#rec-1-1-24) | Ensure nosuid option is set for NFS | Automated |   STIG |
| [1.1.25](chapters/01-initial-setup.md#rec-1-1-25) | Ensure sticky bit is set on all world-writable directories | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [1.1.26](chapters/01-initial-setup.md#rec-1-1-26) | Ensure all world-writable directories are group-owned. | Automated |   STIG |
| [1.1.27](chapters/01-initial-setup.md#rec-1-1-27) | Disable Automounting | Automated |   Level 1 - Server,   Level 2 - Workstation,   STIG |
| [1.1.28](chapters/01-initial-setup.md#rec-1-1-28) | Disable USB Storage | Automated |   Level 1 - Server,   Level 2 - Workstation,   STIG |
| [1.2.1](chapters/01-initial-setup.md#rec-1-2-1) | Ensure GPG keys are configured | Manual |   Level 1 - Server,   Level 1 - Workstation |
| [1.2.2](chapters/01-initial-setup.md#rec-1-2-2) | Ensure package manager repositories are configured | Manual |   Level 1 - Server,   Level 1 - Workstation |
| [1.2.3](chapters/01-initial-setup.md#rec-1-2-3) | Ensure gpgcheck is globally activated | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [1.2.4](chapters/01-initial-setup.md#rec-1-2-4) | Ensure software packages have been digitally signed by a Certificate Authority (CA) | Automated |   STIG |
| [1.2.5](chapters/01-initial-setup.md#rec-1-2-5) | Ensure removal of software components after update | Automated |   STIG |
| [1.2.6](chapters/01-initial-setup.md#rec-1-2-6) | Ensure the version of the operating system is an active vendor supported release | Manual |   STIG |
| [1.3.1](chapters/01-initial-setup.md#rec-1-3-1) | Ensure AIDE is installed | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [1.3.2](chapters/01-initial-setup.md#rec-1-3-2) | Ensure filesystem integrity is regularly checked | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [1.3.3](chapters/01-initial-setup.md#rec-1-3-3) | Ensure AIDE is configured to verify ACLs | Manual |   STIG |
| [1.3.4](chapters/01-initial-setup.md#rec-1-3-4) | Ensure AIDE is configured to verify XATTRS | Manual |   STIG |
| [1.3.5](chapters/01-initial-setup.md#rec-1-3-5) | Ensure AIDE is configured to use FIPS 140-2 | Manual |   STIG |
| [1.4.1](chapters/01-initial-setup.md#rec-1-4-1) | Ensure bootloader password is set | Automated |   STIG |
| [1.4.2](chapters/01-initial-setup.md#rec-1-4-2) | Ensure permissions on bootloader config are configured | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [1.4.3](chapters/01-initial-setup.md#rec-1-4-3) | Ensure authentication required for single user mode | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [1.4.4](chapters/01-initial-setup.md#rec-1-4-4) | Ensure boot loader does not allow removable media | Automated |   STIG |
| [1.4.5](chapters/01-initial-setup.md#rec-1-4-5) | Ensure version 7.2 or newer booted with a BIOS have a unique name for the grub superusers account | Manual |   STIG |
| [1.4.6](chapters/01-initial-setup.md#rec-1-4-6) | Ensure version 7.2 or newer booted with UEFI have a unique name for the grub superusers account | Manual |   STIG |
| [1.5.1](chapters/01-initial-setup.md#rec-1-5-1) | Ensure core dumps are restricted | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [1.5.2](chapters/01-initial-setup.md#rec-1-5-2) | Ensure XD/NX support is enabled | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [1.5.3](chapters/01-initial-setup.md#rec-1-5-3) | Ensure address space layout randomization (ASLR) is enabled | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [1.5.4](chapters/01-initial-setup.md#rec-1-5-4) | Ensure prelink is not installed | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [1.5.5](chapters/01-initial-setup.md#rec-1-5-5) | Ensure number of concurrent sessions is limited | Automated |   STIG |
| [1.5.6](chapters/01-initial-setup.md#rec-1-5-6) | Ensure the Ctrl-Alt-Delete key sequence is disabled. | Automated |   STIG |
| [1.5.7](chapters/01-initial-setup.md#rec-1-5-7) | Ensure kernel core dumps are disabled. | Automated |   STIG |
| [1.5.8](chapters/01-initial-setup.md#rec-1-5-8) | Ensure DNS is servers are configured | Automated |   STIG |
| [1.5.9](chapters/01-initial-setup.md#rec-1-5-9) | Ensure NIST FIPS-validated cryptography is configured | Automated |   STIG |
| [1.6.1.1](chapters/01-initial-setup.md#rec-1-6-1-1) | Ensure SELinux is installed | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [1.6.1.2](chapters/01-initial-setup.md#rec-1-6-1-2) | Ensure SELinux is not disabled in bootloader configuration | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [1.6.1.3](chapters/01-initial-setup.md#rec-1-6-1-3) | Ensure SELinux policy is configured | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [1.6.1.4](chapters/01-initial-setup.md#rec-1-6-1-4) | Ensure the SELinux mode is enforcing or permissive | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [1.6.1.5](chapters/01-initial-setup.md#rec-1-6-1-5) | Ensure the SELinux mode is enforcing | Automated |   Level 2 - Server,   Level 2 - Workstation,   STIG |
| [1.6.1.6](chapters/01-initial-setup.md#rec-1-6-1-6) | Ensure no unconfined services exist | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [1.6.1.7](chapters/01-initial-setup.md#rec-1-6-1-7) | Ensure SETroubleshoot is not installed | Automated |   Level 1 - Server |
| [1.6.1.8](chapters/01-initial-setup.md#rec-1-6-1-8) | Ensure the MCS Translation Service (mcstrans) is not installed | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [1.6.1.9](chapters/01-initial-setup.md#rec-1-6-1-9) | Ensure non-privileged users are prevented from executing privileged functions | Manual |   STIG |
| [1.6.1.10](chapters/01-initial-setup.md#rec-1-6-1-10) | Ensure system device files are labeled. | Manual |   STIG |
| [1.7.1](chapters/01-initial-setup.md#rec-1-7-1) | Ensure message of the day is configured properly | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [1.7.2](chapters/01-initial-setup.md#rec-1-7-2) | Ensure local login warning banner is configured properly | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [1.7.3](chapters/01-initial-setup.md#rec-1-7-3) | Ensure the Standard Mandatory DoD Notice and Consent Banner are configured | Automated |   STIG |
| [1.7.4](chapters/01-initial-setup.md#rec-1-7-4) | Ensure remote login warning banner is configured properly | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [1.7.5](chapters/01-initial-setup.md#rec-1-7-5) | Ensure permissions on /etc/motd are configured | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [1.7.6](chapters/01-initial-setup.md#rec-1-7-6) | Ensure permissions on /etc/issue are configured | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [1.7.7](chapters/01-initial-setup.md#rec-1-7-7) | Ensure permissions on /etc/issue.net are configured | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [1.7.8](chapters/01-initial-setup.md#rec-1-7-8) | Ensure the Standard Mandatory DoD Notice and Consent Banner are configured | Manual |   STIG |
| [1.8.1](chapters/01-initial-setup.md#rec-1-8-1) | Ensure GDM login banner is configured | Manual |   STIG |
| [1.8.2](chapters/01-initial-setup.md#rec-1-8-2) | Ensure Standard Mandatory DoD Notice and Consent Banner displayed via a graphical user logon | Manual |   STIG |
| [1.8.3](chapters/01-initial-setup.md#rec-1-8-3) | Ensure GDM session lock is enabled | Automated |   STIG |
| [1.8.4](chapters/01-initial-setup.md#rec-1-8-4) | Ensure the graphical user Ctrl-Alt-Delete key sequence is disabled | Automated |   STIG |
| [1.8.5](chapters/01-initial-setup.md#rec-1-8-5) | Ensure users must authenticate users using MFA via a graphical user logon | Automated |   STIG |
| [1.8.6](chapters/01-initial-setup.md#rec-1-8-6) | Ensure GNOME Screensaver period of inactivity is configured | Automated |   STIG |
| [1.8.7](chapters/01-initial-setup.md#rec-1-8-7) | Ensure screensaver lock-enabled is set | Automated |   STIG |
| [1.8.8](chapters/01-initial-setup.md#rec-1-8-8) | Ensure overriding the screensaver lock-delay setting is prevented | Automated |   STIG |
| [1.8.9](chapters/01-initial-setup.md#rec-1-8-9) | Ensure session idle-delay settings is enforced | Automated |   STIG |
| [1.8.10](chapters/01-initial-setup.md#rec-1-8-10) | Ensure GNOME Idle activation is set | Automated |   STIG |
| [1.8.11](chapters/01-initial-setup.md#rec-1-8-11) | Ensure the screensaver idle-activation-enabled setting | Automated |   STIG |
| [1.8.12](chapters/01-initial-setup.md#rec-1-8-12) | Ensure GNOME Lock Delay is configured | Automated |   STIG |
| [1.8.13](chapters/01-initial-setup.md#rec-1-8-13) | Ensure automatic logon via GUI is not allowed | Automated |   STIG |
| [1.8.14](chapters/01-initial-setup.md#rec-1-8-14) | Ensure unrestricted logon is not allowed | Automated |   STIG |
| [1.8.15](chapters/01-initial-setup.md#rec-1-8-15) | Ensure graphical user interface automounter is disabled | Automated |   STIG |
| [1.9](chapters/01-initial-setup.md#rec-1-9) | Ensure updates, patches, and additional security software are installed | Manual |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [1.10](chapters/01-initial-setup.md#rec-1-10) | Ensure required packages for multifactor authentication are installed | Automated |   STIG |
| [1.11](chapters/01-initial-setup.md#rec-1-11) | Ensure anti-virus is installed and running | Manual |   STIG |
| [1.12](chapters/01-initial-setup.md#rec-1-12) | Ensure host-based intrusion detection tool is used | Manual |   STIG |
| [2.1.1](chapters/02-services.md#rec-2-1-1) | Ensure xinetd is not installed | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [2.2.1.1](chapters/02-services.md#rec-2-2-1-1) | Ensure time synchronization is in use | Manual |   Level 1 - Server,   Level 1 - Workstation |
| [2.2.1.2](chapters/02-services.md#rec-2-2-1-2) | Ensure chrony is configured | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [2.2.1.3](chapters/02-services.md#rec-2-2-1-3) | Ensure ntp is configured | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [2.2.1.4](chapters/02-services.md#rec-2-2-1-4) | Ensure internal information system clocks are synchronizing | Automated |   STIG |
| [2.2.2](chapters/02-services.md#rec-2-2-2) | Ensure X11 Server components are not installed | Automated |   Level 1 - Server,   STIG |
| [2.2.3](chapters/02-services.md#rec-2-2-3) | Ensure Avahi Server is not installed | Automated |   Level 1 - Server,   Level 2 - Workstation |
| [2.2.4](chapters/02-services.md#rec-2-2-4) | Ensure CUPS is not installed | Automated |   Level 1 - Server |
| [2.2.5](chapters/02-services.md#rec-2-2-5) | Ensure DHCP Server is not installed | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [2.2.6](chapters/02-services.md#rec-2-2-6) | Ensure LDAP server is not installed | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [2.2.7](chapters/02-services.md#rec-2-2-7) | Ensure DNS Server is not installed | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [2.2.8](chapters/02-services.md#rec-2-2-8) | Ensure FTP Server is not installed | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [2.2.9](chapters/02-services.md#rec-2-2-9) | Ensure HTTP server is not installed | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [2.2.10](chapters/02-services.md#rec-2-2-10) | Ensure IMAP and POP3 server is not installed | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [2.2.11](chapters/02-services.md#rec-2-2-11) | Ensure Samba is not installed | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [2.2.12](chapters/02-services.md#rec-2-2-12) | Ensure HTTP Proxy Server is not installed | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [2.2.13](chapters/02-services.md#rec-2-2-13) | Ensure net-snmp is not installed | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [2.2.14](chapters/02-services.md#rec-2-2-14) | Ensure NIS server is not installed | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [2.2.15](chapters/02-services.md#rec-2-2-15) | Ensure telnet-server is not installed | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [2.2.16](chapters/02-services.md#rec-2-2-16) | Ensure mail transfer agent is configured for local-only mode | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [2.2.17](chapters/02-services.md#rec-2-2-17) | Ensure nfs-utils is not installed or the nfs-server service is masked | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [2.2.18](chapters/02-services.md#rec-2-2-18) | Ensure rpcbind is not installed or the rpcbind services are masked | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [2.2.19](chapters/02-services.md#rec-2-2-19) | Ensure rsync is not installed or the rsyncd service is masked | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [2.2.20](chapters/02-services.md#rec-2-2-20) | Ensure the rsh package has been removed | Automated |   STIG |
| [2.2.21](chapters/02-services.md#rec-2-2-21) | Ensure the TFTP server has not been installed | Automated |   STIG |
| [2.2.22](chapters/02-services.md#rec-2-2-22) | Ensure TFTP daemon is configured to operate in secure mode | Automated |   STIG |
| [2.2.23](chapters/02-services.md#rec-2-2-23) | Ensure default SNMP community strings don't exist | Automated |   STIG |
| [2.2.24](chapters/02-services.md#rec-2-2-24) | Ensure NFS is configured to use RPCSEC_GSS | Automated |   STIG |
| [2.2.25](chapters/02-services.md#rec-2-2-25) | Ensure unrestricted mail relaying is prevented | Automated |   STIG |
| [2.2.26](chapters/02-services.md#rec-2-2-26) | Ensure ldap_tls_cacert is set for LDAP. | Automated |   STIG |
| [2.2.27](chapters/02-services.md#rec-2-2-27) | Ensure ldap_id_use_start_tls is set for LDAP. | Automated |   STIG |
| [2.2.28](chapters/02-services.md#rec-2-2-28) | Ensure ldap_tls_reqcert is set for LDAP | Automated |   STIG |
| [2.3.1](chapters/02-services.md#rec-2-3-1) | Ensure NIS Client is not installed | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [2.3.2](chapters/02-services.md#rec-2-3-2) | Ensure rsh client is not installed | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [2.3.3](chapters/02-services.md#rec-2-3-3) | Ensure talk client is not installed | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [2.3.4](chapters/02-services.md#rec-2-3-4) | Ensure telnet client is not installed | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [2.3.5](chapters/02-services.md#rec-2-3-5) | Ensure LDAP client is not installed | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [2.4](chapters/02-services.md#rec-2-4) | Ensure nonessential services are removed or masked | Manual |   Level 1 - Server,   Level 1 - Workstation |
| [3.1.1](chapters/03-network-configuration.md#rec-3-1-1) | Disable IPv6 | Manual |   Level 2 - Server,   Level 2 - Workstation |
| [3.1.2](chapters/03-network-configuration.md#rec-3-1-2) | Ensure wireless interfaces are disabled | Automated |   Level 1 - Server,   Level 2 - Workstation,   STIG |
| [3.2.1](chapters/03-network-configuration.md#rec-3-2-1) | Ensure IP forwarding is disabled | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [3.2.2](chapters/03-network-configuration.md#rec-3-2-2) | Ensure packet redirect sending is disabled | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [3.3.1](chapters/03-network-configuration.md#rec-3-3-1) | Ensure source routed packets are not accepted | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [3.3.2](chapters/03-network-configuration.md#rec-3-3-2) | Ensure ICMP redirects are not accepted | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [3.3.3](chapters/03-network-configuration.md#rec-3-3-3) | Ensure network interfaces are not in promiscuous mode | Manual |   STIG |
| [3.3.4](chapters/03-network-configuration.md#rec-3-3-4) | Ensure secure ICMP redirects are not accepted | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [3.3.5](chapters/03-network-configuration.md#rec-3-3-5) | Ensure suspicious packets are logged | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [3.3.6](chapters/03-network-configuration.md#rec-3-3-6) | Ensure broadcast ICMP requests are ignored | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [3.3.7](chapters/03-network-configuration.md#rec-3-3-7) | Ensure bogus ICMP responses are ignored | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [3.3.8](chapters/03-network-configuration.md#rec-3-3-8) | Ensure Reverse Path Filtering is enabled | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [3.3.9](chapters/03-network-configuration.md#rec-3-3-9) | Ensure TCP SYN Cookies is enabled | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [3.3.10](chapters/03-network-configuration.md#rec-3-3-10) | Ensure IPv6 router advertisements are not accepted | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [3.4.1](chapters/03-network-configuration.md#rec-3-4-1) | Ensure DCCP is disabled | Automated |   Level 2 - Server,   Level 2 - Workstation,   STIG |
| [3.4.2](chapters/03-network-configuration.md#rec-3-4-2) | Ensure SCTP is disabled | Automated |   Level 2 - Server,   Level 2 - Workstation |
| [3.5.1.1](chapters/03-network-configuration.md#rec-3-5-1-1) | Ensure firewalld is installed | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [3.5.1.2](chapters/03-network-configuration.md#rec-3-5-1-2) | Ensure iptables-services not installed with firewalld | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [3.5.1.3](chapters/03-network-configuration.md#rec-3-5-1-3) | Ensure nftables either not installed or masked with firewalld | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [3.5.1.4](chapters/03-network-configuration.md#rec-3-5-1-4) | Ensure firewalld service enabled and running | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [3.5.1.5](chapters/03-network-configuration.md#rec-3-5-1-5) | Ensure firewalld default zone is set | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [3.5.1.6](chapters/03-network-configuration.md#rec-3-5-1-6) | Ensure network interfaces are assigned to appropriate zone | Manual |   Level 1 - Server,   Level 1 - Workstation |
| [3.5.1.7](chapters/03-network-configuration.md#rec-3-5-1-7) | Ensure firewalld drops unnecessary services and ports | Manual |   Level 1 - Server,   Level 1 - Workstation |
| [3.5.2.1](chapters/03-network-configuration.md#rec-3-5-2-1) | Ensure nftables is installed | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [3.5.2.2](chapters/03-network-configuration.md#rec-3-5-2-2) | Ensure firewalld is either not installed or masked with nftables | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [3.5.2.3](chapters/03-network-configuration.md#rec-3-5-2-3) | Ensure iptables-services not installed with nftables | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [3.5.2.4](chapters/03-network-configuration.md#rec-3-5-2-4) | Ensure iptables are flushed with nftables | Manual |   Level 1 - Server,   Level 1 - Workstation |
| [3.5.2.5](chapters/03-network-configuration.md#rec-3-5-2-5) | Ensure an nftables table exists | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [3.5.2.6](chapters/03-network-configuration.md#rec-3-5-2-6) | Ensure nftables base chains exist | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [3.5.2.7](chapters/03-network-configuration.md#rec-3-5-2-7) | Ensure nftables loopback traffic is configured | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [3.5.2.8](chapters/03-network-configuration.md#rec-3-5-2-8) | Ensure nftables outbound and established connections are configured | Manual |   Level 1 - Server,   Level 1 - Workstation |
| [3.5.2.9](chapters/03-network-configuration.md#rec-3-5-2-9) | Ensure nftables default deny firewall policy | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [3.5.2.10](chapters/03-network-configuration.md#rec-3-5-2-10) | Ensure nftables service is enabled | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [3.5.2.11](chapters/03-network-configuration.md#rec-3-5-2-11) | Ensure nftables rules are permanent | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [3.5.3.1.1](chapters/03-network-configuration.md#rec-3-5-3-1-1) | Ensure iptables packages are installed | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [3.5.3.1.2](chapters/03-network-configuration.md#rec-3-5-3-1-2) | Ensure nftables is not installed with iptables | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [3.5.3.1.3](chapters/03-network-configuration.md#rec-3-5-3-1-3) | Ensure firewalld is either not installed or masked with iptables | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [3.5.3.2.1](chapters/03-network-configuration.md#rec-3-5-3-2-1) | Ensure iptables loopback traffic is configured | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [3.5.3.2.2](chapters/03-network-configuration.md#rec-3-5-3-2-2) | Ensure iptables outbound and established connections are configured | Manual |   Level 1 - Server,   Level 1 - Workstation |
| [3.5.3.2.3](chapters/03-network-configuration.md#rec-3-5-3-2-3) | Ensure iptables rules exist for all open ports | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [3.5.3.2.4](chapters/03-network-configuration.md#rec-3-5-3-2-4) | Ensure iptables default deny firewall policy | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [3.5.3.2.5](chapters/03-network-configuration.md#rec-3-5-3-2-5) | Ensure iptables rules are saved | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [3.5.3.2.6](chapters/03-network-configuration.md#rec-3-5-3-2-6) | Ensure iptables is enabled and running | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [3.5.3.3.1](chapters/03-network-configuration.md#rec-3-5-3-3-1) | Ensure ip6tables loopback traffic is configured | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [3.5.3.3.2](chapters/03-network-configuration.md#rec-3-5-3-3-2) | Ensure ip6tables outbound and established connections are configured | Manual |   Level 1 - Server,   Level 1 - Workstation |
| [3.5.3.3.3](chapters/03-network-configuration.md#rec-3-5-3-3-3) | Ensure ip6tables firewall rules exist for all open ports | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [3.5.3.3.4](chapters/03-network-configuration.md#rec-3-5-3-3-4) | Ensure ip6tables default deny firewall policy | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [3.5.3.3.5](chapters/03-network-configuration.md#rec-3-5-3-3-5) | Ensure ip6tables rules are saved | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [3.5.3.3.6](chapters/03-network-configuration.md#rec-3-5-3-3-6) | Ensure ip6tables is enabled and running | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [3.5.4](chapters/03-network-configuration.md#rec-3-5-4) | Ensure IP tunnels are not configured | Automated |   STIG |
| [4.1.1.1](chapters/04-logging-and-auditing.md#rec-4-1-1-1) | Ensure auditd is installed | Automated |   Level 2 - Server,   Level 2 - Workstation |
| [4.1.1.2](chapters/04-logging-and-auditing.md#rec-4-1-1-2) | Ensure auditd service is enabled and running | Automated |   Level 2 - Server,   Level 2 - Workstation,   STIG |
| [4.1.1.3](chapters/04-logging-and-auditing.md#rec-4-1-1-3) | Ensure auditing for processes that start prior to auditd is enabled | Automated |   Level 2 - Server,   Level 2 - Workstation |
| [4.1.2.1](chapters/04-logging-and-auditing.md#rec-4-1-2-1) | Ensure audit log storage size is configured | Automated |   Level 2 - Server,   Level 2 - Workstation |
| [4.1.2.2](chapters/04-logging-and-auditing.md#rec-4-1-2-2) | Ensure audit logs are not automatically deleted | Automated |   Level 2 - Server,   Level 2 - Workstation |
| [4.1.2.3](chapters/04-logging-and-auditing.md#rec-4-1-2-3) | Ensure audit system is set to single when the disk is full. | Automated |   STIG |
| [4.1.2.4](chapters/04-logging-and-auditing.md#rec-4-1-2-4) | Ensure system notification is sent out when volume is 75% full | Manual |   STIG |
| [4.1.2.5](chapters/04-logging-and-auditing.md#rec-4-1-2-5) | Ensure system is disabled when audit logs are full | Automated |   Level 2 - Server,   Level 2 - Workstation,   STIG |
| [4.1.2.6](chapters/04-logging-and-auditing.md#rec-4-1-2-6) | Ensure audit system action is defined for sending errors | Automated |   STIG |
| [4.1.2.7](chapters/04-logging-and-auditing.md#rec-4-1-2-7) | Ensure audit_backlog_limit is sufficient | Automated |   Level 2 - Server,   Level 2 - Workstation |
| [4.1.2.8](chapters/04-logging-and-auditing.md#rec-4-1-2-8) | Ensure audit logs are stored on a different system. | Manual |   STIG |
| [4.1.2.9](chapters/04-logging-and-auditing.md#rec-4-1-2-9) | Ensure audit logs on separate system are encrypted. | Automated |   STIG |
| [4.1.2.10](chapters/04-logging-and-auditing.md#rec-4-1-2-10) | Ensure the auditing processing failures are handled. | Automated |   STIG |
| [4.1.2.11](chapters/04-logging-and-auditing.md#rec-4-1-2-11) | Ensure off-load of audit logs. | Automated |   STIG |
| [4.1.2.12](chapters/04-logging-and-auditing.md#rec-4-1-2-12) | Ensure action is taken when audisp-remote buffer is full | Automated |   STIG |
| [4.1.2.13](chapters/04-logging-and-auditing.md#rec-4-1-2-13) | Ensure off-loaded audit logs are labeled. | Automated |   STIG |
| [4.1.3.1](chapters/04-logging-and-auditing.md#rec-4-1-3-1) | Ensure events that modify date and time information are collected | Automated |   Level 2 - Server,   Level 2 - Workstation |
| [4.1.3.2](chapters/04-logging-and-auditing.md#rec-4-1-3-2) | Ensure system administrator command executions (sudo) are collected | Automated |   Level 2 - Server,   Level 2 - Workstation |
| [4.1.3.3](chapters/04-logging-and-auditing.md#rec-4-1-3-3) | Ensure session initiation information is collected | Automated |   Level 2 - Server,   Level 2 - Workstation |
| [4.1.3.4](chapters/04-logging-and-auditing.md#rec-4-1-3-4) | Ensure events that modify the system's Mandatory Access Controls are collected | Automated |   Level 2 - Server,   Level 2 - Workstation |
| [4.1.3.5](chapters/04-logging-and-auditing.md#rec-4-1-3-5) | Ensure events that modify the system's network environment are collected | Automated |   Level 2 - Server,   Level 2 - Workstation |
| [4.1.3.6](chapters/04-logging-and-auditing.md#rec-4-1-3-6) | Ensure successful file system mounts are collected | Automated |   Level 2 - Server,   Level 2 - Workstation |
| [4.1.3.7](chapters/04-logging-and-auditing.md#rec-4-1-3-7) | Ensure kernel module loading and unloading is collected | Automated |   Level 2 - Server,   Level 2 - Workstation,   STIG |
| [4.1.3.8](chapters/04-logging-and-auditing.md#rec-4-1-3-8) | Ensure changes to system administration scope (sudoers) is collected | Automated |   Level 2 - Server,   Level 2 - Workstation,   STIG |
| [4.1.3.9](chapters/04-logging-and-auditing.md#rec-4-1-3-9) | Ensure file deletion events by users are collected | Automated |   Level 2 - Server,   Level 2 - Workstation,   STIG |
| [4.1.3.10](chapters/04-logging-and-auditing.md#rec-4-1-3-10) | Ensure use of privileged commands is collected | Automated |   Level 2 - Server,   Level 2 - Workstation,   STIG |
| [4.1.3.11](chapters/04-logging-and-auditing.md#rec-4-1-3-11) | Ensure unsuccessful unauthorized file access attempts are collected | Automated |   Level 2 - Server,   Level 2 - Workstation,   STIG |
| [4.1.3.12](chapters/04-logging-and-auditing.md#rec-4-1-3-12) | Ensure discretionary access control permission modification events are collected | Automated |   Level 2 - Server,   Level 2 - Workstation,   STIG |
| [4.1.3.13](chapters/04-logging-and-auditing.md#rec-4-1-3-13) | Ensure login and logout events are collected | Automated |   Level 2 - Server,   Level 2 - Workstation,   STIG |
| [4.1.3.14](chapters/04-logging-and-auditing.md#rec-4-1-3-14) | Ensure events that modify user/group information are collected | Automated |   Level 2 - Server,   Level 2 - Workstation,   STIG |
| [4.1.3.15](chapters/04-logging-and-auditing.md#rec-4-1-3-15) | Ensure all uses of the passwd command are audited. | Automated |   STIG |
| [4.1.3.16](chapters/04-logging-and-auditing.md#rec-4-1-3-16) | Ensure auditing of the unix_chkpwd command | Automated |   STIG |
| [4.1.3.17](chapters/04-logging-and-auditing.md#rec-4-1-3-17) | Ensure audit of the gpasswd command | Automated |   STIG |
| [4.1.3.18](chapters/04-logging-and-auditing.md#rec-4-1-3-18) | Ensure audit all uses of chage | Automated |   STIG |
| [4.1.3.19](chapters/04-logging-and-auditing.md#rec-4-1-3-19) | Ensure audit all uses of the chsh command. | Automated |   STIG |
| [4.1.3.20](chapters/04-logging-and-auditing.md#rec-4-1-3-20) | Ensure audit the umount command | Automated |   STIG |
| [4.1.3.21](chapters/04-logging-and-auditing.md#rec-4-1-3-21) | Ensure audit of postdrop command | Automated |   STIG |
| [4.1.3.22](chapters/04-logging-and-auditing.md#rec-4-1-3-22) | Ensure audit of postqueue command. | Automated |   STIG |
| [4.1.3.23](chapters/04-logging-and-auditing.md#rec-4-1-3-23) | Ensure audit ssh-keysign command. | Automated |   STIG |
| [4.1.3.24](chapters/04-logging-and-auditing.md#rec-4-1-3-24) | Ensure audit of crontab command | Automated |   STIG |
| [4.1.3.25](chapters/04-logging-and-auditing.md#rec-4-1-3-25) | Ensure audit of kmod command | Automated |   STIG |
| [4.1.3.26](chapters/04-logging-and-auditing.md#rec-4-1-3-26) | Ensure audit of the rmdir syscall | Automated |   STIG |
| [4.1.3.27](chapters/04-logging-and-auditing.md#rec-4-1-3-27) | Ensure audit of unlink syscall | Automated |   STIG |
| [4.1.3.28](chapters/04-logging-and-auditing.md#rec-4-1-3-28) | Ensure audit unlinkat syscall | Automated |   STIG |
| [4.1.3.29](chapters/04-logging-and-auditing.md#rec-4-1-3-29) | Ensure audit pam_timestamp_check command | Automated |   STIG |
| [4.1.3.30](chapters/04-logging-and-auditing.md#rec-4-1-3-30) | Ensure audit of the finit_module syscall | Automated |   STIG |
| [4.1.3.31](chapters/04-logging-and-auditing.md#rec-4-1-3-31) | Ensure audit of the create_module syscall | Automated |   STIG |
| [4.1.3.32](chapters/04-logging-and-auditing.md#rec-4-1-3-32) | Ensure auditing of all privileged functions | Automated |   STIG |
| [4.1.3.33](chapters/04-logging-and-auditing.md#rec-4-1-3-33) | Ensure audit of semanage command | Automated |   STIG |
| [4.1.3.34](chapters/04-logging-and-auditing.md#rec-4-1-3-34) | Ensure audit of the setsebool command. | Automated |   STIG |
| [4.1.3.35](chapters/04-logging-and-auditing.md#rec-4-1-3-35) | Ensure audit of the chcon command | Automated |   STIG |
| [4.1.3.36](chapters/04-logging-and-auditing.md#rec-4-1-3-36) | Ensure audit of the userhelper command | Automated |   STIG |
| [4.1.3.37](chapters/04-logging-and-auditing.md#rec-4-1-3-37) | Ensure audit of the mount command and syscall | Automated |   STIG |
| [4.1.3.38](chapters/04-logging-and-auditing.md#rec-4-1-3-38) | Ensure audit of the su command | Automated |   STIG |
| [4.1.3.39](chapters/04-logging-and-auditing.md#rec-4-1-3-39) | Ensure audit of setfiles command | Automated |   STIG |
| [4.1.3.40](chapters/04-logging-and-auditing.md#rec-4-1-3-40) | Ensure audit all uses of the newgrp command | Automated |   STIG |
| [4.1.3.41](chapters/04-logging-and-auditing.md#rec-4-1-3-41) | Ensure the audit configuration is immutable | Automated |   Level 2 - Server,   Level 2 - Workstation |
| [4.1.4.1](chapters/04-logging-and-auditing.md#rec-4-1-4-1) | Ensure Audit logs are owned by root and mode 0600 or less permissive | Automated |   STIG |
| [4.2.1.1](chapters/04-logging-and-auditing.md#rec-4-2-1-1) | Ensure rsyslog is installed | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [4.2.1.2](chapters/04-logging-and-auditing.md#rec-4-2-1-2) | Ensure rsyslog Service is enabled and running | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [4.2.1.3](chapters/04-logging-and-auditing.md#rec-4-2-1-3) | Ensure rsyslog default file permissions configured | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [4.2.1.4](chapters/04-logging-and-auditing.md#rec-4-2-1-4) | Ensure logging is configured | Manual |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [4.2.1.5](chapters/04-logging-and-auditing.md#rec-4-2-1-5) | Ensure rsyslog is configured to send logs to a remote log host | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [4.2.1.6](chapters/04-logging-and-auditing.md#rec-4-2-1-6) | Ensure remote rsyslog messages are only accepted on designated log hosts. | Manual |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [4.2.2.1](chapters/04-logging-and-auditing.md#rec-4-2-2-1) | Ensure journald is configured to send logs to rsyslog | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [4.2.2.2](chapters/04-logging-and-auditing.md#rec-4-2-2-2) | Ensure journald is configured to compress large log files | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [4.2.2.3](chapters/04-logging-and-auditing.md#rec-4-2-2-3) | Ensure journald is configured to write logfiles to persistent disk | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [4.2.3](chapters/04-logging-and-auditing.md#rec-4-2-3) | Ensure logrotate is configured | Manual |   Level 1 - Server,   Level 1 - Workstation |
| [4.2.4](chapters/04-logging-and-auditing.md#rec-4-2-4) | Ensure permissions on all logfiles are configured | Manual |   Level 1 - Server,   Level 1 - Workstation |
| [5.1.1](chapters/05-access-authentication-and-authorization.md#rec-5-1-1) | Ensure cron daemon is enabled and running | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.1.2](chapters/05-access-authentication-and-authorization.md#rec-5-1-2) | Ensure permissions on /etc/crontab are configured | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.1.3](chapters/05-access-authentication-and-authorization.md#rec-5-1-3) | Ensure permissions on /etc/cron.hourly are configured | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.1.4](chapters/05-access-authentication-and-authorization.md#rec-5-1-4) | Ensure permissions on /etc/cron.daily are configured | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.1.5](chapters/05-access-authentication-and-authorization.md#rec-5-1-5) | Ensure permissions on /etc/cron.weekly are configured | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.1.6](chapters/05-access-authentication-and-authorization.md#rec-5-1-6) | Ensure permissions on /etc/cron.monthly are configured | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.1.7](chapters/05-access-authentication-and-authorization.md#rec-5-1-7) | Ensure permissions on /etc/cron.d are configured | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.1.8](chapters/05-access-authentication-and-authorization.md#rec-5-1-8) | Ensure cron is restricted to authorized users | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [5.1.9](chapters/05-access-authentication-and-authorization.md#rec-5-1-9) | Ensure at is restricted to authorized users | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.2.1](chapters/05-access-authentication-and-authorization.md#rec-5-2-1) | Ensure sudo is installed | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.2.2](chapters/05-access-authentication-and-authorization.md#rec-5-2-2) | Ensure sudo commands use pty | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.2.3](chapters/05-access-authentication-and-authorization.md#rec-5-2-3) | Ensure sudo log file exists | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.2.4](chapters/05-access-authentication-and-authorization.md#rec-5-2-4) | Ensure users must provide password for escalation | Automated |   STIG |
| [5.2.5](chapters/05-access-authentication-and-authorization.md#rec-5-2-5) | Ensure users must re-authenticate for privilege escalation | Automated |   STIG |
| [5.2.6](chapters/05-access-authentication-and-authorization.md#rec-5-2-6) | Ensure the sudoers file restricts sudo access to authorized personnel | Automated |   STIG |
| [5.2.7](chapters/05-access-authentication-and-authorization.md#rec-5-2-7) | Ensure sudo authentication timeout is configured | Automated |   STIG |
| [5.2.8](chapters/05-access-authentication-and-authorization.md#rec-5-2-8) | Ensure users password required for privilege escalation when using sudo | Automated |   STIG |
| [5.3.1](chapters/05-access-authentication-and-authorization.md#rec-5-3-1) | Ensure SSH is installed | Automated |   STIG |
| [5.3.2](chapters/05-access-authentication-and-authorization.md#rec-5-3-2) | Ensure SSH is running | Automated |   STIG |
| [5.3.3](chapters/05-access-authentication-and-authorization.md#rec-5-3-3) | Ensure permissions on /etc/ssh/sshd_config are configured | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.3.4](chapters/05-access-authentication-and-authorization.md#rec-5-3-4) | Ensure permissions on SSH private host key files are configured | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [5.3.5](chapters/05-access-authentication-and-authorization.md#rec-5-3-5) | Ensure permissions on SSH public host key files are configured | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [5.3.6](chapters/05-access-authentication-and-authorization.md#rec-5-3-6) | Ensure SSH access is limited | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.3.7](chapters/05-access-authentication-and-authorization.md#rec-5-3-7) | Ensure SSH LogLevel is appropriate | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.3.8](chapters/05-access-authentication-and-authorization.md#rec-5-3-8) | Ensure SSH X11 forwarding is disabled | Automated |   Level 1 - Workstation,   Level 2 - Server,   STIG |
| [5.3.9](chapters/05-access-authentication-and-authorization.md#rec-5-3-9) | Ensure SSH MaxAuthTries is set to 4 or less | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.3.10](chapters/05-access-authentication-and-authorization.md#rec-5-3-10) | Ensure SSH IgnoreRhosts is enabled | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [5.3.11](chapters/05-access-authentication-and-authorization.md#rec-5-3-11) | Ensure SSH HostbasedAuthentication is disabled | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [5.3.12](chapters/05-access-authentication-and-authorization.md#rec-5-3-12) | Ensure SSH root login is disabled | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.3.13](chapters/05-access-authentication-and-authorization.md#rec-5-3-13) | Ensure SSH PermitEmptyPasswords is disabled | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.3.14](chapters/05-access-authentication-and-authorization.md#rec-5-3-14) | Ensure SSH PermitUserEnvironment is disabled | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [5.3.15](chapters/05-access-authentication-and-authorization.md#rec-5-3-15) | Ensure only strong Ciphers are used | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.3.16](chapters/05-access-authentication-and-authorization.md#rec-5-3-16) | Ensure only FIPS 140-2 ciphers are used for SSH | Automated |   STIG |
| [5.3.17](chapters/05-access-authentication-and-authorization.md#rec-5-3-17) | Ensure only strong MAC algorithms are used | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [5.3.18](chapters/05-access-authentication-and-authorization.md#rec-5-3-18) | Ensure only strong Key Exchange algorithms are used | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.3.19](chapters/05-access-authentication-and-authorization.md#rec-5-3-19) | Ensure SSH Idle Timeout Interval is configured | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [5.3.20](chapters/05-access-authentication-and-authorization.md#rec-5-3-20) | Ensure SSH LoginGraceTime is set to one minute or less | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.3.21](chapters/05-access-authentication-and-authorization.md#rec-5-3-21) | Ensure SSH warning banner is configured | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.3.22](chapters/05-access-authentication-and-authorization.md#rec-5-3-22) | Ensure SSH PAM is enabled | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.3.23](chapters/05-access-authentication-and-authorization.md#rec-5-3-23) | Ensure SSH AllowTcpForwarding is disabled | Automated |   Level 2 - Server,   Level 2 - Workstation |
| [5.3.24](chapters/05-access-authentication-and-authorization.md#rec-5-3-24) | Ensure SSH MaxStartups is configured | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.3.25](chapters/05-access-authentication-and-authorization.md#rec-5-3-25) | Ensure SSH MaxSessions is limited | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.3.26](chapters/05-access-authentication-and-authorization.md#rec-5-3-26) | Ensure RSA rhosts authentication is not allowed | Automated |   STIG |
| [5.3.27](chapters/05-access-authentication-and-authorization.md#rec-5-3-27) | Ensure Printlastlog is enabled | Automated |   STIG |
| [5.3.28](chapters/05-access-authentication-and-authorization.md#rec-5-3-28) | Ensure SSH IgnoreUserKnownHosts is enabled | Automated |   STIG |
| [5.3.29](chapters/05-access-authentication-and-authorization.md#rec-5-3-29) | Ensure SSH Protocol is set to 2 | Automated |   STIG |
| [5.3.30](chapters/05-access-authentication-and-authorization.md#rec-5-3-30) | Ensure SSH does not permit GSSAPI | Automated |   STIG |
| [5.3.31](chapters/05-access-authentication-and-authorization.md#rec-5-3-31) | Ensure SSH does not permit Kerberos authentication | Automated |   STIG |
| [5.3.32](chapters/05-access-authentication-and-authorization.md#rec-5-3-32) | Ensure SSH performs checks of home directory configuration files | Automated |   STIG |
| [5.3.33](chapters/05-access-authentication-and-authorization.md#rec-5-3-33) | Ensure SSH uses privilege separation | Automated |   STIG |
| [5.3.34](chapters/05-access-authentication-and-authorization.md#rec-5-3-34) | Ensure SSH compressions setting is delayed | Automated |   STIG |
| [5.3.35](chapters/05-access-authentication-and-authorization.md#rec-5-3-35) | Ensure SSH X11UseLocalhost is enabled | Automated |   STIG |
| [5.3.36](chapters/05-access-authentication-and-authorization.md#rec-5-3-36) | Ensure no ".shosts" files exist on the system | Manual |   STIG |
| [5.3.37](chapters/05-access-authentication-and-authorization.md#rec-5-3-37) | Ensure no "shosts.equiv" files exist on the system | Manual |   STIG |
| [5.4.1](chapters/05-access-authentication-and-authorization.md#rec-5-4-1) | Ensure password creation requirements are configured | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [5.4.2](chapters/05-access-authentication-and-authorization.md#rec-5-4-2) | Ensure lockout for failed password attempts is configured | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.4.3](chapters/05-access-authentication-and-authorization.md#rec-5-4-3) | Ensure password hashing algorithm is SHA-512 | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [5.4.4](chapters/05-access-authentication-and-authorization.md#rec-5-4-4) | Ensure password reuse is limited | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.4.5](chapters/05-access-authentication-and-authorization.md#rec-5-4-5) | Ensure system-auth is used when changing passwords | Automated |   STIG |
| [5.4.6](chapters/05-access-authentication-and-authorization.md#rec-5-4-6) | Ensure no accounts are configured with blank or null passwords | Automated |   STIG |
| [5.4.7](chapters/05-access-authentication-and-authorization.md#rec-5-4-7) | Ensure minimum and maximum requirements are set for password changes | Automated |   STIG |
| [5.4.8](chapters/05-access-authentication-and-authorization.md#rec-5-4-8) | Ensure date and time of last successful logon | Automated |   STIG |
| [5.4.9](chapters/05-access-authentication-and-authorization.md#rec-5-4-9) | Ensure multifactor authentication for access to privileged accounts | Automated |   STIG |
| [5.4.10](chapters/05-access-authentication-and-authorization.md#rec-5-4-10) | Ensure certificate status checking for PKI authentication | Automated |   STIG |
| [5.4.11](chapters/05-access-authentication-and-authorization.md#rec-5-4-11) | Ensure password prohibited reuse is at a minimum 5 | Automated |   STIG |
| [5.4.12](chapters/05-access-authentication-and-authorization.md#rec-5-4-12) | Ensure accounts lock for a minimum of 15 minutes after three unsuccessful logon attempts within a 15-minute timeframe | Automated |   STIG |
| [5.4.13](chapters/05-access-authentication-and-authorization.md#rec-5-4-13) | Ensure lockout for unsuccessful root logon attempts | Automated |   STIG |
| [5.5.1.1](chapters/05-access-authentication-and-authorization.md#rec-5-5-1-1) | Ensure password expiration is 365 days or less | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.5.1.2](chapters/05-access-authentication-and-authorization.md#rec-5-5-1-2) | Ensure minimum days between password changes is configured | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [5.5.1.3](chapters/05-access-authentication-and-authorization.md#rec-5-5-1-3) | Ensure password expiration warning days is 7 or more | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.5.1.4](chapters/05-access-authentication-and-authorization.md#rec-5-5-1-4) | Ensure inactive password lock is 30 days or less | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.5.1.5](chapters/05-access-authentication-and-authorization.md#rec-5-5-1-5) | Ensure all users last password change date is in the past | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.5.1.6](chapters/05-access-authentication-and-authorization.md#rec-5-5-1-6) | Ensure shadow file is configured to use only encrypted representations of passwords | Automated |   STIG |
| [5.5.1.7](chapters/05-access-authentication-and-authorization.md#rec-5-5-1-7) | Ensure password expiration is 60 Day maximum for new users | Automated |   STIG |
| [5.5.1.8](chapters/05-access-authentication-and-authorization.md#rec-5-5-1-8) | Ensure password expiration is 60 Day maximum for existing passwords | Automated |   STIG |
| [5.5.1.9](chapters/05-access-authentication-and-authorization.md#rec-5-5-1-9) | Ensure inactive password lock is 0 days | Automated |   STIG |
| [5.5.1.10](chapters/05-access-authentication-and-authorization.md#rec-5-5-1-10) | Ensure delay between logon prompts on failure | Automated |   STIG |
| [5.5.2](chapters/05-access-authentication-and-authorization.md#rec-5-5-2) | Ensure system accounts are secured | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.5.3](chapters/05-access-authentication-and-authorization.md#rec-5-5-3) | Ensure default group for the root account is GID 0 | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.5.4](chapters/05-access-authentication-and-authorization.md#rec-5-5-4) | Ensure default user shell timeout is configured | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [5.5.5](chapters/05-access-authentication-and-authorization.md#rec-5-5-5) | Ensure default user umask is configured | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [5.5.6](chapters/05-access-authentication-and-authorization.md#rec-5-5-6) | Ensure user and group account administration utilities are configured to store only encrypted representations of passwords | Automated |   STIG |
| [5.5.7](chapters/05-access-authentication-and-authorization.md#rec-5-5-7) | Ensure multi-factor authentication is enable for users | Automated |   STIG |
| [5.5.8](chapters/05-access-authentication-and-authorization.md#rec-5-5-8) | Ensure Default user umask is 077 | Automated |   STIG |
| [5.5.9](chapters/05-access-authentication-and-authorization.md#rec-5-5-9) | Ensure local interactive user accounts umask is 077 | Automated |   STIG |
| [5.5.10](chapters/05-access-authentication-and-authorization.md#rec-5-5-10) | Ensure upon user creation a home directory is assigned. | Automated |   STIG |
| [5.6](chapters/05-access-authentication-and-authorization.md#rec-5-6) | Ensure root login is restricted to system console | Manual |   Level 1 - Server,   Level 1 - Workstation |
| [5.7](chapters/05-access-authentication-and-authorization.md#rec-5-7) | Ensure access to the su command is restricted | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [6.1.1](chapters/06-system-maintenance.md#rec-6-1-1) | Audit system file permissions | Manual |   Level 2 - Server,   Level 2 - Workstation,   STIG |
| [6.1.2](chapters/06-system-maintenance.md#rec-6-1-2) | Ensure permissions on /etc/passwd are configured | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [6.1.3](chapters/06-system-maintenance.md#rec-6-1-3) | Ensure permissions on /etc/passwd- are configured | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [6.1.4](chapters/06-system-maintenance.md#rec-6-1-4) | Ensure permissions on /etc/shadow are configured | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [6.1.5](chapters/06-system-maintenance.md#rec-6-1-5) | Ensure permissions on /etc/shadow- are configured | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [6.1.6](chapters/06-system-maintenance.md#rec-6-1-6) | Ensure permissions on /etc/gshadow- are configured | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [6.1.7](chapters/06-system-maintenance.md#rec-6-1-7) | Ensure permissions on /etc/gshadow are configured | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [6.1.8](chapters/06-system-maintenance.md#rec-6-1-8) | Ensure permissions on /etc/group are configured | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [6.1.9](chapters/06-system-maintenance.md#rec-6-1-9) | Ensure permissions on /etc/group- are configured | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [6.1.10](chapters/06-system-maintenance.md#rec-6-1-10) | Ensure no world writable files exist | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [6.1.11](chapters/06-system-maintenance.md#rec-6-1-11) | Ensure no unowned files or directories exist | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [6.1.12](chapters/06-system-maintenance.md#rec-6-1-12) | Ensure no ungrouped files or directories exist | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [6.1.13](chapters/06-system-maintenance.md#rec-6-1-13) | Audit SUID executables | Manual |   Level 1 - Server,   Level 1 - Workstation |
| [6.1.14](chapters/06-system-maintenance.md#rec-6-1-14) | Audit SGID executables | Manual |   Level 1 - Server,   Level 1 - Workstation |
| [6.1.15](chapters/06-system-maintenance.md#rec-6-1-15) | Ensure the file permissions ownership and group membership of system files and commands match the vendor values | Manual |   STIG |
| [6.1.16](chapters/06-system-maintenance.md#rec-6-1-16) | Ensure all world-writable directorys are owned by root, sys, bin, or an application User Identifier | Manual |   STIG |
| [6.2.1](chapters/06-system-maintenance.md#rec-6-2-1) | Ensure accounts in /etc/passwd use shadowed passwords | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [6.2.2](chapters/06-system-maintenance.md#rec-6-2-2) | Ensure /etc/shadow password fields are not empty | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [6.2.3](chapters/06-system-maintenance.md#rec-6-2-3) | Ensure all groups in /etc/passwd exist in /etc/group | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [6.2.4](chapters/06-system-maintenance.md#rec-6-2-4) | Ensure shadow group is empty | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [6.2.5](chapters/06-system-maintenance.md#rec-6-2-5) | Ensure no duplicate user names exist | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [6.2.6](chapters/06-system-maintenance.md#rec-6-2-6) | Ensure no duplicate group names exist | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [6.2.7](chapters/06-system-maintenance.md#rec-6-2-7) | Ensure no duplicate UIDs exist | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [6.2.8](chapters/06-system-maintenance.md#rec-6-2-8) | Ensure no duplicate GIDs exist | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [6.2.9](chapters/06-system-maintenance.md#rec-6-2-9) | Ensure root is the only UID 0 account | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [6.2.10](chapters/06-system-maintenance.md#rec-6-2-10) | Ensure root PATH Integrity | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [6.2.11](chapters/06-system-maintenance.md#rec-6-2-11) | Ensure all users' home directories exist | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [6.2.12](chapters/06-system-maintenance.md#rec-6-2-12) | Ensure users own their home directories | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [6.2.13](chapters/06-system-maintenance.md#rec-6-2-13) | Ensure users' home directories permissions are 750 or more restrictive | Automated |   Level 1 - Server,   Level 1 - Workstation,   STIG |
| [6.2.14](chapters/06-system-maintenance.md#rec-6-2-14) | Ensure users' dot files are not group or world writable | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [6.2.15](chapters/06-system-maintenance.md#rec-6-2-15) | Ensure no users have .forward files | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [6.2.16](chapters/06-system-maintenance.md#rec-6-2-16) | Ensure no users have .netrc files | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [6.2.17](chapters/06-system-maintenance.md#rec-6-2-17) | Ensure no users have .rhosts files | Automated |   Level 1 - Server,   Level 1 - Workstation |
| [6.2.18](chapters/06-system-maintenance.md#rec-6-2-18) | Ensure there are no unnecessary accounts | Manual |   STIG |
| [6.2.19](chapters/06-system-maintenance.md#rec-6-2-19) | Ensure all local interactive user home directories are group- owned | Automated |   STIG |
| [6.2.20](chapters/06-system-maintenance.md#rec-6-2-20) | Ensure that all files and directories contained in local interactive user home directories are owned by the user | Automated |   STIG |
| [6.2.21](chapters/06-system-maintenance.md#rec-6-2-21) | Ensure local interactive user is a member of the group owner. | Automated |   STIG |
| [6.2.22](chapters/06-system-maintenance.md#rec-6-2-22) | Ensure users' files and directories within the home directory permissions are 750 or more restrictive | Automated |   STIG |
| [6.2.23](chapters/06-system-maintenance.md#rec-6-2-23) | Ensure local interactive users' dot files for are owned by the user or root. | Automated |   STIG |
| [6.2.24](chapters/06-system-maintenance.md#rec-6-2-24) | Ensure local interactive users' dot files are group-owned by the users group or root. | Automated |   STIG |
| [6.2.25](chapters/06-system-maintenance.md#rec-6-2-25) | Ensure users' dot files have 0740 or less set. | Automated |   STIG |
| [6.2.26](chapters/06-system-maintenance.md#rec-6-2-26) | Ensure local interactive users' dot files executable paths resolve to the users home directory. | Manual |   STIG |
