# CIS Ubuntu Linux 18.04 LTS Benchmark v2.0.1

[Back to index](../README.md)

## 1 Initial Setup

Items in this section are advised for all systems, but may be difficult or require extensive preparation after the initial setup of the system.

## 1.1 Filesystem Configuration

Directories that are used for system-wide functions can be further protected by placing them on separate partitions. This provides protection for resource exhaustion and enables the use of mounting options that are applicable to the directory's intended use. Users' data can be stored on separate partitions and have stricter mount options. A user partition is a filesystem that has been established for use by the users and does not contain software for system operations.

The recommendations in this section are easier to perform during initial system installation. If the system is already installed, it is recommended that a full backup be performed before repartitioning the system.

**Note:** If you are repartitioning a system that has already been installed, make sure the data has been copied over to the new partition, unmount it and then remove the data from the directory that was in the old partition. Otherwise it will still consume space in the old partition that will be masked when the new filesystem is mounted. For example, if a system is in single-user mode with no filesystems mounted and the administrator adds a lot of data to the `/tmp` directory, this data will still consume space in `/` once the `/tmp` filesystem is mounted unless it is removed first.

## 1.1.1 Disable unused filesystems

A number of uncommon filesystem types are supported under Linux. Removing support for unneeded filesystem types reduces the local attack surface of the system. If a filesystem type is not needed it should be disabled. Native Linux file systems are designed to ensure that built-in security controls function as expected. Non-native filesystems can lead to unexpected consequences to both the security and functionality of the system and should be used with caution. Many filesystems are created for niche use cases and are not maintained and supported as the operating systems are updated and patched. Users of non-native filesystems should ensure that there is attention and ongoing support for them, especially in light of frequent operating system changes.

Standard network connectivity and Internet access to cloud storage may make the use of non-standard filesystem formats to directly attach heterogeneous devices much less attractive.

**Note**: This should not be considered a comprehensive list of filesystems. You may wish to consider additions to those listed here for your environment.

<a id="rec-1-1-1-1"></a>

### 1.1.1.1 Ensure mounting of cramfs filesystems is disabled (Scored)

*PDF pages 24-25*

> **Derived for automation** (not CIS text): kernel modules: cramfs

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `cramfs` filesystem type is a compressed read-only Linux filesystem embedded in small footprint systems. A `cramfs` image can be used without having to first decompress the image.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the server. If this filesystem type is not needed, disable it.

#### Audit

Run the following commands and verify the output is as indicated:

```
# modprobe -n -v cramfs | grep -v mtd

install /bin/true
```

```
# lsmod | grep cramfs

<No output>
```

#### Remediation

Edit or create a file in the `/etc/modprobe.d/` directory ending in .conf Example: `vi /etc/modprobe.d/cramfs.conf` and add the following line:

```
install cramfs /bin/true
```

Run the following command to unload the `cramfs` module:

```
# rmmod cramfs
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-1-1-1-2"></a>

### 1.1.1.2 Ensure mounting of freevxfs filesystems is disabled (Scored)

*PDF pages 26-27*

> **Derived for automation** (not CIS text): kernel modules: freevxfs

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `freevxfs` filesystem type is a free version of the Veritas type filesystem. This is the primary filesystem type for HP-UX operating systems.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the system. If this filesystem type is not needed, disable it.

#### Audit

Run the following commands and verify the output is as indicated:

```
# modprobe -n -v freevxfs

install /bin/true
```

```
# lsmod | grep freevxfs

<No output>
```

#### Remediation

Edit or create a file in the `/etc/modprobe.d/` directory ending in .conf Example: `vi /etc/modprobe.d/freevxfs.conf` and add the following line:

```
install freevxfs /bin/true
```

Run the following command to unload the `freevxfs` module:

```
rmmod freevxfs
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-1-1-1-3"></a>

### 1.1.1.3 Ensure mounting of jffs2 filesystems is disabled (Scored)

*PDF pages 28-29*

> **Derived for automation** (not CIS text): kernel modules: jffs2

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `jffs2` (journaling flash filesystem 2) filesystem type is a log-structured filesystem used in flash memory devices.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the system. If this filesystem type is not needed, disable it.

#### Audit

Run the following commands and verify the output is as indicated:

```
# modprobe -n -v jffs2 | grep -v mtd

install /bin/true
```

```
# lsmod | grep jffs2

<No output>
```

#### Remediation

Edit or create a file in the `/etc/modprobe.d/` directory ending in .conf Example: `vi /etc/modprobe.d/jffs2.conf` and add the following line:

```
install jffs2 /bin/true
```

Run the following command to unload the `jffs2` module:

```
# rmmod jffs2
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-1-1-1-4"></a>

### 1.1.1.4 Ensure mounting of hfs filesystems is disabled (Scored)

*PDF pages 30-31*

> **Derived for automation** (not CIS text): kernel modules: hfs

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `hfs` filesystem type is a hierarchical filesystem that allows you to mount Mac OS filesystems.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the system. If this filesystem type is not needed, disable it.

#### Audit

Run the following commands and verify the output is as indicated:

```
# modprobe -n -v hfs

install /bin/true
```

```
# lsmod | grep hfs

<No output>
```

#### Remediation

Edit or create a file in the `/etc/modprobe.d/` directory ending in .conf Example: `vi /etc/modprobe.d/hfs.conf` and add the following line:

```
install hfs /bin/true
```

Run the following command to unload the `hfs` module:

```
# rmmod hfs
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-1-1-1-5"></a>

### 1.1.1.5 Ensure mounting of hfsplus filesystems is disabled (Scored)

*PDF pages 32-33*

> **Derived for automation** (not CIS text): kernel modules: hfsplus

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `hfsplus` filesystem type is a hierarchical filesystem designed to replace `hfs` that allows you to mount Mac OS filesystems.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the system. If this filesystem type is not needed, disable it.

#### Audit

Run the following commands and verify the output is as indicated:

```
# modprobe -n -v hfsplus

install /bin/true
```

```
# lsmod | grep hfsplus

<No output>
```

#### Remediation

Edit or create a file in the `/etc/modprobe.d/` directory ending in .conf Example: `vi /etc/modprobe.d/hfsplus.conf` and add the following line:

```
install hfsplus /bin/true
```

Run the following command to unload the `hfsplus` module:

```
# rmmod hfsplus
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-1-1-1-6"></a>

### 1.1.1.6 Ensure mounting of squashfs filesystems is disabled (Scored)

*PDF pages 34-35*

> **Derived for automation** (not CIS text): kernel modules: squashfs

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `squashfs` filesystem type is a compressed read-only Linux filesystem embedded in small footprint systems (similar to `cramfs` ). A `squashfs` image can be used without having to first decompress the image.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the system. If this filesystem type is not needed, disable it.

#### Audit

Run the following commands and verify the output is as indicated:

```
# modprobe --showconfig | grep squashfs

install /bin/true
```

```
# lsmod | grep squashfs

<No output>
```

#### Remediation

Edit or create a file in the `/etc/modprobe.d/` directory ending in .conf Example: `vi /etc/modprobe.d/squashfs.conf` and add the following line:

```
install squashfs /bin/true
```

Run the following command to unload the `squashfs` module:

```
# rmmod squashfs
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-1-1-1-7"></a>

### 1.1.1.7 Ensure mounting of udf filesystems is disabled (Scored)

*PDF pages 36-37*

> **Derived for automation** (not CIS text): kernel modules: udf

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `udf` filesystem type is the universal disk format used to implement ISO/IEC 13346 and ECMA-167 specifications. This is an open vendor filesystem type for data storage on a broad range of media. This filesystem type is necessary to support writing DVDs and newer optical disc formats.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the system. If this filesystem type is not needed, disable it.

#### Audit

Run the following commands and verify the output is as indicated:

```
# modprobe -n -v udf | grep -v crc-itu-t

install /bin/true
```

```
# lsmod | grep udf

<No output>
```

#### Remediation

Edit or create a file in the `/etc/modprobe.d/` directory ending in .conf Example: `vi /etc/modprobe.d/udf.conf` and add the following line:

```
install udf /bin/true
```

Run the following command to unload the `udf` module:

```
# rmmod udf
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-1-1-1-8"></a>

### 1.1.1.8 Ensure mounting of FAT filesystems is limited (Not Scored)

*PDF pages 38-39*

> **Derived for automation** (not CIS text): kernel modules: vfat FAT

#### Profile Applicability

  Level 2 - Workstation

  Level 2 - Server

#### Description

The `FAT` filesystem format is primarily used on older windows systems and portable USB drives or flash modules. It comes in three types `FAT12` , `FAT16` , and `FAT32` all of which are supported by the `vfat` kernel module.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the system. If this filesystem type is not needed, disable it.

#### Impact

The `FAT` filesystem format is used by UEFI systems for the EFI boot partition. Disabling the vfat module can prevent boot on UEFI systems.

`FAT` filesystems are often used on portable USB sticks and other flash media which are commonly used to transfer files between workstations, removing VFAT support may prevent the ability to transfer files in this way.

#### Audit

If utilizing UEFI the `FAT` filesystem format is required. If this case, ensure that the `FAT` filesystem is only used where appropriate Run the following command

```
grep -E -i '\svfat\s' /etc/fstab
```

And review that any output is appropriate for your environment If not utilizing UEFI Run the following commands and verify the output is as indicated:

```
# modprobe --showconfig | grep vfat

install vfat /bin/true
```

```
# lsmod | grep vfat

<No output>
```

#### Remediation

Edit or create a file in the /etc/modprobe.d/ directory ending in .conf Example: `vi /etc/modprobe.d/vfat.conf`

```
install vfat /bin/true
```

Run the following command to unload the `vfat` module:

```
# rmmod vfat
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-1-1-2"></a>

### 1.1.2 Ensure /tmp is configured (Scored)

*PDF pages 40-42*

> **Derived for automation** (not CIS text): systemctl is-enabled: tmp.mount

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `/tmp` directory is a world-writable directory used for temporary storage by all users and some applications.

#### Rationale

Making /tmp its own file system allows an administrator to set the noexec option on the mount, making /tmp useless for an attacker to install executable code. It would also prevent an attacker from establishing a hardlink to a system setuid program and wait for it to be updated. Once the program was updated, the hardlink would be broken and the attacker would have his own copy of the program. If the program happened to have a security vulnerability, the attacker could continue to exploit the known flaw.

This can be accomplished by either mounting tmpfs to /tmp, or creating a separate partition for /tmp.

#### Impact

Since the `/tmp` directory is intended to be world-writable, there is a risk of resource exhaustion if it is not bound to a separate partition.

Running out of /tmp space is a problem regardless of what kind of filesystem lies under it, but in a default installation a disk-based /tmp will essentially have the whole disk available, as it only creates a single / partition. On the other hand, a RAM-based /tmp as with tmpfs will almost certainly be much smaller, which can lead to applications filling up the filesystem much more easily.

/tmp utalizing tmpfs can be resized using the size={size} parameter on the Options line on the tmp.mount file

#### Audit

Run the following command and verify output shows `/tmp` is mounted:

```
# mount | grep -E '\s/tmp\s'

tmpfs on /tmp type tmpfs (rw,nosuid,nodev,noexec,relatime)
```

Run the following command and verify that tmpfs has been mounted to, or a system partition has been created for `/tmp`

```
#  grep -E '\s/tmp\s' /etc/fstab | grep -E -v '^\s*#'

tmpfs   /tmp    tmpfs   defaults,noexec,nosuid,nodev 0   0
```

OR

```
# systemctl is-enabled tmp.mount
```

```
enabled
```

#### Remediation

Configure `/etc/fstab` as appropriate.

**Example:**

```
tmpfs
        /tmp
               tmpfs     defaults,rw,nosuid,nodev,noexec,relatime  0 0
```

OR Run the following commands to enable systemd `/tmp` mounting:

```
systemctl unmask tmp.mount
systemctl enable tmp.mount
```

Edit `/etc/systemd/system/local-fs.target.wants/tmp.mount` to configure the `/tmp` mount:

```
[Mount]
What=tmpfs
Where=/tmp
Type=tmpfs
Options=mode=1777,strictatime,noexec,nodev,nosuid
```

#### References

1. AJ Lewis, "LVM HOWTO", http://tldp.org/HOWTO/LVM-HOWTO/

2. https://www.freedesktop.org/wiki/Software/systemd/APIFileSystems/

**Notes:**

If an entry for /tmp exists in /etc/fstab it will take precedence over entries in the tmp.mount file

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-1-1-3"></a>

### 1.1.3 Ensure nodev option set on /tmp partition (Scored)

*PDF pages 43-44*

> **Derived for automation** (not CIS text): mount /tmp: nodev

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `nodev` mount option specifies that the filesystem cannot contain special devices.

#### Rationale

Since the `/tmp` filesystem is not intended to support devices, set this option to ensure that users cannot attempt to create block or character special devices in `/tmp` .

#### Audit

Verify that the `nodev` option is set if a `/tmp` partition exists Run the following command and verify that nothing is returned:

```
# mount | grep -E '\s/tmp\s' | grep -v nodev
```

#### Remediation

Edit the `/etc/fstab` file and add `nodev` to the fourth field (mounting options) for the `/tmp` partition. See the `fstab(5)` manual page for more information. Run the following command to remount `/tmp` :

```
# mount -o remount,nodev /tmp
```

**OR** If systemd `tmp.mount` is configured: Edit `/etc/systemd/system/local-fs.target.wants/tmp.mount` to add `nodev` to the `/tmp` mount options:

```
[Mount]
Options=mode=1777,strictatime,noexec,nodev,nosuid
```

Run the following command to remount `/tmp` :

```
# mount -o remount,nodev /tmp
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-1-1-4"></a>

### 1.1.4 Ensure nosuid option set on /tmp partition (Scored)

*PDF pages 45-46*

> **Derived for automation** (not CIS text): mount /tmp: nosuid

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `nosuid` mount option specifies that the filesystem cannot contain `setuid` files.

#### Rationale

Since the `/tmp` filesystem is only intended for temporary file storage, set this option to ensure that users cannot create `setuid` files in `/tmp` .

#### Audit

Verify that the `nosuid` option is set if a `/tmp` partition exists Run the following command and verify that nothing is returned:

```
# mount | grep -E '\s/tmp\s' | grep -v nosuid
```

#### Remediation

Edit the `/etc/fstab` file and add `nosuid` to the fourth field (mounting options) for the `/tmp` partition. See the `fstab(5)` manual page for more information. Run the following command to remount `/tmp` :

```
# mount -o remount,nosuid /tmp
```

OR Edit `/etc/systemd/system/local-fs.target.wants/tmp.mount` to add `nosuid` to the `/tmp` mount options:

```
[Mount]
Options=mode=1777,strictatime,noexec,nodev,nosuid
```

Run the following command to remount `/tmp` :

```
# mount -o remount,nosuid /tmp
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-1-1-5"></a>

### 1.1.5 Ensure noexec option set on /tmp partition (Scored)

*PDF pages 47-48*

> **Derived for automation** (not CIS text): mount /tmp: noexec

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `noexec` mount option specifies that the filesystem cannot contain executable binaries.

#### Rationale

Since the `/tmp` filesystem is only intended for temporary file storage, set this option to ensure that users cannot run executable binaries from `/tmp` .

#### Audit

Verify that the `noexec` option is set if a `/tmp` partition exists Run the following command and verify that nothing is returned:

```
# mount | grep -E '\s/tmp\s' | grep -v noexec
```

#### Remediation

Edit the `/etc/fstab` file and add `noexec` to the fourth field (mounting options) for the `/tmp` partition. See the `fstab(5)` manual page for more information. Run the following command to remount `/tmp` :

```
# mount -o remount,noexec /tmp
```

or Edit `/etc/systemd/system/local-fs.target.wants/tmp.mount` to add `noexec` to the `/tmp` mount options:

```
[Mount]
Options=mode=1777,strictatime,noexec,nodev,nosuid
```

Run the following command to remount `/tmp` :

```
# mount -o remount,noexec /tmp
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner |  |  |  |

<a id="rec-1-1-6"></a>

### 1.1.6 Ensure separate partition exists for /var (Scored)

*PDF pages 49-50*

> **Derived for automation** (not CIS text): mount /var: separate partition

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

#### Description

The `/var` directory is used by daemons and other system services to temporarily store dynamic data. Some directories created by these processes may be world-writable.

#### Rationale

Since the `/var` directory may contain world-writable files and directories, there is a risk of resource exhaustion if it is not bound to a separate partition.

#### Impact

Resizing filesystems is a common activity in cloud-hosted servers. Separate filesystem partitions may prevent successful resizing, or may require the installation of additional tools solely for the purpose of resizing operations. The use of these additional tools may introduce their own security considerations.

#### Audit

Run the following command and verify output shows `/var` is mounted:

```
# mount | grep -E '\s/var\s'
/dev/xvdg1 on /var type ext4 (rw,relatime,data=ordered)
```

#### Remediation

For new installations, during installation create a custom partition setup and specify a separate partition for `/var` . For systems that were previously installed, create a new partition and configure `/etc/fstab` as appropriate.

#### References

1. AJ Lewis, "LVM HOWTO", http://tldp.org/HOWTO/LVM-HOWTO/

**Notes:**

When modifying `/var` it is advisable to bring the system to emergency mode (so auditd is not running), rename the existing directory, mount the new file system, and migrate the data over before returning to multiuser mode.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-1-1-7"></a>

### 1.1.7 Ensure separate partition exists for /var/tmp (Scored)

*PDF pages 51-52*

> **Derived for automation** (not CIS text): mount /var/tmp: separate partition

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

#### Description

The `/var/tmp` directory is a world-writable directory used for temporary storage by all users and some applications.

#### Rationale

Since the `/var/tmp` directory is intended to be world-writable, there is a risk of resource exhaustion if it is not bound to a separate partition. In addition, making `/var/tmp` its own file system allows an administrator to set the `noexec` option on the mount, making `/var/tmp` useless for an attacker to install executable code. It would also prevent an attacker from establishing a hardlink to a system `setuid` program and wait for it to be updated. Once the program was updated, the hardlink would be broken and the attacker would have his own copy of the program. If the program happened to have a security vulnerability, the attacker could continue to exploit the known flaw.

#### Impact

Resizing filesystems is a common activity in cloud-hosted servers. Separate filesystem partitions may prevent successful resizing, or may require the installation of additional tools solely for the purpose of resizing operations. The use of these additional tools may introduce their own security considerations.

#### Audit

Run the following command and verify output shows `/var/tmp` is mounted:

```
# mount | grep /var/tmp
<device> on /var/tmp type ext4 (rw,nosuid,nodev,noexec,relatime)
```

#### Remediation

For new installations, during installation create a custom partition setup and specify a separate partition for `/var/tmp` . For systems that were previously installed, create a new partition and configure `/etc/fstab` as appropriate.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-1-1-8"></a>

### 1.1.8 Ensure nodev option set on /var/tmp partition (Scored)

*PDF pages 53-53*

> **Derived for automation** (not CIS text): mount /var/tmp: nodev

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `nodev` mount option specifies that the filesystem cannot contain special devices.

#### Rationale

Since the `/var/tmp` filesystem is not intended to support devices, set this option to ensure that users cannot attempt to create block or character special devices in `/var/tmp` .

#### Audit

Verify that the `nodev` option is set if a `/var/tmp` partition exists. Run the following command and verify that nothing is returned:

```
# mount | grep -E '\s/var/tmp\s' | grep -v nodev
```

#### Remediation

Edit the `/etc/fstab` file and add `nodev` to the fourth field (mounting options) for the `/var/tmp` partition. See the `fstab(5)` manual page for more information. Run the following command to remount `/var/tmp` :

```
# mount -o remount,nodev /var/tmp
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-1-1-9"></a>

### 1.1.9 Ensure nosuid option set on /var/tmp partition (Scored)

*PDF pages 54-54*

> **Derived for automation** (not CIS text): mount /var/tmp: nosuid

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `nosuid` mount option specifies that the filesystem cannot contain `setuid` files.

#### Rationale

Since the `/var/tmp` filesystem is only intended for temporary file storage, set this option to ensure that users cannot create `setuid` files in `/var/tmp` .

#### Audit

Verify that the `nosuid` option is set if a `/var/tmp` partition exists. Run the following command and verify that nothing is returned:

```
# mount | grep -E '\s/var/tmp\s' | grep -v nosuid
```

#### Remediation

Edit the `/etc/fstab` file and add `nosuid` to the fourth field (mounting options) for the `/var/tmp` partition. See the `fstab(5)` manual page for more information. Run the following command to remount `/var/tmp` :

```
# mount -o remount,nosuid /var/tmp
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-1-1-10"></a>

### 1.1.10 Ensure noexec option set on /var/tmp partition (Scored)

*PDF pages 55-55*

> **Derived for automation** (not CIS text): mount /var/tmp: noexec

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `noexec` mount option specifies that the filesystem cannot contain executable binaries.

#### Rationale

Since the `/var/tmp` filesystem is only intended for temporary file storage, set this option to ensure that users cannot run executable binaries from `/var/tmp` .

#### Audit

Verify that the `noexec` option is set if a `/var/tmp` partition exists. Run the following command and verify that nothing is returned:

```
# mount | grep -E '\s/var/tmp\s' | grep -v noexec
```

#### Remediation

Edit the `/etc/fstab` file and add `noexec` to the fourth field (mounting options) for the `/var/tmp` partition. See the `fstab(5)` manual page for more information. Run the following command to remount `/var/tmp` :

```
# mount -o remount,noexec /var/tmp
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner |  |  |  |

<a id="rec-1-1-11"></a>

### 1.1.11 Ensure separate partition exists for /var/log (Scored)

*PDF pages 56-57*

> **Derived for automation** (not CIS text): mount /var/log: separate partition

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

#### Description

The `/var/log` directory is used by system services to store log data .

#### Rationale

There are two important reasons to ensure that system logs are stored on a separate partition: protection against resource exhaustion (since logs can grow quite large) and protection of audit data.

#### Impact

Resizing filesystems is a common activity in cloud-hosted servers. Separate filesystem partitions may prevent successful resizing, or may require the installation of additional tools solely for the purpose of resizing operations. The use of these additional tools may introduce their own security considerations.

#### Audit

Run the following command and verify output shows `/var/log` is mounted:

```
# mount | grep /var/log
/dev/xvdh1 on /var/log type ext4 (rw,relatime,data=ordered)
```

#### Remediation

For new installations, during installation create a custom partition setup and specify a separate partition for `/var/log` . For systems that were previously installed, create a new partition and configure `/etc/fstab` as appropriate.

#### References

1. AJ Lewis, "LVM HOWTO", http://tldp.org/HOWTO/LVM-HOWTO/

**Notes:**

When modifying `/var/log` it is advisable to bring the system to emergency mode (so auditd is not running), rename the existing directory, mount the new file system, and migrate the data over before returning to multiuser mode.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  |  |  |

<a id="rec-1-1-12"></a>

### 1.1.12 Ensure separate partition exists for /var/log/audit (Scored)

*PDF pages 58-59*

> **Derived for automation** (not CIS text): mount /var/log/audit: separate partition

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

#### Description

The auditing daemon, `auditd` , stores log data in the `/var/log/audit` directory.

#### Rationale

There are two important reasons to ensure that data gathered by `auditd` is stored on a separate partition: protection against resource exhaustion (since the `audit.log` file can grow quite large) and protection of audit data. The audit daemon calculates how much free space is left and performs actions based on the results. If other processes (such as `syslog` ) consume space in the same partition as `auditd` , it may not perform as desired.

#### Impact

Resizing filesystems is a common activity in cloud-hosted servers. Separate filesystem partitions may prevent successful resizing, or may require the installation of additional tools solely for the purpose of resizing operations. The use of these additional tools may introduce their own security considerations.

#### Audit

Run the following command and verify output shows `/var/log/audit` is mounted:

```
# mount | grep /var/log/audit
/dev/xvdi1 on /var/log/audit type ext4 (rw,relatime,data=ordered)
```

#### Remediation

For new installations, during installation create a custom partition setup and specify a separate partition for `/var/log/audit` . For systems that were previously installed, create a new partition and configure `/etc/fstab` as appropriate.

#### References

1. AJ Lewis, "LVM HOWTO", http://tldp.org/HOWTO/LVM-HOWTO/

**Notes:**

When modifying `/var/log/audit` it is advisable to bring the system to emergency mode (so auditd is not running), rename the existing directory, mount the new file system, and migrate the data over before returning to multiuser mode.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  |  |  |

<a id="rec-1-1-13"></a>

### 1.1.13 Ensure separate partition exists for /home (Scored)

*PDF pages 60-61*

> **Derived for automation** (not CIS text): mount /home: separate partition

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

#### Description

The `/home` directory is used to support disk storage needs of local users.

#### Rationale

If the system is intended to support local users, create a separate partition for the `/home` directory to protect against resource exhaustion and restrict the type of files that can be stored under `/home` .

#### Impact

Resizing filesystems is a common activity in cloud-hosted servers. Separate filesystem partitions may prevent successful resizing, or may require the installation of additional tools solely for the purpose of resizing operations. The use of these additional tools may introduce their own security considerations.

#### Audit

Run the following command and verify output shows `/home` is mounted:

```
# mount | grep /home
/dev/xvdf1 on /home type ext4 (rw,nodev,relatime,data=ordered)
```

#### Remediation

For new installations, during installation create a custom partition setup and specify a separate partition for `/home` . For systems that were previously installed, create a new partition and configure `/etc/fstab` as appropriate.

#### References

1. AJ Lewis, "LVM HOWTO", http://tldp.org/HOWTO/LVM-HOWTO/

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-1-1-14"></a>

### 1.1.14 Ensure nodev option set on /home partition (Scored)

*PDF pages 62-62*

> **Derived for automation** (not CIS text): mount /home: nodev

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `nodev` mount option specifies that the filesystem cannot contain special devices.

#### Rationale

Since the user partitions are not intended to support devices, set this option to ensure that users cannot attempt to create block or character special devices.

#### Audit

Verify that the `nodev` option is set if a `/home` partition exists. Run the following command and verify that nothing is returned:

```
# mount | grep -E '\s/home\s' | grep -v nodev
```

#### Remediation

Edit the `/etc/fstab` file and add `nodev` to the fourth field (mounting options) for the `/home` partition. See the `fstab(5)` manual page for more information.

```
# mount -o remount,nodev /home
```

**Notes:**

The actions in this recommendation refer to the `/home`partition, which is the default user partition that is defined in many distributions. If you have created other user partitions, it is recommended that the Remediation and Audit steps be applied to these partitions as well.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-1-1-15"></a>

### 1.1.15 Ensure nodev option set on /dev/shm partition (Scored)

*PDF pages 63-64*

> **Derived for automation** (not CIS text): mount /dev/shm: nodev

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `nodev` mount option specifies that the filesystem cannot contain special devices.

#### Rationale

Since the `/dev/shm` filesystem is not intended to support devices, set this option to ensure that users cannot attempt to create special devices in `/dev/shm` partitions.

#### Audit

Verify that the `nodev` option is set if a `/dev/shm` partition exists. Run the following command and verify that nothing is returned:

```
# mount | grep -E '\s/dev/shm\s' | grep -v nodev
```

#### Remediation

Edit the `/etc/fstab` file and add `nodev` to the fourth field (mounting options) for the `/dev/shm` partition. See the `fstab(5)` manual page for more information. Run the following command to remount `/dev/shm` :

```
# mount -o remount,nodev /dev/shm
```

**Notes:**

Some distributions mount `/dev/shm` through other means and require `/dev/shm` to be added to `/etc/fstab` even though it is already being mounted on boot. Others may configure `/dev/shm` in other locations and may override `/etc/fstab` configuration. Consult the documentation appropriate for your distribution.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-1-1-16"></a>

### 1.1.16 Ensure nosuid option set on /dev/shm partition (Scored)

*PDF pages 65-66*

> **Derived for automation** (not CIS text): mount /dev/shm: nosuid

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `nosuid` mount option specifies that the filesystem cannot contain `setuid` files.

#### Rationale

Setting this option on a file system prevents users from introducing privileged programs onto the system and allowing non-root users to execute them.

#### Audit

Verify that the `nosuid` option is set if a `/dev/shm` partition exists. Run the following command and verify that nothing is returned:

```
# mount | grep -E '\s/dev/shm\s' | grep -v nosuid
```

#### Remediation

Edit the `/etc/fstab` file and add `nosuid` to the fourth field (mounting options) for the `/dev/shm` partition. See the `fstab(5)` manual page for more information. Run the following command to remount `/dev/shm` :

```
# mount -o remount,nosuid /dev/shm
```

**Notes:**

Some distributions mount `/dev/shm` through other means and require `/dev/shm` to be added to `/etc/fstab` even though it is already being mounted on boot. Others may configure `/dev/shm` in other locations and may override `/etc/fstab` configuration. Consult the documentation appropriate for your distribution.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-1-1-17"></a>

### 1.1.17 Ensure noexec option set on /dev/shm partition (Scored)

*PDF pages 67-68*

> **Derived for automation** (not CIS text): mount /dev/shm: noexec

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `noexec` mount option specifies that the filesystem cannot contain executable binaries.

#### Rationale

Setting this option on a file system prevents users from executing programs from shared memory. This deters users from introducing potentially malicious software on the system.

#### Audit

Verify that the `noexec` option is set if a `/dev/shm` partition exists. Run the following command and verify that nothing is returned:

```
# mount | grep -E '\s/dev/shm\s' | grep -v noexec
```

#### Remediation

Edit the `/etc/fstab` file and add `noexec` to the fourth field (mounting options) for the `/dev/shm` partition. See the `fstab(5)` manual page for more information. Run the following command to remount `/dev/shm`:

```
# mount -o remount,noexec /dev/shm
```

**Notes:**

Some distributions mount `/dev/shm` through other means and require `/dev/shm` to be added to `/etc/fstab` even though it is already being mounted on boot. Others may configure `/dev/shm` in other locations and may override `/etc/fstab` configuration. Consult the documentation appropriate for your distribution.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner |  |  |  |

<a id="rec-1-1-18"></a>

### 1.1.18 Ensure nodev option set on removable media partitions (Not Scored)

*PDF pages 69-69*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `nodev` mount option specifies that the filesystem cannot contain special devices.

#### Rationale

Removable media containing character and block special devices could be used to circumvent security controls by allowing non-root users to access sensitive device files such as `/dev/kmem` or the raw disk partitions.

#### Audit

Run the following command and verify that the `nodev` option is set on all removable media partitions.

```
# mount
```

#### Remediation

Edit the `/etc/fstab` file and add `nodev` to the fourth field (mounting options) of all removable media partitions. Look for entries that have mount points that contain words such as floppy or cdrom. See the `fstab(5)` manual page for more information.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-1-1-19"></a>

### 1.1.19 Ensure nosuid option set on removable media partitions (Not Scored)

*PDF pages 70-70*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `nosuid` mount option specifies that the filesystem cannot contain `setuid` files.

#### Rationale

Setting this option on a file system prevents users from introducing privileged programs onto the system and allowing non-root users to execute them.

#### Audit

Run the following command and verify that the `nosuid` option is set on all removable media partitions.

```
# mount
```

#### Remediation

Edit the `/etc/fstab` file and add `nosuid` to the fourth field (mounting options) of all removable media partitions. Look for entries that have mount points that contain words such as floppy or cdrom. See the `fstab(5)` manual page for more information.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-1-1-20"></a>

### 1.1.20 Ensure noexec option set on removable media partitions (Not Scored)

*PDF pages 71-71*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `noexec` mount option specifies that the filesystem cannot contain executable binaries.

#### Rationale

Setting this option on a file system prevents users from executing programs from the removable media. This deters users from being able to introduce potentially malicious software on the system.

#### Audit

Run the following command and verify that the `noexec` option is set on all removable media partitions.

```
# mount
```

#### Remediation

Edit the `/etc/fstab` file and add `noexec` to the fourth field (mounting options) of all removable media partitions. Look for entries that have mount points that contain words such as floppy or cdrom. See the `fstab(5)` manual page for more information.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner |  |  |  |

<a id="rec-1-1-21"></a>

### 1.1.21 Ensure sticky bit is set on all world-writable directories (Scored)

*PDF pages 72-73*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Setting the sticky bit on world writable directories prevents users from deleting or renaming files in that directory that are not owned by them.

#### Rationale

This feature prevents the ability to delete or rename files in world writable directories (such as `/tmp` ) that are owned by another user.

#### Audit

Run the following command to verify no world writable directories exist without the sticky bit set:

```
# df --local -P | awk '{if (NR!=1) print $6}' | xargs -I '{}' find '{}' -xdev -type d \( -perm -0002 -a ! -perm -1000 \) 2>/dev/null
```

No output should be returned.

#### Remediation

Run the following command to set the sticky bit on all world writable directories:

```
# df --local -P | awk '{if (NR!=1) print $6}' | xargs -I '{}' find '{}' -xdev -type d \( -perm -0002 -a ! -perm -1000 \) 2>/dev/null | xargs -I '{}' chmod a+t '{}'
```

**Notes:**

Some distributions may not support the `--local` option to `df`.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-1-1-22"></a>

### 1.1.22 Disable Automounting (Scored)

*PDF pages 74-75*

> **Derived for automation** (not CIS text): packages query: autofs; packages remove: autofs; systemctl is-enabled: autofs; systemctl disable --now: autofs

#### Profile Applicability

  Level 1 - Server

  Level 2 - Workstation

#### Description

`autofs` allows automatic mounting of devices, typically including CD/DVDs and USB drives.

#### Rationale

With automounting enabled anyone with physical access could attach a USB drive or disc and have its contents available in system even if they lacked permissions to mount it themselves.

#### Impact

The use of portable hard drives is very common for workstation users. If your organization allows the use of portable storage or media on workstations and physical access controls to workstations is considered adequate there is little value add in turning off automounting.

**Notes:**

Additional methods of disabling a service exist. Consult your distribution documentation for appropriate methods.

This control should align with the tolerance of the use of portable drives and optical media in the organization. On a server requiring an admin to manually mount media can be part of defense-in-depth to reduce the risk of unapproved software or information being introduced or proprietary software or information being exfiltrated. If admins commonly use flash drives and Server access has sufficient physical controls, requiring manual mounting may not increase security.

#### Audit

autofs should be removed or disabled. Run the following commands to verify that `autofs` is not installed or is disabled Run the following command to verify `autofs` is not enabled:

```
# systemctl is-enabled autofs

disabled
```

Verify result is not "enabled". OR Run the following command to verfiy that `autofs` is not installed

```
# dpkg -s autofs
```

Output should include:

```
package `autofs` is not installed
```

#### Remediation

Run one of the following commands: Run the following command to disable `autofs` :

```
# systemctl --now disable autofs
```

OR Run the following command to remove `autofs`

```
# apt purge autofs
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 8.4 Configure Anti-Malware Scanning of Removable Devices<br>Configure devices so that they automatically conduct an anti-malware scan of removable media when inserted or connected. |  |  |  |
| v7 | 8.5 Configure Devices Not To Auto-run Content<br>Configure devices to not auto-run content from removable media. |  |  |  |

<a id="rec-1-1-23"></a>

### 1.1.23 Disable USB Storage (Scored)

*PDF pages 76-77*

> **Derived for automation** (not CIS text): kernel modules: usb-storage

#### Profile Applicability

  Level 1 - Server

  Level 2 - Workstation

#### Description

USB storage provides a means to transfer and store files insuring persistence and availability of the files independent of network connection status. Its popularity and utility has led to USB-based malware being a simple and common means for network infiltration and a first step to establishing a persistent threat within a networked environment.

#### Rationale

Restricting USB access on the system will decrease the physical attack surface for a device and diminish the possible vectors to introduce malware.

#### Audit

Run the following commands and verify the output is as indicated:

```
# modprobe -n -v usb-storage

install /bin/true
```

```
# lsmod | grep usb-storage

<No output>
```

#### Remediation

Edit or create a file in the /etc/modprobe.d/ directory ending in .conf Example: vi /etc/modprobe.d/usb_storage.conf and add the following line:

```
install usb-storage /bin/true
```

Run the following command to unload the usb-storage module:

```
rmmod usb-storage
```

**Notes:**

An alternative solution to disabling the usb-storage module may be found in USBGuard.

Use of USBGuard and construction of USB device policies should be done in alignment with site policy.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 8.4 Configure Anti-Malware Scanning of Removable Devices<br>Configure devices so that they automatically conduct an anti-malware scan of removable media when inserted or connected. |  |  |  |
| v7 | 8.5 Configure Devices Not To Auto-run Content<br>Configure devices to not auto-run content from removable media. |  |  |  |

## 1.2 Configure Software Updates

Ubuntu Linux use apt to install and update software packages. Patch management procedures may vary widely between enterprises. Large enterprises may choose to install a local updates server that can be used in place of their distributions servers, whereas a single deployment of a system may prefer to get updates directly. Updates can be performed automatically or manually, depending on the site's policy for patch management. Many large enterprises prefer to test patches on a non-production system before rolling out to production.

For the purpose of this benchmark, the requirement is to ensure that a patch management system is configured and maintained. The specifics on patch update procedures are left to the organization.

<a id="rec-1-2-1"></a>

### 1.2.1 Ensure package manager repositories are configured (Not Scored)

*PDF pages 79-79*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Systems need to have package manager repositories configured to ensure they receive the latest patches and updates.

#### Rationale

If a system's package repositories are misconfigured important patches may not be identified or a rogue repository could introduce compromised software.

#### Audit

Run the following command and verify package repositories are configured correctly:

```
# apt-cache policy
```

#### Remediation

Configure your package manager repositories according to site policy.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 3.4 Deploy Automated Operating System Patch Management Tools<br>Deploy automated software update tools in order to ensure that the operating systems are running the most recent security updates provided by the software vendor. |  |  |  |
| v7 | 3.5 Deploy Automated Software Patch Management Tools<br>Deploy automated software update tools in order to ensure that third-party software on all systems is running the most recent security updates provided by the software vendor. |  |  |  |

<a id="rec-1-2-2"></a>

### 1.2.2 Ensure GPG keys are configured (Not Scored)

*PDF pages 80-80*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Most packages managers implement GPG key signing to verify package integrity during installation.

#### Rationale

It is important to ensure that updates are obtained from a valid source to protect against spoofing that could lead to the inadvertent installation of malware on the system.

#### Audit

Verify GPG keys are configured correctly for your package manager:

```
# apt-key list
```

#### Remediation

Update your package manager GPG keys in accordance with site policy.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 3.4 Deploy Automated Operating System Patch Management Tools<br>Deploy automated software update tools in order to ensure that the operating systems are running the most recent security updates provided by the software vendor. |  |  |  |
| v7 | 3.5 Deploy Automated Software Patch Management Tools<br>Deploy automated software update tools in order to ensure that third-party software on all systems is running the most recent security updates provided by the software vendor. |  |  |  |

## 1.3 Configure sudo

sudo allows a permitted user to execute a command as the superuser or another user, as specified by the security policy. The invoking user's real (not effective) user ID is used to determine the user name with which to query the security policy.

sudo supports a plugin architecture for security policies and input/output logging. Third parties can develop and distribute their own policy and I/O logging plugins to work seamlessly with the sudo front end. The default security policy is sudoers, which is configured via the file /etc/sudoers.

<a id="rec-1-3-1"></a>

### 1.3.1 Ensure sudo is installed (Scored)

*PDF pages 82-83*

> **Derived for automation** (not CIS text): packages query: sudo sudo-ldap; packages install: sudo sudo-ldap

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

sudo allows a permitted user to execute a command as the superuser or another user, as specified by the security policy. The invoking user's real (not effective) user ID is used to determine the user name with which to query the security policy.

#### Rationale

sudo supports a plugin architecture for security policies and input/output logging. Third parties can develop and distribute their own policy and I/O logging plugins to work seamlessly with the sudo front end. The default security policy is sudoers, which is configured via the file /etc/sudoers.

The security policy determines what privileges, if any, a user has to run sudo. The policy may require that users authenticate themselves with a password or another authentication mechanism. If authentication is required, sudo will exit if the user's password is not entered within a configurable time limit. This limit is policy-specific.

#### Audit

Verify that sudo in installed. Run the following command and inspect the output to confirm that sudo is installed:

```
# dpkg -s sudo
```

OR

```
# dpkg -s sudo-ldap
```

#### Remediation

Install sudo using the following command.

```
# apt install sudo
```

OR

```
# apt install sudo-ldap
```

#### References

1. SUDO(8)

2. http://www.sudo.ws/

**Notes:**

Use the sudo-ldap package if you need LDAP support for sudoers.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. |  |  |  |

<a id="rec-1-3-2"></a>

### 1.3.2 Ensure sudo commands use pty (Scored)

*PDF pages 84-84*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

sudo can be configured to run only from a psuedo-pty

#### Rationale

Attackers can run a malicious program using sudo, which would again fork a background process that remains even when the main program has finished executing.

#### Audit

Verify that sudo can only run other commands from a psuedo-pty Run the following command:

```
# grep -Ei '^\s*Defaults\s+([^#]+,\s*)?use_pty(,\s+\S+\s*)*(\s+#.*)?$' /etc/sudoers /etc/sudoers.d/*

Defaults use_pty
```

#### Remediation

edit the file `/etc/sudoers` or a file in `/etc/sudoers.d/` and add the following line:

```
Defaults use_pty
```

#### References

1. SUDO(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. |  |  |  |

<a id="rec-1-3-3"></a>

### 1.3.3 Ensure sudo log file exists (Scored)

*PDF pages 85-85*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

sudo can use a custom log file

#### Rationale

A sudo log file simplifies auditing of sudo commands

#### Audit

Verify that sudo has a custom log file configured Run the following command:

```
# grep -Ei '^\s*Defaults\s+logfile=\S+' /etc/sudoers /etc/sudoers.d/*
```

verify output includes

```
Defaults logfile="<path to log file">
```

Where `<Path to log file>` Is a file location that conforms with local site policy

#### Remediation

edit the file `/etc/sudoers` or a file in `/etc/sudoers.d/` and add the following line:

```
Defaults  logfile="<PATH TO CUSTOM LOG FILE>"
```

**Example**

```
Defaults  logfile="/var/log/sudo.log"
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  |  |  |

## 1.4 Filesystem Integrity Checking

AIDE is a file integrity checking tool, similar in nature to Tripwire. While it cannot prevent intrusions, it can detect unauthorized changes to configuration files by alerting when the files are changed. When setting up AIDE, decide internally what the site policy will be concerning integrity checking. Review the AIDE quick start guide and AIDE documentation before proceeding.

<a id="rec-1-4-1"></a>

### 1.4.1 Ensure AIDE is installed (Scored)

*PDF pages 87-88*

> **Derived for automation** (not CIS text): packages query: aide; packages install: aide aide-common

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

AIDE takes a snapshot of filesystem state including modification times, permissions, and file hashes which can then be used to compare against the current state of the filesystem to detect modifications to the system.

#### Rationale

By monitoring the filesystem state compromised files can be detected to prevent or limit the exposure of accidental or malicious misconfigurations or modified binaries.

#### Audit

Verify AIDE is installed:

```
# dpkg -s aide
```

#### Remediation

Install AIDE using the appropriate package manager or manual installation:

```
# apt install aide aide-common
```

Configure AIDE as appropriate for your environment. Consult the AIDE documentation for options. Initialize AIDE:

```
# aideinit
```

#### References

1. AIDE stable manual: http://aide.sourceforge.net/stable/manual.html

**Notes:**

The prelinking feature can interfere with AIDE because it alters binaries to speed up their start up times. Run `prelink -ua` to restore the binaries to their prelinked state, thus avoiding false positives from AIDE.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 14.9 Enforce Detail Logging for Access or Changes to Sensitive Data<br>Enforce detailed audit logging for access to sensitive data or changes to sensitive data (utilizing tools such as File Integrity Monitoring or Security Information and Event Monitoring). |  |  |  |

<a id="rec-1-4-2"></a>

### 1.4.2 Ensure filesystem integrity is regularly checked (Scored)

*PDF pages 89-90*

> **Derived for automation** (not CIS text): systemctl is-enabled: aidecheck.service aidecheck.timer; systemctl status: aidecheck.service aidecheck.timer; systemctl restart: aidecheck.timer; /etc/systemd/system/aidecheck.* mode=0644

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Periodic checking of the filesystem integrity is needed to detect changes to the filesystem.

#### Rationale

Periodic file checking allows the system administrator to determine on a regular basis if critical files have been changed in an unauthorized fashion.

#### Audit

Run the following to verify that aidcheck.service and aidcheck.timer are enabled and running

```
# systemctl is-enabled aidecheck.service
# systemctl status aidecheck.service

# systemctl is-enabled aidecheck.timer
# systemctl status aidecheck.timer
```

OR Run the following commands to determine if there is a `cron` job scheduled to run the aide check.

```
# crontab -u root -l | grep aide

# grep -r aide /etc/cron.* /etc/crontab
```

Ensure a cron job in compliance with site policy is returned.

#### Remediation

Run the following commands:

```
# cp ./config/aidecheck.service /etc/systemd/system/aidecheck.service
# cp ./config/aidecheck.timer /etc/systemd/system/aidecheck.timer
# chmod 0644 /etc/systemd/system/aidecheck.*

# systemctl reenable aidecheck.timer
# systemctl restart aidecheck.timer
# systemctl daemon-reload
```

OR Run the following command:

```
# crontab -u root -e
```

Add the following line to the crontab:

```
0 5 * * * /usr/bin/aide.wrapper --config /etc/aide/aide.conf --check
```

#### References

1. https://github.com/konstruktoid/hardening/blob/master/config/aidecheck.service

2. https://github.com/konstruktoid/hardening/blob/master/config/aidecheck.timer

**Notes:**

The checking in this recommendation occurs every day at 5am. Alter the frequency and time of the checks in compliance with site policy.

Note that Ubuntu advises using /usr/bin/aide.wrapper rather than calling /usr/bin/aide directly in order to protect the database and prevent conflicts.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 14.9 Enforce Detail Logging for Access or Changes to Sensitive Data<br>Enforce detailed audit logging for access to sensitive data or changes to sensitive data (utilizing tools such as File Integrity Monitoring or Security Information and Event Monitoring). |  |  |  |

## 1.5 Secure Boot Settings

The recommendations in this section focus on securing the bootloader and settings involved in the boot process directly.

<a id="rec-1-5-1"></a>

### 1.5.1 Ensure permissions on bootloader config are configured (Scored)

*PDF pages 92-93*

> **Derived for automation** (not CIS text): /boot/grub/grub.cfg owner=root group=root; /boot/grub/grub.cfg mode=og-rwx

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The grub configuration file contains information on boot settings and passwords for unlocking boot options. The grub configuration is usually `grub.cfg` stored in `/boot/grub/`.

#### Rationale

Setting the permissions to read and write for root only prevents non-root users from seeing the boot parameters or changing them. Non-root users who read the boot parameters may be able to identify weaknesses in security upon boot and be able to exploit them.

#### Audit

Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` does not grant permissions to `group` or `other` :

```
# stat /boot/grub/grub.cfg

Access: (0400/-r--------)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following commands to set permissions on your grub configuration:

```
# chown root:root /boot/grub/grub.cfg
```

```
# chmod og-rwx /boot/grub/grub.cfg
```

**Notes:**

This recommendation is designed around the grub bootloader, if LILO or another bootloader is in use in your environment enact equivalent settings.

Replace `/boot/grub/grub.cfg` with the appropriate grub configuration file for your environment

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-1-5-2"></a>

### 1.5.2 Ensure bootloader password is set (Scored)

*PDF pages 94-96*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Setting the boot loader password will require that anyone rebooting the system must enter a password before being able to set command line boot parameters

#### Rationale

Requiring a boot password upon execution of the boot loader will prevent an unauthorized user from entering boot parameters or changing the boot partition. This prevents users from weakening security (e.g. turning off AppArmor at boot time).

#### Impact

If password protection is enabled, only the designated superuser can edit a Grub 2 menu item by pressing "e" or access the GRUB 2 command line by pressing "c"

If GRUB 2 is set up to boot automatically to a password-protected menu entry the user has no option to back out of the password prompt to select another menu entry. Holding the SHIFT key will not display the menu in this case. The user must enter the correct username and password. If unable, the configuration files will have to be edited via the LiveCD or other means to fix the problem

You can add `--unrestricted` to the menu entries to allow the system to boot without entering a password. Password will still be required to edit menu items.

More Information: https://help.ubuntu.com/community/Grub2/Passwords

**Notes:**

This recommendation is designed around the grub bootloader, if LILO or another bootloader is in use in your environment enact equivalent settings.

Replace `/boot/grub/grub.cfg` with the appropriate grub configuration file for your environment.

#### Audit

Run the following commands and verify output matches:

```
# grep "^set superusers" /boot/grub/grub.cfg

set superusers="<username>"
```

```
# grep "^password" /boot/grub/grub.cfg

password_pbkdf2 <username> <encrypted-password>
```

#### Remediation

Create an encrypted password with `grub-mkpasswd-pbkdf2`:

```
# grub-mkpasswd-pbkdf2
Enter password: <password>
Reenter password: <password>
Your PBKDF2 is <encrypted-password>
```

Add the following into a custom `/etc/grub.d` configuration file:

```
cat <<EOF
set superusers="<username>"
password_pbkdf2 <username> <encrypted-password>
EOF
```

The superuser/user information and password should not be contained in the /etc/grub.d/00_header file as this file could be overwritten in a package update. If there is a requirement to be able to boot/reboot without entering the password, edit /etc/grub.d/10_linux and add `--unrestricted` to the line `CLASS=` Example:

```
CLASS="--class gnu-linux --class gnu --class os --unrestricted"
```

Run the following command to update the `grub2` configuration:

```
# update-grub
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-1-5-3"></a>

### 1.5.3 Ensure authentication required for single user mode (Scored)

*PDF pages 97-97*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Single user mode is used for recovery when the system detects an issue during boot or by manual selection from the bootloader.

#### Rationale

Requiring authentication in single user mode prevents an unauthorized user from rebooting the system into single user to gain root privileges without credentials.

#### Audit

Perform the following to determine if a password is set for the `root` user:

```
# grep ^root:[*\!]: /etc/shadow
```

No results should be returned.

#### Remediation

Run the following command and follow the prompts to set a password for the `root` user:

```
# passwd root
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-1-5-4"></a>

### 1.5.4 Ensure interactive boot is not enabled (Not Scored)

*PDF pages 98-98*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Interactive boot allows console users to interactively select which services start on boot. Not all distributions support this capability.

The `PROMPT_FOR_CONFIRM` option provides console users the ability to interactively boot the system and select which services to start on boot .

#### Rationale

Turn off the `PROMPT_FOR_CONFIRM` option on the console to prevent console users from potentially overriding established security settings.

#### Audit

If interactive boot is available verify it is disabled on your system. On some distributions this is configured via the `PROMPT_FOR_CONFIRM` option in `/etc/sysconfig/boot` :

```
# grep "^PROMPT_FOR_CONFIRM=" /etc/sysconfig/boot

PROMPT_FOR_CONFIRM="no"
```

#### Remediation

If interactive boot is available disable it.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

## 1.6 Additional Process Hardening

<a id="rec-1-6-1"></a>

### 1.6.1 Ensure XD/NX support is enabled (Scored)

*PDF pages 100-101*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Recent processors in the x86 family support the ability to prevent code execution on a per memory page basis. Generically and on AMD processors, this ability is called No Execute (NX), while on Intel processors it is called Execute Disable (XD). This ability can help prevent exploitation of buffer overflow vulnerabilities and should be activated whenever possible. Extra steps must be taken to ensure that this protection is enabled, particularly on 32-bit x86 systems. Other processors, such as Itanium and POWER, have included such support since inception and the standard kernel for those platforms supports the feature.

#### Rationale

Enabling any feature that can protect against buffer overflow attacks enhances the security of the system.

#### Audit

Run the following command and verify your kernel has identified and activated NX/XD protection.

```
# journalctl | grep 'protection: active'

kernel: NX (Execute Disable) protection: active
```

OR on systems without journalctl

```
# [[ -n $(grep noexec[0-9]*=off /proc/cmdline) || -z $(grep -E -i ' (pae|nx) ' /proc/cpuinfo) || -n $(grep '\sNX\s.*\sprotection:\s' /var/log/dmesg | grep -v active) ]] && echo "NX Protection is not active"
```

Nothing should be returned

#### Remediation

On 32 bit systems install a kernel with PAE support, no installation is required on 64 bit systems: If necessary configure your bootloader to load the new kernel and reboot the system. You may need to enable NX or XD support in your bios.

**Notes:**

Ensure your system supports the XD or NX bit and has PAE support before implementing this recommendation as this may prevent it from booting if these are not supported by your hardware.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 8.3 Enable Operating System Anti-Exploitation Features/ Deploy Anti-Exploit<br>Technologies Enable anti-exploitation features such as Data Execution Prevention (DEP) or Address Space Layout Randomization (ASLR) that are available in an operating system or deploy appropriate toolkits that can be configured to apply protection to a broader set of applications and executables. |  |  |  |

<a id="rec-1-6-2"></a>

### 1.6.2 Ensure address space layout randomization (ASLR) is enabled (Scored)

*PDF pages 102-103*

> **Derived for automation** (not CIS text): sysctl kernel.randomize_va_space=2

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Address space layout randomization (ASLR) is an exploit mitigation technique which randomly arranges the address space of key data areas of a process.

#### Rationale

Randomly placing virtual memory regions will make it difficult to write memory page exploits as the memory placement will be consistently shifting.

#### Audit

Run the following commands and verify output matches:

```
# sysctl kernel.randomize_va_space

kernel.randomize_va_space = 2
```

```
# grep "kernel\.randomize_va_space" /etc/sysctl.conf /etc/sysctl.d/*

kernel.randomize_va_space = 2
```

#### Remediation

Set the following parameter in `/etc/sysctl.conf` or a `/etc/sysctl.d/*` file:

```
kernel.randomize_va_space = 2
```

Run the following command to set the active kernel parameter:

```
# sysctl -w kernel.randomize_va_space=2
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 8.3 Enable Operating System Anti-Exploitation Features/ Deploy Anti-Exploit<br>Technologies Enable anti-exploitation features such as Data Execution Prevention (DEP) or Address Space Layout Randomization (ASLR) that are available in an operating system or deploy appropriate toolkits that can be configured to apply protection to a broader set of applications and executables. |  |  |  |

<a id="rec-1-6-3"></a>

### 1.6.3 Ensure prelink is disabled (Scored)

*PDF pages 104-104*

> **Derived for automation** (not CIS text): packages query: prelink; packages remove: prelink

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

`prelink`is a program that modifies ELF shared libraries and ELF dynamically linked binaries in such a way that the time needed for the dynamic linker to perform relocations at startup significantly decreases.

#### Rationale

The prelinking feature can interfere with the operation of AIDE, because it changes binaries. Prelinking can also increase the vulnerability of the system if a malicious user is able to compromise a common library such as libc.

#### Audit

Verify `prelink` is not installed:

```
# dpkg -s prelink
```

#### Remediation

Run the following command to restore binaries to normal:

```
# prelink -ua
```

Uninstall `prelink` using the appropriate package manager or manual installation:

```
# apt purge prelink
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 14.9 Enforce Detail Logging for Access or Changes to Sensitive Data<br>Enforce detailed audit logging for access to sensitive data or changes to sensitive data (utilizing tools such as File Integrity Monitoring or Security Information and Event Monitoring). |  |  |  |

<a id="rec-1-6-4"></a>

### 1.6.4 Ensure core dumps are restricted (Scored)

*PDF pages 105-106*

> **Derived for automation** (not CIS text): systemctl is-enabled: coredump.service; sysctl fs.suid_dumpable=0

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

A core dump is the memory of an executable program. It is generally used to determine why a program aborted. It can also be used to glean confidential information from a core file. The system provides the ability to set a soft limit for core dumps, but this can be overridden by the user.

#### Rationale

Setting a hard limit on core dumps prevents users from overriding the soft variable. If core dumps are required, consider setting limits for user groups (see `limits.conf(5)` ). In addition, setting the `fs.suid_dumpable` variable to 0 will prevent setuid programs from dumping core.

#### Audit

Run the following commands and verify output matches:

```
# grep "hard core" /etc/security/limits.conf /etc/security/limits.d/*

* hard core 0
```

```
# sysctl fs.suid_dumpable

fs.suid_dumpable = 0
```

```
# grep "fs\.suid_dumpable" /etc/sysctl.conf /etc/sysctl.d/*

fs.suid_dumpable = 0
```

Run the following command to check if systemd-coredump is installed:

```
# systemctl is-enabled coredump.service
```

If `enabled` or `disabled` is returned systemd-coredump is installed

#### Remediation

Add the following line to `/etc/security/limits.conf` or a `/etc/security/limits.d/*` file:

```
* hard core 0
```

Set the following parameter in `/etc/sysctl.conf` or a `/etc/sysctl.d/*` file:

```
fs.suid_dumpable = 0
```

Run the following command to set the active kernel parameter:

```
# sysctl -w fs.suid_dumpable=0
```

If systemd-coredump is installed: edit `/etc/systemd/coredump.conf` and add/modify the following lines:

```
Storage=none
ProcessSizeMax=0
```

Run the command:

```
systemctl daemon-reload
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

## 1.7 Mandatory Access Control

Mandatory Access Control (MAC) provides an additional layer of access restrictions to processes on top of the base Discretionary Access Controls. By restricting how processes can access files and resources on a system the potential impact from vulnerabilities in the processes can be reduced.

**Impact:** Mandatory Access Control limits the capabilities of applications and daemons on a system, while this can prevent unauthorized access the configuration of MAC can be complex and difficult to implement correctly preventing legitimate access from occurring.

**Note:** Apparmor is the default MAC provided with Ubuntu systems.

**Note:** Additional Mandatory Access Control systems to include SELinux exist. If a different Mandatory Access Control systems is used, please follow it's vendors guidance for proper implementation in place of the guidance provided in this section

## 1.7.1 Configure AppArmor

AppArmor provides a Mandatory Access Control (MAC) system that greatly augments the default Discretionary Access Control (DAC) model. Under AppArmor MAC rules are applied by file paths instead of by security contexts as in other MAC systems. As such it does not require support in the filesystem and can be applied to network mounted filesystems for example. AppArmor security policies define what system resources applications can access and what privileges they can do so with. This automatically limits the damage that the software can do to files accessible by the calling user. The user does not need to take any action to gain this benefit. For an action to occur, both the traditional DAC permissions must be satisfied as well as the AppArmor MAC rules. The action will not be allowed if either one of these models does not permit the action. In this way, AppArmor rules can only make a system's permissions more restrictive and secure.

**References:**

1. AppArmor Documentation: http://wiki.apparmor.net/index.php/Documentation

2. Ubuntu AppArmor Documentation: https://help.ubuntu.com/community/AppArmor

3. SUSE AppArmor Documentation: https://www.suse.com/documentation/apparmor/

<a id="rec-1-7-1-1"></a>

### 1.7.1.1 Ensure AppArmor is installed (Scored)

*PDF pages 108-109*

> **Derived for automation** (not CIS text): packages query: apparmor apparmor-utils; packages install: apparmor apparmor-utils

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

AppArmor provides Mandatory Access Controls.

#### Rationale

Without a Mandatory Access Control system installed only the default Discretionary Access Control system will be available.

#### Audit

Verify that AppArmor is installed:

```
# dpkg -s apparmor apparmor-utils
```

#### Remediation

Install Apparmor.

```
# apt install apparmor apparmor-utils
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. |  |  |  |

<a id="rec-1-7-1-2"></a>

### 1.7.1.2 Ensure AppArmor is enabled in the bootloader configuration (Scored)

*PDF pages 110-111*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Configure AppArmor to be enabled at boot time and verify that it has not been overwritten by the bootloader boot parameters.

#### Rationale

AppArmor must be enabled at boot time in your bootloader configuration to ensure that the controls it provides are not overridden.

#### Audit

Run the following commands to verify that all linux lines have the `apparmor=1` and `security=apparmor` parameters set:

```
# grep "^\s*linux" /boot/grub/grub.cfg | grep -v "apparmor=1" | grep -v '/boot/memtest86+.bin'

Nothing should be returned
```

```
# grep "^\s*linux" /boot/grub/grub.cfg | grep -v "security=apparmor" | grep -v '/boot/memtest86+.bin'

Nothing should be returned
```

#### Remediation

Edit `/etc/default/grub` and add the appermor=1 and security=apparmor parameters to the GRUB_CMDLINE_LINUX= line

```
GRUB_CMDLINE_LINUX="apparmor=1 security=apparmor"
```

Run the following command to update the `grub2` configuration:

```
# update-grub
```

**Notes:**

This recommendation is designed around the grub bootloader, if LILO or another bootloader is in use in your environment enact equivalent settings.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. |  |  |  |

<a id="rec-1-7-1-3"></a>

### 1.7.1.3 Ensure all AppArmor Profiles are in enforce or complain mode (Scored)

*PDF pages 112-113*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

AppArmor profiles define what resources applications are able to access.

#### Rationale

Security configuration requirements vary from site to site. Some sites may mandate a policy that is stricter than the default policy, which is perfectly acceptable. This item is intended to ensure that any policies that exist on the system are activated.

#### Audit

Run the following command and verify that profiles are loaded, profiles are in enforce or complain mode, and no processes are unconfined:

```
# apparmor_status | grep profiles
```

Review output and ensure that profiles are loaded, and in either enforce or complain mode

```
37 profiles are loaded.
35 profiles are in enforce mode.
2 profiles are in complain mode.
4 processes have profiles defined.
```

```
# apparmor_status | grep processes
```

Review the output and ensure no processes are unconfined

```
4 processes have profiles defined.
4 processes are in enforce mode.
0 processes are in complain mode.
0 processes are unconfined but have a profile defined.
```

#### Remediation

Run the following command to set all profiles to enforce mode:

```
# aa-enforce /etc/apparmor.d/*
```

**OR** Run the following command to set all profiles to complain mode:

```
# aa-complain /etc/apparmor.d/*
```

Any unconfined processes may need to have a profile created or activated for them and then be restarted.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. |  |  |  |

<a id="rec-1-7-1-4"></a>

### 1.7.1.4 Ensure all AppArmor Profiles are enforcing (Scored)

*PDF pages 114-115*

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

#### Description

AppArmor profiles define what resources applications are able to access.

#### Rationale

Security configuration requirements vary from site to site. Some sites may mandate a policy that is stricter than the default policy, which is perfectly acceptable. This item is intended to ensure that any policies that exist on the system are activated.

#### Audit

Run the following command and verify that profiles are loaded, no profiles are in complain mode, and no processes are unconfined:

```
# apparmor_status
apparmor module is loaded.
17 profiles are loaded.
17 profiles are in enforce mode.
   /bin/ping
   /sbin/klogd
   /sbin/syslog-ng
   /sbin/syslogd
   /usr/lib/PolicyKit/polkit-explicit-grant-helper
   /usr/lib/PolicyKit/polkit-grant-helper
   /usr/lib/PolicyKit/polkit-grant-helper-pam
   /usr/lib/PolicyKit/polkit-read-auth-helper
   /usr/lib/PolicyKit/polkit-resolve-exe-helper
   /usr/lib/PolicyKit/polkit-revoke-helper
   /usr/lib/PolicyKit/polkitd
   /usr/sbin/avahi-daemon
   /usr/sbin/identd
   /usr/sbin/mdnsd
   /usr/sbin/nscd
   /usr/sbin/ntpd
   /usr/sbin/traceroute
0 profiles are in complain mode.
1 processes have profiles defined.
1 processes are in enforce mode :
   /usr/sbin/nscd (3979)
0 processes are in complain mode.
0 processes are unconfined but have a profile defined.
```

#### Remediation

Run the following command to set all profiles to enforce mode:

```
# aa-enforce /etc/apparmor.d/*
```

Any unconfined processes may need to have a profile created or activated for them and then be restarted.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. |  |  |  |

## 1.8 Warning Banners

Presenting a warning message prior to the normal user login may assist in the prosecution of trespassers on the computer system. Changing some of these login banners also has the side effect of hiding OS version information and other detailed system information from attackers attempting to target specific exploits at a system.

Guidelines published by the US Department of Defense require that warning messages include at least the name of the organization that owns the system, the fact that the system is subject to monitoring and that such monitoring is in compliance with local statutes, and that use of the system implies consent to such monitoring. It is important that the organization's legal counsel review the content of all messages before any system modifications are made, as these warning messages are inherently site-specific. More information (including citations of relevant case law) can be found at http://www.justice.gov/criminal/cybercrime/

**Note:** The text provided in the remediation actions for these items is intended as an example only. Please edit to include the specific text for your organization as approved by your legal department.

## 1.8.1 Command Line Warning Banners

The `/etc/motd`, `/etc/issue`, and `/etc/issue.net` files govern warning banners for standard command line logins for both local and remote users.

<a id="rec-1-8-1-1"></a>

### 1.8.1.1 Ensure message of the day is configured properly (Scored)

*PDF pages 118-119*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The contents of the `/etc/motd` file are displayed to users after login and function as a message of the day for authenticated users.

Unix-based systems have typically displayed information about the OS release and patch level upon logging in to the system. This information can be useful to developers who are developing software for a particular OS platform. If `mingetty(8)` supports the following options, they display operating system information: `\m` - machine architecture `\r` - operating system release `\s` - operating system name `\v` - operating system version

#### Rationale

Warning messages inform users who are attempting to login to the system of their legal status regarding the system and must include the name of the organization that owns the system and any monitoring policies that are in place. Displaying OS and patch level information in login banners also has the side effect of providing detailed system information to attackers attempting to target specific exploits of a system. Authorized users can easily get this information by running the " `uname -a` " command once they have logged in.

#### Audit

Run the following command and verify that the contents match site policy:

```
# cat /etc/motd
```

Run the following command and verify no results are returned:

```
# grep -E -i -s "(\\\v|\\\r|\\\m|\\\s|$(grep '^ID=' /etc/os-release | cut -d= -f2 | sed -e 's/"//g'))" /etc/motd
```

#### Remediation

Edit the `/etc/motd` file with the appropriate contents according to your site policy, remove any instances of `\m` , `\r` , `\s` , `\v` or references to the `OS platform` OR If the motd is not used, this file can be removed. Run the following command to remove the motd file:

```
# rm /etc/motd
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-1-8-1-2"></a>

### 1.8.1.2 Ensure local login warning banner is configured properly (Scored)

*PDF pages 120-121*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The contents of the `/etc/issue` file are displayed to users prior to login for local terminals.

Unix-based systems have typically displayed information about the OS release and patch level upon logging in to the system. This information can be useful to developers who are developing software for a particular OS platform. If `mingetty(8)` supports the following options, they display operating system information: `\m` - machine architecture `\r` - operating system release `\s` - operating system name `\v` - operating system version - or the operating system's name

#### Rationale

Warning messages inform users who are attempting to login to the system of their legal status regarding the system and must include the name of the organization that owns the system and any monitoring policies that are in place. Displaying OS and patch level information in login banners also has the side effect of providing detailed system information to attackers attempting to target specific exploits of a system. Authorized users can easily get this information by running the " `uname -a` " command once they have logged in.

#### Audit

Run the following command and verify that the contents match site policy:

```
# cat /etc/issue
```

Run the following command and verify no results are returned:

```
# grep -E -i "(\\\v|\\\r|\\\m|\\\s|$(grep '^ID=' /etc/os-release | cut -d= -f2 | sed -e 's/"//g'))" /etc/issue
```

#### Remediation

Edit the `/etc/issue` file with the appropriate contents according to your site policy, remove any instances of `\m` , `\r` , `\s` , `\v` or references to the `OS platform`

```
# echo "Authorized uses only. All activity may be monitored and reported." > /etc/issue
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-1-8-1-3"></a>

### 1.8.1.3 Ensure remote login warning banner is configured properly (Scored)

*PDF pages 122-123*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The contents of the `/etc/issue.net` file are displayed to users prior to login for remote connections from configured services.

Unix-based systems have typically displayed information about the OS release and patch level upon logging in to the system. This information can be useful to developers who are developing software for a particular OS platform. If `mingetty(8)` supports the following options, they display operating system information: `\m` - machine architecture `\r` - operating system release `\s` - operating system name `\v` - operating system version

#### Rationale

Warning messages inform users who are attempting to login to the system of their legal status regarding the system and must include the name of the organization that owns the system and any monitoring policies that are in place. Displaying OS and patch level information in login banners also has the side effect of providing detailed system information to attackers attempting to target specific exploits of a system. Authorized users can easily get this information by running the " `uname -a` " command once they have logged in.

#### Audit

Run the following command and verify that the contents match site policy:

```
# cat /etc/issue.net
```

Run the following command and verify no results are returned:

```
# grep -E -i "(\\\v|\\\r|\\\m|\\\s|$(grep '^ID=' /etc/os-release | cut -d= -f2 | sed -e 's/"//g'))" /etc/issue.net
```

#### Remediation

Edit the `/etc/issue.net` file with the appropriate contents according to your site policy, remove any instances of `\m` , `\r` , `\s` , `\v` or references to the `OS platform`

```
# echo "Authorized uses only. All activity may be monitored and reported." > /etc/issue.net
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-1-8-1-4"></a>

### 1.8.1.4 Ensure permissions on /etc/motd are configured (Scored)

*PDF pages 124-124*

> **Derived for automation** (not CIS text): /etc/motd owner=root group=root; /etc/motd mode=u-x,go-wx

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The contents of the `/etc/motd` file are displayed to users after login and function as a message of the day for authenticated users.

#### Rationale

If the `/etc/motd` file does not have the correct ownership it could be modified by unauthorized users with incorrect or misleading information.

#### Audit

Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` is `644` :

```
# stat /etc/motd

Access: (0644/-rw-r--r--)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following commands to set permissions on `/etc/motd` :

```
# chown root:root /etc/motd
```

```
# chmod u-x,go-wx /etc/motd
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-1-8-1-5"></a>

### 1.8.1.5 Ensure permissions on /etc/issue are configured (Scored)

*PDF pages 125-125*

> **Derived for automation** (not CIS text): /etc/issue owner=root group=root; /etc/issue mode=u-x,go-wx

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The contents of the `/etc/issue` file are displayed to users prior to login for local terminals.

#### Rationale

If the `/etc/issue` file does not have the correct ownership it could be modified by unauthorized users with incorrect or misleading information.

#### Audit

Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` is `644` :

```
# stat /etc/issue

Access: (0644/-rw-r--r--)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following commands to set permissions on `/etc/issue` :

```
# chown root:root /etc/issue
```

```
# chmod u-x,go-wx /etc/issue
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-1-8-1-6"></a>

### 1.8.1.6 Ensure permissions on /etc/issue.net are configured (Scored)

*PDF pages 126-126*

> **Derived for automation** (not CIS text): /etc/issue.net owner=root group=root; /etc/issue.net mode=u-x,go-wx

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The contents of the `/etc/issue.net` file are displayed to users prior to login for remote connections from configured services.

#### Rationale

If the `/etc/issue.net` file does not have the correct ownership it could be modified by unauthorized users with incorrect or misleading information.

#### Audit

Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` is `644` :

```
# stat /etc/issue.net

Access: (0644/-rw-r--r--)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following commands to set permissions on `/etc/issue.net` :

```
# chown root:root /etc/issue.net
```

```
# chmod u-x,go-wx /etc/issue.net
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-1-8-2"></a>

### 1.8.2 Ensure GDM login banner is configured (Scored)

*PDF pages 127-128*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

GDM is the GNOME Display Manager which handles graphical login for GNOME based systems.

#### Rationale

Warning messages inform users who are attempting to login to the system of their legal status regarding the system and must include the name of the organization that owns the system and any monitoring policies that are in place.

#### Audit

If GDM is installed on the system verify that `/etc/gdm3/greeter.dconf-defaults` file exists and contains the following:

```
[org/gnome/login-screen]
banner-message-enable=true
banner-message-text='<banner message>'
```

#### Remediation

Edit or create the file `/etc/gdm3/greeter.dconf-defaults` and add the following:

```
[org/gnome/login-screen]
banner-message-enable=true
banner-message-text='Authorized uses only. All activity may be monitored and reported.'
```

**Notes:**

Additional options and sections may appear in the `/etc/dconf/db/gdm.d/01-banner-``message` file.

If a different GUI login service is in use, consult your documentation and apply an equivalent banner.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-1-9"></a>

### 1.9 Ensure updates, patches, and additional security software are installed (Not Scored)

*PDF pages 129-130*

> **Derived for automation** (not CIS text): packages update: apt

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Periodically patches are released for included software either due to security flaws or to include additional functionality.

#### Rationale

Newer patches may contain security enhancements that would not be available through the latest full update. As a result, it is recommended that the latest software patches be used to take advantage of the latest functionality. As with any software installation, organizations need to determine if a given update meets their requirements and verify the compatibility and supportability of any additional software against the update revision that is selected.

#### Audit

Verify there are no updates or patches to install:

```
# apt -s upgrade
```

#### Remediation

Use your package manager to update all packages on the system according to site policy. Run the following command to update all packages following local site policy guidance on applying updates and patches:

```
# apt upgrade
```

OR

```
# apt dist-upgrade
```

**Notes:**

**Site policy may mandate a testing period before install onto production systems for** **available updates.**

**upgrade:** upgrade is used to install the newest versions of all packages currently installed on the system from the sources enumerated in /etc/apt/sources.list. Packages currently installed with new versions available are retrieved and upgraded; under no circumstances are currently installed packages removed, or packages not already installed retrieved and installed. New versions of currently installed packages that cannot be upgraded without changing the install status of another package will be left at their current version. An update must be performed first so that apt knows that new versions of packages are available.

**dist-upgrade:** dist-upgrade in addition to performing the function of upgrade, also intelligently handles changing dependencies with new versions of packages; apt has a "smart" conflict resolution system, and it will attempt to upgrade the most important packages at the expense of less important ones if necessary. So, dist-upgrade command may remove some packages. The /etc/apt/sources.list file contains a list of locations from which to retrieve desired package files. See also apt_preferences(5) for a mechanism for overriding the general settings for individual packages.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 3.4 Deploy Automated Operating System Patch Management Tools<br>Deploy automated software update tools in order to ensure that the operating systems are running the most recent security updates provided by the software vendor. |  |  |  |
| v7 | 3.5 Deploy Automated Software Patch Management Tools<br>Deploy automated software update tools in order to ensure that third-party software on all systems is running the most recent security updates provided by the software vendor. |  |  |  |
