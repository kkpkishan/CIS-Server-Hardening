# CIS SUSE Linux Enterprise 12 Benchmark v3.2.1

[Back to index](../README.md)

## 1 Initial Setup

Items in this section are advised for all systems, but may be difficult or require extensive preparation after the initial setup of the system.

## 1.1 Filesystem Configuration

Directories that are used for system-wide functions can be further protected by placing them on separate partitions. This provides protection for resource exhaustion and enables the use of mounting options that are applicable to the directory's intended use. Users' data can be stored on separate partitions and have stricter mount options. A user partition is a filesystem that has been established for use by the users and does not contain software for system operations.

The recommendations in this section are easier to perform during initial system installation. If the system is already installed, it is recommended that a full backup be performed before repartitioning the system.

**Note:** If you are repartitioning a system that has already been installed, make sure the data has been copied over to the new partition, unmount it and then remove the data from the directory that was in the old partition. Otherwise it will still consume space in the old partition that will be masked when the new filesystem is mounted. For example, if a system is in single-user mode with no filesystems mounted and the administrator adds a lot of data to the `/tmp` directory, this data will still consume space in `/` once the `/tmp` filesystem is mounted unless it is removed first.

## 1.1.1 Configure Filesystem Kernel Modules

A number of uncommon filesystem types are supported under Linux. Removing support for unneeded filesystem types reduces the local attack surface of the system. If a filesystem type is not needed it should be disabled. Native Linux file systems are designed to ensure that built-in security controls function as expected. Non-native filesystems can lead to unexpected consequences to both the security and functionality of the system and should be used with caution. Many filesystems are created for niche use cases and are not maintained and supported as the operating systems are updated and patched. Users of non-native filesystems should ensure that there is attention and ongoing support for them, especially in light of frequent operating system changes.

Standard network connectivity and Internet access to cloud storage may make the use of non-standard filesystem formats to directly attach heterogeneous devices much less attractive.

**Note:** This should not be considered a comprehensive list of filesystems. You may wish to consider additions to those listed here for your environment.

<a id="rec-1-1-1-1"></a>

### 1.1.1.1 Ensure mounting of squashfs filesystems is disabled (Automated)

*PDF pages 22-23*

> **Derived for automation** (not CIS text): kernel modules: squashfs

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The `squashfs` filesystem type is a compressed read-only Linux filesystem embedded in small footprint systems (similar to `cramfs` ). A `squashfs` image can be used without having to first decompress the image.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the system. If this filesystem type is not needed, disable it.

#### Impact

Disabling squashfs will prevent the use of snap. Snap is a package manager for Linux for installing Snap packages.

"Snap" application packages of software are self-contained and work across a range of Linux distributions. This is unlike traditional Linux package management approaches, like APT or RPM, which require specifically adapted packages per Linux distribution on an application update and delay therefore application deployment from developers to their software's end-user. Snaps themselves have no dependency on any external store ("App store"), can be obtained from any source and can be therefore used for upstream software deployment. When snaps are deployed on versions of Linux, the Ubuntu app store is used as default back-end, but other stores can be enabled as well.

#### Audit

Run the following commands and verify the output is as indicated:

```
# modprobe -n -v squashfs | grep -E '(squashfs|install)'

install /bin/true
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
# modprobe -r squashfs
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-1-1-1-2"></a>

### 1.1.1.2 Ensure mounting of udf filesystems is disabled (Automated)

*PDF pages 24-25*

> **Derived for automation** (not CIS text): kernel modules: udf

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `udf` filesystem type is the universal disk format used to implement ISO/IEC 13346 and ECMA-167 specifications. This is an open vendor filesystem type for data storage on a broad range of media. This filesystem type is necessary to support writing DVDs and newer optical disc formats.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the system. If this filesystem type is not needed, disable it.

#### Audit

Run the following commands and verify the output is as indicated:

```
# modprobe -n -v udf | grep -E '(udf|install)'

install /bin/true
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
# modprobe -r udf
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-1-1-1-3"></a>

### 1.1.1.3 Ensure mounting of FAT filesystems is limited (Automated)

*PDF pages 26-27*

> **Derived for automation** (not CIS text): kernel modules: fat vfat msdos FAT

#### Profile Applicability

- Level 2 - Workstation

- Level 2 - Server

#### Description

The `FAT` filesystem format is primarily used on older windows systems and portable USB drives or flash modules. It comes in three types `FAT12` , `FAT16` , and `FAT32` all of which are supported by the `vfat` kernel module.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the system. If this filesystem type is not needed, disable it.

**Note:**

- The `FAT` filesystem format is used by UEFI systems for the EFI boot partition. Disabling the vfat module can prevent boot on UEFI systems.

- `FAT` filesystems are often used on portable USB sticks and other flash media which are commonly used to transfer files between workstations, removing VFAT support may prevent the ability to transfer files in this way.

#### Impact

The `FAT` filesystem format is used by UEFI systems for the EFI boot partition. Disabling the vfat module can prevent boot on UEFI systems.

`FAT` filesystems are often used on portable USB sticks and other flash media which are commonly used to transfer files between workstations, removing VFAT support may prevent the ability to transfer files in this way.

#### Audit

If utilizing UEFI the `FAT` filesystem format is required. If this case, ensure that the `FAT` filesystem is only used where appropriate Run the following command

```
# grep -E -i '\svfat\s' /etc/fstab
```

And review that any output is appropriate for your environment If not utilizing UEFI Run the following commands and verify the output is as indicated:

```
# modprobe -n -v fat | grep -E '(fat|install)'

install /bin/true
# lsmod | grep fat

<No output>
# modprobe -n -v vfat | grep -E '(vfat|install)'

install /bin/true
# lsmod | grep vfat

<No output>
# modprobe -n -v msdos | grep -E '(msdos|install)'

install /bin/true
# lsmod | grep msdos

<No output>
```

#### Remediation

Edit or create a file in the /etc/modprobe.d/ directory ending in `.conf` and add the following lines: Example: `vim /etc/modprobe.d/fat.conf`

```
install fat /bin/true
install vfat /bin/true
install msdos /bin/true
```

Run the following commands to unload the `msdos`, `vfat`, and `fat` modules:

```
# modprobe -r msdos
# modprobe -r vfat
# modprobe -r fat
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-1-1-2"></a>

### 1.1.2 Ensure /tmp is configured (Automated)

*PDF pages 28-31*

> **Derived for automation** (not CIS text): systemctl is-enabled: tmp.mount; systemctl unmask: tmp.mount; systemctl enable --now: tmp.mount

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/tmp` directory is a world-writable directory used for temporary storage by all users and some applications.

**Note:**

- If an entry for /tmp exists in /etc/fstab it will take precedence over entries in the tmp.mount file.

- `tmpfs` can be resized using the size={size} parameter in `/etc/fstab` or on the Options line in the tmp.mount file. If we don't specify the size, it will be half the RAM.

Resize `tmpfs` examples:

- `/etc/fstab`

```
  tmpfs   /tmp         tmpfs   rw,noexec,nodev,nosuid,size=2G          0  0
```

- `tmp.mount`

```
  [Mount]
  What=tmpfs
  Where=/tmp
  Type=tmpfs
  Options=mode=1777,strictatime,size=2G,noexec,nodev,nosuid
```

#### Rationale

Making `/tmp` its own file system allows an administrator to set the `noexec` option on the mount, making `/tmp` useless for an attacker to install executable code. It would also prevent an attacker from establishing a hardlink to a system setuid program and wait for it to be updated. Once the program was updated, the hardlink would be broken and the attacker would have his own copy of the program. If the program happened to have a security vulnerability, the attacker could continue to exploit the known flaw.

This can be accomplished by either mounting `tmpfs` to `/tmp`, or creating a separate partition for `/tmp`.

#### Impact

Since the `/tmp` directory is intended to be world-writable, there is a risk of resource exhaustion if it is not bound to a separate partition.

Running out of `/tmp` space is a problem regardless of what kind of filesystem lies under it, but in a default installation a disk-based `/tmp` will essentially have the whole disk available, as it only creates a single `/` partition. On the other hand, a RAM-based `/tmp` as with `tmpfs` will almost certainly be much smaller, which can lead to applications filling up the filesystem much more easily.

#### Audit

Run the following command and verify output shows `/tmp` is mounted:

```
# mount | grep -E '\s/tmp\s'

tmpfs on /tmp type tmpfs (rw,nosuid,nodev,noexec,relatime)
```

**- IF -** `/etc/fstab` is used:

- Run the following command and verify that tmpfs has been mounted to, or a system partition has been created for `/tmp`

```
  # grep -E '\s/tmp\s' /etc/fstab | grep -E -v '^\s*#'

  tmpfs   /tmp    tmpfs   defaults,noexec,nosuid,nodev 0   0
```

**- OR/IF -** systemd `tmp.mount` file is used:

- Run the following command and verify that `tmp.mount` is enabled:

```
 # systemctl is-enabled tmp.mount

 enabled
```

#### Remediation

Create or update an entry for `/tmp` in either `/etc/fstab` **- OR -** in a systemd `tmp.mount` file:

**- IF -** `/etc/fstab` is used:

- Configure `/etc/fstab` as appropriate.

```
 _ Example:_
  tmpfs /tmp
               tmpfs     defaults,rw,nosuid,nodev,noexec,relatime  0 0
```

- Run the following command to remount `/tmp`

```
  # mount -o remount,noexec,nodev,nosuid /tmp
```

**- OR -**

**- IF -** an explicit systemd target is used to mount `/tmp`:_

- Run the following command to create the file `/etc/systemd/system/tmp.mount` if it doesn't exist:

```
  # [ ! -f /etc/systemd/system/tmp.mount ] && cp -v /usr/share/systemd/tmp.mount /etc/systemd/system/
```

- Edit the file `/etc/systemd/system/tmp.mount`:

Example `tmp.mount` file:

```
#  This file is part of systemd.
#
#  systemd is free software; you can redistribute it and/or modify it
#  under the terms of the GNU Lesser General Public License as published by
#  the Free Software Foundation; either version 2.1 of the License, or
#  (at your option) any later version.

[Unit]
Description=Temporary Directory (/tmp)
Documentation=man:hier(7) Documentation=https://www.freedesktop.org/wiki/Software/systemd/APIFileSystems
ConditionPathIsSymbolicLink=!/tmp
DefaultDependencies=no
Conflicts=umount.target
Before=local-fs.target umount.target
After=swap.target

[Mount]
What=tmpfs
Where=/tmp
Type=tmpfs
Options=mode=1777,strictatime,nosuid,nodev,nosuid

[Install]
WantedBy=local-fs.target
```

- Run the following command to reload the systemd daemon:

```
  # systemctl daemon-reload
```

- Run the following command to unmask `tmp.mount`:

```
  # systemctl unmask tmp.mount
```

- Run the following command to enable and start `tmp.mount`:

```
  # systemctl enable --now tmp.mount
```

#### References

1. AJ Lewis, "LVM HOWTO", http://tldp.org/HOWTO/LVM-HOWTO/

2. https://www.freedesktop.org/wiki/Software/systemd/APIFileSystems/

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 13 Data Protection<br>Data Protection |  |  |  |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-1-1-3"></a>

### 1.1.3 Ensure noexec option set on /tmp partition (Automated)

*PDF pages 32-33*

> **Derived for automation** (not CIS text): systemctl restart: tmp.mount; mount /tmp: noexec

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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

Edit the `/etc/fstab` file **OR** the `/etc/systemd/system/local-``fs.target.wants/tmp.mount` file:

**- IF -** `/etc/fstab` is used to mount `/tmp` Edit the `/etc/fstab` file and add `noexec` to the fourth field (mounting options) for the `/tmp` partition. See the `fstab(5)` manual page for more information. Run the following command to remount `/tmp` :

```
# mount -o remount,noexec /tmp
```

**- OR/IF -** an explicit systemd target is used to mount `/tmp`: Edit `/etc/systemd/system/local-fs.target.wants/tmp.mount` to add `noexec` to the `/tmp` mount options:

```
[Mount]
Options=mode=1777,strictatime,noexec,nodev,nosuid
```

Run the following command to restart the systemd daemon:

```
#  systemctl daemon-reload
```

Run the following command to restart `tmp.mount`

```
# systemctl restart tmp.mount
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |

#### Additional Information

These remediation steps are based on following the remediation guidance in item 1.1.2.

If a different file name was used that name should replace tmp.mount in the path `/etc/systemd/system/local-fs.target.wants/tmp.mount`

The contents of `/etc/systemd/system/local-fs.target.wants` should exist as a symlink to the file created in `/etc/systemd/system`.

If the path `/etc/systemd/system/local-fs.target.wants/tmp.mount` does not exist this could indicate that the remediation steps from 1.1.2 were not completed successfully.

<a id="rec-1-1-4"></a>

### 1.1.4 Ensure nodev option set on /tmp partition (Automated)

*PDF pages 34-35*

> **Derived for automation** (not CIS text): systemctl restart: tmp.mount; mount /tmp: nodev

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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

Edit the `/etc/fstab` file **OR** the `/etc/systemd/system/local-``fs.target.wants/tmp.mount` file:

**- IF -** `/etc/fstab` is used to mount `/tmp`: Edit the `/etc/fstab` file and add `nodev` to the fourth field (mounting options) for the `/tmp` partition. See the `fstab(5)` manual page for more information. Run the following command to remount `/tmp` :

```
# mount -o remount,nodev /tmp
```

**- OR/IF -** an explicit systemd target is used to mount `/tmp`: Edit `/etc/systemd/system/local-fs.target.wants/tmp.mount` to add `nodev` to the `/tmp` mount options:

```
[Mount]
Options=mode=1777,strictatime,noexec,nodev,nosuid
```

Run the following command to restart the systemd daemon:

```
#  systemctl daemon-reload
```

Run the following command to restart `tmp.mount`

```
# systemctl restart tmp.mount
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

#### Additional Information

These remediation steps are based on following the remediation guidance in item 1.1.2.

If a different file name was used that name should replace tmp.mount in the path `/etc/systemd/system/local-fs.target.wants/tmp.mount`

The contents of `/etc/systemd/system/local-fs.target.wants` should exist as a symlink to the file created in `/etc/systemd/system`.

If the path `/etc/systemd/system/local-fs.target.wants/tmp.mount` does not exist this could indicate that the remediation steps from 1.1.2 were not completed successfully.

<a id="rec-1-1-5"></a>

### 1.1.5 Ensure nosuid option set on /tmp partition (Automated)

*PDF pages 36-37*

> **Derived for automation** (not CIS text): systemctl restart: tmp.mount; mount /tmp: nosuid

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `nosuid` mount option specifies that the filesystem cannot contain `setuid` files.

#### Rationale

Since the `/tmp` filesystem is only intended for temporary file storage, set this option to ensure that users cannot create `setuid` files in `/tmp`.

#### Audit

Verify that the `nosuid` option is set if a `/tmp` partition exists Run the following command and verify that nothing is returned:

```
# mount | grep -E '\s/tmp\s' | grep -v nosuid
```

#### Remediation

**- IF -** `/etc/fstab` is used to mount `/tmp` Edit the `/etc/fstab` file and add `nosuid` to the fourth field (mounting options) for the `/tmp` partition. See the `fstab(5)` manual page for more information. Run the following command to remount `/tmp` :

```
# mount -o remount,nosuid /tmp
```

**- OR/IF -** an explicit systemd target is used to mount `/tmp`: Edit `/etc/systemd/system/local-fs.target.wants/tmp.mount` to add `nosuid` to the `/tmp` mount options:

```
[Mount]
Options=mode=1777,strictatime,noexec,nodev,nosuid
```

Run the following command to restart the systemd daemon:

```
#  systemctl daemon-reload
```

Run the following command to restart `tmp.mount`:

```
# systemctl restart tmp.mount
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |
| v7 | 13 Data Protection<br>Data Protection |  |  |  |

#### Additional Information

These remediation steps are based on following the remediation guidance in item 1.1.2.

If a different file name was used that name should replace tmp.mount in the path `/etc/systemd/system/local-fs.target.wants/tmp.mount`

The contents of `/etc/systemd/system/local-fs.target.wants` should exist as a symlink to the file created in `/etc/systemd/system`.

If the path `/etc/systemd/system/local-fs.target.wants/tmp.mount` does not exist this could indicate that the remediation steps from 1.1.2 were not completed successfully.

<a id="rec-1-1-6"></a>

### 1.1.6 Ensure /dev/shm is configured (Automated)

*PDF pages 38-39*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`/dev/shm` is a traditional shared memory concept. One program will create a memory portion, which other processes (if permitted) can access. If /dev/shm is not configured, `tmpfs` will be mounted to `/dev/shm` by systemd.

**Note:**

- An entry for `/dev/shm` in `/etc/fstab` will take precedence.

- `tmpfs` can be resized using the size={size} parameter in `/etc/fstab`. If we don't specify the size, it will be half the RAM.

Resize `tmpfs` example:

```
  tmpfs   /dev/shm    tmpfs   defaults,noexec,nodev,nosuid,size=2G  0   0
```

#### Rationale

Any user can upload and execute files inside the `/dev/shm` similar to the `/tmp` partition. Configuring `/dev/shm` allows an administrator to set the `noexec` option on the mount, making `/dev/shm` useless for an attacker to install executable code. It would also prevent an attacker from establishing a hardlink to a system setuid program and wait for it to be updated. Once the program was updated, the hardlink would be broken and the attacker would have his own copy of the program. If the program happened to have a security vulnerability, the attacker could continue to exploit the known flaw.

#### Audit

Run the following command and verify output shows `/dev/shm` is mounted:

```
# mount | grep -E '\s/dev/shm\s'

tmpfs on /dev/shm type tmpfs (rw,nosuid,nodev,noexec)
```

Run the following command and verify an entry for `/dev/shm` exists in `/etc/fstab`:

```
# grep -E '\s/dev/shm\s' /etc/fstab

tmpfs /dev/shm tmpfs defaults,noexec,nodev,nosuid 0 0
```

#### Remediation

Edit `/etc/fstab` and add or edit the following line:

```
tmpfs      /dev/shm    tmpfs   defaults,noexec,nodev,nosuid   0 0
```

Run the following command to remount `/dev/shm`:

```
# mount -o remount,noexec,nodev,nosuid /dev/shm
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |
| v7 | 13 Data Protection<br>Data Protection |  |  |  |

<a id="rec-1-1-7"></a>

### 1.1.7 Ensure noexec option set on /dev/shm partition (Automated)

*PDF pages 40-41*

> **Derived for automation** (not CIS text): mount /dev/shm: noexec

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `noexec` mount option specifies that the filesystem cannot contain executable binaries.

**Note:** `/dev/shm` is mounted automatically by systemd. `/dev/shm` needs to be added to `/etc/fstab` to add mount options even though it is already being mounted on boot.

#### Rationale

Setting this option on a file system prevents users from executing programs from shared memory. This deters users from introducing potentially malicious software on the system.

#### Audit

Run the following command to verify that the `noexec` option is set:

```
# mount | grep -E '\s/dev/shm\s' | grep -v noexec
```

Nothing should be returned.

#### Remediation

Edit the `/etc/fstab` file and add `noexec` to the fourth field (mounting options) for the `/dev/shm` partition. See the `fstab(5)` manual page for more information. Run the following command to remount `/dev/shm`:

```
# mount -o remount,noexec,nodev,nosuid /dev/shm
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |
| v7 | 13 Data Protection<br>Data Protection |  |  |  |

<a id="rec-1-1-8"></a>

### 1.1.8 Ensure nodev option set on /dev/shm partition (Automated)

*PDF pages 42-42*

> **Derived for automation** (not CIS text): mount /dev/shm: nodev

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `nodev` mount option specifies that the filesystem cannot contain special devices.

**Note:** `/dev/shm` is mounted automatically by systemd. `/dev/shm` needs to be added to `/etc/fstab` to add mount options even though it is already being mounted on boot.

#### Rationale

Since the `/dev/shm` filesystem is not intended to support devices, set this option to ensure that users cannot attempt to create special devices in `/dev/shm` partitions.

#### Audit

Run the following command to verify that the `nodev` option is set:

```
# mount | grep -E '\s/dev/shm\s' | grep -v nodev
```

Nothing should be returned.

#### Remediation

Edit the `/etc/fstab` file and add `nodev` to the fourth field (mounting options) for the `/dev/shm` partition. See the `fstab(5)` manual page for more information. Run the following command to remount `/dev/shm`:

```
# mount -o remount,noexec,nodev,nosuid /dev/shm
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |
| v7 | 13 Data Protection<br>Data Protection |  |  |  |

<a id="rec-1-1-9"></a>

### 1.1.9 Ensure nosuid option set on /dev/shm partition (Automated)

*PDF pages 43-43*

> **Derived for automation** (not CIS text): mount /dev/shm: nosuid

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `nosuid` mount option specifies that the filesystem cannot contain `setuid` files.

**Note:** `/dev/shm` is mounted automatically by systemd. `/dev/shm` needs to be added to `/etc/fstab` to add mount options even though it is already being mounted on boot.

#### Rationale

Setting this option on a file system prevents users from introducing privileged programs onto the system and allowing non-root users to execute them.

#### Audit

Run the following command to verify that the `nosuid` option is set:

```
# mount | grep -E '\s/dev/shm\s' | grep -v nosuid
```

#### Remediation

Edit the `/etc/fstab` file and add `nosuid` to the fourth field (mounting options) for the `/dev/shm` partition. See the `fstab(5)` manual page for more information. Run the following command to remount `/dev/shm`:

```
# mount -o remount,noexec,nodev,nosuid /dev/shm
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |
| v7 | 13 Data Protection<br>Data Protection |  |  |  |

<a id="rec-1-1-10"></a>

### 1.1.10 Ensure separate partition exists for /var (Automated)

*PDF pages 44-45*

> **Derived for automation** (not CIS text): mount /var: separate partition

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The `/var` directory is used by daemons and other system services to temporarily store dynamic data. Some directories created by these processes may be world-writable.

**Note:** When modifying `/var` it is advisable to bring the system to emergency mode (so auditd is not running), rename the existing directory, mount the new file system, and migrate the data over before returning to multiuser mode.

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-1-1-11"></a>

### 1.1.11 Ensure separate partition exists for /var/tmp (Automated)

*PDF pages 46-47*

> **Derived for automation** (not CIS text): mount /var/tmp: separate partition

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The `/var/tmp` directory is a world-writable directory used for temporary storage by all users and some applications and is intended for temporary files that are preserved across reboots.

**Note:** `tmpfs` should not be used for `/var/tmp/`. `tmpfs` is a temporary filesystem that resides in memory and/or swap partition(s). Files in `tmpfs` are automatically cleared at each bootup.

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
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |
| v7 | 13 Data Protection<br>Data Protection |  |  |  |

<a id="rec-1-1-12"></a>

### 1.1.12 Ensure noexec option set on /var/tmp partition (Automated)

*PDF pages 48-48*

> **Derived for automation** (not CIS text): mount /var/tmp: noexec

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `noexec` mount option specifies that the filesystem cannot contain executable binaries.

#### Rationale

Since the `/var/tmp` filesystem is only intended for temporary file storage, set this option to ensure that users cannot run executable binaries from `/var/tmp` .

#### Audit

If a `/var/tmp` partition exists: Run the following command to verify that the `noexec` option is set:

```
# mount | grep -E '\s/var/tmp\s' | grep -v noexec

Nothing should be returned
```

#### Remediation

Edit the `/etc/fstab` file and add `noexec` to the fourth field (mounting options) for the `/var/tmp` partition. See the `fstab(5)` manual page for more information. Run the following command to remount `/var/tmp` :

```
# mount -o remount,noexec /var/tmp
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |

<a id="rec-1-1-13"></a>

### 1.1.13 Ensure nodev option set on /var/tmp partition (Automated)

*PDF pages 49-50*

> **Derived for automation** (not CIS text): mount /var/tmp: nodev

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `nodev` mount option specifies that the filesystem cannot contain special devices.

#### Rationale

Since the `/var/tmp` filesystem is not intended to support devices, set this option to ensure that users cannot attempt to create block or character special devices in `/var/tmp` .

#### Audit

If a `/var/tmp` partition exists: Run the following command to verify that the `nodev` option is set:

```
# mount | grep -E '\s/var/tmp\s' | grep -v nodev
```

Nothing should be returned.

#### Remediation

Edit the `/etc/fstab` file and add `nodev` to the fourth field (mounting options) for the `/var/tmp` partition. See the `fstab(5)` manual page for more information. Run the following command to remount `/var/tmp` :

```
# mount -o remount,nodev /var/tmp
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |
| v7 | 13 Data Protection<br>Data Protection |  |  |  |

<a id="rec-1-1-14"></a>

### 1.1.14 Ensure nosuid option set on /var/tmp partition (Automated)

*PDF pages 51-51*

> **Derived for automation** (not CIS text): mount /var/tmp: nosuid

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `nosuid` mount option specifies that the filesystem cannot contain `setuid` files.

#### Rationale

Since the `/var/tmp` filesystem is only intended for temporary file storage, set this option to ensure that users cannot create `setuid` files in `/var/tmp` .

#### Audit

**- IF -** a `/var/tmp` partition exists: Run the following command to verify that that the `nosuid` option is set:

```
# mount | grep -E '\s/var/tmp\s' | grep -v nosuid
```

Nothing should be returned.

#### Remediation

Edit the `/etc/fstab` file and add `nosuid` to the fourth field (mounting options) for the `/var/tmp` partition. See the `fstab(5)` manual page for more information. Run the following command to remount `/var/tmp` :

```
# mount -o remount,nosuid /var/tmp
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |
| v7 | 13 Data Protection<br>Data Protection |  |  |  |

<a id="rec-1-1-15"></a>

### 1.1.15 Ensure separate partition exists for /var/log (Automated)

*PDF pages 52-53*

> **Derived for automation** (not CIS text): mount /var/log: separate partition

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The `/var/log` directory is used by system services to store log data.

#### Rationale

There are two important reasons to ensure that system logs are stored on a separate partition: protection against resource exhaustion (since logs can grow quite large) and protection of audit data.

**Note:** When modifying `/var/log` it is advisable to bring the system to emergency mode (so auditd is not running), rename the existing directory, mount the new file system, and migrate the data over before returning to multiuser mode.

#### Impact

Resizing filesystems is a common activity in cloud-hosted servers. Separate filesystem partitions may prevent successful resizing, or may require the installation of additional tools solely for the purpose of resizing operations. The use of these additional tools may introduce their own security considerations.

#### Audit

Run the following command and verify output shows `/var/log` is mounted:

```
# mount | grep -E '\s/var/log\s'

<device> on /var/log type ext4 (rw,nosuid,nodev,noexec,relatime)
```

#### Remediation

For new installations, during installation create a custom partition setup and specify a separate partition for `/var/log` . For systems that were previously installed, create a new partition and configure `/etc/fstab` as appropriate.

#### References

1. AJ Lewis, "LVM HOWTO", http://tldp.org/HOWTO/LVM-HOWTO/

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. | ● | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

<a id="rec-1-1-16"></a>

### 1.1.16 Ensure separate partition exists for /var/log/audit (Automated)

*PDF pages 54-55*

> **Derived for automation** (not CIS text): mount /var/log/audit: separate partition

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The auditing daemon, `auditd` , stores log data in the `/var/log/audit` directory.

**Note:** When modifying `/var/log/audit` it is advisable to bring the system to emergency mode (so auditd is not running), rename the existing directory, mount the new file system, and migrate the data over before returning to multiuser mode.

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. | ● | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

<a id="rec-1-1-17"></a>

### 1.1.17 Ensure separate partition exists for /home (Automated)

*PDF pages 56-57*

> **Derived for automation** (not CIS text): mount /home: separate partition

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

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
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |
| v7 | 13 Data Protection<br>Data Protection |  |  |  |

<a id="rec-1-1-18"></a>

### 1.1.18 Ensure nodev option set on /home partition (Automated)

*PDF pages 58-59*

> **Derived for automation** (not CIS text): mount /home: nodev

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `nodev` mount option specifies that the filesystem cannot contain special devices.

**Note:** The actions in this recommendation refer to the `/home` partition, which is the default user partition. If you have created other user partitions, it is recommended that the Remediation and Audit steps be applied to these partitions as well.

#### Rationale

Since the user partitions are not intended to support devices, set this option to ensure that users cannot attempt to create block or character special devices.

#### Audit

**- IF -** a `/home` partition exists: Run the following command to verify that that the `nodev` option is set:

```
# mount | grep -E '\s/home\s' | grep -v nodev
```

Nothing should be returned.

#### Remediation

Edit the `/etc/fstab` file and add `nodev` to the fourth field (mounting options) for the `/home` partition. See the `fstab(5)` manual page for more information. Run the following command to remount `/home/` with the `nodev` mount option:

```
# mount -o remount,nodev /home
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |
| v7 | 13 Data Protection<br>Data Protection |  |  |  |

<a id="rec-1-1-19"></a>

### 1.1.19 Ensure noexec option set on removable media partitions (Manual)

*PDF pages 60-61*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |
| v7 | 13 Data Protection<br>Data Protection |  |  |  |

<a id="rec-1-1-20"></a>

### 1.1.20 Ensure nodev option set on removable media partitions (Manual)

*PDF pages 62-62*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |
| v7 | 13 Data Protection<br>Data Protection |  |  |  |

<a id="rec-1-1-21"></a>

### 1.1.21 Ensure nosuid option set on removable media partitions (Manual)

*PDF pages 63-63*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |
| v7 | 13 Data Protection<br>Data Protection |  |  |  |

<a id="rec-1-1-22"></a>

### 1.1.22 Ensure sticky bit is set on all world-writable directories (Automated)

*PDF pages 64-65*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Setting the sticky bit on world writable directories prevents users from deleting or renaming files in that directory that are not owned by them.

#### Rationale

This feature prevents the ability to delete or rename files in world writable directories (such as `/tmp` ) that are owned by another user.

#### Audit

Run the following command to verify no world writable directories exist without the sticky bit set:

```
# df --local -P 2> /dev/null | awk '{if (NR!=1) print $6}' | xargs -I '{}' find '{}' -xdev -type d \( -perm -0002 -a ! -perm -1000 \) 2>/dev/null
```

Nothing should be returned.

#### Remediation

Run the following command to set the sticky bit on all world writable directories:

```
# df --local -P | awk '{if (NR!=1) print $6}' | xargs -I '{}' find '{}' -xdev -type d \( -perm -0002 -a ! -perm -1000 \) 2>/dev/null | xargs -I '{}' chmod a+t '{}'
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |
| v7 | 13 Data Protection<br>Data Protection |  |  |  |

<a id="rec-1-1-23"></a>

### 1.1.23 Disable Automounting (Automated)

*PDF pages 66-67*

> **Derived for automation** (not CIS text): systemctl is-enabled: autofs; systemctl mask --now: autofs

#### Profile Applicability

- Level 1 - Server

- Level 2 - Workstation

#### Description

`autofs` allows automatic mounting of devices, typically including CD/DVDs and USB drives.

**Note:**

- Additional methods of disabling a service exist. Consult your distribution documentation for appropriate methods.

- This control should align with the tolerance of the use of portable drives and optical media in the organization.

- On a server requiring an admin to manually mount media can be part of defense-in-depth to reduce the risk of unapproved software or information being introduced or proprietary software or information being exfiltrated.

- If admins commonly use flash drives and Server access has sufficient physical controls, requiring manual mounting may not increase security.

#### Rationale

With automounting enabled anyone with physical access could attach a USB drive or disc and have its contents available in system even if they lacked permissions to mount it themselves.

#### Impact

The use of portable hard drives is very common for workstation users. If your organization allows the use of portable storage or media on workstations and physical access controls to workstations is considered adequate there is little value add in turning off automounting.

#### Audit

Run the following command to verify `autofs` is not enabled:

```
# systemctl is-enabled autofs
```

Verify result is not `enabled`.

#### Remediation

Run the following command to mask `autofs`:

```
# systemctl --now mask autofs
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 10.3 Disable Autorun and Autoplay for Removable Media<br>Disable autorun and autoplay auto-execute functionality for removable media. | ● | ● | ● |
| v7 | 8.4 Configure Anti-Malware Scanning of Removable Devices<br>Configure devices so that they automatically conduct an anti-malware scan of removable media when inserted or connected. | ● | ● | ● |
| v7 | 8.5 Configure Devices Not To Auto-run Content<br>Configure devices to not auto-run content from removable media. | ● | ● | ● |

## 1.2 Configure Software Updates

Most distributions use a package manager such as yum, apt, or zypper to install and update software packages. Patch management procedures may vary widely between enterprises. Large enterprises may choose to install a local updates server that can be used in place of their distributions servers, whereas a single deployment of a system may prefer to get updates directly. Updates can be performed automatically or manually, depending on the site's policy for patch management. Many large enterprises prefer to test patches on a non-production system before rolling out to production.

For the purpose of this benchmark, the requirement is to ensure that a patch management system is configured and maintained. The specifics on patch update procedures are left to the organization.

<a id="rec-1-2-1"></a>

### 1.2.1 Ensure GPG keys are configured (Manual)

*PDF pages 69-69*

> **Derived for automation** (not CIS text): packages query: gpg-pubkey

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Most packages managers implement GPG key signing to verify package integrity during installation.

#### Rationale

It is important to ensure that updates are obtained from a valid source to protect against spoofing that could lead to the inadvertent installation of malware on the system.

#### Audit

Verify GPG keys are configured correctly for your package manager. Depending on the package management in use one of the following command groups may provide the needed information:

```
# rpm -q gpg-pubkey --qf '%{name}-%{version}-%{release} --> %{summary}\n'
```

#### Remediation

Update your package manager GPG keys in accordance with site policy.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 7.3 Perform Automated Operating System Patch Management<br>Perform operating system updates on enterprise assets through automated patch management on a monthly, or more frequent, basis. | ● | ● | ● |
| v8 | 7.4 Perform Automated Application Patch Management<br>Perform application updates on enterprise assets through automated patch management on a monthly, or more frequent, basis. | ● | ● | ● |
| v7 | 3.4 Deploy Automated Operating System Patch Management Tools<br>Deploy automated software update tools in order to ensure that the operating systems are running the most recent security updates provided by the software vendor. | ● | ● | ● |
| v7 | 3.5 Deploy Automated Software Patch Management Tools<br>Deploy automated software update tools in order to ensure that third-party software on all systems is running the most recent security updates provided by the software vendor. | ● | ● | ● |

<a id="rec-1-2-2"></a>

### 1.2.2 Ensure package manager repositories are configured (Manual)

*PDF pages 70-70*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Systems need to have package manager repositories configured to ensure they receive the latest patches and updates.

#### Rationale

If a system's package repositories are misconfigured important patches may not be identified or a rogue repository could introduce compromised software.

#### Audit

Run the following command to verify repositories are configured correctly:

```
# zypper repos
```

#### Remediation

Configure your package manager repositories according to site policy.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 7.3 Perform Automated Operating System Patch Management<br>Perform operating system updates on enterprise assets through automated patch management on a monthly, or more frequent, basis. | ● | ● | ● |
| v8 | 7.4 Perform Automated Application Patch Management<br>Perform application updates on enterprise assets through automated patch management on a monthly, or more frequent, basis. | ● | ● | ● |
| v7 | 3.4 Deploy Automated Operating System Patch Management Tools<br>Deploy automated software update tools in order to ensure that the operating systems are running the most recent security updates provided by the software vendor. | ● | ● | ● |
| v7 | 3.5 Deploy Automated Software Patch Management Tools<br>Deploy automated software update tools in order to ensure that third- party software on all systems is running the most recent security updates provided by the software vendor. | ● | ● | ● |

<a id="rec-1-2-3"></a>

### 1.2.3 Ensure gpgcheck is globally activated (Automated)

*PDF pages 71-71*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `gpgcheck` option, found in the main section of the `/etc/zypp/zypp.conf` and individual `/etc/zypp/repos.d/*.repo` files determines if an RPM package's signature is checked prior to its installation.

#### Rationale

It is important to ensure that an RPM's package signature is always checked prior to installation to ensure that the software is obtained from a trusted source.

#### Audit

Run the following command and verify `gpgcheck` is set to `1`:

```
# grep ^\s*gpgcheck /etc/zypp/zypp.conf

gpgcheck=1
```

Run the following command and verify that all instances of `gpgcheck` returned are set to `1`:

```
# awk -v 'RS=[' -F '\n' '/\n\s*enabled\s*=\s*1(\W.*)?$/ && ! /\n\s*gpgcheck\s*=\s*1(\W.*)?$/ { t=substr($1, 1, index($1, "]")-1); print t, "does not have gpgcheck enabled." }' /etc/zypp/repos.d/*.repo
```

#### Remediation

Edit `/etc/zypp/zypp.conf` and set '`gpgcheck=1`' in the `[main]` section. Edit any failing files in `/etc/zypp/repos.d/*.repo` and set all instances of `gpgcheck` to `1`.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 7.3 Perform Automated Operating System Patch Management<br>Perform operating system updates on enterprise assets through automated patch management on a monthly, or more frequent, basis. | ● | ● | ● |
| v7 | 3.4 Deploy Automated Operating System Patch Management Tools<br>Deploy automated software update tools in order to ensure that the operating systems are running the most recent security updates provided by the software vendor. | ● | ● | ● |

## 1.3 Configure sudo

sudo allows a permitted user to execute a command as the superuser or another user, as specified by the security policy. The invoking user's real (not effective) user ID is used to determine the user name with which to query the security policy.

sudo supports a plugin architecture for security policies and input/output logging. Third parties can develop and distribute their own policy and I/O logging plugins to work seamlessly with the sudo front end. The default security policy is sudoers, which is configured via the file /etc/sudoers.

<a id="rec-1-3-1"></a>

### 1.3.1 Ensure sudo is installed (Automated)

*PDF pages 73-74*

> **Derived for automation** (not CIS text): packages query: sudo; packages install: sudo

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

sudo allows a permitted user to execute a command as the superuser or another user, as specified by the security policy. The invoking user's real (not effective) user ID is used to determine the user name with which to query the security policy.

#### Rationale

sudo supports a plugin architecture for security policies and input/output logging. Third parties can develop and distribute their own policy and I/O logging plugins to work seamlessly with the sudo front end. The default security policy is sudoers, which is configured via the file /etc/sudoers.

The security policy determines what privileges, if any, a user has to run sudo. The policy may require that users authenticate themselves with a password or another authentication mechanism. If authentication is required, sudo will exit if the user's password is not entered within a configurable time limit. This limit is policy-specific.

#### Audit

Run the following command to verify that `sudo` is installed:

```
# rpm -q sudo

sudo-<VERSION>
```

#### Remediation

Run the following command to install sudo.

```
# zypper install sudo
```

#### References

1. SUDO(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 4 Controlled Use of Administrative Privileges<br>Controlled Use of Administrative Privileges |  |  |  |

<a id="rec-1-3-2"></a>

### 1.3.2 Ensure sudo commands use pty (Automated)

*PDF pages 75-76*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

sudo can be configured to run only from a pseudo-pty

**Note:** visudo edits the sudoers file in a safe fashion, analogous to vipw(8). visudo locks the sudoers file against multiple simultaneous edits, provides basic sanity checks, and checks for parse errors. If the sudoers file is currently being edited you will receive a message to try again later. The `-f` option allows you to tell `visudo` which file to edit.

#### Rationale

Attackers can run a malicious program using sudo, which would again fork a background process that remains even when the main program has finished executing.

This can be mitigated by configuring sudo to run other commands only from a pseudo-pty, whether I/O logging is turned on or not.

#### Audit

Run the following command to verify that `sudo` can only run other commands from a pseudo-pty:

```
# grep -Ei '^\s*Defaults\s+([^#]\S+,\s*)?use_pty\b' /etc/sudoers /etc/sudoers.d/*

Defaults use_pty
```

#### Remediation

Edit the file `/etc/sudoers` or a file in `/etc/sudoers.d/` with `visudo` or `visudo -f` `<PATH TO FILE>` and add the following line:

```
Defaults use_pty
```

#### References

1. SUDO(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 4 Controlled Use of Administrative Privileges<br>Controlled Use of Administrative Privileges |  |  |  |

<a id="rec-1-3-3"></a>

### 1.3.3 Ensure sudo log file exists (Automated)

*PDF pages 77-78*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

sudo can use a custom log file

**Note:** visudo edits the sudoers file in a safe fashion, analogous to vipw(8). visudo locks the sudoers file against multiple simultaneous edits, provides basic sanity checks, and checks for parse errors. If the sudoers file is currently being edited you will receive a message to try again later. The `-f` option allows you to tell `visudo` which file to edit.

#### Rationale

A sudo log file simplifies auditing of sudo commands

#### Impact

Editing the sudo configuration incorrectly can cause sudo to stop functioning

#### Audit

Verify that sudo has a custom log file configured Run the following command:

```
# grep -Ei '^\s*Defaults\s+([^#;]+,\s*)?logfile\s*=\s*(")?[^#;]+(")?' /etc/sudoers /etc/sudoers.d/*

Defaults logfile="/var/log/sudo.log"
```

#### Remediation

edit the file `/etc/sudoers` or a file in `/etc/sudoers.d/` with `visudo` or `visudo -f` `<PATH TO FILE>` and add the following line:

```
Defaults  logfile="<PATH TO CUSTOM LOG FILE>"
```

**Example**

```
Defaults  logfile="/var/log/sudo.log"
```

#### References

1. SUDO(8)

2. VISUDO(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

## 1.4 Filesystem Integrity Checking

AIDE is a file integrity checking tool, similar in nature to Tripwire. While it cannot prevent intrusions, it can detect unauthorized changes to configuration files by alerting when the files are changed. When setting up AIDE, decide internally what the site policy will be concerning integrity checking. Review the AIDE quick start guide and AIDE documentation before proceeding.

<a id="rec-1-4-1"></a>

### 1.4.1 Ensure AIDE is installed (Automated)

*PDF pages 80-81*

> **Derived for automation** (not CIS text): packages query: aide; packages install: aide

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

AIDE takes a snapshot of filesystem state including modification times, permissions, and file hashes which can then be used to compare against the current state of the filesystem to detect modifications to the system.

**Note:** The prelinking feature can interfere with AIDE because it alters binaries to speed up their start up times. Run prelink -ua to restore the binaries to their prelinked state, thus avoiding false positives from AIDE.

#### Rationale

By monitoring the filesystem state compromised files can be detected to prevent or limit the exposure of accidental or malicious misconfigurations or modified binaries.

#### Audit

Run the following command and verify `aide` is installed:

```
# rpm -q aide

aide-<version>
```

#### Remediation

Configure AIDE as appropriate for your environment. Consult the AIDE documentation for options. Run the following command to install AIDE:

```
# zypper install aide
```

Run the following commands to initialize AIDE:

```
# aide --init

# mv /var/lib/aide/aide.db.new /var/lib/aide/aide.db
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.14 Log Sensitive Data Access<br>Log sensitive data access, including modification and disposal. |  |  | ● |
| v7 | 14.9 Enforce Detail Logging for Access or Changes to Sensitive Data<br>Enforce detailed audit logging for access to sensitive data or changes to sensitive data (utilizing tools such as File Integrity Monitoring or Security Information and Event Monitoring). |  |  | ● |

<a id="rec-1-4-2"></a>

### 1.4.2 Ensure filesystem integrity is regularly checked (Automated)

*PDF pages 82-84*

> **Derived for automation** (not CIS text): systemctl is-enabled: aidecheck.service aidecheck.timer; systemctl status: aidecheck.timer; systemctl enable: aidecheck.service; systemctl enable --now: aidecheck.timer; /etc/systemd/system/aidecheck.* owner=root group=root; /etc/systemd/system/aidecheck.* mode=0644

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Periodic checking of the filesystem integrity is needed to detect changes to the filesystem.

**Note:** The checking in this recommendation occurs every day at 5am. Alter the frequency and time of the checks in compliance with site policy.

#### Rationale

Periodic file checking allows the system administrator to determine on a regular basis if critical files have been changed in an unauthorized fashion.

#### Audit

Run the following commands to determine if there is a `cron` job scheduled to run the aide check.

```
# crontab -u root -l | grep aide
# grep -r aide /etc/cron.* /etc/crontab
```

Ensure a cron job in compliance with site policy is returned.

**- OR -** Run the following commands to verify that `aidecheck.service` and `aidecheck.timer` are enabled and `aidecheck.timer` is running

```
# systemctl is-enabled aidecheck.service

# systemctl is-enabled aidecheck.timer
# systemctl status aidecheck.timer
```

#### Remediation

**- IF -** cron will be used to schedule and run aide check Run the following command:

```
# crontab -u root -e
```

Add the following line to the crontab:

```
0 5 * * * /usr/bin/aide --check
```

**- OR/IF -** `aidecheck.service` and `aidecheck.timer` will be used to schedule and run aide check: Create or edit the file `/etc/systemd/system/aidecheck.service` and add the following lines:

```
[Unit]
Description=Aide Check

[Service]
Type=simple
ExecStart=/usr/bin/aide --check

[Install]
WantedBy=multi-user.target
```

Create or edit the file `/etc/systemd/system/aidecheck.timer` and add the following lines:

```
[Unit]
Description=Aide check every day at 5AM

[Timer]
OnCalendar=*-*-* 05:00:00
Unit=aidecheck.service

[Install]
WantedBy=multi-user.target
```

Run the following commands:

```
# chown root:root /etc/systemd/system/aidecheck.*
# chmod 0644 /etc/systemd/system/aidecheck.*

# systemctl daemon-reload

# systemctl enable aidecheck.service
# systemctl --now enable aidecheck.timer
```

#### References

1. https://github.com/konstruktoid/hardening/blob/master/config/aidecheck.service

2. https://github.com/konstruktoid/hardening/blob/master/config/aidecheck.timer

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.14 Log Sensitive Data Access<br>Log sensitive data access, including modification and disposal. |  |  | ● |
| v7 | 14.9 Enforce Detail Logging for Access or Changes to Sensitive Data<br>Enforce detailed audit logging for access to sensitive data or changes to sensitive data (utilizing tools such as File Integrity Monitoring or Security Information and Event Monitoring). |  |  | ● |

## 1.5 Secure Boot Settings

The recommendations in this section focus on securing the bootloader and settings involved in the boot process directly.

<a id="rec-1-5-1"></a>

### 1.5.1 Ensure bootloader password is set (Automated)

*PDF pages 86-87*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Setting the boot loader password will require that anyone rebooting the system must enter a password before being able to set command line boot parameters

**Note:**

- This recommendation is designed around the grub2 bootloader, if LILO or another bootloader is in use in your environment enact equivalent settings. Replace `/boot/grub2/grub.cfg` with the appropriate grub configuration file for your environment

- The information can be placed in any `/etc/grub.d` file as long as that file is incorporated into `grub.cfg`

- The superuser/user information and password should not be contained in the /etc/grub.d/00_header file.

- A custom file, such as `/etc/grub.d/40_custom` should be used so it is not overwritten should the Grub package be updated.

#### Rationale

Requiring a boot password upon execution of the boot loader will prevent an unauthorized user from entering boot parameters or changing the boot partition. This prevents users from weakening security (e.g. turning off SELinux at boot time).

#### Impact

- If password protection is enabled, only the designated superuser can edit a Grub 2 menu item by pressing "e" or access the GRUB 2 command line by pressing "c"

- If GRUB 2 is set up to boot automatically to a password-protected menu entry the user has no option to back out of the password prompt to select another menu entry. Holding the SHIFT key will not display the menu in this case. The user must enter the correct username and password. If unable, the configuration files will have to be edited via the LiveCD or other means to fix the problem

- You can add --unrestricted to the menu entries to allow the system to boot without entering a password. Password will still be required to edit menu items.

#### Audit

Run the following commands:

```
# grep "^\s*set superusers" /boot/grub2/grub.cfg

set superusers="<username>"
# grep "^\s*password" /boot/grub2/grub.cfg

password_pbkdf2 <username> <encrypted-password>
```

#### Remediation

create an encrypted password with `grub2-mkpasswd-pbkdf2`:

```
# grub2-mkpasswd-pbkdf2

Enter password: <password>
Reenter password: <password>

Your PBKDF2 is <encrypted-password>
```

Add the following into `/etc/grub.d/40_custom`

```
set superusers="<username>"
password_pbkdf2 <username> <encrypted-password>
```

Run the following command to update the `grub2` configuration:

```
# grub2-mkconfig -o /boot/grub2/grub.cfg
```

#### References

1. https://documentation.suse.com/sles/15-SP1/html/SLES-all/cha-grub2.html

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-1-5-2"></a>

### 1.5.2 Ensure permissions on bootloader config are configured (Automated)

*PDF pages 88-89*

> **Derived for automation** (not CIS text): /boot/grub2/grub.cfg owner=root group=root; /boot/grub2/grub.cfg mode=og-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The grub configuration file contains information on boot settings and passwords for unlocking boot options. The grub2 configuration is usually `grub.cfg` stored in `/boot/grub2/`.

**Note:**

- This recommendation is designed around the grub2 bootloader.

- 

**- IF -** LILO or another bootloader is in use in your environment: `o` Enact equivalent settings `o` Replace `/boot/grub2/grub.cfg` and `/boot/grub2/user.cfg` with the appropriate boot configuration files for your environment

#### Rationale

Setting the permissions to read and write for root only prevents non-root users from seeing the boot parameters or changing them. Non-root users who read the boot parameters may be able to identify weaknesses in security upon boot and be able to exploit them.

#### Audit

Run the following command and verify `Uid` and `Gid` are `0/root` and `Access` does not grant permissions to `group` or `other` :

```
# stat /boot/grub2/grub.cfg

Access: (0600/-rw-------)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following commands to set ownership and permissions on your grub configuration:

```
# chown root:root /boot/grub2/grub.cfg

# chmod og-rwx /boot/grub2/grub.cfg
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-1-5-3"></a>

### 1.5.3 Ensure authentication required for single user mode (Automated)

*PDF pages 90-91*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Single user mode (rescue mode) is used for recovery when the system detects an issue during boot or by manual selection from the bootloader.

#### Rationale

Requiring authentication in single user mode (rescue mode) prevents an unauthorized user from rebooting the system into single user to gain root privileges without credentials.

#### Audit

Run the following commands and verify that `/sbin/sulogin` or `/usr/sbin/sulogin` is used as shown:

```
# grep sulogin /usr/lib/systemd/system/rescue.service

ExecStart=-/bin/sh -c "/usr/sbin/sulogin; echo 'Starting default target'; /usr/bin/systemctl --job-mode=fail --no-block default"
# grep sulogin /usr/lib/systemd/system/emergency.service

ExecStart=-/bin/sh -c "/usr/sbin/sulogin; echo 'Starting default target'; /usr/bin/systemctl --job-mode=fail --no-block default"
```

#### Remediation

Edit `/usr/lib/systemd/system/rescue.service` and add/modify the following line:

```
ExecStart=-/bin/sh -c "/usr/sbin/sulogin; echo 'Starting default target'; /usr/bin/systemctl --job-mode=fail --no-block default"
```

Edit `/usr/lib/systemd/system/emergency.service` and add/modify the following line:

```
ExecStart=-/bin/sh -c "/usr/sbin/sulogin; echo 'Starting default target'; /usr/bin/systemctl --job-mode=fail --no-block default"
```

After modifying the systemd service files run the following command to reload the systemd manager configuration to apply the changes:

```
# systemctl daemon-reload
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

## 1.6 Additional Process Hardening

<a id="rec-1-6-1"></a>

### 1.6.1 Ensure core dumps are restricted (Automated)

*PDF pages 93-94*

> **Derived for automation** (not CIS text): systemctl is-enabled: coredump.service; sysctl fs.suid_dumpable=0

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

A core dump is the memory of an executable program. It is generally used to determine why a program aborted. It can also be used to glean confidential information from a core file. The system provides the ability to set a soft limit for core dumps, but this can be overridden by the user.

#### Rationale

Setting a hard limit on core dumps prevents users from overriding the soft variable. If core dumps are required, consider setting limits for user groups (see `limits.conf(5)` ). In addition, setting the `fs.suid_dumpable` variable to 0 will prevent setuid programs from dumping core.

#### Audit

Run the following commands and verify output matches:

```
# grep -E "^\s*\*\s+hard\s+core" /etc/security/limits.conf /etc/security/limits.d/* 2> /dev/null

* hard core 0
# sysctl fs.suid_dumpable

fs.suid_dumpable = 0
# grep "fs\.suid_dumpable" /etc/sysctl.conf /etc/sysctl.d/* 2> /dev/null

fs.suid_dumpable = 0
```

Run the following command to check if systemd-coredump is installed:

```
# systemctl is-enabled coredump.service
```

if `enabled` or `disabled` is returned systemd-coredump is installed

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

**- IF -** systemd-coredump is installed: edit `/etc/systemd/coredump.conf` and add/modify the following lines:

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
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-1-6-2"></a>

### 1.6.2 Ensure XD/NX support is enabled (Automated)

*PDF pages 95-96*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Recent processors in the x86 family support the ability to prevent code execution on a per memory page basis. Generically and on AMD processors, this ability is called No Execute (NX), while on Intel processors it is called Execute Disable (XD). This ability can help prevent exploitation of buffer overflow vulnerabilities and should be activated whenever possible. Extra steps must be taken to ensure that this protection is enabled, particularly on 32-bit x86 systems. Other processors, such as Itanium and POWER, have included such support since inception and the standard kernel for those platforms supports the feature.

#### Rationale

Enabling any feature that can protect against buffer overflow attacks enhances the security of the system.

**Note:** Ensure your system supports the XD or NX bit and has PAE support before implementing this recommendation as this may prevent it from booting if these are not supported by your hardware.

#### Audit

Run the following command and verify your kernel has identified and activated NX/XD protection.

```
# journalctl | grep 'protection: active'

kernel: NX (Execute Disable) protection: active
```

**- OR -** On systems without journalctl:

```
# [[ -n $(grep noexec[0-9]*=off /proc/cmdline) || -z $(grep -E -i ' (pae|nx) ' /proc/cpuinfo) || -n $(grep '\sNX\s.*\sprotection:\s' /var/log/dmesg | grep -v active) ]] && echo "NX Protection is not active"
```

Nothing should be returned.

#### Remediation

On 32 bit systems install a kernel with PAE support, no installation is required on 64 bit systems: If necessary configure your bootloader to load the new kernel and reboot the system. You may need to enable NX or XD support in your bios.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 10.5 Enable Anti-Exploitation Features<br>Enable anti-exploitation features on enterprise assets and software, where possible, such as Microsoft® Data Execution Prevention (DEP), Windows® Defender Exploit Guard (WDEG), or Apple® System Integrity Protection (SIP) and Gatekeeper™. |  | ● | ● |
| v7 | 8.3 Enable Operating System Anti-Exploitation Features/ Deploy Anti-Exploit Technologies<br>Enable anti-exploitation features such as Data Execution Prevention (DEP) or Address Space Layout Randomization (ASLR) that are available in an operating system or deploy appropriate toolkits that can be configured to apply protection to a broader set of applications and executables. |  | ● | ● |

<a id="rec-1-6-3"></a>

### 1.6.3 Ensure address space layout randomization (ASLR) is enabled (Automated)

*PDF pages 97-98*

> **Derived for automation** (not CIS text): sysctl kernel.randomize_va_space=2

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Address space layout randomization (ASLR) is an exploit mitigation technique which randomly arranges the address space of key data areas of a process.

#### Rationale

Randomly placing virtual memory regions will make it difficult to write memory page exploits as the memory placement will be consistently shifting.

#### Audit

Run the following commands and verify output matches:

```
# sysctl kernel.randomize_va_space

kernel.randomize_va_space = 2
# grep -s -- "kernel\.randomize_va_space" /run/sysctl.d/*.conf /etc/sysctl.d/*.conf /usr/local/lib/sysctl.d/*.conf /usr/lib/sysctl.d/*.conf /lib/sysctl.d/*.conf /etc/sysctl.conf

kernel.randomize_va_space = 2
```

#### Remediation

Set the following parameter in `/etc/sysctl.conf` or a `/etc/sysctl.d/*` file: Example:

```
echo "
kernel.randomize_va_space = 2
" >> /etc/sysctl.d/50-kernel_sysctl.conf
```

Run the following command to set the active kernel parameter:

```
# sysctl -w kernel.randomize_va_space=2
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 10.5 Enable Anti-Exploitation Features<br>Enable anti-exploitation features on enterprise assets and software, where possible, such as Microsoft® Data Execution Prevention (DEP), Windows® Defender Exploit Guard (WDEG), or Apple® System Integrity Protection (SIP) and Gatekeeper™. |  | ● | ● |
| v7 | 8.3 Enable Operating System Anti-Exploitation Features/ Deploy Anti-Exploit Technologies<br>Enable anti-exploitation features such as Data Execution Prevention (DEP) or Address Space Layout Randomization (ASLR) that are available in an operating system or deploy appropriate toolkits that can be configured to apply protection to a broader set of applications and executables. |  | ● | ● |

<a id="rec-1-6-4"></a>

### 1.6.4 Ensure prelink is disabled (Automated)

*PDF pages 99-100*

> **Derived for automation** (not CIS text): packages query: prelink; packages remove: prelink

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`prelink` is a program that modifies ELF shared libraries and ELF dynamically linked binaries in such a way that the time needed for the dynamic linker to perform relocations at startup significantly decreases.

#### Rationale

The prelinking feature can interfere with the operation of AIDE, because it changes binaries. Prelinking can also increase the vulnerability of the system if a malicious user is able to compromise a common library such as libc.

#### Audit

Run the following command to verify that 1prelink` is not installed:

```
# rpm -q prelink

package prelink is not installed
```

#### Remediation

Run the following command to restore binaries to normal:

```
# prelink -ua
```

Run the following command to uninstall `prelink`:

```
# zypper remove prelink
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 14.9 Enforce Detail Logging for Access or Changes to Sensitive Data<br>Enforce detailed audit logging for access to sensitive data or changes to sensitive data (utilizing tools such as File Integrity Monitoring or Security Information and Event Monitoring). |  |  | ● |

## 1.7 Mandatory Access Control

Mandatory Access Control (MAC) provides an additional layer of access restrictions to processes on top of the base Discretionary Access Controls. By restricting how processes can access files and resources on a system the potential impact from vulnerabilities in the processes can be reduced.

**Impact:** Mandatory Access Control limits the capabilities of applications and daemons on a system, while this can prevent unauthorized access the configuration of MAC can be complex and difficult to implement correctly preventing legitimate access from occurring.

## 1.7.1 Configure AppArmor

AppArmor provides a Mandatory Access Control (MAC) system that greatly augments the default Discretionary Access Control (DAC) model. Under AppArmor MAC rules are applied by file paths instead of by security contexts as in other MAC systems. As such it does not require support in the filesystem and can be applied to network mounted filesystems for example. AppArmor security policies define what system resources applications can access and what privileges they can do so with. This automatically limits the damage that the software can do to files accessible by the calling user. The user does not need to take any action to gain this benefit. For an action to occur, both the traditional DAC permissions must be satisfied as well as the AppArmor MAC rules. The action will not be allowed if either one of these models does not permit the action. In this way, AppArmor rules can only make a system's permissions more restrictive and secure.

References:

1. AppArmor Documentation: https://gitlab.com/apparmor/apparmor/-/wikis/Documentation

2. SUSE AppArmor Documentation: https://documentation.suse.com/sles/15-SP1/html/SLES-all/cha-apparmor-start.html

<a id="rec-1-7-1-1"></a>

### 1.7.1.1 Ensure AppArmor is installed (Automated)

*PDF pages 103-104*

> **Derived for automation** (not CIS text): packages query: apparmor-docs apparmor-parser apparmor-profiles apparmor-utils libapparmor1; packages install: apparmor

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

AppArmor provides Mandatory Access Controls.

#### Rationale

Without a Mandatory Access Control system installed only the default Discretionary Access Control system will be available.

#### Audit

Run the following command to verify that the `AppArmor` packages are installed:

```
# rpm -q apparmor-docs apparmor-parser apparmor-profiles apparmor-utils libapparmor1

apparmor-docs-<version>
apparmor-parser-<version>
apparmor-profiles-<version>
apparmor-utils-<version>
libapparmor1-<version>
```

#### Remediation

Run the following command to install `AppArmor`:

```
# zypper install -t pattern apparmor
```

#### Default Value

AppArmor is installed on SLES 15 SP1 by default

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-1-7-1-2"></a>

### 1.7.1.2 Ensure AppArmor is enabled in the bootloader configuration (Automated)

*PDF pages 105-106*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Configure AppArmor to be enabled at boot time and verify that it has not been overwritten by the bootloader boot parameters.

**Note:** This recommendation is designed around the grub2 bootloader, if LILO or another bootloader is in use in your environment enact equivalent settings.

#### Rationale

AppArmor must be enabled at boot time in your bootloader configuration to ensure that the controls it provides are not overridden.

#### Audit

Run the following commands to verify that all `linux` lines have the `apparmor=1` and `security=apparmor` parameters set:

```
# grep "^\s*linux" /boot/grub2/grub.cfg | grep -v "apparmor=1"
```

Nothing should be returned

```
# grep "^\s*linux" /boot/grub2/grub.cfg | grep -v "security=apparmor"
```

Nothing should be returned

#### Remediation

Edit `/etc/default/grub` and add the apparmor=1 and security=apparmor parameters to the GRUB_CMDLINE_LINUX= line

```
GRUB_CMDLINE_LINUX="apparmor=1 security=apparmor"
```

Run the following command to update the `grub2` configuration:

```
# grub2-mkconfig -o /boot/grub2/grub.cfg
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-1-7-1-3"></a>

### 1.7.1.3 Ensure all AppArmor Profiles are in enforce or complain mode (Automated)

*PDF pages 107-108*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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

Run the following command and verify that no processes are unconfined:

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

Run one of the following commands to set all profiles to either `enforce` **- OR -** `complain` mode

Run the following command to set all profiles to `enforce` mode:

```
# aa-enforce /etc/apparmor.d/*
```

Run the following command to set all profiles to `complain` mode:

```
# aa-complain /etc/apparmor.d/*
```

Run the following command to list unconfined processes:

```
# aa-unconfined
```

Any unconfined processes may need to have a profile created or activated for them and then be restarted.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-1-7-1-4"></a>

### 1.7.1.4 Ensure all AppArmor Profiles are enforcing (Automated)

*PDF pages 109-110*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

AppArmor profiles define what resources applications are able to access.

#### Rationale

Security configuration requirements vary from site to site. Some sites may mandate a policy that is stricter than the default policy, which is perfectly acceptable. This item is intended to ensure that any policies that exist on the system are activated.

#### Audit

Run the following command and verify that profiles are loaded, no profiles are in complain mode, and no processes are unconfined:

```
# apparmor_status | grep profiles
```

Review output and ensure that profiles are loaded, and in enforce mode

```
37 profiles are loaded.
35 profiles are in enforce mode.
2 profiles are in complain mode.
4 processes have profiles defined.
```

Run the following command to verify no processes are unconfined:

```
# apparmor_status | grep processes
```

Review the output and ensure no processes are unconfined:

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

Run the following command to list unconfined processes:

```
# aa-unconfined
```

Any unconfined processes may need to have a profile created or activated for them and then be restarted.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

## 1.8 Warning Banners

Presenting a warning message prior to the normal user login may assist in the prosecution of trespassers on the computer system. Changing some of these login banners also has the side effect of hiding OS version information and other detailed system information from attackers attempting to target specific exploits at a system.

Guidelines published by the US Department of Defense require that warning messages include at least the name of the organization that owns the system, the fact that the system is subject to monitoring and that such monitoring is in compliance with local statutes, and that use of the system implies consent to such monitoring. It is important that the organization's legal counsel review the content of all messages before any system modifications are made, as these warning messages are inherently site-specific. More information (including citations of relevant case law) can be found at http://www.justice.gov/criminal/cybercrime/

**Note:** The text provided in the remediation actions for these items is intended as an example only. Please edit to include the specific text for your organization as approved by your legal department.

## 1.8.1 Command Line Warning Banners

The `/etc/motd`, `/etc/issue`, and `/etc/issue.net` files govern warning banners for standard command line logins for both local and remote users.

<a id="rec-1-8-1-1"></a>

### 1.8.1.1 Ensure message of the day is configured properly (Automated)

*PDF pages 113-114*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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
# grep -E -i "(\\\v|\\\r|\\\m|\\\s|$(grep '^ID=' /etc/os-release | cut -d= -f2 | sed -e 's/"//g'))" /etc/motd
```

#### Remediation

Edit the `/etc/motd` file with the appropriate contents according to your site policy, remove any instances of `\m` , `\r` , `\s` , `\v` or references to the `OS platform`

**- OR/IF -** the `motd` is not used, this file can be removed. Run the following command to remove the `motd` file:

```
# rm /etc/motd
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-1-8-1-2"></a>

### 1.8.1.2 Ensure local login warning banner is configured properly (Automated)

*PDF pages 115-116*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-1-8-1-3"></a>

### 1.8.1.3 Ensure remote login warning banner is configured properly (Automated)

*PDF pages 117-118*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-1-8-1-4"></a>

### 1.8.1.4 Ensure permissions on /etc/motd are configured (Automated)

*PDF pages 119-120*

> **Derived for automation** (not CIS text): /etc/motd owner=root group=root; /etc/motd mode=u-x,go-wx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The contents of the `/etc/motd` file are displayed to users after login and function as a message of the day for authenticated users.

#### Rationale

If the `/etc/motd` file does not have the correct ownership it could be modified by unauthorized users with incorrect or misleading information.

#### Audit

Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` is `644`:

```
# stat /etc/motd

Access: (0644/-rw-r--r--)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following commands to set permissions on `/etc/motd` :

```
# chown root:root /etc/motd

# chmod u-x,go-wx /etc/motd
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-1-8-1-5"></a>

### 1.8.1.5 Ensure permissions on /etc/issue are configured (Automated)

*PDF pages 121-122*

> **Derived for automation** (not CIS text): /etc/issue owner=root group=root; /etc/issue mode=u-x,go-wx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The contents of the `/etc/issue` file are displayed to users prior to login for local terminals.

#### Rationale

If the `/etc/issue` file does not have the correct ownership it could be modified by unauthorized users with incorrect or misleading information.

#### Audit

Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` is `644`:

```
# stat /etc/issue

Access: (0644/-rw-r--r--)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following commands to set permissions on `/etc/issue`:

```
# chown root:root /etc/issue

# chmod u-x,go-wx /etc/issue
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-1-8-1-6"></a>

### 1.8.1.6 Ensure permissions on /etc/issue.net are configured (Automated)

*PDF pages 123-124*

> **Derived for automation** (not CIS text): /etc/issue.net owner=root group=root; /etc/issue.net mode=u-x,go-wx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The contents of the `/etc/issue.net` file are displayed to users prior to login for remote connections from configured services.

#### Rationale

If the `/etc/issue.net` file does not have the correct ownership it could be modified by unauthorized users with incorrect or misleading information.

#### Audit

Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` is `644`:

```
# stat /etc/issue.net

Access: (0644/-rw-r--r--)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following commands to set permissions on `/etc/issue.net`:

```
# chown root:root /etc/issue.net

# chmod u-x,go-wx /etc/issue.net
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-1-9"></a>

### 1.9 Ensure updates, patches, and additional security software are installed (Manual)

*PDF pages 125-126*

> **Derived for automation** (not CIS text): packages update: zypper

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Periodically patches are released for included software either due to security flaws or to include additional functionality.

**Note:** Site policy may mandate a testing period before install onto production systems for available updates.

#### Rationale

Newer patches may contain security enhancements that would not be available through the latest full update. As a result, it is recommended that the latest software patches be used to take advantage of the latest functionality. As with any software installation, organizations need to determine if a given update meets their requirements and verify the compatibility and supportability of any additional software against the update revision that is selected.

#### Audit

Run the following command and verify there are no updates or patches to install:

```
# zypper list-updates
```

#### Remediation

Use your package manager to update all packages on the system according to site policy. The following command will install all available updates:

```
# zypper update
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 7.3 Perform Automated Operating System Patch Management<br>Perform operating system updates on enterprise assets through automated patch management on a monthly, or more frequent, basis. | ● | ● | ● |
| v8 | 7.4 Perform Automated Application Patch Management<br>Perform application updates on enterprise assets through automated patch management on a monthly, or more frequent, basis. | ● | ● | ● |
| v7 | 3.4 Deploy Automated Operating System Patch Management Tools<br>Deploy automated software update tools in order to ensure that the operating systems are running the most recent security updates provided by the software vendor. | ● | ● | ● |
| v7 | 3.5 Deploy Automated Software Patch Management Tools<br>Deploy automated software update tools in order to ensure that third-party software on all systems is running the most recent security updates provided by the software vendor. | ● | ● | ● |

<a id="rec-1-10"></a>

### 1.10 Ensure GDM is removed or login is configured (Automated)

*PDF pages 127-129*

> **Derived for automation** (not CIS text): packages query: gdm; packages remove: gdm

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The GNOME Display Manager (GDM) handles graphical login for GNOME based systems.

Configuration of the GNOME desktop is managed with dconf. It is a hierarchically structured database or registry that allows users to modify their personal settings, and system administrators to set default or mandatory values for all users.

Global dconf configuration parameters can be set in the `/etc/dconf/db/` directory. This includes the configuration for GDM or locking certain configuration options for users.

#### Rationale

If a graphical login is not required, it should be removed to reduce the attack surface of the system.

If a graphical login is required, last logged in user display should be disabled, and a warning banner should be configured.

Displaying the last logged in user eliminates half of the Userid/Password equation that an unauthorized person would need to log on.

Warning messages inform users who are attempting to login to the system of their legal status regarding the system and must include the name of the organization that owns the system and any monitoring policies that are in place.

**Note:**

- This recommendation is based on the `gdm` profile. If a different profile name is used on the system, update the `gdm` and `gdm.d` to `<profilee_name>` and `<profile_name>.d`

- Additional options and sections may appear in the `/etc/dconf/db/gdm.d/01-``banner-message` and/or `/etc/dconf/db/gdm.d/00-login-screen` file.

- 

**- IF -** a different GUI login service is in use and required on the system, consult your documentation to disable displaying the last logged on user and apply an equivalent banner.

#### Audit

Run the following command to verify the `GDM` is not installed on the system:

```
# rpm -q gdm

package gdm is not installed
```

**- OR/IF -** `GDM` is required: Verify that `/etc/dconf/profile/gdm` exists and includes the following:

```
user-db:user
system-db:gdm
file-db:/usr/share/gdm/greeter-dconf-defaults
```

Verify that a file exists in `/etc/dconf/db/gdm.d/` and includes the following: (This is typically `/etc/dconf/db/gdm.d/01-banner-message`)

```
[org/gnome/login-screen]
banner-message-enable=true
banner-message-text='<banner message>'
```

Verify that a file exists in `/etc/dconf/db/gdm.d/` and includes the following: (This is typically `/etc/dconf/db/gdm.d/00-login-screen`)

```
[org/gnome/login-screen]
disable-user-list=true
```

#### Remediation

Run the following command to remove `GDM`

```
# zypper remove gdm
```

**- OR/IF -** `GDM` is required: Edit or create the `gdm` profile which contains the following lines: (This is typically `/etc/dconf/profile/gdm`)

```
user-db:user
system-db:gdm
file-db:/usr/share/gdm/greeter-dconf-defaults
```

Run the following Run to display a login banner: **Note:** the directory `/etc/dconf/db/gdm.d/` may need to be created

Edit or create a gdm keyfile for machine-wide settings: _(This is typically `/etc/dconf/db/gdm.d/01-banner-message`)

```
[org/gnome/login-screen]
banner-message-enable=true
banner-message-text='<banner message>'
```

Example Banner Text: 'Authorized uses only. All activity may be monitored and reported.' Run the following to disable the user list: Edit or create a gdm keyfile for machine-wide settings in the directory `/etc/dconf/db/gdm.d/` and add the following: (This is typically `/etc/dconf/db/gdm.d/00-login-screen`)

```
[org/gnome/login-screen]
# Do not show the user list
disable-user-list=true
```

Run the following command to update the system databases:

```
# dconf update
```

#### References

1. https://documentation.suse.com/sles/15-SP1/html/SLES-all/cha-gui-desktop.html

2. https://help.gnome.org/admin/system-admin-guide/stable

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |
