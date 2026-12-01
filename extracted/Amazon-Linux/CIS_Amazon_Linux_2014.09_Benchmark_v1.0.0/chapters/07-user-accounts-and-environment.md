# CIS Amazon Linux 2014.09 Benchmark v1.0.0

[Back to index](../README.md)

## 7 User Accounts and Environment

This section provides guidance on setting up secure defaults for system and user accounts and their environment. Guidance for monitoring these settings and others that may change over time is provided in Section 10 System Maintenance.

## 7.1 Set Shadow Password Suite Parameters (/etc/login.defs)

While a majority of the password control parameters have been moved to PAM, some parameters are still available through the shadow password suite. Any changes made to `/etc/login.defs` will only be applied if the `usermod` command is used. If userIDs are added a different way, use the `chage` command to effect changes to individual userIDs.

<a id="rec-7-1-1"></a>

### 7.1.1 Set Password Expiration Days (Scored)

*PDF pages 135-136*

#### Profile Applicability

  Level 1

#### Description

The `PASS_MAX_DAYS` parameter in `/etc/login.defs` allows an administrator to force passwords to expire once they reach a defined age. It is recommended that the `PASS_MAX_DAYS` parameter be set to less than or equal to 90 days.

#### Rationale

The window of opportunity for an attacker to leverage compromised credentials or successfully compromise credentials via an online brute force attack is limited by the age of the password. Therefore, reducing the maximum age of a password also reduces an attacker's window of opportunity.

#### Audit

```
# grep PASS_MAX_DAYS /etc/login.defs
PASS_MAX_DAYS 90
# chage --list <user>
Maximum number of days between password change:    90
```

#### Remediation

Set the `PASS_MAX_DAYS` parameter to `90` in `/etc/login.defs`:

```
PASS_MAX_DAYS 90
```

Modify active user parameters to match:

```
# chage --maxdays 90 <user>
```

<a id="rec-7-1-2"></a>

### 7.1.2 Set Password Change Minimum Number of Days (Scored)

*PDF pages 136-137*

#### Profile Applicability

  Level 1

#### Description

The `PASS_MIN_DAYS` parameter in `/etc/login.defs` allows an administrator to prevent users from changing their password until a minimum number of days have passed since the last time the user changed their password. It is recommended that `PASS_MIN_DAYS` parameter be set to 7 or more days.

#### Rationale

By restricting the frequency of password changes, an administrator can prevent users from repeatedly changing their password in an attempt to circumvent password reuse controls.

#### Audit

```
# grep PASS_MIN_DAYS /etc/login.defs
PASS_MAX_DAYS 7
# chage --list <user>
Minimum number of days between password change:    7
```

#### Remediation

Set the `PASS_MIN_DAYS` parameter to 7 in `/etc/login.defs`:

```
PASS_MIN_DAYS 7
```

Modify active user parameters to match:

```
# chage --mindays 7 <user>
```

<a id="rec-7-1-3"></a>

### 7.1.3 Set Password Expiring Warning Days (Scored)

*PDF pages 137-137*

#### Profile Applicability

  Level 1

#### Description

The `PASS_WARN_AGE` parameter in `/etc/login.defs` allows an administrator to notify users that their password will expire in a defined number of days. It is recommended that the `PASS_WARN_AGE` parameter be set to 7 or more days.

#### Rationale

Providing an advance warning that a password will be expiring gives users time to think of a secure password. Users caught unaware may choose a simple password or write it down where it may be discovered.

#### Audit

```
# grep PASS_WARN_AGE /etc/login.defs
PASS_WARN_AGE 7
# chage --list <user>
Number of days of warning before password expires:    7
```

#### Remediation

Set the PASS_WARN_AGE parameter to `7` in /etc/login.defs:

```
PASS_WARN_AGE 7
```

Modify active user parameters to match:

# chage --warndays 7 <user>

<a id="rec-7-2"></a>

### 7.2 Disable System Accounts (Scored)

*PDF pages 137-138*

#### Profile Applicability

  Level 1

#### Description

There are a number of accounts provided with the Amazon Linux that are used to manage applications and are not intended to provide an interactive shell.

#### Rationale

It is important to make sure that accounts that are not being used by regular users are locked to prevent them from being used to provide an interactive shell. By default, Amazon sets the password field for these accounts to an invalid string, but it is also recommended that the shell field in the password file be set to `/sbin/nologin`. This prevents the account from potentially being used to run any commands.

#### Audit

Run the following script to determine if any system accounts can be accessed:

```
egrep -v "^\+" /etc/passwd | awk -F: '($1!="root" && $1!="sync" && $1!="shutdown" && $1!="halt" && $3<500 && $7!="/sbin/nologin") {print}'
```

There should be no results returned.

#### Remediation

Accounts that have been locked are prohibited from running commands on the system.  Such accounts are not able to login to the system nor are they able to use scheduled execution facilities such as cron.  To make sure system accounts cannot be accessed, using the following script:

```
#!/bin/bash
for user in `awk -F: '($3 < 500) {print $1 }' /etc/passwd`; do
   if [ $user != "root" ]
   then
      /usr/sbin/usermod -L $user
      if [ $user != "sync" ] && [ $user != "shutdown" ] && [ $user != "halt" ]
      then
         /usr/sbin/usermod -s /sbin/nologin $user
      fi
   fi
done
```

<a id="rec-7-3"></a>

### 7.3 Set Default Group for root Account (Scored)

*PDF pages 138-139*

#### Profile Applicability

  Level 1

#### Description

The usermod command can be used to specify which group the root user belongs to. This affects permissions of files that are created by the root user.

#### Rationale

Using GID 0 for the root account helps prevent root-owned files from accidentally becoming accessible to non-privileged users.

#### Audit

```
# grep "^root:" /etc/passwd | cut -f4 -d:
0
```

#### Remediation

```
# usermod -g 0 root
```

<a id="rec-7-4"></a>

### 7.4 Set Default umask for Users (Scored)

*PDF pages 139-140*

#### Profile Applicability

  Level 1

#### Description

The default `umask` determines the permissions of files created by users. The user creating the file has the discretion of making their files and directories readable by others via the chmod command. Users who wish to allow their files and directories to be readable by others by default may choose a different default umask by inserting the `umask` command into the standard shell configuration files (`.profile`, `.cshrc`, etc.) in their home directories.

#### Rationale

Setting a very secure default value for `umask` ensures that users make a conscious choice about their file permissions. A default `umask` setting of `077` causes files and directories created by users to not be readable by any other user on the system. A `umask` of `027` would make files and directories readable by users in the same Unix group, while a `umask` of `022` would make files readable by every user on the system.

**Note:** The directives in this section apply to bash and shell. If other shells are supported on the system, it is recommended that their configuration files also are checked.

#### Audit

```
# grep "^umask 077" /etc/bashrc
umask 077
# grep "^umask 077" /etc/profile.d/*
umask 077
```

#### Remediation

Edit the /etc/bashrc and `/etc/profile.d/cis.sh` files (and the appropriate files for any other shell supported on your system) and add the following the UMASK parameter as shown:

```
umask 77
```

<a id="rec-7-5"></a>

### 7.5 Lock Inactive User Accounts (Scored)

*PDF pages 140-140*

#### Profile Applicability

  Level 1

#### Description

User accounts that have been inactive for over a given period of time can be automatically disabled. It is recommended that accounts that are inactive for 35 or more days be disabled.

#### Rationale

Inactive accounts pose a threat to system security since the users are not logging in to notice failed login attempts or other anomalies.

#### Audit

```
# useradd -D | grep INACTIVE
```

#### Remediation

```
# useradd -D -f 35
```
