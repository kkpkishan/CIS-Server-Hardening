# CIS SUSE Linux Enterprise Server 12 v1.0.0

[Back to index](../README.md)

## 12 Verify System File Permissions

<a id="rec-12-1"></a>

### 12.1 Verify System File Permissions (Not Scored)

*PDF pages 148-149*

#### Profile Applicability

  Level 2

#### Description

The RPM package manager has a number of useful options. One of these, the `-V` (or `-``verify`) option, can be used to verify that system packages are correctly installed. The `-V` option can be used to verify a particular package or to verify all system packages (`-Va`). If no output is returned, the package is installed correctly. The following table describes the meaning of output from the verify option:

```
Code Meaning
S File size differs.
M File mode differs (includes permissions and file type).
5 The MD5 checksum differs.
D The major and minor version numbers differ on a device file.
L A mismatch occurs in a link.
U The file ownership differs.
G The file group owner differs.
T The file time (mtime) differs.
```

The `rpm -qf` command can be used to determine which package a particular file belongs to. For example the following command determines which package the `/etc/passwd` file belongs to:

```
# rpm -qf /etc/passwd
setup-2.5.58-7.el5
```

To verify the settings for the package that controls the `/etc/passwd` file, run the following:

```
# rpm -V setup-2.5.58-7.el5
.M...... c /etc/passwd
S.5....T c /etc/printcap
```

Note that you can feed the output of the `rpm -qf` command to the `rpm -V` command:

```
# rpm -V `rpm -qf /etc/passwd`
.M...... c /etc/passwd
S.5....T c /etc/printcap
```

#### Rationale

It is important to confirm that packaged system files and directories are maintained with the permissions they were intended to have from the OS vendor.

**Note:** Since packages and important files may change with new updates and releases, it is recommended to verify everything, not just a finite list of files. This can be a time consuming task and is therefore not a scorable benchmark item, but is provided for those interested in additional security measures.

#### Audit

Run the following command to review all installed packages. Note that this may be very time consuming and may be best scheduled via the `cron` utility. It is recommended that the output of this command be redirected to a file that can be reviewed later.

```
# rpm -Va --nomtime --nosize --nomd5 --nolinkto > <filename>
```

#### Remediation

Correct any discrepancies found and rerun the command until output is clean or risk is mitigated or accepted.

#### References

1. http://docs.fedoraproject.org/en-US/Fedora_Draft_Documentation/0.1/html/RPM_Guide/index.html

<a id="rec-12-2"></a>

### 12.2 Verify Permissions on /etc/passwd (Scored)

*PDF pages 149-150*

> **Derived for automation** (not CIS text): /etc/passwd mode=644

#### Profile Applicability

  Level 1

#### Description

The `/etc/passwd` file contains user account information that is used by many system utilities and therefore must be readable for these utilities to operate.

#### Rationale

It is critical to ensure that the `/etc/passwd` file is protected from unauthorized write access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.

#### Audit

Run the following command to determine the permissions on the `/etc/passwd` file.

```
# /bin/ls -l /etc/passwd
-rw-r--r-- 1 root root 2055 Jan 30 16:30 /etc/passwd
```

#### Remediation

If the permissions of the `/etc/passwd` file are incorrect, run the following command to correct them:

```
# /bin/chmod 644 /etc/passwd
```

<a id="rec-12-3"></a>

### 12.3 Verify Permissions on /etc/shadow (Scored)

*PDF pages 150-150*

> **Derived for automation** (not CIS text): /etc/shadow mode=o-rwx,g-rw

#### Profile Applicability

  Level 1

#### Description

The `/etc/shadow` file is used to store the information about user accounts that is critical to the security of those accounts, such as the hashed password and other security information.

#### Rationale

If attackers can gain read access to the `/etc/shadow` file, they can easily run a password cracking program against the hashed password to break it. Other security information that is stored in the `/etc/shadow` file (such as expiration) could also be useful to subvert the user accounts.

#### Audit

Run the following command to determine the permissions on the `/etc/shadow` file.  Ensure world has no access, group has no write or execute access.

```
# /bin/ls -l /etc/shadow
-rw-r----- 1 root shadow 712 Jul 22 21:33 shadow
```

#### Remediation

If the permissions of the `/etc/shadow` file are incorrect, run the following commands to correct them:

```
# /bin/chmod o-rwx,g-rw /etc/shadow
```

<a id="rec-12-4"></a>

### 12.4 Verify Permissions on /etc/group (Scored)

*PDF pages 150-151*

> **Derived for automation** (not CIS text): /etc/group mode=644

#### Profile Applicability

  Level 1

#### Description

The `/etc/group` file contains a list of all the valid groups defined in the system. The command below allows read/write access for root and read access for everyone else.

#### Rationale

The `/etc/group` file needs to be protected from unauthorized changes by non-privileged users, but needs to be readable as this information is used with many non-privileged programs.

#### Audit

Run the following command to determine the permissions on the `/etc/group` file.

```
# /bin/ls -l /etc/group
-rw-r--r-- 1 root root 762 Sep 23 002 /etc/group
```

#### Remediation

If the permissions of the `/etc/group` file are incorrect, run the following command to correct them:

```
# /bin/chmod 644 /etc/group
```

<a id="rec-12-5"></a>

### 12.5 Verify User/Group Ownership on /etc/passwd (Scored)

*PDF pages 151-152*

> **Derived for automation** (not CIS text): /etc/passwd owner=root group=root

#### Profile Applicability

  Level 1

#### Description

The `/etc/passwd` file contains a list of all the valid userIDs defined in the system, but not the passwords. The command below sets the owner and group of the file to root.

#### Rationale

The `/etc/passwd` file needs to be protected from unauthorized changes by non-priliveged users, but needs to be readable as this information is used with many non-privileged programs.

#### Audit

Run the following command to determine the user and group ownership on the `/etc/passwd` file.

```
# /bin/ls -l /etc/passwd
-rw-r--r-- 1 root root 762 Sep 23 002 /etc/passwd
```

#### Remediation

If the user and group ownership of the `/etc/passwd` file are incorrect, run the following command to correct them:

```
# /bin/chown root:root /etc/passwd
```

<a id="rec-12-6"></a>

### 12.6 Verify User/Group Ownership on /etc/shadow (Scored)

*PDF pages 152-153*

> **Derived for automation** (not CIS text): /etc/shadow owner=root group=shadow

#### Profile Applicability

  Level 1

#### Description

The `/etc/shadow` file contains the one-way cipher text passwords for each user defined in the `/etc/passwd` file. The command below sets the user and group ownership of the file to root.

#### Rationale

If attackers can gain read access to the `/etc/shadow` file, they can easily run a password cracking program against the hashed password to break it. Other security information that is stored in the `/etc/shadow` file (such as expiration) could also be useful to subvert the user accounts.

#### Audit

Run the following command to determine the ownership of the `/etc/shadow` file.  Ensure it is owned by user root, and group root or shadow.

```
# /bin/ls -l /etc/shadow
-rw-r----- 1 root shadow 712 Jul 22 21:33 shadow
```

#### Remediation

If the ownership of the `/etc/shadow` file are incorrect, run the following command to correct them:

```
# /bin/chown root:shadow /etc/shadow
```

<a id="rec-12-7"></a>

### 12.7 Verify User/Group Ownership on /etc/group (Scored)

*PDF pages 153-153*

> **Derived for automation** (not CIS text): /etc/group owner=root group=root

#### Profile Applicability

  Level 1

#### Description

The `/etc/group` file contains a list of all the valid groups defined in the system. The command below allows read/write access for root and read access for everyone else.

#### Rationale

The `/etc/group` file needs to be protected from unauthorized changes by non-priliveged users, but needs to be readable as this information is used with many non-privileged programs.

#### Audit

Run the following command to determine the permissions on the `/etc/group` file.

```
# /bin/ls -l /etc/group
-rw-r--r-- 1 root root 762 Sep 23 002 /etc/group
```

#### Remediation

If the ownership of the `/etc/group` file are incorrect, run the following command to correct them:

```
# /bin/chown root:root /etc/group
```

<a id="rec-12-8"></a>

### 12.8 Find World Writable Files (Not Scored)

*PDF pages 153-154*

#### Profile Applicability

  Level 1

#### Description

Unix-based systems support variable settings to control access to files. World writable files are the least secure. See the `chmod(2)` man page for more information.

#### Rationale

Data in world-writable files can be modified and compromised by any user on the system. World writable files may also indicate an incorrectly written script or program that could potentially be the cause of a larger compromise to the system's integrity.

#### Audit

```
#!/bin/bash
df --local -P | awk {'if (NR!=1) print $6'} | xargs -I '{}' find '{}' -xdev -type f -perm -0002 -print
```

#### Remediation

Removing write access for the "other" category (`chmod o-w` <filename>) is advisable, but always consult relevant vendor documentation to avoid breaking any application dependencies on a given file.

<a id="rec-12-9"></a>

### 12.9 Find Un-owned Files and Directories (Scored)

*PDF pages 154-154*

#### Profile Applicability

  Level 1

#### Description

Sometimes when administrators delete users from the password file they neglect to remove all files owned by those users from the system.

#### Rationale

A new user who is assigned the deleted user's user ID or group ID may then end up "owning" these files, and thus have more access on the system than was intended.

#### Audit

```
#!/bin/bash
df --local -P | awk {'if (NR!=1) print $6'} | xargs -I '{}' find '{}' -xdev -nouser -ls
```

#### Remediation

Locate files that are owned by users or groups not listed in the system configuration files, and reset the ownership of these files to some active user on the system as appropriate.

<a id="rec-12-10"></a>

### 12.10 Find Un-grouped Files and Directories (Scored)

*PDF pages 154-155*

#### Profile Applicability

  Level 1

#### Description

Sometimes when administrators delete users from the password file they neglect to remove all files owned by those users from the system.

#### Rationale

A new user who is assigned the deleted user's user ID or group ID may then end up "owning" these files, and thus have more access on the system than was intended.

#### Audit

```
#!/bin/bash
df --local -P | awk {'if (NR!=1) print $6'} | xargs -I '{}' find '{}' -xdev -group -ls
```

#### Remediation

Locate files that are owned by users or groups not listed in the system configuration files, and reset the ownership of these files to some active user on the system as appropriate.

<a id="rec-12-11"></a>

### 12.11 Find SUID System Executables (Not Scored)

*PDF pages 155-156*

#### Profile Applicability

  Level 1

#### Description

The owner of a file can set the file's permissions to run with the owner's or group's permissions, even if the user running the program is not the owner or a member of the group. The most common reason for a SUID program is to enable users to perform functions (such as changing their password) that require root privileges.

#### Rationale

There are valid reasons for SUID programs, but it is important to identify and review such programs to ensure they are legitimate.

#### Audit

```
#!/bin/bash
df --local -P | awk {'if (NR!=1) print $6'} | xargs -I '{}' find '{}' -xdev -type f -perm -4000 -print
```

#### Remediation

Ensure that no rogue set-UID programs have been introduced into the system. Review the files returned by the action in the Audit section and confirm the the integrity of these binaries with the `rpm -V` command.  Details on the `rpm -V` command is described in more detail in 12.1 and in the RPM documentation.

<a id="rec-12-12"></a>

### 12.12 Find SGID System Executables (Not Scored)

*PDF pages 156-156*

#### Profile Applicability

  Level 1

#### Description

The owner of a file can set the file's permissions to run with the owner's or group's permissions, even if the user running the program is not the owner or a member of the group. The most common reason for a SGID program is to enable users to perform functions (such as changing their password) that require root privileges.

#### Rationale

There are valid reasons for SGID programs, but it is important to identify and review such programs to ensure they are legitimate. Review the files returned by the action in the audit section and check to see if system binaries have a different md5 checksum than what from the package. This is an indication that the binary may have been replaced.

#### Audit

```
#!/bin/bash
df --local -P | awk {'if (NR!=1) print $6'} | xargs -I '{}' find '{}' -xdev -type f -perm -2000 -print
```

#### Remediation

Ensure that no rogue set-GID programs have been introduced into the system. Review the files returned by the action in the Audit section and confirm the the integrity of these binaries with the `rpm -V` command.  Details on the `rpm -V` command is described in more detail in 12.1 and in the RPM documentation.
