# CIS SUSE Linux Enterprise 11 Benchmark v2.1.1

[Back to index](../README.md)

## 5 Access, Authentication and Authorization

## 5.1 Configure cron

<a id="rec-5-1-1"></a>

### 5.1.1 Ensure cron daemon is enabled (Automated)

*PDF pages 261-261*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `cron` daemon is used to execute batch jobs on the system.

#### Rationale

While there may not be user jobs that need to be run on the system, the system does have maintenance jobs that may include security monitoring that have to run, and `cron` is used to execute them.

#### Audit

Run the following command and verify runlevels 2 through 5 are "on":

```
# chkconfig --list cron
cron                      0:off  1:off  2:on   3:on   4:on   5:on   6:off
```

#### Remediation

Run the following command to enable `cron`:

```
# chkconfig cron on
```

<a id="rec-5-1-2"></a>

### 5.1.2 Ensure permissions on /etc/crontab are configured (Automated)

*PDF pages 262-262*

> **Derived for automation** (not CIS text): /etc/crontab owner=root group=root; /etc/crontab mode=og-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/crontab` file is used by `cron` to control its own jobs. The commands in this item make sure that root is the user and group owner of the file and that only the owner can access the file.

#### Rationale

This file contains information on what system jobs are run by cron. Write access to these files could provide unprivileged users with the ability to elevate their privileges. Read access to these files could provide users with the ability to gain insight on system jobs that run on the system and could provide them a way to gain unauthorized privileged access.

#### Audit

Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` does not grant permissions to `group` or `other`:

```
# stat /etc/crontab
Access: (0600/-rw-------)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following commands to set ownership and permissions on `/etc/crontab`:

```
# chown root:root /etc/crontab
# chmod og-rwx /etc/crontab
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-5-1-3"></a>

### 5.1.3 Ensure permissions on /etc/cron.hourly are configured (Automated)

*PDF pages 263-264*

> **Derived for automation** (not CIS text): /etc/cron.hourly owner=root group=root; /etc/cron.hourly mode=og-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

This directory contains system `cron` jobs that need to run on an hourly basis. The files in this directory cannot be manipulated by the `crontab` command, but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory.

#### Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.

#### Audit

Run the following command and verify `UID` and `GID` are both `0/root` and `Access` does not grant permissions to `group` or `other`:

```
# stat /etc/cron.hourly
Access: (0700/-rw-------)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following commands to set ownership and permissions on `/etc/cron.hourly`:

```
# chown root:root /etc/cron.hourly
# chmod og-rwx /etc/cron.hourly
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-5-1-4"></a>

### 5.1.4 Ensure permissions on /etc/cron.daily are configured (Automated)

*PDF pages 265-266*

> **Derived for automation** (not CIS text): /etc/cron.daily owner=root group=root; /etc/cron.daily mode=og-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/cron.daily` directory contains system cron jobs that need to run on a daily basis. The files in this directory cannot be manipulated by the `crontab` command, but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory.

#### Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.

#### Audit

Run the following command and verify `UID` and `GID` are both `0/root` and `Access` does not grant permissions to `group` or `other` :

```
# stat /etc/cron.daily
Access: (0700/-rw-------)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following commands to set ownership and permissions on `/etc/cron.daily`:

```
# chown root:root /etc/cron.daily
# chmod og-rwx /etc/cron.daily
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-5-1-5"></a>

### 5.1.5 Ensure permissions on /etc/cron.weekly are configured (Automated)

*PDF pages 267-268*

> **Derived for automation** (not CIS text): /etc/cron.weekly owner=root group=root; /etc/cron.weekly mode=og-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/cron.weekly` directory contains system cron jobs that need to run on a weekly basis. The files in this directory cannot be manipulated by the `crontab` command, but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory.

#### Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.

#### Audit

Run the following command and verify `UID` and `GID` are both `0/root` and `Access` does not grant permissions to `group` or `other` :

```
# stat /etc/cron.weekly
Access: (0700/-rw-------)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following commands to set ownership and permissions on `/etc/cron.weekly` :

```
# chown root:root /etc/cron.weekly
# chmod og-rwx /etc/cron.weekly
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-5-1-6"></a>

### 5.1.6 Ensure permissions on /etc/cron.monthly are configured (Automated)

*PDF pages 269-270*

> **Derived for automation** (not CIS text): /etc/cron.monthly owner=root group=root; /etc/cron.monthly mode=og-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/cron.monthly` directory contains system cron jobs that need to run on a monthly basis. The files in this directory cannot be manipulated by the `crontab` command, but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory.

#### Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.

#### Audit

Run the following command and verify `UID` and `GID` are both `0/root` and `Access` does not grant permissions to `group` or `other`:

```
# stat /etc/cron.monthly
Access: (0700/-rw-------)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following commands to set ownership and permissions on `/etc/cron.monthly`:

```
# chown root:root /etc/cron.monthly
# chmod og-rwx /etc/cron.monthly
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-5-1-7"></a>

### 5.1.7 Ensure permissions on /etc/cron.d are configured (Automated)

*PDF pages 271-272*

> **Derived for automation** (not CIS text): /etc/cron.d owner=root group=root; /etc/cron.d mode=og-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/cron.d` directory contains system `cron` jobs that need to run in a similar manner to the hourly, daily weekly and monthly jobs from `/etc/crontab` , but require more granular control as to when they run. The files in this directory cannot be manipulated by the `crontab` command, but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory.

#### Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.

#### Audit

Run the following command and verify `UID` and `GID` are both `0/root` and `Access` does not grant permissions to `group` or `other`:

```
# stat /etc/cron.d
Access: (0700/-rw-------)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following commands to set ownership and permissions on `/etc/cron.d`:

```
# chown root:root /etc/cron.d
# chmod og-rwx /etc/cron.d
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-5-1-8"></a>

### 5.1.8 Ensure at/cron is restricted to authorized users (Automated)

*PDF pages 273-274*

> **Derived for automation** (not CIS text): /etc/cron.allow mode=og-rwx; /etc/at.allow mode=og-rwx; /etc/cron.allow owner=root group=root

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Configure `/etc/cron.allow` and `/etc/at.allow` to allow specific users to use these services. If `/etc/cron.allow` or `/etc/at.allow` do not exist, then `/etc/at.deny` and `/etc/cron.deny` are checked. Any user not specifically defined in those files is allowed to use at and cron. By removing the files, only users in `/etc/cron.allow` and `/etc/at.allow` are allowed to use at and cron. Note that even though a given user is not listed in `cron.allow` , cron jobs can still be run as that user. The `cron.allow` file only controls administrative access to the crontab command for scheduling and modifying cron jobs.

#### Rationale

On many systems, only the system administrator is authorized to schedule `cron` jobs. Using the `cron.allow` file to control who can run `cron` jobs enforces this policy. It is easier to manage an allow list than a deny list. In a deny list, you could potentially add a user ID to the system and forget to add it to the deny files.

#### Audit

Run the following commands and ensure `/etc/cron.deny` and `/etc/at.deny` do not exist:

```
# stat /etc/cron.deny
stat: cannot stat `/etc/cron.deny': No such file or directory
# stat /etc/at.deny
stat: cannot stat` /etc/at.deny': No such file or directory
```

Run the following command and verify `UID` and `GID` are both `0/root` and `Access` does not grant permissions to `group` or `other` for both `/etc/cron.allow` and `/etc/at.allow`:

```
# stat /etc/cron.allow
Access: (0600/-rw-------)  Uid: (    0/    root)   Gid: (    0/    root)
# stat /etc/at.allow
Access: (0600/-rw-------)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following commands to remove `/etc/cron.deny` and `/etc/at.deny` and create and set permissions and ownership for `/etc/cron.allow` and `/etc/at.allow`:

```
# rm /etc/cron.deny

# rm /etc/at.deny

# touch /etc/cron.allow

# touch /etc/at.allow

# chmod og-rwx /etc/cron.allow

# chmod og-rwx /etc/at.allow

# chown root:root /etc/cron.allow

# chown root:root /etc/at.allow
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 16 Account Monitoring and Control<br>Account Monitoring and Control |  |  |  |

## 5.2 SSH Server Configuration

SSH is a secure, encrypted replacement for common login services such as `telnet`, `ftp`, `rlogin`, `rsh`, and `rcp`. It is strongly recommended that sites abandon older clear-text login protocols and use SSH to prevent session hijacking and sniffing of sensitive data off the network.

**Note:** The recommendations in this section only apply if the SSH daemon is installed on the system, if remote access is not required the SSH daemon can be removed and this section skipped.

**Note:** Once all configuration changes have been made to `/etc/ssh/sshd_config`, the sshd configuration must be reloaded:

```
# service sshd reload
```

<a id="rec-5-2-1"></a>

### 5.2.1 Ensure permissions on /etc/ssh/sshd_config are configured (Automated)

*PDF pages 276-276*

> **Derived for automation** (not CIS text): /etc/ssh/sshd_config owner=root group=root; /etc/ssh/sshd_config mode=og-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/ssh/sshd_config` file contains configuration specifications for `sshd`. The command below sets the owner and group of the file to root.

#### Rationale

The `/etc/ssh/sshd_config` file needs to be protected from unauthorized changes by non-privileged users.

#### Audit

Run the following command and verify `UID` and `GID` are both `0/root` and `Access` does not grant permissions to `group` or `other`:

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-5-2-2"></a>

### 5.2.2 Ensure SSH Protocol is set to 2 (Automated)

*PDF pages 277-277*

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
# grep "^Protocol" /etc/ssh/sshd_config
Protocol 2
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
Protocol 2
```

<a id="rec-5-2-3"></a>

### 5.2.3 Ensure SSH LogLevel is set to INFO (Automated)

*PDF pages 278-279*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `INFO` parameter specifies that login and logout activity will be logged.

#### Rationale

SSH provides several logging levels with varying amounts of verbosity. `DEBUG` is specifically not recommended other than strictly for debugging SSH communications since it provides so much data that it is difficult to identify important security information. `INFO` level is the basic level that only records login activity of SSH users. In many situations, such as Incident Response, it is important to determine when a particular user was active on a system. The logout record can eliminate those users who disconnected, which helps narrow the field.

#### Audit

Run the following command and verify that output matches:

```
# grep "^LogLevel" /etc/ssh/sshd_config
LogLevel INFO
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
LogLevel INFO
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-5-2-4"></a>

### 5.2.4 Ensure SSH X11 forwarding is disabled (Automated)

*PDF pages 280-280*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The X11Forwarding parameter provides the ability to tunnel X11 traffic through the connection to enable remote graphic connections.

#### Rationale

Disable X11 forwarding unless there is an operational requirement to use X11 applications directly. There is a small risk that the remote X11 servers of users who are logged in via SSH with X11 forwarding could be compromised by other users on the X11 server. Note that even if X11 forwarding is disabled, users can always install their own forwarders.

#### Audit

Run the following command and verify that output matches:

```
# grep "^X11Forwarding" /etc/ssh/sshd_config
X11Forwarding no
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
X11Forwarding no
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-5-2-5"></a>

### 5.2.5 Ensure SSH MaxAuthTries is set to 4 or less (Automated)

*PDF pages 281-281*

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
# grep "^MaxAuthTries" /etc/ssh/sshd_config
MaxAuthTries 4
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
MaxAuthTries 4
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 16.13 Alert on Account Login Behavior Deviation<br>Alert when users deviate from normal login behavior, such as time-of-day, workstation location and duration. |  |  | ● |

<a id="rec-5-2-6"></a>

### 5.2.6 Ensure SSH IgnoreRhosts is enabled (Automated)

*PDF pages 282-282*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `IgnoreRhosts` parameter specifies that `.rhosts` and `.shosts` files will not be used in `RhostsRSAAuthentication` or `HostbasedAuthentication` .

#### Rationale

Setting this parameter forces users to enter a password when authenticating with ssh.

#### Audit

Run the following command and verify that output matches:

```
# grep "^IgnoreRhosts" /etc/ssh/sshd_config
IgnoreRhosts yes
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
IgnoreRhosts yes
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-5-2-7"></a>

### 5.2.7 Ensure SSH HostbasedAuthentication is disabled (Automated)

*PDF pages 283-283*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `HostbasedAuthentication` parameter specifies if authentication is allowed through trusted hosts via the user of `.rhosts` , or `/etc/hosts.equiv` , along with successful public key client host authentication. This option only applies to SSH Protocol Version 2.

#### Rationale

Even though the `.rhosts` files are ineffective if support is disabled in `/etc/pam.conf`, disabling the ability to use `.rhosts` files in SSH provides an additional layer of protection.

#### Audit

Run the following command and verify that output matches:

```
# grep "^HostbasedAuthentication" /etc/ssh/sshd_config HostbasedAuthentication no
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
HostbasedAuthentication no
```

<a id="rec-5-2-8"></a>

### 5.2.8 Ensure SSH root login is disabled (Automated)

*PDF pages 284-284*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `PermitRootLogin` parameter specifies if the root user can log in using ssh(1). The default is no.

#### Rationale

Disallowing root logins over SSH requires system admins to authenticate using their own individual account, then escalating to root via `sudo` or `su`. This in turn limits opportunity for non-repudiation and provides a clear audit trail in the event of a security incident

#### Audit

Run the following command and verify that output matches:

```
# grep "^PermitRootLogin" /etc/ssh/sshd_config
PermitRootLogin no
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
PermitRootLogin no
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts<br>Restrict administrator privileges to dedicated administrator accounts on enterprise assets. Conduct general computing activities, such as internet browsing, email, and productivity suite use, from the user’s primary, non-privileged account. | ● | ● | ● |
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

<a id="rec-5-2-9"></a>

### 5.2.9 Ensure SSH PermitEmptyPasswords is disabled (Automated)

*PDF pages 285-285*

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
# grep "^PermitEmptyPasswords" /etc/ssh/sshd_config
PermitEmptyPasswords no
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
PermitEmptyPasswords no
```

<a id="rec-5-2-10"></a>

### 5.2.10 Ensure SSH PermitUserEnvironment is disabled (Automated)

*PDF pages 286-286*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `PermitUserEnvironment` option allows users to present environment options to the `ssh` daemon.

#### Rationale

Permitting users the ability to set environment variables through the SSH daemon could potentially allow users to bypass security controls (e.g. setting an execution path that has `ssh` executing trojan'd programs)

#### Audit

Run the following command and verify that output matches:

```
# grep PermitUserEnvironment /etc/ssh/sshd_config
PermitUserEnvironment no
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
PermitUserEnvironment no
```

<a id="rec-5-2-11"></a>

### 5.2.11 Ensure only approved MAC algorithms are used (Automated)

*PDF pages 287-288*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

This variable limits the types of MAC algorithms that SSH can use during communication.

#### Rationale

MD5 and 96-bit MAC algorithms are considered weak and have been shown to increase exploitability in SSH downgrade attacks. Weak algorithms continue to have a great deal of attention as a weak spot that can be exploited with expanded computing power. An attacker that breaks the algorithm could take advantage of a MiTM position to decrypt the SSH tunnel and capture credentials and information

#### Audit

Run the following command and verify that output does not contain any unlisted MAC algorithms:

```
# grep "MACs" /etc/ssh/sshd_config
MACs hmac-sha2-512-etm@openssh.com,hmac-sha2-256-etm@openssh.com,umac-128-etm@openssh.com,hmac-sha2-512,hmac-sha2-256,umac-128@openssh.com,curve25519-sha256@libssh.org,diffie-hellman-group-exchange-sha256
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter in accordance with site policy. The following includes all supported and accepted MACs:

```
MACs hmac-sha2-512,hmac-sha2-256
```

#### References

1. More information on SSH downgrade attacks can be found here: http://www.mitls.org/pages/attacks/SLOTH

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |
| v7 | 16.5 Encrypt Transmittal of Username and Authentication Credentials<br>Ensure that all account usernames and authentication credentials are transmitted across networks using encrypted channels. |  | ● | ● |

#### Additional Information

Some organizations may have stricter requirements for approved ciphers. Ensure that MACs used are in compliance with site policy.

<a id="rec-5-2-12"></a>

### 5.2.12 Ensure SSH Idle Timeout Interval is configured (Automated)

*PDF pages 289-290*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The two options `ClientAliveInterval` and `ClientAliveCountMax` control the timeout of ssh sessions. When the `ClientAliveInterval` variable is set, ssh sessions that have no activity for the specified length of time are terminated. When the `ClientAliveCountMax` variable is set, `sshd` will send client alive messages at every `ClientAliveInterval` interval.

When the number of consecutive client alive messages are sent with no response from the client, the `ssh` session is terminated. For example, if the `ClientAliveInterval` is set to 15 seconds and the `ClientAliveCountMax` is set to 3, the client `ssh` session will be terminated after 45 seconds of idle time.

#### Rationale

Having no timeout value associated with a connection could allow an unauthorized user access to another user's `ssh` session (e.g. user walks away from their computer and doesn't lock the screen). Setting a timeout value at least reduces the risk of this happening.

While the recommended setting is 300 seconds (5 minutes), set this timeout value based on site policy. The recommended setting for `ClientAliveCountMax` is 0. In this case, the client session will be terminated after 5 minutes of idle time and no keepalive messages will be sent.

#### Audit

Run the following commands and verify `ClientAliveInterval` is between 1 and 300 and `ClientAliveCountMax` is 3 or less:

```
# grep "^ClientAliveInterval" /etc/ssh/sshd_config
ClientAliveInterval 300
# grep "^ClientAliveCountMax" /etc/ssh/sshd_config
ClientAliveCountMax 0
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameters according to site policy:

```
ClientAliveInterval 300
ClientAliveCountMax 0
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

<a id="rec-5-2-13"></a>

### 5.2.13 Ensure SSH LoginGraceTime is set to one minute or less (Automated)

*PDF pages 291-291*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `LoginGraceTime` parameter specifies the time allowed for successful authentication to the SSH server. The longer the Grace period is the more open unauthenticated connections can exist. Like other session controls in this session the Grace Period should be limited to appropriate organizational limits to ensure the service is available for needed access.

#### Rationale

Setting the `LoginGraceTime` parameter to a low number will minimize the risk of successful brute force attacks to the SSH server. It will also limit the number of concurrent unauthenticated connections While the recommended setting is 60 seconds (1 Minute), set the number based on site policy.

#### Audit

Run the following command and verify that output `LoginGraceTime` is between 1 and 60:

```
# grep "^LoginGraceTime" /etc/ssh/sshd_config
LoginGraceTime 60
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
LoginGraceTime 60
```

<a id="rec-5-2-14"></a>

### 5.2.14 Ensure SSH access is limited (Automated)

*PDF pages 292-293*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

There are several options available to limit which users and group can access the system via SSH. It is recommended that at least one of the following options be leveraged:

```
AllowUsers
```

The `AllowUsers` variable gives the system administrator the option of allowing specific users to `ssh` into the system. The list consists of space separated user names. Numeric user IDs are not recognized with this variable. If a system administrator wants to restrict user access further by only allowing the allowed users to log in from a particular host, the entry can be specified in the form of user@host.

```
AllowGroups
```

The `AllowGroups` variable gives the system administrator the option of allowing specific groups of users to `ssh` into the system. The list consists of space separated group names. Numeric group IDs are not recognized with this variable.

```
DenyUsers
```

The `DenyUsers` variable gives the system administrator the option of denying specific users to `ssh` into the system. The list consists of space separated user names. Numeric user IDs are not recognized with this variable. If a system administrator wants to restrict user access further by specifically denying a user's access from a particular host, the entry can be specified in the form of user@host.

```
DenyGroups
```

The `DenyGroups` variable gives the system administrator the option of denying specific groups of users to `ssh` into the system. The list consists of space separated group names. Numeric group IDs are not recognized with this variable.

#### Rationale

Restricting which users can remotely access the system via SSH will help ensure that only authorized users access the system.

#### Audit

Run the following commands and verify that output matches for at least one:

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

Edit the `/etc/ssh/sshd_config` file to set one or more of the parameters as follows:

```
AllowUsers <userlist>
AllowGroups <grouplist>
DenyUsers <userlist>
DenyGroups <grouplist>
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v8 | 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts<br>Restrict administrator privileges to dedicated administrator accounts on enterprise assets. Conduct general computing activities, such as internet browsing, email, and productivity suite use, from the user’s primary, non-privileged account. | ● | ● | ● |
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

<a id="rec-5-2-15"></a>

### 5.2.15 Ensure SSH warning banner is configured (Automated)

*PDF pages 294-294*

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
# grep "^Banner" /etc/ssh/sshd_config
Banner /etc/issue.net
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter as follows:

```
Banner /etc/issue.net
```

## 5.3 Configure PAM

PAM (Pluggable Authentication Modules) is a service that implements modular authentication modules on UNIX systems. PAM is implemented as a set of shared objects that are loaded and executed when a program needs to authenticate a user. Files for PAM are typically located in the `/etc/pam.d` directory. PAM must be carefully configured to secure system authentication. While this section covers some of PAM, please consult other PAM resources to fully understand the configuration capabilities.

<a id="rec-5-3-1"></a>

### 5.3.1 Ensure password creation requirements are configured (Automated)

*PDF pages 296-297*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `pam_cracklib.so` module checks the strength of passwords. It performs checks such as making sure a password is not a dictionary word, it is a certain length, contains a mix of characters (e.g. alphabet, numeric, other) and more. The following are definitions of the `pam_cracklib.so` options.

- `try_first_pass` - retrieve the password from a previous stacked PAM module. If not available, then prompt the user for a password.

- `retry=3` - Allow 3 tries before sending back a failure.

- `minlen=14` - password must be 14 characters or more

- `dcredit=-1` - provide at least one digit

- `ucredit=-1` - provide at least one uppercase character

- `ocredit=-1` - provide at least one special character

- `lcredit=-1` - provide at least one lowercase character

The settings shown above are one possible policy. Alter these values to conform to your own organization's password policies.

#### Rationale

Strong passwords protect systems from being hacked through brute force methods.

#### Audit

Run the following command and verify all password requirements conform to organization policy and minlen is 14 or more:

```
# grep pam_cracklib.so /etc/pam.d/common-password
password requisite pam_cracklib.so try_first_pass retry=3 minlen=14 dcredit=-1 ucredit=-1 ocredit=-1 lcredit=-1
```

Additional options may be present, '`requisite`' may be '`required`'.

#### Remediation

Edit the `/etc/pam.d/common-password` file to include the appropriate options for `pam_cracklib.so` and to conform to site policy:

```
password requisite pam_cracklib.so try_first_pass retry=3 minlen=14 dcredit=-1 ucredit=-1 ocredit=-1 lcredit=-1
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14- character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

`pam-config` may overwrite any changes made as part of this recommendation. It is advisable to maintain a backup and audit this recommendation anytime `pam-config` is used.

Additional module options may be set, recommendation requirements only cover including `try_first_pass` and `minlen` set to 14 or more.

<a id="rec-5-3-2"></a>

### 5.3.2 Ensure lockout for failed password attempts is configured (Automated)

*PDF pages 298-299*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Lock out users after n unsuccessful consecutive login attempts. The first sets of changes are made to the PAM configuration files. The second set of changes are applied to the program specific PAM configuration file. The second set of changes must be applied to each program that will lock out users. Check the documentation for each secondary program for instructions on how to configure them to work with PAM.

Set the lockout number to the policy in effect at your site.

#### Rationale

Locking out user IDs after n unsuccessful consecutive login attempts mitigates brute force password attacks against your systems.

#### Audit

Run the following commands and verify the module is configured correctly:

```
# grep pam_tally2\.so /etc/pam.d/common-auth
auth required pam_tally2.so onerr=fail audit silent deny=5 unlock_time=900
# grep pam_tally2\.so /etc/pam.d/common-account
account required pam_tally2.so
```

#### Remediation

Edit the `/etc/pam.d/common-auth` file and add the following `pam_tally2.so` line:

```
auth required pam_tally2.so onerr=fail audit silent deny=5 unlock_time=900
```

Edit the `/etc/pam.d/common-account` file and add the following `pam_tally2.so` line:

```
account required pam_tally2.so
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16.7 Establish Process for Revoking Access<br>Establish and follow an automated process for revoking system access by disabling accounts immediately upon termination or change of responsibilities of an employee or contractor . Disabling these accounts, instead of deleting accounts, allows preservation of audit trails. |  | ● | ● |

#### Additional Information

Additional module options may be set, recommendation only covers those listed here. If a user has been locked out because they have reached the maximum consecutive failure count defined by `deny=` in the `pam_tally2.so` module, the user can be unlocked by issuing the command `pam_tally2 -u <username> --reset`. This command sets the failed count to 0, effectively unlocking the user.

Use of the "audit" keyword may log credentials in the case of user error during authentication. This risk should be evaluated in the context of the site policies of your organization.

<a id="rec-5-3-3"></a>

### 5.3.3 Ensure password reuse is limited (Automated)

*PDF pages 300-300*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/security/opasswd` file stores the users' old passwords and can be checked to ensure that users are not recycling recent passwords.

#### Rationale

Forcing users not to reuse their past 5 passwords make it less likely that an attacker will be able to guess the password.

Note that these changes only apply to accounts configured on the local system.

#### Audit

Run the following commands and ensure the `remember` option is '`5`' or more and included in all results:

```
# egrep '^password\s+required\s+pam_pwhistory.so' /etc/pam.d/common-password password required pam_pwhistory.so remember=5
```

#### Remediation

Edit the `/etc/pam.d/common-password` file to include the `remember` option and conform to site policy as shown:

```
password required pam_pwhistory.so remember=5
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14- character password for accounts not using MFA. | ● | ● | ● |
| v7 | 16 Account Monitoring and Control<br>Account Monitoring and Control |  |  |  |

#### Additional Information

Additional module options may be set, recommendation only covers those listed here.

<a id="rec-5-3-4"></a>

### 5.3.4 Ensure password hashing algorithm is SHA-512 (Automated)

*PDF pages 301-302*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The commands below change password encryption from `md5` to `sha512` (a much stronger hashing algorithm). All existing accounts will need to perform a password change to upgrade the stored hashes to the new algorithm.

#### Rationale

The SHA-512 algorithm provides much stronger hashing than MD5, thus providing additional protection to the system by increasing the level of effort for an attacker to successfully determine passwords.

Note that these change only apply to accounts configured on the local system.

#### Audit

Run the following command and ensure the sha512 option is included in all results:

```
# egrep '^password\s+required\s+pam_unix.so' /etc/pam.d/common-password password required pam_unix.so sha512
```

#### Remediation

Edit the `/etc/pam.d/common-password` file to include the `sha512` option for `pam_unix.so` as shown:

```
password required pam_unix.so sha512
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.11 Encrypt Sensitive Data at Rest<br>Encrypt sensitive data at rest on servers, applications, and databases containing sensitive data. Storage-layer encryption, also known as server-side encryption, meets the minimum requirement of this Safeguard. Additional encryption methods may include application-layer encryption, also known as client-side encryption, where access to the data storage device(s) does not permit access to the plain-text data. |  | ● | ● |
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  | ● | ● |

#### Additional Information

Additional module options may be set, recommendation only covers those listed here. If it is determined that the password algorithm being used is not SHA-512, once it is changed, it is recommended that all user ID's be immediately expired and forced to change their passwords on next login. To accomplish that, the following commands can be used. Any system accounts that need to be expired should be carefully done separately by the system administrator to prevent any potential problems.

```
# cat /etc/passwd | awk -F: '( $3 >= 500 && $1 != "nfsnobody" ) { print $1 }' | xargs -n 1 chage -d 0
```

## 5.4 User Accounts and Environment

This section provides guidance on setting up secure defaults for system and user accounts and their environment.

## 5.4.1 Set Shadow Password Suite Parameters

While a majority of the password control parameters have been moved to PAM, some parameters are still available through the shadow password suite. Any changes made to `/etc/login.defs` will only be applied if the `usermod` command is used. If user IDs are added a different way, use the `chage` command to effect changes to individual user IDs.

<a id="rec-5-4-1-1"></a>

### 5.4.1.1 Ensure password expiration is 365 days or less (Automated)

*PDF pages 305-306*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `PASS_MAX_DAYS` parameter in `/etc/login.defs` allows an administrator to force passwords to expire once they reach a defined age. It is recommended that the `PASS_MAX_DAYS` parameter be set to less than or equal to 365 days.

#### Rationale

The window of opportunity for an attacker to leverage compromised credentials or successfully compromise credentials via an online brute force attack is limited by the age of the password. Therefore, reducing the maximum age of a password also reduces an attacker's window of opportunity.

#### Audit

Run the following command and verify `PASS_MAX_DAYS` conforms to site policy (no more than 365 days):

```
# grep PASS_MAX_DAYS /etc/login.defs
PASS_MAX_DAYS 90
```

Verify all users with a password maximum days between password change conforms to site policy (no more than 365 days):

```
# egrep ^[^:]+:[^\!*] /etc/shadow | cut -d: -f1
<list of users>
# chage --list <user>
Maximum number of days between password change          : 90
```

#### Remediation

Set the `PASS_MAX_DAYS` parameter to conform to site policy in `/etc/login.defs` :

```
PASS_MAX_DAYS 90
```

Modify user parameters for all users with a password set to match:

```
# chage --maxdays 90 <user>
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

You can also check this setting in `/etc/shadow` directly. The 5th field should be 365 or less for all users with a password.

Note: A value of -1 will disable password expiration. Additionally, the password expiration must be greater than the minimum days between password changes or users will be unable to change their password.

<a id="rec-5-4-1-2"></a>

### 5.4.1.2 Ensure minimum days between password changes is 7 or more (Automated)

*PDF pages 307-308*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `PASS_MIN_DAYS` parameter in `/etc/login.defs` allows an administrator to prevent users from changing their password until a minimum number of days have passed since the last time the user changed their password. It is recommended that `PASS_MIN_DAYS` parameter be set to 7 or more days.

#### Rationale

By restricting the frequency of password changes, an administrator can prevent users from repeatedly changing their password in an attempt to circumvent password reuse controls.

#### Audit

Run the following command and verify `PASS_MIN_DAYS` is 7 or more:

```
# grep PASS_MIN_DAYS /etc/login.defs
PASS_MIN_DAYS 7
```

Verify all users with a password have their minimum days between password change set to 7 or more:

```
# egrep ^[^:]+:[^\!*] /etc/shadow | cut -d: -f1
<list of users>
# chage --list <user>
Minimum number of days between password change          : 7
```

#### Remediation

Set the `PASS_MIN_DAYS` parameter to 7 in `/etc/login.defs` :

```
PASS_MIN_DAYS 7
```

Modify user parameters for all users with a password set to match:

```
# chage --mindays 7 <user>
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

You can also check this setting in `/etc/shadow` directly. The 4th field should be 7 or more for all users with a password.

<a id="rec-5-4-1-3"></a>

### 5.4.1.3 Ensure password expiration warning days is 7 or more (Automated)

*PDF pages 309-310*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `PASS_WARN_AGE` parameter in `/etc/login.defs` allows an administrator to notify users that their password will expire in a defined number of days. It is recommended that the `PASS_WARN_AGE` parameter be set to 7 or more days.

#### Rationale

Providing an advance warning that a password will be expiring gives users time to think of a secure password. Users caught unaware may choose a simple password or write it down where it may be discovered.

#### Audit

Run the following command and verify `PASS_WARN_AGE` is 7 or more:

```
# grep PASS_WARN_AGE /etc/login.defs
PASS_WARN_AGE 7
```

Verify all users with a password have their number of days of warning before password expires set to 7 or more:

```
# egrep ^[^:]+:[^\!*] /etc/shadow | cut -d: -f1
<list of users>
# chage --list <user>
Number of days of warning before password expires       : 7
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

#### Additional Information

You can also check this setting in `/etc/shadow` directly. The 6th field should be 7 or more for all users with a password.

<a id="rec-5-4-1-4"></a>

### 5.4.1.4 Ensure inactive password lock is 30 days or less (Automated)

*PDF pages 311-312*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

User accounts that have been inactive for over a given period of time can be automatically disabled. It is recommended that accounts that are inactive for 30 days after password expiration be disabled.

#### Rationale

Inactive accounts pose a threat to system security since the users are not logging in to notice failed login attempts or other anomalies.

#### Audit

Run the following command and verify `INACTIVE` is 30 or less:

```
# useradd -D | grep INACTIVE
INACTIVE=30
```

Verify all users with a password have Password inactive no more than 30 days after password expires:

```
# egrep ^[^:]+:[^\!*] /etc/shadow | cut -d: -f1
<list of users>
# chage --list <user>
Password inactive                                       : <date>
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

#### Additional Information

You can also check this setting in `/etc/shadow` directly. The 7th field should be 30 or less for all users with a password.

Note: A value of -1 would disable this setting.

<a id="rec-5-4-1-5"></a>

### 5.4.1.5 Ensure all users last password change date is in the past (Automated)

*PDF pages 313-313*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

All users should have a password change date in the past.

#### Rationale

If a user’s recorded password change date is in the future then they could bypass any set password expiration.

#### Audit

Verify no users with a have Password change date in the future:

```
# cat /etc/shadow | cut -d: -f1
<list of users>
# chage --list <user>
Last Change                                             : <date>
```

#### Remediation

Investigate any users with a password change date in the future and correct them. Locking the account, expiring the password, or resetting the password manually may be appropriate.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14- character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

<a id="rec-5-4-2"></a>

### 5.4.2 Ensure system accounts are non-login (Automated)

*PDF pages 314-315*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

There are a number of accounts provided with SUSE 11 that are used to manage applications and are not intended to provide an interactive shell.

#### Rationale

It is important to make sure that accounts that are not being used by regular users are prevented from being used to provide an interactive shell. By default, SUSE 11 sets the password field for these accounts to an invalid string, but it is also recommended that the shell field in the password file be set to `/sbin/nologin`. This prevents the account from potentially being used to run any commands.

#### Audit

Run the following script and verify no results are returned:

```
egrep -v "^\+" /etc/passwd | awk -F: '($1!="root" && $1!="sync" && $1!="shutdown" && $1!="halt" && $3<500 && $7!="/sbin/nologin" && $7!="/bin/false") {print}'
```

#### Remediation

Set the shell for any accounts returned by the audit script to `/sbin/nologin`:

```
# usermod -s /sbin/nologin <user>
```

The following script will automatically set all user shells required to `/sbin/nologin` and lock the `sync`, `shutdown`, and `halt` users:

```
#!/bin/bash

for user in `awk -F: '($3 < 500) {print $1 }' /etc/passwd` ; do
  if [ $user != "root" ]; then
    usermod -L $user
    if [ $user != "sync" ] && [ $user != "shutdown" ] && [ $user != "halt" ]; then
      usermod -s /sbin/nologin $user
    fi
  fi
done
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 16 Account Monitoring and Control<br>Account Monitoring and Control |  |  |  |

<a id="rec-5-4-3"></a>

### 5.4.3 Ensure default group for the root account is GID 0 (Automated)

*PDF pages 316-316*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The usermod command can be used to specify which group the root user belongs to. This affects permissions of files that are created by the root user.

#### Rationale

Using GID 0 for the `root` account helps prevent `root`-owned files from accidentally becoming accessible to non-privileged users.

#### Audit

Run the following command and verify the result is `0`:

```
# grep "^root:" /etc/passwd | cut -f4 -d:
0
```

#### Remediation

Run the following command to set the `root` user default group to GID `0`:

```
# usermod -g 0 root
```

<a id="rec-5-4-4"></a>

### 5.4.4 Ensure default user umask is 027 or more restrictive (Automated)

*PDF pages 317-318*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The default `umask` determines the permissions of files created by users. The user creating the file has the discretion of making their files and directories readable by others via the chmod command. Users who wish to allow their files and directories to be readable by others by default may choose a different default umask by inserting the `umask` command into the standard shell configuration files (`.profile`, `.bashrc`, etc.) in their home directories.

#### Rationale

Setting a very secure default value for `umask` ensures that users make a conscious choice about their file permissions. A default `umask` setting of `077` causes files and directories created by users to not be readable by any other user on the system. A `umask` of `027` would make files and directories readable by users in the same Unix group, while a `umask` of `022` would make files readable by every user on the system.

#### Audit

Run the following commands and verify all umask lines returned are 027 or more restrictive.

```
# grep "umask" /etc/bash.bashrc.local
umask 027
# grep "umask" /etc/profile.local /etc/profile.d/*.sh
umask 027
```

#### Remediation

Edit the `/etc/bash.bashrc.local`, `/etc/profile.local` and `/etc/profile.d/*.sh` files (and the appropriate files for any other shell supported on your system) and add or edit any umask parameters as follows:

```
umask 027
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 13 Data Protection<br>Data Protection |  |  |  |

#### Additional Information

The audit and remediation in this recommendation apply to bash and shell. If other shells are supported on the system, it is recommended that their configuration files also are checked.

Other methods of setting a default user umask exist however the shell configuration files are the last run and will override other settings if they exist therefor our recommendation is to configure in the shell configuration files. If other methods are in use in your environment they should be audited and the shell configs should be verified to not override.

<a id="rec-5-4-5"></a>

### 5.4.5 Ensure default user shell timeout is 900 seconds or less (Automated)

*PDF pages 319-320*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The default `TMOUT` determines the shell timeout for users. The TMOUT value is measured in seconds.

#### Rationale

Having no timeout value associated with a shell could allow an unauthorized user access to another user's shell session (e.g. user walks away from their computer and doesn't lock the screen). Setting a timeout value at least reduces the risk of this happening.

#### Audit

Run the following commands and verify all TMOUT lines returned are 900 or less and at least one exists in each file.

```
# grep "^TMOUT" /etc/bashrc
TMOUT=600
# grep "^TMOUT" /etc/profile
TMOUT=600
```

#### Remediation

Edit the `/etc/bashrc` and `/etc/profile` files (and the appropriate files for any other shell supported on your system) and add or edit any umask parameters as follows:

```
TMOUT=600
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.3 Configure Automatic Session Locking on Enterprise Assets<br>Configure automatic session locking on enterprise assets after a defined period of inactivity. For general purpose operating systems, the period must not exceed 15 minutes. For mobile end-user devices, the period must not exceed 2 minutes. | ● | ● | ● |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

#### Additional Information

The audit and remediation in this recommendation apply to bash and shell. If other shells are supported on the system, it is recommended that their configuration files also are checked. Other methods of setting a timeout exist for other shells not covered here.

<a id="rec-5-5"></a>

### 5.5 Ensure root login is restricted to system console (Manual)

*PDF pages 321-321*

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
| v6 | 5.1 Minimize And Sparingly Use Administrative Privileges<br>Minimize administrative privileges and only use administrative accounts when they are required. Implement focused auditing on the use of administrative privileged functions and monitor for anomalous behavior. |  |  |  |

<a id="rec-5-6"></a>

### 5.6 Ensure access to the su command is restricted (Automated)

*PDF pages 322-323*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `su` command allows a user to run a command or shell as another user. The program has been superseded by `sudo`, which allows for more granular control over privileged access. Normally, the `su` command can be executed by any user. By uncommenting the `pam_wheel.so` statement in `/etc/pam.d/su`, the `su` command will only allow users in the wheel group to execute `su` .

#### Rationale

Restricting the use of `su`, and using `sudo` in its place, provides system administrators better control of the escalation of user privileges to execute privileged commands. The sudo utility also provides a better logging and audit mechanism, as it can log each command executed via `sudo`, whereas `su` can only record that a user executed the `su` program.

#### Audit

Run the following command and verify output includes matching line:

```
# grep pam_wheel.so /etc/pam.d/su
auth required pam_wheel.so use_uid
```

Run the following command and verify users in `wheel` group match site policy:

```
# grep wheel /etc/group
wheel:x:10:root,<user list>
```

#### Remediation

Add the following line to the `/etc/pam.d/su` file:

```
auth required pam_wheel.so use_uid
```

Create a comma separated list of users in the wheel statement in the `/etc/group` file:

```
wheel:x:10:root,<user list>
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
