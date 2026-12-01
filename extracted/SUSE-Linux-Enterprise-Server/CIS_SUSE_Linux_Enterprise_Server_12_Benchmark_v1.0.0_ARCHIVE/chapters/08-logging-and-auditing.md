# CIS SUSE Linux Enterprise Server 12 v1.0.0

[Back to index](../README.md)

## 8 Logging and Auditing

The items in this section describe how to configure logging, log monitoring, and auditing, using tools included In SUSE Linux Enterprise Server.

It is recommended that `rsyslog` be used for logging (with `logwatch` providing summarization) and `auditd` be used for auditing (with `aureport` providing summarization) to automatically monitor logs for intrusion attempts and other suspicious system behavior.

In addition to the local log files created by the steps in this section, it is also recommended that sites collect copies of their system logs on a secure, centralized log server via an encrypted connection. Not only does centralized logging help sites correlate events that may be occurring on multiple systems, but having a second copy of the system log information may be critical after a system compromise where the attacker has modified the local log files on the affected system(s). If a log correlation system is deployed, configure it to process the logs described in this section.

Because it is often necessary to correlate log information from many different systems (particularly after a security incident) it is recommended that the time be synchronized among systems and devices connected to the local network. The standard Internet protocol for time synchronization is the Network Time Protocol (NTP), which is supported by most network-ready devices. See the `ntpd(8)` manual page for more information on configuring NTP.

It is important that all logs described in this section be monitored on a regular basis and correlated to determine trends. A seemingly innocuous entry in one log could be more significant when compared to an entry in another log.

**Note on log file permissions:** There really isn't a "one size fits all" solution to the permissions on log files. Many sites utilize group permissions so that administrators who are in a defined security group, such as "wheel" do not have to elevate privileges to root in order to read log files. Also, if a third party log aggregation tool is used, it may need to have group permissions to read the log files, which is preferable to having it run setuid to root. Therefore, there are two remediation and audit steps for log file permissions. One is for systems that do not have a secured group method implemented that only permits root to read the log files (`root:root 600`). The other is for sites that do have such a setup and are designated as `root:securegrp 640` where `securegrp` is the defined security group (in some cases `wheel`).

## 8.1 Configure System Accounting (auditd)

System auditing, through `auditd`, allows system administrators to monitor their systems such that they can detect unauthorized access or modification of data. By default, auditd will audit SELinux AVC denials, system logins, account modifications, and authentication events. Events will be logged to `/var/log/audit/audit.log`. The recording of these events will use a modest amount of disk space on a system. If significantly more events are captured, additional on system or off system storage may need to be allocated.

**Note:** For 64 bit systems that have arch as a rule parameter, you will need two rules: one for 64 bit and one for 32 bit systems. For 32 bit systems, only one rule is needed.

## 8.1.1 Configure Data Retention

When auditing, it is important to carefully configure the storage requirements for audit logs. By default, auditd will max out the log files at 5MB and retain only 4 copies of them. Older versions will be deleted. It is possible on a system that the 20 MBs of audit logs may fill up the system causing loss of audit data. While the recommendations here provide guidance, check your site policy for audit storage requirements.

<a id="rec-8-1-1-1"></a>

### 8.1.1.1 Configure Audit Log Storage Size (Not Scored)

*PDF pages 86-87*

#### Profile Applicability

  Level 2

#### Description

Configure the maximum size of the audit log file. Once the log reaches the maximum size, it will be rotated and a new log file will be started.

#### Rationale

It is important that an appropriate size is determined for log files so that they do not impact the system and audit data is not lost.

#### Audit

Perform the following to determine the maximum size of the audit log files.

```
# grep max_log_file /etc/audit/auditd.conf
max_log_file = <MB>
```

#### Remediation

Set the `max_log_file` parameter in `/etc/audit/auditd.conf`

```
max_log_file = <MB>
```

**Note:** `MB` is the number of MegaBytes the file can be.

<a id="rec-8-1-1-2"></a>

### 8.1.1.2 Disable System on Audit Log Full (Not Scored)

*PDF pages 87-87*

#### Profile Applicability

  Level 2

#### Description

The `auditd` daemon can be configured to halt the system when the audit logs are full.

#### Rationale

In high security contexts, the risk of detecting unauthorized access or nonrepudiation exceeds the benefit of the system's availability.

#### Audit

Perform the following to determine if `auditd` is configured to notify the administrator and halt the system when audit logs are full.

```
# grep space_left_action /etc/audit/auditd.conf
space_left_action = email
# grep action_mail_acct /etc/audit/auditd.conf
action_mail_acct = root
# grep admin_space_left_action /etc/audit/auditd.conf
admin_space_left_action = halt
```

#### Remediation

Add the following lines to the `/etc/audit/auditd.conf` file.

```
space_left_action = email
action_mail_acct = root
admin_space_left_action = halt
```

<a id="rec-8-1-1-3"></a>

### 8.1.1.3 Keep All Auditing Information (Scored)

*PDF pages 87-88*

#### Profile Applicability

  Level 2

#### Description

Normally, `auditd` will hold 4 logs of maximum log file size before deleting older log files.

#### Rationale

In high security contexts, the benefits of maintaining a long audit history exceed the cost of storing the audit history.

#### Audit

Perform the following to determine if audit logs are retained.

```
# grep max_log_file_action /etc/audit/auditd.conf
max_log_file_action = keep_logs
```

#### Remediation

Add the following line to the `/etc/audit/auditd.conf` file.

```
max_log_file_action = keep_logs
```

<a id="rec-8-1-2"></a>

### 8.1.2 Enable auditd Service (Scored)

*PDF pages 88-88*

> **Derived for automation** (not CIS text): systemctl is-enabled: auditd; systemctl enable: auditd

#### Profile Applicability

  Level 2

#### Description

Turn on the `auditd` daemon to record system events.

#### Rationale

The capturing of system events provides system administrators with information to allow them to determine if unauthorized access to their system is occurring.

#### Audit

Perform the following to determine if auditd is enabled.

```
# systemctl is-enabled auditd
```

Ensure result is enabled.

#### Remediation

```
# systemctl enable auditd
```

<a id="rec-8-1-3"></a>

### 8.1.3 Enable Auditing for Processes That Start Prior to auditd (Scored)

*PDF pages 89-89*

#### Profile Applicability

  Level 2

#### Description

Configure `grub` so that processes that are capable of being audited can be audited even if they start up prior to `auditd` startup.

#### Rationale

Audit events need to be captured on processes that start up prior to `auditd`, so that potential malicious activity cannot go undetected.

#### Audit

Perform the following to determine if `/boot/grub2/grub.cfg` is configured to log processes that start prior to `auditd`.

```
# grep "linux" /boot/grub2/grub.cfg
```

Make sure each line that starts with linux has the audit=1 parameter set.

#### Remediation

Edit `/etc/default/grub` to include `audit=1` as part of `GRUB_CMDLINE_LINUX`:

```
GRUB_CMDLINE_LINUX="audit=1"
```

And run the following command to update the grub configuration:

```
# grub2-mkconfig -o /boot/grub2/grub.cfg
```

<a id="rec-8-1-4"></a>

### 8.1.4 Record Events That Modify Date and Time Information (Scored)

*PDF pages 89-90*

> **Derived for automation** (not CIS text): 5 audit rules

#### Profile Applicability

  Level 2

#### Description

Capture events where the system date and/or time has been modified. The parameters in this section are set to determine if the `adjtimex` (tune kernel clock), `settimeofday` (Set time, using timeval and timezone structures) `stime` (using seconds since 1/1/1970) or `clock_settime` (allows for the setting of several internal clocks and timers) system calls have been executed and always write an audit record to the `/var/log/audit.log` file upon exit, tagging the records with the identifier "time-change"

#### Rationale

Unexpected changes in system data and/or time could be a sign of malicious activity on the system.

#### Audit

Perform the following to determine if events where the system date and/or time has been modified are captured.

On a 64 bit system, perform the following command and ensure the output is as shown.

```
# grep time_change /etc/audit/audit.rules
-a always,exit -F arch=b64 -S adjtimex -S settimeofday -k time-change
-a always,exit -F arch=b32 -S adjtimex -S settimeofday -S stime -k time-change
-a always,exit -F arch=b64 -S clock_settime -k time-change
-a always,exit -F arch=b32 -S clock_settime -k time-change
-w /etc/localtime -p wa -k time-change

# Execute the following command to restart auditd
# pkill -P 1-HUP auditd
```

On a 32 bit system, perform the following command and ensure the output is as shown.

```
# grep time_change /etc/audit/audit.rules
-a always,exit -F arch=b32 -S adjtimex -S settimeofday -S stime -k time-change
-a always,exit -F arch=b32 -S clock_settime -k time-change
-w /etc/localtime -p wa -k time-change

# Execute the following command to restart auditd
# pkill -P 1-HUP auditd
```

#### Remediation

For 64 bit systems, add the following lines to the `/etc/audit/audit.rules` file.

```
-a always,exit -F arch=b64 -S adjtimex -S settimeofday -k time-change
-a always,exit -F arch=b32 -S adjtimex -S settimeofday -S stime -k time-change
-a always,exit -F arch=b64 -S clock_settime -k time-change
-a always,exit -F arch=b32 -S clock_settime -k time-change
-w /etc/localtime -p wa -k time-change

# Execute the following command to restart auditd
# pkill -P 1-HUP auditd
```

For 32 bit systems, add the following lines to the `/etc/audit/audit.rules` file.

```
-a always,exit -F arch=b32 -S adjtimex -S settimeofday -S stime -k time-change
-a always,exit -F arch=b32 -S clock_settime -k time-change
-w /etc/localtime -p wa -k time-change
```

```
# Execute the following command to restart auditd
# pkill -P 1-HUP auditd
```

<a id="rec-8-1-5"></a>

### 8.1.5 Record Events That Modify User/Group Information (Scored)

*PDF pages 91-91*

> **Derived for automation** (not CIS text): 5 audit rules

#### Profile Applicability

  Level 2

#### Description

Record events affecting the `group`, `passwd` (user IDs), `shadow` and `gshadow` (passwords) or `/etc/security/opasswd` (old passwords, based on remember parameter in the PAM configuration) files. The parameters in this section will watch the files to see if they have been opened for write or have had attribute changes (e.g. permissions) and tag them with the identifier "identity" in the audit log file.

#### Rationale

Unexpected changes to these files could be an indication that the system has been compromised and that an unauthorized user is attempting to hide their activities or compromise additional accounts.

#### Audit

Perform the following to determine if events that modify user/group information are recorded.

```
# grep identity /etc/audit/audit.rules
-w /etc/group -p wa -k identity
-w /etc/passwd -p wa -k identity
-w /etc/gshadow -p wa -k identity
-w /etc/shadow -p wa -k identity
-w /etc/security/opasswd -p wa -k identity
```

#### Remediation

Add the following lines to the `/etc/audit/audit.rules` file.

```
-w /etc/group -p wa -k identity
-w /etc/passwd -p wa -k identity
-w /etc/gshadow -p wa -k identity
-w /etc/shadow -p wa -k identity
-w /etc/security/opasswd -p wa -k identity

# Execute the following command to restart auditd
# pkill -P 1-HUP auditd
```

<a id="rec-8-1-6"></a>

### 8.1.6 Record Events That Modify the System's Network Environment (Scored)

*PDF pages 91-93*

> **Derived for automation** (not CIS text): 6 audit rules

#### Profile Applicability

  Level 2

#### Description

Record changes to network environment files or system calls. The below parameters monitor the sethostname (set the systems host name) or setdomainname (set the systems domainname) system calls, and write an audit event on system call exit. The other parameters monitor the `/etc/issue` and `/etc/issue.net` files (messages displayed pre-login), `/etc/hosts` (file containing host names and associated IP addresses) and `/etc/sysconfig/network` (directory containing network interface scripts and configurations) files.

#### Rationale

Monitoring `sethostname` and `setdomainname` will identify potential unauthorized changes to host and domainname of a system. The changing of these names could potentially break security parameters that are set based on those names. The `/etc/hosts` file is monitored for changes in the file that can indicate an unauthorized intruder is trying to change machine associations with IP addresses and trick users and processes into connecting to unintended machines. Monitoring `/etc/issue` and `/etc/issue.net` is important, as intruders could put disinformation into those files and trick users into providing information to the intruder. Monitoring `/etc/sysconfig/network` is important as it can show if network interfaces or scripts are being modified in a way that can lead to the machine becoming unavailable or compromised. All audit records will be tagged with the identifier "system-locale."

#### Audit

On a 64 bit system, perform the following command and ensure the output is as shown to determine if events that modify the system's environment are recorded.

```
# grep system-locale /etc/audit/audit.rules
-a exit,always -F arch=b64 -S sethostname -S setdomainname -k system-locale
-a exit,always -F arch=b32 -S sethostname -S setdomainname -k system-locale
-w /etc/issue -p wa -k system-locale
-w /etc/issue.net -p wa -k system-locale
-w /etc/hosts -p wa -k system-locale
-w /etc/sysconfig/network -p wa -k system-locale
```

For 32 bit systems, perform the following command and ensure the output is as shown to determine if events that modify the system's environment are recorded.

```
# grep system-locale /etc/audit/audit.rules
-a exit,always -F arch=b32 -S sethostname -S setdomainname -k system-locale
-w /etc/issue -p wa -k system-locale
-w /etc/issue.net -p wa -k system-locale
-w /etc/hosts -p wa -k system-locale
-w /etc/sysconfig/network -p wa -k system-locale
```

#### Remediation

For 64 bit systems, add the following lines to the `/etc/audit/audit.rules` file.

```
-a exit,always -F arch=b64 -S sethostname -S setdomainname -k system-locale
-a exit,always -F arch=b32 -S sethostname -S setdomainname -k system-locale
-w /etc/issue -p wa -k system-locale
-w /etc/issue.net -p wa -k system-locale
-w /etc/hosts -p wa -k system-locale
-w /etc/sysconfig/network -p wa -k system-locale

# Execute the following command to restart auditd
# pkill -P 1-HUP auditd
```

For 32 bit systems, add the following lines to the `/etc/audit/audit.rules` file.

```
-a exit,always -F arch=b32 -S sethostname -S setdomainname -k system-locale
-w /etc/issue -p wa -k system-locale
-w /etc/issue.net -p wa -k system-locale
-w /etc/hosts -p wa -k system-locale
-w /etc/sysconfig/network -p wa -k system-locale

# Execute the following command to restart auditd
# pkill -P 1-HUP auditd
```

<a id="rec-8-1-7"></a>

### 8.1.7 Record Events That Modify the System's Mandatory Access Controls (Scored)

*PDF pages 93-94*

> **Derived for automation** (not CIS text): 1 audit rules

#### Profile Applicability

  Level 2

#### Description

Monitor SELinux mandatory access controls. The parameters below monitor any write access (potential additional, deletion or modification of files in the directory) or attribute changes to the /etc/selinux directory.

#### Rationale

Changes to files in this directory could indicate that an unauthorized user is attempting to modify access controls and change security contexts, leading to a compromise of the system.

#### Audit

Perform the following to determine if events that modify the system's mandatory access ontrols are recorded

```
# grep MAC-policy /etc/audit/audit.rules
-w /etc/selinux/ -p wa -k MAC-policy
```

#### Remediation

Add the following lines to the /etc/audit/audit.rules file.

```
Add the following lines to /etc/audit/audit.rules

-w /etc/selinux/ -p wa -k MAC-policy

# Execute the following command to restart auditd
# pkill -P 1-HUP auditd
```

<a id="rec-8-1-8"></a>

### 8.1.8 Collect Login and Logout Events (Scored)

*PDF pages 94-95*

> **Derived for automation** (not CIS text): 3 audit rules

#### Profile Applicability

  Level 2

#### Description

Monitor login and logout events. The parameters below track changes to files associated with login/logout events. The file `/var/log/faillog` tracks failed events from login. The file `/var/log/lastlog` maintain records of the last time a user successfully logged in. The file `/var/log/btmp` keeps track of failed login attempts and can be read by entering the command `/usr/bin/last -f /var/log/btmp`. All audit records will be tagged with the identifier "logins."

#### Rationale

Monitoring login/logout events could provide a system administrator with information associated with brute force attacks against user logins.

#### Audit

Perform the following to determine if login and logout events are recorded.

```
# grep logins /etc/audit/audit.rules
-w /var/log/faillog -p wa -k logins
-w /var/log/lastlog -p wa -k logins
-w /var/log/tallylog -p wa -k logins
```

#### Remediation

Add the following lines to the `/etc/audit/audit.rules` file.

```
-w /var/log/faillog -p wa -k logins
-w /var/log/lastlog -p wa -k logins
-w /var/log/tallylog -p wa -k logins

# Execute the following command to restart auditd
# pkill -HUP -P 1 auditd
```

<a id="rec-8-1-9"></a>

### 8.1.9 Collect Session Initiation Information (Scored)

*PDF pages 95-95*

> **Derived for automation** (not CIS text): 3 audit rules

#### Profile Applicability

  Level 2

#### Description

Monitor session initiation events. The parameters in this section track changes to the files associated with session events. The file `/var/run/utmp` file tracks all currently logged in users. The `/var/log/wtmp` file tracks logins, logouts, shutdown and reboot events. All audit records will be tagged with the identifier "session."

#### Rationale

Monitoring these files for changes could alert a system administrator to logins occurring at unusual hours, which could indicate intruder activity (i.e. a user logging in at a time when they do not normally log in).

#### Audit

Perform the following to determine if session initiation information is collected.

```
# grep session /etc/audit/audit.rules
-w /var/run/utmp -p wa -k session
-w /var/log/wtmp -p wa -k session
-w /var/log/btmp -p wa -k session
```

#### Remediation

Add the following lines to the `/etc/audit/audit.rules` file.

```
-w /var/run/utmp -p wa -k session
-w /var/log/wtmp -p wa -k session
-w /var/log/btmp -p wa -k session

# Execute the following command to restart auditd
# pkill -HUP -P 1 auditd
```

**Note:** Use the last command to read /var/log/wtmp (last with no parameters) and /var/run/utmp (last -f /var/run/utmp)

<a id="rec-8-1-10"></a>

### 8.1.10 Collect Discretionary Access Control Permission Modification Events (Scored)

*PDF pages 96-97*

> **Derived for automation** (not CIS text): 6 audit rules

#### Profile Applicability

  Level 2

#### Description

Monitor changes to file permissions, attributes, ownership and group. The parameters in this section track changes for system calls that affect file permissions and attributes. The `chmod`, `fchmod` and `fchmodat` system calls affect the permissions associated with a file. The `chown`, `fchown`, `fchownat` and `lchown` system calls affect owner and group attributes on a file. The `setxattr`, `lsetxattr`, `fsetxattr` (set extended file attributes) and `removexattr`, `lremovexattr`, `fremovexattr` (remove extended file attributes) control extended file attributes. In all cases, an audit record will only be written for non-system userids (auid >= 500) and will ignore Daemon events (auid = 4294967295). All audit records will be tagged with the identifier "perm_mod."

#### Rationale

Monitoring for changes in file attributes could alert a system administrator to activity that could indicate intruder activity or policy violation.

#### Audit

For 64 bit systems, perform the following command and ensure the output is as shown to determine if permission modifications are being recorded.

```
# grep perm_mod /etc/audit/audit.rules
-a always,exit -F arch=b64 -S chmod -S fchmod -S fchmodat -F auid>=500 \
-F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b32 -S chmod -S fchmod -S fchmodat -F auid>=500 \
-F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b64 -S chown -S fchown -S fchownat -S lchown -F auid>=500 \
-F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b32 -S chown -S fchown -S fchownat -S lchown -F auid>=500 \
-F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b64 -S setxattr -S lsetxattr -S fsetxattr -S removexattr -S \ lremovexattr -S fremovexattr -F auid>=500 -F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b32 -S setxattr -S lsetxattr -S fsetxattr -S removexattr -S \ lremovexattr -S fremovexattr -F auid>=500 -F auid!=4294967295 -k perm_mod
```

For 32 bit systems, perform the following command and ensure the output is as shown to determine if permission modifications are being recorded.

```
# grep perm_mod /etc/audit/audit.rules
-a always,exit -F arch=b32 -S chmod -S fchmod -S fchmodat -F auid>=500 \
-F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b32 -S chown -S fchown -S fchownat -S lchown -F auid>=500 \
-F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b32 -S setxattr -S lsetxattr -S fsetxattr -S removexattr -S \ lremovexattr -S fremovexattr -F auid>=500 -F auid!=4294967295 -k perm_mod
```

#### Remediation

For 64 bit systems, add the following lines to the /etc/audit/audit.rules file.

```
-a always,exit -F arch=b64 -S chmod -S fchmod -S fchmodat -F auid>=500 \
-F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b32 -S chmod -S fchmod -S fchmodat -F auid>=500 \
-F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b64 -S chown -S fchown -S fchownat -S lchown -F auid>=500 \
-F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b32 -S chown -S fchown -S fchownat -S lchown -F auid>=500 \
-F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b64 -S setxattr -S lsetxattr -S fsetxattr -S removexattr -S \ lremovexattr -S fremovexattr -F auid>=500 -F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b32 -S setxattr -S lsetxattr -S fsetxattr -S removexattr -S \ lremovexattr -S fremovexattr -F auid>=500 -F auid!=4294967295 -k perm_mod

# Execute the following command to restart auditd
# pkill -HUP -P 1 auditd
```

For 32 bit systems, add the following lines to the /etc/audit/audit.rules file.

```
-a always,exit -F arch=b32 -S chmod -S fchmod -S fchmodat -F auid>=500 \
-F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b32 -S chown -S fchown -S fchownat -S lchown -F auid>=500 \
-F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b32 -S setxattr -S lsetxattr -S fsetxattr -S removexattr -S \ lremovexattr -S fremovexattr -F auid>=500 -F auid!=4294967295 -k perm_mod

# Execute the following command to restart auditd
# pkill -HUP -P 1 auditd
```

<a id="rec-8-1-11"></a>

### 8.1.11 Collect Unsuccessful Unauthorized Access Attempts to Files (Scored)

*PDF pages 97-98*

> **Derived for automation** (not CIS text): 2 audit rules

#### Profile Applicability

  Level 2

#### Description

Monitor for unsuccessful attempts to access files. The parameters below are associated with system calls that control creation (`creat`), opening (`open`, `openat`) and truncation (`truncate`, `ftruncate`) of files. An audit log record will only be written if the user is a non-privileged user (auid > = 500), is not a Daemon event (auid=4294967295) and if the system call returned EACCES (permission denied to the file) or EPERM (some other permanent error associated with the specific system call). All audit records will be tagged with the identifier "access."

#### Rationale

Failed attempts to open, create or truncate files could be an indication that an individual or process is trying to gain unauthorized access to the system.

#### Audit

On 64 bit systems, perform the following command and ensure the output is as shown to determine if there are unsuccessful attempts to access files.

```
# grep access /etc/audit/audit.rules
-a always,exit -F arch=b64 -S creat -S open -S openat -S truncate -S ftruncate \
-F exit=-EACCES -F auid>=500 -F auid!=4294967295 -k access
-a always,exit -F arch=b32 -S creat -S open -S openat -S truncate -S ftruncate \
-F exit=-EACCES -F auid>=500 -F auid!=4294967295 -k access
-a always,exit -F arch=b64 -S creat -S open -S openat -S truncate -S ftruncate \
-F exit=-EPERM -F auid>=500 -F auid!=4294967295 -k access
-a always,exit -F arch=b32 -S creat -S open -S openat -S truncate -S ftruncate \
-F exit=-EPERM -F auid>=500 -F auid!=4294967295 -k access
```

On 32 bit systems, perform the following command and ensure the output is as shown to determine if there are unsuccessful attempts to access files.

```
# grep access /etc/audit/audit.rules
-a always,exit -F arch=b32 -S creat -S open -S openat -S truncate -S ftruncate \
-F exit=-EACCES -F auid>=500 -F auid!=4294967295 -k access
-a always,exit -F arch=b32 -S creat -S open -S openat -S truncate -S ftruncate \
-F exit=-EPERM -F auid>=500 -F auid!=4294967295 -k access
```

#### Remediation

For 64 bit systems, add the following lines to the /etc/audit/audit.rules file.

```
-a always,exit -F arch=b64 -S creat -S open -S openat -S truncate -S ftruncate \
-F exit=-EACCES -F auid>=500 -F auid!=4294967295 -k access
-a always,exit -F arch=b32 -S creat -S open -S openat -S truncate -S ftruncate \
-F exit=-EACCES -F auid>=500 -F auid!=4294967295 -k access
-a always,exit -F arch=b64 -S creat -S open -S openat -S truncate -S ftruncate \
-F exit=-EPERM -F auid>=500 -F auid!=4294967295 -k access
-a always,exit -F arch=b32 -S creat -S open -S openat -S truncate -S ftruncate \
-F exit=-EPERM -F auid>=500 -F auid!=4294967295 -k access

# Execute the following command to restart auditd
# pkill -HUP -P 1 auditd
```

For 32 bit systems, add the following lines to the /etc/audit/audit.rules file.

```
-a always,exit -F arch=b32 -S creat -S open -S openat -S truncate -S ftruncate \
-F exit=-EACCES -F auid>=500 -F auid!=4294967295 -k access
-a always,exit -F arch=b32 -S creat -S open -S openat -S truncate -S ftruncate \
-F exit=-EPERM -F auid>=500 -F auid!=4294967295 -k access

# Execute the following command to restart auditd
# pkill -HUP -P 1 auditd
```

<a id="rec-8-1-12"></a>

### 8.1.12 Collect Use of Privileged Commands (Scored)

*PDF pages 98-99*

#### Profile Applicability

  Level 2

#### Description

Monitor privileged programs (thos that have the setuid and/or setgid bit set on execution) to determine if unprivileged users are running these commands.

#### Rationale

Execution of privileged commands by non-privileged users could be an indication of someone trying to gain unauthorized access to the system.

#### Audit

Verify that an audit line for each setuid/setgid program identified in the `find` command appears in the audit file with the above attributes.

#### Remediation

To remediate this issue, the system administrator will have to execute a find command to locate all the privileged programs and then add an audit line for each one of them. The audit parameters associated with this are as follows:

`-F path=" $1 "` - will populate each file name found through the find command and processed by awk. `-F perm=x` - will write an audit record if the file is executed. `-F auid>=500` - will write a record if the user executing the command is not a privileged user. `-F auid!= 4294967295` - will ignore Daemon events

All audit records will be tagged with the identifier "privileged."

```
# find PART -xdev \( -perm -4000 -o -perm -2000 \) -type f | awk '{print \
"-a always,exit -F path=" $1 " -F perm=x -F auid>=500 -F auid!=4294967295 \
-k privileged" }'
```

Next, add those lines to the `/etc/audit/audit.rules` file.

<a id="rec-8-1-13"></a>

### 8.1.13 Collect Successful File System Mounts (Scored)

*PDF pages 99-101*

> **Derived for automation** (not CIS text): 2 audit rules

#### Profile Applicability

  Level 2

#### Description

Monitor the use of the `mount` system call. The `mount` (and `umount`) system call controls the mounting and unmounting of file systems. The parameters below configure the system to create an audit record when the mount system call is used by a non-privileged user

#### Rationale

It is highly unusual for a non privileged user to `mount` file systems to the system. While tracking `mount` commands gives the system administrator evidence that external media may have been mounted (based on a review of the source of the mount and confirming it's an external media type), it does not conclusively indicate that data was exported to the media. System administrators who wish to determine if data were exported, would also have to track successful `open`, `creat` and `truncate` system calls requiring write access to a file under the mount point of the external media file system. This could give a fair indication that a write occurred. The only way to truly prove it, would be to track successful writes to the external media. Tracking write system calls could quickly fill up the audit log and is not recommended. Recommendations on configuration options to track data export to media is beyond the scope of this document.

**Note:** This tracks successful and unsuccessful mount commands. File system mounts do not have to come from external media and this action still does not verify write (e.g. CD ROMS)

#### Audit

For 64 bit systems perform the following command and ensure the output is as shown to determine if filesystem mounts are recorded.

```
# grep mounts /etc/audit/audit.rules
-a always,exit -F arch=b64 -S mount -F auid>=500 -F auid!=4294967295 -k mounts
-a always,exit -F arch=b32 -S mount -F auid>=500 -F auid!=4294967295 -k mounts
```

For 32 bit systems perform the following command and ensure the output is as shown to determine if filesystem mounts are recorded.

```
# grep mounts /etc/audit/audit.rules
-a always,exit -F arch=b32 -S mount -F auid>=500 -F auid!=4294967295 -k mounts
```

#### Remediation

For 64 bit systems, add the following lines to the /etc/audit/audit.rules file.

```
-a always,exit -F arch=b64 -S mount -F auid>=500 -F auid!=4294967295 -k mounts
-a always,exit -F arch=b32 -S mount -F auid>=500 -F auid!=4294967295 -k mounts

# Execute the following command to restart auditd
# pkill -HUP -P 1 auditd
```

For 32 bit systems, add the following lines to the /etc/audit/audit.rules file.

```
-a always,exit -F arch=b32 -S mount -F auid>=500 -F auid!=4294967295 -k mounts

# Execute the following command to restart auditd
# pkill -HUP -P 1 auditd
```

<a id="rec-8-1-14"></a>

### 8.1.14 Collect File Deletion Events by User (Scored)

*PDF pages 101-102*

> **Derived for automation** (not CIS text): 2 audit rules

#### Profile Applicability

  Level 2

#### Description

Monitor the use of system calls associated with the deletion or renaming of files and file attributes. This configuration statement sets up monitoring for the `unlink` (remove a file), `unlinkat` (remove a file attribute), `rename` (rename a file) and `renameat` (rename a file attribute) system calls and tags them with the identifier "delete".

#### Rationale

Monitoring these calls from non-privileged users could provide a system administrator with evidence that inappropriate removal of files and file attributes associated with protected files is occurring. While this audit option will look at all events, system administrators will want to look for specific privileged files that are being deleted or altered.

#### Audit

For 64 bit systems, perform the following command and ensure the output is as shown to determine if file deletion events by user are recorded.

```
# grep delete /etc/audit/audit.rules
-a always,exit -F arch=b64 -S unlink -S unlinkat -S rename -S renameat -F auid>=500 \ -F auid!=4294967295 -k delete
-a always,exit -F arch=b32 -S unlink -S unlinkat -S rename -S renameat -F auid>=500 \ -F auid!=4294967295 -k delete
```

For 32 bit systems, perform the following command and ensure the output is as shown to determine if file deletion events by user are recorded.

```
# grep delete /etc/audit/audit.rules
-a always,exit -F arch=b32 -S unlink -S unlinkat -S rename -S renameat -F auid>=500 \ -F auid!=4294967295 -k delete
```

#### Remediation

At a minimum, configure the audit system to collect file deletion events for all users and root.

For 64 bit systems, add the following to the /etc/audit/audit.rules file.

```
-a always,exit -F arch=b64 -S unlink -S unlinkat -S rename -S renameat -F auid>=500 \ -F auid!=4294967295 -k delete
-a always,exit -F arch=b32 -S unlink -S unlinkat -S rename -S renameat -F auid>=500 \ -F auid!=4294967295 -k delete

# Execute the following command to restart auditd
# pkill -HUP -P 1 auditd
```

For 32 bit systems, add the following to the /etc/audit/audit.rules file.

```
-a always,exit -F arch=b32 -S unlink -S unlinkat -S rename -S renameat -F auid>=500 \ -F auid!=4294967295 -k delete

# Execute the following command to restart auditd
# pkill -P 1-HUP auditd
```

<a id="rec-8-1-15"></a>

### 8.1.15 Collect Changes to System Administration Scope (sudoers) (Scored)

*PDF pages 102-103*

> **Derived for automation** (not CIS text): 1 audit rules

#### Profile Applicability

  Level 2

#### Description

Monitor scope changes for system administrations. If the system has been properly configured to force system administrators to log in as themselves first and then use the `sudo` command to execute privileged commands, it is possible to monitor changes in scope. The file `/etc/sudoers` will be written to when the file or its attributes have changed. The audit records will be tagged with the identifier "scope."

#### Rationale

Changes in the `/etc/sudoers` file can indicate that an unauthorized change has been made to scope of system administrator activity.

#### Audit

Perform the following to determine if changes to `/etc/sudoers` are recorded.

```
# grep scope /etc/audit/audit.rules
-w /etc/sudoers -p wa -k scope
```

#### Remediation

Add the following lines to the `/etc/audit/audit.rules` file.

```
-w /etc/sudoers -p wa -k scope

# Execute the following command to restart auditd
# pkill -HUP -P 1 auditd
```

<a id="rec-8-1-16"></a>

### 8.1.16 Collect System Administrator Actions (sudolog) (Scored)

*PDF pages 103-103*

> **Derived for automation** (not CIS text): 1 audit rules

#### Profile Applicability

  Level 2

#### Description

Monitor the `sudo` log file. If the system has been properly configured to disable the use of the `su` command and force all administrators to have to log in first and then use `sudo` to execute privileged commands, then all administrator commands will be logged to `/var/log/sudo.log`. Any time a command is executed, an audit event will be triggered as the `/var/log/sudo.log` file will be opened for write and the executed administration command will be written to the log.

#### Rationale

Changes in `/var/log/sudo.log` indicate that an administrator has executed a command or the log file itself has been tampered with. Administrators will want to correlate the events written to the audit trail with the records written to `/var/log/sudo.log` to verify if unauthorized commands have been executed.

#### Audit

Perform the following to determine if administrator activity is recorded.

```
# grep actions /etc/audit/audit.rules
-w /var/log/sudo.log -p wa -k actions
```

#### Remediation

Add the following lines to the `/etc/audit/audit.rules` file.

```
-w /var/log/sudo.log -p wa -k actions

# Execute the following command to restart auditd
# pkill -HUP -P 1 auditd
```

**Note:** The system must be configured with `su` disabled (See Item 7.6 Restrict Access to the su Command) to force all command execution through `sudo`. This will not be effective on the console, as administrators can log in as root.

<a id="rec-8-1-17"></a>

### 8.1.17 Collect Kernel Module Loading and Unloading (Scored)

*PDF pages 103-104*

> **Derived for automation** (not CIS text): 5 audit rules

#### Profile Applicability

  Level 2

#### Description

Monitor the loading and unloading of kernel modules. The programs `insmod` (install a kernel module), `rmmod` (remove a kernel module), and `modprobe` (a more sophisticated program to load and unload modules, as well as some other features) control loading and unloading of modules. The `init_module` (load a module) and `delete_module` (delete a module) system calls control loading and unloading of modules. Any execution of the loading and unloading module programs and system calls will trigger an audit record with an identifier of "modules".

#### Rationale

Monitoring the use of `insmod`, `rmmod` and `modprobe` could provide system administrators with evidence that an unauthorized user loaded or unloaded a kernel module, possibly compromising the security of the system. Monitoring of the `init_module` and `delete_module` system calls would reflect an unauthorized user attempting to use a different program to load and unload modules.

#### Audit

Perform the following to determine if kernel module loading and unloading is recorded.

```
# grep modules /etc/audit/audit.rules
-w /sbin/insmod -p x -k modules
-w /sbin/rmmod -p x -k modules
-w /sbin/modprobe -p x -k modules
For 32 bit systems
-a always,exit arch=b32 -S init_module -S delete_module -k modules
For 64 bit systems
-a always,exit arch=b64 -S init_module -S delete_module -k modules
```

#### Remediation

Add the following lines to the /etc/audit/audit.rules file.

```
-w /sbin/insmod -p x -k modules
-w /sbin/rmmod -p x -k modules
-w /sbin/modprobe -p x -k modules
For 32 bit systems, add
-a always,exit arch=b32 -S init_module -S delete_module -k modules
For 64 bit systems, add
-a always,exit arch=b64 -S init_module -S delete_module -k modules
```

<a id="rec-8-1-18"></a>

### 8.1.18 Make the Audit Configuration Immutable (Scored)

*PDF pages 104-105*

> **Derived for automation** (not CIS text): 1 audit rules

#### Profile Applicability

  Level 2

#### Description

Set system audit so that audit rules cannot be modified with `auditctl`. Setting the flag "-e 2" forces audit to be put in immutable mode. Audit changes can only be made on system reboot.

#### Rationale

In immutable mode, unauthorized users cannot execute changes to the audit system to potential hide malicious activity and then put the audit rules back. Users would most likely notice a system reboot and that could alert administrators of an attempt to make unauthorized audit changes.

#### Audit

Perform the following to determine if the audit configuration is immutable.

```
# grep "^-e 2" /etc/audit/audit.rules
-e 2
```

#### Remediation

Add the following lines to the `/etc/audit/audit.rules` file.

```
-e 2
```

**Note:** This must be the last entry in the `/etc/audit/audit.rules` file

## 8.2 Configure rsyslog

The rsyslog software is recommended as a replacement for the default syslogd daemon and provides improvements over syslogd, such as connection-oriented (i.e. TCP) transmission of logs, the option to log to database formats, and the encryption of log data en route to a central logging server.

<a id="rec-8-2-1"></a>

### 8.2.1 Install the rsyslog package (Scored)

*PDF pages 106-106*

> **Derived for automation** (not CIS text): packages query: rsyslog; packages install: rsyslog

#### Profile Applicability

  Level 1

#### Description

The `rsyslog` package is a third party package that provides many enhancements to syslog, such as multi-threading, TCP communication, message filtering and data base support.

#### Rationale

The security enhancements of rsyslog such as connection-oriented (i.e. TCP) transmission of logs, the option to log to database formats, and the encryption of log data en route to a central logging server) justify installing and configuring the package.

#### Audit

```
# rpm -q rsyslog
rsyslog-<version>
```

#### Remediation

```
# zypper install rsyslog
```

<a id="rec-8-2-2"></a>

### 8.2.2 Ensure the rsyslog Service is activated (Scored)

*PDF pages 106-107*

> **Derived for automation** (not CIS text): systemctl is-enabled: rsyslog; systemctl enable: rsyslog

#### Profile Applicability

  Level 1

#### Description

Once the `rsyslog` package is installed it needs to be activated.

#### Rationale

If the `rsyslog` service is not activated the system will not have a syslog service running.

#### Audit

Perform the following to determine if `rsyslog` is enabled.

```
# systemctl is-enabled rsyslog
```

Ensure result is enabled.

#### Remediation

```
# systemctl enable rsyslog
```

<a id="rec-8-2-3"></a>

### 8.2.3 Configure /etc/rsyslog.conf (Not Scored)

*PDF pages 107-108*

#### Profile Applicability

  Level 1

#### Description

The `/etc/rsyslog.conf` file specifies rules for logging and which files are to be used to log certain classes of messages.

#### Rationale

A great deal of important security-related information is sent via `rsyslog` (e.g., successful and failed su attempts, failed login attempts, root login attempts, etc.).

#### Audit

Review the contents of the `/etc/rsyslog.conf` file to ensure appropriate logging is set. In addition, perform the following command and ensure that the log files are logging information:

```
# ls -l /var/log/
```

#### Remediation

Edit the following lines in the `/etc/rsyslog.conf` file as appropriate for your environment:

```
*.emerg :omusrmsg:*
mail.* -/var/log/mail
mail.info -/var/log/mail.info
mail.warning -/var/log/mail.warn
mail.err /var/log/mail.err
news.crit -/var/log/news/news.crit
news.err -/var/log/news/news.err
news.notice -/var/log/news/news.notice
*.=warning;*.=err -/var/log/warn
*.crit /var/log/warn
*.*;mail.none;news.none -/var/log/messages
local0,local1.* -/var/log/localmessages
local2,local3.* -/var/log/localmessages
local4,local5.* -/var/log/localmessages
local6,local7.* -/var/log/localmessages
```

Execute the following command to restart rsyslogd

```
# pkill -HUP rsyslogd
```

#### References

1. See the rsyslog.conf(5) man page for more information.

<a id="rec-8-2-4"></a>

### 8.2.4 Create and Set Permissions on rsyslog Log Files (Scored)

*PDF pages 108-109*

#### Profile Applicability

  Level 1

#### Description

A log file must already exist for `rsyslog` to be able to write to it.

#### Rationale

It is important to ensure that log files exist and have the correct permissions to ensure that sensitive `rsyslog` data is archived and protected.

#### Audit

For each <logfile> listed in the `/etc/rsyslog.conf` file, perform the following command and verify that the <owner>:<group> is `root:root` and the permissions are `0600` (for sites that have not implemented a secure group) and `root:securegrp` with permissions of `0640` (for sites that have implemented a secure group):

```
# ls -l <logfile>
```

#### Remediation

For sites that have **not** implemented a secure admin group:

Create the `/var/log/` directory and for each <logfile> listed in the `/etc/rsyslog.conf` file, perform the following commands:

```
# touch <logfile>
# chown root:root <logfile>
# chmod og-rwx <logfile>
```

For sites that **have** implemented a secure admin group:

Create the `/var/log/` directory and for each <logfile> listed in the `/etc/rsyslog.conf` file, perform the following commands (where is the name of the security group):

```
# touch <logfile>
# chown root:<securegrp> <logfile>
# chmod g-wx,o-rwx<logfile>
```

#### References

1. See the rsyslog.conf(5) man page for more information.

<a id="rec-8-2-5"></a>

### 8.2.5 Configure rsyslog to Send Logs to a Remote Log Host (Scored)

*PDF pages 109-110*

#### Profile Applicability

  Level 1

#### Description

The `rsyslog` utility supports the ability to send logs it gathers to a remote log host running `syslogd(8)` or to receive messages from remote hosts, reducing administrative overhead.

#### Rationale

Storing log data on a remote host protects log integrity from local attacks. If an attacker gains root access on the local system, they could tamper with or remove log data that is stored on the local system

#### Audit

Review the `/etc/rsyslog.conf` file and verify that logs are sent to a central host (where logfile.example.com is the name of your central log host).

```
# grep "^*.*[^I][^I]*@" /etc/rsyslog.conf
*.* @@loghost.example.com
```

#### Remediation

Edit the `/etc/rsyslog.conf` file and add the following line (where logfile.example.com is the name of your central log host).

```
*.* @@loghost.example.com

# Execute the following command to restart rsyslogd
# pkill -HUP rsyslogd
```

**Note:** The double "at" sign (`@@`) directs `rsyslog` to use TCP to send log messages to the server, which is a more reliable transport mechanism than the default UDP protocol.

#### References

1. See the rsyslog.conf(5) man page for more information.

<a id="rec-8-2-6"></a>

### 8.2.6 Accept Remote rsyslog Messages Only on Designated Log Hosts (Not Scored)

*PDF pages 110-111*

#### Profile Applicability

  Level 1

#### Description

By default, `rsyslog` does not listen for log messages coming in from remote systems. The `ModLoad` tells `rsyslog` to load the `imtcp.so` module so it can listen over a network via TCP. The `InputTCPServerRun` option instructs `rsyslogd` to listen on the specified TCP port.

#### Rationale

The guidance in the section ensures that remote log hosts are configured to only accept `rsyslog` data from hosts within the specified domain and that those systems that are not designed to be log hosts do not accept any remote `rsyslog` messages. This provides protection from spoofed log data and ensures that system administrators are reviewing reasonably complete syslog data in a central location.

#### Audit

```
# grep '$ModLoad imtcp.so' /etc/rsyslog.conf
$ModLoad imtcp.so
# grep '$InputTCPServerRun' /etc/rsyslog.conf
$InputTCPServerRun 514
```

#### Remediation

For hosts that are designated as log hosts, edit the `/etc/rsyslog.conf` file and un-comment the following lines:

```
$ModLoad imtcp.so
$InputTCPServerRun 514
```

Execute the following command to restart `rsyslogd`:

```
# pkill -HUP rsyslogd
```

#### References

1. See the rsyslog(8) man page for more information.

## 8.3 Advanced Intrusion Detection Environment (AIDE)

AIDE is a file integrity checking tool, similar in nature to Tripwire. While it cannot prevent intrusions, it can detect unauthorized changes to configuration files by alerting when the files are changed. When setting up AIDE, decide internally what the site policy will be concerning integrity checking. Review the AIDE quick start guide and AIDE documentation before proceeding.

<a id="rec-8-3-1"></a>

### 8.3.1 Install AIDE (Scored)

*PDF pages 112-112*

> **Derived for automation** (not CIS text): packages install: aide

#### Profile Applicability

  Level 2

#### Description

In some installations, AIDE is not installed automatically.

#### Rationale

Install AIDE to make use of the file integrity features to monitor critical files for changes that could affect the security of the system.

#### Audit

```
Perform the following to determine if AIDE is installed.
# rpm -q aide
aide.<package version>.<hardware platform>
```

#### Remediation

Use yum to install AIDE (-y option may be used to assume yes at all prompts):

```
# zypper install aide
<Output messages from zypper install>
Installing: aide-<version>....................[done]
```

Initialize AIDE:

```
# /usr/bin/aide --init
```

**Note:** The prelinking feature can interfere with AIDE because it alters binaries to speed up their start up times.  Run `/usr/sbin/prelink -ua` to restore the binaries to their prelinked state, thus avoiding false positives from AIDE.

<a id="rec-8-3-2"></a>

### 8.3.2 Implement Periodic Execution of File Integrity (Scored)

*PDF pages 112-113*

#### Profile Applicability

  Level 2

#### Description

Implement periodic file checking, in compliance with site policy.

#### Rationale

Periodic file checking allows the system administrator to determine on a regular basis if critical files have been changed in an unauthorized fashion.

#### Audit

Perform the following to determine if there is a `cron` job scheduled to run the aide check.

```
# crontab -u root -l | grep aide
0 5 * * * /usr/sbin/aide --check
```

#### Remediation

Execute the following command:

```
# crontab -u root -e
```

Add the following line to the crontab:

```
0 5 * * * /usr/sbin/aide --check
```

**Note:** The checking in this instance occurs every day at 5am. Alter the frequency and time of the checks in compliance with site policy.

<a id="rec-8-4"></a>

### 8.4 Configure logrotate (Not Scored)

*PDF pages 113-114*

#### Profile Applicability

  Level 1

#### Description

The system includes the capability of rotating log files regularly to avoid filling up the system with logs or making the logs unmanageable large. The file `/etc/logrotate.d/syslog` is the configuration file used to rotate log files created by `syslog` or `rsyslog`.

#### Rationale

By keeping the log files smaller and more manageable, a system administrator can easily archive these files to another system and spend less time looking through inordinately large log files.

#### Audit

Perform the following to determine if the appropriate system logs are rotated according to your site policy.

```
# grep '{' /var/logrotate.d/syslog
/var/log/warn /var/log/messages /var/log/allmessages /var/log/localmessages /var/log/firewall /var/log/acpid /var/log/NetworkManager {
/var/log/mail /var/log/mail.info /var/log/mail.warn /var/log/mail.err { /var/log/news/news.crit /var/log/news/news.err /var/log/news/news.notice {
```

#### Remediation

Edit the `/etc/logrotate.d/syslog` file to include appropriate system logs according to your site policy:

```
/var/log/warn /var/log/messages /var/log/allmessages /var/log/localmessages /var/log/firewall /var/log/acpid /var/log/NetworkManager {
/var/log/mail /var/log/mail.info /var/log/mail.warn /var/log/mail.err { /var/log/news/news.crit /var/log/news/news.err /var/log/news/news.notice {
```
