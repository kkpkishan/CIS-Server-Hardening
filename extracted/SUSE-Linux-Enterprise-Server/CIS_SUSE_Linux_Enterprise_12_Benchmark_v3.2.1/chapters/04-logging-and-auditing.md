# CIS SUSE Linux Enterprise 12 Benchmark v3.2.1

[Back to index](../README.md)

## 4 Logging and Auditing

The items in this section describe how to configure logging, log monitoring, and auditing, using tools included in most distributions.

It is recommended that `rsyslog` be used for logging (with `logwatch` providing summarization) and `auditd` be used for auditing (with `aureport` providing summarization) to automatically monitor logs for intrusion attempts and other suspicious system behavior.

In addition to the local log files created by the steps in this section, it is also recommended that sites collect copies of their system logs on a secure, centralized log server via an encrypted connection. Not only does centralized logging help sites correlate events that may be occurring on multiple systems, but having a second copy of the system log information may be critical after a system compromise where the attacker has modified the local log files on the affected system(s). If a log correlation system is deployed, configure it to process the logs described in this section.

Because it is often necessary to correlate log information from many different systems (particularly after a security incident) it is recommended that the time be synchronized among systems and devices connected to the local network. The standard Internet protocol for time synchronization is the Network Time Protocol (NTP), which is supported by most network-ready devices. See the `ntpd(8)` manual page for more information on configuring NTP.

It is important that all logs described in this section be monitored on a regular basis and correlated to determine trends. A seemingly innocuous entry in one log could be more significant when compared to an entry in another log.

**Note:** There really isn't a "one size fits all" solution to the permissions on log files. Many sites utilize group permissions so that administrators who are in a defined security group, such as "wheel" do not have to elevate privileges to root in order to read log files. Also, if a third party log aggregation tool is used, it may need to have group permissions to read the log files, which is preferable to having it run setuid to root. Therefore, there are two remediation and audit steps for log file permissions. One is for systems that do not have a secured group method implemented that only permits root to read the log files (`root:root 600`). The other is for sites that do have such a setup and are designated as `root:securegrp 640` where `securegrp` is the defined security group (in some cases `wheel`).

## 4.1 Configure System Accounting (auditd)

System auditing, through `auditd`, allows system administrators to monitor their systems such that they can detect unauthorized access or modification of data. By default, auditd will audit system logins, account modifications, and authentication events. Events will be logged to `/var/log/audit/audit.log`. The recording of these events will use a modest amount of disk space on a system. If significantly more events are captured, additional on system or off system storage may need to be allocated.

**Note:**

- The recommendations in this section implement an audit policy that produces large quantities of logged data. In some environments it can be challenging to store or process these logs and as such they are marked as Level 2 for both Servers and Workstations.

- For 64 bit systems that have arch as a rule parameter, you will need two rules: one for 64 bit and one for 32 bit systems. For 32 bit systems, only one rule is needed.

- Several recommendations in this section filter based off of `auid>=1000` for unprivileged non-system users. Some systems may have a non-default UID_MIN setting, consult the `UID_MIN` setting in `/etc/login.defs` to determine the UID_MIN setting for your system.

- Once all audit rules have been added to a file or files in the `/etc/audit/rules.d/` directory, **the** `auditd` **service must be re-started, or** **the system rebooted, for the new rules to be included**.

- The audit and remediation in this section look for a 'key' value. **The 'key' value** **may be different for the audit settings on your system**.

## 4.1.1 Ensure auditing is enabled

The capturing of system events provides system administrators with information to allow them to determine if unauthorized access to their system is occurring.

<a id="rec-4-1-1-1"></a>

### 4.1.1.1 Ensure auditd is installed (Automated)

*PDF pages 253-253*

> **Derived for automation** (not CIS text): packages query: audit; packages install: audit

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

auditd is the userspace component to the Linux Auditing System. It's responsible for writing audit records to the disk

#### Rationale

The capturing of system events provides system administrators with information to allow them to determine if unauthorized access to their system is occurring.

#### Audit

Run the following command and verify auditd is installed:

```
# rpm -q audit

audit-<version>
```

#### Remediation

Run the following command to Install auditd

```
# zypper install audit
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-4-1-1-2"></a>

### 4.1.1.2 Ensure auditd service is enabled and running (Automated)

*PDF pages 254-254*

> **Derived for automation** (not CIS text): systemctl is-enabled: auditd; systemctl status: auditd; systemctl enable --now: auditd

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Turn on the `auditd` daemon to record system events.

#### Rationale

The capturing of system events provides system administrators with information to allow them to determine if unauthorized access to their system is occurring.

#### Audit

Run the following command to verify `auditd` is enabled:

```
# systemctl is-enabled auditd

enabled
```

Run the following command to verify that `auditd` is running:

```
# systemctl status auditd | grep 'Active: active (running) '

   Active: active (running) since <time and date>
```

#### Remediation

Run the following command to enable and start `auditd`:

```
# systemctl --now enable auditd
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-4-1-1-3"></a>

### 4.1.1.3 Ensure auditing for processes that start prior to auditd is enabled (Automated)

*PDF pages 255-256*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Configure `grub` so that processes that are capable of being audited can be audited even if they start up prior to `auditd` startup.

#### Rationale

Audit events need to be captured on processes that start up prior to `auditd` , so that potential malicious activity cannot go undetected.

**Note:** This recommendation is designed around the `grub2` bootloader, if `LILO` or another bootloader is in use in your environment enact equivalent settings.

#### Audit

Run the following command and verify that each linux line has the audit=1 parameter set:

```
# grep "^\s*linux" /boot/grub2/grub.cfg | grep -v "audit=1"
```

Nothing should be returned.

#### Remediation

Edit `/etc/default/grub` and add `audit=1` to `GRUB_CMDLINE_LINUX`:

```
GRUB_CMDLINE_LINUX="audit=1"
```

Run the following command to update the `grub2` configuration:

```
# grub2-mkconfig -o /boot/grub2/grub.cfg
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

## 4.1.2 Configure Data Retention

When auditing, it is important to carefully configure the storage requirements for audit logs. By default, auditd will max out the log files at 5MB and retain only 4 copies of them. Older versions will be deleted. It is possible on a system that the 20 MBs of audit logs may fill up the system causing loss of audit data. While the recommendations here provide guidance, check your site policy for audit storage requirements.

<a id="rec-4-1-2-1"></a>

### 4.1.2.1 Ensure audit log storage size is configured (Automated)

*PDF pages 258-259*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Configure the maximum size of the audit log file. Once the log reaches the maximum size, it will be rotated and a new log file will be started.

**Note:**

- The `max_log_file` parameter is measured in megabytes.

- Other methods of log rotation may be appropriate based on-site policy. One example is time-based rotation strategies which don't have native support in auditd configurations. Manual audit of custom configurations should be evaluated for effectiveness and completeness.

#### Rationale

It is important that an appropriate size is determined for log files so that they do not impact the system and audit data is not lost.

#### Audit

Run the following command and ensure output is in compliance with site policy:

```
# grep max_log_file /etc/audit/auditd.conf

max_log_file = <MB>
```

#### Remediation

Set the following parameter in `/etc/audit/auditd.conf` in accordance with site policy:

```
max_log_file = <MB>
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. | ● | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

<a id="rec-4-1-2-2"></a>

### 4.1.2.2 Ensure audit logs are not automatically deleted (Automated)

*PDF pages 260-260*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The `max_log_file_action` setting determines how to handle the audit log file reaching the max file size. A value of `keep_logs` will rotate the logs but never delete old logs.

#### Rationale

In high security contexts, the benefits of maintaining a long audit history exceed the cost of storing the audit history.

#### Audit

Run the following command and verify output matches:

```
# grep max_log_file_action /etc/audit/auditd.conf

max_log_file_action = keep_logs
```

#### Remediation

Set the following parameter in `/etc/audit/auditd.conf:`

```
max_log_file_action = keep_logs
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

<a id="rec-4-1-2-3"></a>

### 4.1.2.3 Ensure system is disabled when audit logs are full (Automated)

*PDF pages 261-262*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The `auditd` daemon can be configured to halt the system when the audit logs are full.

#### Rationale

In high security contexts, the risk of detecting unauthorized access or nonrepudiation exceeds the benefit of the system's availability.

#### Audit

Run the following commands and verify output matches:

```
# grep space_left_action /etc/audit/auditd.conf

space_left_action = email
# grep action_mail_acct /etc/audit/auditd.conf

action_mail_acct = root
# grep admin_space_left_action /etc/audit/auditd.conf

admin_space_left_action = halt
```

#### Remediation

Set the following parameters in `/etc/audit/auditd.conf:`

```
space_left_action = email
action_mail_acct = root
admin_space_left_action = halt
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

<a id="rec-4-1-2-4"></a>

### 4.1.2.4 Ensure audit_backlog_limit is sufficient (Automated)

*PDF pages 263-264*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The backlog limit has a default setting of 64

#### Rationale

During boot if `audit=1`, then the backlog will hold 64 records. If more that 64 records are created during boot, auditd records will be lost and potential malicious activity could go undetected.

#### Audit

Run the following commands and verify the `audit_backlog_limit=` parameter is set to an appropriate size for your organization

```
# grep "^\s*linux" /boot/grub2/grub.cfg | grep -v "audit_backlog_limit="
```

Nothing should be returned.

```
# grep "audit_backlog_limit=" /boot/grub2/grub.cfg

Ensure the returned value complies with local site policy
```

Recommended that this value be `8192` or larger.

#### Remediation

Edit /etc/default/grub and add `audit_backlog_limit=<BACKLOG SIZE>` to GRUB_CMDLINE_LINUX: Example:

```
GRUB_CMDLINE_LINUX="audit_backlog_limit=8192"
```

Run the following command to update the grub2 configuration:

```
# grub2-mkconfig -o /boot/grub2/grub.cfg
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-4-1-3"></a>

### 4.1.3 Ensure events that modify date and time information are collected (Automated)

*PDF pages 265-267*

> **Derived for automation** (not CIS text): 8 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Capture events where the system date and/or time has been modified. The parameters in this section are set to determine if the `adjtimex` (tune kernel clock), `settimeofday` (Set time, using timeval and timezone structures) `stime` (using seconds since 1/1/1970) or `clock_settime` (allows for the setting of several internal clocks and timers) system calls have been executed and always write an audit record to the `/var/log/audit.log` file upon exit, tagging the records with the identifier "time-change"

**Note:** Reloading the `auditd` config to set active settings requires the `auditd` service to be restarted, and may require a system reboot.

#### Rationale

Unexpected changes in system date and/or time could be a sign of malicious activity on the system.

#### Audit

On a 32 bit system run the following commands:

```
# grep time-change /etc/audit/rules.d/*.rules

# auditctl -l | grep time-change
```

Verify output of both matches:

```
-a always,exit -F arch=b32 -S adjtimex -S settimeofday -S stime -k time-change
-a always,exit -F arch=b32 -S clock_settime -k time-change
-w /etc/localtime -p wa -k time-change
```

On a 64 bit system run the following commands: Run the following command and verify rules are in a `.rules` file:

```
# grep time-change /etc/audit/rules.d/*.rules
```

Verify output matches:

```
/etc/audit/rules.d/time_change.rules:-a always,exit -F arch=b64 -S adjtimex -S settimeofday -k time-change
/etc/audit/rules.d/time_change.rules:-a always,exit -F arch=b32 -S adjtimex -S settimeofday -S stime -k time-change /etc/audit/rules.d/time_change.rules:-a always,exit -F arch=b64 -S clock_settime -k time-change
/etc/audit/rules.d/time_change.rules:-a always,exit -F arch=b32 -S clock_settime -k time-change
/etc/audit/rules.d/time_change.rules:-w /etc/localtime -p wa -k time-change
```

Run the following command and verify the rules are in the running `auditd` config:

```
# auditctl -l | grep time-change
```

Verify output matches:

```
-a always,exit -F arch=b64 -S adjtimex,settimeofday -F key=time-change
-a always,exit -F arch=b32 -S stime,settimeofday,adjtimex -F key=time-change -a always,exit -F arch=b64 -S clock_settime -F key=time-change
-a always,exit -F arch=b32 -S clock_settime -F key=time-change
-w /etc/localtime -p wa -k time-change
```

#### Remediation

For 32 bit systems Edit or create a file in the `/etc/audit/rules.d/` directory ending in `.rules` Example: `vi /etc/audit/rules.d/time_change.rules` and add the following lines:

```
-a always,exit -F arch=b32 -S adjtimex -S settimeofday -S stime -k time-change
-a always,exit -F arch=b32 -S clock_settime -k time-change
-w /etc/localtime -p wa -k time-change
```

For 64 bit systems Edit or create a file in the `/etc/audit/rules.d/` directory ending in `.rules` Example: `vi /etc/audit/rules.d/time_change.rules` and add the following lines:

```
-a always,exit -F arch=b64 -S adjtimex -S settimeofday -k time-change
-a always,exit -F arch=b32 -S adjtimex -S settimeofday -S stime -k time-change
-a always,exit -F arch=b64 -S clock_settime -k time-change
-a always,exit -F arch=b32 -S clock_settime -k time-change
-w /etc/localtime -p wa -k time-change
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |

<a id="rec-4-1-4"></a>

### 4.1.4 Ensure events that modify user/group information are collected (Automated)

*PDF pages 268-269*

> **Derived for automation** (not CIS text): 4 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Record events affecting the `group` , `passwd` (user IDs), `shadow` and `gshadow` (passwords) or `/etc/security/opasswd` (old passwords, based on remember parameter in the PAM configuration) files. The parameters in this section will watch the files to see if they have been opened for write or have had attribute changes (e.g. permissions) and tag them with the identifier "identity" in the audit log file.

**Note:** Reloading the `auditd` config to set active settings may require a system reboot.

#### Rationale

Unexpected changes to these files could be an indication that the system has been compromised and that an unauthorized user is attempting to hide their activities or compromise additional accounts.

#### Audit

Run the following command and verify rules are in a `.rules` file:

```
# grep identity /etc/audit/rules.d/*.rules
```

Verify the output matches:

```
/etc/audit/rules.d/identity.rules:-w /etc/group -p wa -k identity /etc/audit/rules.d/identity.rules:-w /etc/passwd -p wa -k identity /etc/audit/rules.d/identity.rules:-w /etc/shadow -p wa -k identity /etc/audit/rules.d/identity.rules:-w /etc/security/opasswd -p wa -k identity
```

Run the following command and verify the rules are in the running `auditd` config:

```
# auditctl -l | grep identity
```

Verify the output matches:

```
-w /etc/group -p wa -k identity
-w /etc/passwd -p wa -k identity
-w /etc/shadow -p wa -k identity
-w /etc/security/opasswd -p wa -k identity
```

#### Remediation

Edit or create a file in the `/etc/audit/rules.d/` directory ending in `.rules` Example: `vi /etc/audit/rules.d/identity.rules` and add the following lines:

```
-w /etc/group -p wa -k identity
-w /etc/passwd -p wa -k identity
-w /etc/shadow -p wa -k identity
-w /etc/security/opasswd -p wa -k identity
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 4.8 Log and Alert on Changes to Administrative Group Membership<br>Configure systems to issue a log entry and alert when an account is added to or removed from any group assigned administrative privileges. |  | ● | ● |

<a id="rec-4-1-5"></a>

### 4.1.5 Ensure events that modify the system's network environment are collected (Automated)

*PDF pages 270-273*

> **Derived for automation** (not CIS text): 9 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Record changes to network environment files or system calls. The below parameters monitor the sethostname (set the systems host name) or setdomainname (set the systems domainname) system calls, and write an audit event on system call exit. The other parameters monitor the `/etc/issue` and `/etc/issue.net` files (messages displayed pre-login), `/etc/hosts` (file containing host names and associated IP addresses) and `/etc/sysconfig/network` (directory containing network interface scripts and configurations) files.

**Note:** Reloading the auditd config to set active settings requires the `auditd` service to be restarted, and may require a system reboot.

#### Rationale

Monitoring `sethostname` and `setdomainname` will identify potential unauthorized changes to host and domainname of a system. The changing of these names could potentially break security parameters that are set based on those names. The `/etc/hosts` file is monitored for changes in the file that can indicate an unauthorized intruder is trying to change machine associations with IP addresses and trick users and processes into connecting to unintended machines. Monitoring `/etc/issue` and `/etc/issue.net` is important, as intruders could put disinformation into those files and trick users into providing information to the intruder. Monitoring `/etc/sysconfig/network` is important as it can show if network interfaces or scripts are being modified in a way that can lead to the machine becoming unavailable or compromised. All audit records will be tagged with the identifier "system-locale."

#### Audit

**- IF -** `/etc/issue` is not a symlink to `/run/issue` and the issue generator is not being used to create a volatile banner file: On a 32 bit system run the following commands:

```
# grep system-locale /etc/audit/rules.d/*.rules

# auditctl -l | grep system-locale
```

Verify output of both matches:

```
-a always,exit -F arch=b32 -S sethostname -S setdomainname -k system-locale -w /etc/issue -p wa -k system-locale
-w /etc/issue.net -p wa -k system-locale
-w /etc/hosts -p wa -k system-locale
-w /etc/sysconfig/network -p wa -k system-locale
```

On a 64 bit system run the following commands: Run the following command and verify rules are in a `.rules` file:

```
# grep system-locale /etc/audit/rules.d/*.rules
```

Verify output matches:

```
/etc/audit/rules.d/system-locale.rules:-a always,exit -F arch=b64 -S sethostname -S setdomainname -k system-locale /etc/audit/rules.d/system-locale.rules:-a always,exit -F arch=b32 -S sethostname -S setdomainname -k system-locale /etc/audit/rules.d/system-locale.rules:-w /etc/issue -p wa -k system-locale /etc/audit/rules.d/system-locale.rules:-w /etc/issue.net -p wa -k system-locale
/etc/audit/rules.d/system-locale.rules:-w /etc/hosts -p wa -k system-locale /etc/audit/rules.d/system-locale.rules:-w /etc/sysconfig/network -p wa -k system-locale
```

Run the following command and verify the rules are in the running `auditd` config:

```
# auditctl -l | grep system-locale
```

Verify output matches:

```
-a always,exit -F arch=b64 -S sethostname,setdomainname -F key=system-locale -a always,exit -F arch=b32 -S sethostname,setdomainname -F key=system-locale -w /etc/issue -p wa -k system-locale
-w /etc/issue.net -p wa -k system-locale
-w /etc/hosts -p wa -k system-locale
-w /etc/sysconfig/network -p wa -k system-locale
```

**- IF -** the issue generator service is enabled then `/etc/issue` is a symlink and `/run/issue` should be verified instead: On a 32 bit system run the following commands:

```
# grep system-locale /etc/audit/rules.d/*.rules

# auditctl -l | grep system-locale
```

Verify output of both matches:

```
-a always,exit -F arch=b32 -S sethostname -S setdomainname -k system-locale -w /run/issue -p wa -k system-locale
-w /etc/issue.net -p wa -k system-locale
-w /etc/hosts -p wa -k system-locale
-w /etc/sysconfig/network -p wa -k system-locale
```

On a 64 bit system run the following commands: Run the following command and verify rules are in a `.rules` file:

```
# grep system-locale /etc/audit/rules.d/*.rules
```

Verify output matches:

```
/etc/audit/rules.d/system-locale.rules:-a always,exit -F arch=b64 -S sethostname -S setdomainname -k system-locale /etc/audit/rules.d/system-locale.rules:-a always,exit -F arch=b32 -S sethostname -S setdomainname -k system-locale /etc/audit/rules.d/system-locale.rules:-w /run/issue -p wa -k system-locale /etc/audit/rules.d/system-locale.rules:-w /etc/issue.net -p wa -k system-locale
/etc/audit/rules.d/system-locale.rules:-w /etc/hosts -p wa -k system-locale /etc/audit/rules.d/system-locale.rules:-w /etc/sysconfig/network -p wa -k system-locale
```

Run the following command and verify the rules are in the running `auditd` config:

```
# auditctl -l | grep system-locale
```

Verify output matches:

```
-a always,exit -F arch=b64 -S sethostname,setdomainname -F key=system-locale -a always,exit -F arch=b32 -S sethostname,setdomainname -F key=system-locale -w /run/issue -p wa -k system-locale
-w /etc/issue.net -p wa -k system-locale
-w /etc/hosts -p wa -k system-locale
-w /etc/sysconfig/network -p wa -k system-locale
```

#### Remediation

**- IF -** `/etc/issue` is not a symlink to `/run/issue` and the issue generator is not being used to create a volatile banner file: For 32 bit systems Edit or create a file in the `/etc/audit/rules.d/` directory ending in `.rules` Example: `vi /etc/audit/rules.d/system_locale.rules` and add the following lines:

```
-a always,exit -F arch=b32 -S sethostname -S setdomainname -k system-locale -w /etc/issue -p wa -k system-locale
-w /etc/issue.net -p wa -k system-locale
-w /etc/hosts -p wa -k system-locale
-w /etc/sysconfig/network -p wa -k system-locale
```

For 64 bit systems Edit or create a file in the `/etc/audit/rules.d/` directory ending in `.rules` Example: `vi /etc/audit/rules.d/system_locale.rules` and add the following lines:

```
-a always,exit -F arch=b64 -S sethostname -S setdomainname -k system-locale -a always,exit -F arch=b32 -S sethostname -S setdomainname -k system-locale -w /etc/issue -p wa -k system-locale
-w /etc/issue.net -p wa -k system-locale
-w /etc/hosts -p wa -k system-locale
-w /etc/sysconfig/network -p wa -k system-locale
```

**- IF -** the issue generator service is enabled then `/etc/issue` is a symlink and `/run/issue` should be monitored instead: For 32 bit systems Edit or create a file in the `/etc/audit/rules.d/` directory ending in `.rules` Example: `vi /etc/audit/rules.d/system_locale.rules` and add the following lines:

```
-a always,exit -F arch=b32 -S sethostname -S setdomainname -k system-locale -w /run/issue -p wa -k system-locale
-w /etc/issue.net -p wa -k system-locale
-w /etc/hosts -p wa -k system-locale
-w /etc/sysconfig/network -p wa -k system-locale
```

For 64 bit systems Edit or create a file in the `/etc/audit/rules.d/` directory ending in `.rules` Example: `vi /etc/audit/rules.d/system_locale.rules` and add the following lines:

```
-a always,exit -F arch=b64 -S sethostname -S setdomainname -k system-locale -a always,exit -F arch=b32 -S sethostname -S setdomainname -k system-locale -w /run/issue -p wa -k system-locale
-w /etc/issue.net -p wa -k system-locale
-w /etc/hosts -p wa -k system-locale
-w /etc/sysconfig/network -p wa -k system-locale
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

<a id="rec-4-1-6"></a>

### 4.1.6 Ensure events that modify the system's Mandatory Access Controls are collected (Automated)

*PDF pages 274-275*

> **Derived for automation** (not CIS text): 2 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Monitor SELinux mandatory access controls. The parameters below monitor any write access (potential additional, deletion or modification of files in the directory) or attribute changes to the `/etc/selinux/` and `/usr/share/selinux/` directories.

**Note:**

- If a different Mandatory Access Control method is used, changes to the corresponding directories should be audited.

- Reloading the auditd config to set active settings requires the `auditd` service to be restarted, and may require a system reboot.

#### Rationale

Changes to files in the `/etc/selinux/` and `/usr/share/selinux/` directories could indicate that an unauthorized user is attempting to modify access controls and change security contexts, leading to a compromise of the system.

#### Audit

Run the following commands: Run the following command and verify rules are in a `.rules` file:

```
# grep MAC-policy /etc/audit/rules.d/*.rules
```

Verify output matches:

```
/etc/audit/rules.d/MAC_policy.rules:-w /etc/selinux/ -p wa -k MAC-policy /etc/audit/rules.d/MAC_policy.rules:-w /usr/share/selinux/ -p wa -k MAC-policy
```

Run the following command and verify the rules are in the running `auditd` config:

```
# auditctl -l | grep MAC-policy
```

Verify output matches:

```
-w /etc/selinux/ -p wa -k MAC-policy
-w /usr/share/selinux/ -p wa -k MAC-policy
```

#### Remediation

Edit or create a file in the `/etc/audit/rules.d/` directory ending in `.rules` Example: `vi /etc/audit/rules.d/MAC_policy.rules` and add the following lines:

```
-w /etc/selinux/ -p wa -k MAC-policy
-w /usr/share/selinux/ -p wa -k MAC-policy
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |

<a id="rec-4-1-7"></a>

### 4.1.7 Ensure login and logout events are collected (Automated)

*PDF pages 276-277*

> **Derived for automation** (not CIS text): 3 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Monitor login and logout events. The parameters below track changes to files associated with login/logout events.

- The file `/var/log/faillog` tracks failed events from login.

- The file `/var/log/lastlog` maintain records of the last time a user successfully logged in.

- The file `/var/log/tallylog` maintains records of failures via the `pam_tally2` module

**Note:** Reloading the `auditd` config to set active settings requires the `auditd` service to be restarted, and may require a system reboot.

#### Rationale

Monitoring login/logout events could provide a system administrator with information associated with brute force attacks against user logins.

#### Audit

Run the following commands: Run the following command and verify rules are in a `.rules` file:

```
# grep logins /etc/audit/rules.d/*.rules
```

Verify output matches:

```
/etc/audit/rules.d/logins.rules:-w /var/log/faillog -p wa -k logins /etc/audit/rules.d/logins.rules:-w /var/log/lastlog -p wa -k logins /etc/audit/rules.d/logins.rules:-w /var/log/tallylog -p wa -k logins
```

Run the following command and verify the rules are in the running `auditd` config:

```
# auditctl -l | grep logins
```

Verify output matches:

```
-w /var/log/faillog -p wa -k logins
-w /var/log/lastlog -p wa -k logins
-w /var/log/tallylog -p wa -k logins
```

#### Remediation

Edit or create a file in the `/etc/audit/rules.d/` directory ending in `.rules` Example: `vi /etc/audit/rules.d/logins.rules` and add the following lines:

```
-w /var/log/faillog -p wa -k logins
-w /var/log/lastlog -p wa -k logins
-w /var/log/tallylog -p wa -k logins
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 4.9 Log and Alert on Unsuccessful Administrative Account Login<br>Configure systems to issue a log entry and alert on unsuccessful logins to an administrative account. |  | ● | ● |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |
| v7 | 16.13 Alert on Account Login Behavior Deviation<br>Alert when users deviate from normal login behavior, such as time-of-day, workstation location and duration. |  |  | ● |

<a id="rec-4-1-8"></a>

### 4.1.8 Ensure session initiation information is collected (Automated)

*PDF pages 278-279*

> **Derived for automation** (not CIS text): 3 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Monitor session initiation events. The parameters in this section track changes to the files associated with session events. The file `/var/run/utmp` tracks all currently logged in users. All audit records will be tagged with the identifier "session." The `/var/log/wtmp` file tracks logins, logouts, shutdown, and reboot events. The file `/var/log/btmp` keeps track of failed login attempts and can be read by entering the command `/usr/bin/last -f /var/log/btmp` . All audit records will be tagged with the identifier "logins."

**Note:**

- The `last` command can be used to read `/var/log/wtmp` (`last` with no parameters) and `/var/run/utmp` (`last -f /var/run/utmp`)

- Reloading the auditd config to set active settings requires the `auditd` service to be restarted, and may require a system reboot.

#### Rationale

Monitoring these files for changes could alert a system administrator to logins occurring at unusual hours, which could indicate intruder activity (i.e. a user logging in at a time when they do not normally log in).

#### Audit

Run the following commands: Run the following command and verify rules are in a `.rules` file:

```
# grep -E '(session|logins)' /etc/audit/rules.d/*.rules
```

Verify output includes:

```
/etc/audit/rules.d/session.rules:-w /var/run/utmp -p wa -k session /etc/audit/rules.d/session.rules:-w /var/log/wtmp -p wa -k logins /etc/audit/rules.d/session.rules:-w /var/log/btmp -p wa -k logins
```

Run the following command and verify the rules are in the running `auditd` config:

```
# auditctl -l | grep -E '(session|logins)'
```

Verify output includes:

```
-w /var/run/utmp -p wa -k session
-w /var/log/wtmp -p wa -k logins
-w /var/log/btmp -p wa -k logins
```

#### Remediation

Edit or create a file in the `/etc/audit/rules.d/` directory ending in `.rules` Example: `vi /etc/audit/rules.d/session.rules` and add the following lines:

```
-w /var/run/utmp -p wa -k session
-w /var/log/wtmp -p wa -k logins
-w /var/log/btmp -p wa -k logins
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 4.9 Log and Alert on Unsuccessful Administrative Account Login<br>Configure systems to issue a log entry and alert on unsuccessful logins to an administrative account. |  | ● | ● |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |
| v7 | 16.13 Alert on Account Login Behavior Deviation<br>Alert when users deviate from normal login behavior, such as time-of-day, workstation location and duration. |  |  | ● |

<a id="rec-4-1-9"></a>

### 4.1.9 Ensure discretionary access control permission modification events are collected (Automated)

*PDF pages 280-283*

> **Derived for automation** (not CIS text): 12 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Monitor changes to file permissions, attributes, ownership and group. The parameters in this section track changes for system calls that affect file permissions and attributes. The `chmod` , `fchmod` and `fchmodat` system calls affect the permissions associated with a file. The `chown` , `fchown` , `fchownat` and `lchown` system calls affect owner and group attributes on a file. The `setxattr` , `lsetxattr` , `fsetxattr` (set extended file attributes) and `removexattr` , `lremovexattr` , `fremovexattr` (remove extended file attributes) control extended file attributes. In all cases, an audit record will only be written for non-system user ids (auid >= 1000) and will ignore Daemon events (auid = 4294967295). All audit records will be tagged with the identifier "perm_mod."

**Note:**

- Systems may have been customized to change the default `UID_MIN`. To confirm the `UID_MIN` for your system, run the following command:

- 

```
awk '/^\s*UID_MIN/{print $2}' /etc/login.defs
```

- 

**- IF -** your systems `UID_MIN` is not `1000`, replace `audit>=1000` with `audit>=<UID_MIN for your system>` in the Audit and Remediation procedures.

- Reloading the `auditd` config to set active settings may require a system reboot.

#### Rationale

Monitoring for changes in file attributes could alert a system administrator to activity that could indicate intruder activity or policy violation.

#### Audit

On a 32 bit system run the following commands: Run the following command and verify rules are in a `.rules` file:

```
# grep perm_mod /etc/audit/rules.d/*.rules
```

Verify output matches:

```
-a always,exit -F arch=b32 -S chmod -S fchmod -S fchmodat -F auid>=1000 -F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b32 -S chown -S fchown -S fchownat -S lchown -F auid>=1000 -F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b32 -S setxattr -S lsetxattr -S fsetxattr -S removexattr -S lremovexattr -S fremovexattr -F auid>=1000 -F auid!=4294967295 -k perm_mod
```

Run the following command and verify the rules are in the running `auditd` config:

```
# auditctl -l | grep perm_mod
```

Verify output matches:

```
-a always,exit -F arch=b32 -S chmod,fchmod,fchmodat -F auid>=1000 -F auid!=-1 -F key=perm_mod
-a always,exit -F arch=b32 -S lchown,fchown,chown,fchownat -F auid>=1000 -F auid!=-1 -F key=perm_mod
-a always,exit -F arch=b32 -S setxattr,lsetxattr,fsetxattr,removexattr,lremovexattr,fremovexattr -F auid>=1000 -F auid!=-1 -F key=perm_mod
```

On a 64 bit system run the following commands: Run the following command and verify rules are in a `.rules` file:

```
# grep perm_mod /etc/audit/rules.d/*.rules
```

Verify output matches:

```
/etc/audit/rules.d/perm_mod.rules:-a always,exit -F arch=b64 -S chmod -S fchmod -S fchmodat -F auid>=1000 -F auid!=4294967295 -k perm_mod /etc/audit/rules.d/perm_mod.rules:-a always,exit -F arch=b32 -S chmod -S fchmod -S fchmodat -F auid>=1000 -F auid!=4294967295 -k perm_mod /etc/audit/rules.d/perm_mod.rules:-a always,exit -F arch=b64 -S chown -S fchown -S fchownat -S lchown -F auid>=1000 -F auid!=4294967295 -k perm_mod /etc/audit/rules.d/perm_mod.rules:-a always,exit -F arch=b32 -S chown -S fchown -S fchownat -S lchown -F auid>=1000 -F auid!=4294967295 -k perm_mod /etc/audit/rules.d/perm_mod.rules:-a always,exit -F arch=b64 -S setxattr -S lsetxattr -S fsetxattr -S removexattr -S lremovexattr -S fremovexattr -F auid>=1000 -F auid!=4294967295 -k perm_mod /etc/audit/rules.d/perm_mod.rules:-a always,exit -F arch=b32 -S setxattr -S lsetxattr -S fsetxattr -S removexattr -S lremovexattr -S fremovexattr -F auid>=1000 -F auid!=4294967295 -k perm_mod
```

Run the following command and verify the rules are in the running `auditd` config:

```
# auditctl -l | grep perm_mod
```

Verify output matches:

```
-a always,exit -F arch=b64 -S chmod,fchmod,fchmodat -F auid>=1000 -F auid!=-1 -F key=perm_mod
-a always,exit -F arch=b32 -S chmod,fchmod,fchmodat -F auid>=1000 -F auid!=-1 -F key=perm_mod
-a always,exit -F arch=b64 -S chown,fchown,lchown,fchownat -F auid>=1000 -F auid!=-1 -F key=perm_mod
-a always,exit -F arch=b32 -S lchown,fchown,chown,fchownat -F auid>=1000 -F auid!=-1 -F key=perm_mod
-a always,exit -F arch=b64 -S setxattr,lsetxattr,fsetxattr,removexattr,lremovexattr,fremovexattr -F auid>=1000 -F auid!=-1 -F key=perm_mod
-a always,exit -F arch=b32 -S setxattr,lsetxattr,fsetxattr,removexattr,lremovexattr,fremovexattr -F auid>=1000 -F auid!=-1 -F key=perm_mod
```

#### Remediation

For 32 bit systems Edit or create a file in the `/etc/audit/rules.d/` directory ending in `.rules` Example: `vi /etc/audit/rules.d/perm_mod.rules` and add the following lines:

```
-a always,exit -F arch=b32 -S chmod -S fchmod -S fchmodat -F auid>=1000 -F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b32 -S chown -S fchown -S fchownat -S lchown -F auid>=1000 -F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b32 -S setxattr -S lsetxattr -S fsetxattr -S removexattr -S lremovexattr -S fremovexattr -F auid>=1000 -F auid!=4294967295 -k perm_mod
```

For 64 bit systems Edit or create a file in the `/etc/audit/rules.d/` directory ending in `.rules` Example: `vi /etc/audit/rules.d/perm_mod.rules` and add the following lines:

```
-a always,exit -F arch=b64 -S chmod -S fchmod -S fchmodat -F auid>=1000 -F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b32 -S chmod -S fchmod -S fchmodat -F auid>=1000 -F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b64 -S chown -S fchown -S fchownat -S lchown -F auid>=1000 -F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b32 -S chown -S fchown -S fchownat -S lchown -F auid>=1000 -F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b64 -S setxattr -S lsetxattr -S fsetxattr -S removexattr -S lremovexattr -S fremovexattr -F auid>=1000 -F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b32 -S setxattr -S lsetxattr -S fsetxattr -S removexattr -S lremovexattr -S fremovexattr -F auid>=1000 -F auid!=4294967295 -k perm_mod
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |

<a id="rec-4-1-10"></a>

### 4.1.10 Ensure unsuccessful unauthorized file access attempts are collected (Automated)

*PDF pages 284-286*

> **Derived for automation** (not CIS text): 10 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Monitor for unsuccessful attempts to access files. The parameters below are associated with system calls that control creation ( `creat` ), opening ( `open` , `openat` ) and truncation ( `truncate` , `ftruncate` ) of files. An audit log record will only be written if the user is a non-privileged user (auid > = 1000), is not a Daemon event (auid=4294967295) and if the system call returned EACCES (permission denied to the file) or EPERM (some other permanent error associated with the specific system call). All audit records will be tagged with the identifier "access."

**Note:**

- Systems may have been customized to change the default `UID_MIN`. To confirm the `UID_MIN` for your system, run the following command:

- 

```
# awk '/^\s*UID_MIN/{print $2}' /etc/login.defs
```

- 

**- IF -** your systems' `UID_MIN` is not `1000`, replace `audit>=1000` with `audit>=<UID_MIN for your system>` in the Audit and Remediation procedures.

- Reloading the auditd config to set active settings may require a system reboot.

#### Rationale

Failed attempts to open, create or truncate files could be an indication that an individual or process is trying to gain unauthorized access to the system.

#### Audit

On a 32 bit system run the following commands: Run the following command and verify rules are in a `.rules` file:

```
# grep access /etc/audit/rules.d/*.rules
```

Verify output matches:

```
-a always,exit -F arch=b32 -S creat -S open -S openat -S truncate -S ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=4294967295 -k access
-a always,exit -F arch=b32 -S creat -S open -S openat -S truncate -S ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=4294967295 -k access
```

Run the following command and verify the rules are in the running `auditd` config:

```
# auditctl -l | grep access
```

Verify output matches:

```
-a always,exit -F arch=b32 -S creat -S open -S openat -S truncate -S ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=-1 -k access
-a always,exit -F arch=b32 -S creat -S open -S openat -S truncate -S ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=-1 -k access
```

On a 64 bit system run the following commands: Run the following command and verify rules are in a `.rules` file:

```
# grep access /etc/audit/rules.d/*.rules
```

Verify output matches:

```
/etc/audit/rules.d/access.rules:-a always,exit -F arch=b64 -S creat -S open -S openat -S truncate -S ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=4294967295 -k access
/etc/audit/rules.d/access.rules:-a always,exit -F arch=b32 -S creat -S open -S openat -S truncate -S ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=4294967295 -k access
/etc/audit/rules.d/access.rules:-a always,exit -F arch=b64 -S creat -S open -S openat -S truncate -S ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=4294967295 -k access
/etc/audit/rules.d/access.rules:-a always,exit -F arch=b32 -S creat -S open -S openat -S truncate -S ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=4294967295 -k access
```

Run the following command and verify the rules are in the running `auditd` config:

```
# auditctl -l | grep access
```

Verify output matches:

```
-a always,exit -F arch=b64 -S open,truncate,ftruncate,creat,openat -F exit=-EACCES -F auid>=1000 -F auid!=-1 -F key=access
-a always,exit -F arch=b32 -S open,creat,truncate,ftruncate,openat -F exit=-EACCES -F auid>=1000 -F auid!=-1 -F key=access
-a always,exit -F arch=b64 -S open,truncate,ftruncate,creat,openat -F exit=-EPERM -F auid>=1000 -F auid!=-1 -F key=access
-a always,exit -F arch=b32 -S open,creat,truncate,ftruncate,openat -F exit=-EPERM -F auid>=1000 -F auid!=-1 -F key=access
```

#### Remediation

For 32 bit systems Edit or create a file in the `/etc/audit/rules.d/` directory ending in `.rules` Example: `vi /etc/audit/rules.d/access.rules` and add the following lines:

```
-a always,exit -F arch=b32 -S creat -S open -S openat -S truncate -S ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=4294967295 -k access
-a always,exit -F arch=b32 -S creat -S open -S openat -S truncate -S ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=4294967295 -k access
```

For 64 bit systems Edit or create a file in the `/etc/audit/rules.d/` directory ending in `.rules` Example: `vi /etc/audit/rules.d/access.rules` and add the following lines:

```
-a always,exit -F arch=b64 -S creat -S open -S openat -S truncate -S ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=4294967295 -k access
-a always,exit -F arch=b32 -S creat -S open -S openat -S truncate -S ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=4294967295 -k access
-a always,exit -F arch=b64 -S creat -S open -S openat -S truncate -S ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=4294967295 -k access
-a always,exit -F arch=b32 -S creat -S open -S openat -S truncate -S ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=4294967295 -k access
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 14.9 Enforce Detail Logging for Access or Changes to Sensitive Data<br>Enforce detailed audit logging for access to sensitive data or changes to sensitive data (utilizing tools such as File Integrity Monitoring or Security Information and Event Monitoring). |  |  | ● |

<a id="rec-4-1-11"></a>

### 4.1.11 Ensure use of privileged commands is collected (Automated)

*PDF pages 287-288*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Monitor privileged programs (those that have the setuid and/or setgid bit set on execution) to determine if unprivileged users are running these commands.

**Note:**

- Systems may have been customized to change the default `UID_MIN`. To confirm the `UID_MIN` for your system, run the following command:

```
  # awk '/^\s*UID_MIN/{print $2}' /etc/login.defs
```

- 

**- IF -** your systems' `UID_MIN` is not `1000`, replace `audit>=1000` with `audit>=<UID_MIN for your system>` in the Audit and Remediation procedures.

- Reloading the auditd config to set active settings may require a system reboot.

#### Rationale

Execution of privileged commands by non-privileged users could be an indication of someone trying to gain unauthorized access to the system.

#### Audit

Run the following command replacing `<partition>` with a list of partitions where programs can be executed from on your system:

```
# find <partition> -xdev \( -perm -4000 -o -perm -2000 \) -type f | awk '{print "-a always,exit -F path=" $1 " -F perm=x -F auid>='"$(awk '/^\s*UID_MIN/{print $2}' /etc/login.defs)"' -F auid!=4294967295 -k privileged" }'
```

Verify all resulting lines are a `.rules` file in `/etc/audit/rules.d/` and the output of `auditctl -l`. Note: The `.rules` file output will be `auid!=-1` not `auid!=4294967295`

#### Remediation

To remediate this issue, the system administrator will have to execute a find command to locate all the privileged programs and then add an audit line for each one of them. The audit parameters associated with this are as follows:

- `-F path=" $1 "` - will populate each file name found through the find command and processed by awk.

- `-F perm=x` - will write an audit record if the file is executed.

- `-F auid>=1000` - will write a record if the user executing the command is not a privileged user.

- `-F auid!= 4294967295` - will ignore Daemon events

All audit records should be tagged with the identifier "privileged". Run the following command replacing with a list of partitions where programs can be executed from on your system:

```
# find <partition> -xdev \( -perm -4000 -o -perm -2000 \) -type f | awk '{print "-a always,exit -F path=" $1 " -F perm=x -F auid>='"$(awk '/^\s*UID_MIN/{print $2}' /etc/login.defs)"' -F auid!=4294967295 -k privileged" }'
```

Edit or create a file in the `/etc/audit/rules.d/` directory ending in `.rules` and add all resulting lines to the file. Example:

```
# find / -xdev \( -perm -4000 -o -perm -2000 \) -type f | awk '{print "-a always,exit -F path=" $1 " -F perm=x -F auid>='"$(awk '/^\s*UID_MIN/{print $2}' /etc/login.defs)"' -F auid!=4294967295 -k privileged" }' >> /etc/audit/rules.d/privileged.rules
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

<a id="rec-4-1-12"></a>

### 4.1.12 Ensure successful file system mounts are collected (Automated)

*PDF pages 289-291*

> **Derived for automation** (not CIS text): 4 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Monitor the use of the `mount` system call. The `mount` (and `umount` ) system call controls the mounting and unmounting of file systems. The parameters below configure the system to create an audit record when the mount system call is used by a non-privileged user

**Note:**

- Systems may have been customized to change the default `UID_MIN`. To confirm the `UID_MIN` for your system, run the following command:

```
  # awk '/^\s*UID_MIN/{print $2}' /etc/login.defs
```

- 

**- IF -** your systems' `UID_MIN` is not `1000`, replace `audit>=1000` with `audit>=<UID_MIN for your system>` in the Audit and Remediation procedures.

- This tracks successful and unsuccessful mount commands.

- File system mounts do not have to come from external media and this action still does not verify write (e.g. CD ROMS).

- Reloading the `auditd` config to set active settings may require a system reboot.

#### Rationale

It is highly unusual for a non privileged user to `mount` file systems to the system. While tracking `mount` commands gives the system administrator evidence that external media may have been mounted (based on a review of the source of the mount and confirming it's an external media type), it does not conclusively indicate that data was exported to the media. System administrators who wish to determine if data were exported, would also have to track successful `open` , `creat` and `truncate` system calls requiring write access to a file under the mount point of the external media file system. This could give a fair indication that a write occurred. The only way to truly prove it, would be to track successful writes to the external media. Tracking write system calls could quickly fill up the audit log and is not recommended. Recommendations on configuration options to track data export to media is beyond the scope of this document.

#### Audit

On a 32 bit system run the following commands: Run the following command and verify rules are in a `.rules` file:

```
# grep mounts /etc/audit/rules.d/*.rules
```

Verify output matches:

```
-a always,exit -F arch=b32 -S mount -F auid>=1000 -F auid!=4294967295 -k mounts
```

Run the following command and verify the rules are in the running `auditd` config:

```
# auditctl -l | grep mounts
```

Verify output matches:

```
-a always,exit -F arch=b32 -S mount -F auid>=1000 -F auid!=-1 -k mounts
```

On a 64 bit system run the following commands: Run the following command and verify rules are in a `.rules` file:

```
# grep mounts /etc/audit/rules.d/*.rules
```

Verify output matches:

```
/etc/audit/rules.d/mounts.rules:-a always,exit -F arch=b64 -S mount -F auid>=1000 -F auid!=4294967295 -k mounts
/etc/audit/rules.d/mounts.rules:-a always,exit -F arch=b32 -S mount -F auid>=1000 -F auid!=4294967295 -k mounts
```

Run the following command and verify the rules are in the running `auditd` config:

```
# auditctl -l | grep mounts
```

Verify output matches:

```
-a always,exit -F arch=b64 -S mount -F auid>=1000 -F auid!=-1 -F key=mounts -a always,exit -F arch=b32 -S mount -F auid>=1000 -F auid!=-1 -F key=mounts
```

#### Remediation

For 32 bit systems Edit or create a file in the `/etc/audit/rules.d/` directory ending in `.rules` Example: `vi /etc/audit/rules.d/mounts.rules` and add the following lines:

```
-a always,exit -F arch=b32 -S mount -F auid>=1000 -F auid!=4294967295 -k mounts
```

For 64 bit systems Edit or create a file in the `/etc/audit/rules.d/` directory ending in `.rules` Example: `vi /etc/audit/rules.d/mounts.rules` and add the following lines:

```
-a always,exit -F arch=b64 -S mount -F auid>=1000 -F auid!=4294967295 -k mounts
-a always,exit -F arch=b32 -S mount -F auid>=1000 -F auid!=4294967295 -k mounts
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

<a id="rec-4-1-13"></a>

### 4.1.13 Ensure file deletion events by users are collected (Automated)

*PDF pages 292-294*

> **Derived for automation** (not CIS text): 4 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Monitor the use of system calls associated with the deletion or renaming of files and file attributes. This configuration statement sets up monitoring for following system calls and tags them with the identifier "delete":

- `unlink` - remove a file

- `unlinkat` - remove a file attribute

- `rename` - rename a file

- `renameat` - rename a file attribute

**Note:**

- Systems may have been customized to change the default `UID_MIN`. To confirm the `UID_MIN` for your system, run the following command:

```
  # awk '/^\s*UID_MIN/{print $2}' /etc/login.defs
```

- 

**- IF -** your systems' `UID_MIN` is not `1000`, replace `audit>=1000` with `audit>=<UID_MIN for your system>` in the Audit and Remediation procedures.

- At a minimum, configure the audit system to collect file deletion events for all users and root.

- Reloading the `auditd` config to set active settings may require a system reboot.

#### Rationale

Monitoring these calls from non-privileged users could provide a system administrator with evidence that inappropriate removal of files and file attributes associated with protected files is occurring. While this audit option will look at all events, system administrators will want to look for specific privileged files that are being deleted or altered.

#### Audit

On a 32 bit system run the following commands: Run the following command and verify rules are in a `.rules` file:

```
# grep delete /etc/audit/rules.d/*.rules
```

Verify output matches:

```
-a always,exit -F arch=b32 -S unlink -S unlinkat -S rename -S renameat -F auid>=1000 -F auid!=4294967295 -k delete
```

Run the following command and verify the rules are in the running `auditd` config:

```
# auditctl -l | grep delete
```

Verify output matches:

```
-a always,exit -F arch=b32 -S unlink -S unlinkat -S rename -S renameat -F auid>=1000 -F auid!=4294967295 -k delete
```

On a 64 bit system run the following commands: Run the following command and verify rules are in a `.rules` file:

```
# grep delete /etc/audit/rules.d/*.rules
```

Verify output matches:

```
/etc/audit/rules.d/deletion.rules:-a always,exit -F arch=b64 -S unlink -S unlinkat -S rename -S renameat -F auid>=1000 -F auid!=4294967295 -k delete /etc/audit/rules.d/deletion.rules:-a always,exit -F arch=b32 -S unlink -S unlinkat -S rename -S renameat -F auid>=1000 -F auid!=4294967295 -k delete
```

Run the following command and verify the rules are in the running `auditd` config:

```
# auditctl -l | grep delete
```

Verify output matches:

```
-a always,exit -F arch=b64 -S rename,unlink,unlinkat,renameat -F auid>=1000 -F auid!=-1 -F key=delete
-a always,exit -F arch=b32 -S unlink,rename,unlinkat,renameat -F auid>=1000 -F auid!=-1 -F key=delete
```

#### Remediation

For 32 bit systems Edit or create a file in the `/etc/audit/rules.d/` directory ending in `.rules` Example: `vi /etc/audit/rules.d/deletion.rules` and add the following lines:

```
-a always,exit -F arch=b32 -S unlink -S unlinkat -S rename -S renameat -F auid>=1000 -F auid!=4294967295 -k delete
```

For 64 bit systems Edit or create a file in the `/etc/audit/rules.d/` directory ending in `.rules` Example: `vi /etc/audit/rules.d/deletion.rules` and add the following lines:

```
-a always,exit -F arch=b64 -S unlink -S unlinkat -S rename -S renameat -F auid>=1000 -F auid!=4294967295 -k delete
-a always,exit -F arch=b32 -S unlink -S unlinkat -S rename -S renameat -F auid>=1000 -F auid!=4294967295 -k delete
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 13 Data Protection<br>Data Protection |  |  |  |

<a id="rec-4-1-14"></a>

### 4.1.14 Ensure changes to system administration scope (sudoers) is collected (Automated)

*PDF pages 295-296*

> **Derived for automation** (not CIS text): 3 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Monitor scope changes for system administrators. If the system has been properly configured to force system administrators to log in as themselves first and then use the `sudo` command to execute privileged commands, it is possible to monitor changes in scope. The file `/etc/sudoers` or a file in the `/etc/sudoers.d` directory will be written to when the file or its attributes have changed.

**Note:** Reloading the `auditd` config to set active settings may require a system reboot.

#### Rationale

Changes in the `/etc/sudoers` file, or a file in the `/etc/sudoers.d/` directory can indicate that an unauthorized change has been made to scope of system administrator activity.

#### Audit

Run the following commands: Run the following command and verify rules are in a `.rules` file:

```
# grep scope /etc/audit/rules.d/*.rules
```

Verify output matches:

```
/etc/audit/rules.d/scope.rules:-w /etc/sudoers -p wa -k scope /etc/audit/rules.d/scope.rules:-w /etc/sudoers.d/ -p wa -k scope
```

Run the following command and verify the rules are in the running `auditd` config:

```
# auditctl -l | grep scope
```

Verify output matches:

```
-w /etc/sudoers -p wa -k scope
-w /etc/sudoers.d -p wa -k scope
```

#### Remediation

Edit or create a file in the `/etc/audit/rules.d/` directory ending in `.rules` Example: `vi /etc/audit/rules.d/scope.rules` and add the following lines:

```
-w /etc/sudoers -p wa -k scope
-w /etc/sudoers.d/ -p wa -k scope
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 4.8 Log and Alert on Changes to Administrative Group Membership<br>Configure systems to issue a log entry and alert when an account is added to or removed from any group assigned administrative privileges. |  | ● | ● |

<a id="rec-4-1-15"></a>

### 4.1.15 Ensure system administrator actions (sudolog) are collected (Automated)

*PDF pages 297-298*

> **Derived for automation** (not CIS text): 1 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Monitor the `sudo` log file. The sudo log file is configured in `/etc/sudoers` or a file in `/etc/sudoers.d`.

If the system has been properly configured to disable the use of the `su` command and force all administrators to have to log in first and then use `sudo` to execute privileged commands, then all administrator commands will be logged to to the sudo log file. Any time a command is executed, an audit event will be triggered as the sudo log file will be opened for write and the executed administration command will be written to the log.

**Note:**

- The system must be configured with `su` disabled (See Recommendation 5.6 Ensure access to the su command is restricted) to force all command execution through `sudo`. This will not be effective on the console, as administrators can log in as root.

- Reloading the auditd config to set active settings may require a system reboot.

#### Rationale

Changes in `/var/log/sudo.log` indicate that an administrator has executed a command or the log file itself has been tampered with. Administrators will want to correlate the events written to the audit trail with the records written to `/var/log/sudo.log` to verify if unauthorized commands have been executed.

#### Audit

Run the following commands:

```
# grep -E "^\s*-w\s+$(grep -r logfile /etc/sudoers* | sed -e 's/.*logfile=//;s/,? .*//')\s+-p\s+wa\s+-k\s+actions" /etc/audit/rules.d/*.rules

# auditctl -l | grep actions
```

Verify output of both matches the output of the following command, and the the output includes a file path

```
echo "-w $(grep -r logfile /etc/sudoers* | sed -e 's/.*logfile=//;s/,? .*//') -p wa -k actions"
```

Example Output

```
-w /var/log/sudo.log -p wa -k actions
```

#### Remediation

Edit or create a file in the `/etc/audit/rules.d/` directory ending in `.rules` and add the following line:

```
-w <Path to sudo logfile> -p wa -k actions
```

Example: `vi /etc/audit/rules.d/actions.rules` and add the following line:

```
-w /var/log/sudo.log -p wa -k actions
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 4.9 Log and Alert on Unsuccessful Administrative Account Login<br>Configure systems to issue a log entry and alert on unsuccessful logins to an administrative account. |  | ● | ● |

<a id="rec-4-1-16"></a>

### 4.1.16 Ensure kernel module loading and unloading is collected (Automated)

*PDF pages 299-301*

> **Derived for automation** (not CIS text): 7 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Monitor the loading and unloading of kernel modules. The programs `insmod` (install a kernel module), `rmmod` (remove a kernel module), and `modprobe` (a more sophisticated program to load and unload modules, as well as some other features) control loading and unloading of modules. The `init_module` (load a module) and `delete_module` (delete a module) system calls control loading and unloading of modules. Any execution of the loading and unloading module programs and system calls will trigger an audit record with an identifier of "modules".

**Note:** Reloading the auditd config to set active settings requires the `auditd` service to be restarted, and may require a system reboot.

#### Rationale

Monitoring the use of `insmod` , `rmmod` and `modprobe` could provide system administrators with evidence that an unauthorized user loaded or unloaded a kernel module, possibly compromising the security of the system. Monitoring of the `init_module` and `delete_module` system calls would reflect an unauthorized user attempting to use a different program to load and unload modules.

#### Audit

On a 32 bit system run the following commands: Run the following command and verify rules are in a `.rules` file:

```
# grep modules /etc/audit/rules.d/*.rules
```

Verify output matches:

```
-w /sbin/insmod -p x -k modules
-w /sbin/rmmod -p x -k modules
-w /sbin/modprobe -p x -k modules
-a always,exit -F arch=b32 -S init_module -S delete_module -k modules
```

Run the following command and verify the rules are in the running `auditd` config:

```
# auditctl -l | grep modules
```

Verify output matches:

```
-w /sbin/insmod -p x -k modules
-w /sbin/rmmod -p x -k modules
-w /sbin/modprobe -p x -k modules
-a always,exit -F arch=b32 -S init_module,delete_module -F key=modules
```

On a 64 bit system run the following commands: Run the following command and verify rules are in a `.rules` file:

```
# grep modules /etc/audit/rules.d/*.rules
```

Verify output matches:

```
/etc/audit/rules.d/modules.rules:-w /sbin/insmod -p x -k modules /etc/audit/rules.d/modules.rules:-w /sbin/rmmod -p x -k modules /etc/audit/rules.d/modules.rules:-w /sbin/modprobe -p x -k modules /etc/audit/rules.d/modules.rules:-a always,exit -F arch=b64 -S init_module -S delete_module -k modules
```

Run the following command and verify the rules are in the running `auditd` config:

```
# auditctl -l | grep modules
```

Verify output matches:

```
-w /sbin/insmod -p x -k modules
-w /sbin/rmmod -p x -k modules
-w /sbin/modprobe -p x -k modules
-a always,exit -F arch=b64 -S init_module,delete_module -F key=modules
```

#### Remediation

For 32 bit systems Edit or create a file in the `/etc/audit/rules.d/` directory ending in `.rules` Example: `vi /etc/audit/rules.d/modules.rules` and add the following lines:

```
-w /sbin/insmod -p x -k modules
-w /sbin/rmmod -p x -k modules
-w /sbin/modprobe -p x -k modules
-a always,exit -F arch=b32 -S init_module -S delete_module -k modules
```

For 64 bit systems Edit or create a file in the `/etc/audit/rules.d/` directory ending in `.rules` Example: `vi /etc/audit/rules.d/modules.rules` and add the following lines:

```
-w /sbin/insmod -p x -k modules
-w /sbin/rmmod -p x -k modules
-w /sbin/modprobe -p x -k modules
-a always,exit -F arch=b64 -S init_module -S delete_module -k modules
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-4-1-17"></a>

### 4.1.17 Ensure the audit configuration is immutable (Automated)

*PDF pages 302-303*

> **Derived for automation** (not CIS text): 1 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Set system audit so that audit rules cannot be modified with `auditctl` . Setting the flag `-e 2` forces audit to be put in immutable mode. Audit changes can only be made on system reboot.

**Note:** This setting will require the system to be rebooted to update the active `auditd` configuration settings.

#### Rationale

In immutable mode, unauthorized users cannot execute changes to the audit system to potentially hide malicious activity and then put the audit rules back. Users would most likely notice a system reboot and that could alert administrators of an attempt to make unauthorized audit changes.

#### Audit

Run the following command and verify output matches:

```
# grep "^\s*[^#]" /etc/audit/rules.d/*.rules | tail -1

-e 2
```

#### Remediation

Edit or create the file `/etc/audit/rules.d/99-finalize.rules` and add the following line at the end of the file:

```
-e 2
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

## 4.2 Configure Logging

Logging services should be configured to prevent information leaks and to aggregate logs on a remote server so that they can be reviewed in the event of a system compromise and ease log analysis.

## 4.2.1 Configure rsyslog

The `rsyslog` software is recommended as a replacement for the `syslogd` daemon and provides improvements over `syslogd`, such as connection-oriented (i.e. TCP) transmission of logs, the option to log to database formats, and the encryption of log data en route to a central logging server.

**Note: - IF -** another logging software, like `syslog-ng`, is in use on the system, this section can be skipped. Ensure the logging software is secured in accordance with local site policy and the logging software's recommended security settings.

<a id="rec-4-2-1-1"></a>

### 4.2.1.1 Ensure rsyslog is installed (Automated)

*PDF pages 306-307*

> **Derived for automation** (not CIS text): packages query: rsyslog; packages install: rsyslog

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `rsyslog` software is a recommended replacement to the original `syslogd` daemon.

`rsyslog` provides improvements over `syslogd`, including:

- connection-oriented (i.e. TCP) transmission of logs

- The option to log to database formats

- Encryption of log data en route to a central logging server

#### Rationale

The security enhancements of `rsyslog` such as connection-oriented (i.e. TCP) transmission of logs, the option to log to database formats, and the encryption of log data en route to a central logging server) justify installing and configuring the package.

#### Audit

Run the following command to Verify `rsyslog` is installed:

```
# rpm -q rsyslog

rsyslog-<version>
```

#### Remediation

Run the following command to install rsyslog:

```
# zypper install rsyslog
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-4-2-1-2"></a>

### 4.2.1.2 Ensure rsyslog Service is enabled and running (Automated)

*PDF pages 308-309*

> **Derived for automation** (not CIS text): systemctl is-enabled: rsyslog; systemctl status: rsyslog; systemctl enable --now: rsyslog

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`rsyslog` needs to be enabled and running to perform logging

#### Rationale

If the `rsyslog` service is not activated the system may default to the `syslogd` service or lack logging instead.

#### Audit

Run one of the following commands to verify `rsyslog` is enabled:

```
# systemctl is-enabled rsyslog

enabled
```

Run the following command to verify that `rsyslog` is running:

```
# systemctl status rsyslog | grep 'active (running) '

 Active: active (running) since <Day date time>
```

#### Remediation

Run the following command to enable and start `rsyslog`:

```
# systemctl --now enable rsyslog
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-4-2-1-3"></a>

### 4.2.1.3 Ensure rsyslog default file permissions configured (Automated)

*PDF pages 310-311*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`rsyslog` will create logfiles that do not already exist on the system. This setting controls what permissions will be applied to these newly created files.

The `$FileCreateMode` parameter specifies the file creation mode with which rsyslogd creates new files. If not specified, the value 0644 is used.

**Note:**

- The value given must always be a 4-digit octal number, with the initial digit being zero.

- This setting can be overridden by a less restrictive setting in any file ending in `.conf` in the `/etc/rsyslog.d/` directory.

#### Rationale

It is important to ensure that log files have the correct permissions to ensure that sensitive data is archived and protected.

#### Audit

Run the following command and verify that `$FileCreateMode` is `0640` or more restrictive:

```
# grep ^\$FileCreateMode /etc/rsyslog.conf /etc/rsyslog.d/*.conf

$FileCreateMode 0640
```

Verify that no results return with a less restrictive file mode

#### Remediation

Edit the `/etc/rsyslog.conf` and `/etc/rsyslog.d/*.conf` files and set `$FileCreateMode` to `0640` or more restrictive:

```
$FileCreateMode 0640
```

#### References

1. See the rsyslog.conf(5) man page for more information.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-4-2-1-4"></a>

### 4.2.1.4 Ensure logging is configured (Manual)

*PDF pages 312-313*

> **Derived for automation** (not CIS text): systemctl restart: rsyslog

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/rsyslog.conf` and `/etc/rsyslog.d/*.conf` files specifies rules for logging and which files are to be used to log certain classes of messages.

#### Rationale

A great deal of important security-related information is sent via `rsyslog` (e.g., successful and failed su attempts, failed login attempts, root login attempts, etc.).

#### Audit

Review the contents of the `/etc/rsyslog.conf` and `/etc/rsyslog.d/*.conf` files to ensure appropriate logging is set. In addition, run the following command and verify that the log files are logging information:

```
# ls -l /var/log/
```

#### Remediation

Edit the following lines in the `/etc/rsyslog.conf` and `/etc/rsyslog.d/*.conf` files as appropriate for your environment:

```
*.emerg                                  :omusrmsg:*
auth,authpriv.*                          /var/log/secure
mail.*                                  -/var/log/mail
mail.info                               -/var/log/mail.info
mail.warning                            -/var/log/mail.warn
mail.err                                 /var/log/mail.err
news.crit                               -/var/log/news/news.crit
news.err                                -/var/log/news/news.err
news.notice                             -/var/log/news/news.notice *.=warning;*.=err                       -/var/log/warn
*.crit                                   /var/log/warn *.*;mail.none;news.none                 -/var/log/messages
local0,local1.*                         -/var/log/localmessages local2,local3.*                         -/var/log/localmessages local4,local5.*                         -/var/log/localmessages local6,local7.*                         -/var/log/localmessages
```

Run the following command to reload the `rsyslogd` configuration:

```
# systemctl restart rsyslog
```

#### References

1. See the rsyslog.conf(5) man page for more information.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-4-2-1-5"></a>

### 4.2.1.5 Ensure rsyslog is configured to send logs to a remote log host (Automated)

*PDF pages 314-315*

> **Derived for automation** (not CIS text): systemctl restart: rsyslog

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `rsyslog` utility supports the ability to send logs it gathers to a remote log host running `syslogd(8)` or to receive messages from remote hosts, reducing administrative overhead.

**Note:** The double "at" sign (`@@`) directs `rsyslog` to use TCP to send log messages to the server, which is a more reliable transport mechanism than the default UDP protocol.

#### Rationale

Storing log data on a remote host protects log integrity from local attacks. If an attacker gains root access on the local system, they could tamper with or remove log data that is stored on the local system

#### Audit

Review the `/etc/rsyslog.conf` and `/etc/rsyslog.d/*.conf` files and verify that logs are sent to a central host (where `loghost.example.com` is the name of your central log host):

```
# grep "^*.*[^I][^I]*@" /etc/rsyslog.conf /etc/rsyslog.d/*.conf

*.* @@loghost.example.com
```

#### Remediation

Edit the `/etc/rsyslog.conf` and `/etc/rsyslog.d/*.conf` files and add the following line (where `loghost.example.com` is the name of your central log host).

```
*.* @@loghost.example.com
```

Run the following command to reload the `rsyslogd` configuration:

```
# systemctl restart rsyslog
```

#### References

1. See the rsyslog.conf(5) man page for more information.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.9 Centralize Audit Logs<br>Centralize, to the extent possible, audit log collection and retention across enterprise assets. |  | ● | ● |
| v7 | 6.6 Deploy SIEM or Log Analytic tool<br>Deploy Security Information and Event Management (SIEM) or log analytic tool for log correlation and analysis. |  | ● | ● |
| v7 | 6.8 Regularly Tune SIEM<br>On a regular basis, tune your SIEM system to better identify actionable events and decrease event noise. |  |  | ● |

<a id="rec-4-2-1-6"></a>

### 4.2.1.6 Ensure remote rsyslog messages are only accepted on designated log hosts. (Manual)

*PDF pages 316-317*

> **Derived for automation** (not CIS text): systemctl restart: rsyslog

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

By default, `rsyslog` does not listen for log messages coming in from remote systems. The `ModLoad` tells `rsyslog` to load the `imtcp.so` module so it can listen over a network via TCP. The `InputTCPServerRun` option instructs `rsyslogd` to listen on the specified TCP port.

**Note:** The `$ModLoad imtcp` line can have the `.so` extension added to the end of the module, or use the full path to the module.

#### Rationale

The guidance in the section ensures that remote log hosts are configured to only accept `rsyslog` data from hosts within the specified domain and that those systems that are not designed to be log hosts do not accept any remote `rsyslog` messages. This provides protection from spoofed log data and ensures that system administrators are reviewing reasonably complete syslog data in a central location.

#### Audit

Run the following commands and verify the resulting lines are uncommitted on designated log hosts and commented or removed on all others:

```
# grep '$ModLoad imtcp' /etc/rsyslog.conf /etc/rsyslog.d/*.conf

$ModLoad imtcp
# grep '$InputTCPServerRun' /etc/rsyslog.conf /etc/rsyslog.d/*.conf

$InputTCPServerRun 514
```

#### Remediation

For hosts that are designated as log hosts, edit the `/etc/rsyslog.conf` file and un-comment or add the following lines:

```
$ModLoad imtcp

$InputTCPServerRun 514
```

For hosts that are not designated as log hosts, edit the `/etc/rsyslog.conf` file and comment or remove the following lines:

```
# $ModLoad imtcp

# $InputTCPServerRun 514
```

Run the following command to reload the `rsyslogd` configuration:

```
# systemctl restart rsyslog
```

#### References

1. See the rsyslog(8) man page for more information.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

## 4.2.2 Configure journald

systemd-journald is a system service that collects and stores logging data. It creates and maintains structured, indexed journals based on logging information that is received from a variety of sources: Kernel log messages, via kmsg

Any changes made to the systemd-journald configuration will require a re-start of systemd-journald

<a id="rec-4-2-2-1"></a>

### 4.2.2.1 Ensure journald is configured to send logs to rsyslog (Automated)

*PDF pages 319-320*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Data from `journald` may be stored in volatile memory or persisted locally on the server. Utilities exist to accept remote export of `journald` logs, however, use of the rsyslog service provides a consistent means of log collection and export.

**Note:**

- This recommendation assumes that recommendation 4.2.1.5, "Ensure rsyslog is configured to send logs to a remote log host" has been implemented.

- The main configuration file `/etc/systemd/journald.conf` is read before any of the custom *.conf files. If there are custom configs present, they override the main configuration parameters.

- As noted in the `journald` man pages: `journald` logs may be exported to `rsyslog` either through the process mentioned here, or through a facility like `systemd-journald.service`. There are trade-offs involved in each implementation, where `ForwardToSyslog` will immediately capture all events (and forward to an external log server, if properly configured), but may not capture all boot-up activities. Mechanisms such as `systemd-``journald.service`, on the other hand, will record bootup events, but may delay sending the information to `rsyslog`, leading to the potential for log manipulation prior to export. Be aware of the limitations of all tools employed to secure a system.

#### Rationale

Storing log data on a remote host protects log integrity from local attacks. If an attacker gains root access on the local system, they could tamper with or remove log data that is stored on the local system.

#### Audit

Review `/etc/systemd/journald.conf` and verify that logs are forwarded to syslog

```
# grep -E ^\s*ForwardToSyslog /etc/systemd/journald.conf

ForwardToSyslog=yes
```

The default value for ForwardToSyslog is yes therefore verify that this setting is not uncommented and configured to a value of no or false.

#### Remediation

Edit the `/etc/systemd/journald.conf` file and add the following line:

```
ForwardToSyslog=yes
```

#### Default Value

ForwardToSyslog=yes

#### References

1. https://github.com/konstruktoid/hardening/blob/master/systemd.adoc#etcsystemdjournaldconf

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.9 Centralize Audit Logs<br>Centralize, to the extent possible, audit log collection and retention across enterprise assets. |  | ● | ● |
| v7 | 6.5 Central Log Management<br>Ensure that appropriate logs are being aggregated to a central log management system for analysis and review. |  | ● | ● |

<a id="rec-4-2-2-2"></a>

### 4.2.2.2 Ensure journald is configured to compress large log files (Automated)

*PDF pages 321-322*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `journald` system includes the capability of compressing overly large files to avoid filling up the system with logs or making the log's size unmanageable.

**Note:** The main configuration file `/etc/systemd/journald.conf` is read before any of the custom `*.conf` files. If there are custom configs present, they override the main configuration parameters.

#### Rationale

Uncompressed large files may unexpectedly fill a filesystem leading to resource unavailability. Compressing logs prior to write can prevent sudden, unexpected filesystem impacts.

#### Audit

Review `/etc/systemd/journald.conf` and verify that large files will be compressed:

```
# grep -E ^\s*Compress /etc/systemd/journald.conf

Compress=yes
```

The default value for Compress is yes therefore verify that this setting is not uncommented and configured to a value of no or false.

#### Remediation

Edit the `/etc/systemd/journald.conf` file and add the following line:

```
Compress=yes
```

#### Default Value

Compress=yes

#### References

1. https://github.com/konstruktoid/hardening/blob/master/systemd.adoc#etcsystemdjournaldconf

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. | ● | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

<a id="rec-4-2-2-3"></a>

### 4.2.2.3 Ensure journald is configured to write logfiles to persistent disk (Automated)

*PDF pages 323-324*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Data from `journald` may be stored in volatile memory or persisted locally on the server. Logs in memory will be lost upon a system reboot. By persisting logs to local disk on the server they are protected from loss.

**Note:** The main configuration file `/etc/systemd/journald.conf` is read before any of the custom `*.conf` files. If there are custom configs present, they override the main configuration parameters.

#### Rationale

Writing log data to disk will provide the ability to forensically reconstruct events which may have impacted the operations or security of a system even after a system crash or reboot.

#### Audit

Review `/etc/systemd/journald.conf` and verify that logs are persisted to disk:

```
# grep -E ^\s*Storage /etc/systemd/journald.conf

Storage=persistent
```

#### Remediation

Edit the `/etc/systemd/journald.conf` file and add the following line:

```
Storage=persistent
```

#### References

1. https://github.com/konstruktoid/hardening/blob/master/systemd.adoc#etcsystemdjournaldconf

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-4-2-3"></a>

### 4.2.3 Ensure permissions on all logfiles are configured (Automated)

*PDF pages 325-326*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Log files stored in /var/log/ contain logged information from many services on the system, or on log hosts others as well.

#### Rationale

It is important to ensure that log files have the correct permissions to ensure that sensitive data is archived and protected. Other/world should not have the ability to view this information. Group should not have the ability to modify this information.

#### Audit

Run the following command and verify that other has no permissions on any files and group does not have write or execute permissions on any files:

```
#  find /var/log -type f -perm /g+wx,o+rwx  -exec ls -l {} \;
```

Nothing should be returned.

#### Remediation

Run the following commands to set permissions on all existing log files:

```
find /var/log -type f -exec chmod g-wx,o-rwx "{}" + -o -type d -exec chmod g-wx,o-rwx "{}" +
```

**Note:** The configuration for your logging software or services may need to also be modified for any logs that had incorrect permissions, otherwise, the permissions may be reverted to the incorrect permissions

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-4-2-4"></a>

### 4.2.4 Ensure logrotate is configured (Manual)

*PDF pages 327-327*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The system includes the capability of rotating log files regularly to avoid filling up the system with logs or making the log's size unmanageable. The file `/etc/logrotate.d/syslog` is the configuration file used to rotate log files created by `syslog` or `rsyslog`.

**Note:** If no `maxage` setting is set for `logrotate` a situation can occur where `logrotate` is interrupted and fails to delete rotated logfiles. It is recommended to set this to a value greater than the longest any log file should exist on your system to ensure that any such logfile is removed but standard rotation settings are not overridden.

#### Rationale

By keeping the log files smaller and more manageable, a system administrator can easily archive these files to another system and spend less time looking through inordinately large log files.

#### Audit

Review `/etc/logrotate.conf` and `/etc/logrotate.d/*` and verify logs are rotated according to site policy.

#### Remediation

Edit `/etc/logrotate.conf` and `/etc/logrotate.d/*` to ensure logs are rotated according to site policy.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. | ● | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |
