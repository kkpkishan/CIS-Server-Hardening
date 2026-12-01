# CIS Amazon Linux 2014.09 Benchmark v1.0.0

[Back to index](../README.md)

## 1 Install Updates, Patches and Additional Security Software

## 1.1 Filesystem Configuration

Directories that are used for system-wide functions can be further protected by placing them on separate partitions. This provides protection for resource exhaustion and enables the use of mounting options that are applicable to the directory's intended use. User's data can be stored on separate partitions and have stricter mount options. A user partition is a filesystem that has been established for use by the users and does not contain software for system operations. The directives in this section are easier to perform during initial system installation. If the system is already installed, it is recommended that a full backup be performed before repartitioning the system.

**Note:** If you are repartitioning a system that has already been installed, make sure the data has been copied over to the new partition, unmount it and then remove the data from the directory that was in the old partition. Otherwise it will still consume space in the old partition that will be masked when the new filesystem is mounted. For example, if a system is in single-user mode with no filesystems mounted and the administrator adds a lot of data to the `/tmp` directory, this data will still consume space in `/` once the `/tmp` filesystem is mounted unless it is removed first.

<a id="rec-1-1-1"></a>

### 1.1.1 Create Separate Partition for /tmp (Scored)

*PDF pages 9-10*

> **Derived for automation** (not CIS text): mount /tmp: separate partition

#### Profile Applicability

  Level 1

#### Description

The `/tmp` directory is a world-writable directory used for temporary storage by all users and some applications.

#### Rationale

Since the `/tmp` directory is intended to be world-writable, there is a risk of resource exhaustion if it is not bound to a separate partition. In addition, making `/tmp` its own file system allows an administrator to set the `noexec` option on the mount, making `/tmp` useless for an attacker to install executable code. It would also prevent an attacker from establishing a hardlink to a system `setuid` program and wait for it to be updated. Once the program was updated, the hardlink would be broken and the attacker would have his own copy of the program. If the program happened to have a security vulnerability, the attacker could continue to exploit the known flaw.

#### Audit

Verify that there is a `/tmp` file partition in the `/etc/fstab` file.

```
# grep "[[:space:]]/tmp[[:space:]]" /etc/fstab
```

#### Remediation

For new installations, check the box to "Review and modify partitioning" and create a separate partition for `/tmp`.

For systems that were previously installed, use the Logical Volume Manager (LVM) to create partitions.

#### References

1. AJ Lewis, "LVM HOWTO", http://tldp.org/HOWTO/LVM-HOWTO/

<a id="rec-1-1-2"></a>

### 1.1.2 Set nodev option for /tmp Partition (Scored)

*PDF pages 10-11*

> **Derived for automation** (not CIS text): mount /tmp: nodev

#### Profile Applicability

  Level 1

#### Description

The `nodev` mount option specifies that the filesystem cannot contain special devices.

#### Rationale

Since the `/tmp` filesystem is not intended to support devices, set this option to ensure that users cannot attempt to create block or character special devices in `/tmp`.

#### Audit

Run the following commands to determine if the system is configured as recommended.

```
# grep "[[:space:]]/tmp[[:space:]]" /etc/fstab | grep nodev
# mount | grep "[[:space:]]/tmp[[:space:]]" | grep nodev
```

If either command emits no output then the system is not configured as recommended.

#### Remediation

Edit the `/etc/fstab` file and add `nodev` to the fourth field (mounting options). See the `fstab(5)` manual page for more information.

```
# mount -o remount,nodev /tmp
```

<a id="rec-1-1-3"></a>

### 1.1.3 Set nosuid option for /tmp Partition (Scored)

*PDF pages 11-11*

> **Derived for automation** (not CIS text): mount /tmp: nosuid

#### Profile Applicability

  Level 1

#### Description

The `nosuid` mount option specifies that the filesystem cannot contain set userid files.

#### Rationale

Since the `/tmp` filesystem is only intended for temporary file storage, set this option to ensure that users cannot create set userid files in `/tmp`.

```
# mount -o remount,nosuid /tmp
```

#### Audit

Run the following commands to determine if the system is configured as recommended.

```
# grep "[[:space:]]/tmp[[:space:]]" /etc/fstab | grep nosuid
# mount | grep "[[:space:]]/tmp[[:space:]]" | grep nosuid
```

If either command emits no output then the system is not configured as recommended.

#### Remediation

Edit the `/etc/fstab` file and add `nosuid` to the fourth field (mounting options). See the `fstab(5)` manual page for more information.

<a id="rec-1-1-4"></a>

### 1.1.4 Set noexec option for /tmp Partition (Scored)

*PDF pages 11-12*

> **Derived for automation** (not CIS text): mount /tmp: noexec

#### Profile Applicability

  Level 1

#### Description

The `noexec` mount option specifies that the filesystem cannot contain executable binaries.

#### Rationale

Since the `/tmp` filesystem is only intended for temporary file storage, set this option to ensure that users cannot run executable binaries from `/tmp`.

#### Audit

Run the following commands to determine if the system is configured as recommended.

```
# grep "[[:space:]]/tmp[[:space:]]" /etc/fstab | grep noexec
# mount | grep "[[:space:]]/tmp[[:space:]]" | grep noexec
```

If either command emits no output then the system is not configured as recommended.

#### Remediation

Edit the `/etc/fstab` file and add `noexec` to the fourth field (mounting options). See the `fstab(5)` manual page for more information.

```
# mount -o remount,noexec /tmp
```

<a id="rec-1-1-5"></a>

### 1.1.5 Create Separate Partition for /var (Scored)

*PDF pages 12-13*

> **Derived for automation** (not CIS text): mount /var: separate partition

#### Profile Applicability

  Level 1

#### Description

The `/var` directory is used by daemons and other system services to temporarily store dynamic data. Some directories created by these processes may be world-writable.

#### Rationale

Since the `/var` directory may contain world-writable files and directories, there is a risk of resource exhaustion if it is not bound to a separate partition.

#### Audit

```
# grep "[[:space:]]/var[[:space:]]" /etc/fstab
<volume> /var <fstype> <options>
```

#### Remediation

For new installations, check the box to "Review and modify partitioning" and create a separate partition for `/var`.

For systems that were previously installed, use the Logical Volume Manager (LVM) to create partitions.

#### References

1. AJ Lewis, "LVM HOWTO", http://tldp.org/HOWTO/LVM-HOWTO/

<a id="rec-1-1-6"></a>

### 1.1.6 Bind Mount the /var/tmp directory to /tmp (Scored)

*PDF pages 13-13*

#### Profile Applicability

  Level 1

#### Description

The `/var/tmp` directory is normally a standalone directory in the `/var` file system. Binding `/var/tmp` to `/tmp` establishes an unbreakable link to `/tmp` that cannot be removed (even by the root user). It also allows `/var/tmp` to inherit the same mount options that `/tmp` owns, allowing `/var/tmp` to be protected in the same `/tmp` is protected. It will also prevent `/var` from filling up with temporary files as the contents of `/var/tmp` will actually reside in the file system containing `/tmp`.

#### Rationale

All programs that use `/var/tmp` and `/tmp` to read/write temporary files will always be written to the `/tmp` file system, preventing a user from running the `/var` file system out of space or trying to perform operations that have been blocked in the `/tmp` filesystem.

#### Audit

Perform the following to determine if the system is configured as recommended:

```
# grep -e "^/tmp[[:space:]]" /etc/fstab | grep /var/tmp
/tmp /var/tmp none none 0 0
# mount | grep -e "^/tmp[[:space:]]" | grep /var/tmp
/tmp on /var/tmp type none (rw,bind)
```

If the above commands emit no output then the system is not configured as recommended.

#### Remediation

```
# mount --bind /tmp /var/tmp
```

and edit the `/etc/fstab` file to contain the following line:

```
/tmp /var/tmp none bind 0 0
```

<a id="rec-1-1-7"></a>

### 1.1.7 Create Separate Partition for /var/log (Scored)

*PDF pages 13-14*

> **Derived for automation** (not CIS text): mount /var/log: separate partition

#### Profile Applicability

  Level 1

#### Description

The `/var/log` directory is used by system services to store log data .

#### Rationale

There are two important reasons to ensure that system logs are stored on a separate partition: protection against resource exhaustion (since logs can grow quite large) and protection of audit data.

#### Audit

```
# grep "[[:space:]]/var/log[[:space:]]" /etc/fstab
<volume> /var/log <fstype> <options>
```

#### Remediation

For new installations, check the box to "Review and modify partitioning" and create a separate partition for `/var/log`.

For systems that were previously installed, use the Logical Volume Manager (LVM) to create partitions.

#### References

1. AJ Lewis, "LVM HOWTO", http://tldp.org/HOWTO/LVM-HOWTO/

<a id="rec-1-1-8"></a>

### 1.1.8 Create Separate Partition for /var/log/audit (Scored)

*PDF pages 14-15*

> **Derived for automation** (not CIS text): mount /var/log/audit: separate partition

#### Profile Applicability

  Level 1

#### Description

The auditing daemon, `auditd`, stores log data in the `/var/log/audit` directory.

#### Rationale

There are two important reasons to ensure that data gathered by `auditd` is stored on a separate partition: protection against resource exhaustion (since the `audit.log` file can grow quite large) and protection of audit data. The audit daemon calculates how much free space is left and performs actions based on the results. If other processes (such as `syslog`) consume space in the same partition as `auditd`, it may not perform as desired.

#### Audit

```
# grep "[[:space:]]/var/log/audit[[:space:]]" /etc/fstab
<volume> /var/log/audit <fstype> <options>
```

#### Remediation

For new installations, check the box to "Review and modify partitioning" and create a separate partition for `/var/log/audit`. For systems that were previously installed, use the Logical Volume Manager (LVM) to create partitions.

#### References

1. AJ Lewis, "LVM HOWTO", http://tldp.org/HOWTO/LVM-HOWTO/

<a id="rec-1-1-9"></a>

### 1.1.9 Create Separate Partition for /home (Scored)

*PDF pages 15-16*

> **Derived for automation** (not CIS text): mount /home: separate partition

#### Profile Applicability

  Level 1

#### Description

The `/home` directory is used to support disk storage needs of local users.

#### Rationale

If the system is intended to support local users, create a separate partition for the `/home` directory to protect against resource exhaustion and restrict the type of files that can be stored under `/home`.

#### Audit

```
# grep "[[:space:]]/home[[:space:]]" /etc/fstab
<volume> /home <fstype> <options>
```

#### Remediation

For new installations, check the box to "Review and modify partitioning" and create a separate partition for `/home`.

For systems that were previously installed, use the Logical Volume Manager (LVM) to create partitions.

#### References

1. AJ Lewis, "LVM HOWTO", http://tldp.org/HOWTO/LVM-HOWTO/

<a id="rec-1-1-10"></a>

### 1.1.10 Add nodev Option to /home (Scored)

*PDF pages 16-16*

#### Profile Applicability

  Level 1

#### Description

When set on a file system, this option prevents character and block special devices from being defined, or if they exist, from being used as character and block special devices.

#### Rationale

Since the user partitions are not intended to support devices, set this option to ensure that users cannot attempt to create block or character special devices.

**Note:** The actions in the item refer to the `/home` partition. If you have created other user partitions, it is recommended that the Remediation and Audit steps be applied to these partitions as well.

#### Audit

```
# grep "[[:space:]]/home[[:space:]]" /etc/fstab
Verify that nodev is an option
# mount | grep /home
<each user partition> on <mount point> type <fstype> (nodev)
```

**Note:** There may be other options listed for this filesystem

#### Remediation

Edit the `/etc/fstab` file and add `nodev` to the fourth field (mounting options). See the `fstab(5)` manual page for more information.

```
# mount -o remount,nodev /home
```

<a id="rec-1-1-11"></a>

### 1.1.11 Add nodev Option to Removable Media Partitions (Not Scored)

*PDF pages 16-17*

#### Profile Applicability

  Level 1

#### Description

Set `nodev` on removable media to prevent character and block special devices that are present on the removable be treated as these device files.

#### Rationale

Removable media containing character and block special devices could be used to circumvent security controls by allowing non-root users to access sensitive device files such as `/dev/kmem` or the raw disk partitions.

#### Audit

```
# grep <each removable media mountpoint> /etc/fstab
Verify that nodev is an option
```

#### Remediation

Edit the `/etc/fstab` file and add "`nodev`" to the fourth field (mounting options). Look for entries that have mount points that contain words such as floppy or cdrom. See the `fstab(5)` manual page for more information.

<a id="rec-1-1-12"></a>

### 1.1.12 Add noexec Option to Removable Media Partitions (Not Scored)

*PDF pages 17-18*

#### Profile Applicability

  Level 1

#### Description

Set `noexec` on removable media to prevent programs from executing from the removable media.

#### Rationale

Setting this option on a file system prevents users from executing programs from the removable. This deters users from being to introduce potentially malicious software on the system.

#### Audit

```
# grep <each removable media mountpoint> /etc/fstab
```

**Note:** Verify that `noexec` is an option

#### Remediation

Edit the `/etc/fstab` file and add `noexec` to the fourth field (mounting options). Look for entries that have mount points that contain words such as floppy or cdrom. See the `fstab(5)` manual page for more information.

<a id="rec-1-1-13"></a>

### 1.1.13 Add nosuid Option to Removable Media Partitions (Not Scored)

*PDF pages 18-18*

#### Profile Applicability

  Level 1

#### Description

Set `nosuid` on removable media to prevent `setuid` and `setgid` executable files that are on that media from being executed as `setuid` and `setgid`.

#### Rationale

Setting this option on a file system prevents users from introducing privileged programs onto the system and allowing non-root users to execute them.

#### Audit

```
# grep <each removable media mountpoint> /etc/fstab
Verify that nosuid is an option
```

#### Remediation

Edit the `/etc/fstab` file and add `nosuid` to the fourth field (mounting options). Look for entries that have mount points that contain words such as floppy or cdrom. See the `fstab(5)` manual page for more information.

<a id="rec-1-1-14"></a>

### 1.1.14 Add nodev Option to /dev/shm Partition (Scored)

*PDF pages 18-19*

> **Derived for automation** (not CIS text): mount /dev/shm: nodev

#### Profile Applicability

  Level 1

#### Description

The `nodev` mount option specifies that the `/dev/shm` (temporary filesystem stored in memory) cannot contain block or character special devices.

#### Rationale

Since the `/dev/shm` filesystem is not intended to support devices, set this option to ensure that users cannot attempt to create special devices in `/dev/shm` partitions.

#### Audit

Run the following commands to determine if the system is in configured as recommended:

```
# grep /dev/shm /etc/fstab | grep nodev
# mount | grep /dev/shm | grep nodev
```

If either command emits no output then the system is not configured as recommended.

#### Remediation

Edit the `/etc/fstab` file and add `nodev` to the fourth field (mounting options of entries that have mount points that contain `/dev/shm`. See the `fstab(5)` manual page for more information.

```
# mount -o remount,nodev /dev/shm
```

<a id="rec-1-1-15"></a>

### 1.1.15 Add nosuid Option to /dev/shm Partition (Scored)

*PDF pages 19-20*

> **Derived for automation** (not CIS text): mount /dev/shm: nosuid

#### Profile Applicability

  Level 1

#### Description

The `nosuid` mount option specifies that the `/dev/shm` (temporary filesystem stored in memory) will not execute `setuid` and `setgid` on executable programs as such, but rather execute them with the uid and gid of the user executing the program.

#### Rationale

Setting this option on a file system prevents users from introducing privileged programs onto the system and allowing non-root users to execute them.

#### Audit

Run the following commands to determine if the system is in configured as recommended:

```
# grep /dev/shm /etc/fstab | grep nosuid
# mount | grep /dev/shm | grep nosuid
```

If either command emits no output then the system is not configured as recommended.

#### Remediation

Edit the `/etc/fstab` file and add `nosuid` to the fourth field (mounting options). Look for entries that have mount points that contain `/dev/shm`. See the `fstab(5)` manual page for more information.

```
# mount -o remount,nosuid /dev/shm
```

<a id="rec-1-1-16"></a>

### 1.1.16 Add noexec Option to /dev/shm Partition (Scored)

*PDF pages 20-20*

> **Derived for automation** (not CIS text): mount /dev/shm: noexec

#### Profile Applicability

  Level 1

#### Description

Set `noexec` on the shared memory partition to prevent programs from executing from there.

#### Rationale

Setting this option on a file system prevents users from executing programs from shared memory. This deters users from introducing potentially malicious software on the system.

#### Audit

Run the following commands to determine if the system is in configured as recommended:

```
# grep /dev/shm /etc/fstab | grep noexec
# mount | grep /dev/shm | grep noexec
```

If either command emits no output then the system is not configured as recommended.

#### Remediation

Edit the `/etc/fstab` file and add `noexec` to the fourth field (mounting options). Look for entries that have mount points that contain `/dev/shm`. See the `fstab(5)` manual page for more information.

```
# mount -o remount,noexec /dev/shm
```

<a id="rec-1-1-17"></a>

### 1.1.17 Set Sticky Bit on All World-Writable Directories (Scored)

*PDF pages 20-21*

#### Profile Applicability

  Level 1

#### Description

Setting the sticky bit on world writable directories prevents users from deleting or renaming files in that directory that are not owned by them.

#### Rationale

This feature prevents the ability to delete or rename files in world writable directories (such as `/tmp`) that are owned by another user.

#### Audit

```
# df --local -P | awk {'if (NR!=1) print $6'} | xargs -I '{}' find '{}' -xdev -type d \( -perm -0002 -a ! -perm -1000 \) 2>/dev/null
```

#### Remediation

```
# df --local -P | awk {'if (NR!=1) print $6'} | xargs -I '{}' find '{}' -xdev -type d \( -perm -0002 -a ! -perm -1000 \) 2>/dev/null | xargs chmod a+t
```

<a id="rec-1-1-18"></a>

### 1.1.18 Disable Mounting of cramfs Filesystems (Not Scored)

*PDF pages 21-21*

> **Derived for automation** (not CIS text): kernel modules: cramfs

#### Profile Applicability

  Level 2

#### Description

The `cramfs` filesystem type is a compressed read-only Linux filesystem embedded in small footprint systems. A `cramfs` image can be used without having to first decompress the image.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the server. If this filesystem type is not needed, disable it.

#### Audit

```
# /sbin/modprobe -n -v cramfs
install /bin/true
# /sbin/lsmod | grep cramfs
<No output>
```

#### Remediation

Edit or create the file `/etc/modprobe.d/CIS.conf` and add the following line:

```
install cramfs /bin/true
```

<a id="rec-1-1-19"></a>

### 1.1.19 Disable Mounting of freevxfs Filesystems (Not Scored)

*PDF pages 22-22*

> **Derived for automation** (not CIS text): kernel modules: freevxfs

#### Profile Applicability

  Level 2

#### Description

The `freevxfs` filesystem type is a free version of the Veritas type filesystem. This is the primary filesystem type for HP-UX operating systems.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the server. If this filesystem type is not needed, disable it.

#### Audit

```
# /sbin/modprobe -n -v freevxfs
install /bin/true
# /sbin/lsmod | grep freevxfs
<No output>
```

#### Remediation

Edit or create the file `/etc/modprobe.d/CIS.conf` and add the following line:

```
install freevxfs /bin/true
```

<a id="rec-1-1-20"></a>

### 1.1.20 Disable Mounting of jffs2 Filesystems (Not Scored)

*PDF pages 22-23*

> **Derived for automation** (not CIS text): kernel modules: jffs2

#### Profile Applicability

  Level 2

#### Description

The `jffs2` (journaling flash filesystem 2) filesystem type is a log-structured filesystem used in flash memory devices.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the server. If this filesystem type is not needed, disable it.

#### Audit

```
# /sbin/modprobe -n -v jffs2
install /bin/true
# /sbin/lsmod | grep jffs2
<No output>
```

#### Remediation

Edit or create the file `/etc/modprobe.d/CIS.conf` and add the following line:

```
install jffs2 /bin/true
```

<a id="rec-1-1-21"></a>

### 1.1.21 Disable Mounting of hfs Filesystems (Not Scored)

*PDF pages 23-23*

> **Derived for automation** (not CIS text): kernel modules: hfs

#### Profile Applicability

  Level 2

#### Description

The `hfs` filesystem type is a hierarchical filesystem that allows you to mount Mac OS filesystems.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the server. If this filesystem type is not needed, disable it.

#### Audit

```
# /sbin/modprobe -n -v hfs
install /bin/true
# /sbin/lsmod | grep hfs
<No output>
```

#### Remediation

Edit or create the file `/etc/modprobe.d/CIS.conf` and add the following line:

```
install hfs /bin/true
```

<a id="rec-1-1-22"></a>

### 1.1.22 Disable Mounting of hfsplus Filesystems (Not Scored)

*PDF pages 23-24*

> **Derived for automation** (not CIS text): kernel modules: hfsplus

#### Profile Applicability

  Level 2

#### Description

The `hfsplus` filesystem type is a hierarchical filesystem designed to replace `hfs` that allows you to mount Mac OS filesystems.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the server. If this filesystem type is not needed, disable it.

#### Audit

```
# /sbin/modprobe -n -v hfsplus
install /bin/true
# /sbin/lsmod | grep hfsplus
<No output>
```

#### Remediation

Edit or create the file `/etc/modprobe.d/CIS.conf` and add the following line:

```
install hfsplus /bin/true
```

<a id="rec-1-1-23"></a>

### 1.1.23 Disable Mounting of squashfs Filesystems (Not Scored)

*PDF pages 24-25*

> **Derived for automation** (not CIS text): kernel modules: squashfs

#### Profile Applicability

  Level 2

#### Description

The `squashfs` filesystem type is a compressed read-only Linux filesystem embedded in small footprint systems (similar to `cramfs`). A `squashfs` image can be used without having to first decompress the image.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the server. If this filesystem type is not needed, disable it.

#### Audit

```
# /sbin/modprobe -n -v squashfs
install /bin/true
# /sbin/lsmod | grep squashfs
<No output>
```

#### Remediation

Edit or create the file `/etc/modprobe.d/CIS.conf` and add the following line:

```
install squashfs /bin/true
```

<a id="rec-1-1-24"></a>

### 1.1.24 Disable Mounting of udf Filesystems (Not Scored)

*PDF pages 25-25*

> **Derived for automation** (not CIS text): kernel modules: udf

#### Profile Applicability

  Level 2

#### Description

The `udf` filesystem type is the universal disk format used to implement ISO/IEC 13346 and ECMA-167 specifications. This is an open vendor filesystem type for data storage on a broad range of media. This filesystem type is necessary to support writing DVDs and newer optical disc formats.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the server. If this filesystem type is not needed, disable it.

#### Audit

```
# /sbin/modprobe -n -v udf
install /bin/true
# /sbin/lsmod | grep udf
<No output>
```

#### Remediation

Edit or create the file `/etc/modprobe.d/CIS.conf` and add the following line:

```
install udf /bin/true
```

## 1.2 Configure Software Updates

Amazon Linux uses the `yum` command line tool to install and update software packages. Patch management procedures may vary widely between enterprises. Large enterprises may choose to install a Amazon Linux update server that can be used in place of Amazon Linux's servers, whereas a single deployment of a Amazon Linux system may prefer to get updates from Amazon Linux's servers. Updates can be performed automatically or manually, depending on the site's policy for patch management. Many large enterprises prefer to test patches on a non-production system before rolling out to production.

For the purpose of this benchmark, the requirement is to ensure that a patch management system is configured and maintained. The specifics on patch update procedures are left to the organization.

<a id="rec-1-2-1"></a>

### 1.2.1 Verify Amazon GPG Key is Installed (Scored)

*PDF pages 26-27*

> **Derived for automation** (not CIS text): packages query: gpg-pubkey

#### Profile Applicability

  Level 1

#### Description

Amazon cryptographically signs updates with a GPG key to verify that they are valid.

#### Rationale

It is important to ensure that updates are obtained from a valid source to protect against spoofing that could lead to the inadvertent installation of malware on the system.

#### Audit

Run the following command to ensure that the system has the Amazon GPG key properly installed:

```
# rpm -q --queryformat "%{SUMMARY}\n" gpg-pubkey
```

#### Remediation

Compare the GPG key with the one from Amazon. The following command can be used to print the installed release key's fingerprint, which is actually contained in the file referenced below:

```
# gpg --quiet --with-fingerprint /etc/pki/rpm-gpg/RPM-GPG-KEY-amazon-ga
```

#### References

1. More information on package signing is also available at https://access.redhat.com/security/team/key

<a id="rec-1-2-2"></a>

### 1.2.2 Verify that gpgcheck is Globally Activated (Scored)

*PDF pages 27-27*

#### Profile Applicability

  Level 1

#### Description

The `gpgcheck` option, found in the main section of the `/etc/yum.conf` file determines if an RPM package's signature is always checked prior to its installation.

#### Rationale

It is important to ensure that an RPM's package signature is always checked prior to installation to ensure that the software is obtained from a trusted source.

#### Audit

Run the following command to verify that `gpgcheck` is set to `1` in all occurrences of the `/etc/yum.conf` file:

```
# grep gpgcheck /etc/yum.conf
gpgcheck=1
```

#### Remediation

Edit the `/etc/yum.conf` file and set the `gpgcheck` to 1 as follows:

```
gpgcheck=1
```

<a id="rec-1-2-3"></a>

### 1.2.3 Obtain Software Package Updates with yum (Not Scored)

*PDF pages 27-28*

> **Derived for automation** (not CIS text): packages update: yum

#### Profile Applicability

  Level 1

#### Description

The `yum` update utility performs software updates, including dependency analysis, based on repository metadata and can be run manually from the command line, invoked from one of the provided front-end tools, or configured to run automatically at specified intervals.

#### Rationale

The yum update utility is the preferred method to update software since it checks for dependencies and ensures that the software is installed correctly. Refer to your local patch management procedures for the method used to perform yum updates.

#### Audit

Perform the following command to determine if there are any packages that need to be updated:

```
# yum check-update
```

#### Remediation

```
# yum update
```

<a id="rec-1-2-4"></a>

### 1.2.4 Verify Package Integrity Using RPM (Not Scored)

*PDF pages 28-29*

#### Profile Applicability

  Level 1

#### Description

RPM has the capability of verifying installed packages by comparing the installed files against the file information stored in the package.

#### Rationale

Verifying packages gives a system administrator the ability to detect if package files were changed, which could indicate that a valid binary was overwritten with a trojaned binary.

#### Audit

Perform the following to verify integrity of installed packages.

```
# rpm -qVa | awk '$2 != "c" { print $0}'
If any output shows up, you may have an integrity issue with that package
```

**Note:** Actions in other areas of the benchmark change permissions on some files to make them more secure than the default, which would cause this check to fail. It is important to validate the packages either have the permissions they were intended to have, or have been intentionally altered. It is recommended that any output generated in the audit step be investigated to justify the discrepancy.

#### Remediation

Address unexpected discrepancies identified in the audit step.

## 1.3 Advanced Intrusion Detection Environment (AIDE)

AIDE is a file integrity checking tool, similar in nature to Tripwire. While it cannot prevent intrusions, it can detect unauthorized changes to configuration files by alerting when the files are changed. When setting up AIDE, decide internally what the site policy will be concerning integrity checking. Review the AIDE quick start guide and AIDE documentation before proceeding.

<a id="rec-1-3-1"></a>

### 1.3.1 Install AIDE (Scored)

*PDF pages 29-30*

#### Profile Applicability

  Level 2

#### Description

In some installations, AIDE is not installed automatically.

#### Rationale

Install AIDE to make use of the file integrity features to monitor critical files for changes that could affect the security of the system.

#### Audit

```
Perform the following to determine if AIDE is installed.
# rpm -q aide
aide.<package version>.<hardware platform>
```

#### Remediation

Use yum to install AIDE (-y option may be used to assume yes at all prompts):

# yum install aide <Output messages from Yum install> aide.<hardware platform> <package version> installed

Initialize AIDE:

# /usr/sbin/aide --init -B 'database_out=file:/var/lib/aide/aide.db.gz'

**Note:** The prelinking feature can interfere with AIDE because it alters binaries to speed up their start up times. Set `PRELINKING=no` in `/etc/sysconfig/prelink` and run `/usr/sbin/prelink -ua` to restore the binaries to their prelinked state, thus avoiding false positives from AIDE.

<a id="rec-1-3-2"></a>

### 1.3.2 Implement Periodic Execution of File Integrity (Scored)

*PDF pages 30-30*

#### Profile Applicability

  Level 2

#### Description

Implement periodic file checking, in compliance with site policy.

#### Rationale

Periodic file checking allows the system administrator to determine on a regular basis if critical files have been changed in an unauthorized fashion.

#### Audit

Perform the following to determine if there is a `cron` job scheduled to run the aide check.

```
# crontab -u root -l | grep aide
0 5 * * * /usr/sbin/aide --check
```

#### Remediation

Execute the following command:

```
# crontab -u root -e
```

Add the following line to the crontab:

```
0 5 * * * /usr/sbin/aide --check
```

**Note:** The checking in this instance occurs every day at 5am. Alter the frequency and time of the checks in compliance with site policy.

## 1.4 Configure SELinux

SELinux provides a Mandatory Access Control (MAC) system that greatly augments the default Discretionary Access Control (DAC) model. Under SELinux, every process and every object (files, sockets, pipes) on the system is assigned a security context, a label that includes detailed type information about the object. The kernel allows processes to access objects only if that access is explicitly allowed by the policy in effect. The policy defines transitions, so that a user can be allowed to run software, but the software can run under a different context than the user's default. This automatically limits the damage that the software can do to files accessible by the calling user. The user does not need to take any action to gain this benefit. For an action to occur, both the traditional DAC permissions must be satisfied as well as the SELinux MAC rules. The action will not be allowed if either one of these models does not permit the action. In this way, SELinux rules can only make a system's permissions more restrictive and secure. SELinux requires a complex policy to allow all the actions required of a system under normal operation. Two such policies have been designed for use with Amazon Linux and are included with the system: `targeted`, and `mls`. These are described as follows:

 `targeted`: consists mostly of Type Enforcement (TE) rules, and a small number of Role-Based Access Control (RBAC) rules. Targeted restricts the actions of many types of programs, but leaves interactive users largely unaffected.  `mls`: implements Multi-Level Security (MLS), which introduces even more kinds of labels (sensitivity and category) and rules that govern access based on these.

This section provides guidance for the configuration of the `targeted` policy.

**References:**

1. NSA SELinux resources:

1. http://www.nsa.gov/research/selinux

2. http://www.nsa.gov/research/selinux/list.shtml

2. Fedora SELinux resources:

1. FAQ: http://docs.fedoraproject.org/selinux-faq

2. User Guide: http://docs.fedoraproject.org/selinux-user-guide

3. Managing Services Guide: http://docs.fedoraproject.org/selinux-managing-confined-services-guide

3. SELinux Project web page and wiki:

1. http://www.selinuxproject.org

4. Chapters 43-45 of Red Hat Enterprise Linux 5: Deployment Guide (Frank Mayer, Karl MacMillan and David Caplan),

5. SELinux by Example: Using Security Enhanced Linux (Prentice Hall, August 6, 2006)

<a id="rec-1-4-1"></a>

### 1.4.1 Enable SELinux in /etc/grub.conf (Scored)

*PDF pages 32-32*

#### Profile Applicability

  Level 2

#### Description

Configure SELINUX to be enabled at boot time and verify that it has not been overwritten by the grub boot parameters

#### Rationale

SELinux must be enabled at boot time in `/etc/grub.conf` to ensure that the controls it provides are not overwritten.

#### Audit

Perform the following to verify that SELinux is enabled at boot time:

```
# grep selinux=0 /etc/grub.conf
[no output produced]
# grep enforcing=0 /etc/grub.conf
[no output produced]
```

#### Remediation

Remove all instances of `selinux=0` and `enforcing=0` from `/etc/grub.conf.`

<a id="rec-1-4-2"></a>

### 1.4.2 Set the SELinux State (Scored)

*PDF pages 32-33*

#### Profile Applicability

  Level 2

#### Description

Set SELinux to enable when the system is booted.

#### Rationale

SELinux must be enabled at boot time in to ensure that the controls it provides are in effect at all times.

#### Audit

Perform the following to determine if SELinux is enabled at boot time.

```
# grep SELINUX=enforcing /etc/selinux/config
SELINUX=enforcing

# /usr/sbin/sestatus

SELinux status: enabled
Current mode: enforcing
Mode from config file: enforcing
Policy from config file: targeted
```

#### Remediation

Edit the `/etc/selinux/config` file to set the SELINUX parameter:

```
SELINUX=enforcing
```

<a id="rec-1-4-3"></a>

### 1.4.3 Set the SELinux Policy (Scored)

*PDF pages 33-34*

#### Profile Applicability

  Level 2

#### Description

Configure SELinux to meet or exceed the default targeted policy, which constrains daemons and system software only.

#### Rationale

Security configuration requirements vary from site to site. Some sites may mandate a policy that is stricter than the default policy, which is perfectly acceptable. This item is intended to ensure that at least the default recommendations are met.

#### Audit

Perform the following to determine if the targeted policy is selected in the `/etc/selinux/config` file.

```
# grep SELINUXTYPE=targeted /etc/selinux/config
SELINUXTYPE=targeted

# /usr/sbin/sestatus

SELinux status: enabled
Current mode: enforcing
Mode from config file: enforcing
Policy from config file: targeted
```

Note: If your organization requires stricter policies, verify that they are selected by using the "`grep`" command on the `/etc/selinux/config` file.

#### Remediation

Edit the `/etc/selinux/config` file to set the SELINUXTYPE parameter:

```
SELINUXTYPE=targeted
```

**Note:** If your organization requires stricter policies, make sure they are added to the `/etc/selinux/config` file.

<a id="rec-1-4-4"></a>

### 1.4.4 Remove SETroubleshoot (Scored)

*PDF pages 34-34*

> **Derived for automation** (not CIS text): packages query: setroubleshoot; packages remove: setroubleshoot

#### Profile Applicability

  Level 2

#### Description

The SETroubleshoot service notifies desktop users of SELinux denials through a user-friendly interface. The service provides important information around configuration errors, unauthorized intrusions, and other potential errors.

#### Rationale

The SETroubleshoot service is an unnecessary daemon to have running on a server, especially if X Windows is disabled.

#### Audit

```
# rpm -q setroubleshoot
setroubleshoot.<package version>.<hardware platform>
```

#### Remediation

```
# yum erase setroubleshoot
```

<a id="rec-1-4-5"></a>

### 1.4.5 Remove MCS Translation Service (mcstrans) (Scored)

*PDF pages 34-35*

> **Derived for automation** (not CIS text): packages query: mcstrans; packages remove: mcstrans

#### Profile Applicability

  Level 2

#### Description

The `mcstransd` daemon provides category label information to client processes requesting information. The label translations are defined in `/etc/selinux/targeted/setrans.conf`

#### Rationale

Since this service is not used very often, disable it to reduce the amount of potentially vulnerable code running on the system.

#### Audit

Perform the following to determine if mctrans is disabled:

```
# rpm -q mcstrans
mcstrans.<package version>.<hardware platform>
```

#### Remediation

```
# yum erase mcstrans
```

<a id="rec-1-4-6"></a>

### 1.4.6 Check for Unconfined Daemons (Scored)

*PDF pages 35-35*

#### Profile Applicability

  Level 2

#### Description

Daemons that are not defined in SELinux policy will inherit the security context of their parent process.

#### Rationale

Since daemons are launched and descend from the `init` process, they will inherit the security context label `initrc_t`. This could cause the unintended consequence of giving the process more permission than it requires.

#### Audit

Perform the following to determine if unconfined daemons are running on the system.

```
# ps -eZ | egrep "initrc" | egrep -vw "tr|ps|egrep|bash|awk" | tr ':' ' ' | awk '{ print $NF }'

[no output produced]
```

#### Remediation

Investigate any unconfined daemons found during the audit action.

<a id="rec-1-4-7"></a>

### 1.4.7 Install SELinux (Scored)

*PDF pages 35-36*

> **Derived for automation** (not CIS text): packages query: libselinux libselinux-utils policycoreutils

#### Profile Applicability

  Level 2

#### Description

The `libselinux`, `libselinux-utils`, and `policycoreutils` packages contain the libraries and utilities needed to administer SELinux.

#### Rationale

If the SELinux libraries and tools are not installed SELinux will not function and cannot be administered.

#### Audit

Perform the following command to verify that the `selinux` packages are installed.

```
# rpm -q libselinux
libselinux.<package version>.<hardware platform>
# rpm -q libselinux-utils
libselinux-utils.<package version>.<hardware platform>
# rpm -q policycoreutils
policycoreutils.<package version>.<hardware platform>
```

#### Remediation

Install the `selinux` packages:

```
yum install libselinux libselinux-utils policycoreutils
```

You will also need at least one policy package:

```
yum install selinux-policy-minimum
yum install selinux-policy-mls
yum install selinux-policy-targeted
```

## 1.5 Secure Boot Settings

<a id="rec-1-5-1"></a>

### 1.5.1 Set User/Group Owner on /etc/grub.conf (Scored)

*PDF pages 37-37*

> **Derived for automation** (not CIS text): /etc/grub.conf owner=root group=root

#### Profile Applicability

  Level 1

#### Description

Set the owner and group of `/etc/grub.conf` to the root user.

#### Rationale

Setting the owner and group to root prevents non-root users from changing the file.

#### Audit

Perform the following to determine if the `/etc/grub.conf` file has the correct ownership:

```
# stat -L -c "%u %g" /etc/grub.conf | egrep "0 0"
```

If the above command emits no output then the system is not configured as recommended.

#### Remediation

```
# chown root:root /etc/grub.conf
```

<a id="rec-1-5-2"></a>

### 1.5.2 Set Permissions on /etc/grub.conf (Scored)

*PDF pages 37-38*

> **Derived for automation** (not CIS text): /etc/grub.conf mode=og-rwx

#### Profile Applicability

  Level 1

#### Description

Set permission on the `/etc/grub.conf` file to read and write for root only.

#### Rationale

Setting the permissions to read and write for root only prevents non-root users from seeing the boot parameters or changing them. Non-root users who read the boot parameters may be able to identify weaknesses in security upon boot and be able to exploit them.

#### Audit

Perform the following to determine if the `/etc/grub.conf` file permissions are correct:

```
# stat -L -c "%a" /etc/grub.conf | egrep ".00"
```

If the above command emits no output then the system is not configured as recommended.

#### Remediation

```
# chmod og-rwx /etc/grub.conf
```

<a id="rec-1-5-3"></a>

### 1.5.3 Set Boot Loader Password (Scored)

*PDF pages 38-38*

#### Profile Applicability

  Level 1

#### Description

Setting the boot loader password will require that anyone rebooting the system must enter a password before being able to set command line boot parameters

#### Rationale

Requiring a boot password upon execution of the boot loader will prevent an unauthorized user from entering boot parameters or changing the boot partition. This prevents users from weakening security (e.g. turning off SELinux at boot time).

#### Audit

Perform the following to determine if a password is required to set command line boot parameters:

```
# grep "^password" /etc/grub.conf
password --md5 [Encrypted Password]
```

#### Remediation

Use grub-md5-crypt to produce an encrypted password:

```
# grub-md5-crypt
Password:
Retype password:
[Encrypted Password]
```

Set the `password` parameter to[Encrypted Password] in `/etc/grub.conf`:

```
password --md5 [Encrypted Password]
```

## 1.6 Additional Process Hardening

<a id="rec-1-6-1"></a>

### 1.6.1 Restrict Core Dumps (Scored)

*PDF pages 39-39*

> **Derived for automation** (not CIS text): sysctl fs.suid_dumpable=0

#### Profile Applicability

  Level 1

#### Description

A core dump is the memory of an executable program. It is generally used to determine why a program aborted. It can also be used to glean confidential information from a core file. The system provides the ability to set a soft limit for core dumps, but this can be overridden by the user.

#### Rationale

Setting a hard limit on core dumps prevents users from overriding the soft variable. If core dumps are required, consider setting limits for user groups (see `limits.conf(5)`). In addition, setting the `fs.suid_dumpable` variable to 0 will prevent setuid programs from dumping core.

#### Audit

Perform the following to determine if core dumps are restricted.

```
# grep "hard core" /etc/security/limits.conf
* hard core 0
# /sbin/sysctl fs.suid_dumpable
fs.suid_dumpable = 0
```

#### Remediation

Add the following line to the `/etc/security/limits.conf` file.

```
* hard core 0
```

Add the following line to the `/etc/sysctl.conf` file.

```
fs.suid_dumpable = 0
```

<a id="rec-1-6-2"></a>

### 1.6.2 Enable Randomized Virtual Memory Region Placement (Scored)

*PDF pages 39-40*

> **Derived for automation** (not CIS text): sysctl kernel.randomize_va_space=2

#### Profile Applicability

  Level 1

#### Description

Set the system flag to force randomized virtual memory region placement.

#### Rationale

Randomly placing virtual memory regions will make it difficult for to write memory page exploits as the memory placement will be consistently shifting.

#### Audit

Perform the following to determine if virtual memory is randomized.

```
# /sbin/sysctl kernel.randomize_va_space
kernel.randomize_va_space = 2
```

#### Remediation

Add the following line to the `/etc/sysctl.conf` file.

```
kernel.randomize_va_space = 2
```

<a id="rec-1-7"></a>

### 1.7 Use the Latest OS Release (Not Scored)

*PDF pages 40-41*

#### Profile Applicability

  Level 1

#### Description

Periodically, Amazon releases updates to the Amazon Linux operating system to support deliver new functionality as well as the bundle together a set of patches that can be tested as a unit.

#### Rationale

Newer updates may contain security enhancements that would not be available through the standard patching process. As a result, it is recommended that the latest update of the Amazon Linux software be used to take advantage of the latest functionality. As with any software installation, organizations need to determine if a given update meets their requirements and verify the compatibility and supportability of any additional software against the update revision that is selected.

#### Audit

Run the following command to determine the current OS level:

```
# uname -r
```

or

```
# cat /etc/system-release
```

#### Remediation

Use the latest update when installing new systems and upgrade to or reinstall with the latest update as appropriate for existing systems.
