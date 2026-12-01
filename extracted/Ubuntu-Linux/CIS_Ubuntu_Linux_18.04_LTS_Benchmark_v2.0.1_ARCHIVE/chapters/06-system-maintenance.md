# CIS Ubuntu Linux 18.04 LTS Benchmark v2.0.1

[Back to index](../README.md)

## 6 System Maintenance

Recommendations in this section are intended as maintenance and are intended to be checked on a frequent basis to ensure system stability. Many recommendations do not have quick remediations and require investigation into the cause and best fix available and may indicate an attempted breach of system security.

## 6.1 System File Permissions

This section provides guidance on securing aspects of system files and directories.

<a id="rec-6-1-1"></a>

### 6.1.1 Audit system file permissions (Not Scored)

*PDF pages 458-459*

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

#### Description

The Ubuntu package manager has a number of useful options. One of these, the `--verify` option, can be used to verify that system packages are correctly installed. The `--verify` option can be used to verify a particular package or to verify all system packages. If no output is returned, the package is installed correctly. The following table describes the meaning of output from the verify option:

```
Code   Meaning
```

```
S      File size differs.
```

```
M      File mode differs (includes permissions and file type).
```

```
5      The MD5 checksum differs.
```

```
D      The major and minor version numbers differ on a device file.
```

```
L      A mismatch occurs in a link.
```

```
U      The file ownership differs.
```

```
G      The file group owner differs.
```

```
T      The file time (mtime) differs.
```

The `dpkg -S` command can be used to determine which package a particular file belongs to. For example the following command determines which package the `/bin/bash` file belongs to:

```
# dpkg -S /bin/bash
```

```
bash: /bin/bash
```

To verify the settings for the package that controls the `/bin/bash` file, run the following:

```
# dpkg --verify bash
```

```
??5?????? c /etc/bash.bashrc
```

#### Rationale

It is important to confirm that packaged system files and directories are maintained with the permissions they were intended to have from the OS vendor.

#### Audit

Run the following command to review all installed packages. Note that this may be very time consuming and may be best scheduled via the `cron` utility. It is recommended that the output of this command be redirected to a file that can be reviewed later.

```
# dpkg --verify <package name>
```

#### Remediation

Correct any discrepancies found and rerun the audit until output is clean or risk is mitigated or accepted.

**Notes:**

Since packages and important files may change with new updates and releases, it is recommended to verify everything, not just a finite list of files. This can be a time consuming task and results may depend on site policy therefore it is not a scorable benchmark item, but is provided for those interested in additional security measures.

Some of the recommendations of this benchmark alter the state of files audited by this recommendation. The audit command will alert for all changes to a file permissions even if the new state is more secure than the default.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. |  |  |  |

<a id="rec-6-1-2"></a>

### 6.1.2 Ensure permissions on /etc/passwd are configured (Scored)

*PDF pages 460-460*

> **Derived for automation** (not CIS text): /etc/passwd owner=root group=root; /etc/passwd mode=u-x,go-wx

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `/etc/passwd` file contains user account information that is used by many system utilities and therefore must be readable for these utilities to operate.

#### Rationale

It is critical to ensure that the `/etc/passwd` file is protected from unauthorized write access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.

#### Audit

Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` is `644`:

```
# stat /etc/passwd

Access: (0644/-rw-r--r--)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following command to set permissions on `/etc/passwd`:

```
# chown root:root /etc/passwd
```

```
# chmod u-x,go-wx /etc/passwd
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  |  |  |

<a id="rec-6-1-3"></a>

### 6.1.3 Ensure permissions on /etc/gshadow- are configured (Scored)

*PDF pages 461-462*

> **Derived for automation** (not CIS text): /etc/gshadow- owner=root group=root; /etc/gshadow- owner=root group=shadow; /etc/gshadow- mode=g-wx,o-rwx

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `/etc/gshadow-` file is used to store backup information about groups that is critical to the security of those accounts, such as the hashed password and other security information.

#### Rationale

It is critical to ensure that the `/etc/gshadow-` file is protected from unauthorized access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.

#### Audit

Run the following command and verify verify `Uid` is `0/root, Gid` is `0/root` or `<gid>/shadow,` and `Access` is `640` or more restrictive:

```
# stat /etc/gshadow-

Access: (0640/-rw-r-----)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the one of the following chown commands as appropriate and the chmod to set permissions on `/etc/gshadow-` :

```
# chown root:root /etc/gshadow-
```

**OR**

```
# chown root:shadow /etc/gshadow-
```

```
# chmod g-wx,o-rwx /etc/gshadow-
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  |  |  |

<a id="rec-6-1-4"></a>

### 6.1.4 Ensure permissions on /etc/shadow are configured (Scored)

*PDF pages 463-463*

> **Derived for automation** (not CIS text): /etc/shadow mode=o-rwx,g-wx; /etc/shadow owner=root group=shadow

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `/etc/shadow` file is used to store the information about user accounts that is critical to the security of those accounts, such as the hashed password and other security information.

#### Rationale

If attackers can gain read access to the `/etc/shadow` file, they can easily run a password cracking program against the hashed password to break it. Other security information that is stored in the `/etc/shadow` file (such as expiration) could also be useful to subvert the user accounts.

#### Audit

Run the following command and verify verify `Uid` is `0/root, Gid` is `<gid>/shadow,` and `Access` is `640` or more restrictive:

```
# stat /etc/shadow

Access: (0640/-rw-r-----)  Uid: (    0/    root)   Gid: (    42/    shadow)
```

#### Remediation

Run the one following commands to set permissions on `/etc/shadow`:

```
# chmod o-rwx,g-wx /etc/shadow
```

```
# chown root:shadow /etc/shadow
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  |  |  |

<a id="rec-6-1-5"></a>

### 6.1.5 Ensure permissions on /etc/group are configured (Scored)

*PDF pages 464-464*

> **Derived for automation** (not CIS text): /etc/group owner=root group=root; /etc/group mode=644

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `/etc/group` file contains a list of all the valid groups defined in the system. The command below allows read/write access for root and read access for everyone else.

#### Rationale

The `/etc/group` file needs to be protected from unauthorized changes by non-privileged users, but needs to be readable as this information is used with many non-privileged programs.

#### Audit

Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` is `644` :

```
# stat /etc/group

Access: (0644/-rw-r--r--)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following command to set permissions on `/etc/group` :

```
# chown root:root /etc/group

# chmod 644 /etc/group
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  |  |  |

<a id="rec-6-1-6"></a>

### 6.1.6 Ensure permissions on /etc/passwd- are configured (Scored)

*PDF pages 465-465*

> **Derived for automation** (not CIS text): /etc/passwd- owner=root group=root; /etc/passwd- mode=u-x,go-rwx

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `/etc/passwd-` file contains backup user account information.

#### Rationale

It is critical to ensure that the `/etc/passwd-` file is protected from unauthorized access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.

#### Audit

Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` is `600` or more restrictive:

```
# stat /etc/passwd-

Access: (0600/-rw-------)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following command to set permissions on `/etc/passwd-` :

```
# chown root:root /etc/passwd-

# chmod u-x,go-rwx /etc/passwd-
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  |  |  |

<a id="rec-6-1-7"></a>

### 6.1.7 Ensure permissions on /etc/shadow- are configured (Scored)

*PDF pages 466-466*

> **Derived for automation** (not CIS text): /etc/shadow- owner=root group=shadow; /etc/shadow- mode=u-x,go-rwx

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `/etc/shadow-` file is used to store backup information about user accounts that is critical to the security of those accounts, such as the hashed password and other security information.

#### Rationale

It is critical to ensure that the `/etc/shadow-` file is protected from unauthorized access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.

#### Audit

Run the following command and verify verify `Uid` is `0/root, Gid` is `0/root` or `<gid>/shadow,` and `Access` is `640` or more restrictive:

```
# stat /etc/shadow-

Access: (0600/-rw-------)  Uid: (    0/    root)   Gid: (    42/    shadow)
```

#### Remediation

Run the following commands to set permissions on `/etc/shadow-`:

```
# chown root:shadow /etc/shadow-
```

```
# chmod u-x,go-rwx /etc/shadow-
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  |  |  |

<a id="rec-6-1-8"></a>

### 6.1.8 Ensure permissions on /etc/group- are configured (Scored)

*PDF pages 467-467*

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

Run the following command to set permissions on `/etc/group-` :

```
# chown root:root /etc/group-

# chmod u-x,go-wx /etc/group-
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  |  |  |

<a id="rec-6-1-9"></a>

### 6.1.9 Ensure permissions on /etc/gshadow are configured (Scored)

*PDF pages 468-468*

> **Derived for automation** (not CIS text): /etc/gshadow owner=root group=shadow; /etc/gshadow mode=o-rwx,g-wx

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `/etc/gshadow` file is used to store the information about groups that is critical to the security of those accounts, such as the hashed password and other security information.

#### Rationale

If attackers can gain read access to the `/etc/gshadow` file, they can easily run a password cracking program against the hashed password to break it. Other security information that is stored in the `/etc/gshadow` file (such as group administrators) could also be useful to subvert the group.

#### Audit

Run the following command and verify `Uid` is `0/root, Gid` is `<gid>/shadow,` and `Access` is `640` or more restrictive:

```
# stat /etc/gshadow

Access: (0640/-rw-r-----)  Uid: (    0/    root)   Gid: (    42/    shadow)
```

#### Remediation

Run the following commands to set permissions on `/etc/gshadow`:

```
# chown root:shadow /etc/gshadow

# chmod o-rwx,g-wx /etc/gshadow
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  |  |  |

<a id="rec-6-1-10"></a>

### 6.1.10 Ensure no world writable files exist (Scored)

*PDF pages 469-470*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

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
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. |  |  |  |

<a id="rec-6-1-11"></a>

### 6.1.11 Ensure no unowned files or directories exist (Scored)

*PDF pages 471-472*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Sometimes when administrators delete users from the password file they neglect to remove all files owned by those users from the system.

#### Rationale

A new user who is assigned the deleted user's user ID or group ID may then end up "owning" these files, and thus have more access on the system than was intended.

#### Audit

Run the following command and verify no files are returned:

```
# df --local -P | awk '{if (NR!=1) print $6}' | xargs -I '{}' find '{}' -xdev -nouser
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
| v7 | 13.2 Remove Sensitive Data or Systems Not Regularly Accessed by Organization<br>Remove sensitive data or systems not regularly accessed by the organization from the network. These systems shall only be used as stand alone systems (disconnected from the network) by the business unit needing to occasionally use the system or completely virtualized and powered off until needed. |  |  |  |

<a id="rec-6-1-12"></a>

### 6.1.12 Ensure no ungrouped files or directories exist (Scored)

*PDF pages 473-474*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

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
| v7 | 13.2 Remove Sensitive Data or Systems Not Regularly Accessed by Organization<br>Remove sensitive data or systems not regularly accessed by the organization from the network. These systems shall only be used as stand alone systems (disconnected from the network) by the business unit needing to occasionally use the system or completely virtualized and powered off until needed. |  |  |  |

<a id="rec-6-1-13"></a>

### 6.1.13 Audit SUID executables (Not Scored)

*PDF pages 475-476*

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
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-6-1-14"></a>

### 6.1.14 Audit SGID executables (Not Scored)

*PDF pages 477-478*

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
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

## 6.2 User and Group Settings

This section provides guidance on securing aspects of the users and groups.

**Note:** The recommendations in this section check local users and groups. Any users or groups from other sources such as LDAP will not be audited. In a domain environment similar checks should be performed against domain users and groups.

<a id="rec-6-2-1"></a>

### 6.2.1 Ensure password fields are not empty (Scored)

*PDF pages 480-480*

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
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  |  |  |

<a id="rec-6-2-2"></a>

### 6.2.2 Ensure no legacy "+" entries exist in /etc/passwd (Scored)

*PDF pages 481-481*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The character + in various files used to be markers for systems to insert data from NIS maps at a certain point in a system configuration file. These entries are no longer required on most systems, but may exist in files that have been imported from other platforms.

#### Rationale

These entries may provide an avenue for attackers to gain privileged access on the system.

#### Audit

Run the following command and verify that no output is returned:

```
# grep '^\+:' /etc/passwd
```

#### Remediation

Remove any legacy '+' entries from `/etc/passwd` if they exist.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16.2 Configure Centralized Point of Authentication<br>Configure access for all accounts through as few centralized points of authentication as possible, including network, security, and cloud systems. |  |  |  |

<a id="rec-6-2-3"></a>

### 6.2.3 Ensure all users' home directories exist (Scored)

*PDF pages 482-483*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Users can be defined in `/etc/passwd` without a home directory or with a home directory that does not actually exist.

#### Rationale

If the user's home directory does not exist or is unassigned, the user will be placed in "/" and will not be able to write any files or have local environment variables set.

#### Audit

Run the following script and verify no results are returned:

```
#!/bin/bash
grep -E -v '^(halt|sync|shutdown)' /etc/passwd | awk -F: '($7 != "'"$(which nologin)"'" && $7 != "/bin/false") { print $1 " " $6 }' | while read -r user dir; do

        if [ ! -d "$dir" ]; then


               echo "The home directory $dir of user $user does not exist."

        fi
done
```

#### Remediation

If any users' home directories do not exist, create them and make sure the respective user owns the directory. Users without an assigned home directory should be removed or assigned a home directory as appropriate.

**Notes:**

The audit script checks all users with interactive shells except halt, sync, shutdown, and nfsnobody.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-6-2-4"></a>

### 6.2.4 Ensure no legacy "+" entries exist in /etc/shadow (Scored)

*PDF pages 484-484*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The character + in various files used to be markers for systems to insert data from NIS maps at a certain point in a system configuration file. These entries are no longer required on most systems, but may exist in files that have been imported from other platforms.

#### Rationale

These entries may provide an avenue for attackers to gain privileged access on the system.

#### Audit

Run the following command and verify that no output is returned:

```
# grep '^\+:' /etc/shadow
```

#### Remediation

Remove any legacy '+' entries from `/etc/shadow` if they exist.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v6 | 16.9 Configure Account Access Centrally<br>Configure access for all accounts through a centralized point of authentication, for example Active Directory or LDAP. Configure network and security devices for centralized authentication as well. |  |  |  |
| v7 | 16.2 Configure Centralized Point of Authentication<br>Configure access for all accounts through as few centralized points of authentication as possible, including network, security, and cloud systems. |  |  |  |

<a id="rec-6-2-5"></a>

### 6.2.5 Ensure no legacy "+" entries exist in /etc/group (Scored)

*PDF pages 485-485*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The character + in various files used to be markers for systems to insert data from NIS maps at a certain point in a system configuration file. These entries are no longer required on most systems, but may exist in files that have been imported from other platforms.

#### Rationale

These entries may provide an avenue for attackers to gain privileged access on the system.

#### Audit

Run the following command and verify that no output is returned:

```
# grep '^\+:' /etc/group
```

#### Remediation

Remove any legacy '+' entries from `/etc/group` if they exist.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16.2 Configure Centralized Point of Authentication<br>Configure access for all accounts through as few centralized points of authentication as possible, including network, security, and cloud systems. |  |  |  |

<a id="rec-6-2-6"></a>

### 6.2.6 Ensure root is the only UID 0 account (Scored)

*PDF pages 486-486*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 4.6 Use of Dedicated Machines For All Administrative Tasks<br>Ensure administrators use a dedicated machine for all administrative tasks or tasks requiring administrative access. This machine will be segmented from the organization's primary network and not be allowed Internet access. This machine will not be used for reading e-mail, composing documents, or browsing the Internet. |  |  |  |

<a id="rec-6-2-7"></a>

### 6.2.7 Ensure root PATH Integrity (Scored)

*PDF pages 487-488*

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

if echo "$PATH" | grep -q "::" ; then

        echo "Empty Directory in PATH (::)"
fi
if echo "$PATH" | grep -q ":$" ; then

        echo "Trailing : in PATH"
fi
for x in $(echo "$PATH" | tr ":" " ") ; do

        if [ -d "$x" ] ; then


               ls -ldH "$x" | awk '


               $9 == "." {print "PATH contains current working directory (.)"}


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
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-6-2-8"></a>

### 6.2.8 Ensure users' home directories permissions are 750 or more restrictive (Scored)

*PDF pages 489-490*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

While the system administrator can establish secure permissions for users' home directories, the users can easily override these.

#### Rationale

Group or world-writable user home directories may enable malicious users to steal or modify other users' data or to gain another user's system privileges.

#### Audit

Run the following script and verify no results are returned:

```
#!/bin/bash

grep -E -v '^(halt|sync|shutdown)' /etc/passwd | awk -F: '($7 != "'"$(which nologin)"'" && $7 != "/bin/false") { print $1 " " $6 }' | while read -r user dir; do

        if [ ! -d "$dir" ]; then


               echo "The home directory ($dir) of user $user does not exist."

        else


               dirperm="$(ls -ld "$dir" | cut -f1 -d" ")"


               if [ "$(echo "$dirperm" | cut -c6)" != "-" ]; then



                       echo "Group Write permission set on the home directory \"$dir\" of user $user"


               fi


               if [ "$(echo "$dirperm" | cut -c8)" != "-" ]; then



                       echo "Other Read permission set on the home directory \"$dir\" of user $user"


               fi


               if [ "$(echo "$dirperm" | cut -c9)" != "-" ]; then



                       echo "Other Write permission set on the home directory \"$dir\" of user $user"


               fi


               if [ "$(echo "$dirperm" | cut -c10)" != "-" ]; then



                       echo "Other Execute permission set on the home directory \"$dir\" of user $user"
               fi
        fi
done
```

#### Remediation

Making global modifications to user home directories without alerting the user community can result in unexpected outages and unhappy users. Therefore, it is recommended that a monitoring policy be established to report user file permissions and determine the action to be taken in accordance with site policy.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. |  |  |  |

<a id="rec-6-2-9"></a>

### 6.2.9 Ensure users own their home directories (Scored)

*PDF pages 491-492*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The user home directory is space defined for the particular user to set local environment variables and to store personal files.

#### Rationale

Since the user is accountable for files stored in the user home directory, the user must be the owner of the directory.

#### Audit

Run the following script and verify no results are returned:

```
#!/bin/bash

grep -E -v '^(halt|sync|shutdown)' /etc/passwd | awk -F: '($7 != "'"$(which nologin)"'" && $7 != "/bin/false") { print $1 " " $6 }' | while read -r user dir; do

        if [ ! -d "$dir" ]; then


               echo "The home directory \"$dir\" of user $user does not exist."

        else


               owner=$(stat -L -c "%U" "$dir")


               if [ "$owner" != "$user" ]; then



                       echo "The home directory \"$dir\" of user $user is owned by $owner."


               fi

        fi
done
```

#### Remediation

Change the ownership of any home directories that are not owned by the defined user to the correct user.

**Notes:**

On some distributions the `/sbin/nologin` should be replaced with `/usr/sbin/nologin`.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. |  |  |  |

<a id="rec-6-2-10"></a>

### 6.2.10 Ensure users' dot files are not group or world writable (Scored)

*PDF pages 493-494*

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

grep -E -v '^(halt|sync|shutdown)' /etc/passwd | awk -F: '($7 != "'"$(which nologin)"'" && $7 != "/bin/false") { print $1 " " $6 }' | while read -r user dir; do

        if [ ! -d "$dir" ]; then


               echo "The home directory \"$dir\" of user \"$user\" does not exist."

        else


               for file in "$dir"/.[A-Za-z0-9]*; do



                       if [ ! -h "$file" ] && [ -f "$file" ]; then




                               fileperm="$(ls -ld "$file" | cut -f1 -d" ")"




                               if [ "$(echo "$fileperm" | cut -c6)"  != "-" ]; then





                                      echo "Group Write permission set on file $file"




                               fi




                               if [ "$(echo "$fileperm" | cut -c9)"  != "-" ]; then





                                      echo "Other Write permission set on file \"$file\""




                               fi



                       fi


               done

        fi
done
```

#### Remediation

Making global modifications to users' files without alerting the user community can result in unexpected outages and unhappy users. Therefore, it is recommended that a monitoring policy be established to report user dot file permissions and determine the action to be taken in accordance with site policy.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. |  |  |  |

<a id="rec-6-2-11"></a>

### 6.2.11 Ensure no users have .forward files (Scored)

*PDF pages 495-496*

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

grep -E -v '^(root|halt|sync|shutdown)' /etc/passwd | awk -F: '($7 != "'"$(which nologin)"'" && $7 != "/bin/false") { print $1 " " $6 }' | while read -r user dir; do

        if [ ! -d "$dir" ]; then


               echo "The home directory ($dir) of user $user does not exist."

        else


               if [ ! -h "$dir/.forward" ] && [ -f "$dir/.forward" ]; then



                       echo ".forward file \"$dir/.forward\" exists"


               fi

        fi
done
```

#### Remediation

Making global modifications to users' files without alerting the user community can result in unexpected outages and unhappy users. Therefore, it is recommended that a monitoring policy be established to report user `.forward` files and determine the action to be taken in accordance with site policy.

**Notes:**

On some distributions the `/sbin/nologin` should be replaced with `/usr/sbin/nologin`.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-6-2-12"></a>

### 6.2.12 Ensure no users have .netrc files (Scored)

*PDF pages 497-498*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `.netrc` file contains data for logging into a remote host for file transfers via FTP.

#### Rationale

The `.netrc` file presents a significant security risk since it stores passwords in unencrypted form. Even if FTP is disabled, user accounts may have brought over `.netrc` files from other systems which could pose a risk to those systems.

#### Audit

Run the following script and verify no results are returned:

```
#!/bin/bash

grep -E -v '^(root|halt|sync|shutdown)' /etc/passwd | awk -F: '($7 != "'"$(which nologin)"'" && $7 != "/bin/false") { print $1 " " $6 }' | while read -r user dir; do

        if [ ! -d "$dir" ]; then


               echo "The home directory \"$dir\" of user \"$user\" does not exist."

        else


               if [ ! -h "$dir/.netrc" ] && [ -f "$dir/.netrc" ]; then



                       echo ".netrc file \"$dir/.netrc\" exists"


               fi

        fi
done
```

#### Remediation

Making global modifications to users' files without alerting the user community can result in unexpected outages and unhappy users. Therefore, it is recommended that a monitoring policy be established to report user `.netrc` files and determine the action to be taken in accordance with site policy.

**Notes:**

On some distributions the `/sbin/nologin` should be replaced with `/usr/sbin/nologin`.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  |  |  |

<a id="rec-6-2-13"></a>

### 6.2.13 Ensure users' .netrc Files are not group or world accessible (Scored)

*PDF pages 499-501*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

While the system administrator can establish secure permissions for users' `.netrc` files, the users can easily override these.

#### Rationale

`.netrc`files may contain unencrypted passwords that may be used to attack other systems.

#### Audit

Run the following script and verify no results are returned:

```
#!/bin/bash

grep -E -v '^(root|halt|sync|shutdown)' /etc/passwd | awk -F: '($7 != "'"$(which nologin)"'" && $7 != "/bin/false") { print $1 " " $6 }' | while read -r user dir; do

        if [ ! -d "$dir" ]; then


               echo "The home directory \"$dir\" of user \"$user\" does not exist."

        else


               for file in $dir/.netrc; do



                       if [ ! -h "$file" ] && [ -f "$file" ]; then




                               fileperm="$(ls -ld "$file" | cut -f1 -d" ")"




                               if [ "$(echo "$fileperm" | cut -c5)"  != "-" ]; then





                                      echo "Group Read set on \"$file\""




                               fi




                               if [ "$(echo "$fileperm" | cut -c6)"  != "-" ]; then





                                      echo "Group Write set on \"$file\""




                               fi




                               if [ "$(echo "$fileperm" | cut -c7)"  != "-" ]; then





                                      echo "Group Execute set on \"$file\""




                               fi




                               if [ "$(echo "$fileperm" | cut -c8)"  != "-" ]; then





                                      echo "Other Read set on \"$file\""




                               fi




                               if [ "$(echo "$fileperm" | cut -c9)"  != "-" ]; then





                                      echo "Other Write set on \"$file\""




                               fi




                               if [ "$(echo "$fileperm" | cut -c10)"  != "-" ]; then





                                      echo "Other Execute set on \"$file\""




                               fi



                       fi


               done

        fi
done
```

#### Remediation

Making global modifications to users' files without alerting the user community can result in unexpected outages and unhappy users. Therefore, it is recommended that a monitoring policy be established to report user `.netrc` file permissions and determine the action to be taken in accordance with site policy.

**Notes:**

While the complete removal of .netrc files is recommended if any are required on the system secure permissions must be applied.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. |  |  |  |

<a id="rec-6-2-14"></a>

### 6.2.14 Ensure no users have .rhosts files (Scored)

*PDF pages 502-503*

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

grep -E -v '^(root|halt|sync|shutdown)' /etc/passwd | awk -F: '($7 != "'"$(which nologin)"'" && $7 != "/bin/false") { print $1 " " $6 }' | while read -r user dir; do

        if [ ! -d "$dir" ]; then


               echo "The home directory \"$dir\" of user \"$user\" does not exist."

        else


               for file in $dir/.rhosts; do



                       if [ ! -h "$file" ] && [ -f "$file" ]; then




                               echo ".rhosts file in \"$dir\""



                       fi


               done

        fi
done
```

#### Remediation

Making global modifications to users' files without alerting the user community can result in unexpected outages and unhappy users. Therefore, it is recommended that a monitoring policy be established to report user `.rhosts` files and determine the action to be taken in accordance with site policy.

**Notes:**

On some distributions the `/sbin/nologin` should be replaced with `/usr/sbin/nologin`.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  |  |  |

<a id="rec-6-2-15"></a>

### 6.2.15 Ensure all groups in /etc/passwd exist in /etc/group (Scored)

*PDF pages 504-505*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Over time, system administration errors and changes can lead to groups being defined in `/etc/passwd` but not in `/etc/group` .

#### Rationale

Groups defined in the `/etc/passwd` file but not in the `/etc/group` file pose a threat to system security since group permissions are not properly managed.

#### Audit

Run the following script and verify no results are returned:

```
#!/bin/bash

awk -F: '{print $4}' /etc/passwd | while read -r gid; do

        if ! grep -E -q "^.*?:[^:]*:$gid:" /etc/group; then


               echo "The group ID \"$gid\" does not exist in /etc/group"

        fi
done
```

#### Remediation

Analyze the output of the Audit step above and perform the appropriate action to correct any discrepancies found.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16.6 Maintain an Inventory of Accounts<br>Maintain an inventory of all accounts organized by authentication system. |  |  |  |
| v7 | 16.7 Establish Process for Revoking Access<br>Establish and follow an automated process for revoking system access by disabling accounts immediately upon termination or change of responsibilities of an employee or contractor . Disabling these accounts, instead of deleting accounts, allows preservation of audit trails. |  |  |  |
| v7 | 16.8 Disable Any Unassociated Accounts<br>Disable any account that cannot be associated with a business process or business owner. |  |  |  |

<a id="rec-6-2-16"></a>

### 6.2.16 Ensure no duplicate UIDs exist (Scored)

*PDF pages 506-506*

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

awk -F: '{print $3}' /etc/passwd | sort -n | uniq -c | while read -r uid; do

        [ -z "$uid" ] && break

        set - $uid

        if [ $1 -gt 1 ]; then


               users=$(awk -F: '($3 == n) { print $1 }' n="$2" /etc/passwd | xargs)


               echo "Duplicate UID \"$2\": \"$users\""

        fi
done
```

#### Remediation

Based on the results of the audit script, establish unique UIDs and review all files owned by the shared UIDs to determine which UID they are supposed to belong to.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16 Account Monitoring and Control<br>Account Monitoring and Control |  |  |  |

<a id="rec-6-2-17"></a>

### 6.2.17 Ensure no duplicate GIDs exist (Scored)

*PDF pages 507-507*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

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

**Notes:**

You can also use the `grpck` command to check for other inconsistencies in the `/etc/group` file.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16 Account Monitoring and Control<br>Account Monitoring and Control |  |  |  |

<a id="rec-6-2-18"></a>

### 6.2.18 Ensure no duplicate user names exist (Scored)

*PDF pages 508-508*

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

cut -d: -f1 /etc/passwd | sort | uniq -d | while read -r usr; do


               echo "Duplicate login name \"$usr\" in /etc/passwd"
done
```

#### Remediation

Based on the results of the audit script, establish unique user names for the users. File ownerships will automatically reflect the change as long as the users have unique UIDs.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16 Account Monitoring and Control<br>Account Monitoring and Control |  |  |  |

<a id="rec-6-2-19"></a>

### 6.2.19 Ensure no duplicate group names exist (Scored)

*PDF pages 509-509*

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

cut -d: -f1 /etc/group | sort | uniq -d | while read -r grp; do


               echo "Duplicate group name \"$grp\" exists in /etc/group"
done
```

#### Remediation

Based on the results of the audit script, establish unique names for the user groups. File group ownerships will automatically reflect the change as long as the groups have unique GIDs.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16 Account Monitoring and Control<br>Account Monitoring and Control |  |  |  |

<a id="rec-6-2-20"></a>

### 6.2.20 Ensure shadow group is empty (Scored)

*PDF pages 510-510*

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
# grep ^shadow:[^:]*:[^:]*:[^:]+ /etc/group
```

```
# awk -F: '($4 == "<shadow-gid>") { print }' /etc/passwd
```

#### Remediation

Remove all users from the shadow group, and change the primary group of any users with shadow as their primary group.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. |  |  |  |
