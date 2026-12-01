# CIS Amazon Linux 2 STIG Benchmark v2.0.0

[Back to index](../README.md)

## 6 System Maintenance

Recommendations in this section are intended as maintenance and are intended to be checked on a frequent basis to ensure system stability. Many recommendations do not have quick remediations and require investigation into the cause and best fix available and may indicate an attempted breach of system security.

## 6.1 System File Permissions

This section provides guidance on securing aspects of system files and directories.

<a id="rec-6-1-1"></a>

### 6.1.1 Audit system file permissions (Manual)

*PDF pages 885-887*

> **Derived for automation** (not CIS text): STIG RHEL-07-010020

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

  STIG

#### Description

The RPM package manager has a number of useful options. One of these, the `-V` option, can be used to verify that system packages are correctly installed. The `V` option can be used to verify a particular package or to verify all system packages. If no output is returned, the package is installed correctly. The following table describes the meaning of output from the verify option:

```
Code   Meaning
S      File size differs.
M      File mode differs (includes permissions and file type).
5      The MD5 checksum differs.
D      The major and minor version numbers differ on a device file.
L      A mismatch occurs in a link.
U      The file ownership differs.
G      The file group owner differs.
T      The file time (mtime) differs.
```

The `rpm -qf` command can be used to determine which package a particular file belongs to. For example the following commands determines which package the `/etc/ssh/sshd_config` file belongs to:

```
# rpm -qf /etc/ssh/sshd_config

openssh-server-7.4p1-21.el7.x86_64
```

To verify the settings for the package that controls the `/bin/bash` file, run the following:

```
# rpm -V openssh-server-7.4p1-21.el7.x86_64

S.5....T.  c /etc/ssh/sshd_config
```

Note: You can feed the output of the `rpm -qf` command to the `rpm -V` command:

```
#  rpm -V $(rpm -qf /etc/ssh/sshd_config)
```

```
S.5....T.  c /etc/ssh/sshd_config
```

Notes:

 Since packages and important files may change with new updates and releases, it is recommended to verify everything, not just a finite list of files. This can be a time consuming task and results may depend on site policy therefore it is not a scorable benchmark item, but is provided for those interested in additional security measures.  Some of the recommendations of this benchmark alter the state of files audited by this recommendation. The audit command will alert for all changes to a file permissions even if the new state is more secure than the default.

#### Rationale

It is important to confirm that packaged system files and directories are maintained with the permissions they were intended to have from the OS distributor or in accordance with local site policy.

#### Audit

Run the following command to review all installed packages. Note that this may be very time consuming and may be best scheduled via the `cron` utility. It is recommended that the output of this command be redirected to a file that can be reviewed later. This command will ignore configuration files due to the extreme likelihood that they will change.

```
# rpm -Va --nomtime --nosize --nomd5 --nolinkto > <filename> | grep -vw c
```

#### Remediation

Investigate the results to ensure any discrepancies found are understood and support proper secure operation of the system.

#### References

1. https://docs.fedoraproject.org/en-US/fedora/rawhide/system-administrators-guide/RPM/#s2-rpm-verifying

2. CCI-001749: The information system prevents the installation of organization-defined software components without verification the software component has been digitally signed using a certificate that is recognized and approved by the organization

3. NIST SP 800-53 Revision 4 :: CM-5 (3)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-214799
Rule ID: SV-214799r603261_rule
STIG ID: RHEL-07-010020
Severity: CAT I
```

<a id="rec-6-1-2"></a>

### 6.1.2 Ensure permissions on /etc/passwd are configured (Automated)

*PDF pages 888-889*

> **Derived for automation** (not CIS text): /etc/passwd owner=root group=root; /etc/passwd mode=u-x,g-wx,o-wx

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `/etc/passwd` file contains user account information that is used by many system utilities and therefore must be readable for these utilities to operate.

#### Rationale

It is critical to ensure that the `/etc/passwd` file is protected from unauthorized write access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.

#### Audit

Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` is `644` or more restrictive:

```
# stat /etc/passwd

Access: (0644/-rw-r--r--)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following commands to set owner, group, and permissions on `/etc/passwd` :

```
# chown root:root /etc/passwd
# chmod u-x,g-wx,o-wx /etc/passwd
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-1-3"></a>

### 6.1.3 Ensure permissions on /etc/passwd- are configured (Automated)

*PDF pages 890-891*

> **Derived for automation** (not CIS text): /etc/passwd- owner=root group=root; /etc/passwd- mode=u-x,go-wx

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `/etc/passwd-` file contains backup user account information.

#### Rationale

It is critical to ensure that the `/etc/passwd-` file is protected from unauthorized access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.

#### Audit

Run the following command and verify Uid and Gid are both 0/root and Access is 644 or more restrictive:

```
# stat /etc/passwd-

Access: (0644/-rw-------)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following commands to set owner, group, and permissions on `/etc/passwd-` :

```
# chown root:root /etc/passwd-

# chmod u-x,go-wx /etc/passwd-
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-1-4"></a>

### 6.1.4 Ensure permissions on /etc/shadow are configured (Automated)

*PDF pages 892-893*

> **Derived for automation** (not CIS text): /etc/shadow owner=root group=root; /etc/shadow mode=0000

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `/etc/shadow` file is used to store the information about user accounts that is critical to the security of those accounts, such as the hashed password and other security information.

#### Rationale

If attackers can gain read access to the `/etc/shadow` file, they can easily run a password cracking program against the hashed password to break it. Other security information that is stored in the `/etc/shadow` file (such as expiration) could also be useful to subvert the user accounts.

#### Audit

Run the following command and verify Uid and Gid are 0/root , and Access is 0000 :

```
# stat /etc/shadow

Access: (0000/----------)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following commands to set owner, group, and permissions on `/etc/shadow` :

```
# chown root:root /etc/shadow

# chmod 0000 /etc/shadow
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-1-5"></a>

### 6.1.5 Ensure permissions on /etc/shadow- are configured (Automated)

*PDF pages 894-895*

> **Derived for automation** (not CIS text): /etc/shadow- owner=root group=root; /etc/shadow- mode=0000

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `/etc/shadow-` file is used to store backup information about user accounts that is critical to the security of those accounts, such as the hashed password and other security information.

#### Rationale

It is critical to ensure that the `/etc/shadow-` file is protected from unauthorized access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.

#### Audit

Run the following command and verify `Uid` is `0/root, Gid` is `0/root` and `Access` is `0000` :

```
# stat /etc/shadow-

Access: (0000/----------)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following commands to set owner, group, and permissions on `/etc/shadow-` :

```
# chown root:root /etc/shadow-
# chmod 0000 /etc/shadow-
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-1-6"></a>

### 6.1.6 Ensure permissions on /etc/gshadow- are configured (Automated)

*PDF pages 896-897*

> **Derived for automation** (not CIS text): /etc/gshadow- owner=root group=root; /etc/gshadow- mode=0000

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `/etc/gshadow-` file is used to store backup information about groups that is critical to the security of those accounts, such as the hashed password and other security information.

#### Rationale

It is critical to ensure that the `/etc/gshadow-` file is protected from unauthorized access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.

#### Audit

Run the following command and verify verify `Uid` is `0/root, Gid` is `0/root` and `Access` is `0000` :

```
# stat /etc/gshadow-

Access: (0000/----------)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following commands to set owner, group, and permissions on `/etc/gshadow-` :

```
# chown root:root /etc/gshadow-

# chmod 0000 /etc/gshadow-
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  | ● | ● |

<a id="rec-6-1-7"></a>

### 6.1.7 Ensure permissions on /etc/gshadow are configured (Automated)

*PDF pages 898-899*

> **Derived for automation** (not CIS text): /etc/gshadow owner=root group=root; /etc/gshadow mode=0000

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `/etc/gshadow` file is used to store the information about groups that is critical to the security of those accounts, such as the hashed password and other security information.

#### Rationale

If attackers can gain read access to the `/etc/gshadow` file, they can easily run a password cracking program against the hashed password to break it. Other security information that is stored in the `/etc/gshadow` file (such as group administrators) could also be useful to subvert the group.

#### Audit

Run the following command and verify `Uid` is `0/root, Gid` is `0/root` and `Access` is `0000` :

```
# stat /etc/gshadow

Access: (0000/----------)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following commands to set owner, group, and permissions on `/etc/gshadow` :

```
# chown root:root /etc/gshadow

# chmod 0000 /etc/gshadow
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-1-8"></a>

### 6.1.8 Ensure permissions on /etc/group are configured (Automated)

*PDF pages 900-901*

> **Derived for automation** (not CIS text): /etc/group owner=root group=root; /etc/group mode=u-x,g-wx,o-wx

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `/etc/group` file contains a list of all the valid groups defined in the system. The command below allows read/write access for root and read access for everyone else.

#### Rationale

The `/etc/group` file needs to be protected from unauthorized changes by non-privileged users, but needs to be readable as this information is used with many non-privileged programs.

#### Audit

Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` is `644` or more restrictive:

```
# stat /etc/group

Access: (0644/-rw-r--r--)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following commands to set owner, group, and permissions on `/etc/group` :

```
# chown root:root /etc/group

# chmod u-x,g-wx,o-wx /etc/group
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-1-9"></a>

### 6.1.9 Ensure permissions on /etc/group- are configured (Automated)

*PDF pages 902-903*

> **Derived for automation** (not CIS text): /etc/group- owner=root group=root; /etc/group- mode=u-x,go-wx

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `/etc/group-` file contains a backup list of all the valid groups defined in the system.

#### Rationale

It is critical to ensure that the `/etc/group-` file is protected from unauthorized access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.

#### Audit

Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` is `644` or more restrictive:

```
# stat /etc/group-

Access: (0644/-rw-r--r--)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following commands to set owner, group, and permissions on `/etc/group-`:

```
# chown root:root /etc/group-

# chmod u-x,go-wx /etc/group-
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-1-10"></a>

### 6.1.10 Ensure no world writable files exist (Automated)

*PDF pages 904-905*

> **Derived for automation** (not CIS text): STIG RHEL-07-020730

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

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

Vul ID: V-204478
Rule ID: SV-204478r603261_rule
STIG ID: RHEL-07-020730
Severity: CAT II
```

<a id="rec-6-1-11"></a>

### 6.1.11 Ensure no unowned files or directories exist (Automated)

*PDF pages 906-907*

> **Derived for automation** (not CIS text): STIG RHEL-07-020320

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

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

#### References

1. CCI: CCI-002165: The information system enforces organization-defined discretionary access control policies over defined subjects and objects.

2. NIST SP 800-53 Revision 4 :: AC-3 (4)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 13.2 Remove Sensitive Data or Systems Not Regularly Accessed by Organization<br>Remove sensitive data or systems not regularly accessed by the organization from the network. These systems shall only be used as stand alone systems (disconnected from the network) by the business unit needing to occasionally use the system or completely virtualized and powered off until needed. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204463
Rule ID: SV-204463r603261_rule
STIG ID: RHEL-07-020320
Severity: CAT II
```

<a id="rec-6-1-12"></a>

### 6.1.12 Ensure no ungrouped files or directories exist (Automated)

*PDF pages 908-909*

> **Derived for automation** (not CIS text): STIG RHEL-07-020330

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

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

#### References

1. CCI: CCI-002165: The information system enforces organization-defined discretionary access control policies over defined subjects and objects.

2. NIST SP 800-53 Revision 4 :: AC-3 (4)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 13.2 Remove Sensitive Data or Systems Not Regularly Accessed by Organization<br>Remove sensitive data or systems not regularly accessed by the organization from the network. These systems shall only be used as stand alone systems (disconnected from the network) by the business unit needing to occasionally use the system or completely virtualized and powered off until needed. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204464
Rule ID: SV-204464r603261_rule
STIG ID: RHEL-07-020330

Severity: CAT II
```

<a id="rec-6-1-13"></a>

### 6.1.13 Audit SUID executables (Manual)

*PDF pages 910-911*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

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
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-6-1-14"></a>

### 6.1.14 Audit SGID executables (Manual)

*PDF pages 912-913*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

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
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-6-1-15"></a>

### 6.1.15 Ensure the file permissions ownership and group membership of system files and commands match the vendor values (Manual)

*PDF pages 914-915*

> **Derived for automation** (not CIS text): STIG RHEL-07-010010

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that the file permissions, ownership, and group membership of system files and commands match the vendor values

#### Rationale

Discretionary access control is weakened if a user or group has access permissions to system files and directories greater than the default.

Satisfies: SRG-OS-000257-GPOS-00098, SRG-OS-000278-GPOS-00108

#### Audit

Verify the file permissions, ownership, and group membership of system files and commands match the vendor values. Check the default file permissions, ownership, and group membership of system files and commands with the following command:

```
# for i in `rpm -Va | egrep '^.{1}M|^.{5}U|^.{6}G' | cut -d " " -f 4,5`;do for j in `rpm -qf $i`;do rpm -ql $j --dump | cut -d " " -f 1,5,6,7 | grep $i;done;done

/var/log/gdm 040755 root root
/etc/audisp/audisp-remote.conf 0100640 root root
/usr/bin/passwd 0104755 root root
```

For each file returned, verify the current permissions, ownership, and group membership:

```
# ls -la <filename>

-rw-------. 1 root root 133 Jan 11 13:25 /etc/audisp/audisp-remote.conf
```

If the file is more permissive than the default permissions, this is a finding. If the file is not owned by the default owner and is not documented with the Information System Security Officer (ISSO), this is a finding. If the file is not a member of the default group and is not documented with the Information System Security Officer (ISSO), this is a finding.

#### Remediation

Run the following command to determine which package owns the file:

```
# rpm -qf <filename>
```

Reset the user and group ownership of files within a package with the following command:

```
# rpm --setugids <packagename>
```

Reset the permissions of files within a package with the following command:

```
# rpm --setperms <packagename>
```

#### References

1. NIST SP 800-53 :: AU-9

2. NIST SP 800-53A :: AU-9.1

3. NIST SP 800-53 Revision 4 :: AU-9

4. NIST SP 800-53 :: AU-9 (3)

5. NIST SP 800-53A :: AU-9 (3).1

6. NIST SP 800-53 Revision 4 :: AU-9 (3)

7. NIST SP 800-53 Revision 4 :: AC-3 (4)

8. NIST SP 800-53 Revision 4 :: AC-6 (10)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204392
Rule ID: SV-204392r646841_rule
STIG ID: RHEL-07-010010
Severity: CAT I
```

<a id="rec-6-1-16"></a>

### 6.1.16 Ensure all world-writable directorys are owned by root, sys, bin, or an application User Identifier (Manual)

*PDF pages 916-917*

> **Derived for automation** (not CIS text): STIG RHEL-07-021031

#### Profile Applicability

  STIG

#### Description

The Linux operating system must be configured so that all world-writable directories are owned by root, sys, bin, or an application user.

#### Rationale

If a world-writable directory is not owned by root, sys, bin, or an application User Identifier (UID), unauthorized users may be able to modify files created by others.

The only authorized public directories are those temporary directories supplied with the system or those designed to be temporary file repositories. The setting is normally reserved for directories used by the system and by users for temporary file storage, (e.g., /tmp), and for directories requiring global read/write access.

#### Audit

The following command will discover and print world-writable directories that are not owned by a system account, assuming only system accounts have a UID lower than 1000. Run it once for each local partition [PART]:

```
# find [PART] -xdev -type d -perm -0002 -uid +999 -print
```

If there is output, this is a finding.

#### Remediation

All directories in local partitions which are world-writable should be owned by root or another system account. If any world-writable directories are not owned by a system account, this should be investigated. Following this, the files should be deleted or assigned to an appropriate group.

#### References

1. CCI-000366: The organization implements the security configuration settings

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

Vul ID: V-228563
Rule ID: SV-228563r744119_rule
STIG ID: RHEL-07-021031
Severity: CAT II
```

## 6.2 User and Group Settings

This section provides guidance on securing aspects of the users and groups.

Note: The recommendations in this section check local users and groups. Any users or groups from other sources such as LDAP will not be audited. In a domain environment similar checks should be performed against domain users and groups.

<a id="rec-6-2-1"></a>

### 6.2.1 Ensure accounts in /etc/passwd use shadowed passwords (Automated)

*PDF pages 919-920*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Local accounts can uses shadowed passwords. With shadowed passwords, The passwords are saved in shadow password file, `/etc/shadow`, encrypted by a salted one-way hash. Accounts with a shadowed password have an `x` in the second field in `/etc/passwd`.

#### Rationale

The `/etc/passwd` file also contains information like user ID's and group ID's that are used by many system programs. Therefore, the `/etc/passwd` file must remain world readable. In spite of encoding the password with a randomly-generated one-way hash function, an attacker could still break the system if they got access to the `/etc/passwd` file. This can be mitigated by using shadowed passwords, thus moving the passwords in the `/etc/passwd` file to `/etc/shadow`. The `/etc/shadow` file is set so only root will be able to read and write. This helps mitigate the risk of an attacker gaining access to the encoded passwords with which to perform a dictionary attack.

Notes:

 All accounts must have passwords or be locked to prevent the account from being used by an unauthorized user.  A user account with an empty second field in `/etc/passwd` allows the account to be logged into by providing only the username.

#### Audit

Run the following command and verify that no output is returned:

```
# awk -F: '($2 != "x" ) { print $1 " is not set to shadowed passwords "}' /etc/passwd
```

#### Remediation

If any accounts in the `/etc/passwd` file do not have a single x in the password field, run the following command to set these accounts to use shadowed passwords:

```
# sed -e 's/^\([a-zA-Z0-9_]*\):[^:]*:/\1:x:/' -i /etc/passwd
```

Investigate to determine if the account is logged in and what it is being used for, to determine if it needs to be forced off.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.11 Encrypt Sensitive Data at Rest<br>Encrypt sensitive data at rest on servers, applications, and databases containing sensitive data. Storage-layer encryption, also known as server-side encryption, meets the minimum requirement of this Safeguard. Additional encryption methods may include application-layer encryption, also known as client-side encryption, where access to the data storage device(s) does not permit access to the plain-text data. |  | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

<a id="rec-6-2-2"></a>

### 6.2.2 Ensure /etc/shadow password fields are not empty (Automated)

*PDF pages 921-922*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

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
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14- character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

<a id="rec-6-2-3"></a>

### 6.2.3 Ensure all groups in /etc/passwd exist in /etc/group (Automated)

*PDF pages 923-924*

> **Derived for automation** (not CIS text): STIG RHEL-07-020300

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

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

#### References

1. CCI: CCI-000764: The information system uniquely identifies and authenticates organizational users (or processes acting on behalf of organizational users).

2. NIST SP 800-53 :: IA-2

3. NIST SP 800-53A :: IA-2.1

4. NIST SP 800-53 Revision 4 :: IA-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 16 Account Monitoring and Control<br>Account Monitoring and Control |  |  |  |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204461
Rule ID: SV-204461r603261_rule
STIG ID: RHEL-07-020300
Severity: CAT III
```

<a id="rec-6-2-4"></a>

### 6.2.4 Ensure shadow group is empty (Automated)

*PDF pages 925-926*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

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
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-6-2-5"></a>

### 6.2.5 Ensure no duplicate user names exist (Automated)

*PDF pages 927-928*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Although the `useradd` program will not let you create a duplicate user name, it is possible for an administrator to manually edit the `/etc/passwd` file and change the user name.

#### Rationale

If a user is assigned a duplicate user name, it will create and have access to files with the first UID for that username in `/etc/passwd` . For example, if "test4" has a UID of 1000 and a subsequent "test4" entry has a UID of 2000, logging in as "test4" will use UID 1000. Effectively, the UID is shared, which is a security problem.

#### Audit

Run the following script and verify no results are returned:

```
#!/bin/bash

cut -d: -f1 /etc/passwd | sort | uniq -d | while read x; do
   echo "Duplicate login name ${x} in /etc/passwd"
done
```

#### Remediation

Based on the results of the audit script, establish unique user names for the users. File ownerships will automatically reflect the change as long as the users have unique UIDs.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 16 Account Monitoring and Control<br>Account Monitoring and Control |  |  |  |

<a id="rec-6-2-6"></a>

### 6.2.6 Ensure no duplicate group names exist (Automated)

*PDF pages 929-930*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Although the `groupadd` program will not let you create a duplicate group name, it is possible for an administrator to manually edit the `/etc/group` file and change the group name.

#### Rationale

If a group is assigned a duplicate group name, it will create and have access to files with the first GID for that group in `/etc/group` . Effectively, the GID is shared, which is a security problem.

#### Audit

Run the following script and verify no results are returned:

```
#!/bin/bash

cut -d: -f1 /etc/group | sort | uniq -d | while read -r x; do
   echo "Duplicate group name ${x} in /etc/group"
done
```

#### Remediation

Based on the results of the audit script, establish unique names for the user groups. File group ownerships will automatically reflect the change as long as the groups have unique GIDs.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 16 Account Monitoring and Control<br>Account Monitoring and Control |  |  |  |

<a id="rec-6-2-7"></a>

### 6.2.7 Ensure no duplicate UIDs exist (Automated)

*PDF pages 931-932*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Although the `useradd` program will not let you create a duplicate User ID (UID), it is possible for an administrator to manually edit the `/etc/passwd` file and change the UID field.

#### Rationale

Users must be assigned unique UIDs for accountability and to ensure appropriate access protections.

#### Audit

Run the following script and verify no results are returned:

```
#!/bin/bash

cut -f3 -d":" /etc/passwd | sort -n | uniq -c | while read -r x; do
   [ -z "$x" ] && break
   set - "$x"
   if [ "$1" -gt 1 ]; then
      users=$(awk -F: '($3 == n) { print $1 }' n="$2" /etc/passwd | xargs)
      echo "Duplicate UID ($2): $users"
   fi
done
```

#### Remediation

Based on the results of the audit script, establish unique UIDs and review all files owned by the shared UIDs to determine which UID they are supposed to belong to.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 16 Account Monitoring and Control<br>Account Monitoring and Control |  |  |  |

<a id="rec-6-2-8"></a>

### 6.2.8 Ensure no duplicate GIDs exist (Automated)

*PDF pages 933-934*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Although the `groupadd` program will not let you create a duplicate Group ID (GID), it is possible for an administrator to manually edit the `/etc/group` file and change the GID field.

Note: You can also use the `grpck` command to check for other inconsistencies in the `/etc/group` file.

#### Rationale

User groups must be assigned unique GIDs for accountability and to ensure appropriate access protections.

#### Audit

Run the following script and verify no results are returned:

```
#!/bin/bash

cut -d: -f3 /etc/group | sort | uniq -d | while read -r x; do
   echo "Duplicate GID ($x) in /etc/group"
done
```

#### Remediation

Based on the results of the audit script, establish unique GIDs and review all files owned by the shared GID to determine which group they are supposed to belong to.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 16 Account Monitoring and Control<br>Account Monitoring and Control |  |  |  |

#### Additional Information

You can also use the `grpck` command to check for other inconsistencies in the `/etc/group` file.

<a id="rec-6-2-9"></a>

### 6.2.9 Ensure root is the only UID 0 account (Automated)

*PDF pages 935-936*

> **Derived for automation** (not CIS text): STIG RHEL-07-020310

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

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

Vul ID: V-204462
Rule ID: SV-204462r603261_rule
STIG ID: RHEL-07-020310
Severity: CAT I
```

<a id="rec-6-2-10"></a>

### 6.2.10 Ensure root PATH Integrity (Automated)

*PDF pages 937-938*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `root` user can execute any command on the system and could be fooled into executing programs unintentionally if the `PATH` is not set correctly.

#### Rationale

Including the current working directory (.) or other writable directory in `root` 's executable path makes it likely that an attacker can gain superuser access by forcing an administrator operating as `root` to execute a Trojan horse program.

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-6-2-11"></a>

### 6.2.11 Ensure all users' home directories exist (Automated)

*PDF pages 939-941*

> **Derived for automation** (not CIS text): STIG RHEL-07-020620

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

#### Description

Users can be defined in `/etc/passwd` without a home directory or with a home directory that does not actually exist.

#### Rationale

If the user's home directory does not exist or is unassigned, the user will be placed in "/" and will not be able to write any files or have local environment variables set.

#### Audit

Run the following script and verify no results are returned:

```
#!/bin/bash

awk -F: '($1!~/(halt|sync|shutdown|nfsnobody)/ && $7!~/^(\/usr)?\/sbin\/nologin(\/)?$/ && $7!~/(\/usr)?\/bin\/false(\/)?$/) { print $1 " " $6 }' /etc/passwd | while read -r user dir; do
   if [ ! -d "$dir" ]; then
      echo "User: \"$user\" home directory: \"$dir\" does not exist."
   fi
done
```

Note: The audit script checks all users with interactive shells except halt, sync, shutdown, and nfsnobody.

#### Remediation

If any users' home directories do not exist, create them and make sure the respective user owns the directory. Users without an assigned home directory should be removed or assigned a home directory as appropriate. The following script will create a home directory for users with an interactive shell whose home directory doesn't exist:

```
#!/bin/bash

awk -F: '($1!~/(halt|sync|shutdown|nfsnobody)/ && $7!~/^(\/usr)?\/sbin\/nologin(\/)?$/ && $7!~/(\/usr)?\/bin\/false(\/)?$/) { print $1 " " $6 }' /etc/passwd | while read -r user dir; do
   if [ ! -d "$dir" ]; then
      mkdir "$dir"
      chmod g-w,o-wrx "$dir"
      chown "$user" "$dir"
   fi
done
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

Vul ID: V-204467
Rule ID: SV-204467r603826_rule
STIG ID: RHEL-07-020620
Severity: CAT II


Vul ID: V-204493
Rule ID: SV-204493r603840_rule
STIG ID: RHEL-07-021310
Severity: CAT III
```

<a id="rec-6-2-12"></a>

### 6.2.12 Ensure users own their home directories (Automated)

*PDF pages 942-944*

> **Derived for automation** (not CIS text): STIG RHEL-07-020640

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

#### Description

The user home directory is space defined for the particular user to set local environment variables and to store personal files.

#### Rationale

Since the user is accountable for files stored in the user home directory, the user must be the owner of the directory.

#### Audit

Run the following script and verify no results are returned:

```
#!/bin/bash

awk -F: '($1!~/(halt|sync|shutdown|nfsnobody)/ && $7!~/^(\/usr)?\/sbin\/nologin(\/)?$/ && $7!~/(\/usr)?\/bin\/false(\/)?$/) { print $1 " " $6 }' /etc/passwd | while read -r user dir; do
   if [ ! -d "$dir" ]; then
      echo "User: \"$user\" home directory: \"$dir\" does not exist."
   else
      owner=$(stat -L -c "%U" "$dir")
      if [ "$owner" != "$user" ]; then
         echo "User: \"$user\" home directory: \"$dir\" is owned by \"$owner\""
      fi
   fi
done
```

#### Remediation

Change the ownership of any home directories that are not owned by the defined user to the correct user. The following script will create missing home directories, set the owner, and set the permissions for interactive users' home directories:

```
#!/bin/bash

awk -F: '($1!~/(halt|sync|shutdown|nfsnobody)/ && $7!~/^(\/usr)?\/sbin\/nologin(\/)?$/ && $7!~/(\/usr)?\/bin\/false(\/)?$/) { print $1 " " $6 }' /etc/passwd | while read -r user dir; do
   if [ ! -d "$dir" ]; then
      echo "User: \"$user\" home directory: \"$dir\" does not exist, creating home directory"
      mkdir "$dir"
      chmod g-w,o-rwx "$dir"
      chown "$user" "$dir"
   else
      owner=$(stat -L -c "%U" "$dir")
      if [ "$owner" != "$user" ]; then
         chmod g-w,o-rwx "$dir"
         chown "$user" "$dir"
      fi
   fi
done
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

Vul ID: V-204469
Rule ID: SV-204469r603830_rule
STIG ID: RHEL-07-020640
Severity: CAT II
```

<a id="rec-6-2-13"></a>

### 6.2.13 Ensure users' home directories permissions are 750 or more restrictive (Automated)

*PDF pages 945-947*

> **Derived for automation** (not CIS text): STIG RHEL-07-020630

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

#### Description

While the system administrator can establish secure permissions for users' home directories, the users can easily override these.

#### Rationale

Group or world-writable user home directories may enable malicious users to steal or modify other users' data or to gain another user's system privileges.

#### Audit

Run the following script and verify no results are returned:

```
#!/bin/bash

awk -F: '($1!~/(halt|sync|shutdown|nfsnobody)/ && $7!~/^(\/usr)?\/sbin\/nologin(\/)?$/ && $7!~/(\/usr)?\/bin\/false(\/)?$/)
{print $1 " " $6}' /etc/passwd | while read -r user dir; do
   if [ ! -d "$dir" ]; then
      echo "User: \"$user\" home directory: \"$dir\" doesn't exist"
   else
      dirperm=$(stat -L -c "%A" "$dir")
      if [ "$(echo "$dirperm" | cut -c6)" != "-" ] || [ "$(echo "$dirperm" | cut -c8)" != "-" ] || [ "$(echo "$dirperm" | cut -c9)" != "-" ] || [ "$(echo "$dirperm" | cut -c10)" != "-" ]; then
         echo "User: \"$user\" home directory: \"$dir\" has permissions: \"$(stat -L -c "%a" "$dir")\""
      fi
   fi
done
```

#### Remediation

Making global modifications to user home directories without alerting the user community can result in unexpected outages and unhappy users. Therefore, it is recommended that a monitoring policy be established to report user file permissions and determine the action to be taken in accordance with site policy. The following script can be used to remove permissions is excess of `750` from users' home directories:

```
#!/bin/bash

awk -F: '($1!~/(halt|sync|shutdown|nfsnobody)/ && $7!~/^(\/usr)?\/sbin\/nologin(\/)?$/ && $7!~/(\/usr)?\/bin\/false(\/)?$/)
{print $6}' /etc/passwd | while read -r dir; do
   if [ -d "$dir" ]; then
      dirperm=$(stat -L -c "%A" "$dir")
      if [ "$(echo "$dirperm" | cut -c6)" != "-" ] || [ "$(echo "$dirperm" | cut -c8)" != "-" ] || [ "$(echo "$dirperm" | cut -c9)" != "-" ] || [ "$(echo "$dirperm" | cut -c10)" != "-" ]; then
         chmod g-w,o-rwx "$dir"
      fi
   fi
done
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

Vul ID: V-204468
Rule ID: SV-204468r603828_rule
STIG ID: RHEL-07-020630
Severity: CAT II
```

<a id="rec-6-2-14"></a>

### 6.2.14 Ensure users' dot files are not group or world writable (Automated)

*PDF pages 948-949*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

While the system administrator can establish secure permissions for users' "dot" files, the users can easily override these.

#### Rationale

Group or world-writable user configuration files may enable malicious users to steal or modify other users' data or to gain another user's system privileges.

#### Audit

Run the following script and verify no results are returned:

```
#!/bin/bash

awk -F: '($1!~/(halt|sync|shutdown|nfsnobody)/ && $7!~/^(\/usr)?\/sbin\/nologin(\/)?$/ && $7!~/(\/usr)?\/bin\/false(\/)?$/) { print $1 " " $6 }' /etc/passwd | while read -r user dir; do
   if [ -d "$dir" ]; then
      for file in "$dir"/.*; do
         if [ ! -h "$file" ] && [ -f "$file" ]; then
            fileperm=$(stat -L -c "%A" "$file")
            if [ "$(echo "$fileperm" | cut -c6)" != "-" ] || [ "$(echo "$fileperm" | cut -c9)" != "-" ]; then
               echo "User: \"$user\" file: \"$file\" has permissions: \"$fileperm\""
            fi
         fi
      done
   fi
done
```

#### Remediation

Making global modifications to users' files without alerting the user community can result in unexpected outages and unhappy users. Therefore, it is recommended that a monitoring policy be established to report user dot file permissions and determine the action to be taken in accordance with site policy. The following script will remove excessive permissions on dot files within interactive users' home directories.

```
#!/bin/bash

awk -F: '($1!~/(halt|sync|shutdown|nfsnobody)/ && $7!~/^(\/usr)?\/sbin\/nologin(\/)?$/ && $7!~/(\/usr)?\/bin\/false(\/)?$/) { print $6 }' /etc/passwd | while read -r dir; do
   if [ -d "$dir" ]; then
      for file in "$dir"/.*; do
         if [ ! -h "$file" ] && [ -f "$file" ]; then
            fileperm=$(stat -L -c "%A" "$file")
            if [ "$(echo "$fileperm" | cut -c6)" != "-" ] || [ "$(echo "$fileperm" | cut -c9)" != "-" ]; then
               chmod go-w "$file"
            fi
         fi
      done
   fi
done
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-2-15"></a>

### 6.2.15 Ensure no users have .forward files (Automated)

*PDF pages 950-951*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `.forward` file specifies an email address to forward the user's mail to.

#### Rationale

Use of the `.forward` file poses a security risk in that sensitive data may be inadvertently transferred outside the organization. The `.forward` file also poses a risk as it can be used to execute commands that may perform unintended actions.

#### Audit

Run the following script and verify no results are returned:

```
#!/bin/bash

awk -F: '($1!~/(root|halt|sync|shutdown|nfsnobody)/ && $7!~/^(\/usr)?\/sbin\/nologin(\/)?$/ && $7!~/(\/usr)?\/bin\/false(\/)?$/) { print $1 " " $6 }' /etc/passwd | while read -r user dir; do
   if [ -d "$dir" ]; then
      file="$dir/.forward"
      if [ ! -h "$file" ] && [ -f "$file" ]; then
         echo "User: \"$user\" file: \"$file\" exists"
      fi
   fi
done
```

#### Remediation

Making global modifications to users' files without alerting the user community can result in unexpected outages and unhappy users. Therefore, it is recommended that a monitoring policy be established to report user `.forward` files and determine the action to be taken in accordance with site policy. The following script will remove `.forward` files from interactive users' home directories

```
#!/bin/bash

awk -F: '($1!~/(root|halt|sync|shutdown|nfsnobody)/ && $7!~/^(\/usr)?\/sbin\/nologin(\/)?$/ && $7!~/(\/usr)?\/bin\/false(\/)?$/) { print $6 }' /etc/passwd | while read -r dir; do
   if [ -d "$dir" ]; then
      file="$dir/.forward"
      [ ! -h "$file" ] && [ -f "$file" ] && rm -f "$file"
   fi
done
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-6-2-16"></a>

### 6.2.16 Ensure no users have .netrc files (Automated)

*PDF pages 952-954*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `.netrc` file contains data for logging into a remote host for file transfers via FTP.

While the system administrator can establish secure permissions for users' `.netrc` files, the users can easily override these.

#### Rationale

The `.netrc` file presents a significant security risk since it stores passwords in unencrypted form. Even if FTP is disabled, user accounts may have brought over .netrc files from other systems which could pose a risk to those systems.

If a `.netrc` file is required, and follows local site policy, it should have permissions of `600` or more restrictive.

#### Audit

Run the following script. This script will return:

 FAILED: for any .netrc file with permissions less restrictive than 600  WARNING: for any .netrc files that exist in interactive users' home directories.

```
#!/bin/bash

awk -F: '($1!~/(halt|sync|shutdown|nfsnobody)/ && $7!~/^(\/usr)?\/sbin\/nologin(\/)?$/ && $7!~/(\/usr)?\/bin\/false(\/)?$/) { print $1 " " $6 }' /etc/passwd | while read -r user dir; do
   if [ -d "$dir" ]; then
      file="$dir/.netrc"
      if [ ! -h "$file" ] && [ -f "$file" ]; then
         if stat -L -c "%A" "$file" | cut -c4-10 |  grep -Eq '[^-]+'; then
            echo "FAILED: User: \"$user\" file: \"$file\" exists with permissions: \"$(stat -L -c "%a" "$file")\", remove file or excessive permissions"
         else
            echo "WARNING: User: \"$user\" file: \"$file\" exists with permissions: \"$(stat -L -c "%a" "$file")\", remove file unless required"
         fi
      fi
   fi
done
```

Verify:

 Any lines beginning with `FAILED:` - File should be removed unless deemed necessary, in accordance with local site policy, and permissions are updated to be `600` or more restrictive  Any lines beginning with `WARNING:` - File should be removed unless deemed necessary, and in accordance with local site policy

#### Remediation

Making global modifications to users' files without alerting the user community can result in unexpected outages and unhappy users. Therefore, it is recommended that a monitoring policy be established to report user `.netrc` files and determine the action to be taken in accordance with site policy. The following script will remove .netrc files from interactive users' home directories

```
#!/bin/bash

awk -F: '($1!~/(halt|sync|shutdown|nfsnobody)/ && $7!~/^(\/usr)?\/sbin\/nologin(\/)?$/ && $7!~/(\/usr)?\/bin\/false(\/)?$/) { print $6 }'  /etc/passwd | while read -r dir; do
   if [ -d "$dir" ]; then
      file="$dir/.netrc"
      [ ! -h "$file" ] && [ -f "$file" ] && rm -f "$file"
   fi
done
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.6 Securely Manage Enterprise Assets and Software<br>Securely manage enterprise assets and software. Example implementations include managing configuration through version-controlled-infrastructure-as-code and accessing administrative interfaces over secure network protocols, such as Secure Shell (SSH) and Hypertext Transfer Protocol Secure (HTTPS). Do not use insecure management protocols, such as Telnet (Teletype Network) and HTTP, unless operationally essential. | ● | ● | ● |
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  | ● | ● |

#### Additional Information

While the complete removal of .netrc files is recommended, if any are required on the system secure permissions must be applied.

<a id="rec-6-2-17"></a>

### 6.2.17 Ensure no users have .rhosts files (Automated)

*PDF pages 955-956*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

While no `.rhosts` files are shipped by default, users can easily create them.

#### Rationale

This action is only meaningful if `.rhosts` support is permitted in the file `/etc/pam.conf` . Even though the `.rhosts` files are ineffective if support is disabled in `/etc/pam.conf` , they may have been brought over from other systems and could contain information useful to an attacker for those other systems.

#### Audit

Run the following script and verify no results are returned:

```
#!/bin/bash

awk -F: '($1!~/(root|halt|sync|shutdown|nfsnobody)/ && $7!~/^(\/usr)?\/sbin\/nologin(\/)?$/ && $7!~/(\/usr)?\/bin\/false(\/)?$/) { print $1 " " $6 }' /etc/passwd | while read -r user dir; do
   if [ -d "$dir" ]; then
      file="$dir/.rhosts"
      if [ ! -h "$file" ] && [ -f "$file" ]; then
         echo "User: \"$user\" file: \"$file\" exists"
      fi
   fi
done
```

#### Remediation

Making global modifications to users' files without alerting the user community can result in unexpected outages and unhappy users. Therefore, it is recommended that a monitoring policy be established to report user `.rhosts` files and determine the action to be taken in accordance with site policy. The following script will remove `.rhosts` files from interactive users' home directories

```
#!/bin/bash

awk -F: '($1!~/(root|halt|sync|shutdown|nfsnobody)/ && $7!~/^(\/usr)?\/sbin\/nologin(\/)?$/ && $7!~/(\/usr)?\/bin\/false(\/)?$/) { print $6 }' /etc/passwd | while read -r dir; do
   if [ -d "$dir" ]; then
      file="$dir/.rhosts"
      [ ! -h "$file" ] && [ -f "$file" ] && rm -f "$file"
   fi
done
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  | ● | ● |

<a id="rec-6-2-18"></a>

### 6.2.18 Ensure there are no unnecessary accounts (Manual)

*PDF pages 957-958*

> **Derived for automation** (not CIS text): STIG RHEL-07-020270

#### Profile Applicability

  STIG

#### Description

The operating system must not have unnecessary accounts.

#### Rationale

Accounts providing no operational purpose provide additional opportunities for system compromise. Unnecessary accounts include user accounts for individuals not requiring access to the system and application accounts for applications not installed on the system.

#### Audit

Verify all accounts on the system are assigned to an active system, application, or user account. Obtain the list of authorized system accounts from the Authorizing Official. Check the system accounts on the system with the following command:

```
# more /etc/passwd

root:x:0:0:root:/root:/bin/bash
bin:x:1:1:bin:/bin:/sbin/nologin
daemon:x:2:2:daemon:/sbin:/sbin/nologin
sync:x:5:0:sync:/sbin:/bin/sync
shutdown:x:6:0:shutdown:/sbin:/sbin/shutdown
halt:x:7:0:halt:/sbin:/sbin/halt games:x:12:100:games:/usr/games:/sbin/nologin gopher:x:13:30:gopher:/var/gopher:/sbin/nologin
```

Accounts such as "games" and "gopher" are not authorized accounts as they do not support authorized system functions. If the accounts on the system do not match the provided documentation, or accounts that do not support an authorized system function are present, refer to the remediation procedure below.

#### Remediation

Configure the system so all accounts on the system are assigned to an active system, application, or user account. Remove accounts that do not support approved system activities or that allow for a normal user to perform administrative-level actions. To remove the user, the user's home directory and the users mail spool

```
# userdel -r user's username
```

<details><summary>Corrected copy (not CIS text): the PDF writes the argument as prose ("user's username"); shown as a <username> placeholder</summary>

```
# userdel -r <username>
```

</details>

Document all authorized accounts on the system.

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

Vul ID: V-204460
Rule ID: SV-204460r603261_rule
STIG ID: RHEL-07-020270
Severity: CAT II
```

<a id="rec-6-2-19"></a>

### 6.2.19 Ensure all local interactive user home directories are group- owned (Automated)

*PDF pages 959-960*

> **Derived for automation** (not CIS text): /home/smithj group=users; STIG RHEL-07-020650

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that all local interactive user home directories are group-owned by the home directory owners primary group.

#### Rationale

If the Group Identifier `(GID)` of a local interactive user's home directory is not the same as the primary `GID` of the user, this would allow unauthorized access to the user's files, and users that share the same group may not be able to access files that they legitimately should.

#### Audit

Verify the assigned home directory of all local interactive users is group-owned by that user's primary `GID`. Check the home directory assignment for all local interactive users on the system with the following command:

```
# ls -ld $(egrep ':[0-9]{4}' /etc/passwd | cut -d: -f6)

-rwxr-x--- 1 smithj users 18 Mar 5 17:06 /home/smithj
```

Check the user's primary group with the following command:

```
# grep users /etc/group

users:x:250:smithj,jonesj,jacksons
```

If the local interactive users home directory referenced in `/etc/passwd` is not group-owned by that user's primary `GID`, refer to the remediation procedure below.

#### Remediation

Change the group owner of a local interactive user's home directory to the group found in `/etc/passwd`. To change the group owner of a local interactive user's home directory, use the following command: Note: The example will be for the user `smithj`, who has a home directory of `/home/smithj`, and has a primary group of users.

```
# chgrp users /home/smithj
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

Vul ID: V-204470
Rule ID: SV-204470r744102_rule
STIG ID: RHEL-07-020650
Severity: CAT II
```

<a id="rec-6-2-20"></a>

### 6.2.20 Ensure that all files and directories contained in local interactive user home directories are owned by the user (Automated)

*PDF pages 961-962*

> **Derived for automation** (not CIS text): /home/smithj/<file owner=smithj; STIG RHEL-07-020660

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that all files and directories contained in local interactive user home directories are owned by the user of the home directory.

#### Rationale

If local interactive users do not own the files in their directories, unauthorized users may be able to access them. Additionally, if files are not owned by the user, this could be an indication of system compromise.

#### Audit

Verify all files and directories in a local interactive user's home directory are owned by the user. Check the owner of all files and directories in a local interactive user's home directory with the following command: Note: The example will be for the user `smithj`, who has a home directory of `/home/smithj`.

```
# ls -lLR /home/smithj

-rw-r--r-- 1 smithj smithj 18 Mar 5 17:06 file1
-rw-r--r-- 1 smithj smithj 193 Mar 5 17:06 file2
-rw-r--r-- 1 smithj smithj 231 Mar 5 17:06 file3
```

If any files are found with an owner different than the home directory user, refer to the remediation procedure below.

#### Remediation

Change the owner of a local interactive user's files and directories to that owner. To change the owner of a local interactive user's files and directories, use the following command: Note: The example will be for the user `smithj`, who has a home directory of `/home/smithj`.

```
# chown smithj /home/smithj/<file or directory>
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

Vul ID: V-204471
Rule ID: SV-204471r744105_rule
STIG ID: RHEL-07-020660
Severity: CAT II
```

<a id="rec-6-2-21"></a>

### 6.2.21 Ensure local interactive user is a member of the group owner. (Automated)

*PDF pages 963-964*

> **Derived for automation** (not CIS text): /home/smithj/<file> group=users; STIG RHEL-07-020670

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that all files and directories contained in local interactive user home directories are group-owned by a group of which the home directory owner is a member.

#### Rationale

If a local interactive user's files are group-owned by a group of which the user is not a member, unintended users may be able to access them.

#### Audit

Verify all files and directories in a local interactive user home directory are group-owned by a group the user is a member of. Check the group owner of all files and directories in a local interactive user's home directory with the following command: Note: The example will be for the user `smithj`, who has a home directory of `/home/smithj`.

```
# ls -lLR /<home directory>/<users home directory>/

-rw-r--r-- 1 smithj smithj 18 Mar 5 17:06 file1
-rw-r--r-- 1 smithj smithj 193 Mar 5 17:06 file2
-rw-r--r-- 1 smithj sa 231 Mar 5 17:06 file3
```

If any files are found with an owner different than the group home directory user, check to see if the user is a member of that group with the following command:

```
# grep smithj /etc/group

sa:x:100:juan,shelley,bob,smithj
smithj:x:521:smithj
```

If the user is not a member of a group that group owns file(s) in a local interactive user's home directory, refer to the remediation procedure below.

#### Remediation

Change the group of a local interactive user's files and directories to a group that the interactive user is a member of. To change the group owner of a local interactive user's files and directories, use the following command: Note: The example will be for the user `smithj`, who has a home directory of `/home/smithj` and is a member of the users group.

```
# chgrp users /home/smithj/<file>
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

Vul ID: V-204472
Rule ID: SV-204472r603261_rule
STIG ID: RHEL-07-020670
Severity: CAT II
```

<a id="rec-6-2-22"></a>

### 6.2.22 Ensure users' files and directories within the home directory permissions are 750 or more restrictive (Automated)

*PDF pages 965-966*

> **Derived for automation** (not CIS text): /home/smithj/<file> mode=0750; STIG RHEL-07-020680

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that all files and directories contained in local interactive user home directories have a mode of `0750` or less permissive.

#### Rationale

If a local interactive user files have excessive permissions, unintended users may be able to access or modify them.

#### Audit

Verify all files and directories contained in a local interactive user home directory, excluding local initialization files, have a mode of `0750`. Check the mode of all non-initialization files in a local interactive user home directory with the following command: Files that begin with a `.` are excluded from this requirement. Note: The example will be for the user `smithj`, who has a home directory of `/home/smithj`.

```
# ls -lLR /home/smithj

-rwxr-x--- 1 smithj smithj 18 Mar 5 17:06 file1
-rwxr----- 1 smithj smithj 193 Mar 5 17:06 file2
-rw-r-x--- 1 smithj smithj 231 Mar 5 17:06 file3
```

If any files are found with a mode more permissive than `0750`, refer to the remediation procedure below.

#### Remediation

Set the mode on files and directories in the local interactive user home directory with the following command: Note: The example will be for the user `smithj`, who has a home directory of `/home/smithj` and is a member of the users group.

```
# chmod 0750 /home/smithj/<file>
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

Vul ID: V-204473
Rule ID: SV-204473r603261_rule
STIG ID: RHEL-07-020680
Severity: CAT II
```

<a id="rec-6-2-23"></a>

### 6.2.23 Ensure local interactive users' dot files for are owned by the user or root. (Automated)

*PDF pages 967-968*

> **Derived for automation** (not CIS text): /home/smithj/.* owner=smithj; STIG RHEL-07-020690

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that all local initialization `(dot)` files for interactive users are owned by the home directory user or root.

#### Rationale

Local initialization `(dot)` files are used to configure the user's shell environment upon logon. Malicious modification of these files could compromise accounts upon logon.

#### Audit

Verify all local initialization files for interactive users are owned by the `home directory` `user` or `root`. Check the owner on all local initialization files with the following command: Note: The example will be for the `smithj` user, who has a home directory of `/home/smithj`.

```
# ls -al /home/smithj/.* | more

-rwxr-xr-x 1 smithj users 896 Mar 10 2011 .bash_profile
-rwxr-xr-x 1 smithj users 497 Jan 6 2007 .login
-rwxr-xr-x 1 smithj users 886 Jan 6 2007 .profile
```

If any file that sets a local interactive user's environment variables to override the system is not owned by the `home directory owner` or `root`, refer to the remediation procedure below.

#### Remediation

Set the owner of the local initialization files for interactive users to either the `home` `directory owner` or `root` with the following command: Note: The example will be for the `smithj` user, who has a home directory of `/home/smithj`.

```
# chown smithj /home/smithj/.*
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

Vul ID: V-204474
Rule ID: SV-204474r603834_rule
STIG ID: RHEL-07-020690
Severity: CAT II
```

<a id="rec-6-2-24"></a>

### 6.2.24 Ensure local interactive users' dot files are group-owned by the users group or root. (Automated)

*PDF pages 969-971*

> **Derived for automation** (not CIS text): /home/smithj/<file> group=users; STIG RHEL-07-020700

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that all local initialization `(dot)` files for local interactive users are group-owned by the `users primary group` or `root`.

#### Rationale

Local initialization `(dot)` files for interactive users are used to configure the user's shell environment upon logon. Malicious modification of these files could compromise accounts upon logon.

#### Audit

Verify the local initialization files of all local interactive users are group-owned by that user's primary Group Identifier `(GID)`. Check the home directory assignment for all non-privileged users on the system with the following command: Note: The example will be for the `smithj` user, who has a home directory of `/home/smithj` and a primary group of `users`.

```
# cut -d: -f 1,4,6 /etc/passwd | egrep ":[1-4][0-9]{3}"

smithj:1000:/home/smithj
# grep 1000 /etc/group

users:x:1000:smithj,jonesj,jacksons
```

Note: This may miss interactive users that have been assigned a privileged User Identifier `(UID)`. Evidence of interactive use may be obtained from a number of log files containing system logon information. Check the group owner of all local interactive user's initialization files with the following command:

```
# ls -al /home/smithj/.*

-rwxr-xr-x 1 smithj users 896 Mar 10 2011 .profile
-rwxr-xr-x 1 smithj users 497 Jan 6 2007 .login
-rwxr-xr-x 1 smithj users 886 Jan 6 2007 .something
```

If all local interactive user's initialization files are not group-owned by that user's primary `GID`, refer to the remediation procedure below.

#### Remediation

Change the group owner of a local interactive user's files to the group found in `/etc/passwd` for the user. To change the group owner of a local interactive user's home directory, use the following command: Note: The example will be for the user `smithj`, who has a home directory of `/home/smithj`, and has a primary group of users.

```
# chgrp users /home/smithj/<file>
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

Vul ID: V-204475
Rule ID: SV-204475r603836_rule
STIG ID: RHEL-07-020700
Severity: CAT II
```

<a id="rec-6-2-25"></a>

### 6.2.25 Ensure users' dot files have 0740 or less set. (Automated)

*PDF pages 972-973*

> **Derived for automation** (not CIS text): /home/smithj/.<INIT_FILE> mode=0740; STIG RHEL-07-020710

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that all local initialization `(dot)` files have mode `0740` or less permissive.

#### Rationale

Local initialization `(dot)` files are used to configure the user's shell environment upon logon. Malicious modification of these files could compromise accounts upon logon.

#### Audit

Verify that all local initialization files have a mode of `0740` or less permissive. Check the mode on all local initialization files with the following command: Note: The example will be for the `smithj` user, who has a home directory of `/home/smithj`.

```
# ls -al /home/smithj/.* | more

-rwxr----- 1 smithj users 896 Mar 10 2011 .profile
-rwxr----- 1 smithj users 497 Jan 6 2007 .login
-rwxr----- 1 smithj users 886 Jan 6 2007 .something
```

If any local initialization files have a mode more permissive than `0740`, refer to the remediation procedure below.

#### Remediation

Set the mode of the local initialization files to `0740` with the following command: Note: The example will be for the `smithj` user, who has a home directory of `/home/smithj`.

```
# chmod 0740 /home/smithj/.<INIT_FILE>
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

Vul ID: V-204476
Rule ID: SV-204476r603261_rule
STIG ID: RHEL-07-020710
Severity: CAT II
```

<a id="rec-6-2-26"></a>

### 6.2.26 Ensure local interactive users' dot files executable paths resolve to the users home directory. (Manual)

*PDF pages 974-976*

> **Derived for automation** (not CIS text): STIG RHEL-07-020720

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that all local interactive user initialization `(dot)` files executable search paths contain only paths that resolve to the users home directory.

#### Rationale

The executable search path `(typically the PATH environment variable)` contains a list of directories for the shell to search to find executables. If this path includes the current working directory `(other than the user's home directory)`, executables in these directories may be executed instead of system commands. This variable is formatted as a colon-separated list of directories. If there is an empty entry, such as a leading or trailing colon or two consecutive colons, this is interpreted as the current working directory. If deviations from the default system search path for the local interactive user are required, they must be documented with the Information System Security Officer (ISSO).

#### Audit

Verify that all local interactive user initialization files' `(dot)` executable search path statements do not contain statements that will reference a working directory other than the users' home directory. Check the executable search path statement for all local interactive user initialization files in the users' home directory with the following commands: Note: The example will be for the `smithj` user, which has a home directory of `/home/smithj`.

```
# grep -i path /home/smithj/.*

/home/smithj/.bash_profile:PATH=$PATH:$HOME/.local/bin:$HOME/bin /home/smithj/.bash_profile:export PATH
```

If any local interactive user initialization files have executable search path statements that include directories outside of their home directory, refer to the remediation procedure below.

#### Remediation

Edit the local interactive user initialization files to change any PATH variable statements that reference directories other than their home directory. Note: The example will be for the `smithj` user, which has a home directory of `/home/smithj`. Utilizing the files listed in the Audit run this command to edit them and change the PATH variable statement. Example: `vim /home/smithj/.bash_profile` Update the PATH accordingly:

```
:PATH=$PATH:$HOME/.local/bin:$HOME/bin
```

If a local interactive user requires path variables to reference a directory owned by the application, it must be documented with the ISSO.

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

Vul ID: V-204477
Rule ID: SV-204477r603261_rule
STIG ID: RHEL-07-020720

Severity: CAT II
```
