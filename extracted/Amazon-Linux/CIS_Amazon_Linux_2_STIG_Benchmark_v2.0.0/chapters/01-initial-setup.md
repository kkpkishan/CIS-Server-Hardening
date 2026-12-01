# CIS Amazon Linux 2 STIG Benchmark v2.0.0

[Back to index](../README.md)

## 1 Initial Setup

Items in this section are advised for all systems, but may be difficult or require extensive preparation after the initial setup of the system.

## 1.1 Filesystem Configuration

Directories that are used for system-wide functions can be further protected by placing them on separate partitions. This provides protection for resource exhaustion and enables the use of mounting options that are applicable to the directory's intended use. Users' data can be stored on separate partitions and have stricter mount options. A user partition is a filesystem that has been established for use by the users and does not contain software for system operations.

The recommendations in this section are easier to perform during initial system installation. If the system is already installed, it is recommended that a full backup be performed before repartitioning the system.

Note: If you are repartitioning a system that has already been installed, make sure the data has been copied over to the new partition, unmount it and then remove the data from the directory that was in the old partition. Otherwise it will still consume space in the old partition that will be masked when the new filesystem is mounted. For example, if a system is in single-user mode with no filesystems mounted and the administrator adds a lot of data to the `/tmp` directory, this data will still consume space in `/` once the `/tmp` filesystem is mounted unless it is removed first.

## 1.1.1 Disable unused filesystems

A number of uncommon filesystem types are supported under Linux. Removing support for unneeded filesystem types reduces the local attack surface of the system. If a filesystem type is not needed it should be disabled. Native Linux file systems are designed to ensure that built-in security controls function as expected. Non-native filesystems can lead to unexpected consequences to both the security and functionality of the system and should be used with caution. Many filesystems are created for niche use cases and are not maintained and supported as the operating systems are updated and patched. Users of non-native filesystems should ensure that there is attention and ongoing support for them, especially in light of frequent operating system changes.

Standard network connectivity and Internet access to cloud storage may make the use of non-standard filesystem formats to directly attach heterogeneous devices much less attractive.

Note: This should not be considered a comprehensive list of filesystems. You may wish to consider additions to those listed here for your environment.

<a id="rec-1-1-1-1"></a>

### 1.1.1.1 Ensure mounting of cramfs filesystems is disabled (Automated)

*PDF pages 27-28*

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
# modprobe -n -v cramfs | grep -E '(cramfs|install)'

install /bin/true
# lsmod | grep cramfs

<No output>
```

#### Remediation

Edit or create a file in the `/etc/modprobe.d/` directory ending in .conf Example: `vim /etc/modprobe.d/cramfs.conf` and add the following line:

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
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-1-1-1-2"></a>

### 1.1.1.2 Ensure mounting of squashfs filesystems is disabled (Automated)

*PDF pages 29-30*

> **Derived for automation** (not CIS text): kernel modules: squashfs

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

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
# rmmod squashfs
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-1-1-1-3"></a>

### 1.1.1.3 Ensure mounting of udf filesystems is disabled (Automated)

*PDF pages 31-32*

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
# rmmod udf
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-1-1-2"></a>

### 1.1.2 Ensure /tmp is configured (Automated)

*PDF pages 33-36*

> **Derived for automation** (not CIS text): systemctl unmask --now: tmp.mount; STIG RHEL-07-021340

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

#### Description

The `/tmp` directory is a world-writable directory used for temporary storage by all users and some applications.

#### Rationale

Making /tmp its own file system allows an administrator to set the noexec option on the mount, making /tmp useless for an attacker to install executable code. It would also prevent an attacker from establishing a hardlink to a system setuid program and wait for it to be updated. Once the program was updated, the hardlink would be broken and the attacker would have his own copy of the program. If the program happened to have a security vulnerability, the attacker could continue to exploit the known flaw.

This can be accomplished by either mounting tmpfs to /tmp, or creating a separate partition for /tmp.

#### Impact

Since the `/tmp` directory is intended to be world-writable, there is a risk of resource exhaustion if it is not bound to a separate partition.

Running out of /tmp space is a problem regardless of what kind of filesystem lies under it, but in a default installation a disk-based `/tmp` will essentially have the whole disk available, as it only creates a single `/` partition. On the other hand, a RAM-based `/tmp` as with `tmpfs` will almost certainly be much smaller, which can lead to applications filling up the filesystem much more easily.

#### Audit

Run the following command and verify output shows `/tmp` to tmpfs or a system partition:

```
# findmnt -n /tmp

/tmp   tmpfs  tmpfs  rw,nosuid,nodev,noexec
```

**If** `/etc/fstab` is used: run the following command and verify that tmpfs has been mounted to `tmpfs`, or a system partition has been created for `/tmp`

```
# grep -E '\s/tmp\s' /etc/fstab | grep -E -v '^\s*#'

tmpfs   /tmp    tmpfs   defaults,noexec,nosuid,nodev 0   0
```

**OR** If systemd `tmp.mount` file is used: run the following command and verify that `tmp.mount` is enabled:

```
# systemctl show "tmp.mount" | grep -i unitfilestate

UnitFileState=enabled
```

#### Remediation

Create or update an entry for `/tmp` in either `/etc/fstab` **OR** in a systemd `tmp.mount` file: **If** `/etc/fstab` is used: configure `/etc/fstab` as appropriate. _ Example:_

```
tmpfs
        /tmp
               tmpfs     defaults,rw,nosuid,nodev,noexec,relatime  0 0
```

Run the following command to remount `/tmp`

```
# mount -o remount,noexec,nodev,nosuid /tmp
```

**OR** if systemd `tmp.mount` file is used: run the following command to create the file `/etc/systemd/system/tmp.mount` if it doesn't exist:

```
# [ ! -f /etc/systemd/system/tmp.mount ] && cp -v /usr/lib/systemd/system/tmp.mount /etc/systemd/system/
```

Edit the file `/etc/systemd/system/tmp.mount`:

```
[Mount]
What=tmpfs
Where=/tmp
Type=tmpfs
Options=mode=1777,strictatime,noexec,nodev,nosuid
```

Run the following command to reload the systemd daemon:

```
# systemctl daemon-reload
```

Run the following command to unmask and start `tmp.mount`:

```
# systemctl --now unmask tmp.mount
```

#### References

1. AJ Lewis, "LVM HOWTO", http://tldp.org/HOWTO/LVM-HOWTO/

2. https://www.freedesktop.org/wiki/Software/systemd/APIFileSystems/

3. CCI: CCI-000366: The organization implements the security configuration settings.

4. NIST SP 800-53 :: CM-6 b

5. NIST SP 800-53A :: CM-6.1 (iv)

6. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

 If an entry for /tmp exists in /etc/fstab it will take precedence over entries in the tmp.mount file._  `tmpfs` can be resized using the size={size} parameter in `/etc/fstab` or on the Options line in the tmp.mount file. If we don't specify the size, it will be half the RAM._

Resize `tmpfs` examples:

`/etc/fstab` example:

```
  tmpfs   /tmp         tmpfs   rw,noexec,nodev,nosuid,size=2G          0  0
```

`tmp.mount` example:

```
[Mount]
What=tmpfs
Where=/tmp
Type=tmpfs
Options=mode=1777,strictatime,size=2G,noexec,nodev,nosuid


Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204496
Rule ID: SV-204496r603261_rule
STIG ID: RHEL-07-021340
Severity: CAT III
```

<a id="rec-1-1-3"></a>

### 1.1.3 Ensure noexec option set on /tmp partition (Automated)

*PDF pages 37-38*

> **Derived for automation** (not CIS text): systemctl restart: tmp.mount; mount /tmp: noexec

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `noexec` mount option specifies that the filesystem cannot contain executable binaries.

#### Rationale

Since the `/tmp` filesystem is only intended for temporary file storage, set this option to ensure that users cannot run executable binaries from `/tmp`.

#### Audit

Run the following command to verify the `noexec` option is set:

```
# findmnt -n /tmp | grep -Ev '\bnodev\b'

Nothing should be returned
```

#### Remediation

Edit the `/etc/fstab` file **OR** the `/etc/systemd/system/local-``fs.target.wants/tmp.mount` file: IF `/etc/fstab` is used to mount `/tmp` Edit the `/etc/fstab` file and add `noexec` to the fourth field (mounting options) for the `/tmp` partition. See the `fstab(5)` manual page for more information. Run the following command to remount `/tmp`:

```
# mount -o remount,noexec /tmp
```

OR if systemd is used to mount `/tmp`:_ Edit `/etc/systemd/system/local-fs.target.wants/tmp.mount` to add `noexec` to the `/tmp` mount options:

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
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |

<a id="rec-1-1-4"></a>

### 1.1.4 Ensure nodev option set on /tmp partition (Automated)

*PDF pages 39-40*

> **Derived for automation** (not CIS text): systemctl restart: tmp.mount; mount /tmp: nodev

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `nodev` mount option specifies that the filesystem cannot contain special devices.

#### Rationale

Since the `/tmp` filesystem is not intended to support devices, set this option to ensure that users cannot attempt to create block or character special devices in `/tmp` .

#### Audit

Run the following command and verify the `nodev` option is set:

```
# findmnt -n /tmp -n | grep -Ev '\bnodev\b'

Nothing should be returned
```

#### Remediation

Edit the `/etc/fstab` file **OR** the `/etc/systemd/system/local-``fs.target.wants/tmp.mount` file: IF `/etc/fstab` is used to mount `/tmp` Edit the `/etc/fstab` file and add `nodev` to the fourth field (mounting options) for the `/tmp` partition. See the `fstab(5)` manual page for more information. Run the following command to remount `/tmp`:

```
# mount -o remount,nodev /tmp
```

OR if systemd is used to mount `/tmp`: Edit `/etc/systemd/system/local-fs.target.wants/tmp.mount` to add `nodev` to the `/tmp` mount options:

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
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-1-1-5"></a>

### 1.1.5 Ensure nosuid option set on /tmp partition (Automated)

*PDF pages 41-43*

> **Derived for automation** (not CIS text): systemctl restart: tmp.mount; mount /tmp: nosuid

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `nosuid` mount option specifies that the filesystem cannot contain `setuid` files.

#### Rationale

Since the `/tmp` filesystem is only intended for temporary file storage, set this option to ensure that users cannot create `setuid` files in `/tmp`.

#### Audit

Run the following command and verify the nodev option is set:

```
# findmnt -n /tmp -n | grep -Ev '\bnosuid\b'

Nothing should be returned
```

#### Remediation

IF `/etc/fstab` is used to mount `/tmp` Edit the `/etc/fstab` file and add `nosuid` to the fourth field (mounting options) for the `/tmp` partition. See the `fstab(5)` manual page for more information. Run the following command to remount `/tmp` :

```
# mount -o remount,nosuid /tmp
```

OR if systemd is used to mount `/tmp`: Edit `/etc/systemd/system/local-fs.target.wants/tmp.mount` to add `nosuid` to the `/tmp` mount options:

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
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |
| v7 | 13 Data Protection<br>Data Protection |  |  |  |

<a id="rec-1-1-6"></a>

### 1.1.6 Ensure /dev/shm is configured (Automated)

*PDF pages 44-45*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

`/dev/shm` is a traditional shared memory concept. One program will create a memory portion, which other processes (if permitted) can access. Mounting `tmpfs` at `/dev/shm` is handled automatically by systemd.

#### Rationale

Any user can upload and execute files inside the `/dev/shm` similar to the `/tmp` partition. Configuring `/dev/shm` allows an administrator to set the `noexec` option on the mount, making `/dev/shm` useless for an attacker to install executable code. It would also prevent an attacker from establishing a hardlink to a system setuid program and wait for it to be updated. Once the program was updated, the hardlink would be broken and the attacker would have his own copy of the program. If the program happened to have a security vulnerability, the attacker could continue to exploit the known flaw.

#### Audit

Run the following command and verify output shows `/dev/shm` is mounted:

```
# findmnt -n /dev/shm

tmpfs on /dev/shm type tmpfs (rw,nosuid,nodev,noexec,relatime,seclabel)
```

Run the following command and verify an entry for `/dev/shm` exists in `/etc/fstab`:

```
# grep -E '\s/dev/shm\s' /etc/fstab

tmpfs      /dev/shm    tmpfs   defaults,noexec,nodev,nosuid   0 0
```

#### Remediation

Edit `/etc/fstab` and add or edit the following line:

```
tmpfs      /dev/shm    tmpfs   defaults,noexec,nodev,nosuid,seclabel   0 0
```

Run the following command to remount `/dev/shm`:

```
# mount -o remount,noexec,nodev,nosuid /dev/shm
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |
| v7 | 13 Data Protection<br>Data Protection |  |  |  |

#### Additional Information

 An entry for `/dev/shm` in `/etc/fstab` will take precedence.  `tmpfs` can be resized using the size={size} parameter in `/etc/fstab`. If we don't specify the size, it will be half the RAM.

Resize `tmpfs` example:

```
  tmpfs   /dev/shm    tmpfs   defaults,noexec,nodev,nosuid,size=2G  0   0
```

<a id="rec-1-1-7"></a>

### 1.1.7 Ensure noexec option set on /dev/shm partition (Automated)

*PDF pages 46-47*

> **Derived for automation** (not CIS text): mount /dev/shm: noexec; STIG RHEL-07-021024

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

#### Description

The `noexec` mount option specifies that the filesystem cannot contain executable binaries.

#### Rationale

Setting this option on a file system prevents users from executing programs from shared memory. This deters users from introducing potentially malicious software on the system.

#### Audit

Run the following command to verify that the `noexec` option is set:

```
# findmnt -n /dev/shm | grep -Ev '\bnoexec\b'

Nothing should be returned
```

#### Remediation

Edit the `/etc/fstab` file and add `noexec` to the fourth field (mounting options) for the `/dev/shm` partition. See the `fstab(5)` manual page for more information. Run the following command to remount `/dev/shm`:

```
# mount -o remount,noexec,nodev,nosuid /dev/shm
```

#### References

1. CCI: CCI-001764: The information system prevents program execution in accordance with organization-defined policies regarding software program usage and restrictions, and/or rules authorizing the terms and conditions of software program usage.

2. NIST SP 800-53 Revision 4 :: CM-7 (2)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |

#### Additional Information

`/dev/shm` is mounted automatically by systemd. `/dev/shm` needs to be added to `/etc/fstab` to add mount options even though it is already being mounted on boot.

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204486
Rule ID: SV-204486r603261_rule
STIG ID: RHEL-07-021024
Severity: CAT III
```

<a id="rec-1-1-8"></a>

### 1.1.8 Ensure nodev option set on /dev/shm partition (Automated)

*PDF pages 48-49*

> **Derived for automation** (not CIS text): mount /dev/shm: nodev; STIG RHEL-07-021024

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

#### Description

The `nodev` mount option specifies that the filesystem cannot contain special devices.

#### Rationale

Since the `/dev/shm` filesystem is not intended to support devices, set this option to ensure that users cannot attempt to create special devices in `/dev/shm` partitions.

#### Audit

Run the following command to verify that the `nodev` option is set:

```
# findmnt -n /dev/shm | grep -Ev '\bnodev\b'

Nothing should be returned
```

#### Remediation

Edit the `/etc/fstab` file and add `nodev` to the fourth field (mounting options) for the `/dev/shm` partition. See the `fstab(5)` manual page for more information. Run the following command to remount `/dev/shm`:

```
# mount -o remount,noexec,nodev,nosuid /dev/shm
```

#### References

1. CCI: CCI-001764: The information system prevents program execution in accordance with organization-defined policies regarding software program usage and restrictions, and/or rules authorizing the terms and conditions of software program usage.

2. NIST SP 800-53 Revision 4 :: CM-7 (2)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

`/dev/shm` is mounted automatically by systemd. `/dev/shm` needs to be added to `/etc/fstab` to add mount options even though it is already being mounted on boot.

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204486
Rule ID: SV-204486r603261_rule
STIG ID: RHEL-07-021024
Severity: CAT III
```

<a id="rec-1-1-9"></a>

### 1.1.9 Ensure nosuid option set on /dev/shm partition (Automated)

*PDF pages 50-51*

> **Derived for automation** (not CIS text): mount /dev/shm: nosuid; STIG RHEL-07-021024

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

#### Description

The `nosuid` mount option specifies that the filesystem cannot contain `setuid` files.

#### Rationale

Setting this option on a file system prevents users from introducing privileged programs onto the system and allowing non-root users to execute them.

#### Audit

Run the following command to verify that the `nosuid` option is set:

```
# findmnt -n /dev/shm | grep -Ev '\bnosuid\b'

Nothing should be returned
```

#### Remediation

Edit the `/etc/fstab` file and add `nosuid` to the fourth field (mounting options) for the `/dev/shm` partition. See the `fstab(5)` manual page for more information. Run the following command to remount `/dev/shm`:

```
# mount -o remount,noexec,nodev,nosuid /dev/shm
```

#### References

1. CCI: CCI-001764: The information system prevents program execution in accordance with organization-defined policies regarding software program usage and restrictions, and/or rules authorizing the terms and conditions of software program usage.

2. NIST SP 800-53 Revision 4 :: CM-7 (2)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

`/dev/shm` is mounted automatically by systemd. `/dev/shm` needs to be added to `/etc/fstab` to add mount options even though it is already being mounted on boot.

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204486
Rule ID: SV-204486r603261_rule
STIG ID: RHEL-07-021024
Severity: CAT III
```

<a id="rec-1-1-10"></a>

### 1.1.10 Ensure separate partition exists for /var (Automated)

*PDF pages 52-53*

> **Derived for automation** (not CIS text): mount /var: separate partition; STIG RHEL-07-021320

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

  STIG

#### Description

The `/var` directory is used by daemons and other system services to temporarily store dynamic data. Some directories created by these processes may be world-writable.

#### Rationale

Since the `/var` directory may contain world-writable files and directories, there is a risk of resource exhaustion if it is not bound to a separate partition.

#### Impact

Resizing filesystems is a common activity in cloud-hosted servers. Separate filesystem partitions may prevent successful resizing, or may require the installation of additional tools solely for the purpose of resizing operations. The use of these additional tools may introduce their own security considerations.

#### Audit

Run the following command and verify output shows `/var` is mounted:

```
# findmnt /var

TARGET SOURCE    FSTYPE  OPTIONS
/var  <device>  <fstype> rw,relatime,attr2,inode64,noquota
```

#### Remediation

For new installations, during installation create a custom partition setup and specify a separate partition for `/var` For systems that were previously installed, create a new partition and configure `/etc/fstab` as appropriate.

#### References

1. AJ Lewis, "LVM HOWTO", http://tldp.org/HOWTO/LVM-HOWTO/

2. CCI: CCI-000366: The organization implements the security configuration settings.

3. NIST SP 800-53 :: CM-6 b

4. NIST SP 800-53A :: CM-6.1 (iv)

5. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

When modifying `/var` it is advisable to bring the system to emergency mode (so auditd is not running), rename the existing directory, mount the new file system, and migrate the data over before returning to multiuser mode.

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204494
Rule ID: SV-204494r603261_rule
STIG ID: RHEL-07-021320
Severity: CAT III
```

<a id="rec-1-1-11"></a>

### 1.1.11 Ensure separate partition exists for /var/tmp (Automated)

*PDF pages 54-55*

> **Derived for automation** (not CIS text): mount /var/tmp: separate partition

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

#### Description

The `/var/tmp` directory is a world-writable directory used for temporary storage by all users and some applications and is intended for temporary files that are preserved across reboots.

#### Rationale

Since the `/var/tmp` directory is intended to be world-writable, there is a risk of resource exhaustion if it is not bound to a separate partition. In addition, making `/var/tmp` its own file system allows an administrator to set the `noexec` option on the mount, making `/var/tmp` useless for an attacker to install executable code. It would also prevent an attacker from establishing a hardlink to a system `setuid` program and wait for it to be updated. Once the program was updated, the hardlink would be broken and the attacker would have his own copy of the program. If the program happened to have a security vulnerability, the attacker could continue to exploit the known flaw.

#### Impact

Resizing filesystems is a common activity in cloud-hosted servers. Separate filesystem partitions may prevent successful resizing, or may require the installation of additional tools solely for the purpose of resizing operations. The use of these additional tools may introduce their own security considerations.

#### Audit

Run the following command and verify output shows `/var/tmp` is mounted:

```
# findmnt /var/tmp

TARGET   SOURCE    FSTYPE   OPTIONS
/var/tmp <device>  <fstype> rw,relatime,attr2,inode64,noquota
```

#### Remediation

For new installations, during installation create a custom partition setup and specify a separate partition for `/var/tmp` . For systems that were previously installed, create a new partition and configure `/etc/fstab` as appropriate.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |
| v7 | 13 Data Protection<br>Data Protection |  |  |  |

#### Additional Information

 `tmpfs` should not be used for `/var/tmp/`  `tmpfs` is a temporary filesystem that resides in memory and/or swap partition(s)  Files in `tmpfs` are automatically cleared at each bootup

<a id="rec-1-1-12"></a>

### 1.1.12 Ensure /var/tmp partition includes the noexec option (Automated)

*PDF pages 56-57*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `noexec` mount option specifies that the filesystem cannot contain executable binaries.

#### Rationale

Since the `/var/tmp` filesystem is only intended for temporary file storage, set this option to ensure that users cannot run executable binaries from `/var/tmp`.

#### Audit

If a `/var/tmp` partition exists, run the following command to verify that the `noexec` option is set:

```
# findmnt -n /var/tmp | grep -Ev '\bnoexec\b'

Nothing should be returned
```

#### Remediation

For existing `/var/tmp` partitions, edit the `/etc/fstab` file and add `noexec` to the fourth field (mounting options) of the `/var/tmp` entry. See the `fstab(5)` manual page for more information. Run the following command to remount `/var/tmp` :

```
# mount -o remount,noexec /var/tmp
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |

<a id="rec-1-1-13"></a>

### 1.1.13 Ensure /var/tmp partition includes the nodev option (Automated)

*PDF pages 58-59*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `nodev` mount option specifies that the filesystem cannot contain special devices.

#### Rationale

Since the `/var/tmp` filesystem is not intended to support devices, set this option to ensure that users cannot attempt to create block or character special devices in `/var/tmp` .

#### Audit

If a `/var/tmp` partition exists, run the following command to verify that the `nodev` option is set:

```
# findmnt -n /var/tmp | grep -Ev '\bnodev\b'

Nothing should be returned
```

#### Remediation

For existing `/var/tmp` partitions, edit the `/etc/fstab` file and add `nodev` to the fourth field (mounting options) of the `/var/tmp` entry. See the `fstab(5)` manual page for more information. Run the following command to remount `/var/tmp`:

```
# mount -o remount,nodev /var/tmp
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |
| v7 | 13 Data Protection<br>Data Protection |  |  |  |

<a id="rec-1-1-14"></a>

### 1.1.14 Ensure /var/tmp partition includes the nosuid option (Automated)

*PDF pages 60-61*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `nosuid` mount option specifies that the filesystem cannot contain `setuid` files.

#### Rationale

Since the `/var/tmp` filesystem is only intended for temporary file storage, set this option to ensure that users cannot create `setuid` files in `/var/tmp` .

#### Audit

If a `/var/tmp` partition exists, run the following command to verify that that the `nosuid` option is set:

```
# findmnt -n /var/tmp | grep -Ev '\bnosuid\b'

Nothing should be returned
```

#### Remediation

For existing `/var/tmp` partitions, edit the `/etc/fstab` file and add `nosuid` to the fourth field (mounting options) of the `/var/tmp` entry. See the `fstab(5)` manual page for more information. Run the following command to remount `/var/tmp` :

```
# mount -o remount,nosuid /var/tmp
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |
| v7 | 13 Data Protection<br>Data Protection |  |  |  |

<a id="rec-1-1-15"></a>

### 1.1.15 Ensure separate partition exists for /var/log (Automated)

*PDF pages 62-63*

> **Derived for automation** (not CIS text): mount /var/log: separate partition

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

#### Description

The `/var/log` directory is used by system services to store log data.

#### Rationale

There are two important reasons to ensure that system logs are stored on a separate partition: protection against resource exhaustion (since logs can grow quite large) and protection of audit data.

#### Impact

Resizing filesystems is a common activity in cloud-hosted servers. Separate filesystem partitions may prevent successful resizing, or may require the installation of additional tools solely for the purpose of resizing operations. The use of these additional tools may introduce their own security considerations.

#### Audit

Run the following command and verify output shows `/var/log` is mounted:

```
# findmnt /var/log

TARGET   SOURCE   FSTYPE   OPTIONS
/var/log <device> <fstype> rw,relatime,attr2,inode64,noquota
```

#### Remediation

For new installations, during installation create a custom partition setup and specify a separate partition for `/var/log` . For systems that were previously installed, create a new partition and configure `/etc/fstab` as appropriate.

#### References

1. AJ Lewis, "LVM HOWTO", http://tldp.org/HOWTO/LVM-HOWTO/

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. |  | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

#### Additional Information

When modifying `/var/log` it is advisable to bring the system to emergency mode (so auditd is not running), rename the existing directory, mount the new file system, and migrate the data over before returning to multiuser mode.

<a id="rec-1-1-16"></a>

### 1.1.16 Ensure separate partition exists for /var/log/audit (Automated)

*PDF pages 64-65*

> **Derived for automation** (not CIS text): mount /var/log/audit: separate partition; STIG RHEL-07-021330

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

  STIG

#### Description

The auditing daemon, `auditd` , stores log data in the `/var/log/audit` directory.

#### Rationale

There are two important reasons to ensure that data gathered by `auditd` is stored on a separate partition: protection against resource exhaustion (since the `audit.log` file can grow quite large) and protection of audit data. The audit daemon calculates how much free space is left and performs actions based on the results. If other processes (such as `syslog` ) consume space in the same partition as `auditd` , it may not perform as desired.

#### Impact

Resizing filesystems is a common activity in cloud-hosted servers. Separate filesystem partitions may prevent successful resizing, or may require the installation of additional tools solely for the purpose of resizing operations. The use of these additional tools may introduce their own security considerations.

#### Audit

Run the following command and verify output shows `/var/log/audit` is mounted:

```
# findmnt /var/log/audit

TARGET         SOURCE   FSTYPE   OPTIONS
/var/log/audit <device> <fstype> rw,relatime,attr2,inode64,noquota
```

#### Remediation

For new installations, during installation create a custom partition setup and specify a separate partition for `/var/log/audit` . For systems that were previously installed, create a new partition and configure `/etc/fstab` as appropriate.

#### References

1. AJ Lewis, "LVM HOWTO", http://tldp.org/HOWTO/LVM-HOWTO/

2. CCI: CCI-000366: The organization implements the security configuration settings.

3. NIST SP 800-53 :: CM-6 b

4. NIST SP 800-53A :: CM-6.1 (iv)

5. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. |  | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

#### Additional Information

When modifying `/var/log/audit` it is advisable to bring the system to emergency mode (so auditd is not running), rename the existing directory, mount the new file system, and migrate the data over before returning to multiuser mode.

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204495
Rule ID: SV-204495r603261_rule
STIG ID: RHEL-07-021330
Severity: CAT III
```

<a id="rec-1-1-17"></a>

### 1.1.17 Ensure separate partition exists for /home (Automated)

*PDF pages 66-67*

> **Derived for automation** (not CIS text): mount /home: separate partition

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

#### Description

The `/home` directory is used to support disk storage needs of local users.

#### Rationale

If the system is intended to support local users, create a separate partition for the `/home` directory to protect against resource exhaustion and restrict the type of files that can be stored under `/home`.

#### Impact

Resizing filesystems is a common activity in cloud-hosted servers. Separate filesystem partitions may prevent successful resizing, or may require the installation of additional tools solely for the purpose of resizing operations. The use of these additional tools may introduce their own security considerations.

#### Audit

Run the following command and verify output shows `/home` is mounted:

```
# findmnt /home

TARGET SOURCE   FSTYPE   OPTIONS
/home  <device> <fstype> rw,relatime,attr2,inode64,noquota
```

#### Remediation

For new installations, during installation create a custom partition setup and specify a separate partition for `/home` . For systems that were previously installed, create a new partition and configure `/etc/fstab` as appropriate.

#### References

1. AJ Lewis, "LVM HOWTO", http://tldp.org/HOWTO/LVM-HOWTO/

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |
| v7 | 13 Data Protection<br>Data Protection |  |  |  |

<a id="rec-1-1-18"></a>

### 1.1.18 Ensure /home partition includes the nodev option (Automated)

*PDF pages 68-69*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `nodev` mount option specifies that the filesystem cannot contain special devices.

#### Rationale

Since the user partitions are not intended to support devices, set this option to ensure that users cannot attempt to create block or character special devices.

#### Audit

If a `/home` partition exists, run the following command to verify that that the `nodev` option is set:

```
# findmnt /home | grep -Ev '\bnodev\b'

Nothing should be returned
```

#### Remediation

For existing `/home` partitions, edit the `/etc/fstab` file and add `nodev` to the fourth field (mounting options) of the `/home` entry. See the `fstab(5)` manual page for more information. Run the following command to remount `/home`:

```
# mount -o remount,nodev /home
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |
| v7 | 13 Data Protection<br>Data Protection |  |  |  |

#### Additional Information

The actions in this recommendation refer to the `/home` partition, which is the default user partition. If you have created other user partitions, it is recommended that the Remediation and Audit steps be applied to these partitions as well.

<a id="rec-1-1-19"></a>

### 1.1.19 Ensure nosuid is set on users' home directories. (Automated)

*PDF pages 70-71*

> **Derived for automation** (not CIS text): STIG RHEL-07-021000

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that file systems containing user home directories are mounted to prevent files with the `setuid` and `setgid` bit set from being executed.

#### Rationale

The `nosuid` mount option causes the system to not execute `setuid` and `setgid` files with owner privileges. This option must be used for mounting any file system not containing approved `setuid` and `setguid` files. Executing files from untrusted file systems increases the opportunity for unprivileged users to attain unauthorized administrative access.

#### Audit

Verify file systems that contain user home directories are mounted with the `nosuid` option. Find the file system(s) that contain the user home directories with the following command: Note: If a separate file system has not been created for the user home directories `(user` `home directories are mounted under "/")`, this is not a finding as the `nosuid` option cannot be used on the `/` system.

```
# cut -d: -f 1,3,6 /etc/passwd | egrep ":[1-4][0-9]{3}"

smithj:1001:/home/smithj
thomasr:1002:/home/thomasr
```

Check the file systems that are mounted at boot time with the following command:

```
# more /etc/fstab

UUID=a411dc99-f2a1-4c87-9e05-184977be8539 /home ext4 rw,relatime,discard,data=ordered,nosuid 0 2
```

If a file system found in `/etc/fstab` refers to the user home directory file system and it does not have the `nosuid` option set, refer to the remediation procedure below.

#### Remediation

Configure the `/etc/fstab` to use the `nosuid` option on file systems that contain user home directories. Example: `vim /etc/fstab` Update any of the file systems listed without the `nosuid` option"

```
UUID=a411dc99-f2a1-4c87-9e05-184977be8539 /home ext4 rw,relatime,discard,data=ordered,nosuid 0 2
```

#### References

1. CCI: CCI-000366: The organization implements the security configuration settings.

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204480
Rule ID: SV-204480r603838_rule
STIG ID: RHEL-07-021000
Severity: CAT II
```

<a id="rec-1-1-20"></a>

### 1.1.20 Ensure removable media partitions include noexec option (Automated)

*PDF pages 72-73*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `noexec` mount option specifies that the filesystem cannot contain executable binaries.

#### Rationale

Setting this option on a file system prevents users from executing programs from the removable media. This deters users from being able to introduce potentially malicious software on the system.

#### Audit

Run the following script and verify that the `noexec` option is set on all removable media partitions.

```
#!/usr/bin/bash

for rmpo in $(lsblk -o RM,MOUNTPOINT | awk -F " " '/1/ {print $2}'); do
   findmnt -n "$rmpo" | grep -Ev "\bnoexec\b"
done
```

Nothing should be returned

#### Remediation

Edit the `/etc/fstab` file and add `noexec` to the fourth field (mounting options) of all removable media partitions. Look for entries that have mount points that contain words such as floppy or cdrom. See the `fstab(5)` manual page for more information.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |
| v7 | 13 Data Protection<br>Data Protection |  |  |  |

<a id="rec-1-1-21"></a>

### 1.1.21 Ensure nodev option set on removable media partitions (Automated)

*PDF pages 74-75*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `nodev` mount option specifies that the filesystem cannot contain special devices.

#### Rationale

Removable media containing character and block special devices could be used to circumvent security controls by allowing non-root users to access sensitive device files such as `/dev/kmem` or the raw disk partitions.

#### Audit

Run the following script and verify that the `nodev` option is set on all removable media partitions.

```
#!/usr/bin/bash

for rmpo in $(lsblk -o RM,MOUNTPOINT | awk -F " " '/1/ {print $2}'); do
   findmnt -n "$rmpo" | grep -Ev "\bnodev\b"
done
```

Nothing should be returned

#### Remediation

Edit the `/etc/fstab` file and add `nodev` to the fourth field (mounting options) of all removable media partitions. Look for entries that have mount points that contain words such as floppy or cdrom. See the `fstab(5)` manual page for more information.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |
| v7 | 13 Data Protection<br>Data Protection |  |  |  |

<a id="rec-1-1-22"></a>

### 1.1.22 Ensure nosuid option set on removable media partitions (Automated)

*PDF pages 76-77*

> **Derived for automation** (not CIS text): STIG RHEL-07-021010

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

#### Description

The `nosuid` mount option specifies that the filesystem cannot contain `setuid` files.

#### Rationale

Setting this option on a file system prevents users from introducing privileged programs onto the system and allowing non-root users to execute them.

#### Audit

Run the following command and verify that the `nosuid` option is set on all removable media partitions.

```
#!/usr/bin/bash

for rmpo in $(lsblk -o RM,MOUNTPOINT | awk -F " " '/1/ {print $2}'); do
   findmnt -n "$rmpo" | grep -Ev "\bnosuid\b"
done
```

Nothing should be returned

#### Remediation

Edit the `/etc/fstab` file and add `nosuid` to the fourth field (mounting options) of all removable media partitions. Look for entries that have mount points that contain words such as floppy or cdrom. See the `fstab(5)` manual page for more information.

#### References

1. CCI: CCI-000366: The organization implements the security configuration settings.

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204481
Rule ID: SV-204481r603261_rule
STIG ID: RHEL-07-021010
Severity: CAT II
```

<a id="rec-1-1-23"></a>

### 1.1.23 Ensure noexec option is configured for NFS. (Automated)

*PDF pages 78-79*

> **Derived for automation** (not CIS text): STIG RHEL-07-021021

#### Profile Applicability

  STIG

#### Description

The operating system must prevent binary files from being executed on file systems that are being imported via Network File System (NFS).

#### Rationale

The "noexec" mount option causes the system to not execute binary files. This option must be used for mounting any file system not containing approved binary files as they may be incompatible. Executing files from untrusted file systems increases the opportunity for unprivileged users to attain unauthorized administrative access.

#### Audit

Verify file systems that are being NFS imported are configured with the `noexec` option. Find the file system(s) that contain the directories being imported with the following command:

```
# more /etc/fstab | grep nfs

UUID=e06097bb-cfcd-437b-9e4d-a691f5662a7d /store nfs rw,noexec 0 0
```

If a file system found in `/etc/fstab` refers to NFS and it does not have the `noexec` option set, and use of NFS imported binaries is not documented with the Authorizing Official as an operational requirement, refer to the remediation procedure below. Verify the NFS is mounted with the `noexec`option:

```
# mount | grep nfs | grep noexec
```

If no results are returned and use of NFS imported binaries is not documented with the Authorizing Official as an operational requirement, refer to the remediation procedure below.

#### Remediation

Configure the `/etc/fstab` to use the `noexec` option on file systems that are being imported via NFS. Example: `vim /etc/fstab` Add, or update any NFS file systems found in the Audit to include the `noexec` option:

```
UUID=e06097bb-cfcd-437b-9e4d-a691f5662a7d /store nfs rw,nosuid,noexec 0 0
```

#### References

1. CCI: CCI-000366: The organization implements the security configuration settings.

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204483
Rule ID: SV-204483r603261_rule
STIG ID: RHEL-07-021021

Severity: CAT II
```

<a id="rec-1-1-24"></a>

### 1.1.24 Ensure nosuid option is set for NFS (Automated)

*PDF pages 80-81*

> **Derived for automation** (not CIS text): STIG RHEL-07-021020

#### Profile Applicability

  STIG

#### Description

The operating system must prevent files with the setuid and setgid bit set from being executed on file systems that are being imported via Network File System (NFS).

#### Rationale

The "nosuid" mount option causes the system to not execute "setuid" and "setgid" files with owner privileges. This option must be used for mounting any file system not containing approved "setuid" and "setguid" files. Executing files from untrusted file systems increases the opportunity for unprivileged users to attain unauthorized administrative access.

#### Audit

Verify file systems that are being NFS imported are configured with the `nosuid` option. Find the file system(s) that contain the directories being exported with the following command:

```
# more /etc/fstab | grep nfs

UUID=e06097bb-cfcd-437b-9e4d-a691f5662a7d /store nfs rw,nosuid 0 0
```

If a file system found in `/etc/fstab` refers to NFS and it does not have the `nosuid` option set, this is a finding. Verify the NFS is mounted with the `nosuid` option:

```
# mount | grep nfs | grep nosuid
```

If no results are returned, refer to the remediation procedure below.

```
UUID=e06097bb-cfcd-437b-9e4d-a691f5662a7d /store nfs rw,nosuid 0 0
```

#### Remediation

Configure the `/etc/fstab` to use the `nosuid` option on file systems that are being imported via NFS. Example: `vim /etc/fstab` Add, uncomment or update the NFS file systems identified in the

#### References

1. CCI: CCI-000366: The organization implements the security configuration settings.

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204482
Rule ID: SV-204482r603261_rule
STIG ID: RHEL-07-021020
Severity: CAT II
```

<a id="rec-1-1-25"></a>

### 1.1.25 Ensure sticky bit is set on all world-writable directories (Automated)

*PDF pages 82-83*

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
# df --local -P 2> /dev/null | awk '{if (NR!=1) print $6}' | xargs -I '{}' find '{}' -xdev -type d \( -perm -0002 -a ! -perm -1000 \) 2>/dev/null

No output should be returned.
```

#### Remediation

Run the following command to set the sticky bit on all world writable directories:

```
# df --local -P | awk '{if (NR!=1) print $6}' | xargs -I '{}' find '{}' -xdev -type d \( -perm -0002 -a ! -perm -1000 \) 2>/dev/null | xargs -I '{}' chmod a+t '{}'
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |
| v7 | 13 Data Protection<br>Data Protection |  |  |  |

<a id="rec-1-1-26"></a>

### 1.1.26 Ensure all world-writable directories are group-owned. (Automated)

*PDF pages 84-85*

> **Derived for automation** (not CIS text): STIG RHEL-07-021030

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that all world-writable directories are group-owned by root, sys, bin, or an application group.

#### Rationale

If a world-writable directory has the sticky bit set and is not group-owned by a privileged Group Identifier (GID), unauthorized users may be able to modify files created by others.

The only authorized public directories are those temporary directories supplied with the system or those designed to be temporary file repositories. The setting is normally reserved for directories used by the system and by users for temporary file storage, (e.g., /tmp), and for directories requiring global read/write access.

#### Audit

Verify all world-writable directories are group-owned by `root`, `sys`, `bin`, or an `application` `group`. Check the system for world-writable directories with the following command: Note: The value after `-fstype` must be replaced with the filesystem type. `XFS` is used as an example.

```
# find / -xdev -perm -002 -type d -fstype xfs -exec ls -lLd {} \;

drwxrwxrwt 2 root root 40 Aug 26 13:07 /dev/mqueue
drwxrwxrwt 2 root root 220 Aug 26 13:23 /dev/shm
drwxrwxrwt 14 root root 4096 Aug 26 13:29 /tmp
```

Review list of the world-writable directories to ensure they are owned by `root`, `sys`, `bin`, or an `application group` associated with the directory and annotated in the system security plan. If any are discovered not associated correctly refer to the remediation procedure below.

#### Remediation

Referring to the list obatined in in the Audit above, change the group of the world-writable directories to `root` with the following command:

```
# chgrp root <directory>
```

#### References

1. CCI: CCI-000366: The organization implements the security configuration settings.

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204487
Rule ID: SV-204487r744106_rule
STIG ID: RHEL-07-021030
Severity: CAT II
```

<a id="rec-1-1-27"></a>

### 1.1.27 Disable Automounting (Automated)

*PDF pages 86-88*

> **Derived for automation** (not CIS text): packages remove: autofs; systemctl mask --now: autofs; STIG RHEL-07-020110

#### Profile Applicability

  Level 1 - Server

  Level 2 - Workstation

  STIG

#### Description

`autofs` allows automatic mounting of devices, typically including CD/DVDs and USB drives.

#### Rationale

With automounting enabled anyone with physical access could attach a USB drive or disc and have its contents available in system even if they lacked permissions to mount it themselves.

#### Impact

The use of portable hard drives is very common for workstation users. If your organization allows the use of portable storage or media on workstations and physical access controls to workstations is considered adequate there is little value add in turning off automounting.

#### Audit

Run the following command to verify `autofs` is not enabled:

```
# systemctl show "autofs.service" | grep -i unitfilestate=enabled

Nothing should be returned
```

#### Remediation

Run the following command to mask `autofs`:

```
# systemctl --now mask autofs
```

**OR** run the following command to remove `autofs`

```
# yum remove autofs
```

#### References

1. CCI: CCI-000366: The organization implements the security configuration settings.

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

5. CCI-000778: The information system uniquely identifies an organization defined list of specific and/or types of devices before establishing a local, remote, or network connection.

6. NIST SP 800-53 :: IA-3

7. NIST SP 800-53A :: IA-3.1 (ii)

8. NIST SP 800-53 Revision 4 :: IA-3

9. CCI-001958: The information system authenticates an organization defined list of specific and/or types of devices before establishing a local, remote, or network connection.

10. NIST SP 800-53 Revision 4 :: IA-3

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 10.3 Disable Autorun and Autoplay for Removable Media<br>Disable autorun and autoplay auto-execute functionality for removable media. | ● | ● | ● |
| v7 | 8.4 Configure Anti-Malware Scanning of Removable Devices<br>Configure devices so that they automatically conduct an anti-malware scan of removable media when inserted or connected. | ● | ● | ● |
| v7 | 8.5 Configure Devices Not To Auto-run Content<br>Configure devices to not auto-run content from removable media. | ● | ● | ● |

#### Additional Information

 Additional methods of disabling a service exist. Consult your distribution documentation for appropriate methods.  This control should align with the tolerance of the use of portable drives and optical media in the organization. `o` On a server requiring an admin to manually mount media can be part of defense-in-depth to reduce the risk of unapproved software or information being introduced or proprietary software or information being exfiltrated. `o` If admins commonly use flash drives and Server access has sufficient physical controls, requiring manual mounting may not increase security.

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204451
Rule ID: SV-204451r603261_rule
STIG ID: RHEL-07-020110
Severity: CAT II
```

<a id="rec-1-1-28"></a>

### 1.1.28 Disable USB Storage (Automated)

*PDF pages 89-91*

> **Derived for automation** (not CIS text): kernel modules: usb-storage; STIG RHEL-07-020100

#### Profile Applicability

  Level 1 - Server

  Level 2 - Workstation

  STIG

#### Description

USB storage provides a means to transfer and store files insuring persistence and availability of the files independent of network connection status. Its popularity and utility has led to USB-based malware being a simple and common means for network infiltration and a first step to establishing a persistent threat within a networked environment.

#### Rationale

Restricting USB access on the system will decrease the physical attack surface for a device and diminish the possible vectors to introduce malware.

#### Audit

Run the following commands and verify the output is as indicated:

```
# modprobe -n -v usb-storage

install /bin/true
# lsmod | grep usb-storage

<No output>
```

#### Remediation

Edit or create a file in the /etc/modprobe.d/ directory ending in `.conf` Example: `vim /etc/modprobe.d/usb_storage.conf` Add the following line:

```
install usb-storage /bin/true
```

Run the following command to unload the usb-storage module:

```
rmmod usb-storage
```

#### References

1. CCI: CCI-000366: The organization implements the security configuration settings.

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

5. CCI-000778: The information system uniquely identifies an organization defined list of specific and/or types of devices before establishing a local, remote, or network connection.

6. NIST SP 800-53 :: IA-3

7. NIST SP 800-53A :: IA-3.1 (ii)

8. NIST SP 800-53 Revision 4 :: IA-3

9. CCI-001958: The information system authenticates an organization defined list of specific and/or types of devices before establishing a local, remote, or network connection.

10. NIST SP 800-53 Revision 4 :: IA-3

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 8.4 Configure Anti-Malware Scanning of Removable Devices<br>Configure devices so that they automatically conduct an anti-malware scan of removable media when inserted or connected. | ● | ● | ● |
| v7 | 8.5 Configure Devices Not To Auto-run Content<br>Configure devices to not auto-run content from removable media. | ● | ● | ● |

#### Additional Information

 An alternative solution to disabling the usb-storage module may be found in USBGuard.  Use of USBGuard and construction of USB device policies should be done in alignment with site policy.

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204449
Rule ID: SV-204449r603261_rule
STIG ID: RHEL-07-020100
Severity: CAT II
```

## 1.2 Configure Software Updates

Most distributions use a package manager such as yum, apt, or zypper to install and update software packages. Patch management procedures may vary widely between enterprises. Large enterprises may choose to install a local updates server that can be used in place of their distributions servers, whereas a single deployment of a system may prefer to get updates directly. Updates can be performed automatically or manually, depending on the site's policy for patch management. Many large enterprises prefer to test patches on a non-production system before rolling out to production.

For the purpose of this benchmark, the requirement is to ensure that a patch management system is configured and maintained. The specifics on patch update procedures are left to the organization.

<a id="rec-1-2-1"></a>

### 1.2.1 Ensure GPG keys are configured (Manual)

*PDF pages 93-94*

> **Derived for automation** (not CIS text): packages query: gpg-pubkey

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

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

*PDF pages 95-96*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Systems need to have package manager repositories configured to ensure they receive the latest patches and updates.

#### Rationale

If a system's package repositories are misconfigured important patches may not be identified or a rogue repository could introduce compromised software.

#### Audit

Run the following command to verify repositories are configured correctly:

```
# yum repolist
```

#### Remediation

Configure your package manager repositories according to site policy.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 7.3 Perform Automated Operating System Patch Management<br>Perform operating system updates on enterprise assets through automated patch management on a monthly, or more frequent, basis. | ● | ● | ● |
| v8 | 7.4 Perform Automated Application Patch Management<br>Perform application updates on enterprise assets through automated patch management on a monthly, or more frequent, basis. | ● | ● | ● |
| v7 | 3.4 Deploy Automated Operating System Patch Management Tools<br>Deploy automated software update tools in order to ensure that the operating systems are running the most recent security updates provided by the software vendor. | ● | ● | ● |
| v7 | 3.5 Deploy Automated Software Patch Management Tools<br>Deploy automated software update tools in order to ensure that third-party software on all systems is running the most recent security updates provided by the software vendor. | ● | ● | ● |

<a id="rec-1-2-3"></a>

### 1.2.3 Ensure gpgcheck is globally activated (Automated)

*PDF pages 97-98*

> **Derived for automation** (not CIS text): STIG RHEL-07-020050

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

#### Description

The `gpgcheck` option, found in the main section of the `/etc/yum.conf` and individual `/etc/yum/repos.d/*.repo` files determines if an RPM package's signature is checked prior to its installation.

#### Rationale

It is important to ensure that an RPM's package signature is always checked prior to installation to ensure that the software is obtained from a trusted source.

#### Audit

Run the following command and verify `gpgcheck` is set to `1`:

```
# grep ^\s*gpgcheck /etc/yum.conf

gpgcheck=1
```

Run the following command and verify that all instances of `gpgcheck` are set to `1`:

```
# grep -P '^\h*gpgcheck=[^1\n\r]+\b(\h+.*)?$' /etc/yum.conf /etc/yum.repos.d/*.repo

Nothing should be returned
```

#### Remediation

Edit `/etc/yum.conf` and set '`gpgcheck=1`' in the `[main]` section. Edit any failing files in `/etc/yum.repos.d/*.repo` and set all instances of `gpgcheck` to `1`.

#### References

1. CCI: CCI-001749: The information system prevents the installation of organization-defined software components without verification the software component has been digitally signed using a certificate that is recognized and approved by the organization.

2. NIST SP 800-53 Revision 4 :: CM-5 (3)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 7.3 Perform Automated Operating System Patch Management<br>Perform operating system updates on enterprise assets through automated patch management on a monthly, or more frequent, basis. | ● | ● | ● |
| v7 | 3.4 Deploy Automated Operating System Patch Management Tools<br>Deploy automated software update tools in order to ensure that the operating systems are running the most recent security updates provided by the software vendor. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204447
Rule ID: SV-204447r603261_rule
STIG ID: RHEL-07-020050
Severity: CAT I
```

<a id="rec-1-2-4"></a>

### 1.2.4 Ensure software packages have been digitally signed by a Certificate Authority (CA) (Automated)

*PDF pages 99-101*

> **Derived for automation** (not CIS text): STIG RHEL-07-020060

#### Profile Applicability

  STIG

#### Description

The operating system must prevent the installation of software, patches, service packs, device drivers, or operating system components of local packages without verification they have been digitally signed using a certificate that is issued by a Certificate Authority (CA) that is recognized and approved by the organization.

#### Rationale

Changes to any software components can have significant effects on the overall security of the operating system. This requirement ensures the software has not been tampered with and that it has been provided by a trusted vendor.

Accordingly, patches, service packs, device drivers, or operating system components must be signed with a certificate recognized and approved by the organization.

Verifying the authenticity of the software prior to installation validates the integrity of the patch or upgrade received from a vendor. This verifies the software has not been tampered with and that it has been provided by a trusted vendor. Self-signed certificates are disallowed by this requirement. The operating system should not have to verify the software again. This requirement does not mandate DoD certificates for this purpose; however, the certificate used to verify the software must be from an approved CA.

#### Audit

Verify the operating system prevents the installation of patches, service packs, device drivers, or operating system components of local packages without verification that they have been digitally signed using a certificate that is recognized and approved by the Authorizing Official of the organization. Check that `yum` verifies the signature of local packages prior to install with the following command:

```
# grep localpkg_gpgcheck /etc/yum.conf

localpkg_gpgcheck=1
```

If `localpkg_gpgcheck` is not set to `1`, or if options are missing or commented out, ask how the signatures of local packages and other operating system components are verified. If there is no process to validate the signatures of local packages that is approved by the organization, refer to the remediation procedure below.

#### Remediation

Configure the operating system to verify the signature of local packages prior to install by setting the following option in the `/etc/yum.conf` file: Example: `vim /etc/yum.conf` and add the following line:

```
localpkg_gpgcheck=1
```

#### References

1. CCI: CCI-001749: The information system prevents the installation of organization-defined software components without verification the software component has been digitally signed using a certificate that is recognized and approved by the organization.

2. NIST SP 800-53 Revision 4 :: CM-5 (3)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 7.3 Perform Automated Operating System Patch Management<br>Perform operating system updates on enterprise assets through automated patch management on a monthly, or more frequent, basis. | ● | ● | ● |
| v8 | 7.4 Perform Automated Application Patch Management<br>Perform application updates on enterprise assets through automated patch management on a monthly, or more frequent, basis. | ● | ● | ● |
| v7 | 3.4 Deploy Automated Operating System Patch Management Tools<br>Deploy automated software update tools in order to ensure that the operating systems are running the most recent security updates provided by the software vendor. | ● | ● | ● |
| v7 | 3.5 Deploy Automated Software Patch Management Tools<br>Deploy automated software update tools in order to ensure that third-party software on all systems is running the most recent security updates provided by the software vendor. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204448
Rule ID: SV-204448r603261_rule
STIG ID: RHEL-07-020060
Severity: CAT I
```

<a id="rec-1-2-5"></a>

### 1.2.5 Ensure removal of software components after update (Automated)

*PDF pages 102-103*

> **Derived for automation** (not CIS text): STIG RHEL-07-020200

#### Profile Applicability

  STIG

#### Description

The operating system must remove all software components after updated versions have been installed.

#### Rationale

Previous versions of software components that are not removed from the information system after updates have been installed may be exploited by adversaries. Some information technology products may remove older versions of software automatically from the information system.

#### Audit

Verify the operating system removes all software components after updated versions have been installed. Check if `yum` is configured to remove unneeded packages with the following command:

```
# grep -i clean_requirements_on_remove /etc/yum.conf

clean_requirements_on_remove=1
```

If `clean_requirements_on_remove` is not set to `1`, `True`, or `yes`, or is not set in `/etc/yum.conf`, refer to the remediation procedure below.

#### Remediation

Configure the operating system to remove all software components after updated versions have been installed. Set the `clean_requirements_on_remove` option to `1` in the `/etc/yum.conf` file: Example: `vim /etc/yum.conf` Add, uncomment or update the following line:

```
clean_requirements_on_remove=1
```

#### References

1. CCI: CCI-002617: The organization removes organization-defined software components (e.g., previous versions) after updated versions have been installed.

2. NIST SP 800-53 Revision 4 :: SI-2 (6)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 7.3 Perform Automated Operating System Patch Management<br>Perform operating system updates on enterprise assets through automated patch management on a monthly, or more frequent, basis. | ● | ● | ● |
| v8 | 7.4 Perform Automated Application Patch Management<br>Perform application updates on enterprise assets through automated patch management on a monthly, or more frequent, basis. | ● | ● | ● |
| v7 | 3.4 Deploy Automated Operating System Patch Management Tools<br>Deploy automated software update tools in order to ensure that the operating systems are running the most recent security updates provided by the software vendor. | ● | ● | ● |
| v7 | 3.5 Deploy Automated Software Patch Management Tools<br>Deploy automated software update tools in order to ensure that third-party software on all systems is running the most recent security updates provided by the software vendor. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204452
Rule ID: SV-204452r603261_rule
STIG ID: RHEL-07-020200
Severity: CAT III
```

<a id="rec-1-2-6"></a>

### 1.2.6 Ensure the version of the operating system is an active vendor supported release (Manual)

*PDF pages 104-105*

> **Derived for automation** (not CIS text): STIG RHEL-07-020250

#### Profile Applicability

  STIG

#### Description

The operating system must be a vendor supported release

#### Rationale

An operating system release is considered "supported" if the vendor continues to provide security patches for the product. With an unsupported release, it will not be possible to resolve security issues discovered in the system software.

Red Hat offers the Extended Update Support (EUS) Add-On to a Red Hat Enterprise Linux subscription, for a fee, for those customers who wish to standardize on a specific minor release for an extended period. RHEL 7.7 marks the final minor release that EUS will be available, while 7.9 is the final minor release overall.

#### Audit

Verify the version of the operating system is vendor supported. Check the version of the operating system with the following command:

```
# cat /etc/redhat-release

Red Hat Enterprise Linux Server release 7.9 (Maipo)
```

Current End of Extended Update Support for RHEL 7.6 is 31 May 2021. Current End of Extended Update Support for RHEL 7.7 is 30 August 2021. Current End of Maintenance Support for RHEL 7.9 is 30 June 2024. If the release is not supported by the vendor, this is a finding.

#### Remediation

Upgrade to a supported version of the operating system.

#### References

1. CCI: CCI-000366: The organization implements the security configuration settings.

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 2.2 Ensure Authorized Software is Currently Supported<br>Ensure that only currently supported software is designated as authorized in the software inventory for enterprise assets. If software is unsupported, yet necessary for the fulfillment of the enterprise’s mission, document an exception detailing mitigating controls and residual risk acceptance. For any unsupported software without an exception documentation, designate as unauthorized. Review the software list to verify software support at least monthly, or more frequently. | ● | ● | ● |
| v7 | 2.2 Ensure Software is Supported by Vendor<br>Ensure that only software applications or operating systems currently supported by the software's vendor are added to the organization's authorized software inventory. Unsupported software should be tagged as unsupported in the inventory system. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204458
Rule ID: SV-204458r744100_rule
STIG ID: RHEL-07-020250
Severity: CAT I
```

## 1.3 Filesystem Integrity Checking

AIDE is a file integrity checking tool, similar in nature to Tripwire. While it cannot prevent intrusions, it can detect unauthorized changes to configuration files by alerting when the files are changed. When setting up AIDE, decide internally what the site policy will be concerning integrity checking. Review the AIDE quick start guide and AIDE documentation before proceeding.

<a id="rec-1-3-1"></a>

### 1.3.1 Ensure AIDE is installed (Automated)

*PDF pages 107-108*

> **Derived for automation** (not CIS text): packages query: aide; packages install: aide; STIG RHEL-07-020030

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

#### Description

AIDE takes a snapshot of filesystem state including modification times, permissions, and file hashes which can then be used to compare against the current state of the filesystem to detect modifications to the system.

Note: The prelinking feature can interfere with AIDE because it alters binaries to speed up their start up times. Run `prelink -ua` to restore the binaries to their prelinked state, thus avoiding false positives from AIDE.

#### Rationale

By monitoring the filesystem state compromised files can be detected to prevent or limit the exposure of accidental or malicious misconfigurations or modified binaries.

#### Audit

Run the following command and verify `aide` is installed:

```
# rpm -q aide

aide-<version>
```

#### Remediation

Run the following command to install AIDE:

```
# yum install aide
```

Configure AIDE as appropriate for your environment. Consult the AIDE documentation for options. Initialize AIDE: Run the following commands:

```
# aide --init

# mv /var/lib/aide/aide.db.new.gz /var/lib/aide/aide.db.gz
```

#### References

1. AIDE stable manual: http://aide.sourceforge.net/stable/manual.html

2. CCI: CCI-001744: The information system implements organization-defined security responses automatically if baseline configurations are changed in an unauthorized manner.

3. NIST SP 800-53 Revision 4 :: CM-3 (5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.14 Log Sensitive Data Access<br>Log sensitive data access, including modification and disposal. |  |  | ● |
| v7 | 14.9 Enforce Detail Logging for Access or Changes to Sensitive Data<br>Enforce detailed audit logging for access to sensitive data or changes to sensitive data (utilizing tools such as File Integrity Monitoring or Security Information and Event Monitoring). |  |  | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204445
Rule ID: SV-204445r603261_rule
STIG ID: RHEL-07-020030
Severity: CAT II
```

<a id="rec-1-3-2"></a>

### 1.3.2 Ensure filesystem integrity is regularly checked (Automated)

*PDF pages 109-111*

> **Derived for automation** (not CIS text): systemctl is-enabled: aidecheck.service aidecheck.timer; systemctl status: aidecheck.timer; systemctl enable: aidecheck.service; systemctl enable --now: aidecheck.timer; /etc/systemd/system/aidecheck.* owner=root group=root; /etc/systemd/system/aidecheck.* mode=0644; STIG RHEL-07-020030

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

#### Description

Periodic checking of the filesystem integrity is needed to detect changes to the filesystem.

#### Rationale

Periodic file checking allows the system administrator to determine on a regular basis if critical files have been changed in an unauthorized fashion.

#### Audit

Run the following commands to verify a cron job scheduled to run the aide check.

```
# grep -Ers '^([^#]+\s+)?(\/usr\/s?bin\/|^\s*)aide(\.wrapper)?\s(--?\S+\s)*(--(check|update)|\$AIDEARGS)\b' /etc/cron.* /etc/crontab /var/spool/cron/
```

Ensure a cron job in compliance with site policy is returned. OR run the following commands to verify that aidcheck.service and aidcheck.timer are enabled and aidcheck.timer is running

```
# systemctl is-enabled aidecheck.service

# systemctl is-enabled aidecheck.timer
# systemctl status aidecheck.timer
```

#### Remediation

If cron will be used to schedule and run aide check Run the following command:

```
# crontab -u root -e
```

Add the following line to the crontab:

```
0 5 * * * /usr/sbin/aide --check
```

OR if aidecheck.service and aidecheck.timer will be used to schedule and run aide check: Create or edit the file `/etc/systemd/system/aidecheck.service` and add the following lines:

```
[Unit]
Description=Aide Check

[Service]
Type=simple
ExecStart=/usr/sbin/aide --check

[Install]
WantedBy=multi-user.target
```

Create or edit the file /etc/systemd/system/aidecheck.timer and add the following lines:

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

3. CCI: CCI-001744: The information system implements organization-defined security responses automatically if baseline configurations are changed in an unauthorized manner.

4. NIST SP 800-53 Revision 4 :: CM-3 (5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.14 Log Sensitive Data Access<br>Log sensitive data access, including modification and disposal. |  |  | ● |
| v7 | 14.9 Enforce Detail Logging for Access or Changes to Sensitive Data<br>Enforce detailed audit logging for access to sensitive data or changes to sensitive data (utilizing tools such as File Integrity Monitoring or Security Information and Event Monitoring). |  |  | ● |

#### Additional Information

The checking in this recommendation occurs every day at 5am. Alter the frequency and time of the checks in compliance with site policy.

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204445
Rule ID: SV-204445r603261_rule
STIG ID: RHEL-07-020030
Severity: CAT II

Vul ID: V-204446
Rule ID: SV-204446r603261_rule
STIG ID: RHEL-07-020040
Severity: CAT II
```

<a id="rec-1-3-3"></a>

### 1.3.3 Ensure AIDE is configured to verify ACLs (Manual)

*PDF pages 112-113*

> **Derived for automation** (not CIS text): STIG RHEL-07-021600

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that the file integrity tool is configured to verify Access Control Lists (ACLs).

#### Rationale

ACLs can provide permissions beyond those permitted through the file mode and must be verified by file integrity tools.

#### Audit

Verify the file integrity tool is configured to verify ACLs. Note: AIDE is highly configurable at install time. These commands assume the `aide.conf` file is under the `/etc` directory. Use the following command to determine if the file is in another location:

```
# find / -name aide.conf
```

Check the `aide.conf` file to determine if the `acl` rule has been added to the rule list being applied to the files and directories selection lists. An example rule that includes the `acl` rule is below:

```
All= p+i+n+u+g+s+m+S+sha512+acl+xattrs+selinux
/bin All # apply the custom rule to the files in bin
/sbin All # apply the same custom rule to the files in sbin
```

If the `acl` rule is not being used on all uncommented selection lines in the `/etc/aide.conf` file, or ACLs are not being checked by another file integrity tool, refer to the remediation procedure below.

#### Remediation

Configure the file integrity tool to check file and directory ACLs. If AIDE is installed, ensure the `acl` rule is present on all uncommented file and directory selection lists. Example: `vim /etc/aide.conf` add a rule that includes the `acl` example:

```
All= p+i+n+u+g+s+m+S+sha512+acl+xattrs+selinux
/bin All # apply the custom rule to the files in bin
/sbin All # apply the same custom rule to the files in sbin
```

#### References

1. CCI: CCI-000366: The organization implements the security configuration settings.

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

This checks for `aide.conf` in the default location. If `aide.conf` is in a different location, manually confirm that the setting(s) are correct.

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204498
Rule ID: SV-204498r603261_rule
STIG ID: RHEL-07-021600
Severity: CAT III
```

<a id="rec-1-3-4"></a>

### 1.3.4 Ensure AIDE is configured to verify XATTRS (Manual)

*PDF pages 114-115*

> **Derived for automation** (not CIS text): STIG RHEL-07-021610

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that the file integrity tool is configured to verify extended attributes.

#### Rationale

Extended attributes in file systems are used to contain arbitrary data and file metadata with security implications.

#### Audit

Verify the file integrity tool is configured to verify extended attributes. Note: AIDE is highly configurable at install time. These commands assume the `aide.conf` file is under the `/etc` directory. Use the following command to determine if the file is in another location:

```
# find / -name aide.conf
```

Check the `aide.conf` file to determine if the `xattrs` rule has been added to the rule list being applied to the files and directories selection lists. An example rule that includes the `xattrs` rule follows:

```
All= p+i+n+u+g+s+m+S+sha512+acl+xattrs+selinux
/bin All # apply the custom rule to the files in bin
/sbin All # apply the same custom rule to the files in sbin
```

If the `xattrs` rule is not being used on all uncommented selection lines in the `/etc/aide.conf` file, or extended attributes are not being checked by another file integrity tool, refer to the remediation procedure below.

#### Remediation

Configure the file integrity tool to check file and directory extended attributes. If AIDE is installed, ensure the `xattrs` rule is present on all uncommented file and directory selection lists. Example: `vim /etc/aide.conf` add rule that includes the `xattrs` example:

```
All= p+i+n+u+g+s+m+S+sha512+acl+xattrs+selinux
/bin All # apply the custom rule to the files in bin
/sbin All # apply the same custom rule to the files in sbin
```

#### References

1. CCI: CCI-000366: The organization implements the security configuration settings.

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204499
Rule ID: SV-204499r603261_rule
STIG ID: RHEL-07-021610
Severity: CAT III
```

<a id="rec-1-3-5"></a>

### 1.3.5 Ensure AIDE is configured to use FIPS 140-2 (Manual)

*PDF pages 116-117*

> **Derived for automation** (not CIS text): STIG RHEL-07-021620

#### Profile Applicability

  STIG

#### Description

The operating system must use a file integrity tool that is configured to use FIPS 140-2 approved cryptographic hashes for validating file contents and directories.

#### Rationale

File integrity tools use cryptographic hashes for verifying file contents and directories have not been altered. These hashes must be FIPS 140-2 approved cryptographic hashes.

#### Audit

Verify the file integrity tool is configured to use FIPS 140-2 approved cryptographic hashes for validating file contents and directories. Note: AIDE is highly configurable at install time. These commands assume the `aide.conf` file is under the `/etc` directory. Use the following command to determine if the file is in another location:

```
# find / -name aide.conf
```

Check the `aide.conf` file to determine if the `sha512` rule has been added to the rule list being applied to the files and directories selection lists. An example rule that includes the `sha512` rule follows:

```
All=p+i+n+u+g+s+m+S+sha512+acl+xattrs+selinux
/bin All # apply the custom rule to the files in bin
/sbin All # apply the same custom rule to the files in sbin
```

If the `sha512` rule is not being used on all uncommented selection lines in the `/etc/aide.conf` file, or another file integrity tool is not using FIPS 140-2 approved cryptographic hashes for validating file contents and directories, refer to the remediation procedure below.

#### Remediation

Configure the file integrity tool to use FIPS 140-2 cryptographic hashes for validating file and directory contents. If AIDE is installed, ensure the `sha512` rule is present on all uncommented file and directory selection lists. Example: `vim /etc/aide.conf` add a rule that includes the `sha512` example:

```
All=p+i+n+u+g+s+m+S+sha512+acl+xattrs+selinux
/bin All # apply the custom rule to the files in bin
/sbin All # apply the same custom rule to the files in sbin
```

#### References

1. CCI: CCI-000366: The organization implements the security configuration settings.

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204500
Rule ID: SV-204500r603261_rule
STIG ID: RHEL-07-021620
Severity: CAT II
```

## 1.4 Secure Boot Settings

The recommendations in this section focus on securing the bootloader and settings involved in the boot process directly.

<a id="rec-1-4-1"></a>

### 1.4.1 Ensure bootloader password is set (Automated)

*PDF pages 119-122*

> **Derived for automation** (not CIS text): STIG RHEL-07-010480

#### Profile Applicability

  STIG

#### Description

Setting the boot loader password will require that anyone rebooting the system must enter a password before being able to set command line boot parameters

#### Rationale

Requiring a boot password upon execution of the boot loader will prevent an unauthorized user from entering boot parameters or changing the boot partition. This prevents users from weakening security (e.g. turning off SELinux at boot time).

#### Impact

 If password protection is enabled, only the designated superuser can edit a Grub 2 menu item by pressing "e" or access the GRUB 2 command line by pressing "c"  If GRUB 2 is set up to boot automatically to a password-protected menu entry the user has no option to back out of the password prompt to select another menu entry. Holding the SHIFT key will not display the menu in this case. The user must enter the correct username and password. If unable, the configuration files will have to be edited via the LiveCD or other means to fix the problem  You can add --unrestricted to the menu entries to allow the system to boot without entering a password. Password will still be required to edit menu items.

#### Audit

Run the following script to verify the bootloader password has been set:

```
#!/usr/bin/env bash

GBPC()
{
   tst1="" tst2="" output=""
   grubfile=$(find /boot -type f \( -name 'grubenv' -o -name 'grub.conf' -o -name 'grub.cfg' \) -exec grep -El '^\s*(kernelopts=|linux|kernel)' {} \;)
   grubdir=$(dirname "$grubfile")
   userfile="$grubdir/user.cfg"

   if [ -f "$userfile" ]; then
      grep -Pq '^\h*GRUB2_PASSWORD\h*=\h*.+$' "$userfile" && output="bootloader password set in \"$userfile\""
   fi
   if [ -z "$output" ]; then
      grep -Piq '^\h*set\h+superusers\h*=\h*"?[^"\n\r]+"?(\h+.*)?$' "$grubfile" && tst1=pass
      grep -Piq '^\h*password(_pbkdf2)?\h+\H+\h+.+$' "$grubfile" && tst2=pass
      [ "$tst1" = pass ] && [ "$tst2" = pass ] && output="bootloader password set in \"$grubfile\""
   fi
   [ -n "$output" ] && echo -e "\n\n PASSED! $output\n\n"
}
GBPC
```

#### Remediation

For `newer grub2` based systems (Release 7.2 and newer), create an encrypted password with `grub2-setpassword` :

```
# grub2-setpassword

Enter password: <password>
Confirm password: <password>
```

Run the following command to script the `grub2` configuration:

```
#!/usr/bin/env bash

GFCU()
{
   grubfile=$(find /boot -type f \( -name 'grubenv' -o -name 'grub.conf' -o -name 'grub.cfg' \) -exec grep -Pl '^\h*(kernelopts=|linux|kernel)' {} \;)
   grubdir=$(dirname "$grubfile")
   grub2-mkconfig -o "$grubdir/grub.cfg"
}
GFCU
```

**OR** for `older grub2` based systems, create an encrypted password with `grub2-mkpasswd-``pbkdf2`:

```
# grub2-mkpasswd-pbkdf2

Enter password: <password>
Reenter password: <password>

Your PBKDF2 is <encrypted-password>
```

Add the following into `/etc/grub.d/01_users` or a custom `/etc/grub.d` configuration file:

```
cat <<EOF
set superusers="<username>"
password_pbkdf2 <username> <encrypted-password>
EOF
```

**Note:**

 If placing the information in a custom file, do not include the "cat << EOF" and "EOF" lines as the content is automatically added from these files  The `superuser/user` information and password should not be contained in the `/etc/grub.d/00_header` file. The information can be placed in any `/etc/grub.d` file as long as that file is incorporated into `grub.cfg`. It is preferable to enter this data into a custom file, such as `/etc/grub.d/40_custom`, so it is not overwritten should the Grub package be updated

Run the following command to script the `grub2` configuration:

```
#!/usr/bin/env bash

GFCU()
{
   grubfile=$(find /boot -type f \( -name 'grubenv' -o -name 'grub.conf' -o -name 'grub.cfg' \) -exec grep -Pl '^\h*(kernelopts=|linux|kernel)' {} \;)
   grubdir=$(dirname "$grubfile")
   grub2-mkconfig -o "$grubdir/grub.cfg"
}
GFCU
```

#### References

1. CCI: CCI-000213: The information system enforces approved authorizations for logical access to information and system resources in accordance with applicable access control policies.

2. NIST SP 800-53 :: AC-3

3. NIST SP 800-53A :: AC-3.1

4. NIST SP 800-53 Revision 4 :: AC-3

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

#### Additional Information

The `older` method will also work on Release 7.2 and newer systems

This recommendation is designed around the grub2 bootloader, if LILO or another bootloader is in use in your environment enact equivalent settings. Replace `/boot/grub2/grub.cfg` with the appropriate grub configuration file for your environment

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204436
Rule ID: SV-204436r603261_rule
STIG ID: RHEL-07-010480
Severity: CAT I

Vul ID: V-204438
Rule ID: SV-204438r744095_rule
STIG ID: RHEL-07-010482
Severity: CAT I

Vul ID: V-204439
Rule ID: SV-204439r603261_rule
STIG ID: RHEL-07-010490
Severity: CAT I

Vul ID: V-204440
Rule ID: SV-204440r744098_rule
STIG ID: RHEL-07-010491
Severity: CAT I
```

<a id="rec-1-4-2"></a>

### 1.4.2 Ensure permissions on bootloader config are configured (Automated)

*PDF pages 123-125*

> **Derived for automation** (not CIS text): /boot/grub2/grub.cfg owner=root group=root; /boot/grub2/grub.cfg mode=og-rwx; /boot/grub2/user.cfg owner=root group=root

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The grub configuration file contains information on boot settings and passwords for unlocking boot options. The grub2 configuration is usually `grub.cfg`. On newer grub2 systems the encrypted bootloader password is contained in `user.cfg`.

If the system uses UEFI, `/boot/efi` is a vfat filesystem. The vfat filesystem itself doesn't have the concept of permissions but can be mounted under Linux with whatever permissions desired.

#### Rationale

Setting the permissions to read and write for root only prevents non-root users from seeing the boot parameters or changing them. Non-root users who read the boot parameters may be able to identify weaknesses in security upon boot and be able to exploit them.

#### Audit

Run the following script to verify correct permissions, ownership, and group for the grub files:

```
#!/usr/bin/env bash

GFPT()
{
   tst1="" tst2="" tst3="" tst4="" tst5="" tst6="" output="" output2="" output3="" output4="" output5="" output6=""
   grubfile=$(find /boot -type f \( -name 'grubenv' -o -name 'grub.conf' -o -name 'grub.cfg' \) -exec grep -Pl '^\h*(kernelopts=|linux|kernel)' {} \;)
   grubdir=$(dirname "$grubfile")
   stat -c "%a" "$grubfile" | grep -Pq '^\h*[0-7]00$' && tst1=pass
   output="Permissions on \"$grubfile\" are \"$(stat -c "%a" "$grubfile")\""
   stat -c "%u:%g" "$grubfile" | grep -Pq '^\h*0:0$' && tst2=pass
   output2="\"$grubfile\" is owned by \"$(stat -c "%U" "$grubfile")\" and belongs to group \"$(stat -c "%G" "$grubfile")\""
   if [ -f "$grubdir/user.cfg" ]; then
      stat -c "%a" "$grubdir/user.cfg" | grep -Pq '^\h*[0-7]00$' && tst3=pass
      output3="Permissions on \"$grubdir/user.cfg\" are \"$(stat -c "%a" "$grubdir/user.cfg")\""
      stat -c "%u:%g" "$grubdir/user.cfg" | grep -Pq '^\h*0:0$' && tst4=pass
      output4="\"$grubdir/user.cfg\" is owned by \"$(stat -c "%U" "$grubdir/user.cfg")\" and belongs to group \"$(stat -c "%G" "$grubdir/user.cfg")\""
   else
      tst3=pass;tst4=pass
   fi
   if [ -f "$grubdir/grub.cfg" ]; then
      stat -c "%a" "$grubdir/grub.cfg" | grep -Pq '^\h*[0-7]00$' && tst5=pass
      output5="Permissions on \"$grubdir/grub.cfg\" are \"$(stat -c "%a" "$grubdir/grub.cfg")\""
      stat -c "%u:%g" "$grubdir/grub.cfg" | grep -Pq '^\h*0:0$' && tst6=pass
      output6="\"$grubdir/grub.cfg\" is owned by \"$(stat -c "%U" "$grubdir/grub.cfg")\" and belongs to group \"$(stat -c "%G" "$grubdir/grub.cfg")\""
   else
      tst5=pass;tst6=pass
   fi
   if [ "$tst1" = "pass" ] && [ "$tst2" = "pass" ] && [ "$tst3" = "pass" ] && [ "$tst4" = "pass" ] && [ "$tst5" = "pass" ] && [ "$tst6" = "pass" ]; then
      echo "PASSED: "
   else
      echo "FAILED: "
   fi
   [ -n "$output" ] && echo "$output";[ -n "$output2" ] && echo "$output2";[ -n "$output3" ] && echo "$output3"
   [ -n "$output4" ] && echo "$output4";[ -n "$output5" ] && echo "$output5";[ -n "$output6" ] && echo "$output6"
}
GFPT
```

#### Remediation

Run the following commands to set ownership and permissions on your grub configuration file(s):

```
# [ -f /boot/grub2/grub.cfg ] && chown root:root /boot/grub2/grub.cfg
# [ -f /boot/grub2/grub.cfg ] && chmod og-rwx /boot/grub2/grub.cfg

# [ -f /boot/grub2/user.cfg ] && chown root:root /boot/grub2/user.cfg
# [ -f /boot/grub2/user.cfg ] && chmod og-rwx /boot/grub2/user.cfg
```

**OR** If the system uses UEFI, edit `/etc/fstab` and add the `fmask=0077`, `uid=0`, and `gid=0` options: Example:

```
<device> /boot/efi vfat defaults,umask=0027,fmask=0077,uid=0,gid=0 0 0
```

Note: This may require a re-boot to enable the change

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

#### Additional Information

This recommendation is designed around the grub2 bootloader.

If LILO or another bootloader is in use in your environment:

 Enact equivalent settings  Replace `/boot/grub2/grub.cfg` and `/boot/grub2/user.cfg` with the appropriate boot configuration files for your environment

<a id="rec-1-4-3"></a>

### 1.4.3 Ensure authentication required for single user mode (Automated)

*PDF pages 126-127*

> **Derived for automation** (not CIS text): STIG RHEL-07-010481

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

#### Description

Single user mode (rescue mode) is used for recovery when the system detects an issue during boot or by manual selection from the bootloader.

Note: The systemctl option `--fail` is synonymous with `--job-mode=fail`. Using either is acceptable.

#### Rationale

Requiring authentication in single user mode (rescue mode) prevents an unauthorized user from rebooting the system into single user to gain root privileges without credentials.

#### Audit

Run the following commands and verify that `/sbin/sulogin` or `/usr/sbin/sulogin` is used as shown:

```
# grep /sbin/sulogin /usr/lib/systemd/system/rescue.service

ExecStart=-/bin/sh -c "/sbin/sulogin; /usr/bin/systemctl --fail --no-block default"
# grep /sbin/sulogin /usr/lib/systemd/system/emergency.service

ExecStart=-/bin/sh -c "/sbin/sulogin; /usr/bin/systemctl --fail --no-block default"
```

#### Remediation

Edit `/usr/lib/systemd/system/rescue.service` and `/usr/lib/systemd/system/emergency.service` and set ExecStart to use `/sbin/sulogin` or `/usr/sbin/sulogin`:

```
ExecStart=-/bin/sh -c "/sbin/sulogin; /usr/bin/systemctl --fail --no-block default"
```

#### References

1. CCI: CCI-000213: The information system enforces approved authorizations for logical access to information and system resources in accordance with applicable access control policies.

2. NIST SP 800-53 :: AC-3

3. NIST SP 800-53A :: AC-3.1

4. NIST SP 800-53 Revision 4 :: AC-3

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204437
Rule ID: SV-204437r603261_rule
STIG ID: RHEL-07-010481
Severity: CAT II
```

<a id="rec-1-4-4"></a>

### 1.4.4 Ensure boot loader does not allow removable media (Automated)

*PDF pages 128-130*

> **Derived for automation** (not CIS text): STIG RHEL-07-021700

#### Profile Applicability

  STIG

#### Description

The operating system must not allow removable media to be used as the boot loader unless approved.

#### Rationale

Malicious users with removable boot media can gain access to a system configured to use removable media as the boot loader. If removable media is designed to be used as the boot loader, the requirement must be documented with the Information System Security Officer (ISSO).

#### Audit

Verify the system is not configured to use a boot loader on removable media. Note: GRUB 2 reads its configuration from the `/boot/grub2/grub.cfg` file on traditional BIOS-based machines and from the `/boot/efi/EFI/redhat/grub.cfg` file on UEFI machines. Check for the existence of alternate boot loader configuration files with the following command:

```
# find / -name grub.cfg

/boot/grub2/grub.cfg
```

If a `grub.cfg` is found in any subdirectories other than `/boot/grub2` and `/boot/efi/EFI/redhat`, ask the Authorizing Official if there is documentation signed to approve the use of removable media as a boot loader. Check that the grub configuration file has the set root command in each menu entry with the following commands:

```
# grep -c menuentry /boot/grub2/grub.cfg

1

# grep 'set root' /boot/grub2/grub.cfg

set root=(hd0,1)
```

If the system is using an alternate boot loader on removable media, and documentation does not exist approving the alternate configuration, refer to the remediation procedure below.

#### Remediation

Remove alternate methods of booting the system from removable media or document the configuration to boot from removable media with the Authorizing Official. Example: `vim /etc/default/grub` Add this in the first menu entry

```
set root=(hd0,1)
```

Any changes made to `/etc/default/grub` require you to run `grub2-mkconfig` to re-generate the `/boot/grub2/grub.cfg` file. Example:

```
# grub2-mkconfig –o /boot/grub2/grub.cfg
```

<details><summary>Corrected copy (not CIS text): typographic quotes/dashes from the word processor replaced by ASCII</summary>

```
# grub2-mkconfig -o /boot/grub2/grub.cfg
```

</details>

#### References

1. CCI: CCI-000318: The organization audits and reviews activities associated with configuration controlled changes to the system.

2. NIST SP 800-53 :: CM-3 e

3. NIST SP 800-53A :: CM-3.1 (v)

4. NIST SP 800-53 Revision 4 :: CM-3 f

5. CCI-000368: The organization documents any deviations from the established configuration settings for organization-defined information system components based on organization-defined operational requirements.

6. NIST SP 800-53 :: CM-6 c

7. NIST SP 800-53A :: CM-6.1 (v)

8. NIST SP 800-53 Revision 4 :: CM-6 c

9. CCI-001812: The information system prohibits user installation of software without explicit privileged status.

10. NIST SP 800-53 Revision 4 :: CM-11 (2)

11. CCI-001813: The information system enforces access restrictions.

12. NIST SP 800-53 Revision 4 :: CM-5 (1)

13. CCI-001814: The Information system supports auditing of the enforcement actions.

14. NIST SP 800-53 Revision 4 :: CM-5 (1)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204501
Rule ID: SV-204501r603261_rule
STIG ID: RHEL-07-021700
Severity: CAT II
```

<a id="rec-1-4-5"></a>

### 1.4.5 Ensure version 7.2 or newer booted with a BIOS have a unique name for the grub superusers account (Manual)

*PDF pages 131-132*

> **Derived for automation** (not CIS text): STIG RHEL-07-010483

#### Profile Applicability

  STIG

#### Description

The Linux operating systems version 7.2 or newer booted with a BIOS must have a unique name for the grub superusers account when booting into single-user and maintenance modes.

#### Rationale

If the system does not require valid authentication before it boots into single-user or maintenance mode, anyone who invokes single-user or maintenance mode is granted privileged access to all files on the system. GRUB 2 is the default boot loader for RHEL 7 and is designed to require a password to boot into single-user mode or make modifications to the boot menu.

#### Audit

For systems that use UEFI, this is Not Applicable. For systems that are running a version of RHEL prior to 7.2, this is Not Applicable. Verify that a unique name is set as the "superusers" account:

```
# grep -iw "superusers" /boot/grub2/grub.cfg

set superusers="[someuniquestringhere]"
export superusers
```

If "superusers" is not set to a unique name or is missing a name, this is a finding.

#### Remediation

Configure the system to have a unique name for the grub superusers account. Edit the /boot/grub2/grub.cfg file and add or modify the following lines in the "### BEGIN /etc/grub.d/01_users ###" section:

```
set superusers="[someuniquestringhere]"
export superusers
password_pbkdf2 [someuniquestringhere] ${GRUB2_PASSWORD}
```

#### References

1. CCI-000213: The information system enforces approved authorizations for logical access to information and system resources in accordance with applicable access control policies

2. NIST SP 800-53 :: AC-3

3. NIST SP 800-53A :: AC-3.1

4. NIST SP 800-53 Revision 4 :: AC-3

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-244557
Rule ID: SV-244557r744063_rule
STIG ID: RHEL-07-010483
Severity: CAT II
```

<a id="rec-1-4-6"></a>

### 1.4.6 Ensure version 7.2 or newer booted with UEFI have a unique name for the grub superusers account (Manual)

*PDF pages 133-134*

> **Derived for automation** (not CIS text): STIG RHEL-07-010492

#### Profile Applicability

  STIG

#### Description

The Linux operating systems version 7.2 or newer booted with United Extensible Firmware Interface (UEFI) must have a unique name for the grub superusers account when booting into single-user mode and maintenance.

#### Rationale

If the system does not require valid authentication before it boots into single-user or maintenance mode, anyone who invokes single-user or maintenance mode is granted privileged access to all files on the system. GRUB 2 is the default boot loader for RHEL 7 and is designed to require a password to boot into single-user mode or make modifications to the boot menu.

#### Audit

For systems that use BIOS, this is Not Applicable. For systems that are running a version of RHEL prior to 7.2, this is Not Applicable. Verify that a unique name is set as the "superusers" account:

```
# grep -iw "superusers" /boot/efi/EFI/redhat/grub.cfg

set superusers="[someuniquestringhere]"
export superusers
```

If "superusers" is not set to a unique name or is missing a name, this is a finding.

#### Remediation

Configure the system to have a unique name for the grub superusers account. Edit the /boot/efi/EFI/redhat/grub.cfg file and add or modify the following lines in the "### BEGIN /etc/grub.d/01_users ###" section:

```
set superusers="[someuniquestringhere]"
export superusers
password_pbkdf2 [someuniquestringhere] ${GRUB2_PASSWORD}
```

#### References

1. CCI-000213: The information system enforces approved authorizations for logical access to information and system resources in accordance with applicable access control policies

2. NIST SP 800-53 :: AC-3

3. NIST SP 800-53A :: AC-3.1

4. NIST SP 800-53 Revision 4 :: AC-3

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-244558
Rule ID: SV-244558r744066_rule
STIG ID: RHEL-07-010492
Severity: CAT II
```

## 1.5 Additional Process Hardening

<a id="rec-1-5-1"></a>

### 1.5.1 Ensure core dumps are restricted (Automated)

*PDF pages 136-137*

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
# grep -E "^\s*\*\s+hard\s+core" /etc/security/limits.conf /etc/security/limits.d/*

* hard core 0
# sysctl fs.suid_dumpable

fs.suid_dumpable = 0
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
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-1-5-2"></a>

### 1.5.2 Ensure XD/NX support is enabled (Automated)

*PDF pages 138-139*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Recent processors in the x86 family support the ability to prevent code execution on a per memory page basis. Generically and on AMD processors, this ability is called No Execute (NX), while on Intel processors it is called Execute Disable (XD). This ability can help prevent exploitation of buffer overflow vulnerabilities and should be activated whenever possible. Extra steps must be taken to ensure that this protection is enabled, particularly on 32-bit x86 systems. Other processors, such as Itanium and POWER, have included such support since inception and the standard kernel for those platforms supports the feature.

#### Rationale

Enabling any feature that can protect against buffer overflow attacks enhances the security of the system.

Note: Ensure your system supports the XD or NX bit and has PAE support before implementing this recommendation as this may prevent it from booting if these are not supported by your hardware.

#### Audit

Run the following command and verify your kernel has identified and activated NX/XD protection.

```
# journalctl | grep 'protection: active'

kernel: NX (Execute Disable) protection: active
```

OR on systems without journalctl:

```
# [[ -n $(grep noexec[0-9]*=off /proc/cmdline) || -z $(grep -E -i ' (pae|nx) ' /proc/cpuinfo) || -n $(grep '\sNX\s.*\sprotection:\s' /var/log/dmesg | grep -v active) ]] && echo "NX Protection is not active"

Nothing should be returned
```

#### Remediation

On 32 bit systems install a kernel with PAE support, no installation is required on 64 bit systems: If necessary configure your bootloader to load the new kernel and reboot the system. You may need to enable NX or XD support in your bios.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 10.5 Enable Anti-Exploitation Features<br>Enable anti-exploitation features on enterprise assets and software, where possible, such as Microsoft® Data Execution Prevention (DEP), Windows® Defender Exploit Guard (WDEG), or Apple® System Integrity Protection (SIP) and Gatekeeper™. |  | ● | ● |
| v7 | 8.3 Enable Operating System Anti-Exploitation Features/ Deploy Anti-Exploit Technologies<br>Enable anti-exploitation features such as Data Execution Prevention (DEP) or Address Space Layout Randomization (ASLR) that are available in an operating system or deploy appropriate toolkits that can be configured to apply protection to a broader set of applications and executables. |  | ● | ● |

<a id="rec-1-5-3"></a>

### 1.5.3 Ensure address space layout randomization (ASLR) is enabled (Automated)

*PDF pages 140-141*

> **Derived for automation** (not CIS text): sysctl kernel.randomize_va_space=2; STIG RHEL-07-040201

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

#### Description

Address space layout randomization (ASLR) is an exploit mitigation technique which randomly arranges the address space of key data areas of a process.

#### Rationale

Randomly placing virtual memory regions will make it difficult to write memory page exploits as the memory placement will be consistently shifting.

#### Audit

Run the following commands and verify output matches:

```
# sysctl kernel.randomize_va_space

kernel.randomize_va_space = 2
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

#### References

1. CCI-000366: The organization implements the security configuration settings

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 10.5 Enable Anti-Exploitation Features<br>Enable anti-exploitation features on enterprise assets and software, where possible, such as Microsoft® Data Execution Prevention (DEP), Windows® Defender Exploit Guard (WDEG), or Apple® System Integrity Protection (SIP) and Gatekeeper™. |  | ● | ● |
| v7 | 8.3 Enable Operating System Anti-Exploitation Features/ Deploy Anti-Exploit Technologies<br>Enable anti-exploitation features such as Data Execution Prevention (DEP) or Address Space Layout Randomization (ASLR) that are available in an operating system or deploy appropriate toolkits that can be configured to apply protection to a broader set of applications and executables. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204584
Rule ID: SV-204584r603261_rule
STIG ID: RHEL-07-040201
Severity: CAT II
```

<a id="rec-1-5-4"></a>

### 1.5.4 Ensure prelink is not installed (Automated)

*PDF pages 142-143*

> **Derived for automation** (not CIS text): packages query: prelink; packages remove: prelink

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

`prelink` is a program that modifies ELF shared libraries and ELF dynamically linked binaries in such a way that the time needed for the dynamic linker to perform relocations at startup significantly decreases.

#### Rationale

The prelinking feature can interfere with the operation of AIDE, because it changes binaries. Prelinking can also increase the vulnerability of the system if a malicious user is able to compromise a common library such as libc.

#### Audit

Verify `prelink` is not installed. Run the following command:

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
# yum remove prelink
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 14.9 Enforce Detail Logging for Access or Changes to Sensitive Data<br>Enforce detailed audit logging for access to sensitive data or changes to sensitive data (utilizing tools such as File Integrity Monitoring or Security Information and Event Monitoring). |  |  | ● |

<a id="rec-1-5-5"></a>

### 1.5.5 Ensure number of concurrent sessions is limited (Automated)

*PDF pages 144-145*

> **Derived for automation** (not CIS text): STIG RHEL-07-040000

#### Profile Applicability

  STIG

#### Description

The operating system must limit the number of concurrent sessions to 10 for all accounts and/or account types.

#### Rationale

Operating system management includes the ability to control the number of users and user sessions that utilize an operating system. Limiting the number of allowed users and sessions per user is helpful in reducing the risks related to DoS attacks.

This requirement addresses concurrent sessions for information system accounts and does not address concurrent sessions by single users via multiple system accounts. The maximum number of concurrent sessions should be defined based on mission needs and the operational environment for each system.

#### Audit

Verify the operating system limits the number of concurrent sessions to `10` for all accounts and/or account types by issuing the following command:

```
# grep "maxlogins" /etc/security/limits.conf
* hard maxlogins 10
```

This can be set as a global domain `(with the * wildcard)` but may be set differently for multiple domains. If the `maxlogins` item is missing, commented out, or the value is not set to `10` or less for all domains that have the `maxlogins` item assigned, refer to the remediation procedure below.

#### Remediation

Configure the operating system to limit the number of concurrent sessions to `10` for all accounts and/or account types. Example: `vim /etc/security/limits.conf` Add the following line to the top of the `/etc/security/limits.conf`:

```
* hard maxlogins 10
```

#### References

1. CCI-000054: The information system limits the number of concurrent sessions for each organization-defined account and/or account type to an organization-defined number of sessions

2. NIST SP 800-53 :: AC-10

3. NIST SP 800-53A :: AC-10.1 (ii)

4. NIST SP 800-53 Revision 4 :: AC-10

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204576
Rule ID: SV-204576r603261_rule
STIG ID: RHEL-07-040000
Severity: CAT III
```

<a id="rec-1-5-6"></a>

### 1.5.6 Ensure the Ctrl-Alt-Delete key sequence is disabled. (Automated)

*PDF pages 146-148*

> **Derived for automation** (not CIS text): systemctl status: ctrl-alt-del.target; systemctl mask: ctrl-alt-del.target; STIG RHEL-07-020230

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that the user will be prompted when Ctrl-Alt-Delete key sequence is entered.

#### Rationale

A locally logged-on user who presses Ctrl-Alt-Delete, when at the console, can reboot the system. If accidentally pressed, as could happen in the case of a mixed OS environment, this can create the risk of short-term loss of availability of systems due to unintentional reboot. In the GNOME graphical environment, risk of unintentional reboot from the Ctrl-Alt-Delete sequence is reduced because the user will be prompted before any action is taken.

#### Audit

Verify the operating system is not configured to reboot the system when `Ctrl-Alt-Delete` is pressed. Check that the `ctrl-alt-del.target` is masked and not active with the following command:

```
# systemctl status ctrl-alt-del.target

ctrl-alt-del.target

Loaded: masked (/dev/null; bad)

Active: inactive (dead)
```

If the `ctrl-alt-del.target` is not masked, or if the `ctrl-alt-del.target` is active, refer to the remediation procedure below.

#### Remediation

Configure the system to disable the `Ctrl-Alt_Delete` sequence for the command line with the following command:

```
# systemctl mask ctrl-alt-del.target
```

If GNOME is active on the system, create a database to contain the system-wide setting (if it does not already exist) with the following command:

```
# touch /etc/dconf/db/local.d/00-disable-CAD
```

Add the setting to disable the `Ctrl-Alt_Delete` sequence for GNOME:

```
[org/gnome/settings-daemon/plugins/media-keys]
logout=''
```

#### References

1. CCI: CCI-000366: The organization implements the security configuration settings.

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204455
Rule ID: SV-204455r603261_rule
STIG ID: RHEL-07-020230
Severity: CAT I
```

<a id="rec-1-5-7"></a>

### 1.5.7 Ensure kernel core dumps are disabled. (Automated)

*PDF pages 149-150*

> **Derived for automation** (not CIS text): systemctl status: kdump.service; systemctl disable: kdump.service; STIG RHEL-07-021300

#### Profile Applicability

  STIG

#### Description

The operating system must disable Kernel core dumps unless needed.

#### Rationale

Kernel core dumps may contain the full contents of system memory at the time of the crash. Kernel core dumps may consume a considerable amount of disk space and may result in denial of service by exhausting the available space on the target file system partition.

#### Audit

Verify that kernel core dumps are disabled unless needed. Check the status of the `kdump` service with the following command:

```
# systemctl status kdump.service

kdump.service - Crash recovery kernel arming
Loaded: loaded (/usr/lib/systemd/system/kdump.service; enabled)
Active: active (exited) since Wed 2015-08-26 13:08:09 EDT; 43min ago
Main PID: 1130 (code=exited, status=0/SUCCESS)
kernel arming.
```

If the `kdump` service is active, the use of the service must be documented with the Authorizing Official. If the service is active and is not documented, refer to the remediation procedure below.

#### Remediation

If kernel core dumps are not required, disable the `kdump` service with the following command:

```
# systemctl disable kdump.service
```

If kernel core dumps are required, document the need with the Authorizing Official.

#### References

1. CCI: CCI-000366: The organization implements the security configuration settings.

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204492
Rule ID: SV-204492r603261_rule
STIG ID: RHEL-07-021300
Severity: CAT II
```

<a id="rec-1-5-8"></a>

### 1.5.8 Ensure DNS is servers are configured (Automated)

*PDF pages 151-152*

> **Derived for automation** (not CIS text): STIG RHEL-07-040600

#### Profile Applicability

  STIG

#### Description

The operating systems that are using DNS resolution, must have at least two name servers configured.

#### Rationale

To provide availability for name resolution services, multiple redundant name servers are mandated. A failure in name resolution could lead to the failure of security functions requiring name resolution, which may include time synchronization, centralized authentication, and remote system logging.

#### Audit

Determine whether the system is using local or DNS name resolution with the following command:

```
# grep hosts /etc/nsswitch.conf
hosts: files dns
```

If the DNS entry is missing from the host's line in the `/etc/nsswitch.conf` file, the `/etc/resolv.conf` file must be empty. Verify the `/etc/resolv.conf` file is empty with the following command:

```
# ls -al /etc/resolv.conf
-rw-r--r-- 1 root root 0 Aug 19 08:31 resolv.conf
```

If local host authentication is being used and the `/etc/resolv.conf` file is not empty, refer to the remediation procedure below. If the DNS entry is found on the host's line of the `/etc/nsswitch.conf` file, verify the operating system is configured to use two or more name servers for DNS resolution. Determine the name servers used by the system with the following command:

```
# grep nameserver /etc/resolv.conf
nameserver 192.168.1.2
nameserver 192.168.1.3
```

If less than two lines are returned that are not commented out, refer to the remediation procedure below.

#### Remediation

Configure the operating system to use two or more name servers for DNS resolution. Edit the `/etc/resolv.conf` file to uncomment or add the two or more `nameserver` option lines with the IP address of local authoritative name servers. If local host resolution is being performed, the `/etc/resolv.conf` file must be empty. An empty `/etc/resolv.conf` file can be created as follows:

```
# echo -n > /etc/resolv.conf
```

And then make the file immutable with the following command:

```
# chattr +i /etc/resolv.conf
```

If the `/etc/resolv.conf` file must be mutable, the required configuration must be documented with the Authorizing Official and the file must be verified by the system file integrity tool.

#### References

1. CCI-000366: The organization implements the security configuration settings

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204608
Rule ID: SV-204608r603261_rule
STIG ID: RHEL-07-040600
Severity: CAT III
```

<a id="rec-1-5-9"></a>

### 1.5.9 Ensure NIST FIPS-validated cryptography is configured (Automated)

*PDF pages 153-157*

> **Derived for automation** (not CIS text): packages install: dracut-fips; STIG RHEL-07-021350

#### Profile Applicability

  STIG

#### Description

The operating system must implement NIST FIPS-validated cryptography for the following:

 provision digital signatures  generate cryptographic hashes  protect data requiring data-at-rest protections in accordance with applicable federal laws, Executive Orders, directives, policies, regulations, and standards.

#### Rationale

Use of weak or untested encryption algorithms undermines the purposes of using encryption to protect data. The operating system must implement cryptographic modules adhering to the higher standards approved by the federal government since this provides assurance they have been tested and validated.

#### Audit

Verify the operating system implements DoD-approved encryption to protect the confidentiality of remote access sessions. Check to see if the `dracut-fips` package is installed with the following command:

```
# yum list installed dracut-fips

dracut-fips-033-360.el7_2.x86_64.rpm
```

If a `dracut-fips` package is installed, check to see if the kernel command line is configured to use FIPS mode with the following command: Note: GRUB 2 reads its configuration from the `/boot/grub2/grub.cfg` file on traditional BIOS-based machines and from the `/boot/efi/EFI/redhat/grub.cfg` file on UEFI machines.

```
# grep fips /boot/grub2/grub.cfg
/vmlinuz-3.8.0-0.40.el7.x86_64 root=/dev/mapper/rhel-root ro rd.md=0 rd.dm=0 rd.lvm.lv=rhel/swap crashkernel=auto rd.luks=0 vconsole.keymap=us rd.lvm.lv=rhel/root rhgb fips=1 quiet
```

If the kernel command line is configured to use FIPS mode, check to see if the system is in FIPS mode with the following command:

```
# cat /proc/sys/crypto/fips_enabled
1
```

If a `dracut-fips` package is not installed, the kernel command line does not have a FIPS entry, or the system has a value of `0` for `fips_enabled` in `/proc/sys/crypto`, refer to the remediation procedure below.

#### Remediation

Configure the operating system to implement DoD-approved encryption by installing the `dracut-fips` package. To enable strict FIPS compliance, the `fips=1` kernel option needs to be added to the kernel command line during system installation so key generation is done with FIPS- approved algorithms and continuous monitoring tests in place. Configure the operating system to implement DoD-approved encryption by following the steps below: The `fips=1` kernel option needs to be added to the kernel command line during system installation so that key generation is done with FIPS-approved algorithms and continuous monitoring tests in place. Users should also ensure that the system has plenty of entropy during the installation process by moving the mouse around, or if no mouse is available, ensuring that many keystrokes are typed. The recommended amount of keystrokes is `256` and more. Less than `256` keystrokes may generate a non-unique key. Install the `dracut-fips` package with the following command:

```
# yum install dracut-fips
```

Recreate the `initramfs` file with the following command: Note: This command will overwrite the existing `initramfs` file.

```
# dracut -f
```

Modify the kernel command line of the current kernel in the `grub.cfg` file by adding the following option to the `GRUB_CMDLINE_LINUX` key in the `/etc/default/grub` file and then rebuild the `grub.cfg` file:

```
fips=1
```

Changes to `/etc/default/grub` require rebuilding the `grub.cfg` file as follows: On BIOS-based machines, use the following command:

```
# grub2-mkconfig -o /boot/grub2/grub.cfg
```

On UEFI-based machines, use the following command:

```
# grub2-mkconfig -o /boot/efi/EFI/redhat/grub.cfg
```

If `/boot` or `/boot/efi` reside on separate partitions, the kernel parameter `boot=<partition` `of /boot or /boot/efi>` must be added to the kernel command line. You can identify a partition by running the `df /boot` or `df /boot/efi` command:

```
# df /boot
Filesystem 1K-blocks Used Available Use% Mounted on
/dev/sda1 495844 53780 416464 12% /boot
```

To ensure the `boot=` configuration option will work even if device naming changes occur between boots, identify the universally unique identifier (UUID) of the partition with the following command:

```
# blkid /dev/sda1
/dev/sda1: UUID="05c000f1-a213-759e-c7a2-f11b7424c797" TYPE="ext4"
```

For the example above, append the following string to the kernel command line:

```
boot=UUID=05c000f1-a213-759e-c7a2-f11b7424c797
```

Reboot the system for the changes to take effect.

#### References

1. CCI: CCI-000068: The information system implements cryptographic mechanisms to protect the confidentiality of remote access sessions.

2. NIST SP 800-53 :: AC-17 (2)

3. NIST SP 800-53A :: AC-17 (2).1

4. NIST SP 800-53 Revision 4 :: AC-17 (2)

5. CCI-001199: The information system protects the confidentiality and/or integrity of organization-defined information at rest.

6. NIST SP 800-53 :: SC-28

7. NIST SP 800-53A :: SC-28.1

8. NIST SP 800-53 Revision 4 :: SC-28

9. CCI-002450: The information system implements organization-defined cryptographic uses and type of cryptography required for each use in accordance with applicable federal laws, Executive Orders, directives, policies, regulations, and standards.

10. NIST SP 800-53 Revision 4 :: SC-13

11. CCI-002476: The information system implements cryptographic mechanisms to prevent unauthorized disclosure of organization-defined information at rest on organization-defined information system components.

12. NIST SP 800-53 Revision 4 :: SC-28 (1)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |
| v7 | 18.5 Use Only Standardized and Extensively Reviewed Encryption Algorithms<br>Use only standardized and extensively reviewed encryption algorithms. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204497
Rule ID: SV-204497r603261_rule
STIG ID: RHEL-07-021350

Severity: CAT I
```

## 1.6 Mandatory Access Control

Mandatory Access Control (MAC) provides an additional layer of access restrictions to processes on top of the base Discretionary Access Controls. By restricting how processes can access files and resources on a system the potential impact from vulnerabilities in the processes can be reduced.

Impact: Mandatory Access Control limits the capabilities of applications and daemons on a system, while this can prevent unauthorized access the configuration of MAC can be complex and difficult to implement correctly preventing legitimate access from occurring.

## 1.6.1 Configure SELinux

SELinux provides a Mandatory Access Control (MAC) system that greatly augments the default Discretionary Access Control (DAC) model. Under SELinux, every process and every object (files, sockets, pipes) on the system is assigned a security context, a label that includes detailed type information about the object. The kernel allows processes to access objects only if that access is explicitly allowed by the policy in effect. The policy defines transitions, so that a user can be allowed to run software, but the software can run under a different context than the user's default. This automatically limits the damage that the software can do to files accessible by the calling user. The user does not need to take any action to gain this benefit. For an action to occur, both the traditional DAC permissions must be satisfied as well as the SELinux MAC rules. The action will not be allowed if either one of these models does not permit the action. In this way, SELinux rules can only make a system's permissions more restrictive and secure. SELinux requires a complex policy to allow all the actions required of a system under normal operation. Three such policies have been designed for use with RHEL7 and are included with the system: `targeted`, `strict`, and `mls`. These are described as follows:

 `targeted`: consists mostly of Type Enforcement (TE) rules, and a small number of Role-Based Access Control (RBAC) rules. Targeted restricts the actions of many types of programs, but leaves interactive users largely unaffected.  `strict`: also uses TE and RBAC rules, but on more programs and more aggressively.  `mls`: implements Multi-Level Security (MLS), which introduces even more kinds of labels (sensitivity and category) and rules that govern access based on these.

Notes:

 This section provides guidance for the configuration of the `targeted` policy.  This section **only** applies if SELinux is in use on the system.  Additional Mandatory Access Control systems exist. If a different MAC is used, such as AppArmor, configure the MAC according to its security guidance.

References:

 NSA SELinux resources: `o` http://www.nsa.gov/research/selinux `o` http://www.nsa.gov/research/selinux/list.shtml

 Fedora SELinux resources: `o` FAQ: http://docs.fedoraproject.org/selinux-faq `o` User Guide: http://docs.fedoraproject.org/selinux-user-guide `o` Managing Services Guide: http://docs.fedoraproject.org/selinux-managing-confined-services-guide

 SELinux Project web page and wiki: `o` http://www.selinuxproject.org

 Chapters 43-45 of Red Hat Enterprise Linux 5: Deployment Guide (Frank Mayer, Karl MacMillan and David Caplan),  SELinux by Example: Using Security Enhanced Linux (Prentice Hall, August 6, 2006)

<a id="rec-1-6-1-1"></a>

### 1.6.1.1 Ensure SELinux is installed (Automated)

*PDF pages 160-161*

> **Derived for automation** (not CIS text): packages query: libselinux; packages install: libselinux

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

SELinux provides Mandatory Access Control.

#### Rationale

Without a Mandatory Access Control system installed only the default Discretionary Access Control system will be available.

#### Audit

Verify SELinux is installed. Run the following command:

```
# rpm -q libselinux

libselinux-<version>
```

#### Remediation

Run the following command to install SELinux:

```
# yum install libselinux
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-1-6-1-2"></a>

### 1.6.1.2 Ensure SELinux is not disabled in bootloader configuration (Automated)

*PDF pages 162-163*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Configure SELINUX to be enabled at boot time and verify that it has not been overwritten by the grub boot parameters.

Note: This recommendation is designed around the grub 2 bootloader, if LILO or another bootloader is in use in your environment enact equivalent settings.

#### Rationale

SELinux must be enabled at boot time in your grub configuration to ensure that the controls it provides are not overridden.

#### Audit

Run the following command to verify that the `selinux=0` or `enforcing=0` parameters isn't set:

```
# grep -P -- '^\h*(kernelopts=|linux|kernel)' $(find /boot -type f \( -name 'grubenv' -o -name 'grub.conf' -o -name 'grub.cfg' \) -exec grep -Pl -- '^\h*(kernelopts=|linux|kernel)' {} \;) | grep -E -- '(selinux=0|enforcing=0)'

Nothing should be returned
```

#### Remediation

Edit `/etc/default/grub` and remove all instances of `selinux=0` and `enforcing=0` from all CMDLINE_LINUX parameters:

```
GRUB_CMDLINE_LINUX_DEFAULT="quiet"

GRUB_CMDLINE_LINUX=""
```

Run the following script to update the `grub2` configuration:

```
#!/usr/bin/env bash

GFCU()
{
   grubfile=$(find /boot -type f \( -name 'grubenv' -o -name 'grub.conf' -o -name 'grub.cfg' \) -exec grep -Pl '^\h*(kernelopts=|linux|kernel)' {} \;)
   grubdir=$(dirname "$grubfile")
   grub2-mkconfig -o "$grubdir/grub.cfg"
}
GFCU
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-1-6-1-3"></a>

### 1.6.1.3 Ensure SELinux policy is configured (Automated)

*PDF pages 164-165*

> **Derived for automation** (not CIS text): STIG RHEL-07-020220

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

#### Description

Configure SELinux to meet or exceed the default targeted policy, which constrains daemons and system software only.

Note: If your organization requires stricter policies, ensure that they are set in the `/etc/selinux/config` file.

#### Rationale

Security configuration requirements vary from site to site. Some sites may mandate a policy that is stricter than the default policy, which is perfectly acceptable. This item is intended to ensure that at least the default recommendations are met.

#### Audit

Run the following commands and ensure output matches either " `targeted` " or " `mls` ":

```
# grep SELINUXTYPE= /etc/selinux/config

SELINUXTYPE=targeted
# sestatus | grep 'Loaded policy'

Loaded policy name:             targeted
```

#### Remediation

Edit the `/etc/selinux/config` file to set the SELINUXTYPE parameter:

```
SELINUXTYPE=targeted
```

#### References

1. CCI: CCI-002165: The information system enforces organization-defined discretionary access control policies over defined subjects and objects.

2. NIST SP 800-53 Revision 4 :: AC-3 (4)

3. CCI-002696: The information system verifies correct operation of organization-defined security functions.

4. NIST SP 800-53 Revision 4 :: SI-6 a

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204454
Rule ID: SV-204454r754748_rule
STIG ID: RHEL-07-020220
Severity: CAT II
```

<a id="rec-1-6-1-4"></a>

### 1.6.1.4 Ensure the SELinux mode is enforcing or permissive (Automated)

*PDF pages 166-168*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

SELinux can run in one of three modes: disabled, permissive, or enforcing:

 Enforcing - Is the default, and recommended, mode of operation; in enforcing mode SELinux operates normally, enforcing the loaded security policy on the entire system.  Permissive - The system acts as if SELinux is enforcing the loaded security policy, including labeling objects and emitting access denial entries in the logs, but it does not actually deny any operations. While not recommended for production systems, permissive mode can be helpful for SELinux policy development.  Disabled - Is strongly discouraged; not only does the system avoid enforcing the SELinux policy, it also avoids labeling any persistent objects such as files, making it difficult to enable SELinux in the future

Note: you can set individual domains to permissive mode while the system runs in enforcing mode. For example, to make the httpd_t domain permissive:

```
# semanage permissive -a httpd_t
```

#### Rationale

Running SELinux in disabled mode is strongly discouraged; not only does the system avoid enforcing the SELinux policy, it also avoids labeling any persistent objects such as files, making it difficult to enable SELinux in the future.

#### Audit

Run the following commands and ensure output matches: Run the following command to verify SELinux's current mode:

```
# getenforce

Enforcing
-OR-
Permissive
```

Run the following command to verify SELinux's configured mode:

```
# grep -Ei '^\s*SELINUX=(enforcing|permissive)' /etc/selinux/config

SELINUX=enforcing
-OR-
SELINUX=permissive
```

#### Remediation

Run one of the following commands to set SELinux's running mode: To set SELinux mode to `Enforcing`:

```
# setenforce 1
```

OR To set SELinux mode to `Permissive`:

```
# setenforce 0
```

Edit the `/etc/selinux/config` file to set the SELINUX parameter: For Enforcing mode:

```
SELINUX=enforcing
```

OR For Permissive mode:

```
SELINUX=permissive
```

#### References

1. https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/7/html/selinux_users_and_administrators_guide/sect-security-enhanced_linux-introduction-selinux_modes

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-1-6-1-5"></a>

### 1.6.1.5 Ensure the SELinux mode is enforcing (Automated)

*PDF pages 169-171*

> **Derived for automation** (not CIS text): STIG RHEL-07-020210

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

  STIG

#### Description

SELinux can run in one of three modes: disabled, permissive, or enforcing:

 Enforcing - Is the default, and recommended, mode of operation; in enforcing mode SELinux operates normally, enforcing the loaded security policy on the entire system.  Permissive - The system acts as if SELinux is enforcing the loaded security policy, including labeling objects and emitting access denial entries in the logs, but it does not actually deny any operations. While not recommended for production systems, permissive mode can be helpful for SELinux policy development.  Disabled - Is strongly discouraged; not only does the system avoid enforcing the SELinux policy, it also avoids labeling any persistent objects such as files, making it difficult to enable SELinux in the future

Note: you can set individual domains to permissive mode while the system runs in enforcing mode. For example, to make the httpd_t domain permissive:

```
# semanage permissive -a httpd_t
```

#### Rationale

Running SELinux in disabled mode the system not only avoids enforcing the SELinux policy, it also avoids labeling any persistent objects such as files, making it difficult to enable SELinux in the future.

Running SELinux in Permissive mode, though helpful for developing SELinux policy, only logs access denial entries, but does not deny any operations.

#### Audit

Run the following commands and ensure output matches: Run the following command to verify SELinux's current mode:

```
# getenforce

Enforcing
```

Run the following command to verify SELinux's configured mode:

```
# grep -i SELINUX=enforcing /etc/selinux/config

SELINUX=enforcing
```

#### Remediation

Run the following command to set SELinux's running mode:

```
# setenforce 1
```

Edit the `/etc/selinux/config` file to set the SELINUX parameter: For Enforcing mode:

```
SELINUX=enforcing
```

#### References

1. https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/7/html/selinux_users_and_administrators_guide/sect-security-enhanced_linux-introduction-selinux_modes

2. CCI: CCI-002165: The information system enforces organization-defined discretionary access control policies over defined subjects and objects.

3. NIST SP 800-53 Revision 4 :: AC-3 (4)

4. CCI-002696: The information system verifies correct operation of organization-defined security functions.

5. NIST SP 800-53 Revision 4 :: SI-6 a

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204453
Rule ID: SV-204453r754746_rule
STIG ID: RHEL-07-020210
Severity: CAT II
```

<a id="rec-1-6-1-6"></a>

### 1.6.1.6 Ensure no unconfined services exist (Automated)

*PDF pages 172-173*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Unconfined processes run in unconfined domains

Note: Occasionally certain daemons such as backup or centralized management software may require running unconfined. Any such software should be carefully analyzed and documented before such an exception is made.

#### Rationale

For unconfined processes, SELinux policy rules are applied, but policy rules exist that allow processes running in unconfined domains almost all access. Processes running in unconfined domains fall back to using DAC rules exclusively. If an unconfined process is compromised, SELinux does not prevent an attacker from gaining access to system resources and data, but of course, DAC rules are still used. SELinux is a security enhancement on top of DAC rules – it does not replace them

#### Audit

Run the following command and verify not output is produced:

```
# ps -eZ | grep unconfined_service_t
```

#### Remediation

Investigate any unconfined processes found during the audit action. They may need to have an existing security context assigned to them or a policy built for them.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-1-6-1-7"></a>

### 1.6.1.7 Ensure SETroubleshoot is not installed (Automated)

*PDF pages 174-175*

> **Derived for automation** (not CIS text): packages query: setroubleshoot; packages remove: setroubleshoot

#### Profile Applicability

  Level 1 - Server

#### Description

The SETroubleshoot service notifies desktop users of SELinux denials through a user-friendly interface. The service provides important information around configuration errors, unauthorized intrusions, and other potential errors.

#### Rationale

The SETroubleshoot service is an unnecessary daemon to have running on a server, especially if X Windows is disabled.

#### Audit

Verify `setroubleshoot` is not installed. Run the following command:

```
# rpm -q setroubleshoot

package setroubleshoot is not installed
```

#### Remediation

Run the following command to Uninstall `setroubleshoot`:

```
# yum remove setroubleshoot
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-1-6-1-8"></a>

### 1.6.1.8 Ensure the MCS Translation Service (mcstrans) is not installed (Automated)

*PDF pages 176-177*

> **Derived for automation** (not CIS text): packages query: mcstrans; packages remove: mcstrans

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `mcstransd` daemon provides category label information to client processes requesting information. The label translations are defined in `/etc/selinux/targeted/setrans.conf`

#### Rationale

Since this service is not used very often, remove it to reduce the amount of potentially vulnerable code running on the system.

#### Audit

Verify `mcstrans` is not installed. Run the following command:

```
# rpm -q mcstrans

package mcstrans is not installed
```

#### Remediation

Run the following command to uninstall `mcstrans`:

```
# yum remove mcstrans
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-1-6-1-9"></a>

### 1.6.1.9 Ensure non-privileged users are prevented from executing privileged functions (Manual)

*PDF pages 178-181*

> **Derived for automation** (not CIS text): STIG RHEL-07-020020

#### Profile Applicability

  STIG

#### Description

The operating system must prevent non-privileged users from executing privileged functions to include disabling, circumventing, or altering implemented security safeguards/countermeasures.

#### Rationale

Preventing non-privileged users from executing privileged functions mitigates the risk that unauthorized individuals or processes may gain unnecessary access to information or privileges.

Privileged functions include, for example, establishing accounts, performing system integrity checks, or administering cryptographic key management activities. Non-privileged users are individuals who do not possess appropriate authorizations. Circumventing intrusion detection and prevention mechanisms or malicious code protection mechanisms are examples of privileged functions that require protection from non-privileged users.

#### Audit

If an HBSS or HIPS is active on the system, this is Not Applicable. Verify the operating system prevents non-privileged users from executing privileged functions to include disabling, circumventing, or altering implemented security safeguards/countermeasures. Get a list of authorized users (other than System Administrator and guest accounts) for the system. Check the list against the system by using the following command:

```
# semanage login -l | more

Login Name SELinux User MLS/MCS Range Service
__default__ user_u s0-s0:c0.c1023 *
root unconfined_u s0-s0:c0.c1023 *
system_u system_u s0-s0:c0.c1023 *
joe staff_u s0-s0:c0.c1023 *
```

All administrators must be mapped to the `sysadm_u` or `staff_u` users role. All authorized non-administrative users must be mapped to the `user_u` role. If they are not mapped in this way, refer to the remediation procedure below.

#### Remediation

Configure the operating system to prevent non-privileged users from executing privileged functions to include disabling, circumventing, or altering implemented security safeguards/countermeasures. Utilizing the list of users gathered in the Audit section run the applicable command for that user below. Use the following command to map a new user to the `sysdam_u` role:

```
# semanage login -a -s sysadm_u <username>
```

Use the following command to map an existing user to the `sysdam_u` role:

```
# semanage login -m -s sysadm_u <username>
```

Use the following command to map a new user to the `staff_u` role:

```
# semanage login -a -s staff_u <username>
```

Use the following command to map an existing user to the `staff_u` role:

```
# semanage login -m -s staff_u <username>
```

Use the following command to map a new user to the `user_u` role:

```
# semanage login -a -s user_u <username>
```

Use the following command to map an existing user to the `user_u` role:

```
# semanage login -m -s user_u <username>
```

#### References

1. CCI: CCI-002165: The information system enforces organization-defined discretionary access control policies over defined subjects and objects.

2. NIST SP 800-53 Revision 4 :: AC-3 (4)

3. CCI-002235: The information system prevents non-privileged users from executing privileged functions to include disabling, circumventing, or altering implemented security safeguards/countermeasures.

4. NIST SP 800-53 Revision 4 :: AC-6 (10)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |
| v7 | 4 Controlled Use of Administrative Privileges<br>Controlled Use of Administrative Privileges |  |  |  |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204444
Rule ID: SV-204444r754744_rule
STIG ID: RHEL-07-020020
Severity: CAT II
```

<a id="rec-1-6-1-10"></a>

### 1.6.1.10 Ensure system device files are labeled. (Manual)

*PDF pages 182-184*

> **Derived for automation** (not CIS text): STIG RHEL-07-020900

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that all system device files are correctly labeled to prevent unauthorized modification.

#### Rationale

If an unauthorized or modified device is allowed to exist on the system, there is the possibility the system may perform unintended or unauthorized operations.

#### Audit

Verify that all system device files are correctly labeled to prevent unauthorized modification. List all device files on the system that are incorrectly labeled with the following commands: Note: Device files are normally found under `/dev`, but applications may place device files in other directories and may necessitate a search of the entire system.

```
#find /dev -context *:device_t:* \( -type c -o -type b \) -printf "%p %Z\n"

#find /dev -context *:unlabeled_t:* \( -type c -o -type b \) -printf "%p %Z\n"
```

Note: There are device files, such as `/dev/vmci`, that are used when the operating system is a host virtual machine. They will not be owned by a user on the system and require the `device_t` label to operate. These device files are not a finding. If there is output from either of these commands, other than already noted, refer to the remediation procedure below.

#### Remediation

Run the following command to determine which package owns the device file:

```
# rpm -qf <filename>
```

The package can be reinstalled from a `yum` repository using the command:

```
# sudo yum reinstall <packagename>
```

Alternatively, the package can be reinstalled from trusted media using the command:

```
# sudo rpm -Uvh <packagename>
```

#### References

1. CCI: CCI-000318: The organization audits and reviews activities associated with configuration controlled changes to the system.

2. NIST SP 800-53 :: CM-3 e

3. NIST SP 800-53A :: CM-3.1 (v)

4. NIST SP 800-53 Revision 4 :: CM-3 f

5. CCI-000368: The organization documents any deviations from the established configuration settings for organization-defined information system components based on organization-defined operational requirements.

6. NIST SP 800-53 :: CM-6 c

7. NIST SP 800-53A :: CM-6.1 (v)

8. NIST SP 800-53 Revision 4 :: CM-6 c

9. CCI-001812: The information system prohibits user installation of software without explicit privileged status.

10. NIST SP 800-53 Revision 4 :: CM-11 (2)

11. CCI-001813: The information system enforces access restrictions.

12. NIST SP 800-53 Revision 4 :: CM-5 (1)

13. CCI-001814: The Information system supports auditing of the enforcement actions.

14. NIST SP 800-53 Revision 4 :: CM-5 (1)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204479
Rule ID: SV-204479r603261_rule
STIG ID: RHEL-07-020900
Severity: CAT II
```

## 1.7 Command Line Warning Banners

Presenting a warning message prior to the normal user login may assist in the prosecution of trespassers on the computer system. Changing some of these login banners also has the side effect of hiding OS version information and other detailed system information from attackers attempting to target specific exploits at a system.

Guidelines published by the US Department of Defense require that warning messages include at least the name of the organization that owns the system, the fact that the system is subject to monitoring and that such monitoring is in compliance with local statutes, and that use of the system implies consent to such monitoring. It is important that the organization's legal counsel review the content of all messages before any system modifications are made, as these warning messages are inherently site-specific. More information (including citations of relevant case law) can be found at http://www.justice.gov/criminal/cybercrime/

Note: The text provided in the remediation actions for these items is intended as an example only. Please edit to include the specific text for your organization as approved by your legal department.

<a id="rec-1-7-1"></a>

### 1.7.1 Ensure message of the day is configured properly (Automated)

*PDF pages 186-187*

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
# grep -E -i "(\\\v|\\\r|\\\m|\\\s|$(grep '^ID=' /etc/os-release | cut -d= -f2 | sed -e 's/"//g'))" /etc/motd
```

#### Remediation

Edit the `/etc/motd` file with the appropriate contents according to your site policy, remove any instances of `\m` , `\r` , `\s` , `\v` or references to the `OS platform` OR If the motd is not used, this file can be removed. Run the following command to remove the motd file:

```
# rm /etc/motd
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-1-7-2"></a>

### 1.7.2 Ensure local login warning banner is configured properly (Automated)

*PDF pages 188-189*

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
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-1-7-3"></a>

### 1.7.3 Ensure the Standard Mandatory DoD Notice and Consent Banner are configured (Automated)

*PDF pages 190-192*

> **Derived for automation** (not CIS text): STIG RHEL-07-010050

#### Profile Applicability

  STIG

#### Description

The Red Hat Enterprise Linux operating system must display the Standard Mandatory DoD Notice and Consent Banner before granting local or remote access to the system via a command line user logon.

#### Rationale

Display of a standardized and approved use notification before granting access to the operating system ensures privacy and security notification verbiage used is consistent with applicable federal laws, Executive Orders, directives, policies, regulations, standards, and guidance.

#### Audit

Verify the operating system displays the Standard Mandatory DoD Notice and Consent Banner before granting access to the operating system via a command line user logon Run the following command to verify the operating system displays a banner at the command line logon screen:

```
# more /etc/issue
```

Output should include:

```
"You are accessing a U.S. Government (USG) Information System (IS) that is provided for USG-authorized use only.

By using this IS (which includes any device attached to this IS), you consent to the following conditions:

-The USG routinely intercepts and monitors communications on this IS for purposes including, but not limited to, penetration testing, COMSEC monitoring, network operations and defense, personnel misconduct (PM), law enforcement (LE), and counterintelligence (CI) investigations.

-At any time, the USG may inspect and seize data stored on this IS.

-Communications using, or data stored on, this IS are not private, are subject to routine monitoring, interception, and search, and may be disclosed or used for any USG-authorized purpose.

-This IS includes security measures (e.g., authentication and access controls) to protect USG interests--not for your personal benefit or privacy.

-Notwithstanding the above, using this IS does not constitute consent to PM, LE or CI investigative searching or monitoring of the content of privileged communications, or work product, related to personal representation or services by attorneys, psychotherapists, or clergy, and their assistants. Such communications and work product are private and confidential. See User Agreement for details."
```

#### Remediation

Edit `/etc/issue` and replace the text with:

```
"You are accessing a U.S. Government (USG) Information System (IS) that is provided for USG-authorized use only.

By using this IS (which includes any device attached to this IS), you consent to the following conditions:

-The USG routinely intercepts and monitors communications on this IS for purposes including, but not limited to, penetration testing, COMSEC monitoring, network operations and defense, personnel misconduct (PM), law enforcement (LE), and counterintelligence (CI) investigations.

-At any time, the USG may inspect and seize data stored on this IS.

-Communications using, or data stored on, this IS are not private, are subject to routine monitoring, interception, and search, and may be disclosed or used for any USG-authorized purpose.

-This IS includes security measures (e.g., authentication and access controls) to protect USG interests--not for your personal benefit or privacy.

-Notwithstanding the above, using this IS does not constitute consent to PM, LE or CI investigative searching or monitoring of the content of privileged communications, or work product, related to personal representation or services by attorneys, psychotherapists, or clergy, and their assistants. Such communications and work product are private and confidential. See User Agreement for details."
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204395
Rule ID: SV-204395r603261_rule
STIG ID: RHEL-07-010050
Severity: CAT II
```

<a id="rec-1-7-4"></a>

### 1.7.4 Ensure remote login warning banner is configured properly (Automated)

*PDF pages 193-194*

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
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-1-7-5"></a>

### 1.7.5 Ensure permissions on /etc/motd are configured (Automated)

*PDF pages 195-196*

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
# chmod u-x,go-wx /etc/motd
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-1-7-6"></a>

### 1.7.6 Ensure permissions on /etc/issue are configured (Automated)

*PDF pages 197-197*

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
# chmod u-x,go-wx /etc/issue
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-1-7-7"></a>

### 1.7.7 Ensure permissions on /etc/issue.net are configured (Automated)

*PDF pages 198-199*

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
# chmod u-x,go-wx /etc/issue.net
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-1-7-8"></a>

### 1.7.8 Ensure the Standard Mandatory DoD Notice and Consent Banner are configured (Manual)

*PDF pages 200-204*

> **Derived for automation** (not CIS text): STIG RHEL-07-040170

#### Profile Applicability

  STIG

#### Description

The operating system must display the Standard Mandatory DoD Notice and Consent Banner immediately prior to, or as part of, remote access logon prompts.

#### Rationale

Display of a standardized and approved use notification before granting access to the publicly accessible operating system ensures privacy and security notification verbiage used is consistent with applicable federal laws, Executive Orders, directives, policies, regulations, standards, and guidance.

System use notifications are required only for access via logon interfaces with human users and are not required when such human interfaces do not exist.

The banner must be formatted in accordance with applicable DoD policy. Use the following verbiage for operating systems that can accommodate banners of 1300 characters:

```
"You are accessing a U.S. Government (USG) Information System (IS) that is provided for USG-authorized use only.

By using this IS (which includes any device attached to this IS), you consent to the following conditions:

-The USG routinely intercepts and monitors communications on this IS for purposes including, but not limited to, penetration testing, COMSEC monitoring, network operations and defense, personnel misconduct (PM), law enforcement (LE), and counterintelligence (CI) investigations.

-At any time, the USG may inspect and seize data stored on this IS.

-Communications using, or data stored on, this IS are not private, are subject to routine monitoring, interception, and search, and may be disclosed or used for any USG-authorized purpose.

-This IS includes security measures (e.g., authentication and access controls) to protect USG interests--not for your personal benefit or privacy.

-Notwithstanding the above, using this IS does not constitute consent to PM, LE or CI investigative searching or monitoring of the content of privileged communications, or work product, related to personal representation or services by attorneys, psychotherapists, or clergy, and their assistants. Such communications and work product are private and confidential. See User Agreement for details."
```

#### Audit

Verify any publicly accessible connection to the operating system displays the Standard Mandatory DoD Notice and Consent Banner before granting access to the system. Check for the location of the banner file being used with the following command:

```
# grep -i banner /etc/ssh/sshd_config

banner /etc/issue
```

This command will return the banner keyword and the name of the file that contains the ssh banner (in this case `/etc/issue`). If the line is commented out, refer to the remediation procedure below. View the file specified by the banner keyword to check that it matches the text of the Standard Mandatory DoD Notice and Consent Banner:

```
"You are accessing a U.S. Government (USG) Information System (IS) that is provided for USG-authorized use only. By using this IS (which includes any device attached to this IS), you consent to the following conditions:

-The USG routinely intercepts and monitors communications on this IS for purposes including, but not limited to, penetration testing, COMSEC monitoring, network operations and defense, personnel misconduct (PM), law enforcement (LE), and counterintelligence (CI) investigations.

-At any time, the USG may inspect and seize data stored on this IS.

-Communications using, or data stored on, this IS are not private, are subject to routine monitoring, interception, and search, and may be disclosed or used for any USG-authorized purpose.

-This IS includes security measures (e.g., authentication and access controls) to protect USG interests--not for your personal benefit or privacy.

-Notwithstanding the above, using this IS does not constitute consent to PM, LE or CI investigative searching or monitoring of the content of privileged communications, or work product, related to personal representation or services by attorneys, psychotherapists, or clergy, and their assistants. Such communications and work product are private and confidential. See User Agreement for details."
```

If the system does not display a graphical logon banner or the banner does not match the Standard Mandatory DoD Notice and Consent Banner, refer to the remediation procedure below. If the text in the file does not match the Standard Mandatory DoD Notice and Consent Banner, refer to the remediation procedure below.

#### Remediation

Configure the operating system to display the Standard Mandatory DoD Notice and Consent Banner before granting access to the system via the ssh. Edit the `/etc/ssh/sshd_config` file to uncomment the banner keyword and configure it to point to a file that will contain the logon banner (this file may be named differently or be in a different location if using a version of SSH that is provided by a third-party vendor). Example: `vim /etc/sshd_config` An example configuration line is:

```
banner /etc/issue
```

Either create the file containing the banner or replace the text in the file with the Standard Mandatory DoD Notice and Consent Banner. Example: `vim /etc/issue` The DoD required text is:

```
"You are accessing a U.S. Government (USG) Information System (IS) that is provided for USG-authorized use only. By using this IS (which includes any device attached to this IS), you consent to the following conditions:

-The USG routinely intercepts and monitors communications on this IS for purposes including, but not limited to, penetration testing, COMSEC monitoring, network operations and defense, personnel misconduct (PM), law enforcement (LE), and counterintelligence (CI) investigations.

-At any time, the USG may inspect and seize data stored on this IS.

-Communications using, or data stored on, this IS are not private, are subject to routine monitoring, interception, and search, and may be disclosed or used for any USG-authorized purpose.

-This IS includes security measures (e.g., authentication and access controls) to protect USG interests--not for your personal benefit or privacy.

-Notwithstanding the above, using this IS does not constitute consent to PM, LE or CI investigative searching or monitoring of the content of privileged communications, or work product, related to personal representation or services by attorneys, psychotherapists, or clergy, and their assistants. Such communications and work product are private and confidential. See User Agreement for details."
```

The SSH service must be restarted for changes to take effect. Examples:

```
Type the following command:
# /etc/init.d/sshd restart

or use the service command:
# service sshd restart

or with systemd enter:
$ sudo systemctl restart sshd
```

#### References

1. CCI-000048: The information system displays an organization-defined system use notification message or banner before granting access to the system that provides privacy and security notices consistent with applicable federal laws, Executive Orders, directives, policies, regulations, standards, and guidance

2. NIST SP 800-53 :: AC-8 a

3. NIST SP 800-53A :: AC-8.1 (ii)

4. NIST SP 800-53 Revision 4 :: AC-8 a

5. CCI-000050: The information system retains the notification message or banner on the screen until users acknowledge the usage conditions and take explicit actions to log on to or further access

6. NIST SP 800-53 :: AC-8 b

7. NIST SP 800-53A :: AC-8.1 (iii)

8. NIST SP 800-53 Revision 4 :: AC-8 b

9. CCI-001384: The information system, for publicly accessible systems, displays system use information organization-defined conditions before granting further access

10. NIST SP 800-53 :: AC-8 c

11. NIST SP 800-53A :: AC-8.2 (i)

12. NIST SP 800-53 Revision 4 :: AC-8 c 1

13. CCI-001385: The information system, for publicly accessible systems, displays references, if any, to monitoring that are consistent with privacy accommodations for such systems that generally prohibit those activities

14. NIST SP 800-53 :: AC-8 c

15. NIST SP 800-53A :: AC-8.2 (ii)

16. NIST SP 800-53 Revision 4 :: AC-8 c 2

17. CCI-001386: The information system for publicly accessible systems displays references, if any, to recording that are consistent with privacy accommodations for such systems that generally prohibit those activities

18. NIST SP 800-53 :: AC-8 c

19. NIST SP 800-53A :: AC-8.2 (ii)

20. NIST SP 800-53 Revision 4 :: AC-8 c 2

21. CCI-001387: The information system for publicly accessible systems displays references, if any, to auditing that are consistent with privacy accommodations for such systems that generally prohibit those activities

22. NIST SP 800-53 :: AC-8 c

23. NIST SP 800-53A :: AC-8.2 (ii)

24. NIST SP 800-53 Revision 4 :: AC-8 c 2

25. CCI-001388: The information system, for publicly accessible systems, includes a description of the authorized uses of the system

26. NIST SP 800-53 :: AC-8 c

27. NIST SP 800-53A :: AC-8.2 (iii)

28. NIST SP 800-53 Revision 4 :: AC-8 c 3

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204580
Rule ID: SV-204580r603261_rule
STIG ID: RHEL-07-040170
Severity: CAT II
```

## 1.8 GNOME Display Manager

The GNOME Display Manager (GDM) is a program that manages graphical display servers and handles graphical user logins.

The system will need to be re-booted, or brought down to run level 3 and back to run level 5 for changes to the GDM configuration to take effect.

Note: If GDM is not installed on the system, this section can be skipped

<a id="rec-1-8-1"></a>

### 1.8.1 Ensure GDM login banner is configured (Manual)

*PDF pages 206-208*

> **Derived for automation** (not CIS text): STIG RHEL-07-010030

#### Profile Applicability

  STIG

#### Description

GDM is the GNOME Display Manager which handles graphical login for GNOME based systems.

#### Rationale

Warning messages inform users who are attempting to login to the system of their legal status regarding the system and must include the name of the organization that owns the system and any monitoring policies that are in place.

**Note:** If a graphical login is not required, it should be removed to reduce the attack surface of the system.

#### Audit

Verify that a file exists in `/etc/dconf/db/local.d/`: (This is typically `/etc/dconf/db/local.d/01-banner-message`) Run the following command:

```
find /etc/dconf/db/local.d/ -type f -exec grep 'banner-message-' {} \;
```

Ensure the output includes:

```
banner-message-enable=true
banner-message-text='<banner message>'
```

#### Remediation

Edit or create the file `/etc/dconf/profile/local` and add the following:

```
user-db:user
system-db:local
file-db:/usr/share/local/greeter-dconf-defaults
```

Edit or create the file `/etc/dconf/db/local.d/` and add the following: (This is typically `/etc/dconf/db/local.d/01-banner-message`)

```
[org/gnome/login-screen]
banner-message-enable=true
banner-message-text='<banner message>'
```

Example Banner Text: 'Authorized users only. All activity may be monitored and reported.' Run the following command to update the system databases:

```
# dconf update
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

#### Additional Information

Additional options and sections may appear in the `/etc/dconf/db/local.d/01-banner-``message` file.

If a different GUI login service is in use and required on the system, consult your documentation to disable displaying the last logged on user and apply an equivalent banner.

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204393
Rule ID: SV-204393r603261_rule
STIG ID: RHEL-07-010030
Severity: CAT II
```

<a id="rec-1-8-2"></a>

### 1.8.2 Ensure Standard Mandatory DoD Notice and Consent Banner displayed via a graphical user logon (Manual)

*PDF pages 209-212*

> **Derived for automation** (not CIS text): STIG RHEL-07-010040

#### Profile Applicability

  STIG

#### Description

The operating system must display the Standard Mandatory DoD Notice and Consent Banner before granting local access to the system via a graphical user logon.

#### Rationale

Display of a standardized and approved use notification before granting access to the Ubuntu operating system ensures privacy and security notification verbiage used is consistent with applicable federal laws, Executive Orders, directives, policies, regulations, standards, and guidance.

System use notifications are required only for access via logon interfaces with human users and are not required when such human interfaces do not exist.

The banner must be formatted in accordance with applicable DoD policy. Use the following verbiage for operating systems that can accommodate banners of 1300 characters:

```
"You are accessing a U.S. Government (USG) Information System (IS) that is provided for USG-authorized use only.

By using this IS (which includes any device attached to this IS), you consent to the following conditions:

-The USG routinely intercepts and monitors communications on this IS for purposes including, but not limited to, penetration testing, COMSEC monitoring, network operations and defense, personnel misconduct (PM), law enforcement (LE), and counterintelligence (CI) investigations.

-At any time, the USG may inspect and seize data stored on this IS.

-Communications using, or data stored on, this IS are not private, are subject to routine monitoring, interception, and search, and may be disclosed or used for any USG-authorized purpose.

-This IS includes security measures (e.g., authentication and access controls) to protect USG interests--not for your personal benefit or privacy.

-Notwithstanding the above, using this IS does not constitute consent to PM, LE or CI investigative searching or monitoring of the content of privileged communications, or work product, related to personal representation or services by attorneys, psychotherapists, or clergy, and their assistants. Such communications and work product are private and confidential. See User Agreement for details."
```

Use the following verbiage for operating systems that have severe limitations on the number of characters that can be displayed in the banner:

```
"I've read & consent to terms in IS user agreem't."
```

#### Audit

Verify the Ubuntu operating system displays the Standard Mandatory DoD Notice and Consent Banner before granting access to the operating system via a graphical user logon. **Note:** If the system does not have a graphical user interface installed, this requirement is Not Applicable. Verify the operating system displays the exact approved Standard Mandatory DoD Notice and Consent Banner text with the command:

```
# grep banner-message-text /etc/dconf/db/local.d/*
```

Output should read:

```
banner-message-text=
'You are accessing a U.S. Government (USG) Information System (IS) that is provided for USG-authorized use only.\nBy using this IS (which includes any device attached to this IS), you consent to the following conditions:\n-The USG routinely intercepts and monitors communications on this IS for purposes including, but not limited to, penetration testing, COMSEC monitoring, network operations and defense, personnel misconduct (PM), law enforcement (LE), and counterintelligence (CI) investigations.\n-At any time, the USG may inspect and seize data stored on this IS.\n-Communications using, or data stored on, this IS are not private, are subject to routine monitoring, interception, and search, and may be disclosed or used for any USG-authorized purpose.\n-This IS includes security measures (e.g., authentication and access controls) to protect USG interests--not for your personal benefit or privacy.\n-Notwithstanding the above, using this IS does not constitute consent to PM, LE or CI investigative searching or monitoring of the content of privileged communications, or work product, related to personal representation or services by attorneys, psychotherapists, or clergy, and their assistants. Such communications and work product are private and confidential. See User Agreement for details. '
```

**Note:** The "\n " characters are for formatting only. They will not be displayed on the Graphical User Interface. If the banner-message-text is missing, commented out, or does not match the Standard Mandatory DoD Notice and Consent Banner exactly, this is a finding.

#### Remediation

Configure the operating system to display the approved Standard Mandatory DoD Notice and Consent Banner before granting access to the system. Note: If the system does not have a Graphical User Interface installed, this requirement is Not Applicable. Create a database to contain the system-wide graphical user logon settings (if it does not already exist) with the following command:

```
# touch /etc/dconf/db/local.d/01-banner-message
```

Add the following line to the [org/gnome/login-screen] section of the "/etc/dconf/db/local.d/01-banner-message":

```
[org/gnome/login-screen]

banner-message-enable=true

banner-message-text='You are accessing a U.S. Government (USG) Information System (IS) that is provided for USG-authorized use only.\nBy using this IS (which includes any device attached to this IS), you consent to the following conditions:\n-The USG routinely intercepts and monitors communications on this IS for purposes including, but not limited to, penetration testing, COMSEC monitoring, network operations and defense, personnel misconduct (PM), law enforcement (LE), and counterintelligence (CI) investigations.\n-At any time, the USG may inspect and seize data stored on this IS.\n-Communications using, or data stored on, this IS are not private, are subject to routine monitoring, interception, and search, and may be disclosed or used for any USG-authorized purpose.\n-This IS includes security measures (e.g., authentication and access controls) to protect USG interests--not for your personal benefit or privacy.\n-Notwithstanding the above, using this IS does not constitute consent to PM, LE or CI investigative searching or monitoring of the content of privileged communications, or work product, related to personal representation or services by attorneys, psychotherapists, or clergy, and their assistants. Such communications and work product are private and confidential. See User Agreement for details. '
```

**Note:** The "\n " characters are for formatting only. They will not be displayed on the Graphical User Interface. Run the following command to update the database:

```
# dconf update
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204394
Rule ID: SV-204394r603261_rule
STIG ID: RHEL-07-010040
Severity: CAT II
```

<a id="rec-1-8-3"></a>

### 1.8.3 Ensure GDM session lock is enabled (Automated)

*PDF pages 213-214*

> **Derived for automation** (not CIS text): STIG RHEL-07-010060

#### Profile Applicability

  STIG

#### Description

The Red Hat Enterprise Linux operating system must enable a user session lock until that user re-establishes access using established identification and authentication procedures.

#### Rationale

A session lock is a temporary action taken when a user stops work and moves away from the immediate physical vicinity of the information system but does not want to log out because of the temporary nature of the absence.

The session lock is implemented at the point where session activity can be determined.

Regardless of where the session lock is determined and implemented, once invoked, the session lock must remain in place until the user re-authenticates. No other activity aside from re-authentication must unlock the system.

#### Audit

Run the following command to verify `lock-enabled=true`

```
# grep -i 'lock-enabled' /etc/dconf/db/*.d/*

lock-enabled=true
```

#### Remediation

Edit or create the file /etc/dconf/profile/gdm and add the following:

```
user-db:user
system-db:gdm
file-db:/usr/share/gdm/greeter-dconf-defaults
```

Edit or create a file in `/etc/dconf/db/gdm.d/` and add the following: _(This is typically `/etc/dconf/db/gdm.d/00-screensaver`)

```
[org/gnome/desktop/screensaver]
# Set this to true to lock the screen when the screensaver activates
lock-enabled=true
```

Run the following command to update the system databases:

```
# dconf update
```

Note: Users must log out and back in again before the system-wide settings take effect.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.3 Configure Automatic Session Locking on Enterprise Assets<br>Configure automatic session locking on enterprise assets after a defined period of inactivity. For general purpose operating systems, the period must not exceed 15 minutes. For mobile end-user devices, the period must not exceed 2 minutes. | ● | ● | ● |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204396
Rule ID: SV-204396r603261_rule
STIG ID: RHEL-07-010060
Severity: CAT II
```

<a id="rec-1-8-4"></a>

### 1.8.4 Ensure the graphical user Ctrl-Alt-Delete key sequence is disabled (Automated)

*PDF pages 215-216*

> **Derived for automation** (not CIS text): STIG RHEL-07-020231

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that the x86 Ctrl-Alt-Delete key sequence is disabled in the Graphical User Interface.

#### Rationale

A locally logged-on user who presses Ctrl-Alt-Delete, when at the console, can reboot the system. If accidentally pressed, as could happen in the case of a mixed OS environment, this can create the risk of short-term loss of availability of systems due to unintentional reboot. In the graphical environment, risk of unintentional reboot from the Ctrl-Alt-Delete sequence is reduced because the user will be prompted before any action is taken.

#### Audit

**Note:** If the operating system does not have a graphical user interface installed, this requirement is Not Applicable. Verify the operating system is not configured to reboot the system when Ctrl-Alt-Delete is pressed. Check that the ctrl-alt-del.target is masked and not active in the graphical user interface with the following command:

```
# grep logout /etc/dconf/db/local.d/*

logout=''
```

If "logout" is not set to use two single quotations, or is missing, this is a finding.

#### Remediation

Configure the system to disable the Ctrl-Alt-Delete sequence for the graphical user interface with the following command:

```
# touch /etc/dconf/db/local.d/00-disable-CAD
```

Add the setting to disable the Ctrl-Alt-Delete sequence for the graphical user interface:

```
[org/gnome/settings-daemon/plugins/media-keys]
logout=''
```

#### References

1. CCI: CCI-000366: The organization implements the security configuration settings.

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204456
Rule ID: SV-204456r603261_rule
STIG ID: RHEL-07-020231
Severity: CAT I
```

<a id="rec-1-8-5"></a>

### 1.8.5 Ensure users must authenticate users using MFA via a graphical user logon (Automated)

*PDF pages 217-218*

#### Profile Applicability

  STIG

#### Description

The operating system must uniquely identify and must authenticate users using multifactor authentication via a graphical user logon.

#### Rationale

To assure accountability and prevent unauthenticated access, users must be identified and authenticated to prevent potential misuse and compromise of the system.

Multifactor solutions that require devices separate from information systems gaining access include, for example, hardware tokens providing time-based or challenge-response authenticators and smart cards such as the U.S. Government Personal Identity Verification card and the DoD Common Access Card.

Satisfies: SRG-OS-000375-GPOS-00161,SRG-OS-000375-GPOS-00162

#### Audit

Verify the operating system uniquely identifies and authenticates users using multifactor authentication via a graphical user logon. Note: If the system does not have GNOME installed, this requirement is Not Applicable. Determine which profile the system database is using with the following command:

```
# grep system-db /etc/dconf/profile/user

system-db:local
```

**Note:** The example is using the database local for the system, so the path is "/etc/dconf/db/local.d". This path must be modified if a database other than local is being used.

```
# grep enable-smartcard-authentication /etc/dconf/db/local.d/*

enable-smartcard-authentication=true
```

If "enable-smartcard-authentication" is set to "false" or the keyword is missing, this is a finding.

#### Remediation

Configure the operating system to uniquely identify and authenticate users using multifactor authentication via a graphical user logon. **Note:** If the system does not have GNOME installed, this requirement is Not Applicable. Create a database to contain the system-wide screensaver settings (if it does not already exist) with the following command: **Note:** The example is using the database local for the system, so if the system is using another database in "/etc/dconf/profile/user", the file should be created under the appropriate subdirectory.

```
# touch /etc/dconf/db/local.d/00-defaults
```

Edit "[org/gnome/login-screen]" and add or update the following line:

```
enable-smartcard-authentication=true
```

Update the system databases:

```
# dconf update
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.5 Require MFA for Administrative Access<br>Require MFA for all administrative access accounts, where supported, on all enterprise assets, whether managed on-site or through a third-party provider. | ● | ● | ● |
| v7 | 16.3 Require Multi-factor Authentication<br>Require multi-factor authentication for all user accounts, on all systems, whether managed onsite or by a third-party provider. |  | ● | ● |

<a id="rec-1-8-6"></a>

### 1.8.6 Ensure GNOME Screensaver period of inactivity is configured (Automated)

*PDF pages 219-220*

> **Derived for automation** (not CIS text): STIG RHEL-07-010070

#### Profile Applicability

  STIG

#### Description

The operating system must initiate a screensaver after a 15-minute period of inactivity for graphical user interfaces.

#### Rationale

A session time-out lock with the screensaver is a temporary action taken when a user stops work and moves away from the immediate physical vicinity of the information system but does not log out because of the temporary nature of the absence. Rather than relying on the user to manually lock their operating system session prior to vacating the vicinity, operating systems need to be able to identify when a user's session has idled and take action to initiate the session lock.

The screensaver is implemented at the point where session activity can be determined and/or controlled.

#### Impact

Users must log out and back in again before the system-wide settings take effect.

#### Audit

Verify the operating system initiates a screensaver after a 15-minute period of inactivity for graphical user interfaces. The screen program must be installed to lock sessions on the console. Note: If the system does not have GNOME installed, this requirement is Not Applicable. Check to see if GNOME is configured to display a screensaver after a 15 minute delay with the following command:

```
# grep -i idle-delay /etc/dconf/db/local.d/*

idle-delay=uint32 900
```

If the `idle-delay` setting is missing or is not set to `900` or less, refer to the remediation procedure below.

#### Remediation

Configure the operating system to initiate a screensaver after a 15-minute period of inactivity for graphical user interfaces. Create a database to contain the system-wide screensaver settings (if it does not already exist) with the following command:

```
# touch /etc/dconf/db/local.d/00-screensaver
```

Edit `/etc/dconf/db/local.d/00-screensaver` and add or update the following lines: Set the lock time out to `900` seconds before the session is considered idle You must include the `uint32` along with the integer key values as shown.

```
[org/gnome/desktop/session]

idle-delay=uint32 900
```

Update the system databases:

```
# dconf update
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.3 Configure Automatic Session Locking on Enterprise Assets<br>Configure automatic session locking on enterprise assets after a defined period of inactivity. For general purpose operating systems, the period must not exceed 15 minutes. For mobile end-user devices, the period must not exceed 2 minutes. | ● | ● | ● |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204398
Rule ID: SV-204398r603261_rule
STIG ID: RHEL-07-010070
Severity: CAT II
```

<a id="rec-1-8-7"></a>

### 1.8.7 Ensure screensaver lock-enabled is set (Automated)

*PDF pages 221-223*

> **Derived for automation** (not CIS text): STIG RHEL-07-010062

#### Profile Applicability

  STIG

#### Description

The operating system must prevent a user from overriding the screensaver lock-enabled setting for the graphical user interface.

#### Rationale

A session lock is a temporary action taken when a user stops work and moves away from the immediate physical vicinity of the information system but does not want to log out because of the temporary nature of the absence.

The session lock is implemented at the point where session activity can be determined.

The ability to enable/disable a session lock is given to the user by default. Disabling the user’s ability to disengage the graphical user interface session lock provides the assurance that all sessions will lock after the specified period of time.

#### Audit

Verify the operating system prevents a user from overriding the screensaver lock-enabled setting for the graphical user interface. Note: If the system does not have GNOME installed, this requirement is Not Applicable. The screen program must be installed to lock sessions on the console. Determine which profile the system database is using with the following command:

```
# grep system-db /etc/dconf/profile/user

system-db:local
```

Check for the lock-enabled setting with the following command: Note: The example below is using the database `local` for the system, so the path is `/etc/dconf/db/local.d`. This path must be modified if a database other than `local` is being used.

```
# grep -i lock-enabled /etc/dconf/db/local.d/locks/*

/org/gnome/desktop/screensaver/lock-enabled
```

If the command does not return a result, refer to the remediation procedure below.

#### Remediation

Configure the operating system to prevent a user from overriding a screensaver lock after a 15-minute period of inactivity for graphical user interfaces. Create a database to contain the system-wide screensaver settings (if it does not already exist) with the following command: Note: The example below is using the database `local` for the system, so if the system is using another database in `/etc/dconf/profile/user`, the file should be created under the appropriate subdirectory.

```
# touch /etc/dconf/db/local.d/locks/session
```

Add the setting to lock the screensaver lock-enabled setting:

```
/org/gnome/desktop/screensaver/lock-enabled
```

#### References

1. CCI-000057: The information system initiates a session lock after the organization-defined time period of inactivity

2. NIST SP 800-53 :: AC-11 a

3. NIST SP 800-53A :: AC-11.1 (ii)

4. NIST SP 800-53 Revision 4 :: AC-11 a

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.3 Configure Automatic Session Locking on Enterprise Assets<br>Configure automatic session locking on enterprise assets after a defined period of inactivity. For general purpose operating systems, the period must not exceed 15 minutes. For mobile end-user devices, the period must not exceed 2 minutes. | ● | ● | ● |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-214937
Rule ID: SV-214937r603261_rule
STIG ID: RHEL-07-010062
Severity: CAT II
```

<a id="rec-1-8-8"></a>

### 1.8.8 Ensure overriding the screensaver lock-delay setting is prevented (Automated)

*PDF pages 224-226*

> **Derived for automation** (not CIS text): STIG RHEL-07-010081

#### Profile Applicability

  STIG

#### Description

The operating system must prevent a user from overriding the screensaver lock-delay setting for the graphical user interface.

#### Rationale

A session time-out lock is a temporary action taken when a user stops work and moves away from the immediate physical vicinity of the information system but does not log out because of the temporary nature of the absence. Rather than relying on the user to manually lock their operating system session prior to vacating the vicinity, operating systems need to be able to identify when a user's session has idled and take action to initiate the session lock.

The session lock is implemented at the point where session activity can be determined and/or controlled.

#### Audit

Verify the operating system prevents a user from overriding a screensaver lock after a 15-minute period of inactivity for graphical user interfaces. Note: If the system does not have GNOME installed, this requirement is Not Applicable. The screen program must be installed to lock sessions on the console. Determine which profile the system database is using with the following command:

```
# grep system-db /etc/dconf/profile/user

system-db:local
```

Check for the lock delay setting with the following command: Note: The example below is using the database `local` for the system, so the path is `/etc/dconf/db/local.d`. This path must be modified if a database other than `local` is being used.

```
# grep -i lock-delay /etc/dconf/db/local.d/locks/*

/org/gnome/desktop/screensaver/lock-delay
```

If the command does not return a result, refer to the remediation procedure below.

#### Remediation

Configure the operating system to prevent a user from overriding a screensaver lock after a 15-minute period of inactivity for graphical user interfaces. Create a database to contain the system-wide screensaver settings (if it does not already exist) with the following command: Note: The example below is using the database `local` for the system, so if the system is using another database in `/etc/dconf/profile/user`, the file should be created under the appropriate subdirectory.

```
# touch /etc/dconf/db/local.d/locks/session
```

Add the setting to lock the screensaver lock delay:

```
/org/gnome/desktop/screensaver/lock-delay
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.3 Configure Automatic Session Locking on Enterprise Assets<br>Configure automatic session locking on enterprise assets after a defined period of inactivity. For general purpose operating systems, the period must not exceed 15 minutes. For mobile end-user devices, the period must not exceed 2 minutes. | ● | ● | ● |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204399
Rule ID: SV-204399r603261_rule
STIG ID: RHEL-07-010081
Severity: CAT II
```

<a id="rec-1-8-9"></a>

### 1.8.9 Ensure session idle-delay settings is enforced (Automated)

*PDF pages 227-228*

> **Derived for automation** (not CIS text): STIG RHEL-07-010082

#### Profile Applicability

  STIG

#### Description

The operating system must prevent a user from overriding the session idle-delay setting for the graphical user interface.

#### Rationale

A session time-out lock is a temporary action taken when a user stops work and moves away from the immediate physical vicinity of the information system but does not log out because of the temporary nature of the absence. Rather than relying on the user to manually lock their operating system session prior to vacating the vicinity, operating systems need to be able to identify when a user's session has idled and take action to initiate the session lock.

The session lock is implemented at the point where session activity can be determined and/or controlled.

#### Audit

Verify the operating system prevents a user from overriding session idle delay after a 15-minute period of inactivity for graphical user interfaces. Note: If the system does not have GNOME installed, this requirement is Not Applicable. The screen program must be installed to lock sessions on the console. Determine which profile the system database is using with the following command:

```
# grep system-db /etc/dconf/profile/user

system-db:local
```

Check for the session idle delay setting with the following command: Note: The example below is using the database `local` for the system, so the path is `/etc/dconf/db/local.d`. This path must be modified if a database other than `local` is being used.

```
# grep -i idle-delay /etc/dconf/db/local.d/locks/*

/org/gnome/desktop/session/idle-delay
```

If the command does not return a result, refer to the remediation procedure below.

#### Remediation

Configure the operating system to prevent a user from overriding a session lock after a 15-minute period of inactivity for graphical user interfaces. Create a database to contain the system-wide screensaver settings (if it does not already exist) with the following command: Note: The example below is using the database `local` for the system, so if the system is using another database in `/etc/dconf/profile/user`, the file should be created under the appropriate subdirectory.

```
# touch /etc/dconf/db/local.d/locks/session
```

Add the setting to lock the session idle delay:

```
/org/gnome/desktop/session/idle-delay
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.3 Configure Automatic Session Locking on Enterprise Assets<br>Configure automatic session locking on enterprise assets after a defined period of inactivity. For general purpose operating systems, the period must not exceed 15 minutes. For mobile end-user devices, the period must not exceed 2 minutes. | ● | ● | ● |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204400
Rule ID: SV-204400r603261_rule
STIG ID: RHEL-07-010082
Severity: CAT II
```

<a id="rec-1-8-10"></a>

### 1.8.10 Ensure GNOME Idle activation is set (Automated)

*PDF pages 229-230*

> **Derived for automation** (not CIS text): STIG RHEL-07-010100

#### Profile Applicability

  STIG

#### Description

The operating system must initiate a session lock for the screensaver after a period of inactivity for graphical user interfaces. As part of this configuration idle activation has to be configured.

#### Rationale

A session time-out lock is a temporary action taken when a user stops work and moves away from the immediate physical vicinity of the information system but does not log out because of the temporary nature of the absence. Rather than relying on the user to manually lock their operating system session prior to vacating the vicinity, operating systems need to be able to identify when a user's session has idled and take action to initiate the session lock.

#### Impact

Users must log out and back in again before the system-wide settings take effect.

#### Audit

Verify the idle activation setting is configured correctly for GNOME so that when the operating system initiates a session lock after a 15-minute period of inactivity the screensaver is invoked. The screen program must be installed to lock sessions on the console. If it is installed, GNOME must be configured to enforce a session lock after a 15-minute delay. Check for the session lock settings with the following commands:

```
# grep -i idle-activation-enabled /etc/dconf/db/local.d/*

idle-activation-enabled=true
```

If `idle-activation-enabled` is not set to `true`, refer to the remediation procedure below.

#### Remediation

Configure the operating system to initiate a session lock after a 15-minute period of inactivity for graphical user interfaces. Create a database to contain the system-wide screensaver settings (if it does not already exist) with the following command:

```
# touch /etc/dconf/db/local.d/00-screensaver
```

Add the setting to enable screensaver locking after 15 minutes of inactivity:

```
[org/gnome/desktop/screensaver]

idle-activation-enabled=true
```

Update the system databases:

```
# dconf update
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.3 Configure Automatic Session Locking on Enterprise Assets<br>Configure automatic session locking on enterprise assets after a defined period of inactivity. For general purpose operating systems, the period must not exceed 15 minutes. For mobile end-user devices, the period must not exceed 2 minutes. | ● | ● | ● |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204402
Rule ID: SV-204402r603261_rule
STIG ID: RHEL-07-010100
Severity: CAT II
```

<a id="rec-1-8-11"></a>

### 1.8.11 Ensure the screensaver idle-activation-enabled setting (Automated)

*PDF pages 231-233*

> **Derived for automation** (not CIS text): STIG RHEL-07-010101

#### Profile Applicability

  STIG

#### Description

The operating system must prevent a user from overriding the screensaver idle-activation-enabled setting for the graphical user interface.

#### Rationale

A session lock is a temporary action taken when a user stops work and moves away from the immediate physical vicinity of the information system but does not want to log out because of the temporary nature of the absence.

The session lock is implemented at the point where session activity can be determined.

The ability to enable/disable a session lock is given to the user by default. Disabling the user's ability to disengage the graphical user interface session lock provides the assurance that all sessions will lock after the specified period of time.

#### Audit

Verify the operating system prevents a user from overriding the screensaver idle-activation-enabled setting for the graphical user interface. Note: If the system does not have GNOME installed, this requirement is Not Applicable. The screen program must be installed to lock sessions on the console. Determine which profile the system database is using with the following command:

```
# grep system-db /etc/dconf/profile/user

system-db:local
```

Check for the idle-activation-enabled setting with the following command: Note: The example below is using the database `local` for the system, so the path is `/etc/dconf/db/local.d`. This path must be modified if a database other than `local` is being used.

```
# grep -i idle-activation-enabled /etc/dconf/db/local.d/locks/*

/org/gnome/desktop/screensaver/idle-activation-enabled
```

If the command does not return a result, refer to the remediation procedure below.

#### Remediation

Configure the operating system to prevent a user from overriding a screensaver lock after a 15-minute period of inactivity for graphical user interfaces. Create a database to contain the system-wide screensaver settings (if it does not already exist) with the following command: Note: The example below is using the database `local` for the system, so if the system is using another database in `/etc/dconf/profile/user`, the file should be created under the appropriate subdirectory.

```
# touch /etc/dconf/db/local.d/locks/session
```

Add the setting to lock the screensaver idle-activation-enabled setting:

```
/org/gnome/desktop/screensaver/idle-activation-enabled
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.3 Configure Automatic Session Locking on Enterprise Assets<br>Configure automatic session locking on enterprise assets after a defined period of inactivity. For general purpose operating systems, the period must not exceed 15 minutes. For mobile end-user devices, the period must not exceed 2 minutes. | ● | ● | ● |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204403
Rule ID: SV-204403r603261_rule
STIG ID: RHEL-07-010101
Severity: CAT II
```

<a id="rec-1-8-12"></a>

### 1.8.12 Ensure GNOME Lock Delay is configured (Automated)

*PDF pages 234-235*

> **Derived for automation** (not CIS text): STIG RHEL-07-010110

#### Profile Applicability

  STIG

#### Description

The operating system must initiate a session lock for graphical user interfaces when the screensaver is activated. Please ensure the screensaver contains the lock delay system wide setting.

#### Rationale

A session time-out lock is a temporary action taken when a user stops work and moves away from the immediate physical vicinity of the information system but does not log out because of the temporary nature of the absence. Rather than relying on the user to manually lock their operating system session prior to vacating the vicinity, operating systems need to be able to identify when a user's session has idled and take action to initiate the session lock.

#### Impact

Users must log out and back in again before the system-wide settings take effect.

#### Audit

Verify the lock delay setting is included in the system wide screensaver setting for the operating system. Note: If the system does not have GNOME installed, this requirement is Not Applicable. The screen program must be installed to lock sessions on the console. If GNOME is installed, check to see a session lock occurs when the screensaver is activated with the following command:

```
# grep -i lock-delay /etc/dconf/db/local.d/*

lock-delay=uint32 5
```

If the `lock-delay` setting is missing, or is not set to `5` or less, and `uint32` is not included along with the integer key values as shown. Refer to the remediation procedure below.

#### Remediation

Configure the operating system to initiate a session lock for graphical user interfaces when a screensaver is activated. Create a database to contain the system-wide screensaver settings (if it does not already exist) with the following command:

```
# touch /etc/dconf/db/local.d/00-screensaver
```

Add the setting to enable session locking when a screensaver is activated: The `uint32` must be included along with the integer key values as shown.

```
[org/gnome/desktop/screensaver]

lock-delay=uint32 5
```

Update the system databases:

```
# dconf update
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.3 Configure Automatic Session Locking on Enterprise Assets<br>Configure automatic session locking on enterprise assets after a defined period of inactivity. For general purpose operating systems, the period must not exceed 15 minutes. For mobile end-user devices, the period must not exceed 2 minutes. | ● | ● | ● |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204404
Rule ID: SV-204404r603261_rule
STIG ID: RHEL-07-010110
Severity: CAT II
```

<a id="rec-1-8-13"></a>

### 1.8.13 Ensure automatic logon via GUI is not allowed (Automated)

*PDF pages 236-237*

> **Derived for automation** (not CIS text): STIG RHEL-07-010440

#### Profile Applicability

  STIG

#### Description

The operating system must not allow an unattended or automatic logon to the system via a graphical user interface.

#### Rationale

Failure to restrict system unattended or automatic logon to the system negatively impacts operating system security.

#### Audit

Verify the operating system does not allow an unattended or automatic logon to the system via a graphical user interface. Note: If the system does not have GNOME installed, this requirement is Not Applicable. Check for the value of the `AutomaticLoginEnable` in the `/etc/gdm/custom.conf` file with the following command:

```
# grep -i automaticloginenable /etc/gdm/custom.conf

AutomaticLoginEnable=false
```

If the value of `AutomaticLoginEnable` is not set to `false`, refer to the remediation procedure below.

#### Remediation

Configure the operating system to not allow an unattended or automatic logon to the system via a graphical user interface. Add or edit the line for the `AutomaticLoginEnable` parameter in the [daemon] section of the `/etc/gdm/custom.conf` file to `false`: Example: `vim /etc/gdm/custom.conf`

```
[daemon]
AutomaticLoginEnable=false
```

#### References

1. CCI: CCI-000366: The organization implements the security configuration settings.

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14- character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204432
Rule ID: SV-204432r603261_rule
STIG ID: RHEL-07-010440
Severity: CAT I
```

<a id="rec-1-8-14"></a>

### 1.8.14 Ensure unrestricted logon is not allowed (Automated)

*PDF pages 238-239*

> **Derived for automation** (not CIS text): STIG RHEL-07-010450

#### Profile Applicability

  STIG

#### Description

The operating system must not allow an unrestricted logon to the system.

#### Rationale

Failure to restrict system access to authenticated users negatively impacts operating system security.

#### Audit

Verify the operating system does not allow an unrestricted logon to the system via a graphical user interface. Note: If the system does not have GNOME installed, this requirement is Not Applicable. Check for the value of the `TimedLoginEnable` parameter in `/etc/gdm/custom.conf` file with the following command:

```
# grep -i timedloginenable /etc/gdm/custom.conf

TimedLoginEnable=false
```

If the value of `TimedLoginEnable` is not set to `false`, refer to the remediation procedure below.

#### Remediation

Configure the operating system to not allow an unrestricted account to log on to the system via a graphical user interface. Add or edit the line for the `TimedLoginEnable` parameter in the [daemon] section of the `/etc/gdm/custom.conf` file to `false`: Example: `vim /etc/gdm/custom.conf`

```
[daemon]
TimedLoginEnable=false
```

#### References

1. CCI: CCI-000366: The organization implements the security configuration settings.

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14- character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204433
Rule ID: SV-204433r603261_rule
STIG ID: RHEL-07-010450
Severity: CAT I
```

<a id="rec-1-8-15"></a>

### 1.8.15 Ensure graphical user interface automounter is disabled (Automated)

*PDF pages 240-243*

> **Derived for automation** (not CIS text): STIG RHEL-07-020111

#### Profile Applicability

  STIG

#### Description

The Linux operating system must disable the graphical user interface automounter unless required.

#### Rationale

Automatically mounting file systems permits easy introduction of unknown devices, thereby facilitating malicious activity.

Satisfies: SRG-OS-000114-GPOS-00059, SRG-OS-000378-GPOS-00163, SRG-OS-000480-GPOS-00227

#### Audit

**Note:** If the operating system does not have a graphical user interface installed, this requirement is Not Applicable. Verify the operating system disables the ability to automount devices in a graphical user interface. **Note:** The example below is using the database "local" for the system, so the path is "/etc/dconf/db/local.d". This path must be modified if a database other than "local" is being used. Check to see if automounter service is disabled with the following commands:

```
# cat /etc/dconf/db/local.d/00-No-Automount

[org/gnome/desktop/media-handling]

automount=false

automount-open=false

autorun-never=true
```

If the output does not match the example above, this is a finding.

```
# cat /etc/dconf/db/local.d/locks/00-No-Automount

/org/gnome/desktop/media-handling/automount

/org/gnome/desktop/media-handling/automount-open

/org/gnome/desktop/media-handling/autorun-never
```

If the output does not match the example, this is a finding.

#### Remediation

Configure the graphical user interface to disable the ability to automount devices. **Note:** The example below is using the database "local" for the system, so the path is "/etc/dconf/db/local.d". This path must be modified if a database other than "local" is being used. Create or edit the /etc/dconf/db/local.d/00-No-Automount file and add the following:

```
[org/gnome/desktop/media-handling]

automount=false

automount-open=false

autorun-never=true
```

Create or edit the /etc/dconf/db/local.d/locks/00-No-Automount file and add the following:

```
/org/gnome/desktop/media-handling/automount

/org/gnome/desktop/media-handling/automount-open

/org/gnome/desktop/media-handling/autorun-never
```

Run the following command to update the database:

```
# dconf update
```

#### References

1. CCI-000366: The organization implements the security configuration settings

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

5. CCI-000778: The information system uniquely identifies an organization defined list of specific and/or types of devices before establishing a local, remote, or network connection

6. NIST SP 800-53 :: IA-3

7. NIST SP 800-53A :: IA-3.1 (ii)

8. NIST SP 800-53 Revision 4 :: IA-3

9. CCI-001958: The information system authenticates an organization defined list of specific and/or types of devices before establishing a local, remote, or network connection

10. NIST SP 800-53 Revision 4 :: IA-3

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 10.3 Disable Autorun and Autoplay for Removable Media<br>Disable autorun and autoplay auto-execute functionality for removable media. | ● | ● | ● |
| v7 | 8.5 Configure Devices Not To Auto-run Content<br>Configure devices to not auto-run content from removable media. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-219059
Rule ID: SV-219059r603261_rule
STIG ID: RHEL-07-020111
Severity: CAT II
```

<a id="rec-1-9"></a>

### 1.9 Ensure updates, patches, and additional security software are installed (Manual)

*PDF pages 244-245*

> **Derived for automation** (not CIS text): packages update: yum; STIG RHEL-07-020260

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

#### Description

Periodically patches are released for included software either due to security flaws or to include additional functionality.

Note: Site policy may mandate a testing period before install onto production systems for available updates.

#### Rationale

Newer patches may contain security enhancements that would not be available through the latest full update. As a result, it is recommended that the latest software patches be used to take advantage of the latest functionality. As with any software installation, organizations need to determine if a given update meets their requirements and verify the compatibility and supportability of any additional software against the update revision that is selected.

#### Audit

Run the following command to verify there are no updates or patches to install.

```
# yum check-update
```

#### Remediation

Use your package manager to update all packages on the system according to site policy. The following command will install all available packages

```
# yum update
```

#### References

1. CCI: CCI-000366: The organization implements the security configuration settings.

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 7.3 Perform Automated Operating System Patch Management<br>Perform operating system updates on enterprise assets through automated patch management on a monthly, or more frequent, basis. | ● | ● | ● |
| v8 | 7.4 Perform Automated Application Patch Management<br>Perform application updates on enterprise assets through automated patch management on a monthly, or more frequent, basis. | ● | ● | ● |
| v7 | 3.4 Deploy Automated Operating System Patch Management Tools<br>Deploy automated software update tools in order to ensure that the operating systems are running the most recent security updates provided by the software vendor. | ● | ● | ● |
| v7 | 3.5 Deploy Automated Software Patch Management Tools<br>Deploy automated software update tools in order to ensure that third-party software on all systems is running the most recent security updates provided by the software vendor. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204459
Rule ID: SV-204459r603261_rule
STIG ID: RHEL-07-020260
Severity: CAT II
```

<a id="rec-1-10"></a>

### 1.10 Ensure required packages for multifactor authentication are installed (Automated)

*PDF pages 246-248*

> **Derived for automation** (not CIS text): packages install: esc pam_pkcs11; STIG RHEL-07-041001

#### Profile Applicability

  STIG

#### Description

The operating system must have the required packages for multifactor authentication installed.

#### Rationale

Using an authentication device, such as a CAC or token that is separate from the information system, ensures that even if the information system is compromised, that compromise will not affect credentials stored on the authentication device.

Multifactor solutions that require devices separate from information systems gaining access include, for example, hardware tokens providing time-based or challenge-response authenticators and smart cards such as the U.S. Government Personal Identity Verification card and the DoD Common Access Card.

A privileged account is defined as an information system account with authorizations of a privileged user.

Remote access is access to DoD nonpublic information systems by an authorized user (or an information system) communicating through an external, non-organization-controlled network. Remote access methods include, for example, dial-up, broadband, and wireless.

This requirement only applies to components where this is specific to the function of the device or has the concept of an organizational user (e.g., VPN, proxy capability). This does not apply to authentication for the purpose of configuring the device itself (management).

#### Audit

Verify the operating system has the packages required for multifactor authentication installed. Check for the presence of the packages required to support multifactor authentication with the following commands:

```
# yum list installed esc
esc-1.1.0-26.el7.noarch.rpm
# yum list installed pam_pkcs11
pam_pkcs11-0.6.2-14.el7.noarch.rpm
```

If the `esc` and `pam_pkcs11` packages are not installed, refer to the remediation procedure below.

#### Remediation

To configure the operating system to implement multifactor authentication by installing the required packages. Install the `esc` and `pam_pkcs11` packages on the system with the following command:

```
# yum install esc pam_pkcs11
```

#### References

1. CCI-001948: The information system implements multifactor authentication for remote access to privileged accounts such that one of the factors is provided by a device separate from the system gaining access

2. NIST SP 800-53 Revision 4 :: IA-2 (11)

3. CCI-001953: The information system accepts Personal Identity Verification (PIV) credentials

4. NIST SP 800-53 Revision 4 :: IA-2 (12)

5. CCI-001954: The information system electronically verifies Personal Identity Verification (PIV) credentials

6. NIST SP 800-53 Revision 4 :: IA-2 (12)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.5 Require MFA for Administrative Access<br>Require MFA for all administrative access accounts, where supported, on all enterprise assets, whether managed on-site or through a third-party provider. | ● | ● | ● |
| v7 | 16.3 Require Multi-factor Authentication<br>Require multi-factor authentication for all user accounts, on all systems, whether managed onsite or by a third-party provider. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204631
Rule ID: SV-204631r603261_rule
STIG ID: RHEL-07-041001
Severity: CAT II
```

<a id="rec-1-11"></a>

### 1.11 Ensure anti-virus is installed and running (Manual)

*PDF pages 249-250*

> **Derived for automation** (not CIS text): STIG RHEL-07-032000

#### Profile Applicability

  STIG

#### Description

The operating system must have virus scanning software installed.

#### Rationale

Virus scanning software can be used to protect a system from penetration from computer viruses and to limit their spread through intermediate systems.

The virus scanning software should be configured to perform scans dynamically on accessed files. If this capability is not available, the system must be configured to scan, at a minimum, all altered files on the system on a daily basis.

If the system processes inbound SMTP mail, the virus scanner must be configured to scan all received mail.

#### Audit

Verify an anti-virus solution is installed on the system. The anti-virus solution may be bundled with an approved host-based security solution. If virus scanning software is not installed, refer to the remediation procedure below.

#### Remediation

Install an antivirus solution on the system. Document which solution is installed on the system with the ISSO.

#### References

1. CCI-001668: The organization employs malicious code protection mechanisms at workstations, servers, or mobile computing devices on the network to detect and eradicate malicious code transported by electronic mail, electronic mail attachments, web accesses, removable media, or other common means or inserted through the exploitation of information system vulnerabilities

2. NIST SP 800-53 :: SI-3 a

3. NIST SP 800-53A :: SI-3.1 (ii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 10.1 Deploy and Maintain Anti-Malware Software<br>Deploy and maintain anti-malware software on all enterprise assets. | ● | ● | ● |
| v7 | 8.1 Utilize Centrally Managed Anti-malware Software<br>Utilize centrally managed anti-malware software to continuously monitor and defend each of the organization's workstations and servers. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-214801
Rule ID: SV-214801r603261_rule
STIG ID: RHEL-07-032000
Severity: CAT I
```

<a id="rec-1-12"></a>

### 1.12 Ensure host-based intrusion detection tool is used (Manual)

*PDF pages 251-252*

> **Derived for automation** (not CIS text): STIG RHEL-07-020019

#### Profile Applicability

  STIG

#### Description

The operating system must have a host-based intrusion detection tool installed.

#### Rationale

Adding host-based intrusion detection tools can provide the capability to automatically take actions in response to malicious behavior, which can provide additional agility in reacting to network threats. These tools also often include a reporting capability to provide network awareness of the system, which may not otherwise exist in an organization's systems management regime.

#### Audit

Ask if a host-based intrusion detection application is loaded on the system. Per `OPORD 16-``0080`, the preferred intrusion detection system is `McAfee HBSS` available through the U.S. Cyber Command (USCYBERCOM). If another host-based intrusion detection application is in use, such as `SELinux`, this must be documented and approved. Procedure: Examine the system to determine if the Host Intrusion Prevention System `(HIPS)` is installed:

```
# rpm -qa | grep MFEhiplsm
```

Verify that the `McAfee HIPS` module is active on the system:

```
# ps -ef | grep -i “hipclient”
```

<details><summary>Corrected copy (not CIS text): typographic quotes/dashes from the word processor replaced by ASCII</summary>

```
# ps -ef | grep -i "hipclient"
```

</details>

If the `MFEhiplsm` package is not installed, check for another intrusion detection system:

```
# find / -name <daemon name>
```

Where `<daemon name>` is the name of the primary application daemon to determine if the application is loaded on the system. Determine if the application is active on the system:

```
# ps -ef | grep -i <daemon name>
```

If the `MFEhiplsm` package is not installed and an alternate host-based intrusion detection application has not been documented for use, refer to the remediation procedure below. If no host-based intrusion detection system is installed and running on the system, refer to the remediation procedure below.

#### Remediation

Install and enable the latest `McAfee HIPS` package, available from USCYBERCOM. Note: If the system does not support the McAfee HIPS package, install and enable a supported intrusion detection system application and document its use with the Authorizing Official.

#### References

1. CCI-001263: The information system provides near real-time alerts when any of the organization defined list of compromise or potential compromise indicators occurs

2. NIST SP 800-53 :: SI-4 (5)

3. NIST SP 800-53A :: SI-4 (5).1 (ii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 10.1 Deploy and Maintain Anti-Malware Software<br>Deploy and maintain anti-malware software on all enterprise assets. | ● | ● | ● |
| v7 | 8.1 Utilize Centrally Managed Anti-malware Software<br>Utilize centrally managed anti-malware software to continuously monitor and defend each of the organization's workstations and servers. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-214800
Rule ID: SV-214800r754751_rule
STIG ID: RHEL-07-020019
Severity: CAT II
```
