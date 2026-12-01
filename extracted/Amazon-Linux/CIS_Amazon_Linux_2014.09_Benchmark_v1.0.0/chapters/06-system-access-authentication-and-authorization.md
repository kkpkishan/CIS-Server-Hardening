# CIS Amazon Linux 2014.09 Benchmark v1.0.0

[Back to index](../README.md)

## 6 System Access, Authentication and Authorization

## 6.1 Configure cron and anacron

<a id="rec-6-1-1"></a>

### 6.1.1 Enable anacron Daemon (Scored)

*PDF pages 110-110*

> **Derived for automation** (not CIS text): packages query: cronie-anacron; packages install: cronie-anacron

#### Profile Applicability

  Level 1

#### Description

The `anacron` daemon is used on systems that are not up 24x7. The `anacron` daemon will execute jobs that would have normally been run had the system not been down.

#### Rationale

Cron jobs may include critical security or administrative functions that need to run on a regular basis. Use this daemon on machines that are not up 24x7, or if there are jobs that need to be executed after the system has been brought back up after a maintenance window.

#### Audit

Perform the following to determine if `anacron` is enabled.

```
# rpm -q cronie-anacron
cronie-anacron.<package version>.<hardware platform>
```

#### Remediation

```
# yum install cronie-anacron
```

**Note:** NSA Guidance recommends disabling `anacron` for systems that are intended to be up 24X7, with the rationale that unnecessary software should be disabled to reduce risk. However, even systems that are designed to be up at all times can experience downtime that could prevent important system maintenance jobs from running. Review the requirements for your site to determine your appropriate risk level.

<a id="rec-6-1-2"></a>

### 6.1.2 Enable crond Daemon (Scored)

*PDF pages 110-111*

#### Profile Applicability

  Level 1

#### Description

The `crond` daemon is used to execute batch jobs on the system.

#### Rationale

While there may not be user jobs that need to be run on the system, the system does have maintenance jobs that may include security monitoring that have to run and `crond` is used to execute them.

#### Audit

Perform the following to determine if `cron` is enabled.

```
# chkconfig --list crond
crond: 0:off 1:off 2:on 3:on 4:on 5:on 6:off
```

#### Remediation

```
# chkconfig crond on
```

<a id="rec-6-1-3"></a>

### 6.1.3 Set User/Group Owner and Permission on /etc/anacrontab (Scored)

*PDF pages 111-112*

> **Derived for automation** (not CIS text): /etc/anacrontab owner=root group=root; /etc/anacrontab mode=og-rwx

#### Profile Applicability

  Level 1

#### Description

The `/etc/anacrontab` file is used by `anacron` to control its own jobs. The commands in this item make sure that root is the user and group owner of the file and is the only user that can read and write the file.

#### Rationale

This file contains information on what system jobs are run by `anacron`. Write access to these files could provide unprivileged users with the ability to elevate their privileges. Read access to these files could provide users with the ability to gain insight on system jobs that run on the system and could provide them a way to gain unauthorized privileged access.

#### Audit

Perform the following to determine if the `/etc/anacrontab` file has the correct permissions.

```
# stat -L -c "%a %u %g" /etc/anacrontab | egrep ".00 0 0"
```

If the above command emits no output then the system is not configured as recommended.

#### Remediation

```
# chown root:root /etc/anacrontab
# chmod og-rwx /etc/anacrontab
```

<a id="rec-6-1-4"></a>

### 6.1.4 Set User/Group Owner and Permission on /etc/crontab (Scored)

*PDF pages 112-112*

> **Derived for automation** (not CIS text): /etc/crontab owner=root group=root; /etc/crontab mode=og-rwx

#### Profile Applicability

  Level 1

#### Description

The `/etc/crontab` file is used by `cron` to control its own jobs. The commands in this item make here sure that root is the user and group owner of the file and is the only user that can read and write the file.

#### Rationale

This file contains information on what system jobs are run by cron. Write access to these files could provide unprivileged users with the ability to elevate their privileges. Read access to these files could provide users with the ability to gain insight on system jobs that run on the system and could provide them a way to gain unauthorized privileged access.

#### Audit

Perform the following to determine if the `/etc/crontab` file has the correct permissions.

```
# stat -L -c "%a %u %g" /etc/crontab | egrep ".00 0 0"
```

If the above command emits no output then the system is not configured as recommended.

#### Remediation

```
# chown root:root /etc/crontab
# chmod og-rwx /etc/crontab
```

<a id="rec-6-1-5"></a>

### 6.1.5 Set User/Group Owner and Permission on /etc/cron.hourly (Scored)

*PDF pages 112-113*

> **Derived for automation** (not CIS text): /etc/cron.hourly owner=root group=root; /etc/cron.hourly mode=og-rwx

#### Profile Applicability

  Level 1

#### Description

This directory contains system `cron` jobs that need to run on an hourly basis. The files in this directory cannot be manipulated by the `crontab` command, but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory.

#### Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.

#### Audit

Perform the following to determine if the `/etc/cron.hourly` file has the correct permissions.

```
# stat -L -c "%a %u %g" /etc/cron.hourly | egrep ".00 0 0"
```

If the above command emits no output then the system is not configured as recommended.

#### Remediation

```
# chown root:root /etc/cron.hourly
# chmod og-rwx /etc/cron.hourly
```

<a id="rec-6-1-6"></a>

### 6.1.6 Set User/Group Owner and Permission on /etc/cron.daily (Scored)

*PDF pages 113-114*

> **Derived for automation** (not CIS text): /etc/cron.daily owner=root group=root; /etc/cron.daily mode=og-rwx

#### Profile Applicability

  Level 1

#### Description

The `/etc/cron.daily` directory contains system cron jobs that need to run on a daily basis. The files in this directory cannot be manipulated by the `crontab` command, but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory.

#### Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.

#### Audit

Perform the following to determine if the `/etc/cron.daily` directory has the correct permissions.

```
# stat -L -c "%a %u %g" /etc/cron.daily | egrep ".00 0 0"
```

If the above command emits no output then the system is not configured as recommended.

#### Remediation

```
# chown root:root /etc/cron.daily
# chmod og-rwx /etc/cron.daily
```

<a id="rec-6-1-7"></a>

### 6.1.7 Set User/Group Owner and Permission on /etc/cron.weekly (Scored)

*PDF pages 114-115*

> **Derived for automation** (not CIS text): /etc/cron.weekly owner=root group=root; /etc/cron.weekly mode=og-rwx

#### Profile Applicability

  Level 1

#### Description

The `/etc/cron.weekly` directory contains system cron jobs that need to run on a weekly basis. The files in this directory cannot be manipulated by the `crontab` command, but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory.

#### Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.

#### Audit

Perform the following to determine if the /etc/cron.weekly directory has the correct permissions.

```
# stat -L -c "%a %u %g" /etc/cron.weekly | egrep ".00 0 0"
```

If the above command emits no output then the system is not configured as recommended.

#### Remediation

```
# chown root:root /etc/cron.weekly
# chmod og-rwx /etc/cron.weekly
```

<a id="rec-6-1-8"></a>

### 6.1.8 Set User/Group Owner and Permission on /etc/cron.monthly (Scored)

*PDF pages 115-115*

> **Derived for automation** (not CIS text): /etc/cron.monthly owner=root group=root; /etc/cron.monthly mode=og-rwx

#### Profile Applicability

  Level 1

#### Description

The `/etc/cron.monthly` directory contains system cron jobs that need to run on a monthly basis. The files in this directory cannot be manipulated by the `crontab` command, but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory.

#### Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.

#### Audit

Perform the following to determine if the `/etc/cron.monthly` directory has the correct permissions.

```
# stat -L -c "%a %u %g" /etc/cron.monthly | egrep ".00 0 0"
```

If the above command emits no output then the system is not configured as recommended.

#### Remediation

```
# chown root:root /etc/cron.monthly
# chmod og-rwx /etc/cron.monthly
```

<a id="rec-6-1-9"></a>

### 6.1.9 Set User/Group Owner and Permission on /etc/cron.d (Scored)

*PDF pages 115-116*

> **Derived for automation** (not CIS text): /etc/cron.d owner=root group=root; /etc/cron.d mode=og-rwx

#### Profile Applicability

  Level 1

#### Description

The `/etc/cron.d` directory contains system `cron` jobs that need to run in a similar manner to the hourly, daily weekly and monthly jobs from `/etc/crontab`, but require more granular control as to when they run. The files in this directory cannot be manipulated by the `crontab` command, but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory.

#### Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.

#### Audit

Perform the following to determine if the /etc/cron.d directory has the correct permissions.

```
# stat -L -c "%a %u %g" /etc/cron.d | egrep ".00 0 0"
```

If the above command emits no output then the system is not configured as recommended.

#### Remediation

```
# chown root:root /etc/cron.d
# chmod og-rwx /etc/cron.d
```

<a id="rec-6-1-10"></a>

### 6.1.10 Restrict at Daemon (Scored)

*PDF pages 116-117*

> **Derived for automation** (not CIS text): /etc/at.allow owner=root group=root; /etc/at.allow mode=og-rwx

#### Profile Applicability

  Level 1

#### Description

The `at` daemon works with the `cron` daemon to allow non-privileged users to submit one time only jobs at their convenience. There are two files that control at: `/etc/at.allow` and `/etc/at.deny`. If `/etc/at.allow` exists, then users listed in the file are the only ones that can create at jobs. If `/etc/at.allow` does not exist and `/etc/at.deny` does exist, then any user on the system, with the exception of those listed in `/etc/at.deny`, are allowed to execute at jobs. An empty `/etc/at.deny` file allows any user to create at jobs. If neither `/etc/at.allow` nor `/etc/at.deny` exist, then only superuser can create at jobs. The commands below remove the `/etc/at.deny` file and create an empty `/etc/at.allow` file that can only be read and modified by user and group root.

#### Rationale

Granting write access to this directory for non-privileged users could provide them the means to gain unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls. In addition, it is a better practice to create a white list of users who can execute at jobs versus a blacklist of users who can't execute at jobs as a system administrator will always know who can create jobs and does not have to worry about remembering to add a user to the blacklist when a new user id is created.

#### Audit

Perform the following to determine if at jobs are restricted.

```
# stat -L /etc/at.deny > /dev/null
# stat -L -c "%a %u %g" /etc/at.allow | egrep ".00 0 0"
```

If the above command emits no output then the system is not configured as recommended.

#### Remediation

```
# rm /etc/at.deny
# touch /etc/at.allow
# chown root:root /etc/at.allow
# chmod og-rwx /etc/at.allow
```

<a id="rec-6-1-11"></a>

### 6.1.11 Restrict at/cron to Authorized Users (Scored)

*PDF pages 117-118*

> **Derived for automation** (not CIS text): /etc/cron.allow mode=og-rwx; /etc/at.allow mode=og-rwx; /etc/cron.allow owner=root group=root

#### Profile Applicability

  Level 1

#### Description

Configure `/etc/cron.allow` and `/etc/at.allow` to allow specific users to use these services. If `/etc/cron.allow` or `/etc/at.allow` do not exist, then `/etc/at.deny` and `/etc/cron.deny` are checked. Any user not specifically defined in those files is allowed to use at and cron. By removing the files, only users in `/etc/cron.allow` and `/etc/at.allow` are allowed to use at and cron. Note that even though a given user is not listed in `cron.allow`, cron jobs can still be run as that user. The `cron.allow` file only controls administrative access to the crontab command for scheduling and modifying cron jobs.

#### Rationale

On many systems, only the system administrator is authorized to schedule `cron` jobs. Using the `cron.allow` file to control who can run `cron` jobs enforces this policy. It is easier to manage an allow list than a deny list. In a deny list, you could potentially add a user ID to the system and forget to add it to the deny files.

#### Audit

Perform the following to determine if the remediation in the section has been performed:

```
# ls -l /etc/cron.deny
[no output returned]
# ls -l /etc/at.deny
[no output returned]
# ls -l /etc/cron.allow
-rw------- 1 root root /etc/cron.allow
# ls -l /etc/at.allow
-rw------- 1 root root /etc/at.allow
```

#### Remediation

If `/etc/cron.allow` or `/etc/at.allow` do not exist on your system create them.

Run the following to ensure `cron.deny` and `at.deny` are removed and permissions are set correctly:

```
# /bin/rm /etc/cron.deny
# /bin/rm /etc/at.deny
# chmod og-rwx /etc/cron.allow
# chmod og-rwx /etc/at.allow
# chown root:root /etc/cron.allow
# chown root:root /etc/at.allow
```

## 6.2 Configure SSH

**Description:** SSH is a secure, encrypted replacement for common login services such as `telnet`, `ftp`, `rlogin`, `rsh`, and `rcp`.

**Rationale:** It is strongly recommended that sites abandon older clear-text login protocols and use SSH to prevent session hijacking and sniffing of sensitive data off the network.

<a id="rec-6-2-1"></a>

### 6.2.1 Set SSH Protocol to 2 (Scored)

*PDF pages 119-119*

#### Profile Applicability

  Level 1

#### Description

SSH supports two different and incompatible protocols: SSH1 and SSH2. SSH1 was the original protocol and was subject to security issues. SSH2 is more advanced and secure.

#### Rationale

SSH v1 suffers from insecurities that do not affect SSH v2.

#### Audit

To verify the correct SSH setting, run the following command and verify that the output is as shown:

```
# grep "^Protocol" /etc/ssh/sshd_config
Protocol 2
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
Protocol 2
```

<a id="rec-6-2-2"></a>

### 6.2.2 Set LogLevel to INFO (Scored)

*PDF pages 119-120*

#### Profile Applicability

  Level 1

#### Description

The `INFO` parameter specifies that login and logout activity will be logged.

#### Rationale

SSH provides several logging levels with varying amounts of verbosity. `DEBUG` is specifically not recommended other than strictly for debugging SSH communications since it provides so much data that it is difficult to identify important security information. `INFO` level is the basic level that only records login activity of SSH users. In many situations, such as Incident Response, it is important to determine when a particular user was active on a system. The logout record can eliminate those users who disconnected, which helps narrow the field.

#### Audit

To verify the correct SSH setting, run the following command and verify that the output is as shown:

```
# grep "^LogLevel" /etc/ssh/sshd_config
LogLevel INFO
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
LogLevel INFO
```

<a id="rec-6-2-3"></a>

### 6.2.3 Set Permissions on /etc/ssh/sshd_config (Scored)

*PDF pages 120-121*

> **Derived for automation** (not CIS text): /etc/ssh/sshd_config owner=root group=root; /etc/ssh/sshd_config mode=600

#### Profile Applicability

  Level 1

#### Description

The `/etc/ssh/sshd_config` file contains configuration specifications for `sshd`. The command below sets the owner and group of the file to root.

#### Rationale

The `/etc/ssh/sshd_config` file needs to be protected from unauthorized changes by non-privileged users, but needs to be readable as this information is used with many non-privileged programs.

#### Audit

Run the following command to determine the user and group ownership on the `/etc/ssh/sshd_config` file.

```
# /bin/ls -l /etc/ssh/sshd_config
-rw------- 1 root root 762 Sep 23 002 /etc/ssh/sshd_config
```

#### Remediation

If the user and group ownership of the `/etc/ssh/sshd_config` file are incorrect, run the following command to correct them:

```
# chown root:root /etc/ssh/sshd_config
```

If the permissions are incorrect, run the following command to correct them:

```
# chmod 600 /etc/ssh/sshd_config
```

<a id="rec-6-2-4"></a>

### 6.2.4 Disable SSH X11 Forwarding (Scored)

*PDF pages 121-121*

#### Profile Applicability

  Level 1

#### Description

The X11Forwarding parameter provides the ability to tunnel X11 traffic through the connection to enable remote graphic connections.

#### Rationale

Disable X11 forwarding unless there is an operational requirement to use X11 applications directly. There is a small risk that the remote X11 servers of users who are logged in via SSH with X11 forwarding could be compromised by other users on the X11 server. Note that even if X11 forwarding is disabled, users can always install their own forwarders.

#### Audit

To verify the correct SSH setting, run the following command and verify that the output is as shown:

```
# grep "^X11Forwarding" /etc/ssh/sshd_config
X11Forwarding no
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
X11Forwarding no
```

<a id="rec-6-2-5"></a>

### 6.2.5 Set SSH MaxAuthTries to 4 or Less (Scored)

*PDF pages 121-122*

#### Profile Applicability

  Level 1

#### Description

The `MaxAuthTries` parameter specifies the maximum number of authentication attempts permitted per connection. When the login failure count reaches half the number, error messages will be written to the `syslog` file detailing the login failure.

#### Rationale

Setting the `MaxAuthTries` parameter to a low number will minimize the risk of successful brute force attacks to the SSH server. While the recommended setting is 4, it is set the number based on site policy.

#### Audit

To verify the correct SSH setting, run the following command and verify that the output is as shown:

```
# grep "^MaxAuthTries" /etc/ssh/sshd_config
MaxAuthTries 4
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
MaxAuthTries 4
```

<a id="rec-6-2-6"></a>

### 6.2.6 Set SSH IgnoreRhosts to Yes (Scored)

*PDF pages 122-123*

#### Profile Applicability

  Level 1

#### Description

The `IgnoreRhosts` parameter specifies that `.rhosts` and `.shosts` files will not be used in `RhostsRSAAuthentication` or `HostbasedAuthentication`.

#### Rationale

Setting this parameter forces users to enter a password when authenticating with ssh.

#### Audit

To verify the correct SSH setting, run the following command and verify that the output is as shown:

```
# grep "^IgnoreRhosts" /etc/ssh/sshd_config
IgnoreRhosts yes
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
IgnoreRhosts yes
```

<a id="rec-6-2-7"></a>

### 6.2.7 Set SSH HostbasedAuthentication to No (Scored)

*PDF pages 123-123*

#### Profile Applicability

  Level 1

#### Description

The `HostbasedAuthentication` parameter specifies if authentication is allowed through trusted hosts via the user of `.rhosts`, or `/etc/hosts.equiv`, along with successful public key client host authentication. This option only applies to SSH Protocol Version 2.

#### Rationale

Even though the `.rhosts` files are ineffective if support is disabled in `/etc/pam.conf`, disabling the ability to use `.rhosts` files in SSH provides an additional layer of protection .

#### Audit

To verify the correct SSH setting, run the following command and verify that the output is as shown:

```
# grep "^HostbasedAuthentication" /etc/ssh/sshd_config
HostbasedAuthentication no
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
HostbasedAuthentication no
```

<a id="rec-6-2-8"></a>

### 6.2.8 Disable SSH Root Login (Scored)

*PDF pages 123-124*

#### Profile Applicability

  Level 1

#### Description

The `PermitRootLogin` parameter specifies if the root user can log in using ssh(1). The default is no.

#### Rationale

Disallowing root logins over SSH requires server admins to authenticate using their own individual account, then escalating to root via `sudo` or `su`. This in turn limits opportunity for non-repudiation and provides a clear audit trail in the event of a security incident

#### Audit

To verify the correct SSH setting, run the following command and verify that the output is as shown:

```
# grep "^PermitRootLogin" /etc/ssh/sshd_config
PermitRootLogin no
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
PermitRootLogin no
```

<a id="rec-6-2-9"></a>

### 6.2.9 Set SSH PermitEmptyPasswords to No (Scored)

*PDF pages 124-125*

#### Profile Applicability

  Level 1

#### Description

The `PermitEmptyPasswords` parameter specifies if the server allows login to accounts with empty password strings.

#### Rationale

Disallowing remote shell access to accounts that have an empty password reduces the probability of unauthorized access to the system

#### Audit

To verify the correct SSH setting, run the following command and verify that the output is as shown:

```
# grep "^PermitEmptyPasswords" /etc/ssh/sshd_config
PermitEmptyPasswords no
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
PermitEmptyPasswords no
```

<a id="rec-6-2-10"></a>

### 6.2.10 Do Not Allow Users to Set Environment Options (Scored)

*PDF pages 125-125*

#### Profile Applicability

  Level 1

#### Description

The `PermitUserEnvironment` option allows users to present environment options to the `ssh` daemon.

#### Rationale

Permitting users the ability to set environment variables through the SSH daemon could potentially allow users to bypass security controls (e.g. setting an execution path that has `ssh` executing trojaned programs).

#### Audit

To verify the correct SSH setting, run the following command and verify that the output is as shown:

```
# grep PermitUserEnvironment /etc/ssh/sshd_config
PermitUserEnvironment no
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
PermitUserEnvironment no
```

<a id="rec-6-2-11"></a>

### 6.2.11 Use Only Approved Cipher in Counter Mode (Scored)

*PDF pages 125-126*

#### Profile Applicability

  Level 1

#### Description

This variable limits the types of ciphers that SSH can use during communication.

#### Rationale

Based on research conducted at various institutions, it was determined that the symmetric portion of the SSH Transport Protocol (as described in RFC 4253) has security weaknesses that allowed recovery of up to 32 bits of plaintext from a block of ciphertext that was encrypted with the Cipher Block Chaining (CBC) method. From that research, new Counter mode algorithms (as described in RFC4344) were designed that are not vulnerable to these types of attacks and these algorithms are now recommended for standard use.

#### Audit

To verify the correct SSH setting, run the following command and verify that the output is as shown:

```
# grep "Ciphers" /etc/ssh/sshd_config
Ciphers aes128-ctr,aes192-ctr,aes256-ctr
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
Ciphers aes128-ctr,aes192-ctr,aes256-ctr
```

#### References

1. For more information on the Counter mode algorithms, read RFC4344 at http://www.ietf.org/rfc/rfc4344.txt.

<a id="rec-6-2-12"></a>

### 6.2.12 Set Idle Timeout Interval for User Login (Scored)

*PDF pages 126-127*

#### Profile Applicability

  Level 1

#### Description

The two options `ClientAliveInterval` and `ClientAliveCountMax` control the timeout of ssh sessions. When the `ClientAliveInterval` variable is set, ssh sessions that have no activity for the specified length of time are terminated. When the `ClientAliveCountMax` variable is set, `sshd` will send client alive messages at every `ClientAliveInterval` interval. When the number of consecutive client alive messages are sent with no response from the client, the `ssh` session is terminated. For example, if the `ClientAliveInterval` is set to 15 seconds and the `ClientAliveCountMax` is set to 3, the client `ssh` session will be terminated after 45 seconds of idle time.

#### Rationale

Having no timeout value associated with a connection could allow an unauthorized user access to another user's `ssh` session (e.g. user walks away from their computer and doesn't lock the screen). Setting a timeout value at least reduces the risk of this happening..

While the recommended setting is 300 seconds (5 minutes), set this timeout value based on site policy. The recommended setting for `ClientAliveCountMax` is 0. In this case, the client session will be terminated after 5 minutes of idle time and no keepalive messages will be sent.

#### Audit

To verify the correct SSH setting, run the following command and verify that the output is as shown:

```
# grep "^ClientAliveInterval" /etc/ssh/sshd_config
ClientAliveInterval 300
# grep "^ClientAliveCountMax" /etc/ssh/sshd_config
ClientAliveCountMax 0
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
ClientAliveInterval 300
ClientAliveCountMax 0
```

<a id="rec-6-2-13"></a>

### 6.2.13 Limit Access via SSH (Scored)

*PDF pages 127-129*

#### Profile Applicability

  Level 1

#### Description

There are several options available to limit which users and group can access the system via SSH. It is recommended that at least of the following options be leveraged:

```
AllowUsers
```

The `AllowUsers` variable gives the system administrator the option of allowing specific users to `ssh` into the system. The list consists of comma separated user names. Numeric userIDs are not recognized with this variable. If a system administrator wants to restrict user access further by only allowing the allowed users to log in from a particular host, the entry can be specified in the form of user@host.

```
AllowGroups
```

The `AllowGroups` variable gives the system administrator the option of allowing specific groups of users to `ssh` into the system. The list consists of comma separated user names. Numeric groupIDs are not recognized with this variable.

```
DenyUsers
```

The `DenyUsers` variable gives the system administrator the option of denying specific users to `ssh` into the system. The list consists of comma separated user names. Numeric userIDs are not recognized with this variable. If a system administrator wants to restrict user access further by specifically denying a user's access from a particular host, the entry can be specified in the form of user@host.

```
DenyGroups
```

The `DenyGroups` variable gives the system administrator the option of denying specific groups of users to `ssh` into the system. The list consists of comma separated group names. Numeric groupIDs are not recognized with this variable.

#### Rationale

Restricting which users can remotely access the system via SSH will help ensure that only authorized users access the system.

#### Audit

To verify the correct SSH setting, run the following command and verify that the output is as shown:

```
# grep "^AllowUsers" /etc/ssh/sshd_config
AllowUsers <userlist>

# grep "^AllowGroups" /etc/ssh/sshd_config
AllowGroups <grouplist>

# grep "^DenyUsers" /etc/ssh/sshd_config
DenyUsers <userlist>
# grep "^DenyGroups" /etc/ssh/sshd_config
DenyGroups <grouplist>
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set one or more of the parameter as follows:

```
AllowUsers <userlist>
AllowGroups <grouplist>
DenyUsers <userlist>
DenyGroups <grouplist>
```

<a id="rec-6-2-14"></a>

### 6.2.14 Set SSH Banner (Scored)

*PDF pages 129-129*

#### Profile Applicability

  Level 1

#### Description

The `Banner` parameter specifies a file whose contents must be sent to the remote user before authentication is permitted. By default, no banner is displayed.

#### Rationale

Banners are used to warn connecting users of the particular site's policy regarding connection. Consult with your legal department for the appropriate warning banner for your site.

#### Audit

To verify the correct SSH setting, run the following command and verify that `<bannerfile>` is either `/etc/issue` or `/etc/issue.net`:

```
# grep "^Banner" /etc/ssh/sshd_config
Banner <bannerfile>
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
Banner /etc/issue.net
```

## 6.3 Configure PAM

PAM (Pluggable Authentication Modules) is a service that implements modular authentication modules on UNIX systems. PAM is implemented as a set of shared objects that are loaded and executed when a program needs to authenticate a user. Files for PAM are typically located in the `/etc/pam.d` directory. PAM must be carefully configured to secure system authentication. While this section covers some of PAM, please consult other PAM resources to fully understand the configuration capabilities.

<a id="rec-6-3-1"></a>

### 6.3.1 Upgrade Password Hashing Algorithm to SHA-512 (Scored)

*PDF pages 130-131*

#### Profile Applicability

  Level 1

#### Description

The commands below change password encryption from `md5` to `sha512` (a much stronger hashing algorithm). All existing accounts will need to perform a password change to upgrade the stored hashes to the new algorithm.

#### Rationale

The SHA-512 algorithm provides much stronger hashing than MD5, thus providing additional protection to the system by increasing the level of effort for an attacker to successfully determine passwords.

Note that these change only apply to accounts configured on the local system.

#### Audit

Perform the following to determine if the password-hashing algorithm is set to SHA-512:

```
# authconfig --test | grep hashing | grep sha512
```

If the above command emits no output then the system is not configured as recommended

#### Remediation

Perform the following to configure the system as recommended:

```
# authconfig --passalgo=sha512 --update
```

**Note:** If it is determined that the password algorithm being used is not SHA-512, once it is changed, it is recommended that all userID's be immediately expired and forced to change their passwords on next login. To accomplish that, the following commands can be used.

Any system accounts that need to be expired should be carefully done separately by the system administrator to prevent any potential problems.

```
# cat /etc/passwd | awk -F: '( $3 >=500 && $1 != "nfsnobody" ) { print $1 }' | xargs -n 1 chage -d 0
```

<a id="rec-6-3-2"></a>

### 6.3.2 Set Password Creation Requirement Parameters Using pam_cracklib (Scored)

*PDF pages 131-132*

#### Profile Applicability

  Level 1

#### Description

The `pam_cracklib` module checks of the strength of passwords. It performs checks such as making sure a password is not a dictionary word, it is a certain length, contains a mix of characters (e.g. alphabet, numeric, other) and more. The following are definitions of the `pam_cracklib.so` options.

 `try_first_pass` - retrieve the password from a previous stacked PAM module. If not available, then prompt the user for a password.  `retry=3` - Allow 3 tries before sending back a failure.  `minlen=14` - password must be 14 characters or more  `dcredit=-1` - provide at least 1 digit  `ucredit=-1` - provide at least one uppercase character  `ocredit=-1` - provide at least one special character  `lcredit=-1` - provide at least one lowercase character

The setting shown above is one possible policy. Alter these values to conform to your own organization's password policies.

#### Rationale

Strong passwords protect systems from being hacked through brute force methods.

#### Audit

Perform the following to determine the current settings in the `pam_cracklib.so` file.

```
# grep pam_cracklib.so /etc/pam.d/system-auth
password required pam_cracklib.so try_first_pass retry=3 minlen=14 dcredit=-1 ucredit=-1 ocredit=-1 lcredit=-1
```

#### Remediation

Set the `pam_cracklib.so` parameters as follows in `/etc/pam.d/system-auth`:

```
password required pam_cracklib.so try_first_pass retry=3 minlen=14 dcredit=-1 ucredit=-1 ocredit=-1 lcredit=-1
```

<a id="rec-6-3-3"></a>

### 6.3.3 Set Lockout for Failed Password Attempts (Not Scored)

*PDF pages 132-133*

#### Profile Applicability

  Level 1

#### Description

Lock out userIDs after n unsuccessful consecutive login attempts. The first sets of changes are made to the main PAM configuration files `/etc/pam.d/system-auth` and `/etc/pam.d/password-auth`. The second set of changes are applied to the program specific PAM configuration file (in this case, the `ssh` daemon). The second set of changes must be applied to each program that will lock out userID's.

Set the lockout number to the policy in effect at your site.

#### Rationale

Locking out userIDs after n unsuccessful consecutive login attempts mitigates brute force password attacks against your systems.

#### Audit

Perform the following to determine the current settings for userID lockout.

```
# grep "pam_faillock" /etc/pam.d/password-auth
auth required pam_faillock.so preauth audit silent deny=5 unlock_time=900
auth [default=die] pam_faillock.so authfail audit deny=5 unlock_time=900
auth sufficient pam_faillock.so authsucc audit deny=5 unlock_time=900
# grep "pam_unix.so" /etc/pam.d/password-auth | grep success=1
auth [success=1 default=bad] pam_unix.so

# grep "pam_faillock" /etc/pam.d/system-auth
auth required pam_faillock.so preauth audit silent deny=5 unlock_time=900
auth [default=die] pam_faillock.so authfail audit deny=5 unlock_time=900
auth sufficient pam_faillock.so authsucc audit deny=5 unlock_time=900
# grep "pam_unix.so" /etc/pam.d/system-auth | grep success=1
auth [success=1 default=bad] pam_unix.so
```

#### Remediation

Edit the `/etc/pam.d/password-auth` and `/etc/pam.d/system-auth` files and add the "auth" lines as highlighted below:

```
# cat /etc/pam.d/password-auth
#%PAM-1.0
# This file is auto-generated.
# User changes will be destroyed the next time authconfig is run.
auth required pam_env.so
auth required pam_faillock.so preauth audit silent deny=5 unlock_time=900
auth [success=1 default=bad] pam_unix.so
auth [default=die] pam_faillock.so authfail audit deny=5 unlock_time=900
auth sufficient pam_faillock.so authsucc audit deny=5 unlock_time=900
auth required pam_deny.so

# cat /etc/pam.d/system-auth
#%PAM-1.0
# This file is auto-generated.
# User changes will be destroyed the next time authconfig is run.
auth required pam_env.so
auth required pam_faillock.so preauth audit silent deny=5 unlock_time=900
auth [success=1 default=bad] pam_unix.so
auth [default=die] pam_faillock.so authfail audit deny=5 unlock_time=900
auth sufficient pam_faillock.so authsucc audit deny=5 unlock_time=900
auth required pam_deny.so
```

**Note:** If a user has been locked out because they have reached the maximum consecutive failure count defined by `deny=` in the `pam_faillock.so` module, the user can be unlocked by issuing the command `/usr/sbin/faillock -u --reset`. This command sets the failed count to 0, effectively unlocking the userid.

<a id="rec-6-3-4"></a>

### 6.3.4 Limit Password Reuse (Scored)

*PDF pages 133-134*

#### Profile Applicability

  Level 1

#### Description

The `/etc/security/opasswd` file stores the users' old passwords and can be checked to ensure that users are not recycling recent passwords.

#### Rationale

Forcing users not to reuse their past 5 passwords make it less likely that an attacker will be able to guess the password.

Note that these change only apply to accounts configured on the local system.

#### Audit

Perform the following to determine the current setting for reuse of older passwords:

```
# grep "remember" /etc/pam.d/system_auth
password sufficient pam_unix.so remember=5
```

#### Remediation

Set the `pam_unix.so remember` parameter to `5` in `/etc/pam.d/system_auth`:

```
password sufficient pam_unix.so remember=5
```

<a id="rec-6-4"></a>

### 6.4 Restrict root Login to System Console (Not Scored)

*PDF pages 134-134*

#### Profile Applicability

  Level 1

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

<a id="rec-6-5"></a>

### 6.5 Restrict Access to the su Command (Scored)

*PDF pages 134-135*

#### Profile Applicability

  Level 1

#### Description

The `su` command allows a user to run a command or shell as another user. The program has been superseded by `sudo`, which allows for more granular control over privileged access. Normally, the `su` command can be executed by any user. By uncommenting the `pam_wheel.so` statement in `/etc/pam.d/su`, the `su` command will only allow users in the wheel group to execute `su`.

#### Rationale

Restricting the use of `su`, and using `sudo` in its place, provides system administrators better control of the escalation of user privileges to execute privileged commands. The sudo utility also provides a better logging and audit mechanism, as it can log each command executed via `sudo`, whereas `su` can only record that a user executed the `su` program.

#### Audit

```
# grep pam_wheel.so /etc/pam.d/su
auth required pam_wheel.so use_uid
# grep wheel /etc/group
wheel:x:10:root, <user list>
```

#### Remediation

Set the `pam_wheel.so` parameters as follows in `/etc/pam.d/su`:

```
auth required pam_wheel.so use_uid
```

Set the proper list of users to be included in the `wheel` group in `/etc/groups`.
