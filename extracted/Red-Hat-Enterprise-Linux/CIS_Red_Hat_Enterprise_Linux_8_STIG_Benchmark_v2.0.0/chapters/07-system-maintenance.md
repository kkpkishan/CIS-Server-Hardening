# CIS Red Hat Enterprise Linux 8 STIG Benchmark v2.0.0

[Back to index](../README.md)

## 7 System Maintenance

Recommendations in this section are intended as maintenance and are intended to be checked on a frequent basis to ensure system stability. Many recommendations do not have quick remediations and require investigation into the cause and best fix available and may indicate an attempted breach of system security.

## 7.1 System File Permissions

This section provides guidance on securing aspects of system files and directories.

<a id="rec-7-1-1"></a>

### 7.1.1 Ensure permissions on /etc/passwd are configured (Automated)

*PDF pages 1558-1559*

> **Derived for automation** (not CIS text): /etc/passwd mode=u-x,go-wx; /etc/passwd owner=root group=root

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/passwd` file contains user account information that is used by many system utilities and therefore must be readable for these utilities to operate.

#### Rationale

It is critical to ensure that the `/etc/passwd` file is protected from unauthorized write access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.

#### Audit

Run the following command to verify `/etc/passwd` is mode 644 or more restrictive, `Uid` is `0/root` and `Gid` is `0/root`:

```
# stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: ( %g/ %G)'  /etc/passwd

Access: (0644/-rw-r--r--)  Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

Run the following commands to remove excess permissions, set owner, and set group on `/etc/passwd`:

```
# chmod u-x,go-wx /etc/passwd
# chown root:root /etc/passwd
```

#### Default Value

Access: (0644/-rw-r--r--) Uid: ( 0/ root) Gid: ( 0/ root)

#### References

1. NIST SP 800-53 Rev. 5: AC-3, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1003, T1003.008, T1222, T1222.002 TA0005 M1022

<a id="rec-7-1-2"></a>

### 7.1.2 Ensure permissions on /etc/passwd- are configured (Automated)

*PDF pages 1560-1561*

> **Derived for automation** (not CIS text): /etc/passwd- mode=u-x,go-wx; /etc/passwd- owner=root group=root

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/passwd-` file contains backup user account information.

#### Rationale

It is critical to ensure that the `/etc/passwd-` file is protected from unauthorized access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.

#### Audit

Run the following command to verify `/etc/passwd-` is mode 644 or more restrictive, `Uid` is `0/root` and `Gid` is `0/root`:

```
# stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: { %g/ %G)' /etc/passwd-

Access: (0644/-rw-r--r--)  Uid: ( 0/ root) Gid: { 0/ root)
```

#### Remediation

Run the following commands to remove excess permissions, set owner, and set group on `/etc/passwd-`:

```
# chmod u-x,go-wx /etc/passwd-
# chown root:root /etc/passwd-
```

#### Default Value

Access: (0644/-rw-r--r--) Uid: ( 0/ root) Gid: { 0/ root)

#### References

1. NIST SP 800-53 Rev. 5: AC-3, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1003, T1003.008, T1222, T1222.002 TA0005 M1022

<a id="rec-7-1-3"></a>

### 7.1.3 Ensure permissions on /etc/group are configured (Automated)

*PDF pages 1562-1563*

> **Derived for automation** (not CIS text): /etc/group mode=u-x,go-wx; /etc/group owner=root group=root

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/group` file contains a list of all the valid groups defined in the system. The command below allows read/write access for root and read access for everyone else.

#### Rationale

The `/etc/group` file needs to be protected from unauthorized changes by non-privileged users, but needs to be readable as this information is used with many non-privileged programs.

#### Audit

Run the following command to verify `/etc/group` is mode 644 or more restrictive, `Uid` is `0/root` and `Gid` is `0/root`:

```
# stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/group

Access: (0644/-rw-r--r--)  Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

Run the following commands to remove excess permissions, set owner, and set group on `/etc/group`:

```
# chmod u-x,go-wx /etc/group
# chown root:root /etc/group
```

#### Default Value

Access: (0644/-rw-r--r--) Uid: ( 0/ root) Gid: ( 0/ root)

#### References

1. NIST SP 800-53 Rev. 5: AC-3, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1003, T1003.008, T1222, T1222.002 TA0005 M1022

<a id="rec-7-1-4"></a>

### 7.1.4 Ensure permissions on /etc/group- are configured (Automated)

*PDF pages 1564-1565*

> **Derived for automation** (not CIS text): /etc/group- mode=u-x,go-wx; /etc/group- owner=root group=root

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/group-` file contains a backup list of all the valid groups defined in the system.

#### Rationale

It is critical to ensure that the `/etc/group-` file is protected from unauthorized access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.

#### Audit

Run the following command to verify `/etc/group-` is mode 644 or more restrictive, `Uid` is `0/root` and `Gid` is `0/root`:

```
# stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: ( %g/ %G)'  /etc/group-

Access: (0644/-rw-r--r--)  Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

Run the following commands to remove excess permissions, set owner, and set group on `/etc/group-`:

```
# chmod u-x,go-wx /etc/group-
# chown root:root /etc/group-
```

#### Default Value

Access: (0644/-rw-r--r--) Uid: ( 0/ root) Gid: ( 0/ root)

#### References

1. NIST SP 800-53 Rev. 5: AC-3, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1003, T1003.008, T1222, T1222.002 TA0005 M1022

<a id="rec-7-1-5"></a>

### 7.1.5 Ensure permissions on /etc/shadow are configured (Automated)

*PDF pages 1566-1567*

> **Derived for automation** (not CIS text): /etc/shadow owner=root group=root; /etc/shadow mode=0000

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/shadow` file is used to store the information about user accounts that is critical to the security of those accounts, such as the hashed password and other security information.

#### Rationale

If attackers can gain read access to the `/etc/shadow` file, they can easily run a password cracking program against the hashed password to break it. Other security information that is stored in the `/etc/shadow` file (such as expiration) could also be useful to subvert the user accounts.

#### Audit

Run the following command to verify `/etc/shadow` is mode 000, `Uid` is `0/root` and `Gid` is `0/root`:

```
# stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: ( %g/ %G)'  /etc/shadow

Access: (0/----------)  Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

Run the following commands to set mode, owner, and group on `/etc/shadow`:

```
# chown root:root /etc/shadow
# chmod 0000 /etc/shadow
```

#### Default Value

Access: (0/----------) Uid: ( 0/ root) Gid: ( 0/ root)

#### References

1. NIST SP 800-53 Rev. 5: AC-3, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1003, T1003.008, T1222, T1222.002 TA0005 M1022

<a id="rec-7-1-6"></a>

### 7.1.6 Ensure permissions on /etc/shadow- are configured (Automated)

*PDF pages 1568-1569*

> **Derived for automation** (not CIS text): /etc/shadow- owner=root group=root; /etc/shadow- mode=0000

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/shadow-` file is used to store backup information about user accounts that is critical to the security of those accounts, such as the hashed password and other security information.

#### Rationale

It is critical to ensure that the `/etc/shadow-` file is protected from unauthorized access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.

#### Audit

Run the following command to verify `/etc/shadow-` is mode 000, `Uid` is `0/root` and `Gid` is `0/root`:

```
# stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: ( %g/ %G)'  /etc/shadow-

Access: (0/----------)  Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

Run the following commands to set mode, owner, and group on `/etc/shadow-`:

```
# chown root:root /etc/shadow-
# chmod 0000 /etc/shadow-
```

#### Default Value

Access: (0/----------) Uid: ( 0/ root) Gid: ( 0/ root)

#### References

1. NIST SP 800-53 Rev. 5: AC-3, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1003, T1003.008, T1222, T1222.002 TA0005 M1022

<a id="rec-7-1-7"></a>

### 7.1.7 Ensure permissions on /etc/gshadow are configured (Automated)

*PDF pages 1570-1571*

> **Derived for automation** (not CIS text): /etc/gshadow owner=root group=root; /etc/gshadow mode=0000

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/gshadow` file is used to store the information about groups that is critical to the security of those accounts, such as the hashed password and other security information.

#### Rationale

If attackers can gain read access to the `/etc/gshadow` file, they can easily run a password cracking program against the hashed password to break it. Other security information that is stored in the `/etc/gshadow` file (such as group administrators) could also be useful to subvert the group.

#### Audit

Run the following command to verify `/etc/gshadow` is mode 000, `Uid` is `0/root` and `Gid` is `0/root`:

```
# stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: ( %g/ %G)'  /etc/gshadow

Access: (0/----------)  Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

Run the following commands to set mode, owner, and group on `/etc/gshadow`:

```
# chown root:root /etc/gshadow
# chmod 0000 /etc/gshadow
```

#### Default Value

Access: (0/----------) Uid: ( 0/ root) Gid: ( 0/ root)

#### References

1. NIST SP 800-53 Rev. 5: AC-3, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1003, T1003.008, T1222, T1222.002 TA0005 M1022

<a id="rec-7-1-8"></a>

### 7.1.8 Ensure permissions on /etc/gshadow- are configured (Automated)

*PDF pages 1572-1573*

> **Derived for automation** (not CIS text): /etc/gshadow- owner=root group=root; /etc/gshadow- mode=0000

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/gshadow-` file is used to store backup information about groups that is critical to the security of those accounts, such as the hashed password and other security information.

#### Rationale

It is critical to ensure that the `/etc/gshadow-` file is protected from unauthorized access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.

#### Audit

Run the following command to verify `/etc/gshadow-` is mode 000, `Uid` is `0/root` and `Gid` is `0/root`:

```
# stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: ( %g/ %G)'  /etc/gshadow-

Access: (0/----------)  Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

Run the following commands to set mode, owner, and group on `/etc/gshadow-`:

```
# chown root:root /etc/gshadow-
# chmod 0000 /etc/gshadow-
```

#### Default Value

Access: (0/----------) Uid: ( 0/ root) Gid: ( 0/ root)

#### References

1. NIST SP 800-53 Rev. 5: AC-3, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1003, T1003.008, T1222, T1222.002 TA0005 M1022

<a id="rec-7-1-9"></a>

### 7.1.9 Ensure permissions on /etc/shells are configured (Automated)

*PDF pages 1574-1575*

> **Derived for automation** (not CIS text): /etc/shells mode=u-x,go-wx; /etc/shells owner=root group=root

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`/etc/shells` is a text file which contains the full pathnames of valid login shells. This file is consulted by `chsh` and available to be queried by other programs.

#### Rationale

It is critical to ensure that the `/etc/shells` file is protected from unauthorized access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.

#### Audit

Run the following command to verify `/etc/shells` is mode 644 or more restrictive, `Uid` is `0/root` and `Gid` is `0/root`:

```
# stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/shells

Access: (0644/-rw-r--r--)  Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

Run the following commands to remove excess permissions, set owner, and set group on `/etc/shells`:

```
# chmod u-x,go-wx /etc/shells
# chown root:root /etc/shells
```

#### Default Value

Access: (0644/-rw-r--r--) Uid: ( 0/ root) Gid: ( 0/ root)

#### References

1. NIST SP 800-53 Rev. 5: AC-3, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1003, T1003.008, T1222, T1222.002 TA0005 M1022

<a id="rec-7-1-10"></a>

### 7.1.10 Ensure permissions on /etc/security/opasswd are configured (Automated)

*PDF pages 1576-1577*

> **Derived for automation** (not CIS text): /etc/security/opasswd mode=u-x,go-rwx; /etc/security/opasswd owner=root group=root; /etc/security/opasswd.old mode=u-x,go-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`/etc/security/opasswd` and it's backup `/etc/security/opasswd.old` hold user's previous passwords if `pam_unix` or `pam_pwhistory` is in use on the system

#### Rationale

It is critical to ensure that `/etc/security/opasswd` is protected from unauthorized access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.

#### Audit

Run the following commands to verify `/etc/security/opasswd` and `/etc/security/opasswd.old` are mode 600 or more restrictive, `Uid` is `0/root` and `Gid` is `0/root` if they exist:

```
#  [ -e "/etc/security/opasswd" ] && stat -Lc '%n Access: (%#a/%A)  Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/security/opasswd

/etc/security/opasswd Access: (0600/-rw-------)  Uid: ( 0/ root) Gid: ( 0/ root)
 -OR-
Nothing is returned
#  [ -e "/etc/security/opasswd.old" ] && stat -Lc '%n Access: (%#a/%A)  Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/security/opasswd.old

/etc/security/opasswd.old Access: (0600/-rw-------)  Uid: ( 0/ root) Gid: ( 0/ root)
 -OR-
Nothing is returned
```

#### Remediation

Run the following commands to remove excess permissions, set owner, and set group on `/etc/security/opasswd` and `/etc/security/opasswd.old` is they exist:

```
# [ -e "/etc/security/opasswd" ] && chmod u-x,go-rwx /etc/security/opasswd
# [ -e "/etc/security/opasswd" ] && chown root:root /etc/security/opasswd
# [ -e "/etc/security/opasswd.old" ] && chmod u-x,go-rwx /etc/security/opasswd.old
# [ -e "/etc/security/opasswd.old" ] && chown root:root /etc/security/opasswd.old
```

#### Default Value

/etc/security/opasswd Access: (0600/-rw-------) Uid: ( 0/ root) Gid: ( 0/ root)

#### References

1. NIST SP 800-53 Rev. 5: AC-3, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1003, T1003.008, T1222, T1222.002 TA0005 M1022

<a id="rec-7-1-11"></a>

### 7.1.11 Ensure world writable files and directories are secured (Automated)

*PDF pages 1578-1581*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

- STIG

#### Description

World writable files are the least secure. Data in world-writable files can be modified and compromised by any user on the system. World writable files may also indicate an incorrectly written script or program that could potentially be the cause of a larger compromise to the system's integrity. See the `chmod(2)` man page for more information.

Setting the sticky bit on world writable directories prevents users from deleting or renaming files in that directory that are not owned by them.

#### Rationale

Data in world-writable files can be modified and compromised by any user on the system. World writable files may also indicate an incorrectly written script or program that could potentially be the cause of a larger compromise to the system's integrity.

This feature prevents the ability to delete or rename files in world writable directories (such as `/tmp` ) that are owned by another user.

#### Audit

Run the following script to verify:

- No world writable files exist

- No world writable directories without the sticky bit exist

```
#!/usr/bin/env bash

{
   l_output="" l_output2=""
   l_smask='01000'
   a_file=(); a_dir=() # Initialize arrays
   a_path=(! -path "/run/user/*" -a ! -path "/proc/*" -a ! -path "*/containerd/*" -a ! -path "*/kubelet/pods/*" -a ! -path "*/kubelet/plugins/*" -a ! -path "/sys/*" -a ! -path "/snap/*")
   while IFS= read -r l_mount; do
      while IFS= read -r -d $'\0' l_file; do
         if [ -e "$l_file" ]; then
            [ -f "$l_file" ] && a_file+=("$l_file") # Add WR files
            if [ -d "$l_file" ]; then # Add directories w/o sticky bit
               l_mode="$(stat -Lc '%#a' "$l_file")"
               [ ! $(( $l_mode & $l_smask )) -gt 0 ] && a_dir+=("$l_file")
            fi
         fi
      done < <(find "$l_mount" -xdev \( "${a_path[@]}" \) \( -type f -o -type d \) -perm -0002 -print0 2> /dev/null)
   done < <(findmnt -Dkerno fstype,target | awk '($1 !~ /^\s*(nfs|proc|smb|vfat|iso9660|efivarfs|selinuxfs)/ && $2 !~ /^(\/run\/user\/|\/tmp|\/var\/tmp)/){print $2}')
   if ! (( ${#a_file[@]} > 0 )); then
      l_output="$l_output\n  - No world writable files exist on the local filesystem."
   else
      l_output2="$l_output2\n - There are \"$(printf '%s' "${#a_file[@]}")\" World writable files on the system.\n   - The following is a list of World writable files:\n$(printf '%s\n' "${a_file[@]}")\n   - end of list\n"
   fi
   if ! (( ${#a_dir[@]} > 0 )); then
      l_output="$l_output\n  - Sticky bit is set on world writable directories on the local filesystem."
   else
      l_output2="$l_output2\n - There are \"$(printf '%s' "${#a_dir[@]}")\" World writable directories without the sticky bit on the system.\n   - The following is a list of World writable directories without the sticky bit:\n$(printf '%s\n' "${a_dir[@]}")\n   - end of list\n"
   fi
   unset a_path; unset a_arr; unset a_file; unset a_dir # Remove arrays
   # If l_output2 is empty, we pass
   if [ -z "$l_output2" ]; then
      echo -e "\n- Audit Result:\n  ** PASS **\n - * Correctly configured * :\n$l_output\n"
   else
      echo -e "\n- Audit Result:\n  ** FAIL **\n - * Reasons for audit failure * :\n$l_output2"
      [ -n "$l_output" ] && echo -e "- * Correctly configured * :\n$l_output\n"
   fi
}
```

**Note:** On systems with a large number of files and/or directories, this audit may be a long running process

#### Remediation

- World Writable Files: `o` It is recommended that write access is removed from `other` with the command ( `chmod o-w <filename>` ), but always consult relevant vendor documentation to avoid breaking any application dependencies on a given file.

- World Writable Directories: `o` Set the sticky bit on all world writable directories with the command ( `chmod a+t <directory_name>` )

Run the following script to:

- Remove other write permission from any world writable files

- Add the sticky bit to all world writable directories

```
#!/usr/bin/env bash

{
   l_smask='01000'
   a_file=(); a_dir=() # Initialize arrays
   a_path=(! -path "/run/user/*" -a ! -path "/proc/*" -a ! -path "*/containerd/*" -a ! -path "*/kubelet/pods/*" -a ! -path "*/kubelet/plugins/*" -a ! -path "/sys/*" -a ! -path "/snap/*")
   while IFS= read -r l_mount; do
      while IFS= read -r -d $'\0' l_file; do
         if [ -e "$l_file" ]; then
            l_mode="$(stat -Lc '%#a' "$l_file")"
            if [ -f "$l_file" ]; then # Remove excess permissions from WW files
               echo -e " - File: \"$l_file\" is mode: \"$l_mode\"\n  - removing write permission on \"$l_file\" from \"other\""
               chmod o-w "$l_file"
            fi
            if [ -d "$l_file" ]; then # Add sticky bit
               if [ ! $(( $l_mode & $l_smask )) -gt 0 ]; then
                  echo -e " - Directory: \"$l_file\" is mode: \"$l_mode\" and doesn't have the sticky bit set\n  - Adding the sticky bit"
                  chmod a+t "$l_file"
               fi
            fi
         fi
      done < <(find "$l_mount" -xdev \( "${a_path[@]}" \) \( -type f -o -type d \) -perm -0002 -print0 2> /dev/null)
   done < <(findmnt -Dkerno fstype,target | awk '($1 !~ /^\s*(nfs|proc|smb|vfat|iso9660|efivarfs|selinuxfs)/ && $2 !~ /^(\/run\/user\/|\/tmp|\/var\/tmp)/){print $2}')
}
```

#### References

1. NIST SP 800-53 Rev. 5: AC-3. MP-2

2. NIST SP 800-53A :: SC-4.1

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version 1, Release: 14 Benchmark Date: 24 APR 2024

Vul ID: V-230243
Rule ID: SV-230243r792857
STIG ID: RHEL-08-8-010190
Severity: CAT II
```

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1222, T1222.002, T1548 TA0004, TA0005 M1022, M1028

<a id="rec-7-1-12"></a>

### 7.1.12 Ensure no files or directories without an owner and a group exist (Automated)

*PDF pages 1582-1584*

> **Derived for automation** (not CIS text): STIG RHEL-08-010780

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

- STIG

#### Description

Administrators may delete users or groups from the system and neglect to remove all files and/or directories owned by those users or groups.

#### Rationale

A new user or group who is assigned a deleted user's user ID or group ID may then end up "owning" a deleted user or group's files, and thus have more access on the system than was intended.

#### Audit

Run the following script to verify no unowned or ungrouped files or directories exist:

```
#!/usr/bin/env bash

{
   l_output="" l_output2=""
   a_nouser=(); a_nogroup=() # Initialize arrays
   a_path=(! -path "/run/user/*" -a ! -path "/proc/*" -a ! -path "*/containerd/*" -a ! -path "*/kubelet/pods/*" -a ! -path "*/kubelet/plugins/*" -a ! -path "/sys/fs/cgroup/memory/*" -a ! -path "/var/*/private/*")
   while IFS= read -r l_mount; do
      while IFS= read -r -d $'\0' l_file; do
         if [ -e "$l_file" ]; then
            while IFS=: read -r l_user l_group; do
               [ "$l_user" = "UNKNOWN" ] && a_nouser+=("$l_file")
               [ "$l_group" = "UNKNOWN" ] && a_nogroup+=("$l_file")
            done < <(stat -Lc '%U:%G' "$l_file")
         fi
      done < <(find "$l_mount" -xdev \( "${a_path[@]}" \) \( -type f -o -type d \) \( -nouser -o -nogroup \) -print0 2> /dev/null)
   done < <(findmnt -Dkerno fstype,target | awk '($1 !~ /^\s*(nfs|proc|smb|vfat|iso9660|efivarfs|selinuxfs)/ && $2 !~ /^\/run\/user\//){print $2}')
   if ! (( ${#a_nouser[@]} > 0 )); then
      l_output="$l_output\n  - No files or directories without a owner exist on the local filesystem."
   else
      l_output2="$l_output2\n  - There are \"$(printf '%s' "${#a_nouser[@]}")\" unowned files or directories on the system.\n   - The following is a list of unowned files and/or directories:\n$(printf '%s\n' "${a_nouser[@]}")\n   - end of list"
   fi
   if ! (( ${#a_nogroup[@]} > 0 )); then
      l_output="$l_output\n  - No files or directories without a group exist on the local filesystem."
   else
      l_output2="$l_output2\n  - There are \"$(printf '%s' "${#a_nogroup[@]}")\" ungrouped files or directories on the system.\n   - The following is a list of ungrouped files and/or directories:\n$(printf '%s\n' "${a_nogroup[@]}")\n   - end of list"
   fi
   unset a_path; unset a_arr ; unset a_nouser; unset a_nogroup # Remove arrays
   if [ -z "$l_output2" ]; then # If l_output2 is empty, we pass
      echo -e "\n- Audit Result:\n  ** PASS **\n - * Correctly configured * :\n$l_output\n"
   else
      echo -e "\n- Audit Result:\n  ** FAIL **\n - * Reasons for audit failure * :\n$l_output2"
      [ -n "$l_output" ] && echo -e "\n- * Correctly configured * :\n$l_output\n"
   fi
}
```

**Note:** On systems with a large number of files and/or directories, this audit may be a long running process

#### Remediation

Remove or set ownership and group ownership of these files and/or directories to an active user on the system as appropriate.

#### References

1. NIST SP 800-53 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230326
Rule ID: SV-230326r627750
STIG ID: RHEL-08-010780
Severity: CAT II

Vul ID: V-230327
Rule ID: SV-230327r627750
STIG ID: RHEL-08-010790
Severity: CAT II
```

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1222, T1222.002 TA0007 M1022

<a id="rec-7-1-13"></a>

### 7.1.13 Ensure SUID and SGID files are reviewed (Manual)

*PDF pages 1585-1587*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The owner of a file can set the file's permissions to run with the owner's or group's permissions, even if the user running the program is not the owner or a member of the group. The most common reason for a SUID or SGID program is to enable users to perform functions (such as changing their password) that require root privileges.

#### Rationale

There are valid reasons for SUID and SGID programs, but it is important to identify and review such programs to ensure they are legitimate. Review the files returned by the action in the audit section and check to see if system binaries have a different checksum than what from the package. This is an indication that the binary may have been replaced.

#### Audit

Run the following script to generate a list of SUID and SGID files:

```
#!/usr/bin/env bash

{
   l_output="" l_output2=""
   a_suid=(); a_sgid=() # initialize arrays
   while IFS= read -r l_mount; do
      while  IFS= read -r -d $'\0' l_file; do
         if [ -e "$l_file" ]; then
            l_mode="$(stat -Lc '%#a' "$l_file")"
            [ $(( $l_mode & 04000 )) -gt 0 ] && a_suid+=("$l_file")
            [ $(( $l_mode & 02000 )) -gt 0 ] && a_sgid+=("$l_file")
         fi
      done < <(find "$l_mount" -xdev -type f \( -perm -2000 -o -perm -4000 \) -print0 2>/dev/null)
   done < <(findmnt -Dkerno fstype,target,options | awk '($1 !~ /^\s*(nfs|proc|smb|vfat|iso9660|efivarfs|selinuxfs)/ && $2 !~ /^\/run\/user\// && $3 !~/noexec/ && $3 !~/nosuid/) {print $2}')
   if ! (( ${#a_suid[@]} > 0 )); then
      l_output="$l_output\n - No executable SUID files exist on the system"
   else
      l_output2="$l_output2\n - List of \"$(printf '%s' "${#a_suid[@]}")\" SUID executable files:\n$(printf '%s\n' "${a_suid[@]}")\n - end of list -\n"
   fi
   if ! (( ${#a_sgid[@]} > 0 )); then
      l_output="$l_output\n - No SGID files exist on the system"
   else
      l_output2="$l_output2\n - List of \"$(printf '%s' "${#a_sgid[@]}")\" SGID executable files:\n$(printf '%s\n' "${a_sgid[@]}")\n - end of list -\n"
   fi
   [ -n "$l_output2" ] && l_output2="$l_output2\n- Review the preceding list(s) of SUID and/or SGID files to\n- ensure that no rogue programs have been introduced onto the system.\n"
   unset a_arr; unset a_suid; unset a_sgid # Remove arrays
   # If l_output2 is empty, Nothing to report
   if [ -z "$l_output2" ]; then
      echo -e "\n- Audit Result:\n$l_output\n"
   else
      echo -e "\n- Audit Result:\n$l_output2\n"
      [ -n "$l_output" ] && echo -e "$l_output\n"
   fi
}
```

**Note:** on systems with a large number of files, this may be a long running process

#### Remediation

Ensure that no rogue SUID or SGID programs have been introduced into the system. Review the files returned by the action in the Audit section and confirm the integrity of these binaries.

#### References

1. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5, AC-3, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1548, T1548.001 TA0004 M1028

<a id="rec-7-1-14"></a>

### 7.1.14 Ensure there are no ".shosts" files on the operating system (Automated)

*PDF pages 1588-1589*

> **Derived for automation** (not CIS text): STIG RHEL-08-010470

#### Profile Applicability

- STIG

#### Description

There must be no .shosts files on the operating system.

#### Rationale

The ".shosts" files are used to configure host-based authentication for individual users or the system via SSH. Host-based authentication is not sufficient for preventing unauthorized access to the system, as it does not require interactive identification and authentication of a connection request, or for the use of two-factor authentication.

#### Audit

Verify there are no ".shosts" files on the operating system with the following command:

```
# find / -name '*.shosts'
```

If any ".shosts" files are found, this is a finding.

#### Remediation

Remove any found ".shosts" files from the system.

```
# rm /[path]/[to]/[file]/.shosts
```

#### References

1. NIST SP 800-53 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230284
Rule ID: SV-230284r627750
STIG ID: RHEL-08-010470
Severity: CAT I
```

<a id="rec-7-1-15"></a>

### 7.1.15 Ensure there are no "shosts.equiv" files on the operating system (Automated)

*PDF pages 1590-1591*

> **Derived for automation** (not CIS text): STIG RHEL-08-010460

#### Profile Applicability

- STIG

#### Description

There must be no shosts.equiv files on the operating system.

#### Rationale

The "shosts.equiv" files are used to configure host-based authentication for the system via SSH. Host-based authentication is not sufficient for preventing unauthorized access to the system, as it does not require interactive identification and authentication of a connection request, or for the use of two-factor authentication.

#### Audit

Verify there are no "shosts.equiv" files on the operating with the following command:

```
# find / -name shosts.equiv
```

If a "shosts.equiv" file is found, this is a finding.

#### Remediation

Remove any found "shosts.equiv" files from the system.

```
# rm /etc/ssh/shosts.equiv
```

#### References

1. NIST SP 800-53 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230283
Rule ID: SV-230283r627750
STIG ID: RHEL-08-010460
Severity: CAT I
```

<a id="rec-7-1-16"></a>

### 7.1.16 Ensure system-wide shared library directories have mode 755 or less permissive (Automated)

*PDF pages 1592-1593*

> **Derived for automation** (not CIS text): STIG RHEL-08-010331

#### Profile Applicability

- STIG

#### Description

System-wide shared library directories must have mode 755 or less permissive.

#### Rationale

If the operating system were to allow any user to make changes to software libraries, then those changes might be implemented without undergoing the appropriate testing and approvals that are part of a robust change management process.

This requirement applies to RHEL 8 with software libraries that are accessible and configurable, as in the case of interpreted languages. Software libraries also include privileged programs that execute with escalated privileges. Only qualified and authorized individuals will be allowed to obtain access to information system components for purposes of initiating changes, including upgrades and modifications.

#### Audit

Run the following command to verify the system-wide shared library directories have mode "755" or less permissive with the following command:

```
# find /lib /lib64 /usr/lib /usr/lib64 -perm /022 -type d -exec stat -c "%n %a" '{}' \;
```

Nothing should be returned.

#### Remediation

Configure the library directories to be protected from unauthorized access. Run the following command, replacing "[DIRECTORY]" with any library directory with a mode more permissive than 755.

```
# chmod 755 [DIRECTORY]
```

#### References

1. NIST SP 800-53 :: CM-5 (6)

2. NIST SP 800-53A :: CM-5 (6).1

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version 1, Release: 14 Benchmark Date: 24 APR 2024

Vul ID: V-251707
Rule ID: SV-251707r809345
STIG ID: RHEL-08-010331
Severity: CAT II
```

<a id="rec-7-1-17"></a>

### 7.1.17 Ensure system-wide shared library directories must be owned by root (Automated)

*PDF pages 1594-1595*

> **Derived for automation** (not CIS text): STIG RHEL-08-010341

#### Profile Applicability

- STIG

#### Description

Library directories must be owned by root.

#### Rationale

If the operating system were to allow any user to make changes to software libraries, then those changes might be implemented without undergoing the appropriate testing and approvals that are part of a robust change management process.

This requirement applies to RHEL 8 with software libraries that are accessible and configurable, as in the case of interpreted languages. Software libraries also include privileged programs that execute with escalated privileges. Only qualified and authorized individuals will be allowed to obtain access to information system components for purposes of initiating changes, including upgrades and modifications.

#### Audit

Run the following command to verify the system-wide shared library directories are owned by "root" with the following command:

```
# find /lib /lib64 /usr/lib /usr/lib64 ! -user root -type d -exec stat -c "%n %U" '{}' \;
```

Nothing should be returned

#### Remediation

Configure the system-wide shared library directories within (/lib, /lib64, /usr/lib and /usr/lib64) to be protected from unauthorized access. Run the following command, replacing "[DIRECTORY]" with any library directory not owned by `root`:

```
# chown root [DIRECTORY]
```

#### References

1. NIST SP 800-53 :: CM-5 (6)

2. NIST SP 800-53A :: CM-5 (6).1

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version 1, Release: 14 Benchmark Date: 24 APR 2024

Vul ID: V-251708
Rule ID: SV-251708r810012
STIG ID: RHEL-08-010341
Severity: CAT II
```

<a id="rec-7-1-18"></a>

### 7.1.18 Ensure the system-wide shared library directories are group-owned by root or a system account (Automated)

*PDF pages 1596-1597*

> **Derived for automation** (not CIS text): STIG RHEL-08-010351

#### Profile Applicability

- STIG

#### Description

System-wide shared library directories must be group-owned by root or a system account.

#### Rationale

If the operating system were to allow any user to make changes to software libraries, then those changes might be implemented without undergoing the appropriate testing and approvals that are part of a robust change management process.

This requirement applies to RHEL 8 with software libraries that are accessible and configurable, as in the case of interpreted languages. Software libraries also include privileged programs that execute with escalated privileges. Only qualified and authorized individuals will be allowed to obtain access to information system components for purposes of initiating changes, including upgrades and modifications.

#### Audit

Run the following command to verify the system-wide shared library directories are group-owned by root:

```
# find /lib /lib64 /usr/lib /usr/lib64 ! -group root -type d -exec stat -c "%n %G" '{}' \;
```

Nothing should be returned.

#### Remediation

Configure the system-wide shared library directories (/lib, /lib64, /usr/lib and /usr/lib64) to be protected from unauthorized access. Run the following command, replacing "[DIRECTORY]" with any library directory not group-owned by root:

```
# chgrp root [DIRECTORY}
```

#### References

1. NIST SP 800-53 :: CM-5 (6)

2. NIST SP 800-53A :: CM-5 (6).1

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version 1, Release: 14 Benchmark Date: 24 APR 2024

Vul ID: V-251709
Rule ID: SV-251709r810014
STIG ID: RHEL-08-010351
Severity: CAT II
```

<a id="rec-7-1-19"></a>

### 7.1.19 Ensure world-writable directories owner is configured (Manual)

*PDF pages 1598-1599*

> **Derived for automation** (not CIS text): STIG RHEL-08-010700

#### Profile Applicability

- STIG

#### Description

All world-writable directories must be owned by root, sys, bin, or an application user.

#### Rationale

If a world-writable directory is not owned by root, sys, bin, or an application User Identifier (UID), unauthorized users may be able to modify files created by others.

The only authorized public directories are those temporary directories supplied with the system or those designed to be temporary file repositories. The setting is normally reserved for directories used by the system and by users for temporary file storage, (e.g., /tmp), and for directories requiring global read/write access.

#### Audit

The following command will discover and print world-writable directories that are not owned by a system account, given the assumption that only system accounts have a UID lower than 1000. Run it once for each local partition [PART]:

```
# find [PART] -xdev -type d -perm -0002 -uid +999 -print
```

If there is output, this is a finding.

#### Remediation

All directories in local partitions which are world-writable should be owned by root or another system account. If any world-writable directories are not owned by a system account, this should be investigated. Following this, the files should be deleted or assigned to an appropriate group.

#### References

1. NIST SP 800-53 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230318
Rule ID: SV-230318r743960
STIG ID: RHEL-08-010700
Severity: CAT II
```

<a id="rec-7-1-20"></a>

### 7.1.20 Ensure world-writable directories group-owner is configured (Manual)

*PDF pages 1600-1601*

> **Derived for automation** (not CIS text): STIG RHEL-08-010710

#### Profile Applicability

- STIG

#### Description

All world-writable directories must be group-owned by root, sys, bin, or an application group.

#### Rationale

If a world-writable directory is not group-owned by root, sys, bin, or an application Group Identifier (GID), unauthorized users may be able to modify files created by others.

The only authorized public directories are those temporary directories supplied with the system or those designed to be temporary file repositories. The setting is normally reserved for directories used by the system and by users for temporary file storage, (e.g., /tmp), and for directories requiring global read/write access.

#### Audit

The following command will discover and print world-writable directories that are not group-owned by a system account, given the assumption that only system accounts have a GID lower than 1000. Run it once for each local partition [PART]:

```
# find [PART] -xdev -type d -perm -0002 -gid +999 -print
```

If there is output, this is a finding.

#### Remediation

All directories in local partitions which are world-writable must be group-owned by root or another system account. If any world-writable directories are not group-owned by a system account, this must be investigated. Following this, the directories must be deleted or assigned to an appropriate group.

#### References

1. NIST SP 800-53 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230319
Rule ID: SV-230319r743961
STIG ID: RHEL-08-010710
Severity: CAT II
```

<a id="rec-7-1-21"></a>

### 7.1.21 Ensure local initialization files do not execute world- writable programs (Manual)

*PDF pages 1602-1603*

> **Derived for automation** (not CIS text): STIG RHEL-08-010660

#### Profile Applicability

- STIG

#### Description

Local operating system initialization files must not execute world-writable programs.

#### Rationale

If user start-up files execute world-writable programs, especially in unprotected directories, they could be maliciously modified to destroy user files or otherwise compromise the system at the user level. If the system is compromised at the user level, it is easier to elevate privileges to eventually compromise the system at the root and network level.

#### Audit

Verify that local initialization files do not execute world-writable programs. Check the system for world-writable files. The following command will discover and print world-writable files. Run it once for each local partition [PART]:

```
# find [PART] -xdev -type f -perm -0002 -print
```

For all files listed, check for their presence in the local initialization files with the following commands: Note: The example will be for a system that is configured to create user home directories in the "/home" directory.

```
# grep <file> /home/*/.*
```

If any local initialization files are found to reference world-writable files, this is a finding.

#### Remediation

Set the mode on files being executed by the local initialization files with the following command:

```
# chmod 0755 <file>
```

#### References

1. NIST SP 800-53 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230309
Rule ID: SV-230309r627750
STIG ID: RHEL-08-010660
Severity: CAT II
```

<a id="rec-7-1-22"></a>

### 7.1.22 Ensure the /bin /sbin /usr/bin /usr/sbin /usr/local/bin and /usr/local/sbin directories are mode 0755 or more restrictive (Automated)

*PDF pages 1604-1605*

> **Derived for automation** (not CIS text): STIG RHEL-08-010300

#### Profile Applicability

- STIG

#### Description

System commands must have mode "0755" or less permissive.

#### Rationale

If the operating system were to allow any user to make changes to software libraries, then those changes might be implemented without undergoing the appropriate testing and approvals that are part of a robust change management process.

This requirement applies to operating systems with software libraries that are accessible and configurable, as in the case of interpreted languages. Software libraries also include privileged programs that execute with escalated privileges. Only qualified and authorized individuals will be allowed to obtain access to information system components for purposes of initiating changes, including upgrades and modifications.

#### Audit

Verify the system commands contained in the following directories have mode "0755" or less permissive with the following command:

```
# find -L /bin /sbin /usr/bin /usr/sbin /usr/local/bin /usr/local/sbin -perm /0022 -exec ls -l {} \;
```

If any system commands are found to be group-writable or world-writable, this is a finding.

#### Remediation

Configure the system commands to be protected from unauthorized access. Run the following command, replacing "[FILE]" with any system command with a mode more permissive than "0755".

```
# chmod 0755 [FILE]
```

#### References

1. NIST SP 800-53 :: CM-5 (6)

2. NIST SP 800-53A :: CM-5 (6).1

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230257
Rule ID: SV-230257r792862
STIG ID: RHEL-08-010300
Severity: CAT II
```

<a id="rec-7-1-23"></a>

### 7.1.23 Ensure the /bin /sbin /usr/bin /usr/sbin /usr/local/bin and /usr/local/sbin directories are owned by root (Automated)

*PDF pages 1606-1607*

> **Derived for automation** (not CIS text): STIG RHEL-08-010310

#### Profile Applicability

- STIG

#### Description

System commands must be owned by root.

#### Rationale

If the operating system were to allow any user to make changes to software libraries, then those changes might be implemented without undergoing the appropriate testing and approvals that are part of a robust change management process.

This requirement applies to operating systems with software libraries that are accessible and configurable, as in the case of interpreted languages. Software libraries also include privileged programs that execute with escalated privileges. Only qualified and authorized individuals will be allowed to obtain access to information system components for purposes of initiating changes, including upgrades and modifications.

#### Audit

Verify the system commands contained in the following directories are owned by "root" with the following command:

```
# find -L /bin /sbin /usr/bin /usr/sbin /usr/local/bin /usr/local/sbin ! -user root -exec ls -l {} \;
```

If any system commands are returned, this is a finding.

#### Remediation

Configure the system commands to be protected from unauthorized access. Run the following command, replacing "[FILE]" with any system command file not owned by "root".

```
# chown root [FILE]
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230258
Rule ID: SV-230258r627750
STIG ID: RHEL-08-010310
Severity: CAT II
```

<a id="rec-7-1-24"></a>

### 7.1.24 Ensure the /bin /sbin /usr/bin /usr/sbin /usr/local/bin and /usr/local/sbin directories are group-owned by root (Automated)

*PDF pages 1608-1609*

> **Derived for automation** (not CIS text): STIG RHEL-08-010320

#### Profile Applicability

- STIG

#### Description

System commands must be group-owned by root or a system account.

#### Rationale

If the operating system were to allow any user to make changes to software libraries, then those changes might be implemented without undergoing the appropriate testing and approvals that are part of a robust change management process.

This requirement applies to operating systems with software libraries that are accessible and configurable, as in the case of interpreted languages. Software libraries also include privileged programs that execute with escalated privileges. Only qualified and authorized individuals will be allowed to obtain access to information system components for purposes of initiating changes, including upgrades and modifications.

#### Audit

Verify the system commands contained in the following directories are group-owned by "root" with the following command:

```
# find -L /bin /sbin /usr/bin /usr/sbin /usr/local/bin /usr/local/sbin ! -group root -exec ls -l {} \;
```

If any system commands are returned and is not owned by a required system account, this is a finding.

#### Remediation

Configure the system commands to be protected from unauthorized access. Run the following command, replacing "[FILE]" with any system command file not group-owned by "root" or a required system account.

```
# chgrp root [FILE]
```

#### References

1. NIST SP 800-53 :: CM-5 (6)

2. NIST SP 800-53A :: CM-5 (6).1

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230259
Rule ID: SV-230259r792864
STIG ID: RHEL-08-010320
Severity: CAT II
```

<a id="rec-7-1-25"></a>

### 7.1.25 Ensure the system-wide shared library files are mode 0755 or more restrictive (Automated)

*PDF pages 1610-1611*

> **Derived for automation** (not CIS text): STIG RHEL-08-010330

#### Profile Applicability

- STIG

#### Description

Library files must have mode "0755" or less permissive.

#### Rationale

If the operating system were to allow any user to make changes to software libraries, then those changes might be implemented without undergoing the appropriate testing and approvals that are part of a robust change management process.

This requirement applies to operating systems with software libraries that are accessible and configurable, as in the case of interpreted languages. Software libraries also include privileged programs that execute with escalated privileges. Only qualified and authorized individuals will be allowed to obtain access to information system components for purposes of initiating changes, including upgrades and modifications.

#### Audit

Verify the system-wide shared library files contained in the following directories have mode "0755" or less permissive with the following command:

```
# find -L /lib /lib64 /usr/lib /usr/lib64 -perm /0022 -type f -exec ls -l {} \;
```

If any system-wide shared library file is found to be group-writable or world-writable, this is a finding.

#### Remediation

Configure the library files to be protected from unauthorized access. Run the following command, replacing "[FILE]" with any library file with a mode more permissive than 0755.

```
# chmod 0755 [FILE]
```

#### References

1. NIST SP 800-53 :: CM-5 (6)

2. NIST SP 800-53A :: CM-5 (6).1

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230260
Rule ID: SV-230260r792867
STIG ID: RHEL-08-010330
Severity: CAT II
```

<a id="rec-7-1-26"></a>

### 7.1.26 Ensure the system-wide shared library files are owned by root (Automated)

*PDF pages 1612-1613*

> **Derived for automation** (not CIS text): STIG RHEL-08-010340

#### Profile Applicability

- STIG

#### Description

Library files must be owned by root.

#### Rationale

If the operating system were to allow any user to make changes to software libraries, then those changes might be implemented without undergoing the appropriate testing and approvals that are part of a robust change management process.

This requirement applies to operating systems with software libraries that are accessible and configurable, as in the case of interpreted languages. Software libraries also include privileged programs that execute with escalated privileges. Only qualified and authorized individuals will be allowed to obtain access to information system components for purposes of initiating changes, including upgrades and modifications.

#### Audit

Verify the system-wide shared library files are owned by "root" with the following command:

```
# find -L /lib /lib64 /usr/lib /usr/lib64 ! -user root -exec ls -l {} \;
```

If any system wide shared library file is returned, this is a finding.

#### Remediation

Configure the system-wide shared library files (/lib, /lib64, /usr/lib and /usr/lib64) to be protected from unauthorized access. Run the following command, replacing "[FILE]" with any library file not owned by "root".

```
# chown root [FILE]
```

#### References

1. NIST SP 800-53 :: CM-5 (6)

2. NIST SP 800-53A :: CM-5 (6).1

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230261
Rule ID: SV-230261r627750
STIG ID: RHEL-08-010340

Severity: CAT II
```

<a id="rec-7-1-27"></a>

### 7.1.27 Ensure the system-wide shared library files are group- owned by root (Automated)

*PDF pages 1614-1615*

> **Derived for automation** (not CIS text): STIG RHEL-08-010350

#### Profile Applicability

- STIG

#### Description

Library files must be group-owned by root or a system account.

#### Rationale

If the operating system were to allow any user to make changes to software libraries, then those changes might be implemented without undergoing the appropriate testing and approvals that are part of a robust change management process.

This requirement applies to operating systems with software libraries that are accessible and configurable, as in the case of interpreted languages. Software libraries also include privileged programs that execute with escalated privileges. Only qualified and authorized individuals will be allowed to obtain access to information system components for purposes of initiating changes, including upgrades and modifications.

#### Audit

Verify the system-wide shared library files are group-owned by "root" with the following command:

```
# find -L /lib /lib64 /usr/lib /usr/lib64 ! -group root -exec ls -l {} \;
```

If any system wide shared library file is returned and is not group-owned by a required system account, this is a finding.

#### Remediation

Configure the system-wide shared library files (/lib, /lib64, /usr/lib and /usr/lib64) to be protected from unauthorized access. Run the following command, replacing "[FILE]" with any library file not group-owned by "root".

```
# chgrp root [FILE]
```

#### References

1. NIST SP 800-53 :: CM-5 (6)

2. NIST SP 800-53A :: CM-5 (6).1

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230262
Rule ID: SV-230262r627750
STIG ID: RHEL-08-010350
Severity: CAT II
```

## 7.2 Local User and Group Settings

This section provides guidance on securing aspects of the local users and groups.

**Note:** The recommendations in this section check local users and groups. Any users or groups from other sources such as LDAP will not be audited. In a domain environment similar checks should be performed against domain users and groups.

<a id="rec-7-2-1"></a>

### 7.2.1 Ensure accounts in /etc/passwd use shadowed passwords (Automated)

*PDF pages 1617-1619*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Local accounts can uses shadowed passwords. With shadowed passwords, The passwords are saved in shadow password file, `/etc/shadow`, encrypted by a salted one-way hash. Accounts with a shadowed password have an `x` in the second field in `/etc/passwd`.

#### Rationale

The `/etc/passwd` file also contains information like user ID's and group ID's that are used by many system programs. Therefore, the `/etc/passwd` file must remain world readable. In spite of encoding the password with a randomly-generated one-way hash function, an attacker could still break the system if they got access to the `/etc/passwd` file. This can be mitigated by using shadowed passwords, thus moving the passwords in the `/etc/passwd` file to `/etc/shadow`. The `/etc/shadow` file is set so only root will be able to read and write. This helps mitigate the risk of an attacker gaining access to the encoded passwords with which to perform a dictionary attack.

**Note:**

- All accounts must have passwords or be locked to prevent the account from being used by an unauthorized user.

- A user account with an empty second field in `/etc/passwd` allows the account to be logged into by providing only the username.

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

Investigate to determine if the account is logged in and what it is being used for, to determine if it needs to be forced off.

#### References

1. NIST SP 800-53 Rev. 5: IA-5

2. PWCONV(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.11 Encrypt Sensitive Data at Rest<br>Encrypt sensitive data at rest on servers, applications, and databases containing sensitive data. Storage-layer encryption, also known as server-side encryption, meets the minimum requirement of this Safeguard. Additional encryption methods may include application-layer encryption, also known as client-side encryption, where access to the data storage device(s) does not permit access to the plain-text data. |  | ● | ● |
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  | ● | ● |

#### Additional Information

The `pwconv` command creates shadow from `passwd` and an optionally existing `shadow`.

- The `pwunconv` command creates `passwd` from `passwd` and `shadow` and then removes `shadow`.

- The `grpconv` command creates `gshadow` from `group` and an optionally existing `gshadow`.

- The `grpunconv` command creates `group` from `group` and `gshadow` and then removes `gshadow`.

These four programs all operate on the normal and shadow password and group files: `/etc/passwd`, `/etc/group`, `/etc/shadow`, and `/etc/gshadow`.

Each program acquires the necessary locks before conversion. `pwconv` and `grpconv` are similar. First, entries in the shadowed file which don't exist in the main file are removed. Then, shadowed entries which don't have `x' as the password in the` `main file are updated. Any missing shadowed entries are added.` `Finally, passwords in the main file are replaced with` x'. These programs can be used for initial conversion as well to update the shadowed file if the main file is edited by hand.

`pwconv` will use the values of `PASS_MIN_DAYS`, `PASS_MAX_DAYS`, and `PASS_WARN_AGE` from /etc/login.defs when adding new entries to /etc/shadow.

`pwunconv` and `grpunconv` are similar. Passwords in the main file are updated from the shadowed file. Entries which exist in the main file but not in the shadowed file are left alone. Finally, the shadowed file is removed. Some password aging information is lost by `pwunconv`. It will convert what it can.

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1003, T1003.008 TA0003 M1027

<a id="rec-7-2-2"></a>

### 7.2.2 Ensure /etc/shadow password fields are not empty (Automated)

*PDF pages 1620-1621*

> **Derived for automation** (not CIS text): STIG RHEL-08-010121

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

- STIG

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

#### References

1. NIST SP 800-53 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version 1, Release: 14 Benchmark Date: 24 APR 2024

Vul ID: V-251706
Rule ID: SV-251706r809342
STIG ID: RHEL-08-010121
Severity: CAT II
```

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.001, T1078.003 TA0003 M1027

<a id="rec-7-2-3"></a>

### 7.2.3 Ensure all groups in /etc/passwd exist in /etc/group (Automated)

*PDF pages 1622-1623*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Over time, system administration errors and changes can lead to groups being defined in `/etc/passwd` but not in `/etc/group` .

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

Nothing should be returned

#### Remediation

Analyze the output of the Audit step above and perform the appropriate action to correct any discrepancies found.

#### References

1. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v8 | 14.6 Train Workforce Members on Recognizing and Reporting Security Incidents<br>Train workforce members to be able to recognize a potential incident and be able to report such an incident. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1222, T1222.002 TA0003 M1027

<a id="rec-7-2-4"></a>

### 7.2.4 Ensure shadow group is empty (Automated)

*PDF pages 1624-1625*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The shadow group allows system programs which require access the ability to read the /etc/shadow file. No users should be assigned to the shadow group.

#### Rationale

Any users assigned to the shadow group would be granted read access to the /etc/shadow file. If attackers can gain read access to the `/etc/shadow` file, they can easily run a password cracking program against the hashed passwords to break them. Other security information that is stored in the `/etc/shadow` file (such as expiration) could also be useful to subvert additional user accounts.

#### Audit

Run the following commands and verify no results are returned:

```
# awk -F: '($1=="shadow") {print $NF}' /etc/group
# awk -F: '($4 == '"$(getent group shadow | awk -F: '{print $3}' | xargs)"')
{print "  - user: \"" $1 "\" primary group is the shadow group"}' /etc/passwd
```

#### Remediation

Run the following command to remove all users from the shadow group

```
# sed -ri 's/(^shadow:[^:]*:[^:]*:)([^:]+$)/\1/' /etc/group
```

Change the primary group of any users with shadow as their primary group.

```
# usermod -g <primary group> <user>
```

#### References

1. NIST SP 800-53 Rev. 5: IA-5

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1003, T1003.008 TA0005 M1022

<a id="rec-7-2-5"></a>

### 7.2.5 Ensure no duplicate UIDs exist (Automated)

*PDF pages 1626-1627*

> **Derived for automation** (not CIS text): STIG RHEL-08-020240

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

- STIG

#### Description

Although the `useradd` program will not let you create a duplicate User ID (UID), it is possible for an administrator to manually edit the `/etc/passwd` file and change the UID field.

#### Rationale

Users must be assigned unique UIDs for accountability and to ensure appropriate access protections.

Satisfies: SRG-OS-000104-GPOS-00051, SRG-OS-000121-GPOS-00062, SRG-OS-000042-GPOS-00020

#### Audit

Run the following script and verify no results are returned:

```
#!/usr/bin/env bash

{
  while read -r l_count l_uid; do
    if [ "$l_count" -gt 1 ]; then
      echo -e "Duplicate UID: \"$l_uid\" Users: \"$(awk -F: '($3 == n) { print $1 }' n=$l_uid /etc/passwd | xargs)\""
    fi
  done < <(cut -f3 -d":" /etc/passwd | sort -n | uniq -c)
}
```

#### Remediation

Based on the results of the audit script, establish unique UIDs and review all files owned by the shared UIDs to determine which UID they are supposed to belong to.

#### References

1. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

2. NIST SP 800-53A :: IA-2.1

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version 1, Release: 14 Benchmark Date: 24 APR 2024

Vul ID: V-230371
Rule ID: SV-230371r627750
STIG ID: RHEL-08-020240
Severity: CAT II
```

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.001, T1078.003 TA0005 M1027

<a id="rec-7-2-6"></a>

### 7.2.6 Ensure no duplicate GIDs exist (Automated)

*PDF pages 1628-1629*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Although the `groupadd` program will not let you create a duplicate Group ID (GID), it is possible for an administrator to manually edit the `/etc/group` file and change the GID field.

#### Rationale

User groups must be assigned unique GIDs for accountability and to ensure appropriate access protections.

#### Audit

Run the following script and verify no results are returned:

```
#!/usr/bin/env bash

{
   while read -r l_count l_gid; do
      if [ "$l_count" -gt 1 ]; then
      echo -e "Duplicate GID: \"$l_gid\" Groups: \"$(awk -F: '($3 == n) { print $1 }' n=$l_gid /etc/group | xargs)\""
    fi
  done < <(cut -f3 -d":" /etc/group | sort -n | uniq -c)
}
```

#### Remediation

Based on the results of the audit script, establish unique GIDs and review all files owned by the shared GID to determine which group they are supposed to belong to.

#### References

1. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

#### Additional Information

You can also use the `grpck` command to check for other inconsistencies in the `/etc/group` file.

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.001, T1078.003 TA0005 M1027

<a id="rec-7-2-7"></a>

### 7.2.7 Ensure no duplicate user names exist (Automated)

*PDF pages 1630-1631*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Although the `useradd` program will not let you create a duplicate user name, it is possible for an administrator to manually edit the `/etc/passwd` file and change the user name.

#### Rationale

If a user is assigned a duplicate user name, it will create and have access to files with the first UID for that username in `/etc/passwd` . For example, if "test4" has a UID of 1000 and a subsequent "test4" entry has a UID of 2000, logging in as "test4" will use UID 1000. Effectively, the UID is shared, which is a security problem.

#### Audit

Run the following script and verify no results are returned:

```
#!/usr/bin/env bash

{
   while read -r l_count l_user; do
      if [ "$l_count" -gt 1 ]; then
         echo -e "Duplicate User: \"$l_user\" Users: \"$(awk -F: '($1 == n) { print $1 }' n=$l_user /etc/passwd | xargs)\""
      fi
   done < <(cut -f1 -d":" /etc/group | sort -n | uniq -c)
}
```

#### Remediation

Based on the results of the audit script, establish unique user names for the users. File ownerships will automatically reflect the change as long as the users have unique UIDs.

#### References

1. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.001, T1078.003 TA0004 M1027

<a id="rec-7-2-8"></a>

### 7.2.8 Ensure no duplicate group names exist (Automated)

*PDF pages 1632-1633*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Although the `groupadd` program will not let you create a duplicate group name, it is possible for an administrator to manually edit the `/etc/group` file and change the group name.

#### Rationale

If a group is assigned a duplicate group name, it will create and have access to files with the first GID for that group in `/etc/group` . Effectively, the GID is shared, which is a security problem.

#### Audit

Run the following script and verify no results are returned:

```
#!/usr/bin/env bash

{
   while read -r l_count l_group; do
      if [ "$l_count" -gt 1 ]; then
         echo -e "Duplicate Group: \"$l_group\" Groups: \"$(awk -F: '($1 == n) { print $1 }' n=$l_group /etc/group | xargs)\""
      fi
   done < <(cut -f1 -d":" /etc/group | sort -n | uniq -c)
}
```

#### Remediation

Based on the results of the audit script, establish unique names for the user groups. File group ownerships will automatically reflect the change as long as the groups have unique GIDs.

#### References

1. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.001, T1078.003 TA0004 M1027

<a id="rec-7-2-9"></a>

### 7.2.9 Ensure local interactive user home directories are configured (Automated)

*PDF pages 1634-1638*

> **Derived for automation** (not CIS text): STIG RHEL-08-010720

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

- STIG

#### Description

The user home directory is space defined for the particular user to set local environment variables and to store personal files. While the system administrator can establish secure permissions for users' home directories, the users can easily override these. Users can be defined in `/etc/passwd` without a home directory or with a home directory that does not actually exist.

#### Rationale

Since the user is accountable for files stored in the user home directory, the user must be the owner of the directory. Group or world-writable user home directories may enable malicious users to steal or modify other users' data or to gain another user's system privileges. If the user's home directory does not exist or is unassigned, the user will be placed in "/" and will not be able to write any files or have local environment variables set.

#### Audit

Run the following script to Ensure:

- local interactive user home directories exist

- Ensure local interactive users own their home directories

- Ensure local interactive user home directories are mode 750 or more restrictive

```
#!/usr/bin/env bash

{
   l_output="" l_output2="" l_heout2="" l_hoout2="" l_haout2=""
   l_valid_shells="^($( awk -F\/ '$NF != "nologin" {print}' /etc/shells | sed -rn '/^\//{s,/,\\\\/,g;p}' | paste -s -d '|' - ))$"
   unset a_uarr && a_uarr=() # Clear and initialize array
   while read -r l_epu l_eph; do # Populate array with users and user home location
      a_uarr+=("$l_epu $l_eph")
   done <<< "$(awk -v pat="$l_valid_shells" -F: '$(NF) ~ pat { print $1 " " $(NF-1) }' /etc/passwd)"
   l_asize="${#a_uarr[@]}" # Here if we want to look at number of users before proceeding
   [ "$l_asize " -gt "10000" ] && echo -e "\n  ** INFO **\n  - \"$l_asize\" Local interactive users found on the system\n  - This may be a long running check\n"
   while read -r l_user l_home; do
      if [ -d "$l_home" ]; then
         l_mask='0027'
         l_max="$( printf '%o' $(( 0777 & ~$l_mask)) )"
         while read -r l_own l_mode; do
            [ "$l_user" != "$l_own" ] && l_hoout2="$l_hoout2\n  - User: \"$l_user\" Home \"$l_home\" is owned by: \"$l_own\""
            if [ $(( $l_mode & $l_mask )) -gt 0 ]; then
               l_haout2="$l_haout2\n  - User: \"$l_user\" Home \"$l_home\" is mode: \"$l_mode\" should be mode: \"$l_max\" or more restrictive"
            fi
         done <<< "$(stat -Lc '%U %#a' "$l_home")"
      else
         l_heout2="$l_heout2\n  - User: \"$l_user\" Home \"$l_home\" Doesn't exist"
      fi
   done <<< "$(printf '%s\n' "${a_uarr[@]}")"
   [ -z "$l_heout2" ] && l_output="$l_output\n   - home directories exist" || l_output2="$l_output2$l_heout2"
   [ -z "$l_hoout2" ] && l_output="$l_output\n   - own their home directory" || l_output2="$l_output2$l_hoout2"
   [ -z "$l_haout2" ] && l_output="$l_output\n   - home directories are mode: \"$l_max\" or more restrictive" || l_output2="$l_output2$l_haout2"
   [ -n "$l_output" ] && l_output="  - All local interactive users:$l_output"
   if [ -z "$l_output2" ]; then # If l_output2 is empty, we pass
      echo -e "\n- Audit Result:\n  ** PASS **\n - * Correctly configured * :\n$l_output"
   else
      echo -e "\n- Audit Result:\n  ** FAIL **\n - * Reasons for audit failure * :\n$l_output2"
      [ -n "$l_output" ] && echo -e "\n- * Correctly configured * :\n$l_output"
   fi
}
```

#### Remediation

If a local interactive users' home directory is undefined and/or doesn't exist, follow local site policy and perform one of the following:

- Lock the user account

- Remove the user from the system

- create a directory for the user. If undefined, edit `/etc/passwd` and add the absolute path to the directory to the last field of the user.

Run the following script to:

- Remove excessive permissions from local interactive users home directories

- Update the home directory's owner

```
#!/usr/bin/env bash

{
   l_output2=""
   l_valid_shells="^($( awk -F\/ '$NF != "nologin" {print}' /etc/shells | sed -rn '/^\//{s,/,\\\\/,g;p}' | paste -s -d '|' - ))$"
   unset a_uarr && a_uarr=() # Clear and initialize array
   while read -r l_epu l_eph; do # Populate array with users and user home location
      a_uarr+=("$l_epu $l_eph")
   done <<< "$(awk -v pat="$l_valid_shells" -F: '$(NF) ~ pat { print $1 " " $(NF-1) }' /etc/passwd)"
   l_asize="${#a_uarr[@]}" # Here if we want to look at number of users before proceeding
   [ "$l_asize " -gt "10000" ] && echo -e "\n  ** INFO **\n  - \"$l_asize\" Local interactive users found on the system\n  - This may be a long running process\n"
   while read -r l_user l_home; do
      if [ -d "$l_home" ]; then
         l_mask='0027'
         l_max="$( printf '%o' $(( 0777 & ~$l_mask)) )"
         while read -r l_own l_mode; do
            if [ "$l_user" != "$l_own" ]; then
               l_output2="$l_output2\n  - User: \"$l_user\" Home \"$l_home\" is owned by: \"$l_own\"\n  -  changing ownership to: \"$l_user\"\n"
               chown "$l_user" "$l_home"
            fi
            if [ $(( $l_mode & $l_mask )) -gt 0 ]; then
               l_output2="$l_output2\n  - User: \"$l_user\" Home \"$l_home\" is mode: \"$l_mode\" should be mode: \"$l_max\" or more restrictive\n  - removing excess permissions\n"
               chmod g-w,o-rwx "$l_home"
            fi
         done <<< "$(stat -Lc '%U %#a' "$l_home")"
      else
         l_output2="$l_output2\n  - User: \"$l_user\" Home \"$l_home\" Doesn't exist\n  -  Please create a home in accordance with local site policy"
      fi
   done <<< "$(printf '%s\n' "${a_uarr[@]}")"
   if [ -z "$l_output2" ]; then # If l_output2 is empty, we pass
      echo -e " - No modification needed to local interactive users home directories"
   else
      echo -e "\n$l_output2"
   fi
}
```

#### References

1. NIST SP 800-53 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version 1, Release: 14 Benchmark Date: 24 APR 2024

Vul ID: 230320
Rule ID: SV-230320r627750
STIG ID: RHEL-08-010720
Severity: CAT II

GROUP ID: V-230321
RULE ID: SV-230321r627750
STIG ID: RHEL-08-010730
SEVERITY: CAT II

Vul ID: V-230323
Rule ID: SV-230323r627750
STIG ID: RHEL-08-010750
Severity: CAT II
```

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1222, T1222.002 TA0005 M1022

<a id="rec-7-2-10"></a>

### 7.2.10 Ensure local interactive user dot files access is configured (Automated)

*PDF pages 1639-1644*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

While the system administrator can establish secure permissions for users' "dot" files, the users can easily override these.

- `.forward` file specifies an email address to forward the user's mail to.

- `.rhost` file provides the "remote authentication" database for the rcp, rlogin, and rsh commands and the rcmd() function. These files bypass the standard password-based user authentication mechanism. They specify remote hosts and users that are considered trusted (i.e. are allowed to access the local system without supplying a password)

- `.netrc` file contains data for logging into a remote host or passing authentication to an API.

- `.bash_history` file keeps track of the user’s commands.

#### Rationale

User configuration files with excessive or incorrect access may enable malicious users to steal or modify other users' data or to gain another user's system privileges.

#### Audit

Run the following script to verify local interactive user dot files:

- Don't include `.forward`, `.rhost`, or `.netrc` files

- Are mode 0644 or more restrictive

- Are owned by the local interactive user

- Are group owned by the user's primary group

- `.bash_history` is mode 0600 or more restrictive

**Note:** If a `.netrc` file is required, and follows local site policy, it should be mode `0600` or more restrictive.

```
#!/usr/bin/env bash

{
   a_output2=(); a_output3=()
   l_maxsize="1000" # Maximum number of local interactive users before warning (Default 1,000)
   l_valid_shells="^($( awk -F\/ '$NF != "nologin" {print}' /etc/shells | sed -rn '/^\//{s,/,\\\\/,g;p}' | paste -s -d '|' - ))$"
   a_user_and_home=() # Create array with local users and their home directories
   while read -r l_local_user l_local_user_home; do # Populate array with users and user home location
      [[ -n "$l_local_user" && -n "$l_local_user_home" ]] && a_user_and_home+=("$l_local_user:$l_local_user_home")
   done <<< "$(awk -v pat="$l_valid_shells" -F: '$(NF) ~ pat { print $1 " " $(NF-1) }' /etc/passwd)"
   l_asize="${#a_user_and_home[@]}" # Here if we want to look at number of users before proceeding
   [ "${#a_user_and_home[@]}" -gt "$l_maxsize" ] && printf '%s\n' "" "  ** INFO **" \
   "  - \"$l_asize\" Local interactive users found on the system" \
   "  - This may be a long running check" ""
   file_access_chk()
   {
      a_access_out=()
      l_max="$( printf '%o' $(( 0777 & ~$l_mask)) )"
      if [ $(( $l_mode & $l_mask )) -gt 0 ]; then
         a_access_out+=("  - File: \"$l_hdfile\" is mode: \"$l_mode\" and should be mode: \"$l_max\" or more restrictive")
      fi
      if [[ ! "$l_owner" =~ ($l_user) ]]; then
         a_access_out+=("  - File: \"$l_hdfile\" owned by: \"$l_owner\" and should be owned by \"${l_user//|/ or }\"")
      fi
      if [[ ! "$l_gowner" =~ ($l_group) ]]; then
         a_access_out+=("  - File: \"$l_hdfile\" group owned by: \"$l_gowner\" and should be group owned by \"${l_group//|/ or }\"")
      fi
   }
   while IFS=: read -r l_user l_home; do
      a_dot_file=(); a_netrc=(); a_netrc_warn=(); a_bhout=(); a_hdirout=()
      if [ -d "$l_home" ]; then
         l_group="$(id -gn "$l_user" | xargs)";l_group="${l_group// /|}"
         while IFS= read -r -d $'\0' l_hdfile; do
            while read -r l_mode l_owner l_gowner; do
               case "$(basename "$l_hdfile")" in
                  .forward | .rhost )
                     a_dot_file+=("  - File: \"$l_hdfile\" exists") ;;
                  .netrc )
                     l_mask='0177'; file_access_chk
                     if [ "${#a_access_out[@]}" -gt 0 ]; then
                        a_netrc+=("${a_access_out[@]}")
                     else
                        a_netrc_warn+=("   - File: \"$l_hdfile\" exists")
                     fi ;;
                  .bash_history )
                     l_mask='0177'; file_access_chk
                     [ "${#a_access_out[@]}" -gt 0 ] && a_bhout+=("${a_access_out[@]}") ;;
                  * )
                     l_mask='0133'; file_access_chk
                     [ "${#a_access_out[@]}" -gt 0 ] && a_hdirout+=("${a_access_out[@]}") ;;
               esac
            done < <(stat -Lc '%#a %U %G' "$l_hdfile")
         done < <(find "$l_home" -xdev -type f -name '.*' -print0)
      fi
      if [[ "${#a_dot_file[@]}" -gt 0 || "${#a_netrc[@]}" -gt 0 || "${#a_bhout[@]}" -gt 0 || "${#a_hdirout[@]}" -gt 0 ]]; then
         a_output2+=(" - User: \"$l_user\" Home Directory: \"$l_home\"" "${a_dot_file[@]}" "${a_netrc[@]}" "${a_bhout[@]}" "${a_hdirout[@]}")
      fi
      [ "${#a_netrc_warn[@]}" -gt 0 ] && a_output3+=(" - User: \"$l_user\" Home Directory: \"$l_home\"" "${a_netrc_warn[@]}")
   done <<< "$(printf '%s\n' "${a_user_and_home[@]}")"
   if [ "${#a_output2[@]}" -le 0 ]; then # If l_output2 is empty, we pass
      [ "${#a_output3[@]}" -gt 0 ] && printf '%s\n' "  ** WARNING **" "${a_output3[@]}"
      printf '%s\n' "- Audit Result:" "  ** PASS **"
   else
      printf '%s\n' "- Audit Result:" "  ** FAIL **" " - * Reasons for audit failure * :" "${a_output2[@]}" ""
      [ "${#a_output3[@]}" -gt 0 ] && printf '%s\n' "  ** WARNING **" "${a_output3[@]}"
   fi
}
```

#### Remediation

Making global modifications to users' files without alerting the user community can result in unexpected outages and unhappy users. Therefore, it is recommended that a monitoring policy be established to report user dot file permissions and determine the action to be taken in accordance with site policy. The following script will:

- remove excessive permissions on `dot` files within interactive users' home directories

- change ownership of `dot` files within interactive users' home directories to the user

- change group ownership of `dot` files within interactive users' home directories to the user's primary group

- list `.forward` and `.rhost` files to be investigated and manually deleted

```
#!/usr/bin/env bash

{
   a_output2=(); a_output3=()
   l_maxsize="1000" # Maximum number of local interactive users before warning (Default 1,000)
   l_valid_shells="^($( awk -F\/ '$NF != "nologin" {print}' /etc/shells | sed -rn '/^\//{s,/,\\\\/,g;p}' | paste -s -d '|' - ))$"
   a_user_and_home=() # Create array with local users and their home directories
   while read -r l_local_user l_local_user_home; do # Populate array with users and user home location
      [[ -n "$l_local_user" && -n "$l_local_user_home" ]] && a_user_and_home+=("$l_local_user:$l_local_user_home")
   done <<< "$(awk -v pat="$l_valid_shells" -F: '$(NF) ~ pat { print $1 " " $(NF-1) }' /etc/passwd)"
   l_asize="${#a_user_and_home[@]}" # Here if we want to look at number of users before proceeding
   [ "${#a_user_and_home[@]}" -gt "$l_maxsize" ] && printf '%s\n' "" "  ** INFO **" \
   "  - \"$l_asize\" Local interactive users found on the system" \
   "  - This may be a long running check" ""
   file_access_fix()
   {
      a_access_out=()
      l_max="$( printf '%o' $(( 0777 & ~$l_mask)) )"
      if [ $(( $l_mode & $l_mask )) -gt 0 ]; then
         printf '%s\n' "" "  - File: \"$l_hdfile\" is mode: \"$l_mode\" and should be mode: \"$l_max\" or more restrictive" \
         "     Updating file: \"$l_hdfile\" to be mode: \"$l_max\" or more restrictive"
         chmod "$l_change" "$l_hdfile"
      fi
      if [[ ! "$l_owner" =~ ($l_user) ]]; then
         printf '%s\n' "" "  - File: \"$l_hdfile\" owned by: \"$l_owner\" and should be owned by \"${l_user//|/ or }\"" \
         "     Updating file: \"$l_hdfile\" to be owned by \"${l_user//|/ or
}\""
         chown "$l_user" "$l_hdfile"
      fi
      if [[ ! "$l_gowner" =~ ($l_group) ]]; then
         printf '%s\n' "" "  - File: \"$l_hdfile\" group owned by: \"$l_gowner\" and should be group owned by \"${l_group//|/ or }\"" \
         "     Updating file: \"$l_hdfile\" to be group owned by \"${l_group//|/ or }\""
         chgrp "$l_group" "$l_hdfile"
      fi
   }
   while IFS=: read -r l_user l_home; do
      a_dot_file=(); a_netrc=(); a_netrc_warn=(); a_bhout=(); a_hdirout=()
      if [ -d "$l_home" ]; then
         l_group="$(id -gn "$l_user" | xargs)";l_group="${l_group// /|}"
         while IFS= read -r -d $'\0' l_hdfile; do
            while read -r l_mode l_owner l_gowner; do
               case "$(basename "$l_hdfile")" in
                  .forward | .rhost )
                     a_dot_file+=("  - File: \"$l_hdfile\" exists" " Please review and manually delete this file") ;;
                  .netrc )
                     l_mask='0177'; l_change="u-x,go-rwx"; file_access_fix
                     a_netrc_warn+=("   - File: \"$l_hdfile\" exists") ;;
                  .bash_history )
                     l_mask='0177'; l_change="u-x,go-rwx"; file_access_fix ;;
                  * )
                     l_mask='0133'; l_change="u-x,go-wx"; file_access_fix ;;
               esac
            done < <(stat -Lc '%#a %U %G' "$l_hdfile")
         done < <(find "$l_home" -xdev -type f -name '.*' -print0)
      fi
      [ "${#a_dot_file[@]}" -gt 0 ] && a_output2+=(" - User: \"$l_user\" Home Directory: \"$l_home\"" "${a_dot_file[@]}")
      [ "${#a_netrc_warn[@]}" -gt 0 ] && a_output3+=(" - User: \"$l_user\" Home Directory: \"$l_home\"" "${a_netrc_warn[@]}")
   done <<< "$(printf '%s\n' "${a_user_and_home[@]}")"
   [ "${#a_output3[@]}" -gt 0 ] && printf '%s\n' "" "  ** WARNING **" "${a_output3[@]}" ""
   [ "${#a_output2[@]}" -gt 0 ] && printf '%s\n' "" "${a_output2[@]}"
}
```

#### References

1. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1222, T1222.001, T1222.002, T1552, T1552.003, T1552.004 TA0005 M1022

<a id="rec-7-2-11"></a>

### 7.2.11 Ensure all files and directories in the local interactive user home directory are group-owned by a group that the user is a member of (Automated)

*PDF pages 1645-1646*

> **Derived for automation** (not CIS text): /home/smithj/<file group=smithj; STIG RHEL-08-010741

#### Profile Applicability

- STIG

#### Description

The operating system must be configured so that all files and directories contained in local interactive user home directories are group-owned by a group of which the home directory owner is a member.

#### Rationale

If a local interactive user's files are group-owned by a group of which the user is not a member, unintended users may be able to access them.

#### Audit

Verify all files and directories in a local interactive user home directory are group-owned by a group that the user is a member of. Check the group owner of all files and directories in a local interactive user's home directory with the following command: Note: The example will be for the user "smithj", who has a home directory of "/home/smithj".

```
# ls -lLR /<home directory>/<users home directory>/
-rw-r--r-- 1 smithj smithj 18 Mar 5 17:06 file1
-rw-r--r-- 1 smithj smithj 193 Mar 5 17:06 file2
-rw-r--r-- 1 smithj sa 231 Mar 5 17:06 file3
```

If any files found with a group-owner different from the home directory user private group, check to see if the user is a member of that group with the following command:

```
# grep smithj /etc/group
sa:x:100:juan,shelley,bob,smithj
smithj:x:521:smithj
```

If any files or directories are group owned by a group that the directory owner is not a member of, this is a finding.

#### Remediation

Change the group of a local interactive user's files and directories to a group that the interactive user is a member. To change the group owner of a local interactive user's files and directories, use the following command: Note: The example will be for the user smithj, who has a home directory of "/home/smithj" and is a member of the users group.

```
# chgrp smithj /home/smithj/<file or directory>
```

#### References

1. NIST SP 800-53 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version 1, Release: 3 Benchmark Date: 23 Jul 2021

Vul ID: V-244532
Rule ID: SV-244532r743845
STIG ID: RHEL-08-010741
Severity: CAT II
```

<a id="rec-7-2-12"></a>

### 7.2.12 Ensure all files and directories in a local interactive user home directory are mode 0750 or more restrictive (Automated)

*PDF pages 1647-1648*

> **Derived for automation** (not CIS text): /home/smithj/<file mode=0750; STIG RHEL-08-010731

#### Profile Applicability

- STIG

#### Description

All local interactive user home directory files must have mode "0750" or less permissive.

#### Rationale

Excessive permissions on local interactive user home directories may allow unauthorized access to user files by other users.

#### Audit

Verify all files and directories contained in a local interactive user home directory, excluding local initialization files, have a mode of "0750". Files that begin with a "." are excluded from this requirement. Note: The example will be for the user "smithj", who has a home directory of "/home/smithj".

```
# ls -lLR /home/smithj
-rwxr-x--- 1 smithj smithj 18 Mar 5 17:06 file1
-rwxr----- 1 smithj smithj 193 Mar 5 17:06 file2
-rw-r-x--- 1 smithj smithj 231 Mar 5 17:06 file3
```

If any files or directories are found with a mode more permissive than "0750", this is a finding.

#### Remediation

Set the mode on files and directories in the local interactive user home directory with the following command: Note: The example will be for the user smithj, who has a home directory of "/home/smithj" and is a member of the users group.

```
# chmod 0750 /home/smithj/<file or directory>
```

#### References

1. NIST SP 800-53 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-244531
Rule ID: SV-244531r743842
STIG ID: RHEL-08-010731
Severity: CAT II
```

<a id="rec-7-2-13"></a>

### 7.2.13 Ensure all local initialization files are mode 0740 or more restrictive (Automated)

*PDF pages 1649-1650*

> **Derived for automation** (not CIS text): /home/smithj/.<INIT_FILE> mode=g-wx,o-rwx; STIG RHEL-08-010770

#### Profile Applicability

- STIG

#### Description

All local initialization files must have mode "0740" or less permissive.

#### Rationale

Local initialization files are used to configure the user's shell environment upon logon. Malicious modification of these files could compromise accounts upon logon.

#### Audit

Verify that all local initialization files have a mode of "0740" or less permissive with the following command: Note: The example will be for the "smithj" user, who has a home directory of "/home/smithj".

```
# ls -al /home/smithj/.[^.]* | more

-rwxr-xr-x 1 smithj users 896 Mar 10 2011 .profile
-rwxr-xr-x 1 smithj users 497 Jan 6 2007 .login
-rwxr-xr-x 1 smithj users 886 Jan 6 2007 .something
```

If any local initialization files have a mode more permissive than "0740", this is a finding.

#### Remediation

Set the mode of the local initialization files to "0740" with the following command: Note: The example will be for the smithj user, who has a home directory of "/home/smithj".

```
# chmod g-wx,o-rwx /home/smithj/.<INIT_FILE>
```

#### References

1. NIST SP 800-53 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230325
Rule ID: SV-230325r917879
STIG ID: RHEL-08-010770
Severity: CAT II
```

<a id="rec-7-2-14"></a>

### 7.2.14 Ensure local interactive user home directories group-owner is their primary GID (Automated)

*PDF pages 1651-1652*

> **Derived for automation** (not CIS text): /home/smithj group=users; STIG RHEL-08-010740

#### Profile Applicability

- STIG

#### Description

All local interactive user home directories must be group-owned by the home directory owner’s primary group.

#### Rationale

If the Group Identifier (GID) of a local interactive user’s home directory is not the same as the primary GID of the user, this would allow unauthorized access to the user’s files, and users that share the same group may not be able to access files that they legitimately should.

#### Audit

Verify the assigned home directory of all local interactive users is group-owned by that user’s primary GID with the following command: Note: This may miss local interactive users that have been assigned a privileged UID. Evidence of interactive use may be obtained from a number of log files containing system logon information. The returned directory "/home/smithj" is used as an example.

```
# ls -ld $(awk -F: '($3>=1000)&&($7 !~ /nologin/){print $6}' /etc/passwd)

drwxr-x--- 2 smithj admin 4096 Jun 5 12:41 smithj
```

Check the user's primary group with the following command:

```
# grep $(grep smithj /etc/passwd | awk -F: ‘{print $4}’) /etc/group

admin:x:250:smithj,jonesj,jacksons
```

<details><summary>Corrected copy (not CIS text): typographic quotes/dashes from the word processor replaced by ASCII</summary>

```
# grep $(grep smithj /etc/passwd | awk -F: '{print $4}') /etc/group

admin:x:250:smithj,jonesj,jacksons
```

</details>

If the user home directory referenced in "/etc/passwd" is not group-owned by that user’s primary GID, this is a finding.

#### Remediation

Change the group owner of a local interactive user’s home directory to the group found in "/etc/passwd". To change the group owner of a local interactive user’s home directory, use the following command: Note: The example will be for the user "smithj", who has a home directory of "/home/smithj", and has a primary group of users.

```
# chgrp users /home/smithj
```

#### References

1. NIST SP 800-53 Revision 5 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

GROUP ID: V-230322
RULE ID: SV-230322r880717
STIG ID: RHEL-08-010740
SEVERITY: CAT II
```

<a id="rec-7-2-15"></a>

### 7.2.15 Ensure file executable search path statements do not share sensitive home directory information (Manual)

*PDF pages 1653-1654*

> **Derived for automation** (not CIS text): STIG RHEL-08-010690

#### Profile Applicability

- STIG

#### Description

Executable search paths within the initialization files of all local interactive operating system users must only contain paths that resolve to the system default or the users home directory.

#### Rationale

The executable search path (typically the PATH environment variable) contains a list of directories for the shell to search to find executables. If this path includes the current working directory (other than the user's home directory), executables in these directories may be executed instead of system commands. This variable is formatted as a colon-separated list of directories. If there is an empty entry, such as a leading or trailing colon or two consecutive colons, this is interpreted as the current working directory. If deviations from the default system search path for the local interactive user are required, they must be documented with the Information System Security Officer (ISSO).

#### Audit

Verify that all local interactive user initialization file executable search path statements do not contain statements that will reference a working directory other than user home directories with the following commands:

```
# grep -i path /home/*/.*

/home/[localinteractiveuser]/.bash_profile:PATH=$PATH:$HOME/.local/bin:$HOME/bin
/home/[localinteractiveuser]/.bash_profile:export PATH
```

If any local interactive user initialization files have executable search path statements that include directories outside of their home directory and is not documented with the ISSO as an operational requirement, this is a finding.

#### Remediation

Edit the local interactive user initialization files to change any PATH variable statements that reference directories other than their home directory. If a local interactive user requires path variables to reference a directory owned by the application, it must be documented with the ISSO.

#### References

1. NIST SP 800-53 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230317
Rule ID: SV-230317r792896
STIG ID: RHEL-08-010690
Severity: CAT II
```
