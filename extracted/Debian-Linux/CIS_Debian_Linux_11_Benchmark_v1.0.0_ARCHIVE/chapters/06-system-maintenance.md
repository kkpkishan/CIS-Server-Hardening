# CIS Debian Linux 11 Benchmark v1.0.0

[Back to index](../README.md)

## 6 System Maintenance

Recommendations in this section are intended as maintenance and are intended to be checked on a frequent basis to ensure system stability. Many recommendations do not have quick remediations and require investigation into the cause and best fix available and may indicate an attempted breach of system security.

## 6.1 System File Permissions

This section provides guidance on securing aspects of system files and directories.

<a id="rec-6-1-1"></a>

### 6.1.1 Ensure permissions on /etc/passwd are configured (Automated)

*PDF pages 739-740*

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
# stat -Lc "%n %a %u/%U %g/%G" /etc/passwd

/etc/passwd 644 0/root 0/root
```

#### Remediation

Run the following commands to remove excess permissions, set owner, and set group on `/etc/passwd`:

```
# chmod u-x,go-wx /etc/passwd
# chown root:root /etc/passwd
```

#### Default Value

/etc/passwd 644 0/root 0/root

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

**NIST SP 800-53 Rev. 5:**

- AC-3

- MP-2

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1003, T1003.008, T1222, T1222.002 TA0005 M1022

<a id="rec-6-1-2"></a>

### 6.1.2 Ensure permissions on /etc/passwd- are configured (Automated)

*PDF pages 741-742*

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
# stat -Lc "%n %a %u/%U %g/%G" /etc/passwd-

/etc/passwd- 644 0/root 0/root
```

#### Remediation

Run the following commands to remove excess permissions, set owner, and set group on `/etc/passwd-`:

```
# chmod u-x,go-wx /etc/passwd-
# chown root:root /etc/passwd-
```

#### Default Value

/etc/passwd- 644 0/root 0/root

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

**NIST SP 800-53 Rev. 5:**

- AC-3

- MP-2

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1003, T1003.008, T1222, T1222.002 TA0005 M1022

<a id="rec-6-1-3"></a>

### 6.1.3 Ensure permissions on /etc/group are configured (Automated)

*PDF pages 743-744*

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
# stat -Lc "%n %a %u/%U %g/%G" /etc/group

/etc/group 644 0/root 0/root
```

#### Remediation

Run the following commands to remove excess permissions, set owner, and set group on `/etc/group`:

```
# chmod u-x,go-wx /etc/group
# chown root:root /etc/group
```

#### Default Value

/etc/group 644 0/root 0/root

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

**NIST SP 800-53 Rev. 5:**

- AC-3

- MP-2

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1003, T1003.008, T1222, T1222.002 TA0005 M1022

<a id="rec-6-1-4"></a>

### 6.1.4 Ensure permissions on /etc/group- are configured (Automated)

*PDF pages 745-746*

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
# stat -Lc "%n %a %u/%U %g/%G" /etc/group-

/etc/group- 644 0/root 0/root
```

#### Remediation

Run the following commands to remove excess permissions, set owner, and set group on `/etc/group-`:

```
# chmod u-x,go-wx /etc/group-
# chown root:root /etc/group-
```

#### Default Value

/etc/group- 644 0/root 0/root

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

**NIST SP 800-53 Rev. 5:**

- AC-3

- MP-2

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1003, T1003.008, T1222, T1222.002 TA0005 M1022

<a id="rec-6-1-5"></a>

### 6.1.5 Ensure permissions on /etc/shadow are configured (Automated)

*PDF pages 747-748*

> **Derived for automation** (not CIS text): /etc/shadow owner=root group=shadow; /etc/shadow owner=root group=root; /etc/shadow mode=u-x,g-wx,o-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/shadow` file is used to store the information about user accounts that is critical to the security of those accounts, such as the hashed password and other security information.

#### Rationale

If attackers can gain read access to the `/etc/shadow` file, they can easily run a password cracking program against the hashed password to break it. Other security information that is stored in the `/etc/shadow` file (such as expiration) could also be useful to subvert the user accounts.

#### Audit

Run the following command to verify `/etc/shadow` is mode 640 or more restrictive, `Uid` is `0/root` and `Gid` is `0/root`:

```
# stat -Lc "%n %a %u/%U %g/%G" /etc/shadow
```

Example:

```
/etc/shadow 640 0/root 42/shadow
```

#### Remediation

Run **one** of the following commands to set ownership of `/etc/shadow` to `root` and group to either `root` or `shadow`:

```
# chown root:shadow /etc/shadow
  -OR-
# chown root:root /etc/shadow
```

Run the following command to remove excess permissions form `/etc/shadow`:

```
# chmod u-x,g-wx,o-rwx /etc/shadow
```

#### Default Value

/etc/shadow 640 0/root 42/shadow

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

**NIST SP 800-53 Rev. 5:**

- AC-3

- MP-2

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1003, T1003.008, T1222, T1222.002 TA0005 M1022

<a id="rec-6-1-6"></a>

### 6.1.6 Ensure permissions on /etc/shadow- are configured (Automated)

*PDF pages 749-750*

> **Derived for automation** (not CIS text): /etc/shadow- owner=root group=shadow; /etc/shadow- owner=root group=root; /etc/shadow- mode=u-x,g-wx,o-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/shadow-` file is used to store backup information about user accounts that is critical to the security of those accounts, such as the hashed password and other security information.

#### Rationale

It is critical to ensure that the `/etc/shadow-` file is protected from unauthorized access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.

#### Audit

Run the following command to verify `/etc/shadow-` is mode 640 or more restrictive, `Uid` is `0/root` and `Gid` is `0/root`:

```
# stat -Lc "%n %a %u/%U %g/%G" /etc/shadow-
```

Example:

```
/etc/shadow 640 0/root 42/shadow-
```

#### Remediation

Run **one** of the following commands to set ownership of `/etc/shadow-` to `root` and group to either `root` or `shadow`:

```
# chown root:shadow /etc/shadow-
  -OR-
# chown root:root /etc/shadow-
```

Run the following command to remove excess permissions form `/etc/shadow-`:

```
# chmod u-x,g-wx,o-rwx /etc/shadow-
```

#### Default Value

/etc/shadow- 640 0/root 42/shadow

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

**NIST SP 800-53 Rev. 5:**

- AC-3

- MP-2

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1003, T1003.008, T1222, T1222.002 TA0005 M1022

<a id="rec-6-1-7"></a>

### 6.1.7 Ensure permissions on /etc/gshadow are configured (Automated)

*PDF pages 751-752*

> **Derived for automation** (not CIS text): /etc/gshadow owner=root group=shadow; /etc/gshadow owner=root group=root; /etc/gshadow mode=u-x,g-wx,o-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/gshadow` file is used to store the information about groups that is critical to the security of those accounts, such as the hashed password and other security information.

#### Rationale

If attackers can gain read access to the `/etc/gshadow` file, they can easily run a password cracking program against the hashed password to break it. Other security information that is stored in the `/etc/gshadow` file (such as group administrators) could also be useful to subvert the group.

#### Audit

Run the following command to verify `/etc/gshadow` is mode 640 or more restrictive, `Uid` is `0/root` and `Gid` is `0/root`:

```
# stat -Lc "%n %a %u/%U %g/%G" /etc/gshadow
```

Example:

```
/etc/gshadow 640 0/root 42/gshadow
```

#### Remediation

Run **one** of the following commands to set ownership of `/etc/gshadow` to `root` and group to either `root` or `shadow`:

```
# chown root:shadow /etc/gshadow
  -OR-
# chown root:root /etc/gshadow
```

Run the following command to remove excess permissions form `/etc/gshadow`:

```
# chmod u-x,g-wx,o-rwx /etc/gshadow
```

#### Default Value

/etc/gshadow 640 0/root 42/shadow

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

**NIST SP 800-53 Rev. 5:**

- AC-3

- MP-2

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1003, T1003.008, T1222, T1222.002 TA0005 M1022

<a id="rec-6-1-8"></a>

### 6.1.8 Ensure permissions on /etc/gshadow- are configured (Automated)

*PDF pages 753-754*

> **Derived for automation** (not CIS text): /etc/gshadow- owner=root group=shadow; /etc/gshadow- owner=root group=root; /etc/gshadow- mode=u-x,g-wx,o-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/gshadow-` file is used to store backup information about groups that is critical to the security of those accounts, such as the hashed password and other security information.

#### Rationale

It is critical to ensure that the `/etc/gshadow-` file is protected from unauthorized access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.

#### Audit

Run the following command to verify `/etc/gshadow-` is mode 640 or more restrictive, `Uid` is `0/root` and `Gid` is `0/root`:

```
# stat -Lc "%n %a %u/%U %g/%G" /etc/gshadow-
```

Example:

```
/etc/gshadow- 640 0/root 42/shadow
```

#### Remediation

Run **one** of the following commands to set ownership of `/etc/gshadow-` to `root` and group to either `root` or `shadow`:

```
# chown root:shadow /etc/gshadow-
  -OR-
# chown root:root /etc/gshadow-
```

Run the following command to remove excess permissions form `/etc/gshadow-`:

```
# chmod u-x,g-wx,o-rwx /etc/gshadow-
```

#### Default Value

/etc/gshadow- 640 0/root 42/shadow

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

**NIST SP 800-53 Rev. 5:**

- AC-3

- MP-2

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1003, T1003.008, T1222, T1222.002 TA0005 M1022

<a id="rec-6-1-9"></a>

### 6.1.9 Ensure no world writable files exist (Automated)

*PDF pages 755-756*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Unix-based systems support variable settings to control access to files. World writable files are the least secure. See the `chmod(2)` man page for more information.

#### Rationale

Data in world-writable files can be modified and compromised by any user on the system. World writable files may also indicate an incorrectly written script or program that could potentially be the cause of a larger compromise to the system's integrity.

#### Audit

Run the following command and verify no files are returned:

```
# df --local -P | awk '{if (NR!=1) print $6}' | xargs -I '{}' find '{}' -xdev -type f -perm -0002
```

The command above only searches local filesystems, there may still be compromised items on network mounted partitions. Additionally the `--local` option to `df` is not universal to all versions, it can be omitted to search all filesystems on a system including network mounted filesystems or the following command can be run manually for each partition:

```
# find <partition> -xdev -type f -perm -0002
```

#### Remediation

Removing write access for the "other" category ( `chmod o-w <filename>` ) is advisable, but always consult relevant vendor documentation to avoid breaking any application dependencies on a given file.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1222, T1222.002 TA0005 M1022

<a id="rec-6-1-10"></a>

### 6.1.10 Ensure no unowned files or directories exist (Automated)

*PDF pages 757-758*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Sometimes when administrators delete users from the password file they neglect to remove all files owned by those users from the system.

#### Rationale

A new user who is assigned the deleted user's user ID or group ID may then end up "owning" these files, and thus have more access on the system than was intended.

#### Audit

Run the following command and verify no files are returned:

```
# df --local -P | awk {'if (NR!=1) print $6'} | xargs -I '{}' find '{}' -xdev -nouser
```

The command above only searches local filesystems, there may still be compromised items on network mounted partitions. Additionally the `--local` option to `df` is not universal to all versions, it can be omitted to search all filesystems on a system including network mounted filesystems or the following command can be run manually for each partition:

```
# find <partition> -xdev -nouser
```

#### Remediation

Locate files that are owned by users or groups not listed in the system configuration files, and reset the ownership of these files to some active user on the system as appropriate.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 13.2 Remove Sensitive Data or Systems Not Regularly Accessed by Organization<br>Remove sensitive data or systems not regularly accessed by the organization from the network. These systems shall only be used as stand alone systems (disconnected from the network) by the business unit needing to occasionally use the system or completely virtualized and powered off until needed. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1222, T1222.002 TA0007

<a id="rec-6-1-11"></a>

### 6.1.11 Ensure no ungrouped files or directories exist (Automated)

*PDF pages 759-760*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Sometimes when administrators delete users or groups from the system they neglect to remove all files owned by those users or groups.

#### Rationale

A new user who is assigned the deleted user's user ID or group ID may then end up "owning" these files, and thus have more access on the system than was intended.

#### Audit

Run the following command and verify no files are returned:

```
# df --local -P | awk '{if (NR!=1) print $6}' | xargs -I '{}' find '{}' -xdev -nogroup
```

The command above only searches local filesystems, there may still be compromised items on network mounted partitions. Additionally the `--local` option to `df` is not universal to all versions, it can be omitted to search all filesystems on a system including network mounted filesystems or the following command can be run manually for each partition:

```
# find <partition> -xdev -nogroup
```

#### Remediation

Locate files that are owned by users or groups not listed in the system configuration files, and reset the ownership of these files to some active user on the system as appropriate.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 13.2 Remove Sensitive Data or Systems Not Regularly Accessed by Organization<br>Remove sensitive data or systems not regularly accessed by the organization from the network. These systems shall only be used as stand alone systems (disconnected from the network) by the business unit needing to occasionally use the system or completely virtualized and powered off until needed. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1222, T1222.002 TA0007

<a id="rec-6-1-12"></a>

### 6.1.12 Audit SUID executables (Manual)

*PDF pages 761-762*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The owner of a file can set the file's permissions to run with the owner's or group's permissions, even if the user running the program is not the owner or a member of the group. The most common reason for a SUID program is to enable users to perform functions (such as changing their password) that require root privileges.

#### Rationale

There are valid reasons for SUID programs, but it is important to identify and review such programs to ensure they are legitimate.

#### Audit

Run the following command to list SUID files:

```
# df --local -P | awk '{if (NR!=1) print $6}' | xargs -I '{}' find '{}' -xdev -type f -perm -4000
```

The command above only searches local filesystems, there may still be compromised items on network mounted partitions. Additionally the `--local` option to `df` is not universal to all versions, it can be omitted to search all filesystems on a system including network mounted filesystems or the following command can be run manually for each partition:

```
# find <partition> -xdev -type f -perm -4000
```

#### Remediation

Ensure that no rogue SUID programs have been introduced into the system. Review the files returned by the action in the Audit section and confirm the integrity of these binaries.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1548, T1548.001 TA0004 M1028

<a id="rec-6-1-13"></a>

### 6.1.13 Audit SGID executables (Manual)

*PDF pages 763-764*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The owner of a file can set the file's permissions to run with the owner's or group's permissions, even if the user running the program is not the owner or a member of the group. The most common reason for a SGID program is to enable users to perform functions (such as changing their password) that require root privileges.

#### Rationale

There are valid reasons for SGID programs, but it is important to identify and review such programs to ensure they are legitimate. Review the files returned by the action in the audit section and check to see if system binaries have a different md5 checksum than what from the package. This is an indication that the binary may have been replaced.

#### Audit

Run the following command to list SGID files:

```
# df --local -P | awk '{if (NR!=1) print $6}' | xargs -I '{}' find '{}' -xdev -type f -perm -2000
```

The command above only searches local filesystems, there may still be compromised items on network mounted partitions. Additionally the `--local` option to `df` is not universal to all versions, it can be omitted to search all filesystems on a system including network mounted filesystems or the following command can be run manually for each partition:

```
# find <partition> -xdev -type f -perm -2000
```

#### Remediation

Ensure that no rogue SGID programs have been introduced into the system. Review the files returned by the action in the Audit section and confirm the integrity of these binaries.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1548, T1548.001 TA0004 M1028

## 6.2 Local User and Group Settings

This section provides guidance on securing aspects of the local users and groups.

**Note:** The recommendations in this section check local users and groups. Any users or groups from other sources such as LDAP will not be audited. In a domain environment similar checks should be performed against domain users and groups.

<a id="rec-6-2-1"></a>

### 6.2.1 Ensure accounts in /etc/passwd use shadowed passwords (Automated)

*PDF pages 766-767*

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
# awk -F: '($2 != "x" ) { print $1 " is not set to shadowed passwords "}' /etc/passwd
```

#### Remediation

Run the following command to set accounts to use shadowed passwords:

```
# sed -e 's/^\([a-zA-Z0-9_]*\):[^:]*:/\1:x:/' -i /etc/passwd
```

Investigate to determine if the account is logged in and what it is being used for, to determine if it needs to be forced off.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.11 Encrypt Sensitive Data at Rest<br>Encrypt sensitive data at rest on servers, applications, and databases containing sensitive data. Storage-layer encryption, also known as server-side encryption, meets the minimum requirement of this Safeguard. Additional encryption methods may include application-layer encryption, also known as client-side encryption, where access to the data storage device(s) does not permit access to the plain-text data. |  | ● | ● |
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1003, T1003.008 TA0003 M1027

<a id="rec-6-2-2"></a>

### 6.2.2 Ensure /etc/shadow password fields are not empty (Automated)

*PDF pages 768-769*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.001, T1078.003 TA0003 M1027

<a id="rec-6-2-3"></a>

### 6.2.3 Ensure all groups in /etc/passwd exist in /etc/group (Automated)

*PDF pages 770-770*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Over time, system administration errors and changes can lead to groups being defined in `/etc/passwd` but not in `/etc/group` .

#### Rationale

Groups defined in the `/etc/passwd` file but not in the `/etc/group` file pose a threat to system security since group permissions are not properly managed.

#### Audit

Run the following script and verify no results are returned:

```
#!/bin/bash

for i in $(cut -s -d: -f4 /etc/passwd | sort -u ); do
  grep -q -P "^.*?:[^:]*:$i:" /etc/group
  if [ $? -ne 0 ]; then
    echo "Group $i is referenced by /etc/passwd but does not exist in /etc/group"
  fi
done
```

#### Remediation

Analyze the output of the Audit step above and perform the appropriate action to correct any discrepancies found.

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1222, T1222.002 TA0003 M1027

<a id="rec-6-2-4"></a>

### 6.2.4 Ensure shadow group is empty (Automated)

*PDF pages 771-772*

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
# awk -F: -v GID="$(awk -F: '($1=="shadow") {print $3}' /etc/group)" '($4==GID) {print $1}' /etc/passwd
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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1003, T1003.008 TA0005 M1022

<a id="rec-6-2-5"></a>

### 6.2.5 Ensure no duplicate UIDs exist (Automated)

*PDF pages 773-773*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Although the `useradd` program will not let you create a duplicate User ID (UID), it is possible for an administrator to manually edit the `/etc/passwd` file and change the UID field.

#### Rationale

Users must be assigned unique UIDs for accountability and to ensure appropriate access protections.

#### Audit

Run the following script and verify no results are returned:

```
#!/bin/bash

cut -f3 -d":" /etc/passwd | sort -n | uniq -c | while read x ; do
  [ -z "$x" ] && break
  set - $x
  if [ $1 -gt 1 ]; then
    users=$(awk -F: '($3 == n) { print $1 }' n=$2 /etc/passwd | xargs)
    echo "Duplicate UID ($2): $users"
  fi
done
```

#### Remediation

Based on the results of the audit script, establish unique UIDs and review all files owned by the shared UIDs to determine which UID they are supposed to belong to.

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.001, T1078.003 TA0005 M1027

<a id="rec-6-2-6"></a>

### 6.2.6 Ensure no duplicate GIDs exist (Automated)

*PDF pages 774-774*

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
#!/bin/bash

cut -d: -f3 /etc/group | sort | uniq -d | while read x ; do
    echo "Duplicate GID ($x) in /etc/group"
done
```

#### Remediation

Based on the results of the audit script, establish unique GIDs and review all files owned by the shared GID to determine which group they are supposed to belong to.

#### Additional Information

You can also use the `grpck` command to check for other inconsistencies in the `/etc/group` file.

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.001, T1078.003 TA0005 M1027

<a id="rec-6-2-7"></a>

### 6.2.7 Ensure no duplicate user names exist (Automated)

*PDF pages 775-775*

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
#!/bin/bash

cut -d: -f1 /etc/passwd | sort | uniq -d | while read -r x; do
  echo "Duplicate login name $x in /etc/passwd"
done
```

#### Remediation

Based on the results of the audit script, establish unique user names for the users. File ownerships will automatically reflect the change as long as the users have unique UIDs.

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.001, T1078.003 TA0004 M1027

<a id="rec-6-2-8"></a>

### 6.2.8 Ensure no duplicate group names exist (Automated)

*PDF pages 776-776*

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
#!/bin/bash

cut -d: -f1 /etc/group | sort | uniq -d | while read -r x; do
  echo "Duplicate group name $x in /etc/group"
done
```

#### Remediation

Based on the results of the audit script, establish unique names for the user groups. File group ownerships will automatically reflect the change as long as the groups have unique GIDs.

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.001, T1078.003 TA0004 M1027

<a id="rec-6-2-9"></a>

### 6.2.9 Ensure root PATH Integrity (Automated)

*PDF pages 777-777*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `root` user can execute any command on the system and could be fooled into executing programs unintentionally if the `PATH` is not set correctly.

#### Rationale

Including the current working directory (.) or other writable directory in `root`'s executable path makes it likely that an attacker can gain superuser access by forcing an administrator operating as `root` to execute a Trojan horse program.

#### Audit

Run the following script and verify no results are returned:

```
#!/bin/bash

RPCV="$(sudo -Hiu root env | grep '^PATH' | cut -d= -f2)"
echo "$RPCV" | grep -q "::" && echo "root's path contains a empty directory (::)"
echo "$RPCV" | grep -q ":$" && echo "root's path contains a trailing (:)"
for x in $(echo "$RPCV" | tr ":" " "); do
   if [ -d "$x" ]; then
      ls -ldH "$x" | awk '$9 == "." {print "PATH contains current working directory (.)"}
      $3 != "root" {print $9, "is not owned by root"}
      substr($1,6,1) != "-" {print $9, "is group writable"}
      substr($1,9,1) != "-" {print $9, "is world writable"}'
   else
      echo "$x is not a directory"
   fi
done
```

#### Remediation

Correct or justify any items discovered in the Audit step.

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1204, T1204.002 TA0006 M1022

<a id="rec-6-2-10"></a>

### 6.2.10 Ensure root is the only UID 0 account (Automated)

*PDF pages 778-778*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Any account with UID 0 has superuser privileges on the system.

#### Rationale

This access must be limited to only the default `root` account and only from the system console. Administrative access must be through an unprivileged account using an approved mechanism as noted in Item 5.6 Ensure access to the su command is restricted.

#### Audit

Run the following command and verify that only "root" is returned:

```
# awk -F: '($3 == 0) { print $1 }' /etc/passwd

root
```

#### Remediation

Remove any users other than `root` with UID `0` or assign them a new UID if appropriate.

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1548, T1548.000 TA0001 M1026

<a id="rec-6-2-11"></a>

### 6.2.11 Ensure local interactive user home directories exist (Automated)

*PDF pages 779-780*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Users can be defined in `/etc/passwd` without a home directory or with a home directory that does not actually exist.

#### Rationale

If the user's home directory does not exist or is unassigned, the user will be placed in "/" and will not be able to write any files or have local environment variables set.

#### Audit

Run the following script to verify all local interactive user home directories exist:

```
#!/usr/bin/env bash

{
   output=""
   valid_shells="^($( sed -rn '/^\//{s,/,\\\\/,g;p}' /etc/shells | paste -s -d '|' - ))$"
   awk -v pat="$valid_shells" -F: '$(NF) ~ pat { print $1 " " $(NF-1) }' /etc/passwd | (while read -r user home; do
      [ ! -d "$home" ] && output="$output\n  - User \"$user\" home directory \"$home\" doesn't exist"
   done
   if [ -z "$output" ]; then
         echo -e "\n-PASSED: - All local interactive users have a home directory\n"
   else
      echo -e "\n- FAILED:\n$output\n"
   fi
   )
}
```

#### Remediation

If any users' home directories do not exist, create them and make sure the respective user owns the directory. Users without an assigned home directory should be removed or assigned a home directory as appropriate. The following script will create a home directory for users with an interactive shell whose home directory doesn't exist:

```
#!/usr/bin/env bash

{
   valid_shells="^($( sed -rn '/^\//{s,/,\\\\/,g;p}' /etc/shells | paste -s -d '|' - ))$"
   awk -v pat="$valid_shells" -F: '$(NF) ~ pat { print $1 " " $(NF-1) }' /etc/passwd | while read -r user home; do
      if [ ! -d "$home" ]; then
         echo -e "\n- User \"$user\" home directory \"$home\" doesn't exist\n- creating home directory \"$home\"\n"
         mkdir "$home"
         chmod g-w,o-wrx "$home"
         chown "$user" "$home"
      fi
   done
}
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

TA0005 M1022

<a id="rec-6-2-12"></a>

### 6.2.12 Ensure local interactive users own their home directories (Automated)

*PDF pages 781-782*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The user home directory is space defined for the particular user to set local environment variables and to store personal files.

#### Rationale

Since the user is accountable for files stored in the user home directory, the user must be the owner of the directory.

#### Audit

Run the following script to verify local interactive users own their home directories:

```
#!/usr/bin/env bash

{
   output=""
   valid_shells="^($( sed -rn '/^\//{s,/,\\\\/,g;p}' /etc/shells | paste -s -d '|' - ))$"
   awk -v pat="$valid_shells" -F: '$(NF) ~ pat { print $1 " " $(NF-1) }' /etc/passwd | (while read -r user home; do
      owner="$(stat -L -c "%U" "$home")"
      [ "$owner" != "$user" ] && output="$output\n  - User \"$user\" home directory \"$home\" is owned by user \"$owner\""
   done
   if [ -z "$output" ]; then
         echo -e "\n-PASSED: - All local interactive users have a home directory\n"
   else
      echo -e "\n- FAILED:\n$output\n"
   fi
   )
}
```

#### Remediation

Change the ownership of any home directories that are not owned by the defined user to the correct user. The following script will update local interactive user home directories to be own by the user:

```
#!/usr/bin/env bash

{
   output=""
   valid_shells="^($( sed -rn '/^\//{s,/,\\\\/,g;p}' /etc/shells | paste -s -d '|' - ))$"
   awk -v pat="$valid_shells" -F: '$(NF) ~ pat { print $1 " " $(NF-1) }' /etc/passwd | while read -r user home; do
      owner="$(stat -L -c "%U" "$home")"
      if [ "$owner" != "$user" ]; then
         echo -e "\n- User \"$user\" home directory \"$home\" is owned by user \"$owner\"\n  - changing ownership to \"$user\"\n"
         chown "$user" "$home"
      fi
   done
}
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1222, T1222.002 TA0005 M1022

<a id="rec-6-2-13"></a>

### 6.2.13 Ensure local interactive user home directories are mode 750 or more restrictive (Automated)

*PDF pages 783-786*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

While the system administrator can establish secure permissions for users' home directories, the users can easily override these.

#### Rationale

Group or world-writable user home directories may enable malicious users to steal or modify other users' data or to gain another user's system privileges.

#### Audit

Run the following script and verify no verify interactive user home directories are mode 750 or more restrictive:

```
#!/usr/bin/env bash

{
   output=""
   perm_mask='0027'
   maxperm="$( printf '%o' $(( 0777 & ~$perm_mask)) )"
   valid_shells="^($( sed -rn '/^\//{s,/,\\\\/,g;p}' /etc/shells | paste -s -d '|' - ))$"
   awk -v pat="$valid_shells" -F: '$(NF) ~ pat { print $1 " " $(NF-1) }' /etc/passwd | (while read -r user home; do
      if [ -d "$home" ]; then
         mode=$( stat -L -c '%#a' "$home" )
         [ $(( $mode & $perm_mask )) -gt 0 ] && output="$output\n- User $user home directory: \"$home\" is too permissive: \"$mode\" (should be: \"$maxperm\" or more restrictive)"
      fi
   done
   if [ -n "$output" ]; then
      echo -e "\n- Failed:$output"
   else
      echo -e "\n- Passed:\n- All user home directories are mode: \"$maxperm\" or more restrictive"
   fi
   )
}
```

#### Remediation

Making global modifications to user home directories without alerting the user community can result in unexpected outages and unhappy users. Therefore, it is recommended that a monitoring policy be established to report user file permissions and determine the action to be taken in accordance with site policy. The following script can be used to remove permissions is excess of `750` from interactive user home directories:

```
#!/usr/bin/env bash

{
  perm_mask='0027'
   maxperm="$( printf '%o' $(( 0777 & ~$perm_mask)) )"
   valid_shells="^($( sed -rn '/^\//{s,/,\\\\/,g;p}' /etc/shells | paste -s -d '|' - ))$"
   awk -v pat="$valid_shells" -F: '$(NF) ~ pat { print $1 " " $(NF-1) }' /etc/passwd | (while read -r user home; do
      mode=$( stat -L -c '%#a' "$home" )
      if [ $(( $mode & $perm_mask )) -gt 0 ]; then
         echo -e "- modifying User $user home directory: \"$home\"\n- removing excessive permissions from current mode of \"$mode\""
         chmod g-w,o-rwx "$home"
      fi
   done
    )
}
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1222, T1222.002 TA0005 M1022

<a id="rec-6-2-14"></a>

### 6.2.14 Ensure no local interactive user has .netrc files (Automated)

*PDF pages 787-789*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `.netrc` file contains data for logging into a remote host for file transfers via FTP.

While the system administrator can establish secure permissions for users' `.netrc` files, the users can easily override these.

#### Rationale

The `.netrc` file presents a significant security risk since it stores passwords in unencrypted form. Even if FTP is disabled, user accounts may have brought over `.netrc` files from other systems which could pose a risk to those systems.

If a `.netrc` file is required, and follows local site policy, it should have permissions of `600` or more restrictive.

#### Audit

Run the following script. This script will return:

- `FAILED:` for any `.netrc` file with permissions less restrictive than `600`

- `WARNING:` for any `.netrc` files that exist in interactive users' home directories.

```
#!/usr/bin/env bash

{
   output="" output2=""
   perm_mask='0177'
   maxperm="$( printf '%o' $(( 0777 & ~$perm_mask)) )"
   valid_shells="^($( sed -rn '/^\//{s,/,\\\\/,g;p}' /etc/shells | paste -s -d '|' - ))$"
   awk -v pat="$valid_shells" -F: '$(NF) ~ pat { print $1 " " $(NF-1) }' /etc/passwd | (while read -r user home; do
      if [ -f "$home/.netrc" ]; then
         mode="$( stat -L -c '%#a' "$home/.netrc" )"
         if [ $(( $mode & $perm_mask )) -gt 0 ]; then
            output="$output\n  - User \"$user\" file: \"$home/.netrc\" is too permissive: \"$mode\" (should be: \"$maxperm\" or more restrictive)"
         else
            output2="$output2\n  - User \"$user\" file: \"$home/.netrc\" exists and has file mode: \"$mode\" (should be: \"$maxperm\" or more restrictive)"
         fi
      fi
   done
   if [ -z "$output" ]; then
      if [ -z "$output2" ]; then
         echo -e "\n-PASSED: - No local interactive users have \".netrc\" files in their home directory\n"
      else
         echo -e "\n- WARNING:\n$output2\n"
      fi
   else
      echo -e "\n- FAILED:\n$output\n"
      [ -n "$output2" ] && echo -e "\n- WARNING:\n$output2\n"
   fi
   )
}
```

Verify:

- Any lines under `FAILED:` - File should be removed unless deemed necessary, in accordance with local site policy, and permissions are updated to be `600` or more restrictive

- Any lines under `WARNING:` - File should be removed unless deemed necessary, and in accordance with local site policy

#### Remediation

Making global modifications to users' files without alerting the user community can result in unexpected outages and unhappy users. Therefore, it is recommended that a monitoring policy be established to report user `.netrc` file permissions and determine the action to be taken in accordance with local site policy. The following script will remove `.netrc` files from interactive users' home directories

```
#!/usr/bin/env bash

{
   perm_mask='0177'
   valid_shells="^($( sed -rn '/^\//{s,/,\\\\/,g;p}' /etc/shells | paste -s -d '|' - ))$"
   awk -v pat="$valid_shells" -F: '$(NF) ~ pat { print $1 " " $(NF-1) }' /etc/passwd | while read -r user home; do
      if [ -f "$home/.netrc" ]; then
         echo -e "\n- User \"$user\" file: \"$home/.netrc\" exists\n - removing file: \"$home/.netrc\"\n"
         rm -f "$home/.netrc"
      fi
   done
}
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1152, T1552.001 TA0006 M1027

<a id="rec-6-2-15"></a>

### 6.2.15 Ensure no local interactive user has .forward files (Automated)

*PDF pages 790-791*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `.forward` file specifies an email address to forward the user's mail to.

#### Rationale

Use of the `.forward` file poses a security risk in that sensitive data may be inadvertently transferred outside the organization. The `.forward` file also poses a risk as it can be used to execute commands that may perform unintended actions.

#### Audit

Run the following script and verify no lines are returned:

```
#!/usr/bin/env bash

{
   output=""
   fname=".forward"
   valid_shells="^($( sed -rn '/^\//{s,/,\\\\/,g;p}' /etc/shells | paste -s -d '|' - ))$"
   awk -v pat="$valid_shells" -F: '$(NF) ~ pat { print $1 " " $(NF-1) }' /etc/passwd | (while read -r user home; do
      [ -f "$home/$fname" ] && output="$output\n  - User \"$user\" file: \"$home/$fname\" exists"
   done
   if [ -z "$output" ]; then
         echo -e "\n-PASSED: - No local interactive users have \"$fname\" files in their home directory\n"
   else
      echo -e "\n- FAILED:\n$output\n"
   fi
   )
}
```

#### Remediation

Making global modifications to users' files without alerting the user community can result in unexpected outages and unhappy users. Therefore, it is recommended that a monitoring policy be established to report user `.forward` files and determine the action to be taken in accordance with site policy. The following script will remove `.forward` files from interactive users' home directories

```
#!/usr/bin/env bash

{
   output=""
   fname=".forward"
   valid_shells="^($( sed -rn '/^\//{s,/,\\\\/,g;p}' /etc/shells | paste -s -d '|' - ))$"
   awk -v pat="$valid_shells" -F: '$(NF) ~ pat { print $1 " " $(NF-1) }' /etc/passwd | (while read -r user home; do
      if [ -f "$home/$fname" ]; then
         echo -e "$output\n- User \"$user\" file: \"$home/$fname\" exists\n - removing file: \"$home/$fname\"\n"
         rm -r "$home/$fname"
      fi
   done
   )
}
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1114, T1114.003 TA0010 M1031

<a id="rec-6-2-16"></a>

### 6.2.16 Ensure no local interactive user has .rhosts files (Automated)

*PDF pages 792-793*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

While no `.rhosts` files are shipped by default, users can easily create them.

#### Rationale

This action is only meaningful if `.rhosts` support is permitted in the file `/etc/pam.conf` . Even though the `.rhosts` files are ineffective if support is disabled in `/etc/pam.conf`, they may have been brought over from other systems and could contain information useful to an attacker for those other systems.

#### Audit

Run the following script to verify no local interactive user has `.rhosts` files:

```
#!/usr/bin/env bash

{
   output=""
   fname=".rhosts"
   valid_shells="^($( sed -rn '/^\//{s,/,\\\\/,g;p}' /etc/shells | paste -s -d '|' - ))$"
   awk -v pat="$valid_shells" -F: '$(NF) ~ pat { print $1 " " $(NF-1) }' /etc/passwd | (while read -r user home; do
      [ -f "$home/$fname" ] && output="$output\n  - User \"$user\" file: \"$home/$fname\" exists"
   done
   if [ -z "$output" ]; then
         echo -e "\n-PASSED: - No local interactive users have \"$fname\" files in their home directory\n"
   else
      echo -e "\n- FAILED:\n$output\n"
   fi
   )
}
```

#### Remediation

Making global modifications to users' files without alerting the user community can result in unexpected outages and unhappy users. Therefore, it is recommended that a monitoring policy be established to report user `.rhosts` files and determine the action to be taken in accordance with site policy. The following script will remove `.rhosts` files from interactive users' home directories

```
#!/usr/bin/env bash

{
   perm_mask='0177'
   valid_shells="^($( sed -rn '/^\//{s,/,\\\\/,g;p}' /etc/shells | paste -s -d '|' - ))$"
   awk -v pat="$valid_shells" -F: '$(NF) ~ pat { print $1 " " $(NF-1) }' /etc/passwd | while read -r user home; do
      if [ -f "$home/.rhosts" ]; then
         echo -e "\n- User \"$user\" file: \"$home/.rhosts\" exists\n - removing file: \"$home/.rhosts\"\n"
         rm -f "$home/.rhosts"
      fi
   done
}
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1049, T1049.000 TA0007

<a id="rec-6-2-17"></a>

### 6.2.17 Ensure local interactive user dot files are not group or world writable (Automated)

*PDF pages 794-797*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

While the system administrator can establish secure permissions for users' "dot" files, the users can easily override these.

#### Rationale

Group or world-writable user configuration files may enable malicious users to steal or modify other users' data or to gain another user's system privileges.

#### Audit

Run the following script to verify local interactive user dot files are not group or world writable:

```
#!/usr/bin/env bash

{
   output=""
   perm_mask='0022'
   maxperm="$( printf '%o' $(( 0777 & ~$perm_mask)) )"
   valid_shells="^($( sed -rn '/^\//{s,/,\\\\/,g;p}' /etc/shells | paste -s -d '|' - ))$"
   awk -v pat="$valid_shells" -F: '$(NF) ~ pat { print $1 " " $(NF-1) }' /etc/passwd | (while read -r user home; do
      for dfile in $(find "$home" -type f -name '.*'); do
         mode=$( stat -L -c '%#a' "$dfile" )
         [ $(( $mode & $perm_mask )) -gt 0 ] && output="$output\n- User $user file: \"$dfile\" is too permissive: \"$mode\" (should be: \"$maxperm\" or more restrictive)"
      done
   done
   if [ -n "$output" ]; then
      echo -e "\n- Failed:$output"
   else
      echo -e "\n- Passed:\n- All user home dot files are mode: \"$maxperm\" or more restrictive"
   fi
   )
}
```

#### Remediation

Making global modifications to users' files without alerting the user community can result in unexpected outages and unhappy users. Therefore, it is recommended that a monitoring policy be established to report user dot file permissions and determine the action to be taken in accordance with site policy. The following script will remove excessive permissions on `dot` files within interactive users' home directories.

```
#!/usr/bin/env bash

{
   perm_mask='0022'
   valid_shells="^($( sed -rn '/^\//{s,/,\\\\/,g;p}' /etc/shells | paste -s -d '|' - ))$"
   awk -v pat="$valid_shells" -F: '$(NF) ~ pat { print $1 " " $(NF-1) }' /etc/passwd | while read -r user home; do
      find "$home" -type f -name '.*' | while read -r dfile; do
         mode=$( stat -L -c '%#a' "$dfile" )
         if [ $(( $mode & $perm_mask )) -gt 0 ]; then
            echo -e "\n- Modifying User \"$user\" file: \"$dfile\"\n- removing group and other write permissions"
            chmod go-w "$dfile"
         fi
      done
   done
}
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1222, T1222.001, T1222.002, T1552, T1552.003, T1552.004 TA0005 M1022
