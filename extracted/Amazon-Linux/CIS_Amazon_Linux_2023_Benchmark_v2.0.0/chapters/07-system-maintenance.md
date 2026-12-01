# CIS Amazon Linux 2023 Benchmark v2.0.0

[Back to index](../README.md)

## 7 System Maintenance

The Recommendations in this section are intended as maintenance and should be checked on a frequent basis to ensure system stability. Some findings, such as world-writable, unowned or unexpected SUID/SGID files, empty passwords, duplicate or orphaned user and group IDs or names, and misconfigured home directories or dot files, have no single quick remediation. They require investigation into the cause and the best fix, and may indicate an attempted breach of system security.

## 7.1 Configure system file and directory access

The Recommendations in this subsection configure access to the critical account-database and system files: the user/group databases (`/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`) and their backups, the valid-login-shells list (`/etc/shells`), and the password-history store (`/etc/security/opasswd`); they also cover locating world-writable, unowned/ungrouped, and SUID/SGID files. The backup copies (the `-`-suffixed files and `opasswd.old`) are written by account-management tools and may not be present on every system; where such a file does not exist, the corresponding recommendation is not applicable. On Amazon Linux 2023 the account files are installed by the `setup` package and `/etc/security/opasswd` by the `pam` package.

<a id="rec-7-1-1"></a>

### 7.1.1 Ensure access to /etc/passwd is configured (Automated)

*PDF pages 1009-1010*

> **Derived for automation** (not CIS text): /etc/passwd mode=u-x,go-wx; /etc/passwd owner=root group=root

#### Profile Applicability

- Level 1 - Server

#### Description

The `/etc/passwd` file contains user account information that is used by many system utilities and therefore must be readable for these utilities to operate.

#### Rationale

It is critical to ensure that the `/etc/passwd` file is protected from unauthorized write access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.

#### Audit

Run the following command to verify that access to `/etc/passwd` is configured (mode `0644` or more restrictive, owned by `root:root`):

```
# stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/passwd
```

The following should be returned:

```
Access: (0644/-rw-r--r--)  Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

Run the following commands to remove excess permissions, set owner, and set group on `/etc/passwd`:

```
# chmod u-x,go-wx /etc/passwd
# chown root:root /etc/passwd
```

#### Default Value

The `setup` package installs `/etc/passwd` with mode `0644`, owned by `root:root`.

#### References

1. NIST SP 800-53:rev5:AC-3

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-7-1-2"></a>

### 7.1.2 Ensure access to /etc/passwd- is configured (Automated)

*PDF pages 1011-1012*

> **Derived for automation** (not CIS text): /etc/passwd- mode=u-x,go-wx; /etc/passwd- owner=root group=root

#### Profile Applicability

- Level 1 - Server

#### Description

The `/etc/passwd-` file contains backup user account information.

#### Rationale

It is critical to ensure that the `/etc/passwd-` file is protected from unauthorized access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.

#### Audit

Run the following command to verify that access to `/etc/passwd-` is configured. `/etc/passwd-` is a backup written by account-management tools and may not exist:

```
# [ -e /etc/passwd- ] && stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/passwd-
```

If the file exists, the following should be returned; if it does not exist, nothing is returned and the recommendation is not applicable:

```
Access: (0644/-rw-r--r--)  Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

Run the following commands to remove excess permissions, set owner, and set group on `/etc/passwd-`:

```
# chmod u-x,go-wx /etc/passwd-
# chown root:root /etc/passwd-
```

#### Default Value

On a default system `/etc/passwd-` is present with mode `0644`, owned by `root:root`.

#### References

1. NIST SP 800-53:rev5:AC-3

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-7-1-3"></a>

### 7.1.3 Ensure access to /etc/group is configured (Automated)

*PDF pages 1013-1014*

> **Derived for automation** (not CIS text): /etc/group mode=u-x,go-wx; /etc/group owner=root group=root

#### Profile Applicability

- Level 1 - Server

#### Description

The `/etc/group` file contains a list of all the valid groups defined in the system.

#### Rationale

The `/etc/group` file needs to be protected from unauthorized changes by non-privileged users, but needs to be readable as this information is used with many non-privileged programs.

#### Audit

Run the following command to verify that access to `/etc/group` is configured (mode `0644` or more restrictive, owned by `root:root`):

```
# stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/group
```

The following should be returned:

```
Access: (0644/-rw-r--r--)  Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

Run the following commands to remove excess permissions, set owner, and set group on `/etc/group`:

```
# chmod u-x,go-wx /etc/group
# chown root:root /etc/group
```

#### Default Value

The `setup` package installs `/etc/group` with mode `0644`, owned by `root:root`.

#### References

1. NIST SP 800-53:rev5:CM-5

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-7-1-4"></a>

### 7.1.4 Ensure access to /etc/group- is configured (Automated)

*PDF pages 1015-1016*

> **Derived for automation** (not CIS text): /etc/group- mode=u-x,go-wx; /etc/group- owner=root group=root

#### Profile Applicability

- Level 1 - Server

#### Description

The `/etc/group-` file contains a backup list of all the valid groups defined in the system.

#### Rationale

It is critical to ensure that the `/etc/group-` file is protected from unauthorized access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.

#### Audit

Run the following command to verify that access to `/etc/group-` is configured. `/etc/group-` is a backup written by account-management tools and may not exist:

```
# [ -e /etc/group- ] && stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/group-
```

If the file exists, the following should be returned; if it does not exist, nothing is returned and the recommendation is not applicable:

```
Access: (0644/-rw-r--r--)  Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

Run the following commands to remove excess permissions, set owner, and set group on `/etc/group-`:

```
# chmod u-x,go-wx /etc/group-
# chown root:root /etc/group-
```

#### Default Value

On a default system `/etc/group-` is present with mode `0644`, owned by `root:root`.

#### References

1. NIST SP 800-53:rev5:AC-3

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-7-1-5"></a>

### 7.1.5 Ensure access to /etc/shadow is configured (Automated)

*PDF pages 1017-1018*

> **Derived for automation** (not CIS text): /etc/shadow owner=root group=root; /etc/shadow mode=0000

#### Profile Applicability

- Level 1 - Server

#### Description

The `/etc/shadow` file is used to store the information about user accounts that is critical to the security of those accounts, such as the hashed password and other security information.

#### Rationale

If attackers can gain read access to the `/etc/shadow` file, they can easily run a password cracking program against the hashed password to break it. Other security information that is stored in the `/etc/shadow` file (such as expiration) could also be useful to subvert the user accounts.

#### Audit

Run the following command to verify that access to `/etc/shadow` is configured (mode `0000`, owned by `root:root`):

```
# stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/shadow
```

The following should be returned:

```
Access: (0/----------)  Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

Run the following commands to set mode, owner, and group on `/etc/shadow`:

```
# chown root:root /etc/shadow
# chmod 0000 /etc/shadow
```

#### Default Value

The `setup` package installs `/etc/shadow` with mode `0000`, owned by `root:root`.

#### References

1. NIST SP 800-53:rev5:IA-5 g

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-7-1-6"></a>

### 7.1.6 Ensure access to /etc/shadow- is configured (Automated)

*PDF pages 1019-1020*

> **Derived for automation** (not CIS text): /etc/shadow- owner=root group=root; /etc/shadow- mode=0000

#### Profile Applicability

- Level 1 - Server

#### Description

The `/etc/shadow-` file is used to store backup information about user accounts that is critical to the security of those accounts, such as the hashed password and other security information.

#### Rationale

It is critical to ensure that the `/etc/shadow-` file is protected from unauthorized access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.

#### Audit

Run the following command to verify that access to `/etc/shadow-` is configured. `/etc/shadow-` is a backup written by account-management tools and may not exist:

```
# [ -e /etc/shadow- ] && stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/shadow-
```

If the file exists, the following should be returned; if it does not exist, nothing is returned and the recommendation is not applicable:

```
Access: (0/----------)  Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

Run the following commands to set mode, owner, and group on `/etc/shadow-`:

```
# chown root:root /etc/shadow-
# chmod 0000 /etc/shadow-
```

#### Default Value

On a default system `/etc/shadow-` is present with mode `0000`, owned by `root:root`.

#### References

1. NIST SP 800-53:rev5:AC-3

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-7-1-7"></a>

### 7.1.7 Ensure access to /etc/gshadow is configured (Automated)

*PDF pages 1021-1022*

> **Derived for automation** (not CIS text): /etc/gshadow owner=root group=root; /etc/gshadow mode=0000

#### Profile Applicability

- Level 1 - Server

#### Description

The `/etc/gshadow` file is used to store the information about groups that is critical to the security of those accounts, such as the hashed password and other security information.

#### Rationale

If attackers can gain read access to the `/etc/gshadow` file, they can easily run a password cracking program against the hashed password to break it. Other security information that is stored in the `/etc/gshadow` file (such as group administrators) could also be useful to subvert the group.

#### Audit

Run the following command to verify that access to `/etc/gshadow` is configured (mode `0000`, owned by `root:root`):

```
# stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/gshadow
```

The following should be returned:

```
Access: (0/----------)  Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

Run the following commands to set mode, owner, and group on `/etc/gshadow`:

```
# chown root:root /etc/gshadow
# chmod 0000 /etc/gshadow
```

#### Default Value

The `setup` package installs `/etc/gshadow` with mode `0000`, owned by `root:root`.

#### References

1. NIST SP 800-53:rev5:IA-5 g

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-7-1-8"></a>

### 7.1.8 Ensure access to /etc/gshadow- is configured (Automated)

*PDF pages 1023-1024*

> **Derived for automation** (not CIS text): /etc/gshadow- owner=root group=root; /etc/gshadow- mode=0000

#### Profile Applicability

- Level 1 - Server

#### Description

The `/etc/gshadow-` file is used to store backup information about groups that is critical to the security of those accounts, such as the hashed password and other security information.

#### Rationale

It is critical to ensure that the `/etc/gshadow-` file is protected from unauthorized access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.

#### Audit

Run the following command to verify that access to `/etc/gshadow-` is configured. `/etc/gshadow-` is a backup written by account-management tools and may not exist:

```
# [ -e /etc/gshadow- ] && stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid:
( %g/ %G)' /etc/gshadow-
```

If the file exists, the following should be returned; if it does not exist, nothing is returned and the recommendation is not applicable:

```
Access: (0/----------)  Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

Run the following commands to set mode, owner, and group on `/etc/gshadow-`:

```
# chown root:root /etc/gshadow-
# chmod 0000 /etc/gshadow-
```

#### Default Value

On a default system `/etc/gshadow-` is present with mode `0000`, owned by `root:root`.

#### References

1. NIST SP 800-53:rev5:IA-5 (6)

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-7-1-9"></a>

### 7.1.9 Ensure access to /etc/shells is configured (Automated)

*PDF pages 1025-1026*

> **Derived for automation** (not CIS text): /etc/shells mode=u-x,go-wx; /etc/shells owner=root group=root

#### Profile Applicability

- Level 1 - Server

#### Description

`/etc/shells` is a text file which contains the full pathnames of valid login shells. This file is consulted by `chsh` and available to be queried by other programs.

#### Rationale

It is critical to ensure that the `/etc/shells` file is protected from unauthorized access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.

#### Audit

Run the following command to verify that access to `/etc/shells` is configured (mode `0644` or more restrictive, owned by `root:root`):

```
# stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/shells
```

The following should be returned:

```
Access: (0644/-rw-r--r--)  Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

Run the following commands to remove excess permissions, set owner, and set group on `/etc/shells`:

```
# chmod u-x,go-wx /etc/shells
# chown root:root /etc/shells
```

#### Default Value

The `setup` package installs `/etc/shells` with mode `0644`, owned by `root:root`.

#### References

1. NIST SP 800-53:rev5:AC-3

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-7-1-10"></a>

### 7.1.10 Ensure access to /etc/security/opasswd is configured (Automated)

*PDF pages 1027-1028*

> **Derived for automation** (not CIS text): /etc/security/opasswd mode=u-x,go-rwx; /etc/security/opasswd owner=root group=root; /etc/security/opasswd.old mode=u-x,go-rwx

#### Profile Applicability

- Level 1 - Server

#### Description

`/etc/security/opasswd` and its backup `/etc/security/opasswd.old` hold users' previous passwords if `pam_unix` or `pam_pwhistory` is in use on the system.

#### Rationale

It is critical to ensure that `/etc/security/opasswd` is protected from unauthorized access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.

#### Audit

Run the following commands to verify `/etc/security/opasswd` and `/etc/security/opasswd.old` are mode `0600` or more restrictive, `Uid` is `0/root` and `Gid` is `0/root` if they exist.

1. Run the following command for `/etc/security/opasswd`:

```
# [ -e "/etc/security/opasswd" ] && stat -Lc '%n Access: (%#a/%A)  Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/security/opasswd
```

If the file exists, the following should be returned; if it does not exist, nothing is returned:

```
/etc/security/opasswd Access: (0600/-rw-------)  Uid: ( 0/ root) Gid: ( 0/ root)
```

2. Run the following command for `/etc/security/opasswd.old`:

```
# [ -e "/etc/security/opasswd.old" ] && stat -Lc '%n Access: (%#a/%A)  Uid:
( %u/ %U) Gid: ( %g/ %G)' /etc/security/opasswd.old
```

If the file exists, the following should be returned; if it does not exist, nothing is returned:

```
/etc/security/opasswd.old Access: (0600/-rw-------)  Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

Run the following commands to remove excess permissions, set owner, and set group on `/etc/security/opasswd` and `/etc/security/opasswd.old` if they exist:

```
# [ -e "/etc/security/opasswd" ] && chmod u-x,go-rwx /etc/security/opasswd
# [ -e "/etc/security/opasswd" ] && chown root:root /etc/security/opasswd
# [ -e "/etc/security/opasswd.old" ] && chmod u-x,go-rwx /etc/security/opasswd.old
# [ -e "/etc/security/opasswd.old" ] && chown root:root /etc/security/opasswd.old
```

#### Default Value

The `pam` package installs `/etc/security/opasswd` with mode `0600`, owned by `root:root`; `/etc/security/opasswd.old` does not exist by default.

#### References

1. NIST SP 800-53:rev5:IA-5 g

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-7-1-11"></a>

### 7.1.11 Ensure world writable files and directories are secured (Automated)

*PDF pages 1029-1032*

#### Profile Applicability

- Level 1 - Server

#### Description

World writable files are the least secure. Data in world-writable files can be modified and compromised by any user on the system. World writable files may also indicate an incorrectly written script or program that could potentially be the cause of a larger compromise to the system's integrity. See the `chmod(2)` man page for more information.

Setting the sticky bit on world writable directories prevents users from deleting or renaming files in that directory that are not owned by them.

#### Rationale

Data in world-writable files can be modified and compromised by any user on the system. World writable files may also indicate an incorrectly written script or program that could potentially be the cause of a larger compromise to the system's integrity.

This feature prevents the ability to delete or rename files in world writable directories (such as `/tmp`) that are owned by another user.

#### Impact

Removing write access from world-writable files, or adding the sticky bit to world-writable directories, can break applications that depend on that access; consult vendor documentation before applying.

#### Audit

Run the following script to list any world-writable files and any world-writable directories that do not have the sticky bit set:

```
#!/usr/bin/env bash

{
   a_path=(-path "*/containers/storage/*" -o -path "*/containerd/*" -o -path "*/kubelet/*" -o -path "*/docker/*" -o -path "/sys/*" -o -path "/snap/*" -o -path "/boot/efi/*")
   while IFS= read -r l_mount; do
      find "$l_mount" -mount -xdev \( "${a_path[@]}" \) -prune -o \
         \( \( -type f -perm -0002 \) -o \( -type d -perm -0002 ! -perm -1000 \) \) \
         -printf '%y %p\n' 2>/dev/null
   done < <(findmnt -Dkerno fstype,target | awk '($1 !~ /^[[:space:]]*(nfs|proc|cifs|smb|vfat|iso9660|efivarfs|selinuxfs|ncpfs)/ && $2 !~ /^(\/run|\/tmp|\/var\/tmp)(\/|$)/){print $2}')
}
```

Nothing should be returned (each result is tagged `f` = file or `d` = directory).

**Note:** On systems with many files and directories this may run for some time.

#### Remediation

- World Writable Files:

- It is recommended that write access is removed from `other` with the command `chmod o-w <filename>`, but always consult relevant vendor documentation to avoid breaking any application dependencies on a given file.

- World Writable Directories:

- Set the sticky bit on all world writable directories with the command `chmod` `a+t <directory_name>`.

Run the following script to:

- Remove other write permission from any world writable files.

- Add the sticky bit to all world writable directories.

```
#!/usr/bin/env bash

{
   l_smask='01000' a_file=() a_dir=()
   a_path=(-path "*/containers/storage/*" -o -path "*/containerd/*" -o -path "*/kubelet/*" -o -path "*/docker/*" -o -path "/sys/*" -o -path "/snap/*" -o -path "/boot/efi/*")
   l_exclude="nfs|proc|cifs|smb|vfat|iso9660|efivarfs|selinuxfs|ncpfs"
   l_exclude2="\/run|\/tmp|\/var\/tmp"
   while IFS= read -r l_mount; do
      while IFS= read -r -d $'\0' l_file; do
         l_mode="$(stat -Lc '%#a' "$l_file" 2>/dev/null)"
         if [ -f "$l_file" ]; then # Remove excess permissions from WW files
            printf '%s\n' "" " - File: \"$l_file\" is mode: \"$l_mode\"" \
            "  - removing write permission on \"$l_file\" from \"other\""
            chmod o-w "$l_file"
         fi
         if [ -d "$l_file" ]; then # Add sticky bit
            if [ ! $(( $l_mode & $l_smask )) -gt 0 ]; then
               printf '%s\n' "" " - Directory: \"$l_file\" is mode: \"$l_mode\"" \
               "    and doesn't have the sticky bit set" \
               "  - Adding the sticky bit"
               chmod a+t "$l_file"
            fi
         fi
      done < <(find "$l_mount" -mount -xdev \( "${a_path[@]}" \) \
      -prune -o \( -type f -o -type d \) -perm -0002 -print0 2> /dev/null)
   done < <(findmnt -Dkerno fstype,target | \
   awk '($1 !~ /^[[:space:]]*('"$l_exclude"')/ && $2 !~ /^('"$l_exclude2"')(\/|$)/){print $2}')
}
```

#### Default Value

No world-writable files, and no world-writable directories without the sticky bit, exist on a default system.

#### References

1. NIST SP 800-53:rev5:AC-3

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-7-1-12"></a>

### 7.1.12 Ensure no files or directories without an owner and a group exist (Automated)

*PDF pages 1033-1034*

#### Profile Applicability

- Level 1 - Server

#### Description

Administrators may delete users or groups from the system and neglect to remove all files and/or directories owned by those users or groups.

#### Rationale

A new user or group who is assigned a deleted user's user ID or group ID may then end up "owning" a deleted user or group's files, and thus have more access on the system than was intended.

#### Audit

Run the following script to list any files or directories that have no owner or no group:

```
#!/usr/bin/env bash

{
   a_path=(-path "*/containers/storage/*" -o -path "*/containerd/*" -o -path "*/kubelet/*" -o -path "*/docker/*" -o -path "/sys/*" -o -path "/snap/*" -o -path "/boot/efi/*")
   while IFS= read -r l_mount; do
      find "$l_mount" -mount -xdev \( "${a_path[@]}" \) -prune -o \
         \( -type f -o -type d \) \( -nouser -o -nogroup \) -printf '%u %g %p\n' 2>/dev/null
   done < <(findmnt -Dkerno fstype,target | awk '($1 !~ /^[[:space:]]*(nfs|proc|cifs|smb|vfat|iso9660|efivarfs|selinuxfs|ncpfs)/ && $2 !~ /^(\/run|\/tmp|\/var\/tmp)(\/|$)/){print $2}')
}
```

Nothing should be returned. Each line is `<owner> <group> <path>`; a numeric owner or group indicates no matching user/group exists. Any path returned is unowned and/or ungrouped and should be investigated.

**Note:** On systems with many files and directories this may run for some time.

#### Remediation

Remove or set ownership and group ownership of these files and/or directories to an active user on the system as appropriate.

#### Default Value

No unowned or ungrouped files or directories exist on a default system.

#### References

1. NIST SP 800-53:rev5:AC-3

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-7-1-13"></a>

### 7.1.13 Ensure SUID and SGID files are reviewed (Manual)

*PDF pages 1035-1036*

#### Profile Applicability

- Level 1 - Server

#### Description

The owner of a file can set the file's permissions to run with the owner's or group's permissions, even if the user running the program is not the owner or a member of the group. The most common reason for a SUID or SGID program is to enable users to perform functions (such as changing their password) that require root privileges.

#### Rationale

There are valid reasons for SUID and SGID programs, but it is important to identify and review such programs to ensure they are legitimate. Review the files returned by the action in the audit section and check whether system binaries have a different checksum from the one recorded by their package. This is an indication that the binary may have been replaced.

#### Audit

Run the following script to list all SUID and SGID files on local filesystems:

```
#!/usr/bin/env bash

{
   while IFS= read -r l_mount; do
      find "$l_mount" -xdev -type f \( -perm -4000 -o -perm -2000 \) -printf
'%M %p\n' 2>/dev/null
   done < <(findmnt -Dkerno fstype,target,options | awk '($1 !~ /^[[:space:]]*(nfs|proc|smb|vfat|iso9660|efivarfs|selinuxfs)/ && $2 !~ /^\/run\/user\// && $3 !~ /noexec/ && $3 !~ /nosuid/){print $2}')
}
```

Each line is `<mode> <path>`: an `s` in the owner-execute position is SUID (`-rwsr-xr-``x`), and an `s` in the group-execute position is SGID (`-rwxr-sr-x`). Review each file returned and confirm it is an expected SUID/SGID program and that its integrity is intact; for example, verify the binary against its owning package with `rpm -Vf` `<file>`. Investigate any unexpected entry.

**Note:** On systems with many files this may run for some time.

#### Remediation

Ensure that no rogue SUID or SGID programs have been introduced into the system. Review the files returned by the action in the Audit section and confirm the integrity of these binaries.

#### References

1. NIST SP 800-53:rev5:SI-7 a

2. NIST CSF 2.0: DE.CM-09

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 2.3 Address Unauthorized Software<br>Ensure that unauthorized software is either removed from use on enterprise assets or receives a documented exception. Review monthly, or more frequently. | ● | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |

## 7.2 Local User and Group Settings

The Recommendations in this subsection cover the integrity of the local user and group account databases: that passwords are shadowed and no account has an empty password field, that every group referenced in the user database is defined, that user and group IDs and names are unique, and that local interactive users' home directories and dot files are correctly owned and access-restricted. All accounts must have a password or be locked to prevent use by an unauthorized user. Although `useradd` and `groupadd` prevent duplicate IDs and names, manual edits to `/etc/passwd` or `/etc/group` can introduce them.

**Note:** The recommendations in this section check local users and groups. Any users or groups from other sources, such as LDAP, are not audited; in a domain environment, similar checks should be performed against domain users and groups.

<a id="rec-7-2-1"></a>

### 7.2.1 Ensure accounts in /etc/passwd use shadowed passwords (Automated)

*PDF pages 1038-1039*

#### Profile Applicability

- Level 1 - Server

#### Description

Local accounts can use shadowed passwords. With shadowed passwords, the passwords are saved in shadow password file, `/etc/shadow`, encrypted by a salted one-way hash. Accounts with a shadowed password have an `x` in the second field in `/etc/passwd`.

#### Rationale

The `/etc/passwd` file also contains information like user ID's and group ID's that are used by many system programs. Therefore, the `/etc/passwd` file must remain world readable. In spite of encoding the password with a randomly-generated one-way hash function, an attacker could still break the system if they got access to the `/etc/passwd` file. This can be mitigated by using shadowed passwords, thus moving the passwords in the `/etc/passwd` file to `/etc/shadow`. The `/etc/shadow` file is set so only root will be able to read and write. This helps mitigate the risk of an attacker gaining access to the encoded passwords with which to perform a dictionary attack.

**Note:** A user account with an empty second field in `/etc/passwd` allows the account to be logged into by providing only the username.

#### Audit

Run the following command and verify that no output is returned:

```
# awk -F: '($2 != "x" ) { print "User: \"" $1 "\" is not set to shadowed passwords "}' /etc/passwd
```

#### Remediation

Run the following command to set accounts to use shadowed passwords and migrate passwords in `/etc/passwd` to `/etc/shadow`:

```
# pwconv
```

#### Default Value

All accounts in `/etc/passwd` use shadowed passwords (`x` in the second field).

#### References

1. NIST SP 800-53:rev5:IA-5 g

2. NIST CSF 2.0: PR.AA-01

3. PWCONV(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-7-2-2"></a>

### 7.2.2 Ensure /etc/shadow password fields are not empty (Automated)

*PDF pages 1040-1041*

#### Profile Applicability

- Level 1 - Server

#### Description

An account with an empty password field means that anybody may log in as that user without providing a password.

#### Rationale

All accounts must have passwords or be locked to prevent the account from being used by an unauthorized user.

#### Audit

Run the following command and verify that no output is returned:

```
# awk -F: '($2 == "" ) { print $1 " does not have a password "}' /etc/shadow
```

#### Remediation

If any accounts in the `/etc/shadow` file do not have a password, run the following command to lock the account until it can be determined why it does not have a password:

```
# passwd -l <username>
```

Also, check to see if the account is logged in and investigate what it is being used for to determine if it needs to be forced off.

#### Default Value

No account has an empty password field; `root` and the system accounts are locked.

#### References

1. NIST SP 800-53:rev5:IA-2

2. NIST CSF 2.0: PR.AA-03

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-7-2-3"></a>

### 7.2.3 Ensure all groups in /etc/passwd exist in /etc/group (Automated)

*PDF pages 1042-1043*

#### Profile Applicability

- Level 1 - Server

#### Description

Over time, system administration errors and changes can lead to groups being defined in `/etc/passwd` but not in `/etc/group`.

#### Rationale

Groups defined in the `/etc/passwd` file but not in the `/etc/group` file pose a threat to system security since group permissions are not properly managed.

#### Audit

Run the following script to verify all GIDs in `/etc/passwd` exist in `/etc/group`:

```
#!/usr/bin/env bash

{
   a_passwd_group_gid=("$(awk -F: '{print $4}' /etc/passwd | sort -u)")
   a_group_gid=("$(awk -F: '{print $3}' /etc/group | sort -u)")
   a_passwd_group_diff=("$(printf '%s\n' "${a_group_gid[@]}" "${a_passwd_group_gid[@]}" | sort | uniq -u)")
   while IFS= read -r l_gid; do
      awk -F: '($4 == '"$l_gid"') {print "  - User: \"" $1 "\" has GID: \"" $4 "\" which does not exist in /etc/group" }' /etc/passwd
   done < <(printf '%s\n' "${a_passwd_group_gid[@]}" "${a_passwd_group_diff[@]}" | sort | uniq -D | uniq)
   unset a_passwd_group_gid; unset a_group_gid; unset a_passwd_group_diff
}
```

Nothing should be returned.

#### Remediation

Based on the Audit Procedure output, for each local interactive user whose primary group ID (the fourth field of the user's `/etc/passwd` entry) has no matching group in `/etc/group`, follow local site policy and perform one of the following:

- If the group is legitimate and should exist, create it with the reported GID:

```
# groupadd -g <GID> <groupname>
```

- If the user should instead belong to an existing group, change the user's primary group to a valid one:

```
# usermod -g <groupname> <username>
```

#### Default Value

Every primary GID in `/etc/passwd` exists in `/etc/group` on a default system.

#### References

1. NIST SP 800-53:rev5:AC-2 d

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-7-2-4"></a>

### 7.2.4 Ensure no duplicate UIDs exist (Automated)

*PDF pages 1044-1045*

#### Profile Applicability

- Level 1 - Server

#### Description

Although the `useradd` program will not let you create a duplicate User ID (UID), it is possible for an administrator to manually edit the `/etc/passwd` file and change the UID field.

#### Rationale

Users must be assigned unique UIDs for accountability and to ensure appropriate access protections.

#### Audit

Run the following script to list any duplicate UIDs:

```
#!/usr/bin/env bash

{
  while read -r l_count l_uid; do
    if [ "$l_count" -gt 1 ]; then
      echo -e "Duplicate UID: \"$l_uid\" Users: \"$(awk -F: '($3 == n) { print
$1 }' n=$l_uid /etc/passwd | xargs)\""
    fi
  done < <(cut -f3 -d":" /etc/passwd | sort -n | uniq -c)
}
```

Nothing should be returned.

#### Remediation

Based on the Audit Procedure output, for each UID shared by more than one account, keep the UID on the correct account and assign a new, unused UID to each of the other accounts:

```
# usermod -u <UID> <username>
```

`usermod` reassigns ownership of files in the account's home directory automatically. Review any other files owned by the previously shared UID and reassign ownership to the correct account as appropriate.

#### Default Value

No duplicate UIDs exist on a default system.

#### References

1. NIST SP 800-53:rev5:IA-4 d

2. NIST CSF 2.0: PR.AA-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-7-2-5"></a>

### 7.2.5 Ensure no duplicate GIDs exist (Automated)

*PDF pages 1046-1047*

#### Profile Applicability

- Level 1 - Server

#### Description

Although the `groupadd` program will not let you create a duplicate Group ID (GID), it is possible for an administrator to manually edit the `/etc/group` file and change the GID field.

#### Rationale

User groups must be assigned unique GIDs for accountability and to ensure appropriate access protections.

#### Audit

Run the following script to list any duplicate GIDs:

```
#!/usr/bin/env bash

{
   while read -r l_count l_gid; do
      if [ "$l_count" -gt 1 ]; then
      echo -e "Duplicate GID: \"$l_gid\" Groups: \"$(awk -F: '($3 == n) { print
$1 }' n=$l_gid /etc/group | xargs)\""
    fi
  done < <(cut -f3 -d":" /etc/group | sort -n | uniq -c)
}
```

Nothing should be returned.

#### Remediation

Based on the Audit Procedure output, for each GID shared by more than one group, keep the GID on the correct group and assign a new, unused GID to each of the other groups:

```
# groupmod -g <GID> <groupname>
```

Review any files group-owned by the previously shared GID and reassign group ownership to the correct group as appropriate.

#### Default Value

No duplicate GIDs exist on a default system.

#### References

1. NIST SP 800-53:rev5:IA-4

2. NIST CSF 2.0: PR.AA-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

You can also use the `grpck` command to check for other inconsistencies in the `/etc/group` file.

<a id="rec-7-2-6"></a>

### 7.2.6 Ensure no duplicate user names exist (Automated)

*PDF pages 1048-1049*

#### Profile Applicability

- Level 1 - Server

#### Description

Although the `useradd` program will not let you create a duplicate user name, it is possible for an administrator to manually edit the `/etc/passwd` file and change the username.

#### Rationale

If a user is assigned a duplicate user name, it will create and have access to files with the first UID for that username in `/etc/passwd`. For example, if "test4" has a UID of 1000 and a subsequent "test4" entry has a UID of 2000, logging in as "test4" will use UID 1000. Effectively, the UID is shared, which is a security problem.

#### Audit

Run the following script to list any duplicate user names:

```
#!/usr/bin/env bash

{
   while read -r l_count l_user; do
      if [ "$l_count" -gt 1 ]; then
         echo -e "Duplicate User: \"$l_user\" Users: \"$(awk -F: '($1 == n) { print $1 }' n=$l_user /etc/passwd | xargs)\""
      fi
   done < <(cut -f1 -d":" /etc/passwd | sort -n | uniq -c)
}
```

Nothing should be returned.

#### Remediation

Based on the Audit Procedure output, for each duplicated user name, determine which entry is correct and make each user name unique. Use `vipw` to safely edit the user database and either remove the redundant entry or rename it to a unique user name:

```
# vipw
```

File ownerships will reflect the change automatically as long as each account has a unique UID.

#### Default Value

No duplicate user names exist on a default system.

#### References

1. NIST SP 800-53:rev5:IA-4

2. NIST CSF 2.0: PR.AA-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-7-2-7"></a>

### 7.2.7 Ensure no duplicate group names exist (Automated)

*PDF pages 1050-1051*

#### Profile Applicability

- Level 1 - Server

#### Description

Although the `groupadd` program will not let you create a duplicate group name, it is possible for an administrator to manually edit the `/etc/group` file and change the group name.

#### Rationale

If a group is assigned a duplicate group name, it will create and have access to files with the first GID for that group in `/etc/group`. Effectively, the GID is shared, which is a security problem.

#### Audit

Run the following script to list any duplicate group names:

```
#!/usr/bin/env bash

{
   while read -r l_count l_group; do
      if [ "$l_count" -gt 1 ]; then
         echo -e "Duplicate Group: \"$l_group\" Groups: \"$(awk -F: '($1 == n)
{ print $1 }' n=$l_group /etc/group | xargs)\""
      fi
   done < <(cut -f1 -d":" /etc/group | sort -n | uniq -c)
}
```

Nothing should be returned.

#### Remediation

Based on the Audit Procedure output, for each duplicated group name, determine which entry is correct and make each group name unique. Use `vigr` to safely edit the group database and either remove the redundant entry or rename it to a unique group name:

```
# vigr
```

File group ownerships will reflect the change automatically as long as each group has a unique GID.

#### Default Value

No duplicate group names exist on a default system.

#### References

1. NIST SP 800-53:rev5:IA-4 b

2. NIST CSF 2.0: PR.AA-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-7-2-8"></a>

### 7.2.8 Ensure local interactive user home directories are configured (Automated)

*PDF pages 1052-1054*

#### Profile Applicability

- Level 1 - Server

#### Description

The user home directory is space defined for the particular user to set local environment variables and to store personal files. While the system administrator can establish secure permissions for users' home directories, the users can easily override these. Users can be defined in `/etc/passwd` without a home directory or with a home directory that does not actually exist.

#### Rationale

Since the user is accountable for files stored in the user home directory, the user must be the owner of the directory. Group or world-writable user home directories may enable malicious users to steal or modify other users' data or to gain another user's system privileges. If the user's home directory does not exist or is unassigned, the user will be placed in "/" and will not be able to write any files or have local environment variables set.

#### Audit

Run the following script to list local interactive user home directories that do not exist, are not owned by the user, or are mode more permissive than `0750`:

```
#!/usr/bin/env bash

{
   l_valid_shells="^($( awk -F\/ '$NF != "nologin" {print}' /etc/shells | sed -rn '/^\//p' | paste -s -d '|' - ))$"
   l_mask='0027'; l_max="$( printf '%o' $(( 0777 & ~$l_mask )) )"
   while IFS=" " read -r l_user l_home; do
      if [ ! -d "$l_home" ]; then
         printf '%s\n' " - User: \"$l_user\" home directory \"$l_home\" does not exist"
      else
         while IFS=: read -r l_own l_mode; do
            [ "$l_user" != "$l_own" ] && printf '%s\n' " - User: \"$l_user\" home \"$l_home\" is owned by \"$l_own\" (should be owned by \"$l_user\")"
            [ $(( $l_mode & $l_mask )) -gt 0 ] && printf '%s\n' " - User: \"$l_user\" home \"$l_home\" is mode \"$l_mode\" (should be \"$l_max\" or more restrictive)"
         done <<< "$(stat -Lc '%U:%#a' "$l_home")"
      fi
   done <<< "$(awk -v pat="$l_valid_shells" -F: '$(NF) ~ pat { print $1 " " $(NF-1) }' /etc/passwd)"
}
```

Nothing should be returned. On a system with many local interactive users this may take some time to run.

#### Remediation

1. If a local interactive user's home directory is undefined and/or does not exist, follow local site policy and perform one of the following:

- Lock the user account

- Remove the user from the system

- Create a directory for the user. If the home directory is undefined, set it to the absolute path of that directory:

```
# usermod --home <directory> <username>
```

2. For each existing home directory reported by the Audit Procedure, make changes in accordance with local site policy and apply the corresponding action:

- If the directory is not owned by its user, set the owner:

```
# chown <user> <home_directory>
```

- If the directory is more permissive than mode `0750`, remove the excess permissions:

```
# chmod g-w,o-rwx <home_directory>
```

#### Default Value

`useradd` creates home directories with mode `0700` (`HOME_MODE 0700` in `/etc/login.defs`).

#### References

1. NIST SP 800-53:rev5:AC-3

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-7-2-9"></a>

### 7.2.9 Ensure local interactive user dot files access is configured (Automated)

*PDF pages 1055-1058*

#### Profile Applicability

- Level 1 - Server

#### Description

While the system administrator can establish secure permissions for users' "dot" files, the users can easily override these.

- `.forward` file specifies an email address to forward the user's mail to.

- `.rhosts` file provides the "remote authentication" database for the rcp, rlogin, and rsh commands and the rcmd() function. These files bypass the standard password-based user authentication mechanism. They specify remote hosts and users that are considered trusted (i.e. are allowed to access the local system without supplying a password).

- `.netrc` file contains data for logging into a remote host or passing authentication to an API.

- `.bash_history` file keeps track of the user's commands.

#### Rationale

User configuration files with excessive or incorrect access may enable malicious users to steal or modify other users' data or to gain another user's system privileges.

#### Audit

Run the following script to list local interactive user dot files that are `.forward` or `.rhosts` files, or are not mode `0644` or more restrictive (`0600` for `.netrc` and `.bash_history`), or are not owned by the user and their primary group:

```
#!/usr/bin/env bash

{
   l_valid_shells="^($( awk -F\/ '$NF != "nologin" {print}' /etc/shells | sed -rn '/^\//p' | paste -s -d '|' - ))$"
   f_file_chk() {
      l_max="$( printf '%o' $(( 0777 & ~$l_mask )) )"
      [ $(( $l_mode & $l_mask )) -gt 0 ] && printf '%s\n' "  - File: \"$l_hdfile\" is mode \"$l_mode\" (should be \"$l_max\" or more restrictive)"
      [[ ! "$l_owner" =~ ($l_user) ]] && printf '%s\n' "  - File: \"$l_hdfile\" is owned by \"$l_owner\" (should be owned by \"${l_user//|/ or }\")"
      [[ ! "$l_gowner" =~ ($l_group) ]] && printf '%s\n' "  - File: \"$l_hdfile\" is group owned by \"$l_gowner\" (should be group owned by \"${l_group//|/ or }\")"
   }
   while IFS=" " read -r l_user l_home; do
      if [ -d "$l_home" ]; then
         l_group="$(id -gn "$l_user" | xargs)"; l_group="${l_group// /|}"
         while IFS= read -r -d $'\0' l_hdfile; do
            while read -r l_mode l_owner l_gowner; do
               case "$(basename "$l_hdfile")" in
                  .forward | .rhost | .rhosts ) printf '%s\n' "  - File: \"$l_hdfile\" exists (review and manually delete)" ;;
                  .netrc | .bash_history ) l_mask='0177'; f_file_chk ;;
                  * ) l_mask='0133'; f_file_chk ;;
               esac
            done <<< "$(stat -Lc '%#a %U %G' "$l_hdfile")"
         done < <(find "$l_home" -xdev -type f -name '.*' -print0)
      fi
   done <<< "$(awk -v pat="$l_valid_shells" -F: '$(NF) ~ pat { print $1 " " $(NF-1) }' /etc/passwd)"
}
```

Nothing should be returned. If a `.netrc` file is required and follows local site policy, it should be mode `0600` or more restrictive. On a system with many local interactive users this may take some time to run.

#### Remediation

Making global modifications to users' files without alerting the user community can result in unexpected outages and unhappy users. Establish a monitoring policy to report user dot-file permissions and ownership, and take action in accordance with local site policy.

For each file reported by the Audit Procedure, in the affected user's home directory, apply the corresponding action:

- If a `.forward` or `.rhosts` file exists, review its contents and remove it:

```
# rm <file>
```

- If the file is more permissive than allowed, remove the excess permissions (`0600` or more restrictive for `.netrc` and `.bash_history`, `0644` or more restrictive for other dot files):

```
# chmod u-x,go-rwx <file>    # .netrc and .bash_history
# chmod u-x,go-wx  <file>    # other dot files
```

- If the file is not owned by its user, set the owner:

```
# chown <user> <file>
```

- If the file is not group-owned by the user's primary group, set the group:

```
# chgrp <group> <file>
```

#### Default Value

`/etc/skel` provides `.bash_logout`, `.bash_profile` and `.bashrc` with mode `0644`.

#### References

1. NIST SP 800-53:rev5:AC-3

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |
