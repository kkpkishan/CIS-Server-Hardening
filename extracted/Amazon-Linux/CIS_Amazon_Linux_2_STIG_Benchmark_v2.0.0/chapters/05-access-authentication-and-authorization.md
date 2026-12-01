# CIS Amazon Linux 2 STIG Benchmark v2.0.0

[Back to index](../README.md)

## 5 Access, Authentication and Authorization

 Access - Access control for an operating system determines how the operating system implements accesses to system resources by satisfying the security objectives of integrity, availability, and secrecy  Authentication - Authentication is the process of recognizing a user's identity  Authorization - Authorization is a security mechanism to determine access levels or user/client privileges related to system resources including files, services, computer programs, data and application features

## 5.1 Configure time-based job schedulers

`cron` is a time-based job scheduler used to schedule jobs, commands or shell scripts, to run periodically at fixed times, dates, or intervals.

`at` provides the ability to execute a command or shell script at a specified date and hour, or after a given interval of time.

Other methods exist for scheduling jobs, such as `systemd timers`. If another method is used, it should be secured in accordance with local site policy

Note: `systemd timers` are systemd unit files whose name ends in `.timer` that control `.service` files or events. Timers can be used as an alternative to `cron` and `at`. Timers have built-in support for calendar time events, monotonic time events, and can be run asynchronously

If `cron` and `at` are not installed, this section can be skipped.

<a id="rec-5-1-1"></a>

### 5.1.1 Ensure cron daemon is enabled and running (Automated)

*PDF pages 669-670*

> **Derived for automation** (not CIS text): packages remove: cronie; systemctl is-enabled: crond; systemctl status: crond; systemctl enable --now: crond

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `cron` daemon is used to execute batch jobs on the system.

#### Rationale

While there may not be user jobs that need to be run on the system, the system does have maintenance jobs that may include security monitoring that have to run. If another method for scheduling tasks is not being used, `cron` is used to execute them, and needs to be enabled and running.

#### Audit

If `cron` is installed: Run the following commands to verify `cron` is enabled and running:

```
# systemctl is-enabled crond

enabled
# systemctl status crond | grep 'Active: active (running) '

Active: active (running) since <Day Date Time>
```

#### Remediation

Run the following command to enable and start `cron`:

```
# systemctl --now enable crond
```

OR Run the following command to remove `cron`:

```
# yum remove cronie
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-5-1-2"></a>

### 5.1.2 Ensure permissions on /etc/crontab are configured (Automated)

*PDF pages 671-672*

> **Derived for automation** (not CIS text): packages remove: cronie; /etc/crontab owner=root group=root; /etc/crontab mode=u-x,og-rwx

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `/etc/crontab` file is used by `cron` to control its own jobs. The commands in this item make sure that root is the user and group owner of the file and that only the owner can access the file.

#### Rationale

This file contains information on what system jobs are run by cron. Write access to these files could provide unprivileged users with the ability to elevate their privileges. Read access to these files could provide users with the ability to gain insight on system jobs that run on the system and could provide them a way to gain unauthorized privileged access.

#### Audit

If `cron` is installed: Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` does not grant permissions to `group` or `other`:

```
# stat /etc/crontab

Access: (0600/-rw-------)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following commands to set ownership and permissions on `/etc/crontab`:

```
# chown root:root /etc/crontab

# chmod u-x,og-rwx /etc/crontab
```

OR Run the following command to remove `cron`:

```
# yum remove cronie
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-5-1-3"></a>

### 5.1.3 Ensure permissions on /etc/cron.hourly are configured (Automated)

*PDF pages 673-674*

> **Derived for automation** (not CIS text): packages remove: cronie; /etc/cron.hourly/ owner=root group=root; /etc/cron.hourly/ mode=og-rwx

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

This directory contains system `cron` jobs that need to run on an hourly basis. The files in this directory cannot be manipulated by the `crontab` command, but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory.

#### Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.

#### Audit

If `cron` is installed: Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` does not grant permissions to `group` or `other` :

```
# stat /etc/cron.hourly/

Access: (0700/drwx------)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following commands to set ownership and permissions on the `/etc/cron.hourly/` directory:

```
# chown root:root /etc/cron.hourly/

# chmod og-rwx /etc/cron.hourly/
```

OR Run the following command to remove `cron`

```
# yum remove cronie
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-5-1-4"></a>

### 5.1.4 Ensure permissions on /etc/cron.daily are configured (Automated)

*PDF pages 675-676*

> **Derived for automation** (not CIS text): packages remove: cronie; /etc/cron.daily owner=root group=root; /etc/cron.daily mode=og-rwx

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `/etc/cron.daily` directory contains system cron jobs that need to run on a daily basis. The files in this directory cannot be manipulated by the `crontab` command, but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory.

#### Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.

#### Audit

If `cron` is installed: Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` does not grant permissions to `group` or `other` :

```
# stat /etc/cron.daily/

Access: (0700/drwx------)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following commands to set ownership and permissions on `/etc/cron.daily` directory:

```
# chown root:root /etc/cron.daily

# chmod og-rwx /etc/cron.daily
```

OR Run the following command to remove `cron`:

```
# yum remove cronie
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-5-1-5"></a>

### 5.1.5 Ensure permissions on /etc/cron.weekly are configured (Automated)

*PDF pages 677-678*

> **Derived for automation** (not CIS text): packages remove: cronie; /etc/cron.weekly/ owner=root group=root; /etc/cron.weekly/ mode=og-rwx

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `/etc/cron.weekly` directory contains system cron jobs that need to run on a weekly basis. The files in this directory cannot be manipulated by the `crontab` command, but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory.

#### Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.

#### Audit

If `cron` is installed Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` does not grant permissions to `group` or `other` :

```
# stat /etc/cron.weekly

Access: (0700/drwx------)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following commands to set ownership and permissions on `/etc/cron.weekly/` directory:

```
# chown root:root /etc/cron.weekly/

# chmod og-rwx /etc/cron.weekly/
```

OR Run the following command to remove `cron`:

```
# yum remove cronie
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-5-1-6"></a>

### 5.1.6 Ensure permissions on /etc/cron.monthly are configured (Automated)

*PDF pages 679-680*

> **Derived for automation** (not CIS text): packages remove: cronie; /etc/cron.monthly owner=root group=root; /etc/cron.monthly mode=og-rwx

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `/etc/cron.monthly` directory contains system cron jobs that need to run on a monthly basis. The files in this directory cannot be manipulated by the `crontab` command, but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory.

#### Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.

#### Audit

If `cron` is installed: Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` does not grant permissions to `group` or `other`:

```
# stat /etc/cron.monthly/

Access: (0700/drwx------)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following commands to set ownership and permissions on `/etc/cron.monthly` directory:

```
# chown root:root /etc/cron.monthly

# chmod og-rwx /etc/cron.monthly
```

OR Run the following command to remove `cron`:

```
# yum remove cronie
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-5-1-7"></a>

### 5.1.7 Ensure permissions on /etc/cron.d are configured (Automated)

*PDF pages 681-682*

> **Derived for automation** (not CIS text): packages remove: cronie; /etc/cron.d owner=root group=root; /etc/cron.d mode=og-rwx

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `/etc/cron.d/` directory contains system `cron` jobs that need to run in a similar manner to the hourly, daily weekly and monthly jobs from `/etc/crontab` , but require more granular control as to when they run. The files in this directory cannot be manipulated by the `crontab` command, but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory.

#### Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.

#### Audit

If `cron` is installed: Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` does not grant permissions to `group` or `other` :

```
# stat /etc/cron.d

Access: (0700/drwx------)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following commands to set ownership and permissions on `/etc/cron.d` directory:

```
# chown root:root /etc/cron.d

# chmod og-rwx /etc/cron.d
```

OR Run the following command to remove `cron`:

```
# yum remove cronie
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-5-1-8"></a>

### 5.1.8 Ensure cron is restricted to authorized users (Automated)

*PDF pages 683-685*

> **Derived for automation** (not CIS text): packages remove: cronie; /etc/cron.allow owner=root group=root; /etc/cron.allow mode=u-x,og-rwx; STIG RHEL-07-021110

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

#### Description

If `cron` is installed in the system, configure `/etc/cron.allow` to allow specific users to use these services. If `/etc/cron.allow` does not exist, then `/etc/cron.deny` is checked. Any user not specifically defined in those files is allowed to use cron. By removing the file, only users in `/etc/cron.allow` are allowed to use cron.

Note: Even though a given user is not listed in `cron.allow`, cron jobs can still be run as that user. The `cron.allow` file only controls administrative access to the crontab command for scheduling and modifying cron jobs.

#### Rationale

On many systems, only the system administrator is authorized to schedule `cron` jobs. Using the `cron.allow` file to control who can run `cron` jobs enforces this policy. It is easier to manage an allow list than a deny list. In a deny list, you could potentially add a user ID to the system and forget to add it to the deny files.

#### Audit

If `cron` is installed: Run the following command and verify `/etc/cron.deny` does not exist:

```
# stat /etc/cron.deny

stat: cannot stat `/etc/cron.deny': No such file or directory
```

Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` does not grant permissions to `group` or `other` for `/etc/cron.allow`:

```
# stat /etc/cron.allow

Access: (0600/-rw-------)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following command to remove `/etc/cron.deny`:

```
# rm /etc/cron.deny
```

Run the following command to create `/etc/cron.allow`

```
# touch /etc/cron.allow
```

Run the following commands to set the owner and permissions on `/etc/cron.allow`:

```
# chown root:root /etc/cron.allow

# chmod u-x,og-rwx /etc/cron.allow
```

OR Run the following command to remove `cron`

```
# yum remove cronie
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
| v7 | 16 Account Monitoring and Control<br>Account Monitoring and Control |  |  |  |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204490
Rule ID: SV-204490r603261_rule
STIG ID: RHEL-07-021110
Severity: CAT II

Vul ID: V-204491
Rule ID: SV-204491r603261_rule
STIG ID: RHEL-07-021120
Severity: CAT II
```

<a id="rec-5-1-9"></a>

### 5.1.9 Ensure at is restricted to authorized users (Automated)

*PDF pages 686-687*

> **Derived for automation** (not CIS text): packages remove: at; /etc/at.allow owner=root group=root; /etc/at.allow mode=u-x,og-rwx

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

If `at` is installed in the system, configure `/etc/at.allow` to allow specific users to use these services. If `/etc/at.allow` does not exist, then `/etc/at.deny` is checked. Any user not specifically defined in those files is allowed to use at. By removing the file, only users in `/etc/at.allow` are allowed to use at.

Note: Even though a given user is not listed in `at.allow`, at jobs can still be run as that user. The `at.allow` file only controls administrative access to the at command for scheduling and modifying at jobs.

#### Rationale

On many systems, only the system administrator is authorized to schedule `at` jobs. Using the `at.allow` file to control who can run `at` jobs enforces this policy. It is easier to manage an allow list than a deny list. In a deny list, you could potentially add a user ID to the system and forget to add it to the deny files.

#### Audit

If `at` is installed: Run the following command and verify `/etc/at.deny` does not exist:

```
# stat /etc/at.deny

stat: cannot stat `/etc/at.deny': No such file or directory
```

Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` does not grant permissions to `group` or `other` for `/etc/at.allow`:

```
# stat /etc/at.allow

Access: (0600/-rw-------)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following command to remove `/etc/at.deny`:

```
# rm /etc/at.deny
```

Run the following command to create `/etc/at.allow`

```
# touch /etc/at.allow
```

Run the following commands to set the owner and permissions on `/etc/at.allow`:

```
# chown root:root /etc/at.allow

# chmod u-x,og-rwx /etc/at.allow
```

OR Run the following command to remove `at`:

```
# yum remove at
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 16 Account Monitoring and Control<br>Account Monitoring and Control |  |  |  |

## 5.2 Configure sudo

sudo allows a permitted user to execute a command as the superuser or another user, as specified by the security policy. The invoking user's real (not effective) user ID is used to determine the user name with which to query the security policy.

sudo supports a plugin architecture for security policies and input/output logging. Third parties can develop and distribute their own policy and I/O logging plugins to work seamlessly with the sudo front end. The default security policy is sudoers, which is configured via the file /etc/sudoers.

<a id="rec-5-2-1"></a>

### 5.2.1 Ensure sudo is installed (Automated)

*PDF pages 689-690*

> **Derived for automation** (not CIS text): packages query: sudo; packages install: sudo

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

sudo allows a permitted user to execute a command as the superuser or another user, as specified by the security policy. The invoking user's real (not effective) user ID is used to determine the user name with which to query the security policy.

#### Rationale

sudo supports a plugin architecture for security policies and input/output logging. Third parties can develop and distribute their own policy and I/O logging plugins to work seamlessly with the sudo front end. The default security policy is sudoers, which is configured via the file /etc/sudoers.

The security policy determines what privileges, if any, a user has to run sudo. The policy may require that users authenticate themselves with a password or another authentication mechanism. If authentication is required, sudo will exit if the user's password is not entered within a configurable time limit. This limit is policy-specific.

#### Audit

Verify that sudo in installed. Run the following command:

```
# rpm -q sudo

sudo-<VERSION>
```

#### Remediation

Run the following command to install sudo.

```
# yum install sudo
```

#### References

1. SUDO(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 4 Controlled Use of Administrative Privileges<br>Controlled Use of Administrative Privileges |  |  |  |

<a id="rec-5-2-2"></a>

### 5.2.2 Ensure sudo commands use pty (Automated)

*PDF pages 691-692*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

sudo can be configured to run only from a pseudo-pty

Note: `visudo` edits the sudoers file in a safe fashion, analogous to vipw(8). visudo locks the sudoers file against multiple simultaneous edits, provides basic sanity checks, and checks for parse errors. If the sudoers file is currently being edited you will receive a message to try again later. The `-f` option allows you to tell `visudo` which file to edit.

#### Rationale

Attackers can run a malicious program using sudo, which would again fork a background process that remains even when the main program has finished executing.

This can be mitigated by configuring sudo to run other commands only from a pseudo-pty, whether I/O logging is turned on or not.

#### Audit

Verify that sudo can only run other commands from a pseudo-pty Run the following command:

```
# grep -Ei '^\s*Defaults\s+([^#]\S+,\s*)?use_pty\b' /etc/sudoers /etc/sudoers.d/*

Defaults use_pty
```

#### Remediation

Edit the file `/etc/sudoers` or a file in `/etc/sudoers.d/` with `visudo` or `visudo -f <PATH` `TO FILE>` and add the following line:

```
Defaults use_pty
```

#### References

1. SUDO(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 4 Controlled Use of Administrative Privileges<br>Controlled Use of Administrative Privileges |  |  |  |

<a id="rec-5-2-3"></a>

### 5.2.3 Ensure sudo log file exists (Automated)

*PDF pages 693-694*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

sudo can use a custom log file

Note: `visudo` edits the sudoers file in a safe fashion, analogous to vipw(8). visudo locks the sudoers file against multiple simultaneous edits, provides basic sanity checks, and checks for parse errors. If the sudoers file is currently being edited you will receive a message to try again later. The `-f` option allows you to tell `visudo` which file to edit.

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

edit the file `/etc/sudoers` or a file in `/etc/sudoers.d/` with `visudo` or `visudo -f <PATH` `TO FILE>` and add the following line:

```
Defaults  logfile="<PATH TO CUSTOM LOG FILE>"
```

Example:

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

<a id="rec-5-2-4"></a>

### 5.2.4 Ensure users must provide password for escalation (Automated)

*PDF pages 695-697*

> **Derived for automation** (not CIS text): STIG RHEL-07-010340

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that users must provide a password for privilege escalation.

#### Rationale

Without re-authentication, users may access resources or perform tasks for which they do not have authorization.

When operating systems provide the capability to escalate a functional capability, it is critical the user re-authenticate.

#### Audit

***If passwords are not being used for authentication, this is Not Applicable. Verify the operating system requires users to supply a password for privilege escalation. Check the configuration of the `/etc/sudoers` and `/etc/sudoers.d/*` files with the following command:

```
# grep -i nopasswd /etc/sudoers /etc/sudoers.d/*
```

If any uncommented line is found with a `NOPASSWD` tag, refer to the remediation procedure below.

#### Remediation

Configure the operating system to require users to supply a password for privilege escalation. Check the configuration of the `/etc/sudoers` file with the following command:

```
# vim /etc/sudoers
```

Remove any occurrences of `NOPASSWD` tags in the file. Check the configuration of the `/etc/sudoers.d/*` files with the following command to get the list:

```
# grep -i nopasswd /etc/sudoers.d/*
```

Edit the list of files using this command:

```
# vim /etc/sudoers.d/path_of_file
```

Remove any occurrences of `NOPASSWD` tags in the file.

#### References

1. CCI-002038: The organization requires users to reauthenticate when organization-defined circumstances or situations requiring reauthentication.

2. NIST SP 800-53 Revision 4 :: IA-11

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts<br>Restrict administrator privileges to dedicated administrator accounts on enterprise assets. Conduct general computing activities, such as internet browsing, email, and productivity suite use, from the user’s primary, non-privileged account. | ● | ● | ● |
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204429
Rule ID: SV-204429r603261_rule
STIG ID: RHEL-07-010340
Severity: CAT I
```

<a id="rec-5-2-5"></a>

### 5.2.5 Ensure users must re-authenticate for privilege escalation (Automated)

*PDF pages 698-700*

> **Derived for automation** (not CIS text): STIG RHEL-07-010350

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that users must re-authenticate for privilege escalation.

#### Rationale

Without re-authentication, users may access resources or perform tasks for which they do not have authorization.

When operating systems provide the capability to escalate a functional capability, it is critical the user re-authenticate.

#### Audit

Verify the operating system requires users to reauthenticate for privilege escalation. Check the configuration of the `/etc/sudoers` and `/etc/sudoers.d/*` files with the following command:

```
# grep -i authenticate /etc/sudoers /etc/sudoers.d/*
```

If any uncommented line is found with a `!authenticate` tag, refer to the remediation procedure below.

#### Remediation

Configure the operating system to require users to reauthenticate for privilege escalation. Check the configuration of the `/etc/sudoers` file with the following command:

```
# vim /etc/sudoers
```

Remove any occurrences of `!authenticate` tags in the file. Check the configuration of the `/etc/sudoers.d/*` files with the following command:

```
# grep -i authenticate /etc/sudoers /etc/sudoers.d/*
```

Edit the list of files using this command:

```
# vim /etc/sudoers.d/{path_of_file}
```

Remove any occurrences of `!authenticate` tags in the file(s).

#### References

1. CI-002038: The organization requires users to reauthenticate when organization-defined circumstances or situations requiring reauthentication

2. NIST SP 800-53 Revision 4 :: IA-11

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts<br>Restrict administrator privileges to dedicated administrator accounts on enterprise assets. Conduct general computing activities, such as internet browsing, email, and productivity suite use, from the user’s primary, non-privileged account. | ● | ● | ● |
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204430
Rule ID: SV-204430r603261_rule
STIG ID: RHEL-07-010350
Severity: CAT II
```

<a id="rec-5-2-6"></a>

### 5.2.6 Ensure the sudoers file restricts sudo access to authorized personnel (Automated)

*PDF pages 701-702*

> **Derived for automation** (not CIS text): STIG RHEL-07-010341

#### Profile Applicability

  STIG

#### Description

The Linux operating system must restrict privilege elevation to authorized personnel.

#### Rationale

The sudo command allows a user to execute programs with elevated (administrator) privileges. It prompts the user for their password and confirms your request to execute a command by checking a file, called sudoers. If the "sudoers" file is not configured correctly, any user defined on the system can initiate privileged actions on the target system.

#### Audit

Verify the "sudoers" file restricts sudo access to authorized personnel.

```
# grep -iw 'ALL' /etc/sudoers /etc/sudoers.d/*
```

If the either of the following entries are returned, this is a finding:

```
ALL ALL=(ALL) ALL
ALL ALL=(ALL:ALL) ALL
```

#### Remediation

Remove the following entries from the sudoers file:

```
ALL ALL=(ALL) ALL
ALL ALL=(ALL:ALL) ALL
```

#### References

1. CCI-000366: The organization implements the security configuration settings

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts<br>Restrict administrator privileges to dedicated administrator accounts on enterprise assets. Conduct general computing activities, such as internet browsing, email, and productivity suite use, from the user’s primary, non-privileged account. | ● | ● | ● |
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-237633
Rule ID: SV-237633r646850_rule
STIG ID: RHEL-07-010341
Severity: CAT II
```

<a id="rec-5-2-7"></a>

### 5.2.7 Ensure sudo authentication timeout is configured (Automated)

*PDF pages 703-704*

> **Derived for automation** (not CIS text): STIG RHEL-07-010343

#### Profile Applicability

  STIG

#### Description

The Linux operating system must require re-authentication when using the "sudo" command.

#### Rationale

Without re-authentication, users may access resources or perform tasks for which they do not have authorization.

When operating systems provide the capability to escalate a functional capability, it is critical the organization requires the user to re-authenticate when using the "sudo" command.

If the value is set to an integer less than 0, the user's time stamp will not expire and the user will not have to re-authenticate for privileged actions until the user's session is terminated.

#### Audit

Verify the operating system requires re-authentication when using the "sudo" command to elevate privileges.

```
# grep -i 'timestamp_timeout' /etc/sudoers /etc/sudoers.d/*

/etc/sudoers:Defaults timestamp_timout=0
```

If "timestamp_timeout" is set to a negative number, is commented out, or no results are returned, this is a finding.

#### Remediation

Configure the "sudo" command to require re-authentication. Edit the /etc/sudoers file:

```
# visudo
```

Add or modify the following line:

```
Defaults timestamp_timeout=[value]
```

**Note:** The "[value]" must be a number that is greater than or equal to "0".

#### References

1. https://www.sudo.ws/man/1.9.0/sudoers.man.html

2. CCI-002038: The organization requires users to reauthenticate when organization-defined circumstances or situations requiring reauthentication

3. NIST SP 800-53 Revision 4 :: IA-11

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts<br>Restrict administrator privileges to dedicated administrator accounts on enterprise assets. Conduct general computing activities, such as internet browsing, email, and productivity suite use, from the user’s primary, non-privileged account. | ● | ● | ● |
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-237635
Rule ID: SV-237635r646856_rule
STIG ID: RHEL-07-010343
Severity: CAT II
```

<a id="rec-5-2-8"></a>

### 5.2.8 Ensure users password required for privilege escalation when using sudo (Automated)

*PDF pages 705-706*

> **Derived for automation** (not CIS text): STIG RHEL-07-010342

#### Profile Applicability

  STIG

#### Description

The Linux operating system must use the invoking user's password for privilege escalation when using "sudo"

#### Rationale

The sudoers security policy requires that users authenticate themselves before they can use sudo. When sudoers requires authentication, it validates the invoking user's credentials. If the rootpw, targetpw, or runaspw flags are defined and not disabled, by default the operating system will prompt the invoking user for the "root" user password. For more information on each of the listed configurations, reference the sudoers(5) manual page.

#### Audit

Verify that the sudoers security policy is configured to use the invoking user's password for privilege escalation.

```
# egrep -i '(!rootpw|!targetpw|!runaspw)' /etc/sudoers /etc/sudoers.d/* | grep -v '#'

/etc/sudoers:Defaults !targetpw
/etc/sudoers:Defaults !rootpw
/etc/sudoers:Defaults !runaspw
```

If no results are returned, this is a finding If "Defaults !targetpw" is not defined, this is a finding. If "Defaults !rootpw" is not defined, this is a finding. If "Defaults !runaspw" is not defined, this is a finding.

#### Remediation

Define the following in the Defaults section of the /etc/sudoers file or a configuration file in the /etc/sudoers.d/ directory:

```
Defaults !targetpw
Defaults !rootpw
Defaults !runaspw
```

#### References

1. CCI-002227: The organization restricts privileged accounts on the information system to organization-defined personnel or roles

2. NIST SP 800-53 Revision 4 :: AC-6 (5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts<br>Restrict administrator privileges to dedicated administrator accounts on enterprise assets. Conduct general computing activities, such as internet browsing, email, and productivity suite use, from the user’s primary, non-privileged account. | ● | ● | ● |
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-237634
Rule ID: SV-237634r646853_rule
STIG ID: RHEL-07-010342
Severity: CAT II
```

## 5.3 Configure SSH Server

SSH is a secure, encrypted replacement for common login services such as `telnet`, `ftp`, `rlogin`, `rsh`, and `rcp`. It is strongly recommended that sites abandon older clear-text login protocols and use SSH to prevent session hijacking and sniffing of sensitive data off the network.

**Note:**

 The recommendations in this section only apply if the SSH daemon is installed on the system, if remote access is **not** required the SSH daemon can be removed and this section skipped. `o` Command to remove the SSH daemon:

```
# yum remove openssh-server
```

 Once all configuration changes have been made to `/etc/ssh/sshd_config`, the sshd configuration must be reloaded: `o` Command to re-load the SSH daemon configuration:

```
# systemctl reload sshd
```

<a id="rec-5-3-1"></a>

### 5.3.1 Ensure SSH is installed (Automated)

*PDF pages 708-709*

> **Derived for automation** (not CIS text): packages install: openssh-server; STIG RHEL-07-040300

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that all networked systems have SSH installed.

#### Rationale

Without protection of the transmitted information, confidentiality and integrity may be compromised because unprotected communications can be intercepted and either read or altered.

This requirement applies to both internal and external networks and all types of information system components from which information can be transmitted (e.g., servers, mobile devices, notebook computers, printers, copiers, scanners, and facsimile machines). Communication paths outside the physical protection of a controlled boundary are exposed to the possibility of interception and modification.

Protecting the confidentiality and integrity of organizational information can be accomplished by physical means (e.g., employing physical distribution systems) or by logical means (e.g., employing cryptographic techniques). If physical means of protection are employed, logical means (cryptography) do not have to be employed, and vice versa.

#### Audit

Check to see if `sshd` is installed with the following command:

```
# yum list installed \*ssh\*

libssh2.x86_64 1.4.3-8.el7 @anaconda/7.1
openssh.x86_64 6.6.1p1-11.el7 @anaconda/7.1
openssh-server.x86_64 6.6.1p1-11.el7 @anaconda/7.1
```

If the `SSH server` package is not installed, refer to the remediation procedure below.

#### Remediation

Install SSH packages onto the host with the following commands:

```
# yum install openssh-server
```

#### References

1. CCI-002418: The information system protects the confidentiality and/or integrity of transmitted information

2. NIST SP 800-53 Revision 4 :: SC-8

3. CCI-002420: The information system maintains the confidentiality and/or integrity of information during preparation for transmission

4. NIST SP 800-53 Revision 4 :: SC-8 (2)

5. CCI-002421: The information system implements cryptographic mechanisms to prevent unauthorized disclosure of information and/or detect changes to information during transmission unless otherwise protected by organization-defined alternative physical safeguards

6. NIST SP 800-53 Revision 4 :: SC-8 (1)

7. CCI-002422: The information system maintains the confidentiality and/or integrity of information during reception

8. NIST SP 800-53 Revision 4 :: SC-8 (2)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204585
Rule ID: SV-204585r603261_rule
STIG ID: RHEL-07-040300
Severity: CAT II
```

<a id="rec-5-3-2"></a>

### 5.3.2 Ensure SSH is running (Automated)

*PDF pages 710-711*

> **Derived for automation** (not CIS text): systemctl enable --now: sshd.service; STIG RHEL-07-040310

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that all networked systems use SSH for confidentiality and integrity of transmitted and received information as well as information during preparation for transmission.

#### Rationale

Without protection of the transmitted information, confidentiality and integrity may be compromised because unprotected communications can be intercepted and either read or altered.

This requirement applies to both internal and external networks and all types of information system components from which information can be transmitted (e.g., servers, mobile devices, notebook computers, printers, copiers, scanners, and facsimile machines). Communication paths outside the physical protection of a controlled boundary are exposed to the possibility of interception and modification.

Protecting the confidentiality and integrity of organizational information can be accomplished by physical means (e.g., employing physical distribution systems) or by logical means (e.g., employing cryptographic techniques). If physical means of protection are employed, then logical means (cryptography) do not have to be employed, and vice versa.

#### Audit

Verify `SSH` is loaded and active with the following command:

```
# systemctl status sshd

sshd.service - OpenSSH server daemon
Loaded: loaded (/usr/lib/systemd/system/sshd.service; enabled)
Active: active (running) since Tue 2015-11-17 15:17:22 EST; 4 weeks 0 days ago
Main PID: 1348 (sshd)
CGroup: /system.slice/sshd.service
1053 /usr/sbin/sshd -D
```

If `sshd` does not show a status of `active` and `running`, refer to the remediation procedure below.

#### Remediation

Configure the `SSH` service to start and automatically start after reboot with the following command:

```
# systemctl --now enable sshd.service
```

#### References

1. CCI-002418: The information system protects the confidentiality and/or integrity of transmitted information

2. NIST SP 800-53 Revision 4 :: SC-8

3. CCI-002420: The information system maintains the confidentiality and/or integrity of information during preparation for transmission

4. NIST SP 800-53 Revision 4 :: SC-8 (2)

5. CCI-002421: The information system implements cryptographic mechanisms to prevent unauthorized disclosure of information and/or detect changes to information during transmission unless otherwise protected by organization-defined alternative physical safeguards

6. NIST SP 800-53 Revision 4 :: SC-8 (1)

7. CCI-002422: The information system maintains the confidentiality and/or integrity of information during reception

8. NIST SP 800-53 Revision 4 :: SC-8 (2)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204586
Rule ID: SV-204586r603261_rule
STIG ID: RHEL-07-040310
Severity: CAT II
```

<a id="rec-5-3-3"></a>

### 5.3.3 Ensure permissions on /etc/ssh/sshd_config are configured (Automated)

*PDF pages 712-713*

> **Derived for automation** (not CIS text): /etc/ssh/sshd_config owner=root group=root; /etc/ssh/sshd_config mode=og-rwx

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `/etc/ssh/sshd_config` file contains configuration specifications for `sshd`. The command below sets the owner and group of the file to root.

#### Rationale

The `/etc/ssh/sshd_config` file needs to be protected from unauthorized changes by non-privileged users.

#### Audit

Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` does not grant permissions to `group` or `other`:

```
# stat /etc/ssh/sshd_config

Access: (0600/-rw-------)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following commands to set ownership and permissions on `/etc/ssh/sshd_config`:

```
# chown root:root /etc/ssh/sshd_config

# chmod og-rwx /etc/ssh/sshd_config
```

#### Default Value

Access: (0600/-rw-------) Uid: ( 0/ root) Gid: ( 0/ root)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-5-3-4"></a>

### 5.3.4 Ensure permissions on SSH private host key files are configured (Automated)

*PDF pages 714-716*

> **Derived for automation** (not CIS text): STIG RHEL-07-040420

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

#### Description

An SSH private key is one of two files used in SSH public key authentication. In this authentication method, The possession of the private key is proof of identity. Only a private key that corresponds to a public key will be able to authenticate successfully. The private keys need to be stored and handled carefully, and no copies of the private key should be distributed.

#### Rationale

If an unauthorized user obtains the private SSH host key file, the host could be impersonated

#### Audit

Run the following command and verify Uid is 0/root and Gid is either `0/root` or `{gid}/ssh_keys` and permissions are `0640` or more restrictive:

```
# find /etc/ssh -xdev -type f -name 'ssh_host_*_key' -exec stat {} \;
```

Example Output:

```
  File: /etc/ssh/ssh_host_ed25519_key
  Size: 387             Blocks: 8          IO Block: 4096   regular file Device: fd00h/64768d    Inode: 35440357    Links: 1
Access: (0640/-rw-r-----)  Uid: (    0/    root)   Gid: (  994/ssh_keys) Context: system_u:object_r:sshd_key_t:s0
Access: 2021-11-08 13:25:26.109417596 -0500
Modify: 2021-08-12 13:26:20.839744186 -0400
Change: 2021-08-12 13:26:20.873744187 -0400
 Birth: -
  File: /etc/ssh/ssh_host_ecdsa_key
  Size: 480             Blocks: 8          IO Block: 4096   regular file Device: fd00h/64768d    Inode: 35440364    Links: 1
Access: (0640/-rw-r-----)  Uid: (    0/    root)   Gid: (  994/ssh_keys) Context: system_u:object_r:sshd_key_t:s0
Access: 2021-11-08 13:25:26.108417589 -0500
Modify: 2021-08-12 13:26:21.368353670 -0400
Change: 2021-08-12 13:26:21.457353673 -0400
 Birth: -
  File: /etc/ssh/ssh_host_rsa_key
  Size: 2578            Blocks: 8          IO Block: 4096   regular file Device: fd00h/64768d    Inode: 35440373    Links: 1
Access: (0640/-rw-r-----)  Uid: (    0/    root)   Gid: (  994/ssh_keys) Context: system_u:object_r:sshd_key_t:s0
Access: 2021-11-08 13:25:26.107417581 -0500
Modify: 2021-08-12 13:26:25.409353797 -0400
Change: 2021-08-12 13:26:25.421353798 -0400
 Birth: -
```

#### Remediation

Run the following commands to set permissions, ownership, and group on the private SSH host key files:

```
# find /etc/ssh -xdev -type f -name 'ssh_host_*_key' -exec chmod u-x,g-wx,o-rwx {} \;

# find /etc/ssh -xdev -type f -name 'ssh_host_*_key' -exec chown root:ssh_keys

        OR
# find /etc/ssh -xdev -type f -name 'ssh_host_*_key' -exec chown root:root {} \;
```

#### Default Value

Access: (0640/-rw-r-----) Uid: ( 0/ root) Gid: ( {gid}/ssh_keys)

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

Vul ID: V-204597
Rule ID: SV-204597r603261_rule
STIG ID: RHEL-07-040420
Severity: CAT II
```

<a id="rec-5-3-5"></a>

### 5.3.5 Ensure permissions on SSH public host key files are configured (Automated)

*PDF pages 717-719*

> **Derived for automation** (not CIS text): STIG RHEL-07-040410

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

#### Description

An SSH public key is one of two files used in SSH public key authentication. In this authentication method, a public key is a key that can be used for verifying digital signatures generated using a corresponding private key. Only a public key that corresponds to a private key will be able to authenticate successfully.

#### Rationale

If a public host key file is modified by an unauthorized user, the SSH service may be compromised.

#### Audit

Run the following command and verify Access does not grant write or execute permissions to group or other for all returned files:

```
# find /etc/ssh -xdev -type f -name 'ssh_host_*_key.pub' -exec stat {} \;
```

Example Output:

```
  File: ‘/etc/ssh/ssh_host_rsa_key.pub’
  Size: 382             Blocks: 8          IO Block: 4096   regular file Device: ca01h/51713d    Inode: 8631758     Links: 1
Access: (0644/-rw-r--r--)  Uid: (    0/    root)   Gid: (    0/    root) Access: 2018-10-22 18:24:56.861750616 +0000
Modify: 2018-10-22 18:24:56.861750616 +0000
Change: 2018-10-22 18:24:56.881750616 +0000
 Birth: -
  File: ‘/etc/ssh/ssh_host_ecdsa_key.pub’
  Size: 162             Blocks: 8          IO Block: 4096   regular file Device: ca01h/51713d    Inode: 8631761     Links: 1
Access: (0644/-rw-r--r--)  Uid: (    0/    root)   Gid: (    0/    root) Access: 2018-10-22 18:24:56.897750616 +0000
Modify: 2018-10-22 18:24:56.897750616 +0000
Change: 2018-10-22 18:24:56.917750616 +0000
 Birth: -
  File: ‘/etc/ssh/ssh_host_ed25519_key.pub’
  Size: 82              Blocks: 8          IO Block: 4096   regular file Device: ca01h/51713d    Inode: 8631763     Links: 1
Access: (0644/-rw-r--r--)  Uid: (    0/    root)   Gid: (    0/    root) Access: 2018-10-22 18:24:56.945750616 +0000
Modify: 2018-10-22 18:24:56.945750616 +0000
Change: 2018-10-22 18:24:56.961750616 +0000
 Birth: -
```

#### Remediation

Run the following commands to set permissions and ownership on the SSH host public key files

```
# find /etc/ssh -xdev -type f -name 'ssh_host_*_key.pub' -exec chmod u-x,go-wx {} \;
# find /etc/ssh -xdev -type f -name 'ssh_host_*_key.pub' -exec chown root:root {} \;
```

#### Default Value

Access: (0644/-rw-r--r--) Uid: ( 0/ root) Gid: ( 0/ root)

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

Vul ID: V-204596
Rule ID: SV-204596r603261_rule
STIG ID: RHEL-07-040410
Severity: CAT II
```

<a id="rec-5-3-6"></a>

### 5.3.6 Ensure SSH access is limited (Automated)

*PDF pages 720-722*

> **Derived for automation** (not CIS text): sshd allowusers=<userlist> allowgroups=<grouplist> denyusers=<userlist> denygroups=<grouplist>

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

There are several options available to limit which users and group can access the system via SSH. It is recommended that at least one of the following options be leveraged:

 `AllowUsers`: `o` The `AllowUsers` variable gives the system administrator the option of allowing specific users to `ssh` into the system. The list consists of space separated user names. Numeric user IDs are not recognized with this variable. If a system administrator wants to restrict user access further by only allowing the allowed users to log in from a particular host, the entry can be specified in the form of user@host.

 `AllowGroups`: `o` The `AllowGroups` variable gives the system administrator the option of allowing specific groups of users to `ssh` into the system. The list consists of space separated group names. Numeric group IDs are not recognized with this variable.

 `DenyUsers`: `o` The `DenyUsers` variable gives the system administrator the option of denying specific users to `ssh` into the system. The list consists of space separated user names. Numeric user IDs are not recognized with this variable. If a system administrator wants to restrict user access further by specifically denying a user's access from a particular host, the entry can be specified in the form of user@host.

 `DenyGroups`: `o` The `DenyGroups` variable gives the system administrator the option of denying specific groups of users to `ssh` into the system. The list consists of space separated group names. Numeric group IDs are not recognized with this variable.

#### Rationale

Restricting which users can remotely access the system via SSH will help ensure that only authorized users access the system.

#### Audit

Run the following commands and verify the output:

```
# sshd -T -C user=root -C host="$(hostname)" -C addr="$(grep $(hostname) /etc/hosts | awk '{print $1}')" | grep -Pi '^\h*(allow|deny)(users|groups)\h+\H+(\h+.*)?$'

# grep -Pi '^\h*(allow|deny)(users|groups)\h+\H+(\h+.*)?$' /etc/ssh/sshd_config
```

Verify that the output of both commands matches at least one of the following lines:

```
allowusers <userlist>
allowgroups <grouplist>
denyusers <userlist>
denygroups <grouplist>
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set one or more of the parameter as follows:

```
AllowUsers <userlist>
```

OR

```
AllowGroups <grouplist>
```

OR

```
DenyUsers <userlist>
```

OR

```
DenyGroups <grouplist>
```

#### Default Value

None

#### References

1. SSHD_CONFIG(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v8 | 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts<br>Restrict administrator privileges to dedicated administrator accounts on enterprise assets. Conduct general computing activities, such as internet browsing, email, and productivity suite use, from the user’s primary, non-privileged account. | ● | ● | ● |
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

<a id="rec-5-3-7"></a>

### 5.3.7 Ensure SSH LogLevel is appropriate (Automated)

*PDF pages 723-724*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

`INFO` level is the basic level that only records login activity of SSH users. In many situations, such as Incident Response, it is important to determine when a particular user was active on a system. The logout record can eliminate those users who disconnected, which helps narrow the field.

`VERBOSE` level specifies that login and logout activity as well as the key fingerprint for any SSH key used for login will be logged. This information is important for SSH key management, especially in legacy environments.

#### Rationale

SSH provides several logging levels with varying amounts of verbosity. `DEBUG` is specifically **not** recommended other than strictly for debugging SSH communications since it provides so much data that it is difficult to identify important security information.

#### Audit

Run the following command and verify that output matches `loglevel VERBOSE` or `loglevel` `INFO`:

```
# sshd -T -C user=root -C host="$(hostname)" -C addr="$(grep $(hostname) /etc/hosts | awk '{print $1}')" | grep loglevel

loglevel VERBOSE or loglevel INFO
```

Run the following command and verify the output matches:

```
# grep -i 'loglevel' /etc/ssh/sshd_config | grep -Evi '(VERBOSE|INFO)'

Nothing should be returned
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
LogLevel VERBOSE
```

OR

```
LogLevel INFO
```

#### Default Value

LogLevel INFO

#### References

1. https://www.ssh.com/ssh/sshd_config/

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-5-3-8"></a>

### 5.3.8 Ensure SSH X11 forwarding is disabled (Automated)

*PDF pages 725-726*

> **Derived for automation** (not CIS text): STIG RHEL-07-040710

#### Profile Applicability

  Level 1 - Workstation

  Level 2 - Server

  STIG

#### Description

The X11Forwarding parameter provides the ability to tunnel X11 traffic through an existing SSH shell session to enable remote graphic connections.

#### Rationale

Disable X11 forwarding unless there is an operational requirement to use X11 applications directly. There is a small risk that the remote X11 servers of users who are logged in via SSH with X11 forwarding could be compromised by other users on the X11 server. Note that even if X11 forwarding is disabled, users can always install their own forwarders.

#### Impact

X11 programs on the server will not be able to be forwarded to a ssh-client display.

#### Audit

Run the following command and verify that output matches:

```
# sshd -T -C user=root -C host="$(hostname)" -C addr="$(grep $(hostname) /etc/hosts | awk '{print $1}')" | grep -i x11forwarding

x11forwarding no
```

Run the following command and verify that the output matches:

```
# grep -Ei '^\s*x11forwarding\s+yes' /etc/ssh/sshd_config

Nothing is returned
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
X11Forwarding no
```

#### Default Value

X11Forwarding yes

#### References

1. SSHD_CONFIG(5)

2. CCI-000366: The organization implements the security configuration settings

3. NIST SP 800-53 :: CM-6 b

4. NIST SP 800-53A :: CM-6.1 (iv)

5. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204622
Rule ID: SV-204622r603849_rule
STIG ID: RHEL-07-040710
Severity: CAT II
```

<a id="rec-5-3-9"></a>

### 5.3.9 Ensure SSH MaxAuthTries is set to 4 or less (Automated)

*PDF pages 727-728*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `MaxAuthTries` parameter specifies the maximum number of authentication attempts permitted per connection. When the login failure count reaches half the number, error messages will be written to the `syslog` file detailing the login failure.

#### Rationale

Setting the `MaxAuthTries` parameter to a low number will minimize the risk of successful brute force attacks to the SSH server. While the recommended setting is 4, set the number based on site policy.

#### Audit

Run the following command and verify that output `MaxAuthTries` is 4 or less:

```
# sshd -T -C user=root -C host="$(hostname)" -C addr="$(grep $(hostname) /etc/hosts | awk '{print $1}')" | grep maxauthtries

maxauthtries 4
```

Run the following command and verify that the output:

```
# grep -Ei '^\s*maxauthtries\s+([5-9]|[1-9][0-9]+)' /etc/ssh/sshd_config

Nothing is returned
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
MaxAuthTries 4
```

#### Default Value

MaxAuthTries 6

#### References

1. SSHD_CONFIG(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 16.13 Alert on Account Login Behavior Deviation<br>Alert when users deviate from normal login behavior, such as time-of-day, workstation location and duration. |  |  | ● |

<a id="rec-5-3-10"></a>

### 5.3.10 Ensure SSH IgnoreRhosts is enabled (Automated)

*PDF pages 729-730*

> **Derived for automation** (not CIS text): STIG RHEL-07-040350

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

#### Description

The `IgnoreRhosts` parameter specifies that `.rhosts` and `.shosts` files will not be used in `RhostsRSAAuthentication` or `HostbasedAuthentication`.

#### Rationale

Setting this parameter forces users to enter a password when authenticating with ssh.

#### Audit

Run the following command and verify that output matches:

```
# sshd -T -C user=root -C host="$(hostname)" -C addr="$(grep $(hostname) /etc/hosts | awk '{print $1}')" | grep ignorerhosts

ignorerhosts yes
```

Run the following command and verify the output:

```
# grep -Ei '^\s*ignorerhosts\s+no\b' /etc/ssh/sshd_config

Nothing should be returned
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
IgnoreRhosts yes
```

#### Default Value

IgnoreRhosts yes

#### References

1. SSHD_CONFIG(5)

2. CCI-000366: The organization implements the security configuration settings

3. NIST SP 800-53 :: CM-6 b

4. NIST SP 800-53A :: CM-6.1 (iv)

5. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204590
Rule ID: SV-204590r603261_rule
STIG ID: RHEL-07-040350
Severity: CAT II
```

<a id="rec-5-3-11"></a>

### 5.3.11 Ensure SSH HostbasedAuthentication is disabled (Automated)

*PDF pages 731-732*

> **Derived for automation** (not CIS text): STIG RHEL-07-010470

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

#### Description

The `HostbasedAuthentication` parameter specifies if authentication is allowed through trusted hosts via the user of `.rhosts`, or `/etc/hosts.equiv`, along with successful public key client host authentication. This option only applies to SSH Protocol Version 2.

#### Rationale

Even though the `.rhosts` files are ineffective if support is disabled in `/etc/pam.conf`, disabling the ability to use `.rhosts` files in SSH provides an additional layer of protection.

#### Audit

Run the following command and verify that output matches:

```
# sshd -T -C user=root -C host="$(hostname)" -C addr="$(grep $(hostname) /etc/hosts | awk '{print $1}')" | grep hostbasedauthentication

hostbasedauthentication no
```

Run the following command and verify the output matches:

```
# grep -Ei '^\s*HostbasedAuthentication\s+yes' /etc/ssh/sshd_config

Nothing should be returned
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
HostbasedAuthentication no
```

#### Default Value

HostbasedAuthentication no

#### References

1. SSHD_CONFIG(5)

2. CCI: CCI-000366: The organization implements the security configuration settings.

3. NIST SP 800-53 :: CM-6 b

4. NIST SP 800-53A :: CM-6.1 (iv)

5. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 16.3 Require Multi-factor Authentication<br>Require multi-factor authentication for all user accounts, on all systems, whether managed onsite or by a third-party provider. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204435
Rule ID: SV-204435r603261_rule
STIG ID: RHEL-07-010470
Severity: CAT II
```

<a id="rec-5-3-12"></a>

### 5.3.12 Ensure SSH root login is disabled (Automated)

*PDF pages 733-734*

> **Derived for automation** (not CIS text): STIG RHEL-07-040370

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `PermitRootLogin` parameter specifies if the root user can log in using ssh. The default is no.

#### Rationale

Disallowing root logins over SSH requires system admins to authenticate using their own individual account, then escalating to root via `sudo`. This in turn limits opportunity for non-repudiation and provides a clear audit trail in the event of a security incident

#### Audit

Run the following command and verify that output matches:

```
# sshd -T -C user=root -C host="$(hostname)" -C addr="$(grep $(hostname) /etc/hosts | awk '{print $1}')" | grep permitrootlogin

permitrootlogin no
```

Run the following command and verify the output:

```
# grep -Ei '^\s*PermitRootLogin\s+yes' /etc/ssh/sshd_config

Nothing should be returned
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
PermitRootLogin no
```

#### Default Value

PermitRootLogin without-password

#### References

1. SSHD_CONFIG(5)

2. CCI-000366: The organization implements the security configuration settings

3. NIST SP 800-53 :: CM-6 b

4. NIST SP 800-53A :: CM-6.1 (iv)

5. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts<br>Restrict administrator privileges to dedicated administrator accounts on enterprise assets. Conduct general computing activities, such as internet browsing, email, and productivity suite use, from the user’s primary, non-privileged account. | ● | ● | ● |
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204592
Rule ID: SV-204592r603261_rule
STIG ID: RHEL-07-040370
Severity: CAT II
```

<a id="rec-5-3-13"></a>

### 5.3.13 Ensure SSH PermitEmptyPasswords is disabled (Automated)

*PDF pages 735-736*

> **Derived for automation** (not CIS text): STIG RHEL-07-010300

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `PermitEmptyPasswords` parameter specifies if the SSH server allows login to accounts with empty password strings.

#### Rationale

Disallowing remote shell access to accounts that have an empty password reduces the probability of unauthorized access to the system

#### Audit

Run the following command and verify that output matches:

```
# sshd -T -C user=root -C host="$(hostname)" -C addr="$(grep $(hostname) /etc/hosts | awk '{print $1}')" | grep permitemptypasswords

permitemptypasswords no
```

Run the following command and verify the output:

```
# grep -Ei '^\s*PermitEmptyPasswords\s+yes' /etc/ssh/sshd_config

Nothing should be returned
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
PermitEmptyPasswords no
```

#### Default Value

PermitEmptyPasswords no

#### References

1. SSHD_CONFIG(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 16.3 Require Multi-factor Authentication<br>Require multi-factor authentication for all user accounts, on all systems, whether managed onsite or by a third-party provider. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204425
Rule ID: SV-204425r603261_rule
STIG ID: RHEL-07-010300

Severity: CAT I
```

<a id="rec-5-3-14"></a>

### 5.3.14 Ensure SSH PermitUserEnvironment is disabled (Automated)

*PDF pages 737-738*

> **Derived for automation** (not CIS text): STIG RHEL-07-010460

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

#### Description

The `PermitUserEnvironment` option allows users to present environment options to the `ssh` daemon.

#### Rationale

Permitting users the ability to set environment variables through the SSH daemon could potentially allow users to bypass security controls (e.g. setting an execution path that has `ssh` executing a Trojan’s programs)

#### Audit

Run the following command and verify that output matches:

```
# sshd -T -C user=root -C host="$(hostname)" -C addr="$(grep $(hostname) /etc/hosts | awk '{print $1}')" | grep permituserenvironment

permituserenvironment no
```

Run the following command and verify the output:

```
# grep -Ei '^\s*PermitUserEnvironment\s+yes' /etc/ssh/sshd_config

Nothing should be returned
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
PermitUserEnvironment no
```

#### Default Value

PermitUserEnvironment no

#### References

1. SSHD_CONFIG(5)

2. CCI: CCI-000366: The organization implements the security configuration settings.

3. NIST SP 800-53 :: CM-6 b

4. NIST SP 800-53A :: CM-6.1 (iv)

5. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204434
Rule ID: SV-204434r603261_rule
STIG ID: RHEL-07-010460
Severity: CAT II
```

<a id="rec-5-3-15"></a>

### 5.3.15 Ensure only strong Ciphers are used (Automated)

*PDF pages 739-742*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

This variable limits the ciphers that SSH can use during communication.

**Note:** Some organizations may have stricter requirements for approved ciphers. Ensure that ciphers used are in compliance with site policy.

#### Rationale

Weak ciphers that are used for authentication to the cryptographic module cannot be relied upon to provide confidentiality or integrity, and system data may be compromised.

 The DES, Triple DES, and Blowfish ciphers, as used in SSH, have a birthday bound of approximately four billion blocks, which makes it easier for remote attackers to obtain cleartext data via a birthday attack against a long-duration encrypted session, aka a "Sweet32" attack  The RC4 algorithm, as used in the TLS protocol and SSL protocol, does not properly combine state data with key data during the initialization phase, which makes it easier for remote attackers to conduct plaintext-recovery attacks against the initial bytes of a stream by sniffing network traffic that occasionally relies on keys affected by the Invariance Weakness, and then using a brute-force approach involving LSB values, aka the "Bar Mitzvah" issue  The passwords used during an SSH session encrypted with RC4 can be recovered by an attacker who is able to capture and replay the session  Error handling in the SSH protocol; Client and Server, when using a block cipher algorithm in Cipher Block Chaining (CBC) mode, makes it easier for remote attackers to recover certain plaintext data from an arbitrary block of ciphertext in an SSH session via unknown vectors

#### Audit

Run the following command and verify the output:

```
# sshd -T -C user=root -C host="$(hostname)" -C addr="$(grep $(hostname) /etc/hosts | awk '{print $1}')" | grep -Ei '^\s*ciphers\s+([^#]+,)?(3des-cbc|aes128-cbc|aes192-cbc|aes256-cbc|arcfour|arcfour128|arcfour256|blowfish-cbc|cast128-cbc|rijndael-cbc@lysator.liu.se)\b'

Nothing should be returned
```

Run the following command and verify the output:

```
grep -Ei '^\s*ciphers\s+([^#]+,)?(3des-cbc|aes128-cbc|aes192-cbc|aes256-cbc|arcfour|arcfour128|arcfour256|blowfish-cbc|cast128-cbc|rijndael-cbc@lysator.liu.se)\b' /etc/ssh/sshd_config

Nothing should be returned
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file add/modify the `Ciphers` line to contain a comma separated list of the site approved ciphers Example:

```
Ciphers chacha20-poly1305@openssh.com,aes256-gcm@openssh.com,aes128-gcm@openssh.com,aes256-ctr,aes192-ctr,aes128-ctr
```

#### Default Value

Ciphers chacha20-poly1305@openssh.com,aes128-ctr,aes192-ctr,aes256-ctr,aes128-gcm@openssh.com,aes256-gcm@openssh.com,aes128-cbc,aes192-cbc,aes256-cbc,blowfish-cbc,cast128-cbc,3des-cbc

#### References

1. https://nvd.nist.gov/vuln/detail/CVE-2016-2183

2. https://nvd.nist.gov/vuln/detail/CVE-2015-2808

3. https://www.kb.cert.org/vuls/id/565052

4. https://www.openssh.com/txt/cbc.adv

5. https://nvd.nist.gov/vuln/detail/CVE-2008-5161

6. https://nvd.nist.gov/vuln/detail/CVE-2013-4548

7. https://www.kb.cert.org/vuls/id/565052

8. https://www.openssh.com/txt/cbc.adv

9. SSHD_CONFIG(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

#### Additional Information

Weak Ciphers:

```
3des-cbc
aes128-cbc
aes192-cbc
aes256-cbc
arcfour
arcfour128
arcfour256
blowfish-cbc
cast128-cbc
rijndael-cbc@lysator.liu.se
```

Ciphers supported by openSSH v7.4p1:

```
3des-cbc
aes128-cbc
aes192-cbc
aes256-cbc
aes128-ctr
aes192-ctr
aes256-ctr
aes128-gcm@openssh.com
aes256-gcm@openssh.com
arcfour
arcfour128
arcfour256
blowfish-cbc
cast128-cbc
chacha20-poly1305@openssh.com
```

Ciphers currently FIPS 140-2 approved:

```
aes256-gcm@openssh.com
aes128-gcm@openssh.com
aes256-ctr
aes192-ctr
aes128-ctr
```

<a id="rec-5-3-16"></a>

### 5.3.16 Ensure only FIPS 140-2 ciphers are used for SSH (Automated)

*PDF pages 743-745*

> **Derived for automation** (not CIS text): systemctl restart: sshd.service; STIG RHEL-07-040110

#### Profile Applicability

  STIG

#### Description

The operating system must use a FIPS 140-2 approved cryptographic algorithm for SSH communications.

#### Rationale

Unapproved mechanisms that are used for authentication to the cryptographic module are not verified and therefore cannot be relied upon to provide confidentiality or integrity, and DoD data may be compromised.

Operating systems utilizing encryption are required to use FIPS-compliant mechanisms for authenticating to cryptographic modules.

FIPS 140-2 is the current standard for validating that mechanisms used to access cryptographic modules utilize authentication that meets DoD requirements. This allows for Security Levels 1, 2, 3, or 4 for use on a general purpose computing system.

#### Impact

The only "strong" ciphers currently FIPS 140-2 compliant are: aes256-ctr,aes192-ctr,aes128-ctr

#### Audit

Verify the operating system uses mechanisms meeting the requirements of applicable federal laws, Executive orders, directives, policies, regulations, standards, and guidance for authentication to a cryptographic module. Note: If Benchmark recommendation 1.5.7 fails, this is automatically a finding as the system cannot implement FIPS 140-2-approved cryptographic algorithms and hashes. The location of the `sshd_config` file may vary if a different daemon is in use. The command below utilizes this path `/etc/ssh/sshd_config`. Inspect the `Ciphers` configuration with the following command:

```
# grep -i ciphers /etc/ssh/sshd_config

Ciphers aes128-ctr,aes192-ctr,aes256-ctr
```

If any ciphers other than `aes128-ctr`, `aes192-ctr`, or `aes256-ctr` are listed, the `Ciphers` keyword is missing, or the returned line is commented out, refer to the remediation procedure below.

#### Remediation

Configure SSH to use FIPS 140-2 approved cryptographic algorithms. Add the following line (or modify the line to have the required value) to the `/etc/ssh/sshd_config` file (this file may be named differently or be in a different location if using a version of SSH that is provided by a third-party vendor). Example: `vim /etc/ssh/sshd_config` Add, uncomment or update the following line:

```
Ciphers aes128-ctr,aes192-ctr,aes256-ctr
```

The SSH service must be restarted for changes to take effect.

```
# systemctl restart sshd.service
```

#### References

1. CCI-000068: The information system implements cryptographic mechanisms to protect the confidentiality of remote access sessions

2. NIST SP 800-53 :: AC-17 (2)

3. NIST SP 800-53A :: AC-17 (2).1

4. NIST SP 800-53 Revision 4 :: AC-17 (2)

5. CCI-000366: The organization implements the security configuration settings

6. NIST SP 800-53 :: CM-6 b

7. NIST SP 800-53A :: CM-6.1 (iv)

8. NIST SP 800-53 Revision 4 :: CM-6 b

9. CCI-000803: The information system implements mechanisms for authentication to a cryptographic module that meet the requirements of applicable federal laws, Executive Orders, directives, policies, regulations, standards, and guidance for such authentication

10. NIST SP 800-53 :: IA-7

11. NIST SP 800-53A :: IA-7.1

12. NIST SP 800-53 Revision 4 :: IA-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204578
Rule ID: SV-204578r744116_rule
STIG ID: RHEL-07-040110
Severity: CAT II
```

<a id="rec-5-3-17"></a>

### 5.3.17 Ensure only strong MAC algorithms are used (Automated)

*PDF pages 746-749*

> **Derived for automation** (not CIS text): STIG RHEL-07-040400

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

#### Description

This variable Specifies the available MAC (message authentication code) algorithms. The MAC algorithm is used in protocol version 2 for data integrity protection. Multiple algorithms must be comma-separated.

**Note:** Some organizations may have stricter requirements for approved MACs. Ensure that MACs used are in compliance with site policy.

#### Rationale

MD5 and 96-bit MAC algorithms are considered weak and have been shown to increase exploitability in SSH downgrade attacks. Weak algorithms continue to have a great deal of attention as a weak spot that can be exploited with expanded computing power. An attacker that breaks the algorithm could take advantage of a MiTM position to decrypt the SSH tunnel and capture credentials and information

#### Audit

Run the following command and verify the output:

```
# sshd -T -C user=root -C host="$(hostname)" -C addr="$(grep $(hostname) /etc/hosts | awk '{print $1}')" | grep -Ei '^\s*macs\s+([^#]+,)?(hmac-md5|hmac-md5-96|hmac-ripemd160|hmac-sha1|hmac-sha1-96|umac-64@openssh\.com|hmac-md5-etm@openssh\.com|hmac-md5-96-etm@openssh\.com|hmac-ripemd160-etm@openssh\.com|hmac-sha1-etm@openssh\.com|hmac-sha1-96-etm@openssh\.com|umac-64-etm@openssh\.com|umac-128-etm@openssh\.com)\b'

Nothing should be returned
```

Run the following command and verify the output:

```
# grep -Ei '^\s*macs\s+([^#]+,)?(hmac-md5|hmac-md5-96|hmac-ripemd160|hmac-sha1|hmac-sha1-96|umac-64@openssh\.com|hmac-md5-etm@openssh\.com|hmac-md5-96-etm@openssh\.com|hmac-ripemd160-etm@openssh\.com|hmac-sha1-etm@openssh\.com|hmac-sha1-96-etm@openssh\.com|umac-64-etm@openssh\.com|umac-128-etm@openssh\.com)\b' /etc/ssh/sshd_config

Nothing should be returned
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file and add/modify the MACs line to contain a comma separated list of the site approved MACs Example:

```
MACs hmac-sha2-512-etm@openssh.com,hmac-sha2-256-etm@openssh.com,hmac-sha2-512,hmac-sha2-256
```

#### Default Value

MACs umac-64-etm@openssh.com,umac-128-etm@openssh.com,hmac-sha2-256-etm@openssh.com,hmac-sha2-512-etm@openssh.com,hmac-sha1-etm@openssh.com,umac-64@openssh.com,umac-128@openssh.com,hmac-sha2-256,hmac-sha2-512,hmac-sha1,hmac-sha1-etm@openssh.com

#### References

1. More information on SSH downgrade attacks can be found here: http://www.mitls.org/pages/attacks/SLOTH

2. SSHD_CONFIG(5)

3. CCI-001453: The information system implements cryptographic mechanisms to protect the integrity of remote access sessions

4. NIST SP 800-53 :: AC-17 (2)

5. NIST SP 800-53A :: AC-17 (2).1

6. NIST SP 800-53 Revision 4 :: AC-17 (2)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |
| v7 | 16.5 Encrypt Transmittal of Username and Authentication Credentials<br>Ensure that all account usernames and authentication credentials are transmitted across networks using encrypted channels. |  | ● | ● |

#### Additional Information

Weak MAC algorithms:

```
hmac-md5
hmac-md5-96
hmac-ripemd160
hmac-sha1
hmac-sha1-96
umac-64@openssh.com
umac-128@openssh.com
hmac-md5-etm@openssh.com
hmac-md5-96-etm@openssh.com
hmac-ripemd160-etm@openssh.com
hmac-sha1-etm@openssh.com
hmac-sha1-96-etm@openssh.com
umac-64-etm@openssh.com
umac-128-etm@openssh.com
```

MAC algorithms supported by openSSH v7.4p1:

```
hmac-md5
hmac-md5-96
hmac-ripemd160
hmac-sha1
hmac-sha1-96
hmac-sha2-256
hmac-sha2-512
umac-64@openssh.com
umac-128@openssh.com
hmac-md5-etm@openssh.com
hmac-md5-96-etm@openssh.com
hmac-ripemd160-etm@openssh.com
hmac-sha1-etm@openssh.com
hmac-sha1-96-etm@openssh.com
hmac-sha2-256-etm@openssh.com
hmac-sha2-512-etm@openssh.com
umac-64-etm@openssh.com
umac-128-etm@openssh.com
```

MACs algorithms currently FIPS 140-2 approved:

```
hmac-sha2-512-etm@openssh.com
hmac-sha2-256-etm@openssh.com
hmac-sha2-256
hmac-sha2-512
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204595
Rule ID: SV-204595r744117_rule
STIG ID: RHEL-07-040400
Severity: CAT II
```

<a id="rec-5-3-18"></a>

### 5.3.18 Ensure only strong Key Exchange algorithms are used (Automated)

*PDF pages 750-752*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Key exchange is any method in cryptography by which cryptographic keys are exchanged between two parties, allowing use of a cryptographic algorithm. If the sender and receiver wish to exchange encrypted messages, each must be equipped to encrypt messages to be sent and decrypt messages received

**Note:** Some organizations may have stricter requirements for approved Key Exchange algorithms. Ensure that Key Exchange algorithms used are in compliance with site policy.

#### Rationale

Key exchange methods that are considered weak should be removed. A key exchange method may be weak because too few bits are used or the hashing algorithm is considered too weak. Using weak algorithms could expose connections to man-in-the-middle attacks

#### Audit

Run the following command and verify the output:

```
# sshd -T -C user=root -C host="$(hostname)" -C addr="$(grep $(hostname) /etc/hosts | awk '{print $1}')" | grep -Ei '^\s*kexalgorithms\s+([^#]+,)?(diffie-hellman-group1-sha1|diffie-hellman-group14-sha1|diffie-hellman-group-exchange-sha1)\b'

Nothing should be returned
```

Run the following command and verify the output:

```
# grep -Ei '^\s*kexalgorithms\s+([^#]+,)?(diffie-hellman-group1-sha1|diffie-hellman-group14-sha1|diffie-hellman-group-exchange-sha1)\b' /etc/ssh/sshd_config

Nothing should be returned
```

#### Remediation

Edit the /etc/ssh/sshd_config file add/modify the KexAlgorithms line to contain a comma separated list of the site approved key exchange algorithms Example:

```
KexAlgorithms curve25519-sha256,curve25519-sha256@libssh.org,ecdh-sha2-nistp521,ecdh-sha2-nistp384,ecdh-sha2-nistp256,diffie-hellman-group-exchange-sha256
```

#### Default Value

kexalgorithms curve25519-sha256,curve25519-sha256@libssh.org,ecdh-sha2-nistp256,ecdh-sha2-nistp384,ecdh-sha2-nistp521,diffie-hellman-group-exchange-sha256,diffie-hellman-group14-sha1,diffie-hellman-group1-sha1

#### References

1. SSHD_CONFIG(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

#### Additional Information

Weak Key Exchange Algorithms:

```
diffie-hellman-group1-sha1
diffie-hellman-group14-sha1
diffie-hellman-group-exchange-sha1
```

Key Exchange algorithms supported by OpenSSH 7.4p1:

```
curve25519-sha256
curve25519-sha256@libssh.org
diffie-hellman-group1-sha1
diffie-hellman-group14-sha1
diffie-hellman-group-exchange-sha1
diffie-hellman-group-exchange-sha256
ecdh-sha2-nistp256
ecdh-sha2-nistp384
ecdh-sha2-nistp521
```

Key Exchange algorithms currently FIPS 140-2 approved:

```
ecdh-sha2-nistp256,ecdh-sha2-nistp384
ecdh-sha2-nistp521
diffie-hellman-group-exchange-sha256
diffie-hellman-group16-sha512
diffie-hellman-group18-sha512
diffie-hellman-group14-sha256
```

<a id="rec-5-3-19"></a>

### 5.3.19 Ensure SSH Idle Timeout Interval is configured (Automated)

*PDF pages 753-755*

> **Derived for automation** (not CIS text): STIG RHEL-07-040320

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

#### Description

The two options `ClientAliveInterval` and `ClientAliveCountMax` control the timeout of ssh sessions.

 `ClientAliveInterval` sets a timeout interval in seconds after which if no data has been received from the client, sshd will send a message through the encrypted channel to request a response from the client. The default is 0, indicating that these messages will not be sent to the client.  `ClientAliveCountMax` sets the number of client alive messages which may be sent without sshd receiving any messages back from the client. If this threshold is reached while client alive messages are being sent, sshd will disconnect the client, terminating the session. The default value is `3`. `o` The client alive messages are sent through the encrypted channel `o` Setting `ClientAliveCountMax` to `0` disables connection termination

Example: The default value is 3. If `ClientAliveInterval` is set to 15, and `ClientAliveCountMax` is left at the default, unresponsive SSH clients will be disconnected after approximately 45 seconds

#### Rationale

Having no timeout value associated with a connection could allow an unauthorized user access to another user's `ssh` session (e.g. user walks away from their computer and doesn't lock the screen). Setting a timeout value reduces this risk.

 The recommended `ClientAliveInterval` setting is no greater than `600` seconds (10 minutes)  The recommended `ClientAliveCountMax` setting is `0`  At the 15 minute interval, if the ssh session is inactive, the session will be terminated.

#### Impact

In some cases this setting may cause termination of long-running scripts over SSH or remote automation tools which rely on SSH. In developing the local site policy, the requirements of such scripts should be considered and appropriate ServerAliveInterval and ClientAliveInterval settings should be calculated to insure operational continuity.

#### Audit

Run the following commands and verify `ClientAliveInterval` is between `1` and `900`:

```
# sshd -T -C user=root -C host="$(hostname)" -C addr="$(grep $(hostname) /etc/hosts | awk '{print $1}')" | grep clientaliveinterval

clientaliveinterval 600
```

Run the following command and verify `ClientAliveCountMax` is `0`:

```
# sshd -T -C user=root -C host="$(hostname)" -C addr="$(grep $(hostname) /etc/hosts | awk '{print $1}')" | grep clientalivecountmax

clientalivecountmax 0
```

Run the following commands and verify the output:

```
# grep -Ei '^\s*ClientAliveInterval\s+(0|9[0-9][1-9]|[1-9][0-9][0-9][0-9]+|1[6-9]m|[2-9][0-9]m|[1-9][0-9][0-9]+m)\b' /etc/ssh/sshd_config

Nothing should be returned

# grep -Ei '^\s*ClientAliveCountMax\s+([1-9]|[1-9][0-9]+)\b' /etc/ssh/sshd_config

Nothing should be returned
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameters according to site policy. This should include `ClientAliveInterval` between `1` and `600` and `ClientAliveCountMax` of `0`:

```
ClientAliveInterval 600

ClientAliveCountMax 0
```

#### Default Value

ClientAliveInterval 0

ClientAliveCountMax 3

#### References

1. https://man.openbsd.org/sshd_config

2. CCI-001133: The information system terminates the network connection associated with a communications session at the end of the session or after an organization-defined time period of inactivity

3. NIST SP 800-53 :: SC-10

4. NIST SP 800-53A :: SC-10.1 (ii)

5. NIST SP 800-53 Revision 4 :: SC-10

6. CCI-002361: The information system automatically terminates a user session after organization-defined conditions or trigger events requiring session disconnect

7. NIST SP 800-53 Revision 4 :: AC-12

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204587
Rule ID: SV-204587r603261_rule
STIG ID: RHEL-07-040320
Severity: CAT II

Vul ID: V-204589
Rule ID: SV-204589r603261_rule
STIG ID: RHEL-07-040340
Severity: CAT II
```

<a id="rec-5-3-20"></a>

### 5.3.20 Ensure SSH LoginGraceTime is set to one minute or less (Automated)

*PDF pages 756-757*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `LoginGraceTime` parameter specifies the time allowed for successful authentication to the SSH server. The longer the Grace period is the more open unauthenticated connections can exist. Like other session controls in this session the Grace Period should be limited to appropriate organizational limits to ensure the service is available for needed access.

#### Rationale

Setting the `LoginGraceTime` parameter to a low number will minimize the risk of successful brute force attacks to the SSH server. It will also limit the number of concurrent unauthenticated connections While the recommended setting is 60 seconds (1 Minute), set the number based on site policy.

#### Audit

Run the following command and verify that output `LoginGraceTime` is between `1` and `60` seconds or `1m`:

```
# sshd -T -C user=root -C host="$(hostname)" -C addr="$(grep $(hostname) /etc/hosts | awk '{print $1}')" | grep logingracetime

logingracetime 60
```

Run the following command and verify the output:

```
# grep -Ei '^\s*LoginGraceTime\s+(0|6[1-9]|[7-9][0-9]|[1-9][0-9][0-9]+|[^1]m)' /etc/ssh/sshd_config

Nothing should be returned
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
LoginGraceTime 60
```

#### Default Value

LoginGraceTime 2m

#### References

1. SSHD_CONFIG(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-5-3-21"></a>

### 5.3.21 Ensure SSH warning banner is configured (Automated)

*PDF pages 758-759*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `Banner` parameter specifies a file whose contents must be sent to the remote user before authentication is permitted. By default, no banner is displayed.

#### Rationale

Banners are used to warn connecting users of the particular site's policy regarding connection. Presenting a warning message prior to the normal user login may assist the prosecution of trespassers on the computer system.

#### Audit

Run the following command and verify that output matches:

```
# sshd -T -C user=root -C host="$(hostname)" -C addr="$(grep $(hostname) /etc/hosts | awk '{print $1}')" | grep banner

banner /etc/issue.net
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
Banner /etc/issue.net
```

#### References

1. SSHD_CONFIG(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-5-3-22"></a>

### 5.3.22 Ensure SSH PAM is enabled (Automated)

*PDF pages 760-761*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

UsePAM Enables the Pluggable Authentication Module interface. If set to “yes” this will enable PAM authentication using ChallengeResponseAuthentication and PasswordAuthentication in addition to PAM account and session module processing for all authentication types

#### Rationale

When usePAM is set to yes, PAM runs through account and session types properly. This is important if you want to restrict access to services based off of IP, time or other factors of the account. Additionally, you can make sure users inherit certain environment variables on login or disallow access to the server

#### Impact

If UsePAM is enabled, you will not be able to run sshd(5) as a non-root user.

#### Audit

Run the following command and verify that output matches:

```
# sshd -T -C user=root -C host="$(hostname)" -C addr="$(grep $(hostname) /etc/hosts | awk '{print $1}')" | grep -i usepam

usepam yes
```

Run the following command and verify the output:

```
# grep -Ei '^\s*UsePAM\s+no' /etc/ssh/sshd_config

Nothing should be returned
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
UsePAM yes
```

#### Default Value

usePAM yes

#### References

1. SSHD_CONFIG(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-5-3-23"></a>

### 5.3.23 Ensure SSH AllowTcpForwarding is disabled (Automated)

*PDF pages 762-764*

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

#### Description

SSH port forwarding is a mechanism in SSH for tunneling application ports from the client to the server, or servers to clients. It can be used for adding encryption to legacy applications, going through firewalls, and some system administrators and IT professionals use it for opening backdoors into the internal network from their home machines

#### Rationale

Leaving port forwarding enabled can expose the organization to security risks and back-doors.

SSH connections are protected with strong encryption. This makes their contents invisible to most deployed network monitoring and traffic filtering solutions. This invisibility carries considerable risk potential if it is used for malicious purposes such as data exfiltration. Cybercriminals or malware could exploit SSH to hide their unauthorized communications, or to exfiltrate stolen data from the target network

#### Impact

SSH tunnels are widely used in many corporate environments that employ mainframe systems as their application backends. In those environments the applications themselves may have very limited native support for security. By utilizing tunneling, compliance with SOX, HIPAA, PCI-DSS, and other standards can be achieved without having to modify the applications.

#### Audit

Run the following command and verify that output matches:

```
# sshd -T -C user=root -C host="$(hostname)" -C addr="$(grep $(hostname) /etc/hosts | awk '{print $1}')" | grep -i allowtcpforwarding

allowtcpforwarding no
```

Run the following command and verify the output:

```
# grep -Ei '^\s*AllowTcpForwarding\s+yes' /etc/ssh/sshd_config

Nothing should be returned
```

#### Remediation

Edit the /etc/ssh/sshd_config file to set the parameter as follows:

```
AllowTcpForwarding no
```

#### Default Value

AllowTcpForwarding yes

#### References

1. https://www.ssh.com/ssh/tunneling/example

2. SSHD_CONFIG(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |
| v7 | 13.5 Monitor and Detect Any Unauthorized Use of Encryption<br>Monitor all traffic leaving the organization and detect any unauthorized use of encryption. |  |  | ● |

<a id="rec-5-3-24"></a>

### 5.3.24 Ensure SSH MaxStartups is configured (Automated)

*PDF pages 765-766*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `MaxStartups` parameter specifies the maximum number of concurrent unauthenticated connections to the SSH daemon.

#### Rationale

To protect a system from denial of service due to a large number of pending authentication connection attempts, use the rate limiting function of MaxStartups to protect availability of sshd logins and prevent overwhelming the daemon.

#### Audit

Run the following command and verify that output `MaxStartups` is `10:30:60` or more restrictive:

```
# sshd -T -C user=root -C host="$(hostname)" -C addr="$(grep $(hostname) /etc/hosts | awk '{print $1}')" | grep -i maxstartups

maxstartups 10:30:60
```

Run the following command and verify the output:

```
# grep -Ei '^\s*maxstartups\s+(((1[1-9]|[1-9][0-9][0-9]+):([0-9]+):([0-9]+))|(([0-9]+):(3[1-9]|[4-9][0-9]|[1-9][0-9][0-9]+):([0-9]+))|(([0-9]+):([0-9]+):(6[1-9]|[7-9][0-9]|[1-9][0-9][0-9]+)))' /etc/ssh/sshd_config

Nothing should be returned
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
maxstartups 10:30:60
```

#### Default Value

MaxStartups 10:30:100

#### References

1. SSHD_CONFIG(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-5-3-25"></a>

### 5.3.25 Ensure SSH MaxSessions is limited (Automated)

*PDF pages 767-768*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `MaxSessions` parameter Specifies the maximum number of open sessions permitted per network connection.

#### Rationale

To protect a system from denial of service due to a large number of concurrent sessions, use the rate limiting function of MaxSessions to protect availability of sshd logins and prevent overwhelming the daemon.

#### Audit

Run the following command and verify that output `MaxSessions` is `10` or less:

```
# sshd -T -C user=root -C host="$(hostname)" -C addr="$(grep $(hostname) /etc/hosts | awk '{print $1}')" | grep -i maxsessions

maxsessions 10
```

Run the following command and verify the output:

```
grep -Ei '^\s*MaxSessions\s+(1[1-9]|[2-9][0-9]|[1-9][0-9][0-9]+)' /etc/ssh/sshd_config

Nothing should be returned
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
MaxSessions 10
```

#### Default Value

MaxSessions 10

#### References

1. SSHD_CONFIG(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-5-3-26"></a>

### 5.3.26 Ensure RSA rhosts authentication is not allowed (Automated)

*PDF pages 769-770*

> **Derived for automation** (not CIS text): systemctl restart: sshd.service; STIG RHEL-07-040330

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that the SSH daemon does not allow authentication using RSA rhosts authentication.

#### Rationale

Configuring this setting for the SSH daemon provides additional assurance that remote logon via SSH will require a password, even in the event of misconfiguration elsewhere.

#### Audit

Check the version of the operating system with the following command:

```
# cat /etc/redhat-release
```

If the release is 7.4 or newer this requirement is Not Applicable. If it is an older release follow the audit below. Verify the SSH daemon does not allow authentication using RSA rhosts authentication. To determine how the SSH daemon's `RhostsRSAAuthentication` option is set, run the following command:

```
# grep RhostsRSAAuthentication /etc/ssh/sshd_config

RhostsRSAAuthentication no
```

If the value is returned as `yes`, the returned line is commented out, or no output is returned, refer to the remediation procedure below.

#### Remediation

Configure the SSH daemon to not allow authentication using RSA rhosts authentication. Add the following line in `/etc/ssh/sshd_config`, or uncomment the line and set the value to `no`: Example: `vim /etc/ssh/sshd_config` Add, uncomment or update the following line:

```
RhostsRSAAuthentication no
```

The SSH service must be restarted for changes to take effect.

```
# systemctl restart sshd.service
```

#### References

1. CCI-000366: The organization implements the security configuration settings

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204588
Rule ID: SV-204588r603261_rule
STIG ID: RHEL-07-040330
Severity: CAT II
```

<a id="rec-5-3-27"></a>

### 5.3.27 Ensure Printlastlog is enabled (Automated)

*PDF pages 771-772*

> **Derived for automation** (not CIS text): systemctl restart: sshd.service; STIG RHEL-07-040360

#### Profile Applicability

  STIG

#### Description

The operating system must display the date and time of the last successful account logon upon an SSH logon.

#### Rationale

Providing users with feedback on when account accesses via SSH last occurred facilitates user recognition and reporting of unauthorized account use.

#### Audit

Verify SSH provides users with feedback on when account accesses last occurred. Check that `PrintLastLog` keyword in the sshd daemon configuration file is used and set to `yes` with the following command:

```
# grep -i printlastlog /etc/ssh/sshd_config

PrintLastLog yes
```

If the `PrintLastLog` keyword is set to `no`, is missing, or is commented out, refer to the remediation procedure below.

#### Remediation

Configure SSH to provide users with feedback on when account accesses last occurred by setting the required configuration options in `/etc/pam.d/sshd` or in the `sshd_config` file used by the system (`/etc/ssh/sshd_config` will be used in the example) (this file may be named differently or be in a different location if using a version of SSH that is provided by a third-party vendor). Modify the `PrintLastLog` line in `/etc/ssh/sshd_config` to match the following: Example: `vim /etc/ssh/sshd_config` Add, uncomment or update the following line:

```
PrintLastLog yes
```

The SSH service must be restarted for changes to `sshd_config` to take effect.

```
# systemctl restart sshd.service
```

#### References

1. CCI-000366: The organization implements the security configuration settings

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204591
Rule ID: SV-204591r603261_rule
STIG ID: RHEL-07-040360
Severity: CAT II
```

<a id="rec-5-3-28"></a>

### 5.3.28 Ensure SSH IgnoreUserKnownHosts is enabled (Automated)

*PDF pages 773-774*

> **Derived for automation** (not CIS text): systemctl restart: sshd.service; STIG RHEL-07-040380

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that the SSH daemon does not allow authentication using known hosts authentication.

#### Rationale

Configuring this setting for the SSH daemon provides additional assurance that remote logon via SSH will require a password, even in the event of misconfiguration elsewhere.

#### Audit

Verify the SSH daemon does not allow authentication using known hosts authentication. To determine how the SSH daemon's `IgnoreUserKnownHosts` option is set, run the following command:

```
# grep -i IgnoreUserKnownHosts /etc/ssh/sshd_config

IgnoreUserKnownHosts yes
```

If the value is returned as `no`, the returned line is commented out, or no output is returned, refer to the remediation procedure below.

#### Remediation

Configure the SSH daemon to not allow authentication using known hosts authentication. Add the following line in `/etc/ssh/sshd_config`, or uncomment the line and set the value to `yes`: Example: `vim /etc/ssh/sshd_config` Add, uncomment, or update the following line.

```
IgnoreUserKnownHosts yes
```

The SSH service must be restarted for changes to take effect.

```
# systemctl restart sshd.service
```

#### References

1. CCI-000366: The organization implements the security configuration settings

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204593
Rule ID: SV-204593r603261_rule
STIG ID: RHEL-07-040380
Severity: CAT II
```

<a id="rec-5-3-29"></a>

### 5.3.29 Ensure SSH Protocol is set to 2 (Automated)

*PDF pages 775-776*

> **Derived for automation** (not CIS text): STIG RHEL-07-040390

#### Profile Applicability

  STIG

#### Description

The Linux operating system must be configured so that the SSH daemon is configured to only use the SSHv2 protocol.

#### Rationale

SSHv1 is an insecure implementation of the SSH protocol and has many well-known vulnerability exploits. Exploits of the SSH daemon could provide immediate root access to the system.

Satisfies: SRG-OS-000074-GPOS-00042, SRG-OS-000480-GPOS-00227

#### Audit

Check the version of the operating system with the following command:

```
# cat /etc/redhat-release
```

**Note:** If the release is 7.4 or newer this requirement is Not Applicable. Verify the SSH daemon is configured to only use the SSHv2 protocol. Check that the SSH daemon is configured to only use the SSHv2 protocol with the following command:

```
# grep -i protocol /etc/ssh/sshd_config

Protocol 2
#Protocol 1,2
```

If any protocol line other than "Protocol 2" is uncommented, this is a finding

#### Remediation

Remove all Protocol lines that reference version "1" in "/etc/ssh/sshd_config" (this file may be named differently or be in a different location if using a version of SSH that is provided by a third-party vendor). The "Protocol" line must be as follows:

```
Protocol 2
```

The SSH service must be restarted for changes to take effect

#### References

1. CCI-000197: The information system, for password-based authentication, transmits only encrypted representations of passwords

2. NIST SP 800-53 :: IA-5 (1) (c)

3. NIST SP 800-53A :: IA-5 (1).1 (v)

4. NIST SP 800-53 Revision 4 :: IA-5 (1) (c)

5. CCI-000366: The organization implements the security configuration settings

6. NIST SP 800-53 :: CM-6 b

7. NIST SP 800-53A :: CM-6.1 (iv)

8. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 4.5 Use Multifactor Authentication For All Administrative Access<br>Use multi-factor authentication and encrypted channels for all administrative account access. |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |
| v6 | 3.4 Use Only Secure Channels For Remote System Administration<br>Perform all remote administration of servers, workstation, network devices, and similar equipment over secure channels. Protocols such as telnet, VNC, RDP, or others that do not actively support strong encryption should only be used if they are performed over a secondary encryption channel, such as SSL, TLS or IPSEC. |  |  |  |

#### Additional Information

This command not longer exists in newer versions of SSH. This check is still being included for systems that may be running an older version of SSH. As of openSSH version 7.4 this parameter will not cause an issue when included.

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204594
Rule ID: SV-204594r603261_rule
STIG ID: RHEL-07-040390
Severity: CAT I
```

<a id="rec-5-3-30"></a>

### 5.3.30 Ensure SSH does not permit GSSAPI (Automated)

*PDF pages 777-779*

> **Derived for automation** (not CIS text): systemctl restart: sshd.service; STIG RHEL-07-040430

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that the SSH daemon does not permit Generic Security Service Application Program Interface (GSSAPI) authentication unless needed.

#### Rationale

GSSAPI authentication is used to provide additional authentication mechanisms to applications. Allowing GSSAPI authentication through SSH exposes the system's GSSAPI to remote hosts, increasing the attack surface of the system. GSSAPI authentication must be disabled unless needed.

#### Audit

Verify the SSH daemon does not permit GSSAPI authentication unless approved. Check that the SSH daemon does not permit GSSAPI authentication with the following command:

```
# grep -i gssapiauth /etc/ssh/sshd_config

GSSAPIAuthentication no
```

If the `GSSAPIAuthentication` keyword is missing, is set to `yes` and is not documented with the Authorizing Official, or the returned line is commented out, refer to the remediation procedure below.

#### Remediation

Uncomment the `GSSAPIAuthentication` keyword in `/etc/ssh/sshd_config` (this file may be named differently or be in a different location if using a version of SSH that is provided by a third-party vendor) and set the value to `no`: Example: `vim /etc/ssh/sshd_config` Add, uncomment or update the following line:

```
GSSAPIAuthentication no
```

The SSH service must be restarted for changes to take effect.

```
# systemctl restart sshd.service
```

If GSSAPI authentication is required, it must be documented, to include the location of the configuration file.

#### References

1. CCI-000318: The organization audits and reviews activities associated with configuration controlled changes to the system

2. NIST SP 800-53 :: CM-3 e

3. NIST SP 800-53A :: CM-3.1 (v)

4. NIST SP 800-53 Revision 4 :: CM-3 f

5. CCI-000368: The organization documents any deviations from the established configuration settings for organization-defined information system components based on organization-defined operational requirements

6. NIST SP 800-53 :: CM-6 c

7. NIST SP 800-53A :: CM-6.1 (v)

8. NIST SP 800-53 Revision 4 :: CM-6 c

9. CCI-001812: The information system prohibits user installation of software without explicit privileged status

10. NIST SP 800-53 Revision 4 :: CM-11 (2)

11. CCI-001813: The information system enforces access restrictions

12. NIST SP 800-53 Revision 4 :: CM-5 (1)

13. CCI-001814: The Information system supports auditing of the enforcement actions

14. NIST SP 800-53 Revision 4 :: CM-5 (1)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204598
Rule ID: SV-204598r603261_rule
STIG ID: RHEL-07-040430
Severity: CAT II
```

<a id="rec-5-3-31"></a>

### 5.3.31 Ensure SSH does not permit Kerberos authentication (Automated)

*PDF pages 780-782*

> **Derived for automation** (not CIS text): systemctl restart: sshd.service; STIG RHEL-07-040440

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that the SSH daemon does not permit Kerberos authentication unless needed.

#### Rationale

Kerberos authentication for SSH is often implemented using Generic Security Service Application Program Interface (GSSAPI). If Kerberos is enabled through SSH, the SSH daemon provides a means of access to the system's Kerberos implementation. Vulnerabilities in the system's Kerberos implementation may then be subject to exploitation. To reduce the attack surface of the system, the Kerberos authentication mechanism within SSH must be disabled for systems not using this capability.

#### Audit

Verify the SSH daemon does not permit Kerberos to authenticate passwords unless approved. Check that the SSH daemon does not permit Kerberos to authenticate passwords with the following command:

```
# grep -i kerberosauth /etc/ssh/sshd_config

KerberosAuthentication no
```

If the `KerberosAuthentication` keyword is missing, or is set to `yes` and is not documented with the Authorizing Official, or the returned line is commented out, refer to the remediation procedure below.

#### Remediation

Uncomment the `KerberosAuthentication` keyword in `/etc/ssh/sshd_config` (this file may be named differently or be in a different location if using a version of SSH that is provided by a third-party vendor) and set the value to `no`: Example: `vim /etc/ssh/sshd_config` Add, uncomment or update the following line:

```
KerberosAuthentication no
```

The SSH service must be restarted for changes to take effect.

```
# systemctl restart sshd.service
```

If Kerberos authentication is required, it must be documented, to include the location of the configuration file.

#### References

1. CCI-000318: The organization audits and reviews activities associated with configuration controlled changes to the system

2. NIST SP 800-53 :: CM-3 e

3. NIST SP 800-53A :: CM-3.1 (v)

4. NIST SP 800-53 Revision 4 :: CM-3 f

5. CCI-000368: The organization documents any deviations from the established configuration settings for organization-defined information system components based on organization-defined operational requirements

6. NIST SP 800-53 :: CM-6 c

7. NIST SP 800-53A :: CM-6.1 (v)

8. NIST SP 800-53 Revision 4 :: CM-6 c

9. CCI-001812: The information system prohibits user installation of software without explicit privileged status

10. NIST SP 800-53 Revision 4 :: CM-11 (2)

11. CCI-001813: The information system enforces access restrictions

12. NIST SP 800-53 Revision 4 :: CM-5 (1)

13. CCI-001814: The Information system supports auditing of the enforcement actions

14. NIST SP 800-53 Revision 4 :: CM-5 (1)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204599
Rule ID: SV-204599r603261_rule
STIG ID: RHEL-07-040440
Severity: CAT II
```

<a id="rec-5-3-32"></a>

### 5.3.32 Ensure SSH performs checks of home directory configuration files (Automated)

*PDF pages 783-784*

> **Derived for automation** (not CIS text): systemctl restart: sshd.service; STIG RHEL-07-040450

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that the SSH daemon performs strict mode checking of home directory configuration files.

#### Rationale

If other users have access to modify user-specific SSH configuration files, they may be able to log on to the system as another user.

#### Audit

Verify the SSH daemon performs strict mode checking of home directory configuration files. The location of the `sshd_config` file may vary if a different daemon is in use. Inspect the `sshd_config` file with the following command:

```
# grep -i strictmodes /etc/ssh/sshd_config

StrictModes yes
```

If `StrictModes` is set to `no`, is missing, or the returned line is commented out, refer to the remediation procedure below.

#### Remediation

Uncomment the `StrictModes` keyword in `/etc/ssh/sshd_config` (this file may be named differently or be in a different location if using a version of SSH that is provided by a third-party vendor) and set the value to `yes`: Example: `vim /etc/ssh/sshd_config` Add, uncomment or update the following line:

```
StrictModes yes
```

The SSH service must be restarted for changes to take effect.

```
# systemctl restart sshd.service
```

#### References

1. CCI-000366: The organization implements the security configuration settings

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204600
Rule ID: SV-204600r603261_rule
STIG ID: RHEL-07-040450
Severity: CAT II
```

<a id="rec-5-3-33"></a>

### 5.3.33 Ensure SSH uses privilege separation (Automated)

*PDF pages 785-786*

> **Derived for automation** (not CIS text): systemctl restart: sshd.service; STIG RHEL-07-040460

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that the SSH daemon uses privilege separation.

#### Rationale

SSH daemon privilege separation causes the SSH process to drop root privileges when not needed, which would decrease the impact of software vulnerabilities in the unprivileged section.

#### Audit

Verify the SSH daemon performs privilege separation. Check that the SSH daemon performs privilege separation with the following command:

```
# grep -i usepriv /etc/ssh/sshd_config

UsePrivilegeSeparation sandbox
```

If the `UsePrivilegeSeparation` keyword is set to `no`, is missing, or the returned line is commented out, refer to the remediation procedure below.

#### Remediation

Uncomment the `UsePrivilegeSeparation` keyword in `/etc/ssh/sshd_config` (this file may be named differently or be in a different location if using a version of SSH that is provided by a third-party vendor) and set the value to `sandbox` or `yes`: Example: `vim /etc/ssh/sshd_config` Add, uncomment or update the following line:

```
UsePrivilegeSeparation sandbox
```

The SSH service must be restarted for changes to take effect.

```
# systemctl restart sshd.service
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

Vul ID: V-204601
Rule ID: SV-204601r603261_rule
STIG ID: RHEL-07-040460

Severity: CAT II
```

<a id="rec-5-3-34"></a>

### 5.3.34 Ensure SSH compressions setting is delayed (Automated)

*PDF pages 787-788*

> **Derived for automation** (not CIS text): systemctl restart: sshd.service; STIG RHEL-07-040470

#### Profile Applicability

  STIG

#### Description

Teh operating system must be configured so that the SSH daemon does not allow compression or only allows compression after successful authentication.

#### Rationale

If compression is allowed in an SSH connection prior to authentication, vulnerabilities in the compression software could result in compromise of the system from an unauthenticated connection, potentially with root privileges.

#### Audit

Verify the SSH daemon performs compression after a user successfully authenticates. Check that the SSH daemon performs compression after a user successfully authenticates with the following command:

```
# grep -i compression /etc/ssh/sshd_config

Compression delayed
```

If the `Compression` keyword is set to `yes`, is missing, or the returned line is commented out, refer to the remediation procedure below.

#### Remediation

Uncomment the `Compression` keyword in `/etc/ssh/sshd_config` (this file may be named differently or be in a different location if using a version of SSH that is provided by a third-party vendor) on the system and set the value to `delayed` or `no`: Example: `vim /etc/ssh/sshd_config` Add, uncomment or update the following line:

```
Compression no
```

The SSH service must be restarted for changes to take effect.

```
# systemctl restart sshd.service
```

#### References

1. CCI-000366: The organization implements the security configuration settings

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204602
Rule ID: SV-204602r603261_rule
STIG ID: RHEL-07-040470
Severity: CAT II
```

<a id="rec-5-3-35"></a>

### 5.3.35 Ensure SSH X11UseLocalhost is enabled (Automated)

*PDF pages 789-790*

> **Derived for automation** (not CIS text): STIG RHEL-07-040711

#### Profile Applicability

  STIG

#### Description

The Linux operating system SSH daemon must prevent remote hosts from connecting to the proxy display

#### Rationale

When X11 forwarding is enabled, there may be additional exposure to the server and client displays if the sshd proxy display is configured to listen on the wildcard address. By default, sshd binds the forwarding server to the loopback address and sets the hostname part of the DIPSLAY environment variable to localhost. This prevents remote hosts from connecting to the proxy display.

#### Audit

Verify the SSH daemon prevents remote hosts from connecting to the proxy display. Check the SSH X11UseLocalhost setting with the following command:

```
# grep -i x11uselocalhost /etc/ssh/sshd_config

X11UseLocalhost yes
```

If the "X11UseLocalhost" keyword is set to "no", is missing, or is commented out, this is a finding.

#### Remediation

Configure the SSH daemon to prevent remote hosts from connecting to the proxy display. Edit the "/etc/ssh/sshd_config" file to uncomment or add the line for the "X11UseLocalhost" keyword and set its value to "yes" (this file may be named differently or be in a different location if using a version of SSH that is provided by a third-party vendor):

```
X11UseLocalhost yes
```

#### References

1. CCI-000366: The organization implements the security configuration settings

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-233307
Rule ID: SV-233307r603301_rule
STIG ID: RHEL-07-040711
Severity: CAT II
```

<a id="rec-5-3-36"></a>

### 5.3.36 Ensure no ".shosts" files exist on the system (Manual)

*PDF pages 791-792*

> **Derived for automation** (not CIS text): STIG RHEL-07-040540

#### Profile Applicability

  STIG

#### Description

The operating system must not contain .shosts files.

#### Rationale

The .shosts files are used to configure host-based authentication for individual users or the system via SSH. Host-based authentication is not sufficient for preventing unauthorized access to the system, as it does not require interactive identification and authentication of a connection request, or for the use of two-factor authentication.

#### Audit

Verify there are no `.shosts` files on the system. Check the system for the existence of these files with the following command:

```
# find / -name '*.shosts'
```

If any `.shosts` files are found on the system, refer to the remediation procedure below.

#### Remediation

Remove any found `.shosts` files from the system. Refer to the list found in the Audit section and apply the path to the file in the example below:

```
# rm /[path]/[to]/[file]/.shosts
```

#### References

1. CCI-000366: The organization implements the security configuration settings

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204606
Rule ID: SV-204606r603261_rule
STIG ID: RHEL-07-040540
Severity: CAT I
```

<a id="rec-5-3-37"></a>

### 5.3.37 Ensure no "shosts.equiv" files exist on the system (Manual)

*PDF pages 793-794*

> **Derived for automation** (not CIS text): STIG RHEL-07-040550

#### Profile Applicability

  STIG

#### Description

The operating system must not contain shosts.equiv files.

#### Rationale

The shosts.equiv files are used to configure host-based authentication for the system via SSH. Host-based authentication is not sufficient for preventing unauthorized access to the system, as it does not require interactive identification and authentication of a connection request, or for the use of two-factor authentication.

#### Audit

Verify there are no `shosts.equiv` files on the system. Check the system for the existence of these files with the following command:

```
# find / -name shosts.equiv
```

If any `shosts.equiv` files are found on the system, refer to the remediation below.

#### Remediation

Remove any found `shosts.equiv` files from the system. Refer to the list found in the Audit section and apply the path to the file in the example below:

```
# rm /[path]/[to]/[file]/shosts.equiv
```

#### References

1. CCI-000366: The organization implements the security configuration settings

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204607
Rule ID: SV-204607r603261_rule
STIG ID: RHEL-07-040550
Severity: CAT I
```

## 5.4 Configure PAM

PAM (Pluggable Authentication Modules) is a service that implements modular authentication modules on UNIX systems. PAM is implemented as a set of shared objects that are loaded and executed when a program needs to authenticate a user. Files for PAM are typically located in the `/etc/pam.d` directory. PAM must be carefully configured to secure system authentication. While this section covers some of PAM, please consult other PAM resources to fully understand the configuration capabilities.

<a id="rec-5-4-1"></a>

### 5.4.1 Ensure password creation requirements are configured (Automated)

*PDF pages 796-799*

> **Derived for automation** (not CIS text): STIG RHEL-07-010119

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

#### Description

The `pam_pwquality.so` module checks the strength of passwords. It performs checks such as making sure a password is not a dictionary word, it is a certain length, contains a mix of characters (e.g. alphabet, numeric, other) and more. The following are definitions of the `pam_pwquality.so` options.

The following options are set in the `/etc/security/pwquality.conf` file:

Password Length:  `minlen = 14` - password must be 14 characters or more

Password complexity:  `minclass = 4` - The minimum number of required classes of characters for the new password (digits, uppercase, lowercase, others) OR  `dcredit = -1` - provide at least one digit  `ucredit = -1` - provide at least one uppercase character  `ocredit = -1` - provide at least one special character  `lcredit = -1` - provide at least one lowercase character

The following is set in the `/etc/pam.d/password-auth` and `/etc/pam.d/system-auth` files  `try_first_pass` - retrieve the password from a previous stacked PAM module. If not available, then prompt the user for a password.  `retry=3` - Allow 3 tries before sending back a failure.

The settings shown above are one possible policy. Alter these values to conform to your own organization's password policies.

Notes:  Settings in `/etc/security/pwquality.conf` must use spaces around the `=` symbol.  Additional modules options may be set in the `/etc/pam.d/password-auth` and `/etc/pam.d/system-auth` files

#### Rationale

Strong passwords and limited attempts before locking an account protect systems from being hacked through brute force methods.

#### Audit

Verify password creation requirements conform to organization policy. Run the following command to verify the minimum password length is 14 or more characters.

```
# grep '^\s*minlen\s*' /etc/security/pwquality.conf

minlen = 14
```

Run one of the following commands to verify the required password complexity:

```
# grep '^\s*minclass\s*' /etc/security/pwquality.conf

minclass = 4
```

OR

```
# grep -E '^\s*[duol]credit\s*' /etc/security/pwquality.conf

dcredit = -1
ucredit = -1
lcredit = -1
ocredit = -1
```

Run the following commands to verify the files: `/etc/pam.d/password-auth` and `/etc/pam.d/system-auth` include `try_first_pass` and `retry=3` on the `password` `requisite pam_pwquality.so` line.

```
# grep -P '^\s*password\s+(?:requisite|required)\s+pam_pwquality\.so\s+(?:\S+\s+)*(?!\2)(retry=[1-3]|try_first_pass)\s+(?:\S+\s+)*(?!\1)(retry=[1-3]|try_first_pass)\s*(?:\s+\S+\s*)*(?:\s+#.*)?$' /etc/pam.d/password-auth

password    requisite     pam_pwquality.so try_first_pass retry=3
# grep -P '^\s*password\s+(?:requisite|required)\s+pam_pwquality\.so\s+(?:\S+\s+)*(?!\2)(retry=[1-3]|try_first_pass)\s+(?:\S+\s+)*(?!\1)(retry=[1-3]|try_first_pass)\s*(?:\s+\S+\s*)*(?:\s+#.*)?$' /etc/pam.d/system-auth

password    requisite     pam_pwquality.so try_first_pass retry=3
```

#### Remediation

Edit the file `/etc/security/pwquality.conf` and add or modify the following line for password length to conform to site policy

```
minlen = 14
```

Edit the file `/etc/security/pwquality.conf` and add or modify the following line for password complexity to conform to site policy

```
minclass = 4
```

OR

```
dcredit = -1
ucredit = -1
ocredit = -1
lcredit = -1
```

Edit the `/etc/pam.d/password-auth` and `/etc/pam.d/system-auth` files to include the appropriate options for `pam_pwquality.so` and to conform to site policy:

```
password requisite pam_pwquality.so try_first_pass retry=3
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14- character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204406
Rule ID: SV-204406r603261_rule
STIG ID: RHEL-07-010119
Severity: CAT II

Vul ID: V-204407
Rule ID: SV-204407r603261_rule
STIG ID: RHEL-07-010120
Severity: CAT II

Vul ID: V-204408
Rule ID: SV-204408r603261_rule
STIG ID: RHEL-07-010130
Severity: CAT II

Vul ID: V-204409
Rule ID: SV-204409r603261_rule
STIG ID: RHEL-07-010140
Severity: CAT II


Vul ID: V-204410
Rule ID: SV-204410r603261_rule
STIG ID: RHEL-07-010150
Severity: CAT II
```

<a id="rec-5-4-2"></a>

### 5.4.2 Ensure lockout for failed password attempts is configured (Automated)

*PDF pages 800-804*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Lock out users after n unsuccessful consecutive login attempts.

These settings are commonly configured with the `pam_faillock.so` module. Some environments may continue using the `pam_tally2.so` module, where this older method may simplify automation in mixed environments.

Set the lockout number in `deny=` to the policy in effect at your site.

`unlock_time=_n_` is the number of seconds the account remains locked after the number of attempts configured in `deny=_n_` has been met.

Notes:

 Additional module options may be set, recommendation only covers those listed here.  When modifying authentication configuration using the authconfig utility, the system-auth and password-auth files are overwritten with the settings from the authconfig utility. This can be avoided by creating symbolic links in place of the configuration files, which authconfig recognizes and does not overwrite. These symbolic links are the default for Fedora 19 derived distributions.  Use of the "audit" keyword may log credentials in the case of user error during authentication. This risk should be evaluated in the context of the site policies of your organization.  If a user has been locked out because they have reached the maximum consecutive failure count defined by `deny=` in the `pam_faillock.so` or the `pam_tally2.so` module, the user can be unlocked by issuing following commands. This command sets the failed count to 0, effectively unlocking the user. `o` If `pam_faillock.so` is used:

```
o
   # faillock --user <username> --reset
```

`o` If `pam_tally2.so` is used:

```
o
   # pam_tally2 -u <username> --reset
```

#### Rationale

Locking out user IDs after n unsuccessful consecutive login attempts mitigates brute force password attacks against your systems.

#### Audit

Verify password lockouts are configured. Ensure that the `deny=_n_` follows local site policy. This should not exceed `deny=5`. If `pam_failock.so` is used: Run the following commands:

```
# grep -E '^\s*auth\s+\S+\s+pam_(faillock|unix)\.so' /etc/pam.d/system-auth /etc/pam.d/password-auth
```

Verify the output includes the following lines:

```
/etc/pam.d/system-auth:auth        required      pam_faillock.so preauth silent audit deny=5 unlock_time=900
/etc/pam.d/system-auth:auth        sufficient    pam_unix.so nullok try_first_pass
/etc/pam.d/system-auth:auth        [default=die] pam_faillock.so authfail audit deny=5 unlock_time=900
/etc/pam.d/password-auth:auth        required      pam_faillock.so preauth silent audit deny=5 unlock_time=900
/etc/pam.d/password-auth:auth        sufficient    pam_unix.so nullok try_first_pass
/etc/pam.d/password-auth:auth        [default=die] pam_faillock.so authfail audit deny=5 unlock_time=900
# grep -E '^\s*account\s+required\s+pam_faillock.so\s*' /etc/pam.d/system-auth /etc/pam.d/password-auth
```

Verify the output includes the following lines:

```
/etc/pam.d/system-auth:account     required      pam_faillock.so /etc/pam.d/password-auth:account     required      pam_faillock.so
```

OR If `pam_tally2.so` is used: Run the following commands:

```
# grep -E '^\s*auth\s+\S+\s+pam_(tally2|unix)\.so' /etc/pam.d/system-auth /etc/pam.d/password-auth
```

Verify the output includes the following lines:

```
/etc/pam.d/system-auth:auth        required      pam_tally2.so deny=5 onerr=fail unlock_time=900
/etc/pam.d/system-auth:auth        sufficient    pam_unix.so nullok try_first_pass
/etc/pam.d/password-auth:auth        required      pam_tally2.so deny=5 onerr=fail unlock_time=900
/etc/pam.d/password-auth:auth        sufficient    pam_unix.so nullok try_first_pass
# grep -E '^\s*account\s+required\s+pam_tally2.so\s*' /etc/pam.d/system-auth /etc/pam.d/password-auth
```

Verify the output includes the following lines:

```
/etc/pam.d/system-auth:account     required      pam_tally2.so /etc/pam.d/password-auth:account     required      pam_tally2.so
```

#### Remediation

Edit the files `/etc/pam.d/system-auth` and `/etc/pam.d/password-auth` and add the following lines: Modify the `deny=` and `unlock_time=` parameters to conform to local site policy, Not to be greater than `deny=5` To use `pam_faillock.so` module, add the following lines to the `auth` section:

```
auth        required      pam_faillock.so preauth silent audit deny=5 unlock_time=900
auth        [default=die] pam_faillock.so authfail audit deny=5 unlock_time=900
```

The `auth` sections should look similar to the following example: Note: The ordering on the lines in the auth section is important. The `preauth` line needs to below the line `auth required pam_env.so` and above all password validation lines. The `authfail` line needs to be after all password validation lines such as `pam_sss.so`. Incorrect order can cause you to be locked out of the system Example:

```
auth        required      pam_env.so
auth        required      pam_faillock.so preauth silent audit deny=5 unlock_time=900 # <- Under "auth required pam_env.so"
auth        sufficient    pam_unix.so nullok try_first_pass
auth        [default=die] pam_faillock.so authfail audit deny=5 unlock_time=900 # <- Last auth line before "auth requisite pam_succeed_if.so"
auth        requisite     pam_succeed_if.so uid >= 1000 quiet_success
auth        required      pam_deny.so
```

Add the following line to the `account` section:

```
account     required      pam_faillock.so
```

Example:

```
account     required     pam_faillock.so
account     required     pam_unix.so
account     sufficient   pam_localuser.so
account     sufficient   pam_pam_succeed_if.so uid < 1000 quiet
account     required     pam_permit.so
```

OR To use the `pam_tally2.so` module, add the following line to the `auth` section:

```
auth        required      pam_tally2.so deny=5 onerr=fail unlock_time=900
```

The `auth` sections should look similar to the following example: Note: The ordering on the lines in the auth section is important. the additional line needs to below the line `auth required pam_env.so` and above all password validation lines. Example:

```
auth        required      pam_env.so
auth        required      pam_tally2.so deny=5 onerr=fail unlock_time=900 # <- Under "auth required pam_env.so"
auth        sufficient    pam_unix.so nullok try_first_pass
auth        requisite     pam_succeed_if.so uid >= 1000 quiet_success
auth        required      pam_deny.so
```

Add the following line to the `account` section:

```
account     required      pam_tally2.so
```

Example:

```
account     required     pam_tally2.so
account     required     pam_unix.so
account     sufficient   pam_localuser.so
account     sufficient   pam_pam_succeed_if.so uid < 1000 quiet
account     required     pam_permit.so
```

#### References

1. https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/7/html/security_guide

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 16.7 Establish Process for Revoking Access<br>Establish and follow an automated process for revoking system access by disabling accounts immediately upon termination or change of responsibilities of an employee or contractor . Disabling these accounts, instead of deleting accounts, allows preservation of audit trails. |  | ● | ● |

<a id="rec-5-4-3"></a>

### 5.4.3 Ensure password hashing algorithm is SHA-512 (Automated)

*PDF pages 805-806*

> **Derived for automation** (not CIS text): STIG RHEL-07-010200

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

#### Description

The commands below change password encryption from `md5` to `sha512` (a much stronger hashing algorithm). All existing accounts will need to perform a password change to upgrade the stored hashes to the new algorithm.

**Note:**

 These changes only apply to accounts configured on the local system.  Additional module options may be set, recommendation only covers those listed here.

#### Rationale

The SHA-512 algorithm provides much stronger hashing than MD5, thus providing additional protection to the system by increasing the level of effort for an attacker to successfully determine passwords.

#### Audit

Run the following command to verify the sha512 option is included:

```
# grep -P '^\h*password\h+(sufficient|requisite|required)\h+pam_unix\.so\h+([^#\n\r]+)?sha512(\h+.*)?$' /etc/pam.d/system-auth /etc/pam.d/password-auth

/etc/pam.d/system-auth:password    sufficient    pam_unix.so sha512 shadow nullok try_first_pass use_authtok
/etc/pam.d/password-auth:password    sufficient    pam_unix.so sha512 shadow nullok try_first_pass use_authtok
```

#### Remediation

Edit the `/etc/pam.d/password-auth` and `/etc/pam.d/system-auth` files to include `sha512` option and remove the `md5` option for `pam_unix.so`:

```
password sufficient pam_unix.so sha512
```

**Note:**

 Any system accounts that need to be expired should be carefully done separately by the system administrator to prevent any potential problems.  If it is determined that the password algorithm being used is not SHA-512, once it is changed, it is recommended that all user ID's be immediately expired and forced to change their passwords on next login, In accordance with local site policies.  To accomplish this, the following command can be used. `o` This command intentionally does not effect the root account. **The root** **account's password will also need to be changed.**

```
# awk -F: '( $3<'"$(awk '/^\s*UID_MIN/{print $2}' /etc/login.defs)"' && $1 !~ /^(nfs)?nobody$/ && $1 != "root" ) { print $1 }' /etc/passwd | xargs -n 1 chage -d 0
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.11 Encrypt Sensitive Data at Rest<br>Encrypt sensitive data at rest on servers, applications, and databases containing sensitive data. Storage-layer encryption, also known as server-side encryption, meets the minimum requirement of this Safeguard. Additional encryption methods may include application-layer encryption, also known as client-side encryption, where access to the data storage device(s) does not permit access to the plain-text data. |  | ● | ● |
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204415
Rule ID: SV-204415r603261_rule
STIG ID: RHEL-07-010200
Severity: CAT II
```

<a id="rec-5-4-4"></a>

### 5.4.4 Ensure password reuse is limited (Automated)

*PDF pages 807-808*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `/etc/security/opasswd` file stores the users' old passwords and can be checked to ensure that users are not recycling recent passwords.

**Note:** Additional module options may be set, recommendation only covers those listed here.

#### Rationale

Forcing users not to reuse their past 5 passwords make it less likely that an attacker will be able to guess the password.

#### Audit

Verify remembered password history follows local site policy, not to be less than `5`. If `pam_pwhistory.so` is used: Run the following command:

```
# grep -P '^\s*password\s+(requisite|required)\s+pam_pwhistory\.so\s+([^#]+\s+)*remember=([5-9]|[1-9][0-9]+)\b' /etc/pam.d/system-auth /etc/pam.d/password-auth

/etc/pam.d/system-auth:password    required      pam_pwhistory.so remember=5 /etc/pam.d/password-auth:password    required      pam_pwhistory.so remember=5
```

**OR** If `pam_unix.so` is used: Run the following command:

```
# grep -P '^\s*password\s+(sufficient|requisite|required)\s+pam_unix\.so\s+([^#]+\s+)*remember=([5-9]|[1-9][0-9]+)\b' /etc/pam.d/system-auth /etc/pam.d/password-auth

/etc/pam.d/system-auth:password    sufficient      pam_unix.so remember=5 /etc/pam.d/password-auth:password    sufficient      pam_unix.so remember=5
```

#### Remediation

Edit **both** the `/etc/pam.d/password-auth` and `/etc/pam.d/system-auth` files to include the remember option and conform to site policy as shown: **Note:** Add or modify the line containing the `pam_pwhistory.so` **after the first occurrence of**

`password requisite`**:**

```
password    required      pam_pwhistory.so remember=5
```

Example: (**Second line is modified**)

```
password    requisite     pam_pwquality.so try_first_pass local_users_only authtok_type=
password    required      pam_pwhistory.so use_authtok remember=5 retry=3 password    sufficient    pam_unix.so sha512 shadow nullok try_first_pass use_authtok
password    required      pam_deny.so
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14- character password for accounts not using MFA. | ● | ● | ● |
| v7 | 16 Account Monitoring and Control<br>Account Monitoring and Control |  |  |  |

#### Additional Information

 This setting only applies to local accounts.  This option is configured with the remember=n module option in `/etc/pam.d/system-auth` and `/etc/pam.d/password-auth`  This option can be set with either **one** of the two following modules:

```
o
```

`pam_pwhistory.so` - This is the newer recommended method included in the remediation section.

```
o
```

`pam_unix.so` - This is the older method, and is included in the audit to account for legacy configurations.

<a id="rec-5-4-5"></a>

### 5.4.5 Ensure system-auth is used when changing passwords (Automated)

*PDF pages 809-810*

> **Derived for automation** (not CIS text): STIG RHEL-07-010118

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that `/etc/pam.d/passwd` implements `/etc/pam.d/system-auth` when changing passwords.

#### Rationale

Pluggable authentication modules `(PAM)` allow for a modular approach to integrating authentication methods. `PAM` operates in a top-down processing model and if the modules are not listed in the correct order, an important security function could be bypassed if stack entries are not centralized.

#### Audit

Verify that `/etc/pam.d/passwd` is configured to use `/etc/pam.d/system-auth` when changing passwords:

```
# cat /etc/pam.d/passwd | grep -i substack | grep -i system-auth

password substack system-auth
```

If no results are returned, or the line is commented out, refer to the remediation procedure below.

#### Remediation

Configure `PAM` to utilize `/etc/pam.d/system-auth` when changing passwords. Add the following line to `/etc/pam.d/passwd` (or modify the line to have the required value): Example: `vim /etc/pam.d/passwd` Add, uncomment or update the following line:

```
password substack system-auth
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14- character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204405
Rule ID: SV-204405r603261_rule
STIG ID: RHEL-07-010118
Severity: CAT II
```

<a id="rec-5-4-6"></a>

### 5.4.6 Ensure no accounts are configured with blank or null passwords (Automated)

*PDF pages 811-812*

> **Derived for automation** (not CIS text): STIG RHEL-07-010290

#### Profile Applicability

  STIG

#### Description

The operating system must not have accounts configured with `blank` or `null` passwords.

#### Rationale

If an account has an `blank` password, anyone could log on and run commands with the privileges of that account. Accounts with 'blank' passwords should never be used in operational environments.

#### Audit

To verify that null passwords cannot be used, run the following command:

```
# grep nullok /etc/pam.d/system-auth /etc/pam.d/password-auth
```

If this produces any output, it may be possible to log on with accounts with empty passwords. If null passwords can be used, this is a finding.

#### Remediation

If an account is configured for password authentication but does not have an assigned password, it may be possible to log on to the account without authenticating. Remove any instances of the "nullok" option in "/etc/pam.d/system-auth" and "/etc/pam.d/password-auth" to prevent logons with empty passwords. **Note:** Manual changes to the listed files may be overwritten by the "authconfig" program. The "authconfig" program should not be used to update the configurations listed in this requirement.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14- character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204424
Rule ID: SV-204424r603261_rule
STIG ID: RHEL-07-010290
Severity: CAT I
```

<a id="rec-5-4-7"></a>

### 5.4.7 Ensure minimum and maximum requirements are set for password changes (Automated)

*PDF pages 813-816*

> **Derived for automation** (not CIS text): STIG RHEL-07-010160

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that when passwords are changed a minimum of `8` of the total number of characters must be changed and a minimum of `4` character classes must be changed. The operating system must also be configured so that when passwords are changed the number of repeating consecutive characters must not be more than `3` characters and the number of repeating characters of the same character class must not be more than `4` characters. The operating system must be configured so that passwords are a minimum of `15` characters in length.

#### Rationale

Use of a complex password helps to increase the time and resources required to compromise the password. Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks.

Password complexity is one factor of several that determines how long it takes to crack a password. The more complex the password, the greater the number of possible combinations that need to be tested before the password is compromised.

#### Impact

Consult your documentation for the appropriate PAM file and module. Additional module options may be set, recommendation requirements only cover including try_first_pass and minlen set to 14 or more. Settings in /etc/security/pwquality.conf must use spaces around the = symbol.

#### Audit

The `difok` option sets the number of characters in a password that must not be present in the old password. The `minclass` option sets the minimum number of required classes of characters for the new password `(digits, upper-case, lower-case, others)`. The `maxrepeat` option sets the maximum number of allowed same consecutive characters in a new password. The `maxclassrepeat` option sets the maximum number of allowed same consecutive characters in the same class in the new password. The `minlen` option sets the minimum number of characters in a new password. Check for the value of the `difok` option in `/etc/security/pwquality.conf` with the following command:

```
# grep difok /etc/security/pwquality.conf

difok = 8
```

Check for the value of the `minclass` option in `/etc/security/pwquality.conf` with the following command:

```
# grep minclass /etc/security/pwquality.conf

minclass = 4
```

Check for the value of the `maxrepeat` option in `/etc/security/pwquality.conf` with the following command:

```
# grep maxrepeat /etc/security/pwquality.conf

maxrepeat = 3
```

Check for the value of the `maxclassrepeat` option in `/etc/security/pwquality.conf` with the following command:

```
# grep maxclassrepeat /etc/security/pwquality.conf

maxclassrepeat = 4
```

Check for the value of the `minlen` option in `/etc/security/pwquality.conf` with the following command:

```
# grep minlen /etc/security/pwquality.conf

minlen = 15
```

If the value of `difok` is set to less than `8` and/or `minclass` is set to less than `4`, and/or the value of `maxrepeat` is set to more than `3`, and/or the value of `maxclassrepeat` is set to more than `4`, and/or it does not return a `minlen` value of `15` or greater, please refer to the remediation procedure below.

#### Remediation

Configure the operating system to require the change of at least `8` of the total number of characters when passwords are changed by setting the `difok` option and the `minclass` option and the `maxrepeat` option and the `maxclassrepeat` and the `minlen` option as defined below. Add the following lines to `/etc/security/pwquality.conf` (or modify the line to have the required value): Example: `vim /etc/security/pwquality.conf`

```
difok = 8
minclass = 4
maxrepeat = 3
maxclassrepeat = 4
minlen = 15
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14- character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204411
Rule ID: SV-204411r603261_rule
STIG ID: RHEL-07-010160

Severity: CAT II

Vul ID: V-204412
Rule ID: SV-204412r603261_rule
STIG ID: RHEL-07-010170
Severity: CAT II

Vul ID: V-204413
Rule ID: SV-204413r603261_rule
STIG ID: RHEL-07-010180
Severity: CAT II

Vul ID: V-204414
Rule ID: SV-204414r603261_rule
STIG ID: RHEL-07-010190
Severity: CAT II

Vul ID: V-204423
Rule ID: SV-204423r603261_rule
STIG ID: RHEL-07-010280

Severity: CAT II
```

<a id="rec-5-4-8"></a>

### 5.4.8 Ensure date and time of last successful logon (Automated)

*PDF pages 817-818*

> **Derived for automation** (not CIS text): STIG RHEL-07-040530

#### Profile Applicability

  STIG

#### Description

The operating system must display the `date` and `time` of the last successful account logon upon logon.

#### Rationale

Providing users with feedback on when account accesses last occurred facilitates user recognition and reporting of unauthorized account use.

#### Audit

Verify users are provided with feedback on when account accesses last occurred. Check that `pam_lastlog` is used and not silent with the following command:

```
# grep pam_lastlog /etc/pam.d/postlogin

session required pam_lastlog.so showfailed
```

If `pam_lastlog` is missing from `/etc/pam.d/postlogin` file, or the silent option is present, refer to the remediation procedure below.

#### Remediation

Configure the operating system to provide users with feedback on when account accesses last occurred by setting the required configuration options in `/etc/pam.d/postlogin`. Example: `vim /etc/pam.d/postlogin` Add the following line to the top of the file:

```
session required pam_lastlog.so showfailed
```

#### References

1. CCI-000366: The organization implements the security configuration settings

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204605
Rule ID: SV-204605r603261_rule
STIG ID: RHEL-07-040530
Severity: CAT III
```

<a id="rec-5-4-9"></a>

### 5.4.9 Ensure multifactor authentication for access to privileged accounts (Automated)

*PDF pages 819-821*

> **Derived for automation** (not CIS text): STIG RHEL-07-041002

#### Profile Applicability

  STIG

#### Description

The operating system must implement multifactor authentication for access to privileged accounts via pluggable authentication modules `(PAM)`.

#### Rationale

Using an authentication device, such as a CAC or token that is separate from the information system, ensures that even if the information system is compromised, that compromise will not affect credentials stored on the authentication device.

Multifactor solutions that require devices separate from information systems gaining access include, for example, hardware tokens providing time-based or challenge-response authenticators and smart cards such as the U.S. Government Personal Identity Verification card and the DoD Common Access Card.

A privileged account is defined as an information system account with authorizations of a privileged user.

Remote access is access to DoD nonpublic information systems by an authorized user (or an information system) communicating through an external, non-organization-controlled network. Remote access methods include, for example, dial-up, broadband, and wireless.

This requirement only applies to components where this is specific to the function of the device or has the concept of an organizational user (e.g., VPN, proxy capability). This does not apply to authentication for the purpose of configuring the device itself (management).

#### Audit

Verify the operating system implements multifactor authentication for remote access to privileged accounts via pluggable authentication modules `(PAM)`. Check the `/etc/sssd/sssd.conf` file for the authentication services that are being used with the following command:

```
# grep services /etc/sssd/sssd.conf /etc/sssd/conf.d/*.conf

services = nss, pam
```

If the `pam` service is not present on all `services` lines, refer to the remediation procedure below.

#### Remediation

Configure the operating system to implement multifactor authentication for remote access to privileged accounts via `PAM`. Modify all of the services lines in `/etc/sssd/sssd.conf` or in configuration files found under `/etc/sssd/conf.d` to include `pam`. Example: `vim /etc/sssd/sssd.conf` Add `pam` to the service line as shown here:

```
services = nss, pam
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

Vul ID: V-204632
Rule ID: SV-204632r603261_rule
STIG ID: RHEL-07-041002
Severity: CAT II
```

<a id="rec-5-4-10"></a>

### 5.4.10 Ensure certificate status checking for PKI authentication (Automated)

*PDF pages 822-824*

> **Derived for automation** (not CIS text): STIG RHEL-07-041003

#### Profile Applicability

  STIG

#### Description

The operating system must implement certificate status checking for `PKI authentication`.

#### Rationale

Using an authentication device, such as a CAC or token that is separate from the information system, ensures that even if the information system is compromised, that compromise will not affect credentials stored on the authentication device.

Multifactor solutions that require devices separate from information systems gaining access include, for example, hardware tokens providing time-based or challenge-response authenticators and smart cards such as the U.S. Government Personal Identity Verification card and the DoD Common Access Card.

A privileged account is defined as an information system account with authorizations of a privileged user.

Remote access is access to DoD nonpublic information systems by an authorized user (or an information system) communicating through an external, non-organization-controlled network. Remote access methods include, for example, dial-up, broadband, and wireless.

This requirement only applies to components where this is specific to the function of the device or has the concept of an organizational user (e.g., VPN, proxy capability). This does not apply to authentication for the purpose of configuring the device itself (management).

#### Audit

Verify the operating system implements certificate status checking for `PKI` `authentication`. Check to see if Online Certificate Status Protocol `(OCSP)` is enabled on the system with the following command:

```
# grep cert_policy /etc/pam_pkcs11/pam_pkcs11.conf | grep -v "^#"

cert_policy = ca, ocsp_on, signature;
cert_policy = ca, ocsp_on, signature;
cert_policy = ca, ocsp_on, signature;
```

There should be at least `3` lines returned. If `ocsp_on` is not present in all uncommented `cert_policy` lines in `/etc/pam_pkcs11/pam_pkcs11.conf`, refer to the remediation procedure below.

#### Remediation

Configure the operating system to do certificate status checking for `PKI authentication`. Modify all of the `cert_policy` lines in `/etc/pam_pkcs11/pam_pkcs11.conf` to include `ocsp_on`. Note: Make sure there is a minimum of `3` cert_policy lines. Example: `vim /etc/pam_pkcs11/pam_pkcs11.conf` Add, uncomment or update the `cert_policy` lines to inlcude `ocsp_on`:

```
cert_policy = ca, ocsp_on, signature;
cert_policy = ca, ocsp_on, signature;
cert_policy = ca, ocsp_on, signature;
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

Vul ID: V-204633
Rule ID: SV-204633r603261_rule
STIG ID: RHEL-07-041003
Severity: CAT II
```

<a id="rec-5-4-11"></a>

### 5.4.11 Ensure password prohibited reuse is at a minimum 5 (Automated)

*PDF pages 825-826*

> **Derived for automation** (not CIS text): STIG RHEL-07-010270

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that passwords are prohibited from reuse for a minimum of `5` generations.

#### Rationale

Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks. If the information system or application allows the user to consecutively reuse their password when that password has exceeded its defined lifetime, the end result is a password that is not changed per policy requirements.

#### Audit

Verify the operating system prohibits password reuse for a minimum of `5` generations. Check for the value of the `remember` argument in `/etc/pam.d/system-auth` and `/etc/pam.d/password-auth` with the following command:

```
# grep -i remember /etc/pam.d/system-auth /etc/pam.d/password-auth

password requisite pam_pwhistory.so use_authtok remember=5 retry=3
```

If the line containing the `pam_pwhistory.so` line does not have the `remember` module argument set, is commented out, or the value of the `remember` module argument is set to less than `5`, refer to the remediation procedure below.

#### Remediation

To configure the operating system to prohibit password reuse for a minimum of `5` generations. Add the following line in `/etc/pam.d/system-auth` and `/etc/pam.d/password-auth` (or modify the line to have the required value): Example: `vim /etc/pam.d/system-auth` Add, uncomment or update the following line:

```
password requisite pam_pwhistory.so use_authtok remember=5 retry=3
```

Note: Manual changes to the listed files may be overwritten by the `authconfig` program. The `authconfig` program should not be used to update the configurations listed in this requirement.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14- character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204422
Rule ID: SV-204422r603261_rule
STIG ID: RHEL-07-010270
Severity: CAT II
```

<a id="rec-5-4-12"></a>

### 5.4.12 Ensure accounts lock for a minimum of 15 minutes after three unsuccessful logon attempts within a 15-minute timeframe (Automated)

*PDF pages 827-830*

> **Derived for automation** (not CIS text): STIG RHEL-07-010320

#### Profile Applicability

  STIG

#### Description

The operating system must be configured to lock accounts for a minimum of 15 minutes after three unsuccessful logon attempts within a 15-minute timeframe.

#### Rationale

By limiting the number of failed logon attempts, the risk of unauthorized system access via user password guessing, otherwise known as brute-forcing, is reduced. Limits are imposed by locking the account.

Satisfies: SRG-OS-000329-GPOS-00128, SRG-OS-000021-GPOS-00005

#### Audit

Check that the system locks an account for a minimum of 15 minutes after three unsuccessful logon attempts within a period of 15 minutes with the following command:

```
# grep pam_faillock.so /etc/pam.d/password-auth

auth required pam_faillock.so preauth silent audit deny=3 even_deny_root fail_interval=900 unlock_time=900
auth [default=die] pam_faillock.so authfail audit deny=3 even_deny_root fail_interval=900 unlock_time=900
account required pam_faillock.so
```

If the "deny" parameter is set to "0" or a value greater than "3" on both "auth" lines with the "pam_faillock.so" module, or is missing from these lines, this is a finding. If the "even_deny_root" parameter is not set on both "auth" lines with the "pam_faillock.so" module, or is missing from these lines, this is a finding. If the "fail_interval" parameter is set to "0" or is set to a value less than "900" on both "auth" lines with the "pam_faillock.so" module, or is missing from these lines, this is a finding. If the "unlock_time" parameter is not set to "0", "never", or is set to a value less than "900" on both "auth" lines with the "pam_faillock.so" module, or is missing from these lines, this is a finding.

**Note:** The maximum configurable value for "unlock_time" is "604800". If any line referencing the "pam_faillock.so" module is commented out, this is a finding.

```
# grep pam_faillock.so /etc/pam.d/system-auth

auth required pam_faillock.so preauth silent audit deny=3 even_deny_root fail_interval=900 unlock_time=900
auth [default=die] pam_faillock.so authfail audit deny=3 even_deny_root fail_interval=900 unlock_time=900
account required pam_faillock.so
```

If the "deny" parameter is set to "0" or a value greater than "3" on both "auth" lines with the "pam_faillock.so" module, or is missing from these lines, this is a finding. If the "even_deny_root" parameter is not set on both "auth" lines with the "pam_faillock.so" module, or is missing from these lines, this is a finding. If the "fail_interval" parameter is set to "0" or is set to a value less than "900" on both "auth" lines with the "pam_faillock.so" module, or is missing from these lines, this is a finding. If the "unlock_time" parameter is not set to "0", "never", or is set to a value less than "900" on both "auth" lines with the "pam_faillock.so" module or is missing from these lines, this is a finding. **Note:** The maximum configurable value for "unlock_time" is "604800". If any line referencing the "pam_faillock.so" module is commented out, this is a finding.

#### Remediation

Configure the operating system to lock an account for the maximum period when three unsuccessful logon attempts in 15 minutes are made. Add/Modify the appropriate sections of the "/etc/pam.d/system-auth" and "/etc/pam.d/password-auth" files to match the following lines:

```
auth required pam_faillock.so preauth silent audit deny=3 even_deny_root fail_interval=900 unlock_time=900
auth sufficient pam_unix.so try_first_pass
auth [default=die] pam_faillock.so authfail audit deny=3 even_deny_root fail_interval=900 unlock_time=900
account required pam_faillock.so
```

**Note:** Manual changes to the listed files may be overwritten by the "authconfig" program. The "authconfig" program should not be used to update the configurations listed in this requirement.

#### References

1. CCI: CCI-000044: The information system enforces the organization-defined limit of consecutive invalid logon attempts by a user during the organization-defined time period.

2. NIST SP 800-53 :: AC-7 a

3. NIST SP 800-53A :: AC-7.1 (ii)

4. NIST SP 800-53 Revision 4 :: AC-7 a

5. CCI-002236: The organization defines the time period the information system will automatically lock the account or node when the maximum number of unsuccessful attempts is exceeded.

6. NIST SP 800-53 Revision 4 :: AC-7 b

7. CCI-002237: The organization defines the delay algorithm to be employed by the information system to delay the next login prompt when the maximum number of unsuccessful attempts is exceeded.

8. NIST SP 800-53 Revision 4 :: AC-7 b

9. CCI-002238: The information system automatically locks the account or node for either an organization-defined time period, until the locked account or node is released by an administrator, or delays the next login prompt according to the organization-defined delay algorithm when the maximum number of unsuccessful attempts is exceeded.

10. NIST SP 800-53 Revision 4 :: AC-7 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.2 Establish an Access Revoking Process<br>Establish and follow a process, preferably automated, for revoking access to enterprise assets, through disabling accounts immediately upon termination, rights revocation, or role change of a user. Disabling accounts, instead of deleting accounts, may be necessary to preserve audit trails. | ● | ● | ● |
| v7 | 16.7 Establish Process for Revoking Access<br>Establish and follow an automated process for revoking system access by disabling accounts immediately upon termination or change of responsibilities of an employee or contractor . Disabling these accounts, instead of deleting accounts, allows preservation of audit trails. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204427
Rule ID: SV-204427r603824_rule
STIG ID: RHEL-07-010320
Severity: CAT II
```

<a id="rec-5-4-13"></a>

### 5.4.13 Ensure lockout for unsuccessful root logon attempts (Automated)

*PDF pages 831-833*

> **Derived for automation** (not CIS text): STIG RHEL-07-010330

#### Profile Applicability

  STIG

#### Description

The operating system must lock the associated account after three unsuccessful root logon attempts are made within a 15-minute period.

#### Rationale

By limiting the number of failed logon attempts, the risk of unauthorized system access via user password guessing, otherwise known as brute forcing, is reduced. Limits are imposed by locking the account.

Satisfies: SRG-OS-000329-GPOS-00128, SRG-OS-000021-GPOS-00005

#### Audit

Verify the operating system automatically locks the `root` account until it is released by an administrator when `3` unsuccessful logon attempts in `15` minutes are made.

```
# grep pam_faillock.so /etc/pam.d/password-auth

auth required pam_faillock.so preauth silent audit deny=3 even_deny_root fail_interval=900 unlock_time=900
auth [default=die] pam_faillock.so authfail audit deny=3 even_deny_root fail_interval=900 unlock_time=900
account required pam_faillock.so
```

If the `even_deny_root` setting is not defined on both lines with the `pam_faillock.so` module, is commented out, or is missing from a line, refer to the remediation procedure below.

```
# grep pam_faillock.so /etc/pam.d/system-auth

auth required pam_faillock.so preauth silent audit deny=3 even_deny_root fail_interval=900 unlock_time=900
auth [default=die] pam_faillock.so authfail audit deny=3 even_deny_root fail_interval=900 unlock_time=900
account required pam_faillock.so
```

If the `even_deny_root` setting is not defined on both lines with the `pam_faillock.so` module, is commented out, or is missing from a line, refer to the remediation procedure below.

#### Remediation

To configure the operating system to lock automatically the `root` account until the locked account is released by an administrator when `3` unsuccessful logon attempts in `15` minutes are made. Modify the first `3` lines of the `auth` section and the first line of the `account` section of the `/etc/pam.d/system-auth` and `/etc/pam.d/password-auth` files to match the following lines: Example: `vim /etc/pam.d/system-auth` Add, uncomment or update the following lines in each file:

```
auth required pam_faillock.so preauth silent audit deny=3 even_deny_root fail_interval=900 unlock_time=900
auth sufficient pam_unix.so try_first_pass
auth [default=die] pam_faillock.so authfail audit deny=3 even_deny_root fail_interval=900 unlock_time=900
account required pam_faillock.so
```

#### References

1. CCI: CCI-002238: The information system automatically locks the account or node for either an organization-defined time period, until the locked account or node is released by an administrator, or delays the next login prompt according to the organization-defined delay algorithm when the maximum number of unsuccessful attempts is exceeded.

2. NIST SP 800-53 Revision 4 :: AC-7 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.2 Establish an Access Revoking Process<br>Establish and follow a process, preferably automated, for revoking access to enterprise assets, through disabling accounts immediately upon termination, rights revocation, or role change of a user. Disabling accounts, instead of deleting accounts, may be necessary to preserve audit trails. | ● | ● | ● |
| v7 | 16.7 Establish Process for Revoking Access<br>Establish and follow an automated process for revoking system access by disabling accounts immediately upon termination or change of responsibilities of an employee or contractor . Disabling these accounts, instead of deleting accounts, allows preservation of audit trails. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204428
Rule ID: SV-204428r603261_rule
STIG ID: RHEL-07-010330
Severity: CAT II
```

## 5.5 User Accounts and Environment

This section provides guidance on setting up secure defaults for system and user accounts and their environment.

## 5.5.1 Set Shadow Password Suite Parameters

While a majority of the password control parameters have been moved to PAM, some parameters are still available through the shadow password suite. Any changes made to `/etc/login.defs` will only be applied if the `usermod` command is used. If user IDs are added a different way, use the `chage` command to effect changes to individual user IDs.

<a id="rec-5-5-1-1"></a>

### 5.5.1.1 Ensure password expiration is 365 days or less (Automated)

*PDF pages 836-837*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `PASS_MAX_DAYS` parameter in `/etc/login.defs` allows an administrator to force passwords to expire once they reach a defined age. It is recommended that the `PASS_MAX_DAYS` parameter be set to less than or equal to 365 days.

Notes:

 A value of `-1` will disable password expiration.  The password expiration must be greater than the minimum days between password changes or users will be unable to change their password.

#### Rationale

The window of opportunity for an attacker to leverage compromised credentials via a brute force attack, using already compromised credentials, or gaining the credentials by other means, can be limited by the age of the password. Therefore, reducing the maximum age of a password can also reduce an attacker's window of opportunity.

Requiring passwords to be changed helps to mitigate the risk posed by the poor security practice of passwords being used for multiple accounts, and poorly implemented off-boarding and change of responsibility policies. This should **not** be considered a replacement for proper implementation of these policies and practices.

Note: If it is believed that a user's password may have been compromised, the user's account should be locked immediately. Local policy should be followed to ensure the secure update of their password.

#### Audit

Run the following command and verify `PASS_MAX_DAYS` conforms to site policy (no more than 365 days):

```
# grep ^\s*PASS_MAX_DAYS /etc/login.defs

PASS_MAX_DAYS 365
```

Run the following command and Review list of users and PASS_MAX_DAYS to verify that all users' PASS_MAX_DAYS conforms to site policy (no more than 365 days):

```
# grep -E '^[^:]+:[^!*]' /etc/shadow | cut -d: -f1,5

<user>:<PASS_MAX_DAYS>
```

#### Remediation

Set the `PASS_MAX_DAYS` parameter to conform to site policy in `/etc/login.defs` :

```
PASS_MAX_DAYS 365
```

Modify user parameters for all users with a password set to match:

```
# chage --maxdays 365 <user>
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

<a id="rec-5-5-1-2"></a>

### 5.5.1.2 Ensure minimum days between password changes is configured (Automated)

*PDF pages 838-839*

> **Derived for automation** (not CIS text): STIG RHEL-07-010230

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

#### Description

The `PASS_MIN_DAYS` parameter in `/etc/login.defs` allows an administrator to prevent users from changing their password until a minimum number of days have passed since the last time the user changed their password. It is recommended that `PASS_MIN_DAYS` parameter be set to 1 or more days.

#### Rationale

By restricting the frequency of password changes, an administrator can prevent users from repeatedly changing their password in an attempt to circumvent password reuse controls.

#### Audit

Run the following command and verify `PASS_MIN_DAYS` conforms to site policy (no less than 1 day):

```
# grep ^\s*PASS_MIN_DAYS /etc/login.defs

PASS_MIN_DAYS 1
```

Run the following command and Review list of users and PAS_MIN_DAYS to Verify that all users' PAS_MIN_DAYS conforms to site policy (no less than 1 day):

```
# grep -E ^[^:]+:[^\!*] /etc/shadow | cut -d: -f1,4

<user>:<PASS_MIN_DAYS>
```

#### Remediation

Set the `PASS_MIN_DAYS` parameter to 1 in `/etc/login.defs` :

```
PASS_MIN_DAYS 1
```

Modify user parameters for all users with a password set to match:

```
# chage --mindays 1 <user>
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204418
Rule ID: SV-204418r603261_rule
STIG ID: RHEL-07-010230
Severity: CAT II

Vul ID: V-204419
Rule ID: SV-204419r603261_rule
STIG ID: RHEL-07-010240
Severity: CAT II
```

<a id="rec-5-5-1-3"></a>

### 5.5.1.3 Ensure password expiration warning days is 7 or more (Automated)

*PDF pages 840-841*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `PASS_WARN_AGE` parameter in `/etc/login.defs` allows an administrator to notify users that their password will expire in a defined number of days. It is recommended that the `PASS_WARN_AGE` parameter be set to 7 or more days.

#### Rationale

Providing an advance warning that a password will be expiring gives users time to think of a secure password. Users caught unaware may choose a simple password or write it down where it may be discovered.

#### Audit

Run the following command and verify `PASS_WARN_AGE` conforms to site policy (No less than 7 days):

```
# grep ^\s*PASS_WARN_AGE /etc/login.defs

PASS_WARN_AGE 7
```

Verify all users with a password have their number of days of warning before password expires set to 7 or more: Run the following command and Review list of users and `PASS_WARN_AGE` to verify that all users' `PASS_WARN_AGE` conforms to site policy (No less than 7 days):

```
# grep -E ^[^:]+:[^\!*] /etc/shadow | cut -d: -f1,6

<user>:<PASS_WARN_AGE>
```

#### Remediation

Set the `PASS_WARN_AGE` parameter to 7 in `/etc/login.defs` :

```
PASS_WARN_AGE 7
```

Modify user parameters for all users with a password set to match:

```
# chage --warndays 7 <user>
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

<a id="rec-5-5-1-4"></a>

### 5.5.1.4 Ensure inactive password lock is 30 days or less (Automated)

*PDF pages 842-843*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

User accounts that have been inactive for over a given period of time can be automatically disabled. It is recommended that accounts that are inactive for 30 days after password expiration be disabled.

Note: A value of `-1` would disable this setting.

#### Rationale

Inactive accounts pose a threat to system security since the users are not logging in to notice failed login attempts or other anomalies.

#### Audit

Run the following command and verify `INACTIVE` conforms to sire policy (no more than 30 days):

```
# useradd -D | grep INACTIVE

INACTIVE=30
```

Verify all users with a password have Password inactive no more than 30 days after password expires: Run the following command and Review list of users and INACTIVE to verify that all users' INACTIVE conforms to site policy (no more than 30 days):

```
# grep -E ^[^:]+:[^\!*] /etc/shadow | cut -d: -f1,7

<user>:<INACTIVE>
```

#### Remediation

Run the following command to set the default password inactivity period to 30 days:

```
# useradd -D -f 30
```

Modify user parameters for all users with a password set to match:

```
# chage --inactive 30 <user>
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 16.9 Disable Dormant Accounts<br>Automatically disable dormant accounts after a set period of inactivity. | ● | ● | ● |

<a id="rec-5-5-1-5"></a>

### 5.5.1.5 Ensure all users last password change date is in the past (Automated)

*PDF pages 844-844*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

All users should have a password change date in the past.

#### Rationale

If a users recorded password change date is in the future then they could bypass any set password expiration.

#### Audit

Run the following command and verify nothing is returned

```
# for usr in $(cut -d: -f1 /etc/shadow); do [[ $(chage --list $usr | grep '^Last password change' | cut -d: -f2) > $(date) ]] && echo "$usr :$(chage --list $usr | grep '^Last password change' | cut -d: -f2)"; done
```

#### Remediation

Investigate any users with a password change date in the future and correct them. Locking the account, expiring the password, or resetting the password manually may be appropriate.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14- character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

<a id="rec-5-5-1-6"></a>

### 5.5.1.6 Ensure shadow file is configured to use only encrypted representations of passwords (Automated)

*PDF pages 845-846*

> **Derived for automation** (not CIS text): STIG RHEL-07-010210

#### Profile Applicability

  STIG

#### Description

The operating system must be configured to use the shadow file to store only encrypted representations of passwords.

#### Rationale

Passwords need to be protected at all times, and encryption is the standard method for protecting passwords. If passwords are not encrypted, they can be plainly read (i.e., clear text) and easily compromised. Passwords encrypted with a weak algorithm are no more protected than if they are kept in plain text.

#### Audit

Verify the system's shadow file is configured to store only encrypted representations of passwords. The strength of encryption that must be used to hash passwords for all accounts is SHA512. Check that the system is configured to create SHA512 hashed passwords with the following command:

```
# grep -i encrypt /etc/login.defs

ENCRYPT_METHOD SHA512
```

If the "/etc/login.defs" configuration file does not exist or allows for password hashes other than SHA512 to be used, this is a finding.

#### Remediation

Configure the operating system to store only SHA512 encrypted representations of passwords. Add or update the following line in `/etc/login.defs`:

```
ENCRYPT_METHOD SHA512
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.11 Encrypt Sensitive Data at Rest<br>Encrypt sensitive data at rest on servers, applications, and databases containing sensitive data. Storage-layer encryption, also known as server-side encryption, meets the minimum requirement of this Safeguard. Additional encryption methods may include application-layer encryption, also known as client-side encryption, where access to the data storage device(s) does not permit access to the plain-text data. |  | ● | ● |
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204416
Rule ID: SV-204416r603261_rule
STIG ID: RHEL-07-010210
Severity: CAT II
```

<a id="rec-5-5-1-7"></a>

### 5.5.1.7 Ensure password expiration is 60 Day maximum for new users (Automated)

*PDF pages 847-848*

> **Derived for automation** (not CIS text): STIG RHEL-07-010250

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that passwords for new users are restricted to a 60-day maximum lifetime.

#### Rationale

Any password, no matter how complex, can eventually be cracked. Therefore, passwords need to be changed periodically. If the operating system does not limit the lifetime of passwords and force users to change their passwords, there is the risk that the operating system passwords could be compromised.

#### Audit

If passwords are not being used for authentication, this is Not Applicable. Verify the operating system enforces a 60-day maximum password lifetime restriction for new user accounts. Check for the value of `PASS_MAX_DAYS` in `/etc/login.defs` with the following command:

```
# grep -i pass_max_days /etc/login.defs

PASS_MAX_DAYS 60
```

If the `PASS_MAX_DAYS` parameter value is not `60` or less, or is commented out, refer to the remediation procedure below.

#### Remediation

Configure the operating system to enforce a 60-day maximum password lifetime restriction. Add the following line in `/etc/login.defs` (or modify the line to have the required value):

```
PASS_MAX_DAYS 60
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14- character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204420
Rule ID: SV-204420r603261_rule
STIG ID: RHEL-07-010250
Severity: CAT II
```

<a id="rec-5-5-1-8"></a>

### 5.5.1.8 Ensure password expiration is 60 Day maximum for existing passwords (Automated)

*PDF pages 849-850*

> **Derived for automation** (not CIS text): STIG RHEL-07-010260

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that existing passwords are restricted to a 60-day maximum lifetime.

#### Rationale

Any password, no matter how complex, can eventually be cracked. Therefore, passwords need to be changed periodically. If the operating system does not limit the lifetime of passwords and force users to change their passwords, there is the risk that the operating system passwords could be compromised.

#### Audit

Check whether the maximum time period for existing passwords is restricted to 60 days.

```
# awk -F: '$5 > 60 {print $1 " " $5}' /etc/shadow
```

If any results are returned that are not associated with a system account, refer to the remediation procedure below.

#### Remediation

Configure non-compliant accounts to enforce a 60-day maximum password lifetime restriction. Using the list or accounts collected in the Audit and run this command on the Users:

```
# chage -M 60 [user]
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14- character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204421
Rule ID: SV-204421r603261_rule
STIG ID: RHEL-07-010260
Severity: CAT II
```

<a id="rec-5-5-1-9"></a>

### 5.5.1.9 Ensure inactive password lock is 0 days (Automated)

*PDF pages 851-852*

> **Derived for automation** (not CIS text): STIG RHEL-07-010310

#### Profile Applicability

  STIG

#### Description

The operating system must disable account identifiers (individuals, groups, roles, and devices) if the password expires.

#### Rationale

Inactive identifiers pose a risk to systems and applications because attackers may exploit an inactive identifier and potentially obtain undetected access to the system. Owners of inactive accounts will not notice if unauthorized access to their user account has been obtained.

Operating systems need to track periods of inactivity and disable application identifiers after zero days of inactivity.

#### Audit

If passwords are not being used for authentication, this is Not Applicable. Verify the operating system disables account identifiers (individuals, groups, roles, and devices) after the password expires with the following command:

```
# grep -i inactive /etc/default/useradd

INACTIVE=0
```

If the value is not set to `0`, is commented out, or is not defined, refer to the remediation procedure below.

#### Remediation

Configure the operating system to disable account identifiers (individuals, groups, roles, and devices) after the password expires. Add the following line to `/etc/default/useradd` (or modify the line to have the required value): Example: `vim /etc/default/useradd` Add, uncomment or update the following line:

```
INACTIVE=0
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14- character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204426
Rule ID: SV-204426r603261_rule
STIG ID: RHEL-07-010310
Severity: CAT II
```

<a id="rec-5-5-1-10"></a>

### 5.5.1.10 Ensure delay between logon prompts on failure (Automated)

*PDF pages 853-854*

> **Derived for automation** (not CIS text): STIG RHEL-07-010430

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that the delay between logon prompts following a failed console logon attempt is at least four seconds.

#### Rationale

Configuring the operating system to implement organization-wide security implementation guides and security checklists verifies compliance with federal standards and establishes a common security baseline across DoD that reflects the most restrictive security posture consistent with operational requirements.

Configuration settings are the set of parameters that can be changed in hardware, software, or firmware components of the system that affect the security posture and/or functionality of the system. Security-related parameters are those parameters impacting the security state of the system, including the parameters required to satisfy other security control requirements. Security-related parameters include, for example, registry settings; account, file, and directory permission settings; and settings for functions, ports, protocols, services, and remote connections.

#### Audit

Verify the operating system enforces a delay of at least four seconds between console logon prompts following a failed logon attempt. Check the value of the `fail_delay` parameter in the `/etc/login.defs` file with the following command:

```
# grep -i fail_delay /etc/login.defs

FAIL_DELAY 4
```

If the value of `FAIL_DELAY` is not set to `4` or greater, or the line is commented out, refer to the remediation procedure below.

#### Remediation

Configure the operating system to enforce a delay of at least four seconds between logon prompts following a failed console logon attempt. Modify the `/etc/login.defs` file to set the `FAIL_DELAY` parameter to `4` or greater: Example: `vim /etc/login.defs` Add, uncomment or update the following line:

```
FAIL_DELAY 4
```

#### References

1. CCI-000366: The organization implements the security configuration settings.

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

Vul ID: V-204431
Rule ID: SV-204431r603261_rule
STIG ID: RHEL-07-010430
Severity: CAT II
```

<a id="rec-5-5-2"></a>

### 5.5.2 Ensure system accounts are secured (Automated)

*PDF pages 855-856*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

There are a number of accounts provided with most distributions that are used to manage applications and are not intended to provide an interactive shell.

#### Rationale

It is important to make sure that accounts that are not being used by regular users are prevented from being used to provide an interactive shell. By default, most distributions set the password field for these accounts to an invalid string, but it is also recommended that the shell field in the password file be set to the `nologin` shell. This prevents the account from potentially being used to run any commands.

Note: The `root`, `sync`, `shutdown`, and `halt` users are exempted from requiring a non-login shell.

#### Audit

Run the following commands and verify no results are returned:

```
awk -F: '($1!="root" && $1!="sync" && $1!="shutdown" && $1!="halt" && $1!~/^\+/ && $3<'"$(awk '/^\s*UID_MIN/{print $2}' /etc/login.defs)"' && $7!="'"$(which nologin)"'" && $7!="/bin/false") {print}' /etc/passwd
awk -F: '($1!="root" && $1!~/^\+/ && $3<'"$(awk '/^\s*UID_MIN/{print $2}' /etc/login.defs)"') {print $1}' /etc/passwd | xargs -I '{}' passwd -S '{}' | awk '($2!="L" && $2!="LK") {print $1}'
```

#### Remediation

Run the commands appropriate for your distribution: Set the shell for any accounts returned by the audit to nologin:

```
# usermod -s $(which nologin) <user>
```

Lock any non root accounts returned by the audit:

```
# usermod -L <user>
```

The following command will set all system accounts to a non login shell:

```
awk -F: '($1!="root" && $1!="sync" && $1!="shutdown" && $1!="halt" && $1!~/^\+/ && $3<'"$(awk '/^\s*UID_MIN/{print $2}' /etc/login.defs)"' && $7!="'"$(which nologin)"'" && $7!="/bin/false" && $7!="/usr/bin/false")
{print $1}' /etc/passwd | while read -r user; do usermod -s "$(which nologin)" "$user"; done
```

The following command will automatically lock not root system accounts:

```
awk -F: '($1!="root" && $1!~/^\+/ && $3<'"$(awk '/^\s*UID_MIN/{print $2}' /etc/login.defs)"') {print $1}' /etc/passwd | xargs -I '{}' passwd -S '{}' | awk '($2!="L" && $2!="LK") {print $1}' | while read -r user; do usermod -L "$user"; done
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 16 Account Monitoring and Control<br>Account Monitoring and Control |  |  |  |

<a id="rec-5-5-3"></a>

### 5.5.3 Ensure default group for the root account is GID 0 (Automated)

*PDF pages 857-858*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The usermod command can be used to specify which group the root user belongs to. This affects permissions of files that are created by the root user.

#### Rationale

Using GID 0 for the `root` account helps prevent `root` -owned files from accidentally becoming accessible to non-privileged users.

#### Audit

Run the following command and verify the result is `0` :

```
# grep "^root:" /etc/passwd | cut -f4 -d:

0
```

#### Remediation

Run the following command to set the `root` user default group to GID `0` :

```
# usermod -g 0 root
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-5-5-4"></a>

### 5.5.4 Ensure default user shell timeout is configured (Automated)

*PDF pages 859-861*

> **Derived for automation** (not CIS text): STIG RHEL-07-040160

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

#### Description

`TMOUT` is an environmental setting that determines the timeout of a shell in seconds.

 TMOUT=n - Sets the shell timeout to n seconds. A setting of `TMOUT=0` disables timeout.  readonly TMOUT- Sets the TMOUT environmental variable as readonly, preventing unwanted modification during run-time.  export TMOUT - exports the TMOUT variable

```
System Wide Shell Configuration Files:
```

 `/etc/profile` - used to set system wide environmental variables on users shells. The variables are sometimes the same ones that are in the `.bash_profile`, however this file is used to set an initial PATH or PS1 for all shell users of the system. **is only** **executed for interactive login shells, or shells executed with the --login** **parameter.**  `/etc/profile.d` - `/etc/profile` will execute the scripts within `/etc/profile.d/*.sh`. It is recommended to place your configuration in a shell script within `/etc/profile.d` to set your own system wide environmental variables.  `/etc/bashrc` - System wide version of `.bashrc`. In Fedora derived distributions, `etc/bashrc` also invokes /etc/profile.d/*.sh if non-login shell, but redirects output to `/dev/null` if non-interactive. **Is only executed for interactive shells or if** `BASH_ENV` **is set to** `/etc/bashrc`**.**

#### Rationale

Setting a timeout value reduces the window of opportunity for unauthorized user access to another user's shell session that has been left unattended. It also ends the inactive session and releases the resources associated with that session.

#### Audit

Run the following script to verify that `TMOUT` is configured to: include a timeout of no more than `900` seconds, to be `readonly`, to be `exported`, and is not being changed to a longer timeout.

```
#!/bin/bash

output1="" output2=""
[ -f /etc/bashrc ] && BRC="/etc/bashrc"
for f in "$BRC" /etc/profile /etc/profile.d/*.sh ; do
   grep -Pq '^\s*([^#]+\s+)?TMOUT=(900|[1-8][0-9][0-9]|[1-9][0-9]|[1-9])\b' "$f" && grep -Pq '^\s*([^#]+;\s*)?readonly\s+TMOUT(\s+|\s*;|\s*$|=(900|[1-8][0-9][0-9]|[1-9][0-9]|[1-9]))\b' "$f" && grep -Pq '^\s*([^#]+;\s*)?export\s+TMOUT(\s+|\s*;|\s*$|=(900|[1-8][0-9][0-9]|[1-9][0-9]|[1-9]))\b' "$f" && output1="$f"
done
grep -Pq '^\s*([^#]+\s+)?TMOUT=(9[0-9][1-9]|9[1-9][0-9]|0+|[1-9]\d{3,})\b' /etc/profile /etc/profile.d/*.sh "$BRC" && output2=$(grep -Ps '^\s*([^#]+\s+)?TMOUT=(9[0-9][1-9]|9[1-9][0-9]|0+|[1-9]\d{3,})\b' /etc/profile /etc/profile.d/*.sh $BRC)
if [ -n "$output1" ] && [ -z "$output2" ]; then
   echo -e "\nPASSED\n\nTMOUT is configured in: \"$output1\"\n"
else
   [ -z "$output1" ] && echo -e "\nFAILED\n\nTMOUT is not configured\n"
   [ -n "$output2" ] && echo -e "\nFAILED\n\nTMOUT is incorrectly configured in: \"$output2\"\n"
fi
```

#### Remediation

Review `/etc/bashrc`, `/etc/profile`, and all files ending in `*.sh` in the `/etc/profile.d/` directory and remove or edit all `TMOUT=_n_` entries to follow local site policy. `TMOUT` should not exceed 900 or be equal to `0`. Configure `TMOUT` in **one** of the following files:

 A file in the `/etc/profile.d/` directory ending in `.sh` 

```
/etc/profile
```



```
/etc/bashrc
```

`TMOUT` configuration examples:  As multiple lines:

```
TMOUT=900
readonly TMOUT
export TMOUT
```

 As a single line:

```
readonly TMOUT=900 ; export TMOUT
```

#### References

1. CCI-001133: The information system terminates the network connection associated with a communications session at the end of the session or after an organization-defined time period of inactivity

2. NIST SP 800-53 :: SC-10

3. NIST SP 800-53A :: SC-10.1 (ii)

4. NIST SP 800-53 Revision 4 :: SC-10

5. CCI-002361: The information system automatically terminates a user session after organization-defined conditions or trigger events requiring session disconnect

6. NIST SP 800-53 Revision 4 :: AC-12

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.3 Configure Automatic Session Locking on Enterprise Assets<br>Configure automatic session locking on enterprise assets after a defined period of inactivity. For general purpose operating systems, the period must not exceed 15 minutes. For mobile end-user devices, the period must not exceed 2 minutes. | ● | ● | ● |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

#### Additional Information

 The audit and remediation in this recommendation apply to bash and shell. If other shells are supported on the system, it is recommended that their configuration files are also checked. Other methods of setting a timeout exist for other shells not covered here.  Ensure that the timeout conforms to your local policy.

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204579
Rule ID: SV-204579r646844_rule
STIG ID: RHEL-07-040160
Severity: CAT II
```

<a id="rec-5-5-5"></a>

### 5.5.5 Ensure default user umask is configured (Automated)

*PDF pages 862-866*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The user file-creation mode mask (`umask`) is use to determine the file permission for newly created directories and files. In Linux, the default permissions for any newly created directory is 0777 (rwxrwxrwx), and for any newly created file it is 0666 (rw-rw-rw-). The `umask` modifies the default Linux permissions by restricting (masking) these permissions. The `umask` is not simply subtracted, but is processed bitwise. Bits set in the `umask` are cleared in the resulting file mode.

`umask` can be set with either `octal` or `Symbolic` values:  `Octal` (Numeric) Value - Represented by either three or four digits. ie `umask 0027` or `umask 027`. If a four digit umask is used, the first digit is ignored. The remaining three digits effect the resulting permissions for user, group, and world/other respectively.  `Symbolic` Value - Represented by a comma separated list for User `u`, group `g`, and world/other `o`. The permissions listed are not masked by `umask`. ie a `umask` set by `umask u=rwx,g=rx,o=` is the `Symbolic` equivalent of the `Octal umask 027`. This `umask` would set a newly created directory with file mode `drwxr-x---` and a newly created file with file mode `rw-r-----`.

The default `umask` can be set to use the `pam_umask` module or in a `System Wide Shell` `Configuration File`. The user creating the directories or files has the discretion of changing the permissions via the chmod command, or choosing a different default `umask` by adding the `umask` command into a `User Shell Configuration File`, ( `.bash_profile` or `.bashrc`), in their home directory.

Setting the default umask:  pam_umask module: `o` will set the umask according to the system default in `/etc/login.defs` and user settings, solving the problem of different `umask` settings with different shells, display managers, remote sessions etc.

```
o
```

`umask=<mask>` value in the `/etc/login.defs` file is interpreted as Octal `o` Setting `USERGROUPS_ENAB` to yes in `/etc/login.defs` (default):  will enable setting of the `umask` group bits to be the same as owner bits. (examples: 022 -> 002, 077 -> 007) for non-root users, if the `uid` is the same as `gid`, and `username` is the same as the `<primary group`

```
name>
```

 userdel will remove the user's group if it contains no more members, and useradd will create by default a group with the name of the user

 `System Wide Shell Configuration File`:

```
o
```

`/etc/profile` - used to set system wide environmental variables on users shells. The variables are sometimes the same ones that are in the `.bash_profile`, however this file is used to set an initial PATH or PS1 for all shell users of the system. **is only executed for interactive login shells, or** **shells executed with the --login parameter.**

```
o
```

`/etc/profile.d` - `/etc/profile` will execute the scripts within `/etc/profile.d/*.sh`. It is recommended to place your configuration in a shell script within `/etc/profile.d` to set your own system wide environmental variables.

```
o
```

`/etc/bashrc` - System wide version of `.bashrc`. In Fedora derived distributions, `etc/bashrc` also invokes /etc/profile.d/*.sh if non-login shell, but redirects output to `/dev/null` if non-interactive. **Is only executed for** **interactive shells or if** `BASH_ENV` **is set to** `/etc/bashrc`**.**

User Shell Configuration Files:  `~/.bash_profile` - Is executed to configure your shell before the initial command prompt. **Is only read by login shells.**  `~/.bashrc` - Is executed for interactive shells. **only read by a shell that's both** **interactive and non-login**

#### Rationale

Setting a secure default value for `umask` ensures that users make a conscious choice about their file permissions. A permissive `umask` value could result in directories or files with excessive permissions that can be read and/or written to by unauthorized users.

#### Audit

Run the following to verify:

 A default user `umask` is set to enforce a newly created directories' permissions to be `750 (drwxr-x---)`, and a newly created file's permissions be `640 (rw-r-----)`, or more restrictive  No less restrictive System Wide umask is set

Run the following script to verify that a default user umask is set enforcing a newly created directories's permissions to be 750 (drwxr-x---), and a newly created file's permissions be 640 (rw-r-----), or more restrictive:

```
#!/bin/bash

passing=""
grep -Eiq '^\s*UMASK\s+(0[0-7][2-7]7|[0-7][2-7]7)\b' /etc/login.defs && grep -Eqi '^\s*USERGROUPS_ENAB\s*"?no"?\b' /etc/login.defs && grep -Eq '^\s*session\s+(optional|requisite|required)\s+pam_umask\.so\b' /etc/pam.d/common-session && passing=true
grep -REiq '^\s*UMASK\s+\s*(0[0-7][2-7]7|[0-7][2-7]7|u=(r?|w?|x?)(r?|w?|x?)(r?|w?|x?),g=(r?x?|x?r?),o=)\b' /etc/profile* /etc/bashrc* && passing=true
[ "$passing" = true ] && echo "Default user umask is set"
```

Verify output is: "Default user umask is set" Run the following to verify that no less restrictive system wide umask is set:

```
# grep -RPi '(^|^[^#]*)\s*umask\s+([0-7][0-7][01][0-7]\b|[0-7][0-7][0-7][0-6]\b|[0-7][01][0-7]\b|[0-7][0-7][0-6]\b|(u=[rwx]{0,3},)?(g=[rwx]{0,3},)?o=[rwx]+\b|(u=[rwx]{1,3},)?g=[^rx]{1,3}(,o=[rwx]{0,3})?\b)' /etc/login.defs /etc/profile* /etc/bashrc*

No file should be returned
```

#### Remediation

Review /etc/bashrc, /etc/profile, and all files ending in *.sh in the /etc/profile.d/ directory and remove or edit all `umask` entries to follow local site policy. Any remaining entries should be: `umask 027`, `umask u=rwx,g=rx,o=` or more restrictive. Configure `umask` in **one** of the following files:

 A file in the `/etc/profile.d/` directory ending in `.sh` 

```
/etc/profile
```



```
/etc/bashrc
```

Example:

```
# vi /etc/profile.d/set_umask.sh

umask 027
```

Run the following command and remove or modify the `umask` of any returned files:

```
# grep -RPi '(^|^[^#]*)\s*umask\s+([0-7][0-7][01][0-7]\b|[0-7][0-7][0-7][0-6]\b|[0-7][01][0-7]\b|[0-7][0-7][0-6]\b|(u=[rwx]{0,3},)?(g=[rwx]{0,3},)?o=[rwx]+\b|(u=[rwx]{1,3},)?g=[^rx]{1,3}(,o=[rwx]{0,3})?\b)' /etc/login.defs /etc/profile* /etc/bashrc*
```

Follow one of the following methods to set the default user umask: Edit `/etc/login.defs` and edit the `UMASK` and `USERGROUPS_ENAB` lines as follows:

```
UMASK 027

USERGROUPS_ENAB no
```

Edit the files `/etc/pam.d/password-auth` and `/etc/pam.d/system-auth` and add or edit the following:

```
session     optional      pam_umask.so
```

**OR** Configure umask in one of the following files:

 A file in the `/etc/profile.d/` directory ending in .sh 

```
/etc/profile
```



```
/etc/bashrc
```

Example: /etc/profile.d/set_umask.sh

```
umask 027
```

**Note:** this method only applies to bash and shell. If other shells are supported on the system, it is recommended that their configuration files also are checked.

#### Default Value

UMASK 022

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |
| v7 | 13 Data Protection<br>Data Protection |  |  |  |

#### Additional Information

 Other methods of setting a default user umask exist  If other methods are in use in your environment they should be audited  The default user umask can be overridden with a user specific umask  The user creating the directories or files has the discretion of changing the permissions: `o` Using the chmod command `o` Setting a different default umask by adding the umask command into a User Shell Configuration File, (.bashrc), in their home directory `o` Manually changing the umask for the duration of a login session by running the umask command

<a id="rec-5-5-6"></a>

### 5.5.6 Ensure user and group account administration utilities are configured to store only encrypted representations of passwords (Automated)

*PDF pages 867-868*

> **Derived for automation** (not CIS text): STIG RHEL-07-010220

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that user and group account administration utilities are configured to store only encrypted representations of passwords.

#### Rationale

Passwords need to be protected at all times, and encryption is the standard method for protecting passwords. If passwords are not encrypted, they can be plainly read (i.e., clear text) and easily compromised. Passwords encrypted with a weak algorithm are no more protected than if they are kept in plain text.

#### Audit

Verify the user and group account administration utilities are configured to store only encrypted representations of passwords. The strength of encryption that must be used to hash passwords for all accounts is "SHA512". Check that the system is configured to create "SHA512" hashed passwords with the following command:

```
# grep -i sha512 /etc/libuser.conf

crypt_style = sha512
```

If the "crypt_style" variable is not set to "sha512", is not in the defaults section, is commented out, or does not exist, this is a finding.

#### Remediation

Configure the operating system to store only SHA512 encrypted representations of passwords. Add or update the following line in "/etc/libuser.conf" in the [defaults] section:

```
crypt_style = sha512
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.11 Encrypt Sensitive Data at Rest<br>Encrypt sensitive data at rest on servers, applications, and databases containing sensitive data. Storage-layer encryption, also known as server-side encryption, meets the minimum requirement of this Safeguard. Additional encryption methods may include application-layer encryption, also known as client-side encryption, where access to the data storage device(s) does not permit access to the plain-text data. |  | ● | ● |
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204417
Rule ID: SV-204417r603261_rule
STIG ID: RHEL-07-010220
Severity: CAT II
```

<a id="rec-5-5-7"></a>

### 5.5.7 Ensure multi-factor authentication is enable for users (Automated)

*PDF pages 869-871*

> **Derived for automation** (not CIS text): STIG RHEL-07-010500

#### Profile Applicability

  STIG

#### Description

The operating system must uniquely identify and must authenticate organizational users (or processes acting on behalf of organizational users) using multi-factor authentication.

#### Rationale

To assure accountability and prevent unauthenticated access, organizational users must be identified and authenticated to prevent potential misuse and compromise of the system.

Organizational users include organizational employees or individuals the organization deems to have equivalent status of employees (e.g., contractors). Organizational users (and processes acting on behalf of users) must be uniquely identified and authenticated to all accesses, except for the following:

1. Accesses explicitly identified and documented by the organization. Organizations document specific user actions that can be performed on the information system without identification or authentication;

and

2. Accesses that occur through authorized use of group authenticators without individual authentication. Organizations may require unique identification of individuals in group accounts (e.g., shared privilege accounts) or for detailed accountability of individual activity.

#### Audit

Verify the operating system requires organizational users to use multifactor authentication. Check to see if smartcard authentication is enforced on the system:

```
# authconfig --test | grep "pam_pkcs11 is enabled"
```

If no results are returned, refer to the remediation procedure below. Check to see if smartcard removal action is set:

```
# authconfig --test | grep "smartcard removal action"
```

If smartcard removal action is blank, refer to the remediation procedure below. Check to see if smartcard module is set:

```
# authconfig --test | grep "smartcard module"
```

If smartcard module is blank, refer to the remediation procedure below.

#### Remediation

Configure the operating system to require individuals to be authenticated with a multifactor authenticator. Enable smartcard logons with the following commands:

```
# authconfig --enablesmartcard --smartcardaction=0 --update
# authconfig --enablerequiresmartcard -update
```

Modify the `/etc/pam_pkcs11/pkcs11_eventmgr.conf` file to uncomment the following line: Example: `vim /etc/pam_pkcs11/pkcs11_eventmgr.conf` Uncomment the following line:

```
/usr/X11R6/bin/xscreensaver-command -lock
```

Note: Modify the `/etc/pam_pkcs11/pam_pkcs11.conf` file to use the cackey module if required.

#### References

1. CCI: CCI-000766: The information system implements multifactor authentication for network access to non-privileged accounts.

2. NIST SP 800-53 :: IA-2 (2)

3. NIST SP 800-53A :: IA-2 (2).1

4. NIST SP 800-53 Revision 4 :: IA-2 (2)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.5 Require MFA for Administrative Access<br>Require MFA for all administrative access accounts, where supported, on all enterprise assets, whether managed on-site or through a third-party provider. | ● | ● | ● |
| v7 | 16.3 Require Multi-factor Authentication<br>Require multi-factor authentication for all user accounts, on all systems, whether managed onsite or by a third-party provider. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204441
Rule ID: SV-204441r603261_rule
STIG ID: RHEL-07-010500
Severity: CAT II
```

<a id="rec-5-5-8"></a>

### 5.5.8 Ensure Default user umask is 077 (Automated)

*PDF pages 872-873*

> **Derived for automation** (not CIS text): STIG RHEL-07-020240

#### Profile Applicability

  STIG

#### Description

The operating system must define default permissions for all authenticated users in such a way that the user can only read and modify their own files.

#### Rationale

Setting the most restrictive default permissions ensures that when new accounts are created, they do not have unnecessary access.

#### Audit

Verify the operating system defines default permissions for all authenticated users in such a way that the user can only read and modify their own files. Check for the value of the `UMASK` parameter in `/etc/login.defs` file with the following command: Note: If the value of the `UMASK` parameter is set to `000` in `/etc/login.defs` file, the Severity is raised to a CAT I.

```
# grep -i umask /etc/login.defs
UMASK 077
```

If the value for the `UMASK` parameter is not `077`, or the `UMASK` parameter is missing or is commented out, refer to the remediation procedure below.

#### Remediation

Configure the operating system to define default permissions for all authenticated users in such a way that the user can only read and modify their own files. Add or edit the line for the `UMASK` parameter in `/etc/login.defs` file to `077`: Example: `vim /etc/login.defs` Add, uncomment or update the following line:

```
UMASK 077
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

Vul ID: V-204457
Rule ID: SV-204457r603261_rule
STIG ID: RHEL-07-020240
Severity: CAT II
```

<a id="rec-5-5-9"></a>

### 5.5.9 Ensure local interactive user accounts umask is 077 (Automated)

*PDF pages 874-876*

> **Derived for automation** (not CIS text): STIG RHEL-07-021040

#### Profile Applicability

  STIG

#### Description

The operating system must set the umask value to 077 for all local interactive user accounts.

#### Rationale

The umask controls the default access mode assigned to newly created files. A umask of 077 limits new files to mode 700 or less permissive. Although umask can be represented as a four-digit number, the first digit representing special access modes is typically ignored or required to be "0". This requirement applies to the globally configured system defaults and the local interactive user defaults for each account on the system.

#### Audit

Verify that the default umask for all local interactive users is `077`. Identify the locations of all local interactive user home directories by looking at the `/etc/passwd` file. Check all local interactive user initialization files for interactive users with the following command: Note: The example is for a system that is configured to create users home directories in the `/home` directory.

```
# grep -i umask /home/*/.*
```

If any local interactive user initialization `(dot)` files are found to have a umask statement that has a value less restrictive than `077`, refer to the remediation procedure below.

#### Remediation

Remove the umask statement from all local interactive user's initialization files. Using the list collected in the audit run the following command on all the files located with a less restrictive umask:

```
user@server# ~]$ echo 'umask 077' [] /home/user/path_to_file
```

If the account is for an application, the requirement for a umask less restrictive than `077` can be documented, but the user agreement for access to the account must specify that the local interactive user must log on to their account first and then switch the user to the application account with the correct option to gain the account's environment variables.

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

Vul ID: V-204488
Rule ID: SV-204488r603261_rule
STIG ID: RHEL-07-021040
Severity: CAT II
```

<a id="rec-5-5-10"></a>

### 5.5.10 Ensure upon user creation a home directory is assigned. (Automated)

*PDF pages 877-878*

> **Derived for automation** (not CIS text): STIG RHEL-07-020610

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that all local interactive user accounts, upon creation, are assigned a home directory.

#### Rationale

If local interactive users are not assigned a valid home directory, there is no place for the storage and control of files they should own.

#### Audit

Verify all local interactive users on the system are assigned a home directory upon creation. Check to see if the system is configured to create home directories for local interactive users with the following command:

```
# grep -i create_home /etc/login.defs

CREATE_HOME yes
```

If the value for `CREATE_HOME` parameter is not set to `yes`, the line is missing, or the line is commented out, refer to the remediation procedure below.

#### Remediation

Configure the operating system to assign home directories to all new local interactive users by setting the `CREATE_HOME` parameter in `/etc/login.defs` to `yes` as follows. Example: `vim /etc/login.defs` Add, uncomment or update the following line:

```
CREATE_HOME yes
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

Vul ID: V-204466
Rule ID: SV-204466r603261_rule
STIG ID: RHEL-07-020610
Severity: CAT II
```

<a id="rec-5-6"></a>

### 5.6 Ensure root login is restricted to system console (Manual)

*PDF pages 879-880*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The file `/etc/securetty` contains a list of valid terminals that may be logged in directly as root.

#### Rationale

Since the system console has special properties to handle emergency situations, it is important to ensure that the console is in a physically secure location and that unauthorized consoles have not been defined.

#### Audit

```
# cat /etc/securetty
```

#### Remediation

Remove entries for any consoles that are not in a physically secure location.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end- user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v8 | 4.6 Securely Manage Enterprise Assets and Software<br>Securely manage enterprise assets and software. Example implementations include managing configuration through version-controlled-infrastructure-as-code and accessing administrative interfaces over secure network protocols, such as Secure Shell (SSH) and Hypertext Transfer Protocol Secure (HTTPS). Do not use insecure management protocols, such as Telnet (Teletype Network) and HTTP, unless operationally essential. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-5-7"></a>

### 5.7 Ensure access to the su command is restricted (Automated)

*PDF pages 881-882*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `su` command allows a user to run a command or shell as another user. The program has been superseded by `sudo`, which allows for more granular control over privileged access. Normally, the `su` command can be executed by any user. By uncommenting the `pam_wheel.so` statement in `/etc/pam.d/su`, the `su` command will only allow users in a specific groups to execute `su`. This group should be empty to reinforce the use of `sudo` for privileged access.

#### Rationale

Restricting the use of `su` , and using `sudo` in its place, provides system administrators better control of the escalation of user privileges to execute privileged commands. The sudo utility also provides a better logging and audit mechanism, as it can log each command executed via `sudo` , whereas `su` can only record that a user executed the `su` program.

#### Audit

Run the following command and verify the output matches the line:

```
# grep -Pi '^\h*auth\h+(?:required|requisite)\h+pam_wheel\.so\h+(?:[^#\n\r]+\h+)?((?!\2)(use_uid\b|group=\H+\b))\h+(?:[^#\n\r]+\h+)?((?!\1)(use_uid\b|group=\H+\b))(\h+.*)?$' /etc/pam.d/su

auth required pam_wheel.so use_uid group=<group_name>
```

Run the following command and verify that the group specified in `<group_name>` contains no users:

```
# grep <group_name> /etc/group

<group_name>:x:<GID>:
```

There should be no users listed after the Group ID field.

#### Remediation

Create an empty group that will be specified for use of the `su` command. The group should be named according to site policy. Example:

```
# groupadd sugroup
```

Add the following line to the `/etc/pam.d/su` file, specifying the empty group:

```
auth required pam_wheel.so use_uid group=sugroup
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |
