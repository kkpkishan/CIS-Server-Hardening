# CIS SUSE Linux Enterprise 12 Benchmark v3.0.0

[Back to index](../README.md)

## 5 Access, Authentication and Authorization

- Access - Access control for an operating system determines how the operating system implements accesses to system resources by satisfying the security objectives of integrity, availability, and secrecy

- Authentication - Authentication is the process of recognizing a user's identity

- Authorization - Authorization is a security mechanism to determine access levels or user/client privileges related to system resources including files, services, computer programs, data and application features

## 5.1 Configure sudo

sudo allows a permitted user to execute a command as the superuser or another user, as specified by the security policy. The invoking user's real (not effective) user ID is used to determine the user name with which to query the security policy.

sudo supports a plugin architecture for security policies and input/output logging. Third parties can develop and distribute their own policy and I/O logging plugins to work seamlessly with the sudo front end. The default security policy is sudoers, which is configured via the file /etc/sudoers.

<a id="rec-5-1-1"></a>

### 5.1.1 Ensure sudo is installed (Automated)

*PDF pages 338-339*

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
| v7 | 4 Controlled Use of Administrative Privileges<br>Controlled Use of Administrative Privileges |  |  |  |

<a id="rec-5-1-2"></a>

### 5.1.2 Ensure sudo commands use pty (Automated)

*PDF pages 340-341*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

sudo can be configured to run only from a pseudo-pty

Note: visudo edits the sudoers file in a safe fashion, analogous to vipw(8). visudo locks the sudoers file against multiple simultaneous edits, provides basic sanity checks, and checks for parse errors. If the sudoers file is currently being edited you will receive a message to try again later. The `-f` option allows you to tell `visudo` which file to edit.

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

Edit the file `/etc/sudoers` or a file in `/etc/sudoers.d/` with `visudo` or `visudo -f <PATH` `TO FILE>` and add the following line:

```
Defaults use_pty
```

#### References

1. SUDO(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 4 Controlled Use of Administrative Privileges<br>Controlled Use of Administrative Privileges |  |  |  |

<a id="rec-5-1-3"></a>

### 5.1.3 Ensure sudo log file exists (Automated)

*PDF pages 342-343*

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

edit the file `/etc/sudoers` or a file in `/etc/sudoers.d/` with `visudo` or `visudo -f <PATH` `TO FILE>` and add the following line:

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
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

## 5.2 Configure time-based job schedulers

`cron` is a time-based job scheduler used to schedule jobs, commands or shell scripts, to run periodically at fixed times, dates, or intervals.

`at` provides the ability to execute a command or shell script at a specified date and hour, or after a given interval of time.

Other methods exist for scheduling jobs, such as `systemd timers`. If another method is used, it should be secured in accordance with local site policy

Note: `systemd timers` are systemd unit files whose name ends in `.timer` that control `.service` files or events. Timers can be used as an alternative to `cron` and `at`. Timers have built-in support for calendar time events, monotonic time events, and can be run asynchronously

If `cron` and `at` are not installed, this section can be skipped.

<a id="rec-5-2-1"></a>

### 5.2.1 Ensure cron daemon is enabled and running (Automated)

*PDF pages 345-346*

> **Derived for automation** (not CIS text): packages remove: cronie; systemctl is-enabled: cron; systemctl status: cron; systemctl enable --now: cron

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `cron` daemon is used to execute batch jobs on the system.

#### Rationale

While there may not be user jobs that need to be run on the system, the system does have maintenance jobs that may include security monitoring that have to run. If another method for scheduling tasks is not being used, `cron` is used to execute them, and needs to be enabled and running.

#### Audit

If `cron` is installed: Run the following commands to verify `cron` is enabled and running:

```
# systemctl is-enabled cron

enabled
```

```
# systemctl status cron | grep 'Active: active (running) '

Active: active (running) since <Day Date Time>
```

#### Remediation

Run the following command to enable and start `cron`:

```
# systemctl --now enable cron
```

OR Run the following command to remove `cron`:

```
# zypper remove cronie
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-5-2-2"></a>

### 5.2.2 Ensure permissions on /etc/crontab are configured (Automated)

*PDF pages 347-348*

> **Derived for automation** (not CIS text): packages remove: cronie; /etc/crontab owner=root group=root; /etc/crontab mode=u-x,og-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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
# zypper remove cronie
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-5-2-3"></a>

### 5.2.3 Ensure permissions on /etc/cron.hourly are configured (Automated)

*PDF pages 349-350*

> **Derived for automation** (not CIS text): packages remove: cronie; /etc/cron.hourly/ owner=root group=root; /etc/cron.hourly/ mode=og-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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
# zypper remove cronie
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-5-2-4"></a>

### 5.2.4 Ensure permissions on /etc/cron.daily are configured (Automated)

*PDF pages 351-352*

> **Derived for automation** (not CIS text): packages remove: cronie; /etc/cron.daily owner=root group=root; /etc/cron.daily mode=og-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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
# zypper remove cronie
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-5-2-5"></a>

### 5.2.5 Ensure permissions on /etc/cron.weekly are configured (Automated)

*PDF pages 353-354*

> **Derived for automation** (not CIS text): packages remove: cronie; /etc/cron.weekly/ owner=root group=root; /etc/cron.weekly/ mode=og-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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
# zypper remove cronie
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-5-2-6"></a>

### 5.2.6 Ensure permissions on /etc/cron.monthly are configured (Automated)

*PDF pages 355-356*

> **Derived for automation** (not CIS text): packages remove: cronie; /etc/cron.monthly owner=root group=root; /etc/cron.monthly mode=og-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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
# zypper remove cronie
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-5-2-7"></a>

### 5.2.7 Ensure permissions on /etc/cron.d are configured (Automated)

*PDF pages 357-358*

> **Derived for automation** (not CIS text): packages remove: cronie; /etc/cron.d owner=root group=root; /etc/cron.d mode=og-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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
# zypper remove cronie
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-5-2-8"></a>

### 5.2.8 Ensure cron is restricted to authorized users (Automated)

*PDF pages 359-360*

> **Derived for automation** (not CIS text): packages remove: cronie; /etc/cron.allow owner=root group=root; /etc/cron.allow mode=u-x,og-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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
# zypper remove cronie
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16 Account Monitoring and Control<br>Account Monitoring and Control |  |  |  |

<a id="rec-5-2-9"></a>

### 5.2.9 Ensure at is restricted to authorized users (Automated)

*PDF pages 361-362*

> **Derived for automation** (not CIS text): packages remove: at; /etc/at.allow owner=root group=root; /etc/at.allow mode=u-x,og-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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
# zypper remove at
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16 Account Monitoring and Control<br>Account Monitoring and Control |  |  |  |

## 5.3 Configure SSH Server

SSH is a secure, encrypted replacement for common login services such as `telnet`, `ftp`, `rlogin`, `rsh`, and `rcp`. It is strongly recommended that sites abandon older clear-text login protocols and use SSH to prevent session hijacking and sniffing of sensitive data off the network.

Notes:

- The recommendations in this section only apply if the SSH daemon is installed on the system, if remote access is **not** required the SSH daemon can be removed and this section skipped. `o` Command to remove the SSH daemon:

```
o
   # apt purge openssh-server
```

- Once all configuration changes have been made to `/etc/ssh/sshd_config`, the sshd configuration must be reloaded: `o` Command to re-load the SSH daemon configuration:

```
o
   # systemctl reload sshd
```

<a id="rec-5-3-1"></a>

### 5.3.1 Ensure permissions on /etc/ssh/sshd_config are configured (Automated)

*PDF pages 364-365*

> **Derived for automation** (not CIS text): /etc/ssh/sshd_config owner=root group=root; /etc/ssh/sshd_config mode=og-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-5-3-2"></a>

### 5.3.2 Ensure permissions on SSH private host key files are configured (Automated)

*PDF pages 366-368*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

An SSH private key is one of two files used in SSH public key authentication. In this authentication method, The possession of the private key is proof of identity. Only a private key that corresponds to a public key will be able to authenticate successfully. The private keys need to be stored and handled carefully, and no copies of the private key should be distributed.

#### Rationale

If an unauthorized user obtains the private SSH host key file, the host could be impersonated

#### Audit

Run the following command and verify Uid is 0/root and Gid is 0/root and permissions are `0600` or more restrictive:

```
# find /etc/ssh -xdev -type f -name 'ssh_host_*_key' -exec stat {} \;
```

Example Output:

```
  File: '/etc/ssh/ssh_host_rsa_key'
  Size: 1675            Blocks: 8          IO Block: 4096   regular file Device: 801h/2049d      Inode: 794321      Links: 1
Access: (0600/-rw-------)  Uid: (    0/    root)   Gid: (    0/    root) Access: 2021-03-01 06:25:08.633246149 -0800
Modify: 2021-01-29 06:42:16.001324236 -0800
Change: 2021-01-29 06:42:16.001324236 -0800
 Birth: -
  File: '/etc/ssh/ssh_host_ecdsa_key'
  Size: 227             Blocks: 8          IO Block: 4096   regular file Device: 801h/2049d      Inode: 794325      Links: 1
Access: (0600/-rw-------)  Uid: (    0/    root)   Gid: (    0/    root) Access: 2021-03-01 06:25:08.633246149 -0800
Modify: 2021-01-29 06:42:16.173327263 -0800
Change: 2021-01-29 06:42:16.173327263 -0800
 Birth: -
  File: '/etc/ssh/ssh_host_ed25519_key'
  Size: 399             Blocks: 8          IO Block: 4096   regular file Device: 801h/2049d      Inode: 794327      Links: 1
Access: (0600/-rw-------)  Uid: (    0/    root)   Gid: (    0/    root) Access: 2021-03-01 06:25:08.633246149 -0800
Modify: 2021-01-29 06:42:16.185327474 -0800
Change: 2021-01-29 06:42:16.185327474 -0800
 Birth: -
  File: '/etc/ssh/ssh_host_dsa_key'
  Size: 672             Blocks: 8          IO Block: 4096   regular file Device: 801h/2049d      Inode: 794323      Links: 1
Access: (0600/-rw-------)  Uid: (    0/    root)   Gid: (    0/    root) Access: 2021-03-01 06:25:08.645246255 -0800
Modify: 2021-01-29 06:42:16.161327052 -0800
Change: 2021-01-29 06:42:16.161327052 -0800
 Birth: -
```

#### Remediation

Run the following commands to set permissions, ownership, and group on the private SSH host key files:

```
# find /etc/ssh -xdev -type f -name 'ssh_host_*_key' -exec chown root:root {} \;
# find /etc/ssh -xdev -type f -name 'ssh_host_*_key' -exec chmod u-x,go-rwx
{} \;
```

#### Default Value

Access: (0600/-rw-------) Uid: ( 0/ root) Gid: ( 0/ root)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-5-3-3"></a>

### 5.3.3 Ensure permissions on SSH public host key files are configured (Automated)

*PDF pages 369-371*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-5-3-4"></a>

### 5.3.4 Ensure SSH Protocol is set to 2 (Automated)

*PDF pages 372-373*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

SSH supports two different and incompatible protocols: SSH1 and SSH2. SSH1 was the original protocol and was subject to security issues. SSH2 is more advanced and secure.

#### Rationale

SSH v1 suffers from insecurities that do not affect SSH v2.

#### Audit

Run the following command and verify that output matches:

```
# sshd -T -C user=root -C host="$(hostname)" -C addr="$(grep $(hostname) /etc/hosts | awk '{print $1}')" | grep '^\s*protocol'

protocol 2
```

Run the following command and verify the output:

```
# grep -Ei '^\s*Protocol\s+[^2].*$' /etc/ssh/sshd_config

Nothing should be returned
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
Protocol 2
```

#### Default Value

Protocol 2

#### References

1. SSHD_CONFIG(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-5-3-5"></a>

### 5.3.5 Ensure SSH access is limited (Automated)

*PDF pages 374-376*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

There are several options available to limit which users and group can access the system via SSH. It is recommended that at least one of the following options be leveraged:

- `AllowUsers`: `o` The `AllowUsers` variable gives the system administrator the option of allowing specific users to `ssh` into the system. The list consists of space separated user names. Numeric user IDs are not recognized with this variable. If a system administrator wants to restrict user access further by only allowing the allowed users to log in from a particular host, the entry can be specified in the form of user@host.

- `AllowGroups`: `o` The `AllowGroups` variable gives the system administrator the option of allowing specific groups of users to `ssh` into the system. The list consists of space separated group names. Numeric group IDs are not recognized with this variable.

- `DenyUsers`: `o` The `DenyUsers` variable gives the system administrator the option of denying specific users to `ssh` into the system. The list consists of space separated user names. Numeric user IDs are not recognized with this variable. If a system administrator wants to restrict user access further by specifically denying a user's access from a particular host, the entry can be specified in the form of user@host.

- `DenyGroups`: `o` The `DenyGroups` variable gives the system administrator the option of denying specific groups of users to `ssh` into the system. The list consists of space separated group names. Numeric group IDs are not recognized with this variable.

#### Rationale

Restricting which users can remotely access the system via SSH will help ensure that only authorized users access the system.

#### Audit

Run the following command:

```
sshd -T -C user=root -C host="$(hostname)" -C addr="$(grep $(hostname) /etc/hosts | awk '{print $1}')" | grep -Ei '^\s*(allow|deny)(users|groups)\s+\S+'
```

Verify that the output matches at least one of the following lines:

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
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

<a id="rec-5-3-6"></a>

### 5.3.6 Ensure SSH LogLevel is appropriate (Automated)

*PDF pages 377-378*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-5-3-7"></a>

### 5.3.7 Ensure SSH X11 forwarding is disabled (Automated)

*PDF pages 379-380*

#### Profile Applicability

- Level 1 - Workstation

- Level 2 - Server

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-5-3-8"></a>

### 5.3.8 Ensure SSH MaxAuthTries is set to 4 or less (Automated)

*PDF pages 381-382*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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
| v7 | 16.13 Alert on Account Login Behavior Deviation<br>Alert when users deviate from normal login behavior, such as time-of-day, workstation location and duration. |  |  | ● |

<a id="rec-5-3-9"></a>

### 5.3.9 Ensure SSH IgnoreRhosts is enabled (Automated)

*PDF pages 383-384*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-5-3-10"></a>

### 5.3.10 Ensure SSH HostbasedAuthentication is disabled (Automated)

*PDF pages 385-386*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16.3 Require Multi-factor Authentication<br>Require multi-factor authentication for all user accounts, on all systems, whether managed onsite or by a third-party provider. |  | ● | ● |

<a id="rec-5-3-11"></a>

### 5.3.11 Ensure SSH root login is disabled (Automated)

*PDF pages 387-388*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

<a id="rec-5-3-12"></a>

### 5.3.12 Ensure SSH PermitEmptyPasswords is disabled (Automated)

*PDF pages 389-390*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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
| v7 | 16.3 Require Multi-factor Authentication<br>Require multi-factor authentication for all user accounts, on all systems, whether managed onsite or by a third-party provider. |  | ● | ● |

<a id="rec-5-3-13"></a>

### 5.3.13 Ensure SSH PermitUserEnvironment is disabled (Automated)

*PDF pages 391-392*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-5-3-14"></a>

### 5.3.14 Ensure only strong Ciphers are used (Automated)

*PDF pages 393-396*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

This variable limits the ciphers that SSH can use during communication.

**Note:** Some organizations may have stricter requirements for approved ciphers. Ensure that ciphers used are in compliance with site policy.

#### Rationale

Weak ciphers that are used for authentication to the cryptographic module cannot be relied upon to provide confidentiality or integrity, and system data may be compromised.

- The DES, Triple DES, and Blowfish ciphers, as used in SSH, have a birthday bound of approximately four billion blocks, which makes it easier for remote attackers to obtain cleartext data via a birthday attack against a long-duration encrypted session, aka a "Sweet32" attack

- The RC4 algorithm, as used in the TLS protocol and SSL protocol, does not properly combine state data with key data during the initialization phase, which makes it easier for remote attackers to conduct plaintext-recovery attacks against the initial bytes of a stream by sniffing network traffic that occasionally relies on keys affected by the Invariance Weakness, and then using a brute-force approach involving LSB values, aka the "Bar Mitzvah" issue

- The passwords used during an SSH session encrypted with RC4 can be recovered by an attacker who is able to capture and replay the session

- Error handling in the SSH protocol; Client and Server, when using a block cipher algorithm in Cipher Block Chaining (CBC) mode, makes it easier for remote attackers to recover certain plaintext data from an arbitrary block of ciphertext in an SSH session via unknown vectors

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
cast128-cbc
```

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

Ciphers chacha20-poly1305@openssh.com,aes128-ctr,aes192-ctr,aes256-ctr,aes128-gcm@openssh.com,aes256-gcm@openssh.com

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
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

#### Additional Information

Weak protocol version 2 Ciphers:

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

Protocol version 2 ciphers supported by openSSH v7.2p2:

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

"Strong" protocol version 2 ciphers currently FIPS 140-2 approved:

```
aes256-gcm@openssh.com
aes128-gcm@openssh.com
aes256-ctr
aes192-ctr
aes128-ctr
```

<a id="rec-5-3-15"></a>

### 5.3.15 Ensure only strong MAC algorithms are used (Automated)

*PDF pages 397-400*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

This variable Specifies the available MAC (message authentication code) algorithms. The MAC algorithm is used in protocol version 2 for data integrity protection. Multiple algorithms must be comma-separated.

**Note:** Some organizations may have stricter requirements for approved MACs. Ensure that MACs used are in compliance with site policy.

#### Rationale

MD5 and 96-bit MAC algorithms are considered weak and have been shown to increase exploitability in SSH downgrade attacks. Weak algorithms continue to have a great deal of attention as a weak spot that can be exploited with expanded computing power. An attacker that breaks the algorithm could take advantage of a MiTM position to decrypt the SSH tunnel and capture credentials and information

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

MACs umac-64-etm@openssh.com,umac-128-etm@openssh.com,hmac-sha2-256-etm@openssh.com,hmac-sha2-512-etm@openssh.com,hmac-sha1-etm@openssh.com,umac-64@openssh.com,umac-128@openssh.com,hmac-sha2-256,hmac-sha2-512,hmac-sha1

#### References

1. More information on SSH downgrade attacks can be found here: http://www.mitls.org/pages/attacks/SLOTH

2. SSHD_CONFIG(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |
| v7 | 16.5 Encrypt Transmittal of Username and Authentication Credentials<br>Ensure that all account usernames and authentication credentials are transmitted across networks using encrypted channels. |  | ● | ● |

#### Additional Information

Weak Protocol version 2 MAC algorithms:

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

Protocol version 2 MAC algorithms supported by openSSH v7.2p2:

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

"Strong" Protocol version 2 MACs currently FIPS 140-2 approved:

```
hmac-sha2-512-etm@openssh.com
hmac-sha2-256-etm@openssh.com
hmac-sha2-256,hmac-sha2-512
```

<a id="rec-5-3-16"></a>

### 5.3.16 Ensure only strong Key Exchange algorithms are used (Automated)

*PDF pages 401-403*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Key exchange is any method in cryptography by which cryptographic keys are exchanged between two parties, allowing use of a cryptographic algorithm. If the sender and receiver wish to exchange encrypted messages, each must be equipped to encrypt messages to be sent and decrypt messages received

**Note:** Some organizations may have stricter requirements for approved Key Exchange algorithms. Ensure that Key Exchange algorithms used are in compliance with site policy.

#### Rationale

Key exchange methods that are considered weak should be removed. A key exchange method may be weak because too few bits are used or the hashing algorithm is considered too weak. Using weak algorithms could expose connections to man-in-the-middle attacks

Weak Key Exchange Algorithms:

```
diffie-hellman-group1-sha1
diffie-hellman-group14-sha1
diffie-hellman-group-exchange-sha1
```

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
KexAlgorithms curve25519-sha256@libssh.org,ecdh-sha2-nistp521,ecdh-sha2-nistp384,ecdh-sha2-nistp256,diffie-hellman-group-exchange-sha256
```

#### Default Value

kexalgorithms curve25519-sha256@libssh.org,ecdh-sha2-nistp256,ecdh-sha2-nistp384,ecdh-sha2-nistp521,diffie-hellman-group-exchange-sha256,diffie-hellman-group14-sha1

#### References

1. SSHD_CONFIG(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

#### Additional Information

Weak Key Exchange Algorithms:

```
diffie-hellman-group1-sha1
diffie-hellman-group14-sha1
diffie-hellman-group-exchange-sha1
```

Key Exchange algorithms supported by OpenSSH 7.2p2:

```
curve25519-sha256@libssh.org
diffie-hellman-group1-sha1
diffie-hellman-group14-sha1
diffie-hellman-group-exchange-sha1
diffie-hellman-group-exchange-sha256
ecdh-sha2-nistp256
ecdh-sha2-nistp384
ecdh-sha2-nistp521
```

"Strong" Key Exchange Algorithms currently FIPS 140-2 approved:

```
ecdh-sha2-nistp256
ecdh-sha2-nistp384
ecdh-sha2-nistp521
diffie-hellman-group-exchange-sha256
diffie-hellman-group16-sha512
diffie-hellman-group18-sha512
diffie-hellman-group14-sha256
```

<a id="rec-5-3-17"></a>

### 5.3.17 Ensure SSH Idle Timeout Interval is configured (Automated)

*PDF pages 404-406*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The two options `ClientAliveInterval` and `ClientAliveCountMax` control the timeout of ssh sessions.

- `ClientAliveInterval` sets a timeout interval in seconds after which if no data has been received from the client, sshd will send a message through the encrypted channel to request a response from the client. The default is 0, indicating that these messages will not be sent to the client.

- `ClientAliveCountMax` sets the number of client alive messages which may be sent without sshd receiving any messages back from the client. If this threshold is reached while client alive messages are being sent, sshd will disconnect the client, terminating the session. The default value is `3`. `o` The client alive messages are sent through the encrypted channel `o` Setting `ClientAliveCountMax` to `0` disables connection termination

Example: The default value is 3. If `ClientAliveInterval` is set to 15, and `ClientAliveCountMax` is left at the default, unresponsive SSH clients will be disconnected after approximately 45 seconds

#### Rationale

Having no timeout value associated with a connection could allow an unauthorized user access to another user's `ssh` session (e.g. user walks away from their computer and doesn't lock the screen). Setting a timeout value reduces this risk.

- The recommended `ClientAliveInterval` setting is no greater than `900` seconds (15 minutes)

- The recommended `ClientAliveCountMax` setting is `0`

- At the 15 minute interval, if the ssh session is inactive, the session will be terminated.

#### Impact

In some cases this setting may cause termination of long-running scripts over SSH or remote automation tools which rely on SSH. In developing the local site policy, the requirements of such scripts should be considered and appropriate ServerAliveInterval and ClientAliveInterval settings should be calculated to insure operational continuity.

#### Audit

Run the following commands and verify `ClientAliveInterval` is between `1` and `900`:

```
# sshd -T -C user=root -C host="$(hostname)" -C addr="$(grep $(hostname) /etc/hosts | awk '{print $1}')" | grep clientaliveinterval

clientaliveinterval 900
```

Run the following command and verify `ClientAliveCountMax` is `0`:

```
# sshd -T -C user=root -C host="$(hostname)" -C addr="$(grep $(hostname) /etc/hosts | awk '{print $1}')" | grep clientalivecountmax

clientalivecountmax 3
```

Run the following commands and verify the output:

```
# grep -Ei '^\s*ClientAliveInterval\s+(0|9[0-9][1-9]|[1-9][0-9][0-9][0-9]+|1[6-9]m|[2-9][0-9]m|[1-9][0-9][0-9]+m)\b' /etc/ssh/sshd_config

Nothing should be returned

# grep -Ei '^\s*ClientAliveCountMax\s+([1-9]|[1-9][0-9]+)\b' /etc/ssh/sshd_config

Nothing should be returned
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameters according to site policy. This should include `ClientAliveInterval` between `1` and `900` and `ClientAliveCountMax` of `0`:

```
ClientAliveInterval 900

ClientAliveCountMax 0
```

#### Default Value

ClientAliveInterval 0

ClientAliveCountMax 3

#### References

1. https://man.openbsd.org/sshd_config

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

<a id="rec-5-3-18"></a>

### 5.3.18 Ensure SSH LoginGraceTime is set to one minute or less (Automated)

*PDF pages 407-408*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-5-3-19"></a>

### 5.3.19 Ensure SSH warning banner is configured (Automated)

*PDF pages 409-410*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-5-3-20"></a>

### 5.3.20 Ensure SSH PAM is enabled (Automated)

*PDF pages 411-412*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-5-3-21"></a>

### 5.3.21 Ensure SSH AllowTcpForwarding is disabled (Automated)

*PDF pages 413-414*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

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
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |
| v7 | 13.5 Monitor and Detect Any Unauthorized Use of Encryption<br>Monitor all traffic leaving the organization and detect any unauthorized use of encryption. |  |  | ● |

<a id="rec-5-3-22"></a>

### 5.3.22 Ensure SSH MaxStartups is configured (Automated)

*PDF pages 415-416*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-5-3-23"></a>

### 5.3.23 Ensure SSH MaxSessions is limited (Automated)

*PDF pages 417-418*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

## 5.4 Configure PAM

PAM (Pluggable Authentication Modules) is a service that implements modular authentication modules on UNIX systems. PAM is implemented as a set of shared objects that are loaded and executed when a program needs to authenticate a user. Files for PAM are typically located in the `/etc/pam.d` directory. PAM must be carefully configured to secure system authentication. While this section covers some of PAM, please consult other PAM resources to fully understand the configuration capabilities.

<a id="rec-5-4-1"></a>

### 5.4.1 Ensure password creation requirements are configured (Automated)

*PDF pages 420-422*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The pam_cracklib.so module checks the strength of passwords. It performs checks including ensuring a password is not a dictionary word, it is a certain length, contains a mix of characters (e.g. alphabet, numeric, other) and more.

The following are definitions of the pam_cracklib.so options:

- `retry=3` - Allow 3 tries before sending back a failure.

- `minlen=14` - password must be 14 characters or more

- `dcredit=-1` - provide at least one digit

- `ucredit=-1` - provide at least one uppercase character

- `ocredit=-1` - provide at least one special character

- `lcredit=-1` - provide at least one lowercase character

Additional module options may be set. This recommendation only covers:

- 

```
minlen=
```

- 

```
dcredit=
```

- 

```
ucredit=
```

- 

```
ocredit=
```

- 

```
lcredit=
```

NOTES: The settings shown above are one possible policy. If local site policy requires stricter settings, alter these values to conform to your organization's password policies.

#### Rationale

Strong passwords and limited attempts before locking an account protect systems from being hacked through brute force methods.

#### Audit

Verify password creation requirements conform to organization policy. Run the following command to verify the minimum password length is at least 14 characters `minlen=14`:

```
# grep -P '^\s*password\s+(requisite|required)\s+pam_cracklib.so\s+([^#]+\s+)*minlen=(1[4-9]|[1-9][0-9]+)\b' /etc/pam.d/common-password

password        requisite       pam_cracklib.so retry=3 minlen=14 dcredit=-1 ucredit=-1 lcredit=-1 ocredit=-1
```

Run the following command to verify the required password complexity - `dcredit=-1` `ucredit=-1 ocredit=-1 lcredit=-1`:

```
# grep -P '^\s*password\s+(?:requisite|required)\s+pam_cracklib\.so\s+(?:[^#]+\s+)*(?:(?!\2|\3|\4))(dcredit=-[1-9]|ucredit=-[1-9]|ocredit=-[1-9]|lcredit=-[1-9])\s+(?:[^#]+\s+)*(?:(?!\1|\3|\4))(dcredit=-[1-9]|ucredit=-[1-9]|ocredit=-[1-9]|lcredit=-[1-9])\s+(?:[^#]+\s+)*(?:(?!\1|\2|\4))(dcredit=-[1-9]|ucredit=-[1-9]|ocredit=-[1-9]|lcredit=-[1-9])\s+(?:[^#]+\s+)*(?!\1|\2|\3)(dcredit=-[1-9]|ucredit=-[1-9]|ocredit=-[1-9]|lcredit=-[1-9])' /etc/pam.d/common-password

password        requisite       pam_cracklib.so retry=3 minlen=14 dcredit=-1 ucredit=-1 lcredit=-1 ocredit=-1
```

#### Remediation

Run the following command:

```
# pam-config -a --cracklib-minlen=14 --cracklib-retry=3 --cracklib-lcredit=-1 --cracklib-ucredit=-1 --cracklib-dcredit=-1 --cracklib-ocredit=-1 --cracklib
```

OR Edit the `/etc/pam.d/common-password` file to include the appropriate options for `pam_cracklib.so` and to conform to site policy:

```
password requisite pam_cracklib.so retry=3 minlen=14 dcredit=-1 ucredit=-1 ocredit=-1 lcredit=-1
```

#### References

1. https://documentation.suse.com/sles/15-SP1/html/SLES-all/cha-security-protection.html#sec-sec-prot-general-pam

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

<a id="rec-5-4-2"></a>

### 5.4.2 Ensure lockout for failed password attempts is configured (Automated)

*PDF pages 423-425*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Lock out users after n unsuccessful consecutive login attempts.

These settings are commonly configured with the `pam_faillock.so` module. Some environments may continue using the `pam_tally2.so` module, where this older method may simplify automation in mixed environments.

Set the lockout number in `deny=` to the policy in effect at your site.

`unlock_time=_n_` is the number of seconds the account remains locked after the number of attempts configured in `deny=_n_` has been met.

Notes:

- Additional module options may be set, recommendation only covers those listed here.

- If you want to require the administrator to unlock accounts, leave off the unlock_time option

- The default location for attempted accesses is recorded in `/var/log/tallylog`

- Use of the "audit" keyword may log credentials in the case of user error during authentication. This risk should be evaluated in the context of the site policies of your organization.

- You may also lock out root, this should be considered carefully due to the ability to have this setting lock all access to the system `o` As an option on the same line:

```
o
   auth required pam_tally2.so deny=5 even_deny_root unlock_time=900
```

`o` To define a different lockout time for root:

```
o
   auth required pam_tally2.so deny=5 root_unlock_time=120
   unlock_time=900
```

- If a user has been locked out because they have reached the maximum consecutive failure count defined by `deny=` in the `pam_tally2.so` module, the user can be unlocked by issuing following command. This command sets the failed count to 0, effectively unlocking the user.

- 

```
# pam_tally2 -u <username> --reset
```

#### Rationale

Locking out user IDs after n unsuccessful consecutive login attempts mitigates brute force password attacks against your systems.

#### Audit

Verify password lockouts are configured. Ensure that the `deny=_n_` follows local site policy. This should not exceed `deny=5`. Run the following commands:

```
# grep -E '^\s*auth\s+\S+\s+pam_(tally2|unix)\.so' /etc/pam.d/common-auth
```

Verify the output includes the following lines:

```
auth        required      pam_tally2.so deny=5 onerr=fail unlock_time=900 auth        required      pam_unix.so try_first_pass
```

```
# grep -E '^\s*account\s+required\s+pam_tally2.so\s*' /etc/pam.d/common-account
```

Verify the output includes the following lines:

```
account     required      pam_tally2.so
```

#### Remediation

Modify the `deny=` and `unlock_time=` parameters to conform to local site policy, Not to be greater than `deny=5`: Edit the file `/etc/pam.d/common-auth` and add the following line:

```
auth        required      pam_tally2.so deny=5 onerr=fail unlock_time=900
```

Note: The ordering on the lines is important. The additional line needs to below the line `auth` `required pam_env.so` and above all password validation lines. Example:

```
auth        required      pam_env.so
auth        required      pam_tally2.so deny=5 onerr=fail unlock_time=900 auth        sufficient    pam_unix.so nullok try_first_pass
auth        required      pam_deny.so
```

Edit the `/etc/pam.d/common-account` file and add the following pam_tally2.so line:

```
account     required      pam_tally2.so
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16.7 Establish Process for Revoking Access<br>Establish and follow an automated process for revoking system access by disabling accounts immediately upon termination or change of responsibilities of an employee or contractor . Disabling these accounts, instead of deleting accounts, allows preservation of audit trails. |  | ● | ● |

<a id="rec-5-4-3"></a>

### 5.4.3 Ensure password reuse is limited (Automated)

*PDF pages 426-427*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/security/opasswd` file stores the users' old passwords and can be checked to ensure that users are not recycling recent passwords.

Notes:

- Additional module options may be set, recommendation only covers those listed here.

- This setting only applies to local accounts.

- This option is configured with the remember=n module option in `/etc/pam.d/common-`

```
password
```

#### Rationale

Forcing users not to reuse their past passwords make it less likely that an attacker will be able to guess the password.

#### Audit

Run the following command to verify remembered password history follows local site policy, not to be less than `5`:

```
# grep -P '^\s*password\s+(requisite|required)\s+pam_pwhistory\.so\s+([^#]+\s+)*remember=([5-9]|[1-9][0-9]+)\b' /etc/pam.d/common-password

password    required      pam_pwhistory.so remember=5
```

#### Remediation

Run the following command:

```
# pam-config -a --pwhistory --pwhistory-remember=5
```

OR Edit the file `/etc/pam.d/common-password` to include the `remember=` option and conform to site policy as shown:

```
password    required      pam_pwhistory.so remember=5
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16 Account Monitoring and Control<br>Account Monitoring and Control |  |  |  |

## 5.5 User Accounts and Environment

This section provides guidance on setting up secure defaults for system and user accounts and their environment.

## 5.5.1 Set Shadow Password Suite Parameters

While a majority of the password control parameters have been moved to PAM, some parameters are still available through the shadow password suite. Any changes made to `/etc/login.defs` will only be applied if the `usermod` command is used. If user IDs are added a different way, use the `chage` command to effect changes to individual user IDs.

<a id="rec-5-5-1-1"></a>

### 5.5.1.1 Ensure password hashing algorithm is SHA-512 (Automated)

*PDF pages 430-431*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Login passwords are hashed and stored in the `/etc/shadow` file.

Note: These changes only apply to accounts configured on the local system.

#### Rationale

The SHA-512 algorithm provides much stronger hashing than MD5, thus providing additional protection to the system by increasing the level of effort for an attacker to successfully determine passwords.

#### Audit

Run the following command to verify the sha512 option is included:

```
# grep -Ei '^\s*^\s*ENCRYPT_METHOD\s+SHA512' /etc/login.defs

ENCRYPT_METHOD SHA512
```

#### Remediation

Edit the `/etc/login.defs` file and modify ENCRYPT_METHOD to `SHA512`:

```
ENCRYPT_METHOD sha512
```

Notes:

- Any system accounts that need to be expired should be carefully done separately by the system administrator to prevent any potential problems

- If it is determined that the password algorithm being used is not SHA-512, once it is changed, it is recommended that all user ID's be immediately expired and forced to change their passwords on next login, In accordance with local site policies

- To accomplish this, the following command can be used

```
# awk -F: '( $3<'"$(awk '/^\s*UID_MIN/{print $2}' /etc/login.defs)"' && $1 != "nfsnobody" ) { print $1 }' /etc/passwd | xargs -n 1 chage -d 0
```

#### Default Value

ENCRYPT_METHOD sha512

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  | ● | ● |

<a id="rec-5-5-1-2"></a>

### 5.5.1.2 Ensure password expiration is 365 days or less (Automated)

*PDF pages 432-433*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `PASS_MAX_DAYS` parameter in `/etc/login.defs` allows an administrator to force passwords to expire once they reach a defined age. It is recommended that the `PASS_MAX_DAYS` parameter be set to less than or equal to 365 days.

Notes:

- A value of `-1` will disable password expiration.

- The password expiration must be greater than the minimum days between password changes or users will be unable to change their password.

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
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

<a id="rec-5-5-1-3"></a>

### 5.5.1.3 Ensure minimum days between password changes is configured (Automated)

*PDF pages 434-435*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

<a id="rec-5-5-1-4"></a>

### 5.5.1.4 Ensure password expiration warning days is 7 or more (Automated)

*PDF pages 436-437*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

<a id="rec-5-5-1-5"></a>

### 5.5.1.5 Ensure inactive password lock is 30 days or less (Automated)

*PDF pages 438-439*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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
# awk -F: '(/^[^:]+:[^!*]/ && ($7~/(\s*|-1)/ || $7>30)){print $1 " " $7}' /etc/shadow

No <user>:<INACTIVE> should be returned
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
| v7 | 16.9 Disable Dormant Accounts<br>Automatically disable dormant accounts after a set period of inactivity. | ● | ● | ● |

<a id="rec-5-5-1-6"></a>

### 5.5.1.6 Ensure all users last password change date is in the past (Automated)

*PDF pages 440-440*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

All users should have a password change date in the past.

#### Rationale

If a users recorded password change date is in the future then they could bypass any set password expiration.

#### Audit

Run the following command and verify nothing is returned:

```
# for usr in $(cut -d: -f1 /etc/shadow); do [[ $(chage --list $usr | grep '^Last password change' | cut -d: -f2) > $(date) ]] && echo "$usr :$(chage --list $usr | grep '^Last password change' | cut -d: -f2)"; done
```

#### Remediation

Investigate any users with a password change date in the future and correct them. Locking the account, expiring the password, or resetting the password manually may be appropriate.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

<a id="rec-5-5-2"></a>

### 5.5.2 Ensure system accounts are secured (Automated)

*PDF pages 441-442*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

There are a number of accounts provided with most distributions that are used to manage applications and are not intended to provide an interactive shell.

#### Rationale

It is important to make sure that accounts that are not being used by regular users are prevented from being used to provide an interactive shell. By default, most distributions set the password field for these accounts to an invalid string, but it is also recommended that the shell field in the password file be set to the `nologin` shell. This prevents the account from potentially being used to run any commands.

Note: The `root`, `sync`, `shutdown`, and `halt` users are exempted from requiring a non-login shell.

#### Audit

Run the following commands and verify no results are returned:

```
# awk -F: '($1!="root" && $1!="sync" && $1!="shutdown" && $1!="halt" && $1!~/^\+/ && $3<'"$(awk '/^\s*UID_MIN/{print $2}' /etc/login.defs)"' && $7!="'"$(which nologin)"'" && $7!="/bin/false") {print}' /etc/passwd

# awk -F: '($1!="root" && $1!~/^\+/ && $3<'"$(awk '/^\s*UID_MIN/{print $2}' /etc/login.defs)"') {print $1}' /etc/passwd | xargs -I '{}' passwd -S '{}' | awk '($2!="L" && $2!="LK") {print $1}'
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
# awk -F: '($1!="root" && $1!="sync" && $1!="shutdown" && $1!="halt" && $1!~/^\+/ && $3<'"$(awk '/^\s*UID_MIN/{print $2}' /etc/login.defs)"' && $7!="'"$(which nologin)"'" && $7!="/bin/false" && $7!="/usr/bin/false")
{print $1}' /etc/passwd | while read -r user; do usermod -s "$(which nologin)" "$user"; done
```

The following command will automatically lock not root system accounts:

```
# awk -F: '($1!="root" && $1!~/^\+/ && $3<'"$(awk '/^\s*UID_MIN/{print $2}' /etc/login.defs)"') {print $1}' /etc/passwd | xargs -I '{}' passwd -S '{}' | awk '($2!="L" && $2!="LK") {print $1}' | while read -r user; do usermod -L "$user"; done
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16 Account Monitoring and Control<br>Account Monitoring and Control |  |  |  |

<a id="rec-5-5-3"></a>

### 5.5.3 Ensure default group for the root account is GID 0 (Automated)

*PDF pages 443-443*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-5-5-4"></a>

### 5.5.4 Ensure default user shell timeout is configured (Automated)

*PDF pages 444-446*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`TMOUT` is an environmental setting that determines the timeout of a shell in seconds.

- TMOUT=n - Sets the shell timeout to n seconds. A setting of `TMOUT=0` disables timeout.

- readonly TMOUT- Sets the TMOUT environmental variable as readonly, preventing unwanted modification during run-time.

- export TMOUT - exports the TMOUT variable

System Wide Shell Configuration Files:

- `/etc/profile` - used to set system wide environmental variables on users shells. The variables are sometimes the same ones that are in the `.bash_profile`, however this file is used to set an initial PATH or PS1 for all shell users of the system. **is only** **executed for interactive login shells, or shells executed with the --login** **parameter.**

- `/etc/profile.d` - `/etc/profile` will execute the scripts within `/etc/profile.d/*.sh`. It is recommended to place your configuration in a shell script within `/etc/profile.d` to set your own system wide environmental variables.

- `/etc/bash.bashrc` - System wide version of `.bashrc`. `etc/bashrc` also invokes /etc/profile.d/*.sh if non-login shell, but redirects output to `/dev/null` if non-interactive. **Is only executed for interactive shells or if** `BASH_ENV` **is set to** `/etc/bash.bashrc`**.**

#### Rationale

Setting a timeout value reduces the window of opportunity for unauthorized user access to another user's shell session that has been left unattended. It also ends the inactive session and releases the resources associated with that session.

Notes:

- The audit and remediation in this recommendation apply to bash and shell. If other shells are supported on the system, it is recommended that their configuration files are also checked. Other methods of setting a timeout exist for other shells not covered here.

- The `TMOUT` option applies to the active shell only. In case a user switches from one shell to another, it needs another full cycle to close the remaining shell.

- `/etc/profile` may get updated by YaST2 Online Update

- Ensure that the timeout conforms to your local policy.

#### Audit

Run the following commands to verify that `TMOUT` is configured to include a timeout of no more than `900` seconds, to be `readonly`, and to be `exported`: Run the following command to verify that `TMOUT` is configured in: a `.sh` file in `/etc/profile.d/`:

```
# for f in /etc/profile.d/*.sh ; do grep -Eq '(^|^[^#]*;)\s*(readonly|export(\s+[^$#;]+\s*)*)?\s*TMOUT=(900|[1-8][0-9][0-9]|[1-9][0-9]|[1-9])\b' $f && grep -Eq '(^|^[^#]*;)\s*readonly\s+TMOUT\b' $f && grep -Eq '(^|^[^#]*;)\s*export\s+([^$#;]+\s+)*TMOUT\b' $f && echo "TMOUT correctly configured in file: $f"; done

TMOUT correctly configured in file: <name of file where TMOUT is configured>
```

Run the following command to verify that `TMOUT` is not set to a longer timeout:

```
# grep -PR '^\s*([^$#;]+\s+)*TMOUT=(9[0-9][1-9]|0+|[1-9]\d{3,})\b\s*(\S+\s*)*(\s+#.*)?$' /etc/profile* /etc/bashrc.bashrc*

Nothing should be returned
```

#### Remediation

Review `/etc/bash.bashrc`, `/etc/profile`, and all files ending in `*.sh` in the `/etc/profile.d/` directory and remove or edit all `TMOUT=_n_` entries to follow local site policy. `TMOUT` should not exceed 900 or be equal to `0`. Configure `TMOUT` in a file ending in `.sh` in the `/etc/profile.d/` directory. `TMOUT` configuration examples:

- As multiple lines:

```
TMOUT=900
readonly TMOUT
export TMOUT
```

- As a single line:

```
readonly TMOUT=900 ; export TMOUT
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

<a id="rec-5-5-5"></a>

### 5.5.5 Ensure default user umask is configured (Automated)

*PDF pages 447-450*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The user file-creation mode mask (`umask`) is used to determine the file permission for newly created directories and files. In Linux, the default permissions for any newly created directory is 0777 (rwxrwxrwx), and for any newly created file it is 0666 (rw-rw-rw-). The `umask` modifies the default Linux permissions by restricting (masking) these permissions. The `umask` is not simply subtracted, but is processed bitwise. Bits set in the `umask` are cleared in the resulting file mode.

- The user creating the directories or files has the discretion of changing the permissions by: `o` Issuing the `chmod` command `o` Choosing a different default `umask` `o` Adding the `umask` command into a `User Shell Configuration File`, ( `.bash_profile` or `.bashrc`), in their home directory

- The permissions listed are not masked by `umask`. ie a `umask` set by `umask` `u=rwx,g=rx,o=` is the `Symbolic` equivalent of the `Octal umask 027`. This `umask` would set a newly created directory with file mode `drwxr-x---` and a newly created file with file mode `rw-r-----`.

- `umask` can be set with either `octal` or `Symbolic` values:

```
o
```

`Octal` (Numeric) Value - Represented by either three or four digits. ie `umask` `0027` or `umask 027`. If a four digit umask is used, the first digit is ignored. The remaining three digits effect the resulting permissions for user, group, and world/other respectively.

```
o
```

`Symbolic` Value - Represented by a comma separated list for User `u`, group `g`, and world/other `o`.

System Wide Shell Configuration Files:

- `/etc/profile` - used to set system wide environmental variables on users shells. The variables are sometimes the same ones that are in the `.bash_profile`, however this file is used to set an initial PATH or PS1 for all shell users of the system. **is only** **executed for interactive login shells, or shells executed with the --login** **parameter.**

- `/etc/profile.d` - `/etc/profile` will execute the scripts within `/etc/profile.d/*.sh`. It is recommended to place your configuration in a shell script within `/etc/profile.d` to set your own system wide environmental variables.

- `/etc/bash.bashrc` - System wide version of `.bashrc`. `etc/bashrc` also invokes /etc/profile.d/*.sh if non-login shell, but redirects output to `/dev/null` if non-interactive. **Is only executed for interactive shells or if** `BASH_ENV` **is set to** `/etc/bashrc`**.**

User Shell Configuration Files:

- `~/.bash_profile` - Is executed to configure your shell before the initial command prompt. **Is only read by login shells.**

- `~/.bashrc` - Is executed for interactive shells. **only read by a shell that's both** **interactive and non-login**

#### Rationale

Setting a secure default value for `umask` ensures that users make a conscious choice about their file permissions. A permissive `umask` value could result in directories or files with excessive permissions that can be read and/or written to by unauthorized users.

Notes:

- The audit and remediation in this recommendation apply to bash and shell. If other shells are supported on the system, it is recommended that their configuration files also are checked.

- Other methods of setting a default user `umask` exist.

- If other methods are in use in your environment they should be audited and the shell configs should be verified to not override.

#### Audit

Run the following commands to verify:

- `umask 027` or `umask u=rwx,g=rx,o=` or more restrictive

- No System Wide `umask` is set that allows for: `o` A newly created directories's permissions to be less restrictive than 750 (drwxr-x---) `o` A newly created file's permissions to be less restrictive than 640 (rw-r-----).

- The default System Wide `umask` is set to enforce: `o` A newly created directories's permissions to be 750 (drwxr-x---) `o` A newly created file's permissions be 640 (rw-r-----).

Run the following commands to verify if `umask` is set, it is less restrictive than `027`, `u=rwx,g=rx,o=`:

```
# grep -RPi '(^|^[^#]*)\s*umask\s+([0-7][0-7][01][0-7]\b|[0-7][0-7][0-7][0-6]\b|[0-7][01][0-7]\b|[0-7][0-7][0-6]\b|(u=[rwx]{0,3},)?(g=[rwx]{0,3},)?o=[rwx]+\b|(u=[rwx]{1,3},)?g=[^rx]{1,3}(,o=[rwx]{0,3})?\b)' /etc/login.defs /etc/default/login /etc/profile* /etc/bash.bashrc*

No file should be returned - May return "No such file or directory"
```

Run the following command to verify that a `System Wide` default `umask` of `027`, `u=rwx,g=rx,o=`, or more restrictive is set:

```
# grep -REi '^\s*UMASK\s+\s*(0[0-7][2-7]7|[0-7][2-7]7|u=(r?|w?|x?)(r?|w?|x?)(r?|w?|x?),g=(r?x?|x?r?),o=)\b' /etc/login.defs /etc/default/login /etc/profile* /etc/bash.bashrc*
```

Example output:

```
<full path to file>:UMASK
                               027
```

#### Remediation

Configure umask in one of the following locations:

- `/etc/login.defs` - Recommended

- A file ending in `.sh` in the `/etc/profile.d/` directory

- 

```
/etc/default/login
```

- 

```
/etc/profile.local
```

- `/etc/profile` - This is not recommended, may be updated/overwritten by `YaST2` Online Update

Example: edit `/etc/login.defs` and add or modify the `UMASK` line.

```
UMASK 027
```

Review files ending in `.sh` in the `/etc/profile.d/` directory, and the files; `/etc/bash.bashrc`, `/etc/profile`, and `/etc/profile.local`. Remove or edit all `umask` entries to follow local site policy. Any remaining entries should be: `umask 027`, `umask` `u=rwx,g=rx,o=` or more restrictive.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |
| v7 | 13 Data Protection<br>Data Protection |  |  |  |

<a id="rec-5-6"></a>

### 5.6 Ensure root login is restricted to system console (Manual)

*PDF pages 451-451*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-5-7"></a>

### 5.7 Ensure access to the su command is restricted (Automated)

*PDF pages 452-453*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `su` command allows a user to run a command or shell as another user. The program has been superseded by `sudo`, which allows for more granular control over privileged access. Normally, the `su` command can be executed by any user. By uncommenting the `pam_wheel.so` statement in `/etc/pam.d/su`, the `su` command will only allow users in a specific groups to execute `su`. This group should be empty to reinforce the use of `sudo` for privileged access.

#### Rationale

Restricting the use of `su` , and using `sudo` in its place, provides system administrators better control of the escalation of user privileges to execute privileged commands. The sudo utility also provides a better logging and audit mechanism, as it can log each command executed via `sudo` , whereas `su` can only record that a user executed the `su` program.

#### Audit

Run the following command and verify the output matches the line:

```
# grep -E '^\s*auth\s+required\s+pam_wheel\.so\s+(\S+\s+)*use_uid\s+(\S+\s+)*group=\S+\s*(\S+\s*)*(\s+#.*)?$' /etc/pam.d/su

auth required pam_wheel.so use_uid group=<group_name>
```

Run the following command and verify that the group specified in `<group_name>` contains no users:

```
# grep <group_name> /etc/group

<group_name>:x:<GID>:
```

There should be no users listed after the Group ID field.

#### Remediation

Create an empty group that will be specified for use of the `su` command. The group should be named according to site policy. Example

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
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |
