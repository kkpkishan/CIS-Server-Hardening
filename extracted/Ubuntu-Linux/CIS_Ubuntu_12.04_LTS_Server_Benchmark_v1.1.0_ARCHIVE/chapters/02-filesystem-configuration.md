# CIS Ubuntu 12.04 LTS Server Benchmark v1.1.0

[Back to index](../README.md)

## 2 Filesystem Configuration

Directories that are used for system-wide functions can be further protected by placing them on separate partitions. This provides protection for resource exhaustion and enables the use of mounting options that are applicable to the directory's intended use. User's data can be stored on separate partitions and have stricter mount options. A user partition is a filesystem that has been established for use by the users and does not contain software for system operations. The directives in this section are easier to perform during initial system installation. If the system is already installed, it is recommended that a full backup be performed before repartitioning the system.

**Note:** If you are repartitioning a system that has already been installed, make sure the data has been copied over to the new partition, unmount it and then remove the data from the directory that was in the old partition. Otherwise it will still consume space in the old partition that will be masked when the new filesystem is mounted. For example, if a system is in single-user mode with no filesystems mounted and the administrator adds a lot of data to the `/tmp` directory, this data will still consume space in `/` once the `/tmp` filesystem is mounted unless it is removed first.

<a id="rec-2-1"></a>

### 2.1 Create Separate Partition for /tmp (Scored)

*PDF pages 9-9*

> **Derived for automation** (not CIS text): mount /tmp: separate partition

#### Profile Applicability

Level 1

#### Description

The `/tmp` directory is a world-writable directory used for temporary storage by all users and some applications.

#### Rationale

Since the `/tmp` directory is intended to be world-writable, there is a risk of resource exhaustion if it is not bound to a separate partition. In addition, making `/tmp` its own file system allows an administrator to set the `noexec` option on the mount, making `/tmp` useless for an attacker to install executable code. It would also prevent an attacker from establishing a hardlink to a system `setuid` program and wait for it to be updated. Once the program was updated, the hardlink would be broken and the attacker would have his own copy of the program. If the program happened to have a security vulnerability, the attacker could continue to exploit the known flaw.

#### Audit

Verify that there is a `/tmp` file partition in the `/etc/fstab` file.

```
# grep "[[:space:]]/tmp[[:space:]]" /etc/fstab
```

If the command emits no output then the system is not configured as recommended.

#### Remediation

For new installations, during installation create a custom partition setup and specify a separate partition for `/tmp`.

For systems that were previously installed, use the Logical Volume Manager (LVM) to create partitions.

#### References

1. AJ Lewis, "LVM HOWTO", http://tldp.org/HOWTO/LVM-HOWTO/

<a id="rec-2-2"></a>

### 2.2 Set nodev option for /tmp Partition (Scored)

*PDF pages 9-10*

> **Derived for automation** (not CIS text): mount /tmp: nodev

#### Profile Applicability

Level 1

#### Description

The `nodev` mount option specifies that the filesystem cannot contain special devices.

#### Rationale

Since the `/tmp` filesystem is not intended to support devices, set this option to ensure that users cannot attempt to create block or character special devices in `/tmp`.

#### Audit

Run the following commands to determine if the system is configured as recommended.

```
# grep /tmp /etc/fstab | grep nodev
# mount | grep /tmp | grep nodev
```

If either command emits no output then the system is not configured as recommended.

#### Remediation

Edit the `/etc/fstab` file and add `nodev` to the fourth field (mounting options). See the `fstab(5)` manual page for more information.

```
# mount -o remount,nodev /tmp
```

<a id="rec-2-3"></a>

### 2.3 Set nosuid option for /tmp Partition (Scored)

*PDF pages 10-11*

> **Derived for automation** (not CIS text): mount /tmp: nosuid

#### Profile Applicability

Level 1

#### Description

The `nosuid` mount option specifies that the filesystem cannot contain set userid files.

#### Rationale

Since the `/tmp` filesystem is only intended for temporary file storage, set this option to ensure that users cannot create set userid files in `/tmp`.

#### Audit

Run the following commands to determine if the system is configured as recommended.

```
# grep /tmp /etc/fstab | grep nosuid
# mount | grep /tmp | grep nosuid
```

If either command emits no output then the system is not configured as recommended.

#### Remediation

Edit the `/etc/fstab` file and add `nosuid` to the fourth field (mounting options). See the `fstab(5)` manual page for more information.

```
# mount -o remount,nosuid /tmp
```

<a id="rec-2-4"></a>

### 2.4 Set noexec option for /tmp Partition (Scored)

*PDF pages 11-11*

> **Derived for automation** (not CIS text): mount /tmp: noexec

#### Profile Applicability

Level 1

#### Description

The `noexec` mount option specifies that the filesystem cannot contain executable binaries.

#### Rationale

Since the `/tmp` filesystem is only intended for temporary file storage, set this option to ensure that users cannot run executable binaries from `/tmp`.

#### Audit

Run the following commands to determine if the system is configured as recommended.

```
# grep /tmp /etc/fstab | grep noexec
# mount | grep /tmp | grep noexec
```

If either command emits no output then the system is not configured as recommended.

#### Remediation

Edit the `/etc/fstab` file and add `noexec` to the fourth field (mounting options). See the `fstab(5)` manual page for more information.

```
# mount -o remount,noexec /tmp
```

<a id="rec-2-5"></a>

### 2.5 Create Separate Partition for /var (Scored)

*PDF pages 11-12*

> **Derived for automation** (not CIS text): mount /var: separate partition

#### Profile Applicability

Level 1

#### Description

The `/var` directory is used by daemons and other system services to temporarily store dynamic data. Some directories created by these processes may be world-writable.

#### Rationale

Since the `/var` directory may contain world-writable files and directories, there is a risk of resource exhaustion if it is not bound to a separate partition.

#### Audit

Verify that there is a `/var` file partition in the `/etc/fstab` file.

```
# grep "[[:space:]]/var[[:space:]]" /etc/fstab
```

If the command emits no output then the system is not configured as recommended.

#### Remediation

For new installations, during installation create a custom partition setup and specify a separate partition for `/var`.

For systems that were previously installed, use the Logical Volume Manager (LVM) to create partitions.

#### References

1. AJ Lewis, "LVM HOWTO", http://tldp.org/HOWTO/LVM-HOWTO/

<a id="rec-2-6"></a>

### 2.6 Bind Mount the /var/tmp directory to /tmp (Scored)

*PDF pages 12-13*

#### Profile Applicability

Level 1

#### Description

The `/var/tmp` directory is normally a standalone directory in the `/var` file system. Binding `/var/tmp` to `/tmp` establishes an unbreakable link to `/tmp` that cannot be removed (even by the root user). It also allows `/var/tmp` to inherit the same mount options that `/tmp` owns, allowing `/var/tmp` to be protected in the same manner `/tmp` is protected. It will also prevent `/var` from filling up with temporary files as the contents of `/var/tmp` will actually reside in the file system containing `/tmp`.

#### Rationale

All programs that use `/var/tmp` and `/tmp` to read/write temporary files will always be written to the `/tmp` file system, preventing a user from running the `/var` file system out of space or trying to perform operations that have been blocked in the `/tmp` filesystem.

#### Audit

Perform the following to determine if the system is configured as recommended:

```
# grep -e "^/tmp" /etc/fstab | grep /var/tmp
/tmp /var/tmp none bind 0 0
# mount | grep -e "^/tmp" | grep /var/tmp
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

<a id="rec-2-7"></a>

### 2.7 Create Separate Partition for /var/log (Scored)

*PDF pages 13-14*

> **Derived for automation** (not CIS text): mount /var/log: separate partition

#### Profile Applicability

Level 1

#### Description

The `/var/log` directory is used by system services to store log data .

#### Rationale

There are two important reasons to ensure that system logs are stored on a separate partition: protection against resource exhaustion (since logs can grow quite large) and protection of audit data.

#### Audit

Verify that there is a `/var/log` file partition in the `/etc/fstab` file.

```
# grep "[[:space:]]/var/log[[:space:]]" /etc/fstab
```

If the command emits no output then the system is not configured as recommended.

#### Remediation

For new installations, during installation create a custom partition setup and specify a separate partition for `/var/log`.

For systems that were previously installed, use the Logical Volume Manager (LVM) to create partitions.

#### References

1. AJ Lewis, "LVM HOWTO", http://tldp.org/HOWTO/LVM-HOWTO/

<a id="rec-2-8"></a>

### 2.8 Create Separate Partition for /var/log/audit (Scored)

*PDF pages 14-15*

> **Derived for automation** (not CIS text): mount /var/log/audit: separate partition

#### Profile Applicability

Level 1

#### Description

The auditing daemon, `auditd`, stores log data in the `/var/log/audit` directory.

#### Rationale

There are two important reasons to ensure that data gathered by `auditd` is stored on a separate partition: protection against resource exhaustion (since the `audit.log` file can grow quite large) and protection of audit data. The audit daemon calculates how much free space is left and performs actions based on the results. If other processes (such as `syslog`) consume space in the same partition as `auditd`, it may not perform as desired.

#### Audit

Verify that there is a `/var/log/audit` file partition in the `/etc/fstab` file.

```
# grep "[[:space:]]/var/log/audit[[:space:]]" /etc/fstab
```

If the command emits no output then the system is not configured as recommended.

#### Remediation

For new installations, during installation create a custom partition setup and specify a separate partition for `/var/log/audit`.

For systems that were previously installed, use the Logical Volume Manager (LVM) to create partitions.

#### References

1. AJ Lewis, "LVM HOWTO", http://tldp.org/HOWTO/LVM-HOWTO/

<a id="rec-2-9"></a>

### 2.9 Create Separate Partition for /home (Scored)

*PDF pages 15-15*

> **Derived for automation** (not CIS text): mount /home: separate partition

#### Profile Applicability

Level 1

#### Description

The `/home` directory is used to support disk storage needs of local users.

#### Rationale

If the system is intended to support local users, create a separate partition for the `/home` directory to protect against resource exhaustion and restrict the type of files that can be stored under `/home`.

#### Audit

Verify that there is a `/home` file partition in the `/etc/fstab` file.

```
# grep "[[:space:]]/home[[:space:]]" /etc/fstab
```

If the command emits no output then the system is not configured as recommended.

#### Remediation

For new installations, during installation create a custom partition setup and specify a separate partition for `/home`.

For systems that were previously installed, use the Logical Volume Manager (LVM) to create partitions.

#### References

1. AJ Lewis, "LVM HOWTO", http://tldp.org/HOWTO/LVM-HOWTO/

<a id="rec-2-10"></a>

### 2.10 Add nodev Option to /home (Scored)

*PDF pages 15-16*

#### Profile Applicability

Level 1

#### Description

When set on a file system, this option prevents character and block special devices from being defined, or if they exist, from being used as character and block special devices.

#### Rationale

Since the user partitions are not intended to support devices, set this option to ensure that users cannot attempt to create block or character special devices.

**Note:** The actions in the item refer to the `/home` partition, which is the default user partition that is defined in many distributions. If you have created other user partitions, it is recommended that the Remediation and Audit steps be applied to these partitions as well.

#### Audit

Run the following commands to determine if the system is configured as recommended.

```
# grep /home /etc/fstab | grep nodev
# mount | grep /home | grep nodev
```

If either command emits no output then the system is not configured as recommended.

#### Remediation

Edit the `/etc/fstab` file and add `nodev` to the fourth field (mounting options). See the `fstab(5)` manual page for more information.

```
# mount -o remount,nodev /home
```

<a id="rec-2-11"></a>

### 2.11 Add nodev Option to Removable Media Partitions (Not Scored)

*PDF pages 16-17*

#### Profile Applicability

Level 1

#### Description

Set `nodev` on removable media to prevent character and block special devices that are present on the removable media from being treated as device files.

#### Rationale

Removable media containing character and block special devices could be used to circumvent security controls by allowing non-root users to access sensitive device files such as `/dev/kmem` or the raw disk partitions.

#### Audit

```
# grep <each removable media mountpoint> /etc/fstab Verify
that nodev is an option
```

#### Remediation

Edit the `/etc/fstab` file and add "`nodev`" to the fourth field (mounting options). Look for entries that have mount points that contain words such as floppy or cdrom. See the `fstab(5)` manual page for more information.

<a id="rec-2-12"></a>

### 2.12 Add noexec Option to Removable Media Partitions (Not Scored)

*PDF pages 17-17*

#### Profile Applicability

Level 1

#### Description

Set `noexec` on removable media to prevent programs from executing from the removable media.

#### Rationale

Setting this option on a file system prevents users from executing programs from the removable media. This deters users from being able to introduce potentially malicious software on the system.

#### Audit

```
# grep <each removable media mountpoint> /etc/fstab
```

**Note:** Verify that `noexec` is an option

#### Remediation

Edit the `/etc/fstab` file and add `noexec` to the fourth field (mounting options). Look for entries that have mount points that contain words such as floppy or cdrom. See the `fstab(5)` manual page for more information.

<a id="rec-2-13"></a>

### 2.13 Add nosuid Option to Removable Media Partitions (Not Scored)

*PDF pages 17-18*

#### Profile Applicability

Level 1

#### Description

Set `nosuid` on removable media to prevent `setuid` and `setgid` executable files that are on that media from being executed as `setuid` and `setgid`.

#### Rationale

Setting this option on a file system prevents users from introducing privileged programs onto the system and allowing non-root users to execute them.

#### Audit

```
# grep <each removable media mountpoint> /etc/fstab Verify
that nosuid is an option
```

#### Remediation

Edit the `/etc/fstab` file and add `nosuid` to the fourth field (mounting options). Look for entries that have mount points that contain words such as floppy or cdrom. See the `fstab(5)` manual page for more information.

<a id="rec-2-14"></a>

### 2.14 Add nodev Option to /run/shm Partition (Scored)

*PDF pages 18-19*

> **Derived for automation** (not CIS text): mount /run/shm: nodev

#### Profile Applicability

Level 1

#### Description

The `nodev` mount option specifies that the `/run/shm` (temporary filesystem stored in memory) cannot contain block or character special devices.

#### Rationale

Since the /run/shm filesystem is not intended to support devices, set this option to ensure that users cannot attempt to create special devices in `/run/shm` partitions.

#### Audit

Run the following commands to determine if the system is in configured as recommended:

```
# grep /run/shm /etc/fstab | grep nodev
# mount | grep /run/shm | grep nodev
```

If either command emits no output then the system is not configured as recommended.

#### Remediation

Edit the `/etc/fstab` file and add `nodev` to the fourth field (mounting options of entries that have mount points that contain `/run/shm`. See the `fstab(5)` manual page for more information.

```
# mount -o remount,nodev /run/shm
```

<a id="rec-2-15"></a>

### 2.15 Add nosuid Option to /run/shm Partition (Scored)

*PDF pages 19-19*

> **Derived for automation** (not CIS text): mount /run/shm: nosuid

#### Profile Applicability

Level 1

#### Description

The `nosuid` mount option specifies that the `/run/shm` (temporary filesystem stored in memory) will not execute `setuid` and `setgid` on executable programs as such, but rather execute them with the uid and gid of the user executing the program.

#### Rationale

Setting this option on a file system prevents users from introducing privileged programs onto the system and allowing non-root users to execute them.

#### Audit

Run the following commands to determine if the system is in configured as recommended:

```
# grep /run/shm /etc/fstab | grep nosuid
# mount | grep /run/shm | grep nosuid
```

If either command emits no output then the system is not configured as recommended.

#### Remediation

Edit the `/etc/fstab` file and add `nosuid` to the fourth field (mounting options). Look for entries that have mount points that contain `/run/shm`. See the `fstab(5)` manual page for more information.

```
# mount -o remount,nosuid /run/shm
```

<a id="rec-2-16"></a>

### 2.16 Add noexec Option to /run/shm Partition (Scored)

*PDF pages 19-20*

> **Derived for automation** (not CIS text): mount /run/shm: noexec

#### Profile Applicability

Level 1

#### Description

Set `noexec` on the shared memory partition to prevent programs from executing from there.

#### Rationale

Setting this option on a file system prevents users from executing programs from shared memory. This deters users from introducing potentially malicious software on the system.

#### Audit

Run the following commands to determine if the system is in configured as recommended:

```
# grep /run/shm /etc/fstab | grep noexec
# mount | grep /run/shm | grep noexec
```

If either command emits no output then the system is not configured as recommended.

#### Remediation

Edit the `/etc/fstab` file and add `noexec` to the fourth field (mounting options). Look for entries that have mount points that contain `/run/shm`. See the `fstab(5)` manual page for more information.

```
# mount -o remount,noexec /run/shm
```

<a id="rec-2-17"></a>

### 2.17 Set Sticky Bit on All World-Writable Directories (Scored)

*PDF pages 20-20*

#### Profile Applicability

Level 1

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
# df --local -P | awk {'if (NR!=1) print $6'} | xargs -I '{}' find '{}' -xdev -type d -perm -0002 2>/dev/null | xargs chmod a+t
```

<a id="rec-2-18"></a>

### 2.18 Disable Mounting of cramfs Filesystems (Not Scored)

*PDF pages 21-21*

> **Derived for automation** (not CIS text): kernel modules: cramfs

#### Profile Applicability

Level 2

#### Description

The `cramfs` filesystem type is a compressed read-only Linux filesystem embedded in small footprint systems. A `cramfs` image can be used without having to first decompress the image.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the server. If this filesystem type is not needed, disable it.

#### Audit

```
# /sbin/modprobe -n -v cramfs
install /bin/true #
/sbin/lsmod | grep cramfs <No
output>
```

#### Remediation

Edit or create the file `/etc/modprobe.d/CIS.conf` and add the following line:

```
install cramfs /bin/true
```

<a id="rec-2-19"></a>

### 2.19 Disable Mounting of freevxfs Filesystems (Not Scored)

*PDF pages 21-22*

> **Derived for automation** (not CIS text): kernel modules: freevxfs

#### Profile Applicability

Level 2

#### Description

The `freevxfs` filesystem type is a free version of the Veritas type filesystem. This is the primary filesystem type for HP-UX operating systems.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the server. If this filesystem type is not needed, disable it.

#### Audit

```
# /sbin/modprobe -n -v freevxfs
install /bin/true
# /sbin/lsmod | grep freexvfs <No
output>
```

#### Remediation

Edit or create the file `/etc/modprobe.d/CIS.conf` and add the following line:

```
install freevxfs /bin/true
```

<a id="rec-2-20"></a>

### 2.20 Disable Mounting of jffs2 Filesystems (Not Scored)

*PDF pages 22-22*

> **Derived for automation** (not CIS text): kernel modules: jffs2

#### Profile Applicability

Level 2

#### Description

The `jffs2` (journaling flash filesystem 2) filesystem type is a log-structured filesystem used in flash memory devices.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the server. If this filesystem type is not needed, disable it.

#### Audit

```
# /sbin/modprobe -n -v jffs2
install /bin/true #
/sbin/lsmod | grep jffs2 <No
output>
```

#### Remediation

Edit or create the file `/etc/modprobe.d/CIS.conf` and add the following line:

```
install jffs2 /bin/true
```

<a id="rec-2-21"></a>

### 2.21 Disable Mounting of hfs Filesystems (Not Scored)

*PDF pages 22-23*

> **Derived for automation** (not CIS text): kernel modules: hfs

#### Profile Applicability

Level 2

#### Description

The `hfs` filesystem type is a hierarchical filesystem that allows you to mount Mac OS filesystems.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the server. If this filesystem type is not needed, disable it.

#### Audit

```
# /sbin/modprobe -n -v hfs
install /bin/true #
/sbin/lsmod | grep hfs <No
output>
```

#### Remediation

Edit or create the file `/etc/modprobe.d/CIS.conf` and add the following line:

```
install hfs /bin/true
```

<a id="rec-2-22"></a>

### 2.22 Disable Mounting of hfsplus Filesystems (Not Scored)

*PDF pages 23-23*

> **Derived for automation** (not CIS text): kernel modules: hfsplus

#### Profile Applicability

Level 2

#### Description

The `hfsplus` filesystem type is a hierarchical filesystem designed to replace `hfs` that allows you to mount Mac OS filesystems.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the server. If this filesystem type is not needed, disable it.

#### Audit

```
# /sbin/modprobe -n -v hfsplus
install /bin/true
# /sbin/lsmod | grep hfsplus <No
output>
```

#### Remediation

Edit or create the file `/etc/modprobe.d/CIS.conf` and add the following line:

```
install hfsplus /bin/true
```

<a id="rec-2-23"></a>

### 2.23 Disable Mounting of squashfs Filesystems (Not Scored)

*PDF pages 24-24*

> **Derived for automation** (not CIS text): kernel modules: squashfs

#### Profile Applicability

Level 2

#### Description

The `squashfs` filesystem type is a compressed read-only Linux filesystem embedded in small footprint systems (similar to `cramfs`). A `squashfs` image can be used without having to first decompress the image.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the server. If this filesystem type is not needed, disable it.

#### Audit

```
# /sbin/modprobe -n -v squashfs
install /bin/true
# /sbin/lsmod | grep squashfs <No
output>
```

#### Remediation

Edit or create the file `/etc/modprobe.d/CIS.conf` and add the following line:

```
install squashfs /bin/true
```

<a id="rec-2-24"></a>

### 2.24 Disable Mounting of udf Filesystems (Not Scored)

*PDF pages 24-25*

> **Derived for automation** (not CIS text): kernel modules: udf

#### Profile Applicability

Level 2

#### Description

The `udf` filesystem type is the universal disk format used to implement ISO/IEC 13346 and ECMA-167 specifications. This is an open vendor filesystem type for data storage on a broad range of media. This filesystem type is necessary to support writing DVDs and newer optical disc formats.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the server. If this filesystem type is not needed, disable it.

#### Audit

```
# /sbin/modprobe -n -v udf
install /bin/true #
/sbin/lsmod | grep udf <No
output>
```

#### Remediation

Edit or create the file `/etc/modprobe.d/CIS.conf` and add the following line:

```
install udf /bin/true
```

<a id="rec-2-25"></a>

### 2.25 Disable Automounting (Scored)

*PDF pages 25-25*

#### Profile Applicability

Level 1

#### Description

`autofs` allows automatic mounting of devices, typically including CD/DVDs and USB drives.

#### Rationale

With automounting enabled anyone with physical access could attach a USB drive or disc and have it's contents available in system even if they lacked permissions to mount it themselves.

#### Audit

Ensure no start conditions listed for `autofs`:

```
# initctl show-config autofs autofs
```

#### Remediation

Remove or comment out start lines in `/etc/init/autofs.conf`:

```
#start on runlevel [2345]
```
