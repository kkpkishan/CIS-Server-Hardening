# CIS Red Hat Enterprise Linux 8 STIG Benchmark v2.0.0

Source PDF: `CIS_Red_Hat_Enterprise_Linux_8_STIG_Benchmark_v2.0.0.pdf` · released 11-25-2024

| | |
|---|---|
| Recommendations | 556 |
| Automated / Manual | 501 / 55 |
| Level 1 / Level 2 | 231 / 69 |
| Word coverage | 253,459 / 253,459 words of the PDF |
| Validation | **PASS** (0 errors, 0 warnings; see `validation.json`) |
| CIS code that does not run as printed | 3 blocks, corrected copy added next to each |
| Misprinted headings repaired | 0 recommendations |
| In the Summary Table, missing from the PDF body | none |

Machine-readable: `benchmark.json` (all fields, code blocks with roles) · `index.csv`

## Chapters

- [1 Initial Setup (part 1)](chapters/01-initial-setup-part1.md)
- [1 Initial Setup (part 2)](chapters/01-initial-setup-part2.md)
- [2 Services](chapters/02-services.md)
- [3 Network](chapters/03-network.md)
- [4 Host Based Firewall](chapters/04-host-based-firewall.md)
- [5 Access Control (part 1)](chapters/05-access-control-part1.md)
- [5 Access Control (part 2)](chapters/05-access-control-part2.md)
- [6 Logging and Auditing (part 1)](chapters/06-logging-and-auditing-part1.md)
- [6 Logging and Auditing (part 2)](chapters/06-logging-and-auditing-part2.md)
- [7 System Maintenance](chapters/07-system-maintenance.md)

## Target technology

This document provides prescriptive guidance for establishing a secure configuration posture for Red Hat Enterprise Linux 8 systems running on x86_64 platforms. This guide was developed and tested against Red Hat Enterprise Linux 8.10 The guidance within broadly assumes that operations are being performed as the `root` user, and executed under the default Bash version for the applicable distribution. Operations performed using `sudo` instead of the `root` user, or executed under another shell, may produce unexpected results, or fail to make the intended changes to the system. Non-root users may not be able to access certain areas of the system, especially after remediation has been performed. It is advisable to verify `root` users path integrity and the integrity of any programs being run prior to execution of commands and scripts included in this benchmark. The default prompt for the `root` user is `#`, and as such all sample commands will have `#` as an additional indication that it is to be executed as `root`. To obtain the latest version of this guide, please visit http://workbench.cisecurity.org. If you have questions, comments, or have identified ways to improve this guide, please write us at feedback@cisecurity.org.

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
| [1.1.1.1](chapters/01-initial-setup-part1.md#rec-1-1-1-1) | Ensure cramfs kernel module is not available | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [1.1.1.2](chapters/01-initial-setup-part1.md#rec-1-1-1-2) | Ensure freevxfs kernel module is not available | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.1.3](chapters/01-initial-setup-part1.md#rec-1-1-1-3) | Ensure hfs kernel module is not available | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.1.4](chapters/01-initial-setup-part1.md#rec-1-1-1-4) | Ensure hfsplus kernel module is not available | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.1.5](chapters/01-initial-setup-part1.md#rec-1-1-1-5) | Ensure jffs2 kernel module is not available | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.1.6](chapters/01-initial-setup-part1.md#rec-1-1-1-6) | Ensure overlayfs kernel module is not available | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.1.1.7](chapters/01-initial-setup-part1.md#rec-1-1-1-7) | Ensure squashfs kernel module is not available | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.1.1.8](chapters/01-initial-setup-part1.md#rec-1-1-1-8) | Ensure udf kernel module is not available | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.1.1.9](chapters/01-initial-setup-part1.md#rec-1-1-1-9) | Ensure usb-storage kernel module is not available | Automated | Level 1 - Server, Level 2 - Workstation, STIG |
| [1.1.1.10](chapters/01-initial-setup-part1.md#rec-1-1-1-10) | Ensure unused filesystems kernel modules are not available | Manual | Level 1 - Server, Level 1 - Workstation |
| [1.1.1.11](chapters/01-initial-setup-part1.md#rec-1-1-1-11) | Ensure the operating system disables the ability to load the firewire-core kernel module | Automated | STIG |
| [1.1.1.12](chapters/01-initial-setup-part1.md#rec-1-1-1-12) | Ensure a camera is not installed | Automated | STIG |
| [1.1.2.1.1](chapters/01-initial-setup-part1.md#rec-1-1-2-1-1) | Ensure /tmp is a separate partition | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [1.1.2.1.2](chapters/01-initial-setup-part1.md#rec-1-1-2-1-2) | Ensure nodev option set on /tmp partition | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [1.1.2.1.3](chapters/01-initial-setup-part1.md#rec-1-1-2-1-3) | Ensure nosuid option set on /tmp partition | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [1.1.2.1.4](chapters/01-initial-setup-part1.md#rec-1-1-2-1-4) | Ensure noexec option set on /tmp partition | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [1.1.2.2.1](chapters/01-initial-setup-part1.md#rec-1-1-2-2-1) | Ensure /dev/shm is a separate partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.2.2.2](chapters/01-initial-setup-part1.md#rec-1-1-2-2-2) | Ensure nodev option set on /dev/shm partition | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [1.1.2.2.3](chapters/01-initial-setup-part1.md#rec-1-1-2-2-3) | Ensure nosuid option set on /dev/shm partition | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [1.1.2.2.4](chapters/01-initial-setup-part1.md#rec-1-1-2-2-4) | Ensure noexec option set on /dev/shm partition | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [1.1.2.3.1](chapters/01-initial-setup-part1.md#rec-1-1-2-3-1) | Ensure separate partition exists for /home | Automated | Level 2 - Server, Level 2 - Workstation |
| [1.1.2.3.2](chapters/01-initial-setup-part1.md#rec-1-1-2-3-2) | Ensure nodev option set on /home partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.2.3.3](chapters/01-initial-setup-part1.md#rec-1-1-2-3-3) | Ensure nosuid option set on /home partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.2.3.4](chapters/01-initial-setup-part1.md#rec-1-1-2-3-4) | Ensure a separate file system/partition has been created for non-privileged local interactive user home directories | Automated | STIG |
| [1.1.2.3.5](chapters/01-initial-setup-part1.md#rec-1-1-2-3-5) | Ensure file systems that contain user home directories are mounted with the nosuid option | Automated | STIG |
| [1.1.2.3.6](chapters/01-initial-setup-part1.md#rec-1-1-2-3-6) | Ensure file systems that contain user home directories are mounted with the "noexec" option | Automated | STIG |
| [1.1.2.4.1](chapters/01-initial-setup-part1.md#rec-1-1-2-4-1) | Ensure separate partition exists for /var | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [1.1.2.4.2](chapters/01-initial-setup-part1.md#rec-1-1-2-4-2) | Ensure nodev option set on /var partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.2.4.3](chapters/01-initial-setup-part1.md#rec-1-1-2-4-3) | Ensure nosuid option set on /var partition | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.1.2.5.1](chapters/01-initial-setup-part1.md#rec-1-1-2-5-1) | Ensure separate partition exists for /var/tmp | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [1.1.2.5.2](chapters/01-initial-setup-part1.md#rec-1-1-2-5-2) | Ensure nodev option set on /var/tmp partition | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [1.1.2.5.3](chapters/01-initial-setup-part1.md#rec-1-1-2-5-3) | Ensure nosuid option set on /var/tmp partition | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [1.1.2.5.4](chapters/01-initial-setup-part1.md#rec-1-1-2-5-4) | Ensure noexec option set on /var/tmp partition | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [1.1.2.6.1](chapters/01-initial-setup-part1.md#rec-1-1-2-6-1) | Ensure separate partition exists for /var/log | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [1.1.2.6.2](chapters/01-initial-setup-part1.md#rec-1-1-2-6-2) | Ensure nodev option set on /var/log partition | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [1.1.2.6.3](chapters/01-initial-setup-part1.md#rec-1-1-2-6-3) | Ensure nosuid option set on /var/log partition | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [1.1.2.6.4](chapters/01-initial-setup-part1.md#rec-1-1-2-6-4) | Ensure noexec option set on /var/log partition | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [1.1.2.7.1](chapters/01-initial-setup-part1.md#rec-1-1-2-7-1) | Ensure separate partition exists for /var/log/audit | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [1.1.2.7.2](chapters/01-initial-setup-part1.md#rec-1-1-2-7-2) | Ensure nodev option set on /var/log/audit partition | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [1.1.2.7.3](chapters/01-initial-setup-part1.md#rec-1-1-2-7-3) | Ensure nosuid option set on /var/log/audit partition | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [1.1.2.7.4](chapters/01-initial-setup-part1.md#rec-1-1-2-7-4) | Ensure noexec option set on /var/log/audit partition | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [1.1.2.8.1](chapters/01-initial-setup-part1.md#rec-1-1-2-8-1) | Ensure the "/boot" directory is mounted with the "nosuid" option | Automated | STIG |
| [1.1.2.9.1](chapters/01-initial-setup-part1.md#rec-1-1-2-9-1) | Ensure the "/boot/efi" directory is mounted with the "nosuid" option | Automated | STIG |
| [1.1.2.10.1](chapters/01-initial-setup-part1.md#rec-1-1-2-10-1) | Ensure file systems that are being NFS-imported are mounted with the "nodev" option | Automated | STIG |
| [1.1.2.10.2](chapters/01-initial-setup-part1.md#rec-1-1-2-10-2) | Ensure file systems being imported via NFS are mounted with the "nosuid" option | Automated | STIG |
| [1.1.2.10.3](chapters/01-initial-setup-part1.md#rec-1-1-2-10-3) | Ensure file systems being imported via NFS are mounted with the "noexec" option | Automated | STIG |
| [1.1.2.11.1](chapters/01-initial-setup-part1.md#rec-1-1-2-11-1) | Ensure nodev option set on removable media partitions | Manual | Level 1 - Server, Level 1 - Workstation, STIG |
| [1.1.2.11.2](chapters/01-initial-setup-part1.md#rec-1-1-2-11-2) | Ensure nosuid option set on removable media partitions | Manual | Level 1 - Server, Level 1 - Workstation, STIG |
| [1.1.2.11.3](chapters/01-initial-setup-part1.md#rec-1-1-2-11-3) | Ensure noexec option set on removable media partitions | Manual | Level 1 - Server, Level 1 - Workstation, STIG |
| [1.1.2.12](chapters/01-initial-setup-part1.md#rec-1-1-2-12) | Ensure all non-root local partitions are mounted with the "nodev" option | Automated | STIG |
| [1.1.3.1](chapters/01-initial-setup-part1.md#rec-1-1-3-1) | Ensure all information at rest is encrypted | Manual | STIG |
| [1.2.1.1](chapters/01-initial-setup-part1.md#rec-1-2-1-1) | Ensure GPG keys are configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [1.2.1.2](chapters/01-initial-setup-part1.md#rec-1-2-1-2) | Ensure gpgcheck is globally activated | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [1.2.1.3](chapters/01-initial-setup-part1.md#rec-1-2-1-3) | Ensure repo_gpgcheck is globally activated | Manual | Level 2 - Server, Level 2 - Workstation |
| [1.2.1.4](chapters/01-initial-setup-part1.md#rec-1-2-1-4) | Ensure package manager repositories are configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [1.2.1.5](chapters/01-initial-setup-part1.md#rec-1-2-1-5) | Ensure DNF is configured to perform a signature check on local packages | Automated | STIG |
| [1.2.1.6](chapters/01-initial-setup-part1.md#rec-1-2-1-6) | Ensure cryptographic verification of vendor software packages | Manual | STIG |
| [1.2.2.1](chapters/01-initial-setup-part1.md#rec-1-2-2-1) | Ensure updates, patches, and additional security software are installed | Manual | Level 1 - Server, Level 1 - Workstation |
| [1.2.2.2](chapters/01-initial-setup-part1.md#rec-1-2-2-2) | Ensure vendor packaged system security patches and updates are installed | Manual | STIG |
| [1.2.2.3](chapters/01-initial-setup-part1.md#rec-1-2-2-3) | Ensure Operating System is a vendor-supported release | Manual | STIG |
| [1.2.2.4](chapters/01-initial-setup-part1.md#rec-1-2-2-4) | Ensure the operating system removes all software components after updated versions have been installed | Automated | STIG |
| [1.3.1.1](chapters/01-initial-setup-part1.md#rec-1-3-1-1) | Ensure SELinux is installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.3.1.2](chapters/01-initial-setup-part1.md#rec-1-3-1-2) | Ensure SELinux is not disabled in bootloader configuration | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.3.1.3](chapters/01-initial-setup-part1.md#rec-1-3-1-3) | Ensure SELinux policy is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.3.1.4](chapters/01-initial-setup-part1.md#rec-1-3-1-4) | Ensure the SELinux mode is not disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.3.1.5](chapters/01-initial-setup-part1.md#rec-1-3-1-5) | Ensure the SELinux mode is enforcing | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [1.3.1.6](chapters/01-initial-setup-part1.md#rec-1-3-1-6) | Ensure no unconfined services exist | Manual | Level 2 - Server, Level 2 - Workstation |
| [1.3.1.7](chapters/01-initial-setup-part1.md#rec-1-3-1-7) | Ensure the MCS Translation Service (mcstrans) is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.3.1.8](chapters/01-initial-setup-part1.md#rec-1-3-1-8) | Ensure the operating system has the policycoreutils package installed | Automated | STIG |
| [1.3.1.9](chapters/01-initial-setup-part1.md#rec-1-3-1-9) | Ensure SETroubleshoot is not installed | Automated | Level 1 - Server |
| [1.3.1.10](chapters/01-initial-setup-part1.md#rec-1-3-1-10) | Ensure SELinux prevents nonprivileged users from executing privileged functions | Manual | STIG |
| [1.3.1.11](chapters/01-initial-setup-part1.md#rec-1-3-1-11) | Ensure SELinux targeted policy is configured | Manual | STIG |
| [1.4.1](chapters/01-initial-setup-part1.md#rec-1-4-1) | Ensure bootloader password is set | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [1.4.2](chapters/01-initial-setup-part1.md#rec-1-4-2) | Ensure access to bootloader config is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.4.3](chapters/01-initial-setup-part1.md#rec-1-4-3) | Ensure the operating system requires authentication for rescue mode | Automated | STIG |
| [1.4.4](chapters/01-initial-setup-part1.md#rec-1-4-4) | Ensure the operating system requires authentication upon booting into emergency mode | Automated | STIG |
| [1.4.5](chapters/01-initial-setup-part1.md#rec-1-4-5) | Ensure a unique name is set as the superusers account (BIOS) | Automated | STIG |
| [1.4.6](chapters/01-initial-setup-part1.md#rec-1-4-6) | Ensure a unique name is set as the superusers account (UEFI) | Automated | STIG |
| [1.4.7](chapters/01-initial-setup-part1.md#rec-1-4-7) | Ensure the operating system is not configured to reboot the system when Ctrl-Alt-Delete is pressed seven times within two seconds | Automated | STIG |
| [1.4.8](chapters/01-initial-setup-part1.md#rec-1-4-8) | Ensure GRUB 2 is configured to enable page poisoning to mitigate use-after-free vulnerabilities | Automated | STIG |
| [1.4.9](chapters/01-initial-setup-part1.md#rec-1-4-9) | Ensure GRUB 2 is configured to enable poisoning of SLUB/SLAB objects to mitigate use-after-free vulnerabilities | Automated | STIG |
| [1.4.10](chapters/01-initial-setup-part1.md#rec-1-4-10) | Ensure GRUB 2 is configured to disable vsyscalls | Automated | STIG |
| [1.5.1](chapters/01-initial-setup-part2.md#rec-1-5-1) | Ensure address space layout randomization is enabled | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [1.5.2](chapters/01-initial-setup-part2.md#rec-1-5-2) | Ensure ptrace_scope is restricted | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.5.3](chapters/01-initial-setup-part2.md#rec-1-5-3) | Ensure core dump backtraces are disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.5.4](chapters/01-initial-setup-part2.md#rec-1-5-4) | Ensure core dump storage is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.5.5](chapters/01-initial-setup-part2.md#rec-1-5-5) | Ensure the storing of core dumps is disabled | Automated | STIG |
| [1.5.6](chapters/01-initial-setup-part2.md#rec-1-5-6) | Ensure the operating system is not configured to acquire save or process core dumps | Automated | STIG |
| [1.5.7](chapters/01-initial-setup-part2.md#rec-1-5-7) | Ensure kernel core dumps are disabled unless needed | Automated | STIG |
| [1.5.8](chapters/01-initial-setup-part2.md#rec-1-5-8) | Ensure the operating system enables hardening for the BPF JIT | Automated | STIG |
| [1.5.9](chapters/01-initial-setup-part2.md#rec-1-5-9) | Ensure kernel page-table isolation is enabled | Automated | STIG |
| [1.5.10](chapters/01-initial-setup-part2.md#rec-1-5-10) | Ensure the NX (no-execution) bit flag is set on the system | Automated | STIG |
| [1.5.11](chapters/01-initial-setup-part2.md#rec-1-5-11) | Ensure the operating system disables the use of user namespaces | Automated | STIG |
| [1.5.12](chapters/01-initial-setup-part2.md#rec-1-5-12) | Ensure kernel image loading is disabled | Automated | STIG |
| [1.5.13](chapters/01-initial-setup-part2.md#rec-1-5-13) | Ensure the operating system is configured to enable DAC on symlinks | Automated | STIG |
| [1.5.14](chapters/01-initial-setup-part2.md#rec-1-5-14) | Ensure the operating system is configured to boot to the command line | Manual | STIG |
| [1.5.15](chapters/01-initial-setup-part2.md#rec-1-5-15) | Ensure the operating system is configured to enable DAC on hardlinks | Automated | STIG |
| [1.5.16](chapters/01-initial-setup-part2.md#rec-1-5-16) | Ensure the operating system restricts exposed kernel pointer addresses access | Automated | STIG |
| [1.5.17](chapters/01-initial-setup-part2.md#rec-1-5-17) | Ensure the operating system is configured to restrict access to the kernel message buffer | Automated | STIG |
| [1.5.18](chapters/01-initial-setup-part2.md#rec-1-5-18) | Ensure the operating system disables core dumps for all users | Automated | STIG |
| [1.5.19](chapters/01-initial-setup-part2.md#rec-1-5-19) | Ensure the operating system is configured to prevent kernel profiling by unprivileged users | Automated | STIG |
| [1.5.20](chapters/01-initial-setup-part2.md#rec-1-5-20) | Ensure the operating system restricts usage of ptrace to descendant processes | Automated | STIG |
| [1.5.21](chapters/01-initial-setup-part2.md#rec-1-5-21) | Ensure the operating system prevents privilege escalation through the kernel by disabling access to the bpf syscall | Automated | STIG |
| [1.5.22](chapters/01-initial-setup-part2.md#rec-1-5-22) | Ensure the operating system is not configured to reboot the system when Ctrl-Alt-Delete is pressed | Automated | STIG |
| [1.5.23](chapters/01-initial-setup-part2.md#rec-1-5-23) | Ensure the operating system implements the Endpoint Security for Linux Threat Prevention tool | Automated | STIG |
| [1.6.1](chapters/01-initial-setup-part2.md#rec-1-6-1) | Ensure system wide crypto policy is not set to legacy | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.6.2](chapters/01-initial-setup-part2.md#rec-1-6-2) | Ensure system wide crypto policy is not set in sshd configuration | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.6.3](chapters/01-initial-setup-part2.md#rec-1-6-3) | Ensure system wide crypto policy disables sha1 hash and signature support | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.6.4](chapters/01-initial-setup-part2.md#rec-1-6-4) | Ensure system wide crypto policy disables macs less than 128 bits | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.6.5](chapters/01-initial-setup-part2.md#rec-1-6-5) | Ensure system wide crypto policy disables cbc for ssh | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.6.6](chapters/01-initial-setup-part2.md#rec-1-6-6) | Ensure system wide crypto policy disables chacha20- poly1305 for ssh | Manual | Level 1 - Server, Level 1 - Workstation |
| [1.6.7](chapters/01-initial-setup-part2.md#rec-1-6-7) | Ensure system wide crypto policy disables EtM for ssh | Manual | Level 1 - Server, Level 1 - Workstation |
| [1.6.8](chapters/01-initial-setup-part2.md#rec-1-6-8) | Ensure system-wide crypto policy is FIPS | Automated | STIG |
| [1.6.9](chapters/01-initial-setup-part2.md#rec-1-6-9) | Ensure PKI-based authentication has valid certificates | Manual | STIG |
| [1.6.10](chapters/01-initial-setup-part2.md#rec-1-6-10) | Ensure system-wide crypto policies are in effect | Automated | STIG |
| [1.6.11](chapters/01-initial-setup-part2.md#rec-1-6-11) | Ensure the operating system implements certificate status checking for multifactor authentication | Automated | STIG |
| [1.6.12](chapters/01-initial-setup-part2.md#rec-1-6-12) | Ensure the OpenSSL library is configured to use only ciphers employing FIPS 140-2-approved algorithms | Automated | STIG |
| [1.6.13](chapters/01-initial-setup-part2.md#rec-1-6-13) | Ensure the OpenSSL library is configured to use only DoD- approved TLS encryption | Automated | STIG |
| [1.6.14](chapters/01-initial-setup-part2.md#rec-1-6-14) | Ensure the GnuTLS library is configured to only allow DoD- approved SSL/TLS Versions | Automated | STIG |
| [1.7.1](chapters/01-initial-setup-part2.md#rec-1-7-1) | Ensure message of the day is configured properly | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.7.2](chapters/01-initial-setup-part2.md#rec-1-7-2) | Ensure local login warning banner is configured properly | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.7.3](chapters/01-initial-setup-part2.md#rec-1-7-3) | Ensure remote login warning banner is configured properly | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.7.4](chapters/01-initial-setup-part2.md#rec-1-7-4) | Ensure access to /etc/motd is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.7.5](chapters/01-initial-setup-part2.md#rec-1-7-5) | Ensure access to /etc/issue is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.7.6](chapters/01-initial-setup-part2.md#rec-1-7-6) | Ensure access to /etc/issue.net is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.7.7](chapters/01-initial-setup-part2.md#rec-1-7-7) | Ensure the operating system displays the Standard Mandatory DoD Notice and Consent Banner before granting access to the operating system via a command line user logon | Manual | STIG |
| [1.8.1](chapters/01-initial-setup-part2.md#rec-1-8-1) | Ensure GNOME Display Manager is removed | Automated | Level 2 - Server |
| [1.8.2](chapters/01-initial-setup-part2.md#rec-1-8-2) | Ensure GDM login banner is configured | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [1.8.3](chapters/01-initial-setup-part2.md#rec-1-8-3) | Ensure GDM disable-user-list option is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.8.4](chapters/01-initial-setup-part2.md#rec-1-8-4) | Ensure GDM screen locks when the user is idle | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [1.8.5](chapters/01-initial-setup-part2.md#rec-1-8-5) | Ensure GDM screen locks cannot be overridden | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [1.8.6](chapters/01-initial-setup-part2.md#rec-1-8-6) | Ensure GDM automatic mounting of removable media is disabled | Automated | Level 1 - Server, Level 2 - Workstation |
| [1.8.7](chapters/01-initial-setup-part2.md#rec-1-8-7) | Ensure GDM disabling automatic mounting of removable media is not overridden | Automated | Level 1 - Server, Level 2 - Workstation |
| [1.8.8](chapters/01-initial-setup-part2.md#rec-1-8-8) | Ensure the operating system does not allow an unattended or automatic logon to the system via a graphical user interface | Automated | STIG |
| [1.8.9](chapters/01-initial-setup-part2.md#rec-1-8-9) | Ensure GDM autorun-never is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.8.10](chapters/01-initial-setup-part2.md#rec-1-8-10) | Ensure the operating system is not configured to reboot the system when Ctrl-Alt-Delete is pressed when using a graphical user interface | Automated | STIG |
| [1.8.11](chapters/01-initial-setup-part2.md#rec-1-8-11) | Ensure GDM autorun-never is not overridden | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.8.12](chapters/01-initial-setup-part2.md#rec-1-8-12) | Ensure the operating system initiates a session lock a for graphical user interfaces when the screensaver is activated | Automated | STIG |
| [1.8.13](chapters/01-initial-setup-part2.md#rec-1-8-13) | Ensure XDMCP is not enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [1.8.14](chapters/01-initial-setup-part2.md#rec-1-8-14) | Ensure the operating system disables the user logon list for graphical user interfaces | Automated | STIG |
| [1.8.15](chapters/01-initial-setup-part2.md#rec-1-8-15) | Ensure GDM login banner displays the Mandatory DoD Notice and Consent Banner | Manual | STIG |
| [1.8.16](chapters/01-initial-setup-part2.md#rec-1-8-16) | Ensure the operating system prevents users from overriding the session idle-delay setting for the graphical user interface | Automated | STIG |
| [1.8.17](chapters/01-initial-setup-part2.md#rec-1-8-17) | Ensure the operating system prevents users from overriding the screensaver lock-enabled setting for the graphical user interface | Automated | STIG |
| [1.8.18](chapters/01-initial-setup-part2.md#rec-1-8-18) | Ensure the operating system initiates a session lock for all connection types using smartcard when the smartcard is removed | Manual | Level 1 - Server, Level 1 - Workstation, STIG |
| [1.8.19](chapters/01-initial-setup-part2.md#rec-1-8-19) | Ensure the operating system enables a user's session lock until that user re-establishes access | Automated | STIG |
| [1.9](chapters/01-initial-setup-part2.md#rec-1-9) | Ensure the "tmux" package installed | Automated | STIG |
| [1.10](chapters/01-initial-setup-part2.md#rec-1-10) | Ensure the system has the packages required to enable the hardware random number generator entropy gatherer service | Automated | STIG |
| [1.11](chapters/01-initial-setup-part2.md#rec-1-11) | Ensure the mailx package is installed | Automated | STIG |
| [1.12](chapters/01-initial-setup-part2.md#rec-1-12) | Ensure the operating system accepts PIV credentials | Automated | STIG |
| [1.13](chapters/01-initial-setup-part2.md#rec-1-13) | Ensure the operating system has the packages required for multifactor authentication | Automated | STIG |
| [2.1.1](chapters/02-services.md#rec-2-1-1) | Ensure autofs services are not in use | Automated | Level 1 - Server, Level 2 - Workstation, STIG |
| [2.1.2](chapters/02-services.md#rec-2-1-2) | Ensure avahi daemon services are not in use | Automated | Level 1 - Server, Level 2 - Workstation |
| [2.1.3](chapters/02-services.md#rec-2-1-3) | Ensure dhcp server services are not in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.4](chapters/02-services.md#rec-2-1-4) | Ensure dns server services are not in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.5](chapters/02-services.md#rec-2-1-5) | Ensure dnsmasq services are not in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.6](chapters/02-services.md#rec-2-1-6) | Ensure ftp server services are not in use | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [2.1.7](chapters/02-services.md#rec-2-1-7) | Ensure message access server services are not in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.8](chapters/02-services.md#rec-2-1-8) | Ensure network file system services are not in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.9](chapters/02-services.md#rec-2-1-9) | Ensure nis server services are not in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.10](chapters/02-services.md#rec-2-1-10) | Ensure print server services are not in use | Automated | Level 1 - Server |
| [2.1.11](chapters/02-services.md#rec-2-1-11) | Ensure rpcbind services are not in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.12](chapters/02-services.md#rec-2-1-12) | Ensure rsync services are not in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.13](chapters/02-services.md#rec-2-1-13) | Ensure samba file server services are not in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.14](chapters/02-services.md#rec-2-1-14) | Ensure snmp services are not in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.15](chapters/02-services.md#rec-2-1-15) | Ensure telnet server services are not in use | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [2.1.16](chapters/02-services.md#rec-2-1-16) | Ensure tftp server services are not in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.17](chapters/02-services.md#rec-2-1-17) | Ensure web proxy server services are not in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.18](chapters/02-services.md#rec-2-1-18) | Ensure web server services are not in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.19](chapters/02-services.md#rec-2-1-19) | Ensure xinetd services are not in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.20](chapters/02-services.md#rec-2-1-20) | Ensure X window server services are not in use | Automated | Level 2 - Server, STIG |
| [2.1.21](chapters/02-services.md#rec-2-1-21) | Ensure only approved services are listening on a network interface | Manual | Level 1 - Server, Level 1 - Workstation |
| [2.1.22](chapters/02-services.md#rec-2-1-22) | Ensure automated bug reporting tools are not installed | Automated | STIG |
| [2.1.23](chapters/02-services.md#rec-2-1-23) | Ensure mail transfer agents are configured for local-only mode | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.1.24](chapters/02-services.md#rec-2-1-24) | Ensure the sendmail package is not installed | Automated | STIG |
| [2.1.25](chapters/02-services.md#rec-2-1-25) | Ensure the rsh-server package is not installed | Automated | STIG |
| [2.1.26](chapters/02-services.md#rec-2-1-26) | Ensure system daemons are prevented from using Kerberos for authentication | Automated | STIG |
| [2.1.27](chapters/02-services.md#rec-2-1-27) | Ensure the operating system is configured to mask the debug-shell systemd service | Automated | STIG |
| [2.1.28](chapters/02-services.md#rec-2-1-28) | Ensure the gssproxy package has not been installed on the system | Automated | STIG |
| [2.1.29](chapters/02-services.md#rec-2-1-29) | Ensure the iprutils package has not been installed on the system | Automated | STIG |
| [2.1.30](chapters/02-services.md#rec-2-1-30) | Ensure the krb5-server package has not been installed on the system | Automated | STIG |
| [2.1.31](chapters/02-services.md#rec-2-1-31) | Ensure a TFTP server has not been installed on the system | Automated | STIG |
| [2.1.32](chapters/02-services.md#rec-2-1-32) | Ensure the tuned package has not been installed on the system | Automated | STIG |
| [2.1.33](chapters/02-services.md#rec-2-1-33) | Ensure the operating system has enabled the hardware random number generator entropy gatherer service | Automated | STIG |
| [2.1.34](chapters/02-services.md#rec-2-1-34) | Ensure the operating system is configured to prevent unrestricted mail relaying | Automated | STIG |
| [2.1.35](chapters/02-services.md#rec-2-1-35) | Ensure the TFTP daemon is configured to operate in secure mode | Automated | STIG |
| [2.2.1](chapters/02-services.md#rec-2-2-1) | Ensure ftp client is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.2](chapters/02-services.md#rec-2-2-2) | Ensure ldap client is not installed | Automated | Level 2 - Server, Level 2 - Workstation |
| [2.2.3](chapters/02-services.md#rec-2-2-3) | Ensure nis client is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.4](chapters/02-services.md#rec-2-2-4) | Ensure telnet client is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.5](chapters/02-services.md#rec-2-2-5) | Ensure tftp client is not installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.2.6](chapters/02-services.md#rec-2-2-6) | Ensure krb5-workstation is not installed | Automated | STIG |
| [2.3.1](chapters/02-services.md#rec-2-3-1) | Ensure time synchronization is in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.3.2](chapters/02-services.md#rec-2-3-2) | Ensure chrony is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.3.3](chapters/02-services.md#rec-2-3-3) | Ensure chrony is not run as the root user | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.3.4](chapters/02-services.md#rec-2-3-4) | Ensure the operating system is securely comparing internal information system clocks at least every 24 hours with an NTP server | Automated | STIG |
| [2.3.5](chapters/02-services.md#rec-2-3-5) | Ensure the operating system disables network management of the chrony daemon | Automated | STIG |
| [2.3.6](chapters/02-services.md#rec-2-3-6) | Ensure the operating system disables the chrony daemon from acting as a server | Automated | STIG |
| [2.4.1.1](chapters/02-services.md#rec-2-4-1-1) | Ensure cron daemon is enabled and active | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.4.1.2](chapters/02-services.md#rec-2-4-1-2) | Ensure permissions on /etc/crontab are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.4.1.3](chapters/02-services.md#rec-2-4-1-3) | Ensure permissions on /etc/cron.hourly are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.4.1.4](chapters/02-services.md#rec-2-4-1-4) | Ensure permissions on /etc/cron.daily are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.4.1.5](chapters/02-services.md#rec-2-4-1-5) | Ensure permissions on /etc/cron.weekly are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.4.1.6](chapters/02-services.md#rec-2-4-1-6) | Ensure permissions on /etc/cron.monthly are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.4.1.7](chapters/02-services.md#rec-2-4-1-7) | Ensure permissions on /etc/cron.d are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.4.1.8](chapters/02-services.md#rec-2-4-1-8) | Ensure crontab is restricted to authorized users | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.4.2.1](chapters/02-services.md#rec-2-4-2-1) | Ensure at is restricted to authorized users | Automated | Level 1 - Server, Level 1 - Workstation |
| [2.5.1](chapters/02-services.md#rec-2-5-1) | Ensure USBGuard is installed on the operating system | Automated | STIG |
| [2.5.2](chapters/02-services.md#rec-2-5-2) | Ensure USBGuard has a policy configured | Manual | STIG |
| [2.5.3](chapters/02-services.md#rec-2-5-3) | Ensure the operating system enables Linux audit logging of the USBGuard daemon | Automated | STIG |
| [2.5.4](chapters/02-services.md#rec-2-5-4) | Ensure the usbguard service is enabled and active | Automated | STIG |
| [2.6.1](chapters/02-services.md#rec-2-6-1) | Ensure fapolicyd is installed | Automated | STIG |
| [2.6.2](chapters/02-services.md#rec-2-6-2) | Ensure fapolicyd employs a deny-all, permit-by-exception policy | Automated | STIG |
| [2.6.3](chapters/02-services.md#rec-2-6-3) | Ensure fapolicyd is enabled and running | Automated | STIG |
| [3.1.1](chapters/03-network.md#rec-3-1-1) | Ensure IPv6 status is identified | Manual | Level 1 - Server, Level 1 - Workstation |
| [3.1.2](chapters/03-network.md#rec-3-1-2) | Ensure wireless interfaces are disabled | Automated | Level 1 - Server, STIG |
| [3.1.3](chapters/03-network.md#rec-3-1-3) | Ensure bluetooth services are not in use | Automated | Level 1 - Server, Level 2 - Workstation |
| [3.1.4](chapters/03-network.md#rec-3-1-4) | Ensure network interfaces are not in promiscuous mode | Manual | STIG |
| [3.2.1](chapters/03-network.md#rec-3-2-1) | Ensure dccp kernel module is not available | Automated | Level 2 - Server, Level 2 - Workstation |
| [3.2.2](chapters/03-network.md#rec-3-2-2) | Ensure tipc kernel module is not available | Automated | Level 2 - Server, Level 2 - Workstation |
| [3.2.3](chapters/03-network.md#rec-3-2-3) | Ensure rds kernel module is not available | Automated | Level 2 - Server, Level 2 - Workstation |
| [3.2.4](chapters/03-network.md#rec-3-2-4) | Ensure sctp kernel module is not available | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [3.2.5](chapters/03-network.md#rec-3-2-5) | Ensure atm kernel module is not available | Automated | STIG |
| [3.2.6](chapters/03-network.md#rec-3-2-6) | Ensure bluetooth kernel module is not available | Automated | STIG |
| [3.2.7](chapters/03-network.md#rec-3-2-7) | Ensure can kernel module is not available | Automated | STIG |
| [3.3.1](chapters/03-network.md#rec-3-3-1) | Ensure ip forwarding is disabled | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [3.3.2](chapters/03-network.md#rec-3-3-2) | Ensure packet redirect sending is disabled | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [3.3.3](chapters/03-network.md#rec-3-3-3) | Ensure bogus icmp responses are ignored | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.4](chapters/03-network.md#rec-3-3-4) | Ensure broadcast icmp requests are ignored | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [3.3.5](chapters/03-network.md#rec-3-3-5) | Ensure icmp redirects are not accepted | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [3.3.6](chapters/03-network.md#rec-3-3-6) | Ensure secure icmp redirects are not accepted | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.7](chapters/03-network.md#rec-3-3-7) | Ensure reverse path filtering is enabled | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [3.3.8](chapters/03-network.md#rec-3-3-8) | Ensure source routed packets are not accepted | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [3.3.9](chapters/03-network.md#rec-3-3-9) | Ensure suspicious packets are logged | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.10](chapters/03-network.md#rec-3-3-10) | Ensure tcp syn cookies is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [3.3.11](chapters/03-network.md#rec-3-3-11) | Ensure ipv6 router advertisements are not accepted | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [3.3.12](chapters/03-network.md#rec-3-3-12) | Ensure net.ipv4.conf.all.forwarding is disabled | Automated | STIG |
| [3.4](chapters/03-network.md#rec-3-4) | Ensure at least two name servers are configured if using DNS resolution | Automated | STIG |
| [4.1.1.1](chapters/04-host-based-firewall.md#rec-4-1-1-1) | Ensure nftables base chains exist | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.1.1.2](chapters/04-host-based-firewall.md#rec-4-1-1-2) | Ensure host based firewall loopback traffic is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.1.1.3](chapters/04-host-based-firewall.md#rec-4-1-1-3) | Ensure firewalld drops unnecessary services and ports | Manual | Level 1 - Server, Level 1 - Workstation |
| [4.1.1.4](chapters/04-host-based-firewall.md#rec-4-1-1-4) | Ensure nftables established connections are configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [4.1.1.5](chapters/04-host-based-firewall.md#rec-4-1-1-5) | Ensure nftables default deny firewall policy | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.1.2](chapters/04-host-based-firewall.md#rec-4-1-2) | Ensure the firewall is configured to remove unnecessary use of functions, ports, protocols, and/or services | Manual | STIG |
| [4.1.3](chapters/04-host-based-firewall.md#rec-4-1-3) | Ensure firewalld service is enabled and running | Automated | STIG |
| [4.1.4](chapters/04-host-based-firewall.md#rec-4-1-4) | Ensure nftables is installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.1.5](chapters/04-host-based-firewall.md#rec-4-1-5) | Ensure a single firewall configuration utility is in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [4.1.6](chapters/04-host-based-firewall.md#rec-4-1-6) | Ensure "nftables" is configured to allow rate limits on any connection to the system | Automated | STIG |
| [4.1.7](chapters/04-host-based-firewall.md#rec-4-1-7) | Ensure "firewalld" is installed | Automated | STIG |
| [4.1.8](chapters/04-host-based-firewall.md#rec-4-1-8) | Ensure "firewalld" is configured to employ a deny-all, allow- by-exception policy for allowing connections to other systems | Manual | STIG |
| [5.1.1](chapters/05-access-control-part1.md#rec-5-1-1) | Ensure openssh-server is installed | Automated | STIG |
| [5.1.2](chapters/05-access-control-part1.md#rec-5-1-2) | Ensure permissions on /etc/ssh/sshd_config are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.3](chapters/05-access-control-part1.md#rec-5-1-3) | Ensure permissions on SSH private host key files are configured | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [5.1.4](chapters/05-access-control-part1.md#rec-5-1-4) | Ensure permissions on SSH public host key files are configured | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [5.1.5](chapters/05-access-control-part1.md#rec-5-1-5) | Ensure sshd access is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.6](chapters/05-access-control-part1.md#rec-5-1-6) | Ensure sshd Banner is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.7](chapters/05-access-control-part1.md#rec-5-1-7) | Ensure sshd Ciphers are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.8](chapters/05-access-control-part1.md#rec-5-1-8) | Ensure sshd ClientAliveInterval and ClientAliveCountMax are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.9](chapters/05-access-control-part1.md#rec-5-1-9) | Ensure sshd DisableForwarding is enabled | Automated | Level 1 - Workstation, Level 2 - Server |
| [5.1.10](chapters/05-access-control-part1.md#rec-5-1-10) | Ensure sshd GSSAPIAuthentication is disabled | Automated | Level 1 - Workstation, Level 2 - Server, STIG |
| [5.1.11](chapters/05-access-control-part1.md#rec-5-1-11) | Ensure sshd HostbasedAuthentication is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.12](chapters/05-access-control-part1.md#rec-5-1-12) | Ensure sshd IgnoreRhosts is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.13](chapters/05-access-control-part1.md#rec-5-1-13) | Ensure sshd KexAlgorithms is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.14](chapters/05-access-control-part1.md#rec-5-1-14) | Ensure sshd LoginGraceTime is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.15](chapters/05-access-control-part1.md#rec-5-1-15) | Ensure sshd LogLevel is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.16](chapters/05-access-control-part1.md#rec-5-1-16) | Ensure sshd MACs are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.17](chapters/05-access-control-part1.md#rec-5-1-17) | Ensure sshd MaxAuthTries is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.18](chapters/05-access-control-part1.md#rec-5-1-18) | Ensure sshd MaxSessions is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.19](chapters/05-access-control-part1.md#rec-5-1-19) | Ensure sshd MaxStartups is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.20](chapters/05-access-control-part1.md#rec-5-1-20) | Ensure sshd PermitEmptyPasswords is disabled | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [5.1.21](chapters/05-access-control-part1.md#rec-5-1-21) | Ensure sshd PermitRootLogin is disabled | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [5.1.22](chapters/05-access-control-part1.md#rec-5-1-22) | Ensure sshd PermitUserEnvironment is disabled | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [5.1.23](chapters/05-access-control-part1.md#rec-5-1-23) | Ensure sshd UsePAM is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.1.24](chapters/05-access-control-part1.md#rec-5-1-24) | Ensure sshd private key files have a passcode | Manual | STIG |
| [5.1.25](chapters/05-access-control-part1.md#rec-5-1-25) | Ensure sshd X11Forwarding is disabled | Automated | STIG |
| [5.1.26](chapters/05-access-control-part1.md#rec-5-1-26) | Ensure sshd ClientAliveInterval is configured | Automated | STIG |
| [5.1.27](chapters/05-access-control-part1.md#rec-5-1-27) | Ensure sshd ClientAliveCountMax is configured | Automated | STIG |
| [5.1.28](chapters/05-access-control-part1.md#rec-5-1-28) | Ensure the SSH server is configured to use only MACs employing FIPS 140-2-approved algorithms | Automated | STIG |
| [5.1.29](chapters/05-access-control-part1.md#rec-5-1-29) | Ensure the SSH server is configured to use only ciphers employing FIPS 140-2-approved algorithms | Automated | STIG |
| [5.1.30](chapters/05-access-control-part1.md#rec-5-1-30) | Ensure sshd is configured to use only FIPS-validated key exchange algorithms | Automated | STIG |
| [5.1.31](chapters/05-access-control-part1.md#rec-5-1-31) | Ensure the SSH server uses strong entropy | Automated | STIG |
| [5.1.32](chapters/05-access-control-part1.md#rec-5-1-32) | Ensure sshd StrictModes is enabled | Automated | STIG |
| [5.1.33](chapters/05-access-control-part1.md#rec-5-1-33) | Ensure sshd Banner is configured to display the Standard Mandatory DoD Notice and Consent Banner | Manual | STIG |
| [5.1.34](chapters/05-access-control-part1.md#rec-5-1-34) | Ensure sshd IgnoreUserKnownHosts is enabled | Automated | STIG |
| [5.1.35](chapters/05-access-control-part1.md#rec-5-1-35) | Ensure sshd X11UseLocalhost is enabled | Automated | STIG |
| [5.1.36](chapters/05-access-control-part1.md#rec-5-1-36) | Ensure sshd KerberosAuthentication is disabled | Automated | STIG |
| [5.1.37](chapters/05-access-control-part1.md#rec-5-1-37) | Ensure sshd RekeyLimit is configured | Automated | STIG |
| [5.1.38](chapters/05-access-control-part1.md#rec-5-1-38) | Ensure sshd PrintLastLog is enabled | Automated | STIG |
| [5.1.39](chapters/05-access-control-part1.md#rec-5-1-39) | Ensure SSH is loaded and active | Automated | STIG |
| [5.2.1](chapters/05-access-control-part1.md#rec-5-2-1) | Ensure sudo is installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.2](chapters/05-access-control-part1.md#rec-5-2-2) | Ensure the sudoers file has the default include directory | Automated | STIG |
| [5.2.3](chapters/05-access-control-part1.md#rec-5-2-3) | Ensure sudo commands use pty | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.4](chapters/05-access-control-part1.md#rec-5-2-4) | Ensure sudo log file exists | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.5](chapters/05-access-control-part1.md#rec-5-2-5) | Ensure users must provide password for escalation | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [5.2.6](chapters/05-access-control-part1.md#rec-5-2-6) | Ensure the sudoers file restricts sudo access to authorized personnel | Automated | STIG |
| [5.2.7](chapters/05-access-control-part1.md#rec-5-2-7) | Ensure re-authentication for privilege escalation is not disabled globally | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [5.2.8](chapters/05-access-control-part1.md#rec-5-2-8) | Ensure the sudoers security policy is configured to use the invoking user's password for privilege escalation | Automated | STIG |
| [5.2.9](chapters/05-access-control-part1.md#rec-5-2-9) | Ensure sudo timestamp_timeout is configured | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [5.2.10](chapters/05-access-control-part1.md#rec-5-2-10) | Ensure access to the su command is restricted | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.2.11](chapters/05-access-control-part1.md#rec-5-2-11) | Ensure pam_succeed_if does not exist in /etc/pam.d/sudo | Automated | STIG |
| [5.3.1.1](chapters/05-access-control-part2.md#rec-5-3-1-1) | Ensure latest version of pam is installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.1.2](chapters/05-access-control-part2.md#rec-5-3-1-2) | Ensure latest version of authselect is installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.2.1](chapters/05-access-control-part2.md#rec-5-3-2-1) | Ensure active authselect profile includes pam modules | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.2.2](chapters/05-access-control-part2.md#rec-5-3-2-2) | Ensure pam_faillock module is enabled | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [5.3.2.3](chapters/05-access-control-part2.md#rec-5-3-2-3) | Ensure pam_pwquality module is enabled | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [5.3.2.4](chapters/05-access-control-part2.md#rec-5-3-2-4) | Ensure pam_pwhistory module is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.2.5](chapters/05-access-control-part2.md#rec-5-3-2-5) | Ensure pam_unix module is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.3.1.1](chapters/05-access-control-part2.md#rec-5-3-3-1-1) | Ensure password failed attempts lockout is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.3.1.2](chapters/05-access-control-part2.md#rec-5-3-3-1-2) | Ensure password unlock time is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.3.1.3](chapters/05-access-control-part2.md#rec-5-3-3-1-3) | Ensure password failed attempts lockout includes root account | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.3.3.1.4](chapters/05-access-control-part2.md#rec-5-3-3-1-4) | Ensure deny is configured on the pam_faillock module | Automated | STIG |
| [5.3.3.1.5](chapters/05-access-control-part2.md#rec-5-3-3-1-5) | Ensure deny is configured in /etc/security/faillock.conf | Automated | STIG |
| [5.3.3.1.6](chapters/05-access-control-part2.md#rec-5-3-3-1-6) | Ensure fail_interval is configured on the pam_faillock module | Automated | STIG |
| [5.3.3.1.7](chapters/05-access-control-part2.md#rec-5-3-3-1-7) | Ensure fail_interval is configured in /etc/security/faillock.conf | Automated | STIG |
| [5.3.3.1.8](chapters/05-access-control-part2.md#rec-5-3-3-1-8) | Ensure unlock_time is configured on the pam_faillock module | Automated | STIG |
| [5.3.3.1.9](chapters/05-access-control-part2.md#rec-5-3-3-1-9) | Ensure unlock_time is configured in /etc/security/faillock.conf | Automated | STIG |
| [5.3.3.1.10](chapters/05-access-control-part2.md#rec-5-3-3-1-10) | Ensure dir is configured on the pam_faillock module | Automated | STIG |
| [5.3.3.1.11](chapters/05-access-control-part2.md#rec-5-3-3-1-11) | Ensure dir is configured in /etc/security/faillock.conf | Automated | STIG |
| [5.3.3.1.12](chapters/05-access-control-part2.md#rec-5-3-3-1-12) | Ensure silent is set on the pam_faillock module | Automated | STIG |
| [5.3.3.1.13](chapters/05-access-control-part2.md#rec-5-3-3-1-13) | Ensure silent is set in /etc/security/faillock.conf | Automated | STIG |
| [5.3.3.1.14](chapters/05-access-control-part2.md#rec-5-3-3-1-14) | Ensure audit is set on the pam_faillock module | Automated | STIG |
| [5.3.3.1.15](chapters/05-access-control-part2.md#rec-5-3-3-1-15) | Ensure audit is set in /etc/security/faillock.conf | Automated | STIG |
| [5.3.3.1.16](chapters/05-access-control-part2.md#rec-5-3-3-1-16) | Ensure even_deny_root is set on the pam_faillock module | Automated | STIG |
| [5.3.3.1.17](chapters/05-access-control-part2.md#rec-5-3-3-1-17) | Ensure even_deny_root is set in /etc/security/faillock.conf | Automated | STIG |
| [5.3.3.1.18](chapters/05-access-control-part2.md#rec-5-3-3-1-18) | Ensure the use of a non-default faillock tally directory while SELinux enforces a targeted policy | Manual | STIG |
| [5.3.3.1.19](chapters/05-access-control-part2.md#rec-5-3-3-1-19) | Ensure the use of a non-default faillock tally directory on the pam_faillock module while SELinux enforces a targeted policy | Manual | STIG |
| [5.3.3.2.1](chapters/05-access-control-part2.md#rec-5-3-3-2-1) | Ensure password number of changed characters is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.3.2.2](chapters/05-access-control-part2.md#rec-5-3-3-2-2) | Ensure password length is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.3.2.3](chapters/05-access-control-part2.md#rec-5-3-3-2-3) | Ensure password complexity is configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [5.3.3.2.4](chapters/05-access-control-part2.md#rec-5-3-3-2-4) | Ensure password same consecutive characters is configured | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [5.3.3.2.5](chapters/05-access-control-part2.md#rec-5-3-3-2-5) | Ensure password maximum sequential characters is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.3.2.6](chapters/05-access-control-part2.md#rec-5-3-3-2-6) | Ensure password dictionary check is enabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.3.2.7](chapters/05-access-control-part2.md#rec-5-3-3-2-7) | Ensure password quality is enforced for the root user | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.3.2.8](chapters/05-access-control-part2.md#rec-5-3-3-2-8) | Ensure the operating system enforces a minimum 15- character password length | Automated | STIG |
| [5.3.3.2.9](chapters/05-access-control-part2.md#rec-5-3-3-2-9) | Ensure ucredit is configured in /etc/security/pwquality.conf | Automated | STIG |
| [5.3.3.2.10](chapters/05-access-control-part2.md#rec-5-3-3-2-10) | Ensure lcredit is configured in /etc/security/pwquality.conf | Automated | STIG |
| [5.3.3.2.11](chapters/05-access-control-part2.md#rec-5-3-3-2-11) | Ensure dcredit is configured in /etc/security/pwquality.conf | Automated | STIG |
| [5.3.3.2.12](chapters/05-access-control-part2.md#rec-5-3-3-2-12) | Ensure ocredit is configured in /etc/security/pwquality.conf | Automated | STIG |
| [5.3.3.2.13](chapters/05-access-control-part2.md#rec-5-3-3-2-13) | Ensure maxclassrepeat is configured in /etc/security/pwquality.conf | Automated | STIG |
| [5.3.3.2.14](chapters/05-access-control-part2.md#rec-5-3-3-2-14) | Ensure minclass is configured in /etc/security/pwquality.conf | Automated | STIG |
| [5.3.3.2.15](chapters/05-access-control-part2.md#rec-5-3-3-2-15) | Ensure difok is configured in /etc/security/pwquality.conf | Automated | STIG |
| [5.3.3.2.16](chapters/05-access-control-part2.md#rec-5-3-3-2-16) | Ensure dictcheck is configured | Automated | STIG |
| [5.3.3.2.17](chapters/05-access-control-part2.md#rec-5-3-3-2-17) | Ensure retry is configured on the pam_pwquality module in /etc/pam.d/system-auth | Automated | STIG |
| [5.3.3.2.18](chapters/05-access-control-part2.md#rec-5-3-3-2-18) | Ensure retry is configured on the pam_pwquality module in /etc/pam.d/password-auth | Automated | STIG |
| [5.3.3.2.19](chapters/05-access-control-part2.md#rec-5-3-3-2-19) | Ensure retry is configured in /etc/security/pwquality.conf | Automated | STIG |
| [5.3.3.3.1](chapters/05-access-control-part2.md#rec-5-3-3-3-1) | Ensure password history remember is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.3.3.2](chapters/05-access-control-part2.md#rec-5-3-3-3-2) | Ensure password history is enforced for the root user | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.3.3.3](chapters/05-access-control-part2.md#rec-5-3-3-3-3) | Ensure pam_pwhistory includes use_authtok | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.3.3.4](chapters/05-access-control-part2.md#rec-5-3-3-3-4) | Ensure remember is configured on the pam_pwhistory module in /etc/pam.d/password-auth | Automated | STIG |
| [5.3.3.3.5](chapters/05-access-control-part2.md#rec-5-3-3-3-5) | Ensure remember is configured on the pam_pwhistory module in /etc/pam.d/system-auth | Automated | STIG |
| [5.3.3.4.1](chapters/05-access-control-part2.md#rec-5-3-3-4-1) | Ensure pam_unix does not include nullok | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [5.3.3.4.2](chapters/05-access-control-part2.md#rec-5-3-3-4-2) | Ensure pam_unix does not include remember | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.3.4.3](chapters/05-access-control-part2.md#rec-5-3-3-4-3) | Ensure pam_unix includes a strong password hashing algorithm | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.3.4.4](chapters/05-access-control-part2.md#rec-5-3-3-4-4) | Ensure pam_unix includes use_authtok | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.3.3.4.5](chapters/05-access-control-part2.md#rec-5-3-3-4-5) | Ensure pam_unix includes a FIPS 140-2 approved hashing algorithm | Automated | STIG |
| [5.3.3.5.1](chapters/05-access-control-part2.md#rec-5-3-3-5-1) | Ensure the date and time of the last successful account logon upon logon is displayed | Automated | STIG |
| [5.3.3.6.1](chapters/05-access-control-part2.md#rec-5-3-3-6-1) | Ensure the operating system uses multifactor authentication for local access to accounts | Automated | STIG |
| [5.3.3.6.2](chapters/05-access-control-part2.md#rec-5-3-3-6-2) | Ensure SSSD prohibits the use of cached authentications after one day | Automated | STIG |
| [5.3.3.6.3](chapters/05-access-control-part2.md#rec-5-3-3-6-3) | Ensure the certificate of the user or group is mapped to the corresponding user or group in the "sssd.conf" file | Manual | STIG |
| [5.4.1.1](chapters/05-access-control-part2.md#rec-5-4-1-1) | Ensure password expiration is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.1.2](chapters/05-access-control-part2.md#rec-5-4-1-2) | Ensure minimum password days is configured | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [5.4.1.3](chapters/05-access-control-part2.md#rec-5-4-1-3) | Ensure password expiration warning days is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.1.4](chapters/05-access-control-part2.md#rec-5-4-1-4) | Ensure strong password hashing algorithm is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.1.5](chapters/05-access-control-part2.md#rec-5-4-1-5) | Ensure inactive password lock is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.1.6](chapters/05-access-control-part2.md#rec-5-4-1-6) | Ensure all users last password change date is in the past | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.1.7](chapters/05-access-control-part2.md#rec-5-4-1-7) | Ensure passwords use FIPS 140-2 approved cryptographic hashing algorithm | Automated | STIG |
| [5.4.1.8](chapters/05-access-control-part2.md#rec-5-4-1-8) | Ensure minimum number of hashing rounds is configured | Automated | STIG |
| [5.4.1.9](chapters/05-access-control-part2.md#rec-5-4-1-9) | Ensure existing passwords use FIPS 140-2 approved cryptographic hashing algorithm | Automated | STIG |
| [5.4.1.10](chapters/05-access-control-part2.md#rec-5-4-1-10) | Ensure temporary accounts have been provisioned with an expiration date of 72 hours | Manual | STIG |
| [5.4.1.11](chapters/05-access-control-part2.md#rec-5-4-1-11) | Ensure fail_delay is configured | Automated | STIG |
| [5.4.1.12](chapters/05-access-control-part2.md#rec-5-4-1-12) | Ensure pass_min_len is configured | Automated | STIG |
| [5.4.1.13](chapters/05-access-control-part2.md#rec-5-4-1-13) | Ensure the maximum time period for existing passwords is restricted to 60 days | Automated | STIG |
| [5.4.2.1](chapters/05-access-control-part2.md#rec-5-4-2-1) | Ensure root is the only UID 0 account | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [5.4.2.2](chapters/05-access-control-part2.md#rec-5-4-2-2) | Ensure root is the only GID 0 account | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.2.3](chapters/05-access-control-part2.md#rec-5-4-2-3) | Ensure group root is the only GID 0 group | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.2.4](chapters/05-access-control-part2.md#rec-5-4-2-4) | Ensure root account access is controlled | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.2.5](chapters/05-access-control-part2.md#rec-5-4-2-5) | Ensure root path integrity | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.2.6](chapters/05-access-control-part2.md#rec-5-4-2-6) | Ensure root user umask is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.2.7](chapters/05-access-control-part2.md#rec-5-4-2-7) | Ensure system accounts do not have a valid login shell | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.2.8](chapters/05-access-control-part2.md#rec-5-4-2-8) | Ensure accounts without a valid login shell are locked | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.2.9](chapters/05-access-control-part2.md#rec-5-4-2-9) | Ensure all accounts on the system are assigned to an active system, application, or user account | Manual | STIG |
| [5.4.3.1](chapters/05-access-control-part2.md#rec-5-4-3-1) | Ensure nologin is not listed in /etc/shells | Automated | Level 2 - Server, Level 2 - Workstation |
| [5.4.3.2](chapters/05-access-control-part2.md#rec-5-4-3-2) | Ensure default user shell timeout is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.3.3](chapters/05-access-control-part2.md#rec-5-4-3-3) | Ensure default user umask is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [5.4.3.4](chapters/05-access-control-part2.md#rec-5-4-3-4) | Ensure emergency accounts have been provisioned with an expiration date of 72 hours | Manual | STIG |
| [5.4.3.5](chapters/05-access-control-part2.md#rec-5-4-3-5) | Ensure the account identifiers (individuals, groups, roles, and devices) are disabled after 35 days of inactivity | Automated | STIG |
| [5.4.3.6](chapters/05-access-control-part2.md#rec-5-4-3-6) | Ensure the operating system defines default permissions for all authenticated users in such a way that the user can only read and modify their own files | Automated | STIG |
| [5.4.3.7](chapters/05-access-control-part2.md#rec-5-4-3-7) | Ensure the operating system enforces a 60-day maximum password lifetime for new user accounts | Automated | STIG |
| [5.4.3.8](chapters/05-access-control-part2.md#rec-5-4-3-8) | Ensure the umask default for installed shells is "077" | Automated | STIG |
| [5.4.3.9](chapters/05-access-control-part2.md#rec-5-4-3-9) | Ensure the default umask for all local interactive users is "077" | Manual | STIG |
| [5.4.3.10](chapters/05-access-control-part2.md#rec-5-4-3-10) | Ensure the operating system initiates a session lock after 15 minutes of inactivity | Automated | STIG |
| [5.4.3.11](chapters/05-access-control-part2.md#rec-5-4-3-11) | Ensure the operating system prevents users from disabling the tmux terminal multiplexer | Automated | STIG |
| [5.4.3.12](chapters/05-access-control-part2.md#rec-5-4-3-12) | Ensure the operating system's shell initialization file is configured to start each shell with the tmux terminal multiplexer | Automated | STIG |
| [5.4.3.13](chapters/05-access-control-part2.md#rec-5-4-3-13) | Ensure the operating system enables the user to initiate a session lock | Automated | STIG |
| [5.4.3.14](chapters/05-access-control-part2.md#rec-5-4-3-14) | Ensure the number of concurrent sessions is configured | Automated | STIG |
| [5.4.3.15](chapters/05-access-control-part2.md#rec-5-4-3-15) | Ensure all local interactive users are assigned a home directory upon creation | Automated | STIG |
| [5.4.3.16](chapters/05-access-control-part2.md#rec-5-4-3-16) | Ensure StopIdleSessionSec is configured | Automated | STIG |
| [6.1.1](chapters/06-logging-and-auditing-part1.md#rec-6-1-1) | Ensure AIDE is installed | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [6.1.2](chapters/06-logging-and-auditing-part1.md#rec-6-1-2) | Ensure filesystem integrity is regularly checked | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [6.1.3](chapters/06-logging-and-auditing-part1.md#rec-6-1-3) | Ensure cryptographic mechanisms are used to protect the integrity of audit tools | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.1.4](chapters/06-logging-and-auditing-part1.md#rec-6-1-4) | Ensure AIDE is configured to use cryptographic mechanisms to protect the integrity of audit tools | Automated | STIG |
| [6.1.5](chapters/06-logging-and-auditing-part1.md#rec-6-1-5) | Ensure the file integrity tool is configured to verify ACLs | Manual | STIG |
| [6.1.6](chapters/06-logging-and-auditing-part1.md#rec-6-1-6) | Ensure the file integrity tool is configured to verify extended attributes | Manual | STIG |
| [6.2.1.1.1](chapters/06-logging-and-auditing-part1.md#rec-6-2-1-1-1) | Ensure journald service is enabled and active | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.1.1.2](chapters/06-logging-and-auditing-part1.md#rec-6-2-1-1-2) | Ensure journald log file access is configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [6.2.1.1.3](chapters/06-logging-and-auditing-part1.md#rec-6-2-1-1-3) | Ensure journald log file rotation is configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [6.2.1.1.4](chapters/06-logging-and-auditing-part1.md#rec-6-2-1-1-4) | Ensure journald ForwardToSyslog is disabled | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.1.1.5](chapters/06-logging-and-auditing-part1.md#rec-6-2-1-1-5) | Ensure journald Storage is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.1.1.6](chapters/06-logging-and-auditing-part1.md#rec-6-2-1-1-6) | Ensure journald Compress is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.1.2.1](chapters/06-logging-and-auditing-part1.md#rec-6-2-1-2-1) | Ensure systemd-journal-remote is installed | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.1.2.2](chapters/06-logging-and-auditing-part1.md#rec-6-2-1-2-2) | Ensure systemd-journal-remote authentication is configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [6.2.1.2.3](chapters/06-logging-and-auditing-part1.md#rec-6-2-1-2-3) | Ensure systemd-journal-upload is enabled and active | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.1.2.4](chapters/06-logging-and-auditing-part1.md#rec-6-2-1-2-4) | Ensure systemd-journal-remote service is not in use | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.2.1](chapters/06-logging-and-auditing-part1.md#rec-6-2-2-1) | Ensure rsyslog is installed | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [6.2.2.2](chapters/06-logging-and-auditing-part1.md#rec-6-2-2-2) | Ensure rsyslog service is enabled and active | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.2.3](chapters/06-logging-and-auditing-part1.md#rec-6-2-2-3) | Ensure all remote access methods are monitored | Automated | STIG |
| [6.2.2.4](chapters/06-logging-and-auditing-part1.md#rec-6-2-2-4) | Ensure journald is configured to send logs to rsyslog | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.2.5](chapters/06-logging-and-auditing-part1.md#rec-6-2-2-5) | Ensure rsyslog log file creation mode is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.2.6](chapters/06-logging-and-auditing-part1.md#rec-6-2-2-6) | Ensure rsyslog logging is configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [6.2.2.7](chapters/06-logging-and-auditing-part1.md#rec-6-2-2-7) | Ensure rsyslog is configured to send logs to a remote log host | Manual | Level 1 - Server, Level 1 - Workstation |
| [6.2.2.8](chapters/06-logging-and-auditing-part1.md#rec-6-2-2-8) | Ensure rsyslog is not configured to receive logs from a remote client | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.2.9](chapters/06-logging-and-auditing-part1.md#rec-6-2-2-9) | Ensure logrotate is configured | Manual | Level 1 - Server, Level 1 - Workstation |
| [6.2.2.10](chapters/06-logging-and-auditing-part1.md#rec-6-2-2-10) | Ensure rsyslog is configured to log cron events | Automated | STIG |
| [6.2.2.11](chapters/06-logging-and-auditing-part1.md#rec-6-2-2-11) | Ensure the rsyslog service is enabled and active | Automated | STIG |
| [6.2.2.12](chapters/06-logging-and-auditing-part1.md#rec-6-2-2-12) | Ensure the operating system has the packages required for encrypting offloaded audit logs | Automated | STIG |
| [6.2.2.13](chapters/06-logging-and-auditing-part1.md#rec-6-2-2-13) | Ensure the operating system authenticates the remote logging server for off-loading audit logs | Automated | STIG |
| [6.2.2.14](chapters/06-logging-and-auditing-part1.md#rec-6-2-2-14) | Ensure the operating system encrypts audit records off- loaded onto a different system or media from the system being audited | Automated | STIG |
| [6.2.2.15](chapters/06-logging-and-auditing-part1.md#rec-6-2-2-15) | Ensure the audit system off-loads audit records onto a different system or media from the system being audited | Automated | STIG |
| [6.2.3.1](chapters/06-logging-and-auditing-part1.md#rec-6-2-3-1) | Ensure access to all logfiles has been configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [6.2.3.2](chapters/06-logging-and-auditing-part1.md#rec-6-2-3-2) | Ensure /var/log/messages mode is configured | Automated | STIG |
| [6.2.3.3](chapters/06-logging-and-auditing-part1.md#rec-6-2-3-3) | Ensure /var/log/messages owner is configured | Automated | STIG |
| [6.2.3.4](chapters/06-logging-and-auditing-part1.md#rec-6-2-3-4) | Ensure /var/log/messages group owner is configured | Automated | STIG |
| [6.2.3.5](chapters/06-logging-and-auditing-part1.md#rec-6-2-3-5) | Ensure /var/log is mode is configured | Automated | STIG |
| [6.2.3.6](chapters/06-logging-and-auditing-part1.md#rec-6-2-3-6) | Ensure /var/log owner is configured | Automated | STIG |
| [6.2.3.7](chapters/06-logging-and-auditing-part1.md#rec-6-2-3-7) | Ensure /var/log group owner is configured | Automated | STIG |
| [6.2.3.8](chapters/06-logging-and-auditing-part1.md#rec-6-2-3-8) | Ensure administrators are notified if an audit processing failure occurs by modifying /etc/aliases | Automated | STIG |
| [6.3.1.1](chapters/06-logging-and-auditing-part2.md#rec-6-3-1-1) | Ensure auditd packages are installed | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [6.3.1.2](chapters/06-logging-and-auditing-part2.md#rec-6-3-1-2) | Ensure auditing for processes that start prior to auditd is enabled | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [6.3.1.3](chapters/06-logging-and-auditing-part2.md#rec-6-3-1-3) | Ensure audit_backlog_limit is sufficient | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.3.1.4](chapters/06-logging-and-auditing-part2.md#rec-6-3-1-4) | Ensure auditd service is enabled and active | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [6.3.1.5](chapters/06-logging-and-auditing-part2.md#rec-6-3-1-5) | Ensure the operating system allocates a sufficient audit_backlog_limit to capture processes that start prior to the audit daemon | Automated | STIG |
| [6.3.1.6](chapters/06-logging-and-auditing-part2.md#rec-6-3-1-6) | Ensure the operating system's audit daemon is configured to include local events | Automated | STIG |
| [6.3.1.7](chapters/06-logging-and-auditing-part2.md#rec-6-3-1-7) | Ensure the operating system's audit daemon is configured to label all off-loaded audit logs | Automated | STIG |
| [6.3.1.8](chapters/06-logging-and-auditing-part2.md#rec-6-3-1-8) | Ensure the operating system's audit daemon is configured to resolve audit information before writing to disk | Automated | STIG |
| [6.3.2.1](chapters/06-logging-and-auditing-part2.md#rec-6-3-2-1) | Ensure audit log storage size is configured | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.3.2.2](chapters/06-logging-and-auditing-part2.md#rec-6-3-2-2) | Ensure audit logs are not automatically deleted | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.3.2.3](chapters/06-logging-and-auditing-part2.md#rec-6-3-2-3) | Ensure system is disabled when audit logs are full | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [6.3.2.4](chapters/06-logging-and-auditing-part2.md#rec-6-3-2-4) | Ensure system warns when audit logs are low on space | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.3.2.5](chapters/06-logging-and-auditing-part2.md#rec-6-3-2-5) | Ensure the operating system allocates audit record storage capacity | Manual | STIG |
| [6.3.2.6](chapters/06-logging-and-auditing-part2.md#rec-6-3-2-6) | Ensure the SA and ISSO are notified in the event of an audit processing failure | Automated | STIG |
| [6.3.2.7](chapters/06-logging-and-auditing-part2.md#rec-6-3-2-7) | Ensure the operating system notifies the SA and ISSO when allocated audit record storage volume reaches 75 percent | Automated | STIG |
| [6.3.2.8](chapters/06-logging-and-auditing-part2.md#rec-6-3-2-8) | Ensure the operating system takes action when allocated audit record storage volume reaches 75 percent of the repository maximum audit record storage capacity | Automated | STIG |
| [6.3.2.9](chapters/06-logging-and-auditing-part2.md#rec-6-3-2-9) | Ensure the audit system is configured to take an appropriate action when the internal event queue is full | Automated | STIG |
| [6.3.3.1](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-1) | Ensure changes to system administration scope (sudoers) is collected | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [6.3.3.2](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-2) | Ensure actions as another user are always logged | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [6.3.3.3](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-3) | Ensure events that modify the sudo log file are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.3.3.4](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-4) | Ensure events that modify date and time information are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.3.3.5](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-5) | Ensure events that modify the system's network environment are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.3.3.6](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-6) | Ensure use of privileged commands are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.3.3.7](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-7) | Ensure unsuccessful file access attempts are collected | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [6.3.3.8](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-8) | Ensure events that modify user/group information are collected | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [6.3.3.9](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-9) | Ensure discretionary access control permission modification events are collected | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [6.3.3.10](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-10) | Ensure successful file system mounts are collected | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [6.3.3.11](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-11) | Ensure session initiation information is collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.3.3.12](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-12) | Ensure login and logout events are collected | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [6.3.3.13](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-13) | Ensure file deletion events by users are collected | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [6.3.3.14](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-14) | Ensure events that modify the system's Mandatory Access Controls are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.3.3.15](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-15) | Ensure successful and unsuccessful attempts to use the chcon command are collected | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [6.3.3.16](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-16) | Ensure successful and unsuccessful attempts to use the setfacl command are collected | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.3.3.17](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-17) | Ensure successful and unsuccessful attempts to use the chacl command are collected | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [6.3.3.18](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-18) | Ensure successful and unsuccessful attempts to use the usermod command are collected | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [6.3.3.19](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-19) | Ensure kernel module loading unloading and modification is collected | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [6.3.3.20](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-20) | Ensure the audit configuration is immutable | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [6.3.3.21](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-21) | Ensure the running and on disk configuration is the same | Manual | Level 2 - Server, Level 2 - Workstation |
| [6.3.3.22](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-22) | Ensure successful and unsuccessful attempts to use the su command are collected | Automated | STIG |
| [6.3.3.23](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-23) | Ensure successful and unsuccessful attempts to use the sudo command are collected | Automated | STIG |
| [6.3.3.24](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-24) | Ensure successful and unsuccessful attempts to use the chsh command are collected | Automated | STIG |
| [6.3.3.25](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-25) | Ensure successful and unsuccessful attempts to use the crontab command are collected | Automated | STIG |
| [6.3.3.26](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-26) | Ensure successful and unsuccessful attempts to use the gpasswd command are collected | Automated | STIG |
| [6.3.3.27](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-27) | Ensure successful and unsuccessful attempts to use the newgrp command are collected | Automated | STIG |
| [6.3.3.28](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-28) | Ensure successful and unsuccessful attempts to use the pam_timestamp_check command are collected | Automated | STIG |
| [6.3.3.29](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-29) | Ensure successful and unsuccessful attempts to use the ssh-keysign command are collected | Automated | STIG |
| [6.3.3.30](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-30) | Ensure successful and unsuccessful attempts to use the unix_chkpwd command are collected | Automated | STIG |
| [6.3.3.31](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-31) | Ensure successful and unsuccessful attempts to use the setsebool command are collected | Automated | STIG |
| [6.3.3.32](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-32) | Ensure successful and unsuccessful attempts to use the userhelper command are collected | Automated | STIG |
| [6.3.3.33](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-33) | Ensure successful and unsuccessful attempts to use the setfiles command are collected | Automated | STIG |
| [6.3.3.34](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-34) | Ensure successful and unsuccessful attempts to use the semanage command are collected | Automated | STIG |
| [6.3.3.35](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-35) | Ensure successful and unsuccessful attempts to use the postqueue command are collected | Automated | STIG |
| [6.3.3.36](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-36) | Ensure successful and unsuccessful attempts to use the postdrop command are collected | Automated | STIG |
| [6.3.3.37](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-37) | Ensure successful and unsuccessful attempts to use the unix_update command are collected | Automated | STIG |
| [6.3.3.38](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-38) | Ensure successful and unsuccessful attempts to use the umount command are collected | Automated | STIG |
| [6.3.3.39](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-39) | Ensure successful and unsuccessful attempts to use the mount command are collected | Automated | STIG |
| [6.3.3.40](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-40) | Ensure successful and unsuccessful attempts to use the ssh-agent command are collected | Automated | STIG |
| [6.3.3.41](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-41) | Ensure successful and unsuccessful attempts to use the passwd command are collected | Automated | STIG |
| [6.3.3.42](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-42) | Ensure successful and unsuccessful attempts to use the chage command are collected | Automated | STIG |
| [6.3.3.43](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-43) | Ensure the audit system prevents unauthorized changes to logon UIDs | Automated | STIG |
| [6.3.3.44](chapters/06-logging-and-auditing-part2.md#rec-6-3-3-44) | Ensure successful and unsuccessful modifications to the faillock file are collected | Automated | STIG |
| [6.3.4.1](chapters/06-logging-and-auditing-part2.md#rec-6-3-4-1) | Ensure the audit log file directory mode is configured | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.3.4.2](chapters/06-logging-and-auditing-part2.md#rec-6-3-4-2) | Ensure audit log files mode is configured | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.3.4.3](chapters/06-logging-and-auditing-part2.md#rec-6-3-4-3) | Ensure audit log files owner is configured | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [6.3.4.4](chapters/06-logging-and-auditing-part2.md#rec-6-3-4-4) | Ensure audit log files group owner is configured | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.3.4.5](chapters/06-logging-and-auditing-part2.md#rec-6-3-4-5) | Ensure audit configuration files mode is configured | Automated | Level 2 - Server, Level 2 - Workstation, STIG |
| [6.3.4.6](chapters/06-logging-and-auditing-part2.md#rec-6-3-4-6) | Ensure audit configuration files owner is configured | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.3.4.7](chapters/06-logging-and-auditing-part2.md#rec-6-3-4-7) | Ensure audit configuration files group owner is configured | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.3.4.8](chapters/06-logging-and-auditing-part2.md#rec-6-3-4-8) | Ensure audit tools mode is configured | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.3.4.9](chapters/06-logging-and-auditing-part2.md#rec-6-3-4-9) | Ensure audit tools owner is configured | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.3.4.10](chapters/06-logging-and-auditing-part2.md#rec-6-3-4-10) | Ensure audit tools group owner is configured | Automated | Level 2 - Server, Level 2 - Workstation |
| [6.3.4.11](chapters/06-logging-and-auditing-part2.md#rec-6-3-4-11) | Ensure the audit logs are group-owned by root | Automated | STIG |
| [6.3.4.12](chapters/06-logging-and-auditing-part2.md#rec-6-3-4-12) | Ensure audit tools are mode 0755 or more restrictive | Automated | STIG |
| [6.3.4.13](chapters/06-logging-and-auditing-part2.md#rec-6-3-4-13) | Ensure the audit tools are owned by root | Automated | STIG |
| [6.3.4.14](chapters/06-logging-and-auditing-part2.md#rec-6-3-4-14) | Ensure audit tools are group owned by root | Automated | STIG |
| [6.3.4.15](chapters/06-logging-and-auditing-part2.md#rec-6-3-4-15) | Ensure the audit log file directories are mode 0700 or more restrictive | Automated | STIG |
| [6.3.4.16](chapters/06-logging-and-auditing-part2.md#rec-6-3-4-16) | Ensure the audit log file directory is owned by root | Automated | STIG |
| [6.3.4.17](chapters/06-logging-and-auditing-part2.md#rec-6-3-4-17) | Ensure audit log files group owner is root | Automated | STIG |
| [6.3.4.18](chapters/06-logging-and-auditing-part2.md#rec-6-3-4-18) | Ensure audit log files are mode 0600 or more restrictive | Automated | STIG |
| [7.1.1](chapters/07-system-maintenance.md#rec-7-1-1) | Ensure permissions on /etc/passwd are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.1.2](chapters/07-system-maintenance.md#rec-7-1-2) | Ensure permissions on /etc/passwd- are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.1.3](chapters/07-system-maintenance.md#rec-7-1-3) | Ensure permissions on /etc/group are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.1.4](chapters/07-system-maintenance.md#rec-7-1-4) | Ensure permissions on /etc/group- are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.1.5](chapters/07-system-maintenance.md#rec-7-1-5) | Ensure permissions on /etc/shadow are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.1.6](chapters/07-system-maintenance.md#rec-7-1-6) | Ensure permissions on /etc/shadow- are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.1.7](chapters/07-system-maintenance.md#rec-7-1-7) | Ensure permissions on /etc/gshadow are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.1.8](chapters/07-system-maintenance.md#rec-7-1-8) | Ensure permissions on /etc/gshadow- are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.1.9](chapters/07-system-maintenance.md#rec-7-1-9) | Ensure permissions on /etc/shells are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.1.10](chapters/07-system-maintenance.md#rec-7-1-10) | Ensure permissions on /etc/security/opasswd are configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.1.11](chapters/07-system-maintenance.md#rec-7-1-11) | Ensure world writable files and directories are secured | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [7.1.12](chapters/07-system-maintenance.md#rec-7-1-12) | Ensure no files or directories without an owner and a group exist | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [7.1.13](chapters/07-system-maintenance.md#rec-7-1-13) | Ensure SUID and SGID files are reviewed | Manual | Level 1 - Server, Level 1 - Workstation |
| [7.1.14](chapters/07-system-maintenance.md#rec-7-1-14) | Ensure there are no ".shosts" files on the operating system | Automated | STIG |
| [7.1.15](chapters/07-system-maintenance.md#rec-7-1-15) | Ensure there are no "shosts.equiv" files on the operating system | Automated | STIG |
| [7.1.16](chapters/07-system-maintenance.md#rec-7-1-16) | Ensure system-wide shared library directories have mode 755 or less permissive | Automated | STIG |
| [7.1.17](chapters/07-system-maintenance.md#rec-7-1-17) | Ensure system-wide shared library directories must be owned by root | Automated | STIG |
| [7.1.18](chapters/07-system-maintenance.md#rec-7-1-18) | Ensure the system-wide shared library directories are group-owned by root or a system account | Automated | STIG |
| [7.1.19](chapters/07-system-maintenance.md#rec-7-1-19) | Ensure world-writable directories owner is configured | Manual | STIG |
| [7.1.20](chapters/07-system-maintenance.md#rec-7-1-20) | Ensure world-writable directories group-owner is configured | Manual | STIG |
| [7.1.21](chapters/07-system-maintenance.md#rec-7-1-21) | Ensure local initialization files do not execute world- writable programs | Manual | STIG |
| [7.1.22](chapters/07-system-maintenance.md#rec-7-1-22) | Ensure the /bin /sbin /usr/bin /usr/sbin /usr/local/bin and /usr/local/sbin directories are mode 0755 or more restrictive | Automated | STIG |
| [7.1.23](chapters/07-system-maintenance.md#rec-7-1-23) | Ensure the /bin /sbin /usr/bin /usr/sbin /usr/local/bin and /usr/local/sbin directories are owned by root | Automated | STIG |
| [7.1.24](chapters/07-system-maintenance.md#rec-7-1-24) | Ensure the /bin /sbin /usr/bin /usr/sbin /usr/local/bin and /usr/local/sbin directories are group-owned by root | Automated | STIG |
| [7.1.25](chapters/07-system-maintenance.md#rec-7-1-25) | Ensure the system-wide shared library files are mode 0755 or more restrictive | Automated | STIG |
| [7.1.26](chapters/07-system-maintenance.md#rec-7-1-26) | Ensure the system-wide shared library files are owned by root | Automated | STIG |
| [7.1.27](chapters/07-system-maintenance.md#rec-7-1-27) | Ensure the system-wide shared library files are group- owned by root | Automated | STIG |
| [7.2.1](chapters/07-system-maintenance.md#rec-7-2-1) | Ensure accounts in /etc/passwd use shadowed passwords | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.2.2](chapters/07-system-maintenance.md#rec-7-2-2) | Ensure /etc/shadow password fields are not empty | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [7.2.3](chapters/07-system-maintenance.md#rec-7-2-3) | Ensure all groups in /etc/passwd exist in /etc/group | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.2.4](chapters/07-system-maintenance.md#rec-7-2-4) | Ensure shadow group is empty | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.2.5](chapters/07-system-maintenance.md#rec-7-2-5) | Ensure no duplicate UIDs exist | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [7.2.6](chapters/07-system-maintenance.md#rec-7-2-6) | Ensure no duplicate GIDs exist | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.2.7](chapters/07-system-maintenance.md#rec-7-2-7) | Ensure no duplicate user names exist | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.2.8](chapters/07-system-maintenance.md#rec-7-2-8) | Ensure no duplicate group names exist | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.2.9](chapters/07-system-maintenance.md#rec-7-2-9) | Ensure local interactive user home directories are configured | Automated | Level 1 - Server, Level 1 - Workstation, STIG |
| [7.2.10](chapters/07-system-maintenance.md#rec-7-2-10) | Ensure local interactive user dot files access is configured | Automated | Level 1 - Server, Level 1 - Workstation |
| [7.2.11](chapters/07-system-maintenance.md#rec-7-2-11) | Ensure all files and directories in the local interactive user home directory are group-owned by a group that the user is a member of | Automated | STIG |
| [7.2.12](chapters/07-system-maintenance.md#rec-7-2-12) | Ensure all files and directories in a local interactive user home directory are mode 0750 or more restrictive | Automated | STIG |
| [7.2.13](chapters/07-system-maintenance.md#rec-7-2-13) | Ensure all local initialization files are mode 0740 or more restrictive | Automated | STIG |
| [7.2.14](chapters/07-system-maintenance.md#rec-7-2-14) | Ensure local interactive user home directories group-owner is their primary GID | Automated | STIG |
| [7.2.15](chapters/07-system-maintenance.md#rec-7-2-15) | Ensure file executable search path statements do not share sensitive home directory information | Manual | STIG |
