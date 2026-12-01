# CIS Amazon Linux 2 STIG Benchmark v2.0.0

[Back to index](../README.md)

## 4 Logging and Auditing

The items in this section describe how to configure logging, log monitoring, and auditing, using tools included in most distributions.

It is recommended that `rsyslog` be used for logging (with `logwatch` providing summarization) and `auditd` be used for auditing (with `aureport` providing summarization) to automatically monitor logs for intrusion attempts and other suspicious system behavior.

In addition to the local log files created by the steps in this section, it is also recommended that sites collect copies of their system logs on a secure, centralized log server via an encrypted connection. Not only does centralized logging help sites correlate events that may be occurring on multiple systems, but having a second copy of the system log information may be critical after a system compromise where the attacker has modified the local log files on the affected system(s). If a log correlation system is deployed, configure it to process the logs described in this section.

Because it is often necessary to correlate log information from many different systems (particularly after a security incident) it is recommended that the time be synchronized among systems and devices connected to the local network. The standard Internet protocol for time synchronization is the Network Time Protocol (NTP), which is supported by most network-ready devices. See the `ntpd(8)` manual page for more information on configuring NTP.

It is important that all logs described in this section be monitored on a regular basis and correlated to determine trends. A seemingly innocuous entry in one log could be more significant when compared to an entry in another log.

Note on log file permissions: There really isn't a "one size fits all" solution to the permissions on log files. Many sites utilize group permissions so that administrators who are in a defined security group, such as "wheel" do not have to elevate privileges to root in order to read log files. Also, if a third party log aggregation tool is used, it may need to have group permissions to read the log files, which is preferable to having it run setuid to root. Therefore, there are two remediation and audit steps for log file permissions. One is for systems that do not have a secured group method implemented that only permits root to read the log files (`root:root` `600`). The other is for sites that do have such a setup and are designated as `root:securegrp` `640` where `securegrp` is the defined security group (in some cases `wheel`).

## 4.1 Configure System Accounting (auditd)

System auditing, through `auditd`, allows system administrators to monitor their systems such that they can detect unauthorized access or modification of data. By default, auditd will audit system logins, account modifications, and authentication events. Events will be logged to `/var/log/audit/audit.log`. The recording of these events will use a modest amount of disk space on a system. If significantly more events are captured, additional on system or off system storage may need to be allocated.

**Note:**

 The recommendations in this section implement an audit policy that produces large quantities of logged data. In some environments it can be challenging to store or process these logs and as such they are marked as Level 2 for both Servers and Workstations.  For 64 bit systems that have arch as a rule parameter, you will need two rules: one for 64 bit and one for 32 bit systems. For 32 bit systems, only one rule is needed.  Several recommendations in this section filter based off of `auid>=500` for unprivileged non-system users. Some systems may have a non-default UID_MIN setting, consult the `UID_MIN` setting in `/etc/login.defs` to determine the UID_MIN setting for your system.  Once all audit rules have been added to a file or files in the `/etc/audit/rules.d/` directory, **the auditd service must be re-started, or the system rebooted, for the** **new rules to be included**.  The audit and remediation in this section look for a 'key' value. **The 'key' value may** **be different for the audit settings on your system**.

## 4.1.1 Ensure auditing is enabled

The capturing of system events provides system administrators with information to allow them to determine if unauthorized access to their system is occurring.

<a id="rec-4-1-1-1"></a>

### 4.1.1.1 Ensure auditd is installed (Automated)

*PDF pages 474-475*

> **Derived for automation** (not CIS text): packages query: audit audit-libs; packages install: audit audit-libs

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

#### Description

auditd is the userspace component to the Linux Auditing System. It's responsible for writing audit records to the disk

#### Rationale

The capturing of system events provides system administrators with information to allow them to determine if unauthorized access to their system is occurring.

#### Audit

Run the following command and verify auditd is installed:

```
# rpm -q audit audit-libs

audit-<version>
audit-libs-<version>
```

#### Remediation

Run the following command to install auditd

```
# yum install audit audit-libs
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-4-1-1-2"></a>

### 4.1.1.2 Ensure auditd service is enabled and running (Automated)

*PDF pages 476-477*

> **Derived for automation** (not CIS text): systemctl is-enabled: auditd; systemctl is-active: auditd.service; systemctl enable --now: auditd; STIG RHEL-07-030000

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

  STIG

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

Run the following command to verify that `auditd` is active:

```
# systemctl is-active auditd.service

active
```

#### Remediation

Run the following command to enable and start `auditd` :

```
# systemctl --now enable auditd
```

#### References

1. CCI: CCI-000126: The organization determines that the organization-defined subset of the auditable events defined in AU-2 are to be audited within the information system.

2. NIST SP 800-53 :: AU-2 d

3. NIST SP 800-53A :: AU-2.1 (v)

4. NIST SP 800-53 Revision 4 :: AU-2 d

5. CCI-000131: The information system generates audit records containing information that establishes when an event occurred.

6. NIST SP 800-53 :: AU-3

7. NIST SP 800-53A :: AU-3.1

8. NIST SP 800-53 Revision 4 :: AU-3

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204503
Rule ID: SV-204503r603261_rule
STIG ID: RHEL-07-030000
Severity: CAT II
```

<a id="rec-4-1-1-3"></a>

### 4.1.1.3 Ensure auditing for processes that start prior to auditd is enabled (Automated)

*PDF pages 478-479*

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

#### Description

Configure `grub` so that processes that are capable of being audited can be audited even if they start up prior to `auditd` startup.

#### Rationale

Audit events need to be captured on processes that start up prior to `auditd` , so that potential malicious activity cannot go undetected.

Note: This recommendation is designed around the `grub2` bootloader, if `LILO` or another bootloader is in use in your environment enact equivalent settings.

#### Audit

Run the following command to verify that the audit=1 parameter is set:

```
# grep -P -- '^\h*(kernelopts=|linux|kernel)' $(find /boot -type f \( -name 'grubenv' -o -name 'grub.conf' -o -name 'grub.cfg' \) -exec grep -Pl -- '^\h*(kernelopts=|linux|kernel)' {} \;) | grep -Ev -- '(audit=1\b)'

Nothing should be returned
```

#### Remediation

Edit `/etc/default/grub` and add `audit=1` to `GRUB_CMDLINE_LINUX`:

```
GRUB_CMDLINE_LINUX="audit=1"
```

Run the following script to update the `grub2` configuration:

```
#!/usr/bin/env bash

GFCU()
{
   grubfile=$(find /boot -type f \( -name 'grubenv' -o -name 'grub.conf' -o -name 'grub.cfg' \) -exec grep -Pl '^\h*(kernelopts=|linux|kernel)' {} \;)
   grubdir=$(dirname "$grubfile")
   grub2-mkconfig -o "$grubdir/grub.cfg"
}
GFCU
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

*PDF pages 481-482*

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

#### Description

Configure the maximum size of the audit log file. Once the log reaches the maximum size, it will be rotated and a new log file will be started.

Notes:

 The max_log_file parameter is measured in megabytes.  Other methods of log rotation may be appropriate based on site policy. One example is time-based rotation strategies which don't have native support in auditd configurations. Manual audit of custom configurations should be evaluated for effectiveness and completeness.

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
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. |  | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

<a id="rec-4-1-2-2"></a>

### 4.1.2.2 Ensure audit logs are not automatically deleted (Automated)

*PDF pages 483-484*

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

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
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

<a id="rec-4-1-2-3"></a>

### 4.1.2.3 Ensure audit system is set to single when the disk is full. (Automated)

*PDF pages 485-486*

> **Derived for automation** (not CIS text): STIG RHEL-07-030320

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that the audit system takes appropriate action when the audit storage volume is full.

#### Rationale

Taking appropriate action in case of a filled audit storage volume will minimize the possibility of losing audit records.

#### Audit

Verify the action the operating system takes if the disk the audit records are written to becomes full. To determine the action that takes place if the disk is full on the remote server, is set to `syslog`, `single`, or `halt` using the following command:

```
# grep -i disk_full_action /etc/audisp/audisp-remote.conf

disk_full_action = single
```

If the value of the `disk_full_action` option is not `syslog`, `single`, or `halt`, or the line is commented out, refer to the remediation procedure below.

#### Remediation

Configure the action the operating system takes if the disk the audit records are written to becomes full. Uncomment or edit the `disk_full_action` option in `/etc/audisp/audisp-remote.conf`. Example: `vim /etc/audisp/audisp-remote.conf` Set it to `syslog`, `single`, or `halt`, such as the following example:

```
disk_full_action = single
```

#### References

1. CCI: CCI-001851: The information system off-loads audit records per organization-defined frequency onto a different system or media than the system being audited.

2. NIST SP 800-53 Revision 4 :: AU-4 (1)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204511
Rule ID: SV-204511r603261_rule
STIG ID: RHEL-07-030320
Severity: CAT II
```

<a id="rec-4-1-2-4"></a>

### 4.1.2.4 Ensure system notification is sent out when volume is 75% full (Manual)

*PDF pages 487-490*

> **Derived for automation** (not CIS text): STIG RHEL-07-030330

#### Profile Applicability

  STIG

#### Description

The operating system must initiate an action to notify the Authorizing Official, at a minimum, when allocated audit record storage volume reaches 75% of the repository maximum audit record storage capacity.

#### Rationale

If security personnel are not notified immediately when storage volume reaches 75 percent utilization, they are unable to plan for audit record storage capacity expansion.

#### Audit

Verify the operating system initiates an action to notify the SA and ISSO (at a minimum) when allocated audit record storage volume reaches 75 percent of the repository maximum audit record storage capacity. Check the system configuration to determine the partition the audit records are being written to with the following command:

```
# grep -iw log_file /etc/audit/auditd.conf

log_file = /var/log/audit/audit.log
```

Check the size of the partition that audit records are written to (with the example being `/var/log/audit/`):

```
# df -h /var/log/audit/

0.9G /var/log/audit
```

If the audit records are not being written to a partition specifically created for audit records (in this example `/var/log/audit` is a separate partition), determine the amount of space other files in the partition are currently occupying with the following command:

```
# du -sh <partition>

1.8G /var
```

Determine what the threshold is for the system to take action when 75 percent of the repository maximum audit record storage capacity is reached:

```
# grep -iw space_left /etc/audit/auditd.conf

space_left = 225
```

If the value of the `space_left` keyword is not set to 75 percent of the total partition size, refer to the remediation procedure below.

#### Remediation

Configure the operating system to initiate an action to notify the Authorizing Official (at a minimum) when allocated audit record storage volume reaches 75 percent of the repository maximum audit record storage capacity. Check the system configuration to determine the partition the audit records are being written to:

```
# grep -iw log_file /etc/audit/auditd.conf
```

Determine the size of the partition that audit records are written to (with the example being `/var/log/audit/`):

```
# df -h /var/log/audit/
```

Set the value of the `space_left` keyword in `/etc/audit/auditd.conf` to 75 percent of the partition size. Example: `vim /etc/audit/auditd.conf` Add the line with space_left set to `75%` or the partition size. Example:

```
space_left = 225
```

#### References

1. CCI-001855: The information system provides a warning to organization-defined personnel, roles, and/or locations within organization-defined time period when allocated audit record storage volume reaches organization-defined percentage of repository maximum audit record storage capacity.

2. NIST SP 800-53 Revision 4 :: AU-5 (1)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204513
Rule ID: SV-204513r744112_rule
STIG ID: RHEL-07-030330
Severity: CAT II
```

<a id="rec-4-1-2-5"></a>

### 4.1.2.5 Ensure system is disabled when audit logs are full (Automated)

*PDF pages 491-492*

> **Derived for automation** (not CIS text): STIG RHEL-07-030340

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

  STIG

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

#### References

1. CCI: CCI-001855: The information system provides a warning to organization-defined personnel, roles, and/or locations within organization-defined time period when allocated audit record storage volume reaches organization-defined percentage of repository maximum audit record storage capacity.

2. NIST SP 800-53 Revision 4 :: AU-5 (1)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204514
Rule ID: SV-204514r603261_rule
STIG ID: RHEL-07-030340
Severity: CAT II

Vul ID: V-204515
Rule ID: SV-204515r603261_rule
STIG ID: RHEL-07-030350

Severity: CAT II
```

<a id="rec-4-1-2-6"></a>

### 4.1.2.6 Ensure audit system action is defined for sending errors (Automated)

*PDF pages 493-494*

> **Derived for automation** (not CIS text): STIG RHEL-07-030321

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that the audit system takes appropriate action when there is an error sending audit records to a remote system.

#### Rationale

Taking appropriate action when there is an error sending audit records to a remote system will minimize the possibility of losing audit records.

#### Audit

Verify the action the operating system takes if there is an error sending audit records to a remote system. Check the action that takes place if there is an error sending audit records to a remote system is set to `syslog`, `single`, or `halt` with the following command:

```
# grep -i network_failure_action /etc/audisp/audisp-remote.conf

network_failure_action = syslog
```

If the value of the `network_failure_action` option is not `syslog`, `single`, or `halt`, or the line is commented out, refer to the remediation below.

#### Remediation

Configure the action the operating system takes if there is an error sending audit records to a remote system. Uncomment the `network_failure_action` option in `/etc/audisp/audisp-remote.conf` and set it to `syslog`, `single`, or `halt`. Example: `vim /etc/audisp/audisp-remote.conf` Add the line as shown in below

```
network_failure_action = syslog
```

#### References

1. CCI: CCI-001851: The information system off-loads audit records per organization-defined frequency onto a different system or media than the system being audited.

2. NIST SP 800-53 Revision 4 :: AU-4 (1)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204512
Rule ID: SV-204512r603261_rule
STIG ID: RHEL-07-030321
Severity: CAT II
```

<a id="rec-4-1-2-7"></a>

### 4.1.2.7 Ensure audit_backlog_limit is sufficient (Automated)

*PDF pages 495-496*

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

#### Description

The backlog limit has a default setting of 64

#### Rationale

During boot if audit=1, then the backlog will hold 64 records. If more than 64 records are created during boot, auditd records will be lost and potential malicious activity could go undetected.

#### Audit

Run the following command to verify the `audit_backlog_limit=` parameter is set to an appropriate size for your organization

```
# grep -Ph -- '^\h*(kernelopts=|linux|kernel)' $(find /boot -type f \( -name 'grubenv' -o -name 'grub.conf' -o -name 'grub.cfg' \) -exec grep -Pl -- '^\h*(kernelopts=|linux|kernel)' {} \;) | grep -Pom1 -- '(audit_backlog_limit=\d+\b)'
```

Example output:

```
audit_backlog_limit=8192
```

Ensure the returned value complies with local site policy. It's recommended that this value be `8192` or larger.

#### Remediation

Edit /etc/default/grub and add `audit_backlog_limit=<BACKLOG SIZE>` to GRUB_CMDLINE_LINUX: Example:

```
GRUB_CMDLINE_LINUX="audit_backlog_limit=8192"
```

Run the following script to update the grub2 configuration:

```
#!/usr/bin/env bash

GFCU()
{
   grubfile=$(find /boot -type f \( -name 'grubenv' -o -name 'grub.conf' -o -name 'grub.cfg' \) -exec grep -Pl '^\h*(kernelopts=|linux|kernel)' {} \;)
   grubdir=$(dirname "$grubfile")
   grub2-mkconfig -o "$grubdir/grub.cfg"
}
GFCU
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-4-1-2-8"></a>

### 4.1.2.8 Ensure audit logs are stored on a different system. (Manual)

*PDF pages 497-498*

> **Derived for automation** (not CIS text): STIG RHEL-07-030300

#### Profile Applicability

  STIG

#### Description

The operating system must off-load audit records onto a different system or media from the system being audited.

#### Rationale

Information stored in one location is vulnerable to accidental or incidental deletion or alteration.

Off-loading is a common process in information systems with limited audit storage capacity.

#### Audit

Verify the operating system off-loads audit records onto a different system or media from the system being audited. To determine the remote server that the records are being sent to, use the following command:

```
# grep -i remote_server /etc/audisp/audisp-remote.conf

remote_server = 10.0.21.1
```

If a remote server is not configured, or the line is commented out, ask how the audit logs are off-loaded to a different system or media. If there is no evidence that the audit logs are being off-loaded to another system or media, refer to the remediation procedure below.

#### Remediation

Configure the operating system to off-load audit records onto a different system or media from the system being audited. Set the remote server option in `/etc/audisp/audisp-remote.conf` with the IP address of the log aggregation server. Example: `vim /etc/audisp/audisp-remote.conf` Add, uncomment or update the following line: **Note:** The ip address listed is just for an example. Replace it with the IP address or the log aggregation server in your environment.

```
remote_server = 10.0.21.1
```

#### References

1. CCI: CCI-001851: The information system off-loads audit records per organization-defined frequency onto a different system or media than the system being audited.

2. NIST SP 800-53 Revision 4 :: AU-4 (1)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204509
Rule ID: SV-204509r603261_rule
STIG ID: RHEL-07-030300
Severity: CAT II
```

<a id="rec-4-1-2-9"></a>

### 4.1.2.9 Ensure audit logs on separate system are encrypted. (Automated)

*PDF pages 499-500*

> **Derived for automation** (not CIS text): STIG RHEL-07-030310

#### Profile Applicability

  STIG

#### Description

The operating system must encrypt the transfer of audit records off-loaded onto a different system or media from the system being audited and encrypted the records.

#### Rationale

Information stored in one location is vulnerable to accidental or incidental deletion or alteration.

Off-loading and encrypting is a common process in information systems with limited audit storage capacity.

#### Audit

Verify the operating system encrypts audit records off-loaded onto a different system or media from the system being audited. To determine if the transfer is encrypted, use the following command:

```
# grep -i enable_krb5 /etc/audisp/audisp-remote.conf
enable_krb5 = yes
```

If the value of the `enable_krb5` option is not set to `yes` or the line is commented out, ask how the audit logs are off-loaded to a different system or media. If there is no evidence that the transfer of the audit logs being off-loaded to another system or media is encrypted, refer to the remediation procedure below.

#### Remediation

Configure the operating system to encrypt the transfer of off-loaded audit records onto a different system or media from the system being audited. Add or update the `/etc/audisp/audisp-remote.conf` and set it with the following line: Example: `vim /etc/audisp/audisp-remote.conf` Add, uncomment or update the following line:

```
enable_krb5 = yes
```

#### References

1. CCI: CCI-001851: The information system off-loads audit records per organization-defined frequency onto a different system or media than the system being audited.

2. NIST SP 800-53 Revision 4 :: AU-4 (1)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8 Audit Log Management<br>Collect, alert, review, and retain audit logs of events that could help detect, understand, or recover from an attack. |  |  |  |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204510
Rule ID: SV-204510r603261_rule
STIG ID: RHEL-07-030310
Severity: CAT II
```

<a id="rec-4-1-2-10"></a>

### 4.1.2.10 Ensure the auditing processing failures are handled. (Automated)

*PDF pages 501-504*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-07-030010

#### Profile Applicability

  STIG

#### Description

The operating system must shut down upon audit processing failure, unless availability is an overriding concern. If availability is a concern, the system must alert the designated staff in the event of an audit processing failure.

#### Rationale

It is critical for the appropriate personnel to be aware if a system is at risk of failing to process audit logs as required. Without this notification, the security personnel may be unaware of an impending failure of the audit capability, and system operation may be adversely affected.

Audit processing failures include software/hardware errors, failures in the audit capturing mechanisms, and audit storage capacity being reached or exceeded.

This requirement applies to each audit data storage repository (i.e., distinct information system component where audit records are stored), the centralized audit storage capacity of organizations (i.e., all audit data storage repositories combined), or both.

#### Impact

Kernel log monitoring must also be configured to properly alert designated staff.

#### Audit

Confirm the audit configuration regarding how auditing processing failures are handled. Check to see what level `auditctl` is set to with following command:

```
# auditctl -s | grep -i "fail"

failure 2
```

If the value of `failure` is set to `2`, the system is configured to panic (shut down) in the event of an auditing failure. If the value of `failure` is set to `1`, the system is configured to only send information to the kernel log regarding the failure. If the `failure` setting is not set, this is a CAT I finding, refer to the remediation procedure below. If the `failure` setting is set to any value other than `1` or `2`, this is a CAT II finding, refer to the remediation procedure below. If the `failure` setting is set to `1` but the availability concern is not documented or there is no monitoring of the kernel log, this is a CAT III finding, refer to the remediation procedure below.

#### Remediation

Configure the operating system to shut down or notify staff in the event of an audit processing failure. To add or correct the option to shut down the operating system use the following command:

```
# auditctl -f 2
```

Edit the `/etc/audit/rules.d/audit.rules` file and add the following line: Example: `vim /etc/audit/rules.d/audit.rules` Add this line:

```
-f 2
```

If availability has been determined to be more important, and this decision is documented with the Authorizing Official, configure the operating system to notify the appropriate staff in the event of an audit processing failure with the following command:

```
# auditctl -f 1
```

Edit the `/etc/audit/rules.d/audit.rules` file and add the following line: Example: `vim /etc/audit/rules.d/audit.rules` Add this line:

```
-f 1
```

The audit daemon must be restarted for changes to take effect:

```
# service auditd restart
```

#### References

1. CCI: CCI-000139: The information system alerts designated organization-defined personnel or roles in the event of an audit processing failure.

2. NIST SP 800-53 :: AU-5 a

3. NIST SP 800-53A :: AU-5.1 (ii)

4. NIST SP 800-53 Revision 4 :: AU-5 a

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204504
Rule ID: SV-204504r603261_rule
STIG ID: RHEL-07-030010

Severity: CAT II
```

<a id="rec-4-1-2-11"></a>

### 4.1.2.11 Ensure off-load of audit logs. (Automated)

*PDF pages 505-506*

> **Derived for automation** (not CIS text): STIG RHEL-07-030201

#### Profile Applicability

  STIG

#### Description

The operating system must configure the au-remote plugin to off-load audit logs using the audisp-remote daemon.

#### Rationale

Information stored in one location is vulnerable to accidental or incidental deletion or alteration.

Off-loading is a common process in information systems with limited audit storage capacity.

Without the configuration of the "au-remote" plugin, the audisp-remote daemon will not off load the logs from the system being audited.

#### Audit

Verify the `au-remote` plugin is configured to always off-load audit logs using the audisp-remote daemon:

```
# cat /etc/audisp/plugins.d/au-remote.conf | grep -v "^#"

active = yes
direction = out
path = /sbin/audisp-remote
type = always
format = string
```

If the `direction` setting is not set to `out`, or the line is commented out, refer to the remediation procedure below. If the `path` setting is not set to `/sbin/audisp-remote`, or the line is commented out, refer to the remediation procedure below. If the `type` setting is not set to `always`, or the line is commented out, refer to the remediation procedure below.

#### Remediation

Edit the `/etc/audisp/plugins.d/au-remote.conf` file and add, uncomment or update the following values: Example: `vim /etc/audisp/plugins.d/au-remote.conf` Add uncomment or update the following lines:

```
direction = out
path = /sbin/audisp-remote
type = always
```

The audit daemon must be restarted for changes to take effect:

```
# service auditd restart
```

#### References

1. CCI: CCI-001851: The information system off-loads audit records per organization-defined frequency onto a different system or media than the system being audited.

2. NIST SP 800-53 Revision 4 :: AU-4 (1)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204506
Rule ID: SV-204506r603261_rule
STIG ID: RHEL-07-030201
Severity: CAT II
```

<a id="rec-4-1-2-12"></a>

### 4.1.2.12 Ensure action is taken when audisp-remote buffer is full (Automated)

*PDF pages 507-508*

> **Derived for automation** (not CIS text): STIG RHEL-07-030210

#### Profile Applicability

  STIG

#### Description

The operating system must take appropriate action when the audisp-remote buffer is full.

#### Rationale

Information stored in one location is vulnerable to accidental or incidental deletion or alteration.

Off-loading is a common process in information systems with limited audit storage capacity.

When the remote buffer is full, audit logs will not be collected and sent to the central log server.

#### Audit

Verify the audisp daemon is configured to take an appropriate action when the internal queue (audisp-remote buffer) is full:

```
# grep "overflow_action" /etc/audisp/audispd.conf

overflow_action = syslog
```

If the `overflow_action` option is not `syslog`, `single`, or `halt`, or the line is commented out, refer to the remediation procedure below.

#### Remediation

Edit the `/etc/audisp/audispd.conf` file and add or update the `overflow_action` option: Example: `vim /etc/audisp/audispd.conf` Add, update or uncomment the following line:

```
overflow_action = syslog
```

The audit daemon must be restarted for changes to take effect:

```
# service auditd restart
```

#### References

1. CCI: CCI-001851: The information system off-loads audit records per organization-defined frequency onto a different system or media than the system being audited.

2. NIST SP 800-53 Revision 4 :: AU-4 (1)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204507
Rule ID: SV-204507r603261_rule
STIG ID: RHEL-07-030210
Severity: CAT II
```

<a id="rec-4-1-2-13"></a>

### 4.1.2.13 Ensure off-loaded audit logs are labeled. (Automated)

*PDF pages 509-510*

> **Derived for automation** (not CIS text): STIG RHEL-07-030211

#### Profile Applicability

  STIG

#### Description

The operating system must label all off-loaded audit logs before sending them to the central log server.

#### Rationale

Information stored in one location is vulnerable to accidental or incidental deletion or alteration.

Off-loading is a common process in information systems with limited audit storage capacity.

When audit logs are not labeled before they are sent to a central log server, the audit data will not be able to be analyzed and tied back to the correct system.

#### Audit

Verify the audisp daemon is configured to label all off-loaded audit logs by checking that the name_format `hostname`, `fqd`, or `numeric`:

```
# grep "name_format" /etc/audisp/audispd.conf

name_format = hostname
```

If the `name_format` option is not `hostname`, `fqd`, or `numeric`, or the line is commented out, refer to the remediation procedure below.

#### Remediation

Edit the `/etc/audisp/audispd.conf` file and add or update the `name_format` option: Example: `vim /etc/audisp/audispd.conf` Add the name format to include `hostname`, `fqd`, or `numeric`. Example:

```
name_format = hostname
```

The audit daemon must be restarted for changes to take effect:

```
# service auditd restart
```

#### References

1. CCI: CCI-001851: The information system off-loads audit records per organization-defined frequency onto a different system or media than the system being audited.

2. NIST SP 800-53 Revision 4 :: AU-4 (1)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204508
Rule ID: SV-204508r603261_rule
STIG ID: RHEL-07-030211
Severity: CAT II
```

## 4.1.3 Configure auditd rules

The Audit system operates on a set of rules that define what is to be captured in the log files.

The following types of Audit rules can be specified:

 Control rules: Allow the Audit system's behavior and some of its configuration to be modified.  File system rules: Allow the auditing of access to a particular file or a directory. (Also known as file watches)  System call rules: Allow logging of system calls that any specified program makes.

Audit rules can be set:

 on the command line using the auditctl utility. Note that these rules are not persistent across reboots.  in a file ending in `.rules` in the `/etc/audit/audit.d/` directory.

<a id="rec-4-1-3-1"></a>

### 4.1.3.1 Ensure events that modify date and time information are collected (Automated)

*PDF pages 512-514*

> **Derived for automation** (not CIS text): 5 audit rules

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

#### Description

Capture events where the system date and/or time has been modified. The parameters in this section are set to determine if the `adjtimex` (tune kernel clock), `settimeofday` (Set time, using timeval and timezone structures) `stime` (using seconds since 1/1/1970) or `clock_settime` (allows for the setting of several internal clocks and timers) system calls have been executed and always write an audit record to the `/var/log/audit.log` file upon exit, tagging the records with the identifier "time-change"

Note: Reloading the auditd config to set active settings requires the `auditd` service to be restarted, and may require a system reboot.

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

On a 64 bit system run the following commands:

```
# grep time-change /etc/audit/rules.d/*.rules
# auditctl -l | grep time-change
```

Verify output of both matches:

```
-a always,exit -F arch=b64 -S adjtimex -S settimeofday -k time-change
-a always,exit -F arch=b32 -S adjtimex -S settimeofday -S stime -k time-change
-a always,exit -F arch=b64 -S clock_settime -k time-change
-a always,exit -F arch=b32 -S clock_settime -k time-change
-w /etc/localtime -p wa -k time-change
```

#### Remediation

For 32 bit systems Edit or create a file in the `/etc/audit/rules.d/` directory ending in

```
.rules
```

Example: `vi /etc/audit/rules.d/50-time_change.rules` Add the following lines:

```
-a always,exit -F arch=b32 -S adjtimex -S settimeofday -S stime -k time-change
-a always,exit -F arch=b32 -S clock_settime -k time-change
-w /etc/localtime -p wa -k time-change
```

For 64 bit systems Edit or create a file in the `/etc/audit/rules.d/` directory ending in

```
.rules
```

Example: `vi /etc/audit/rules.d/50-time_change.rules` Add the following lines:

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

<a id="rec-4-1-3-2"></a>

### 4.1.3.2 Ensure system administrator command executions (sudo) are collected (Automated)

*PDF pages 515-517*

> **Derived for automation** (not CIS text): 7 audit rules

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

#### Description

`sudo` provides users with temporary elevated privileges to perform operations. Monitor the administrator with temporary elevated privileges and the operation(s) they performed.

#### Rationale

creating an audit log of administrators with temporary elevated privileges and the operation(s) they performed is essential to reporting. Administrators will want to correlate the events written to the audit trail with the records written to `sudo logfile` to verify if unauthorized commands have been executed.

**Note:** Systems may have been customized to change the default UID_MIN. To confirm the UID_MIN for your system, run the following command:

```
# awk '/^\s*UID_MIN/{print $2}' /etc/login.defs
```

If your systems' UID_MIN is not `1000`, replace `audit>=1000` with `audit>=<UID_MIN for` `your system>` in the Audit and Remediation procedures.

Reloading the auditd config to set active settings may require a system reboot.

#### Audit

On a 32 bit system run the following commands: Run the following command to verify the rules are contained in a `.rules` file in the `/etc/audit/rules.d/` directory:

```
# grep actions /etc/audit/rules.d/*.rules
```

Verify the output includes:

```
/etc/audit/rules.d/cis.rules:-a exit,always -F arch=b32 -C euid!=uid -F euid=0 -Fauid>=1000 -F auid!=4294967295 -S execve -k actions
```

Run the following command to verify that rules are in the running `auditd` config:

```
# auditctl -l | grep actions
```

Verify the output includes:

```
-a always,exit -F arch=b32 -S execve -C uid!=euid -F euid=0 -F auid>=1000 -F auid!=-1 -F key=actions
```

On a 64 bit system run the following commands: Run the following command to verify the rules are contained in a `.rules` file in the `/etc/audit/rules.d/` directory:

```
# grep actions /etc/audit/rules.d/*.rules
```

Verify the output includes:

```
-a exit,always -F arch=b64 -C euid!=uid -F euid=0 -Fauid>=1000 -F auid!=4294967295 -S execve -k actions
-a exit,always -F arch=b32 -C euid!=uid -F euid=0 -Fauid>=1000 -F auid!=4294967295 -S execve -k actions
```

Run the following command to verify that rules are in the running `auditd` config:

```
# auditctl -l | grep actions
```

Verify the output includes:

```
-a always,exit -F arch=b64 -S execve -C uid!=euid -F euid=0 -F auid>=1000 -F auid!=-1 -F key=actions
-a always,exit -F arch=b32 -S execve -C uid!=euid -F euid=0 -F auid>=1000 -F auid!=-1 -F key=actions
```

#### Remediation

For 32 bit systems Edit or create a file in the `/etc/audit/rules.d/` directory ending in `.rules`: Example: `vi /etc/audit/rules.d/50-actions.rules` Add the following line:

```
-a exit,always -F arch=b32 -C euid!=uid -F euid=0 -F auid>=1000 -F auid!=4294967295 -S execve -k actions
```

For 64 bit systems Edit or create a file in the `/etc/audit/rules.d/` directory ending in `.rules`: Example: `vi /etc/audit/rules.d/50-actions.rules` Add the following lines:

```
-a always,exit -F arch=b64 -C euid!=uid -F euid=0 -F auid>=1000 -F auid!=4294967295 -S execve -k actions
-a always,exit -F arch=b32 -C euid!=uid -F euid=0 -F auid>=1000 -F auid!=4294967295 -S execve -k actions
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 4.9 Log and Alert on Unsuccessful Administrative Account Login<br>Configure systems to issue a log entry and alert on unsuccessful logins to an administrative account. |  | ● | ● |

<a id="rec-4-1-3-3"></a>

### 4.1.3.3 Ensure session initiation information is collected (Automated)

*PDF pages 518-520*

> **Derived for automation** (not CIS text): 3 audit rules

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

#### Description

Monitor session initiation events. The parameters in this section track changes to the files associated with session events. The file `/var/run/utmp` tracks all currently logged in users. All audit records will be tagged with the identifier "session." The `/var/log/wtmp` file tracks logins, logouts, shutdown, and reboot events. The file `/var/log/btmp` keeps track of failed login attempts and can be read by entering the command `/usr/bin/last -f` `/var/log/btmp` . All audit records will be tagged with the identifier "logins."

Notes:

 The `last` command can be used to read `/var/log/wtmp` (`last` with no parameters) and `/var/run/utmp` (`last -f /var/run/utmp`)  Reloading the auditd config to set active settings requires the `auditd` service to be restarted, and may require a system reboot.

#### Rationale

Monitoring these files for changes could alert a system administrator to logins occurring at unusual hours, which could indicate intruder activity (i.e. a user logging in at a time when they do not normally log in).

#### Audit

Run the following command to check the auditd `.rules` files:

```
# grep -E '(session|logins)' /etc/audit/rules.d/*.rules
```

Verify output includes:

```
-w /var/run/utmp -p wa -k session
-w /var/log/wtmp -p wa -k logins
-w /var/log/btmp -p wa -k logins
```

Run the following command to check loaded auditd rules:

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

Edit or create a file in the `/etc/audit/rules.d/` directory ending in `.rules` Example: `vi /etc/audit/rules.d/50-session.rules` Add the following lines:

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

<a id="rec-4-1-3-4"></a>

### 4.1.3.4 Ensure events that modify the system's Mandatory Access Controls are collected (Automated)

*PDF pages 521-522*

> **Derived for automation** (not CIS text): 2 audit rules

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

#### Description

Monitor SELinux mandatory access controls. The parameters below monitor any write access (potential additional, deletion or modification of files in the directory) or attribute changes to the `/etc/selinux/` and `/usr/share/selinux/` directories.

Note:

 If a different Mandatory Access Control method is used, changes to the corresponding directories should be audited.  Reloading the auditd config to set active settings requires the `auditd` service to be restarted, and may require a system reboot.

#### Rationale

Changes to files in the `/etc/selinux/` and `/usr/share/selinux/` directories could indicate that an unauthorized user is attempting to modify access controls and change security contexts, leading to a compromise of the system.

#### Audit

Run the following commands:

```
# grep MAC-policy /etc/audit/rules.d/*.rules
# auditctl -l | grep MAC-policy
```

Verify output of both matches:

```
-w /etc/selinux/ -p wa -k MAC-policy
-w /usr/share/selinux/ -p wa -k MAC-policy
```

#### Remediation

Edit or create a file in the `/etc/audit/rules.d/` directory ending in `.rules` Example: `vi /etc/audit/rules.d/50-MAC_policy.rules` Add the following lines:

```
-w /etc/selinux/ -p wa -k MAC-policy
-w /usr/share/selinux/ -p wa -k MAC-policy
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |

<a id="rec-4-1-3-5"></a>

### 4.1.3.5 Ensure events that modify the system's network environment are collected (Automated)

*PDF pages 523-525*

> **Derived for automation** (not CIS text): 5 audit rules

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

#### Description

Record changes to network environment files or system calls. The below parameters monitor the sethostname (set the systems host name) or setdomainname (set the systems domainname) system calls, and write an audit event on system call exit. The other parameters monitor the `/etc/issue` and `/etc/issue.net` files (messages displayed pre-login), `/etc/hosts` (file containing host names and associated IP addresses) and `/etc/sysconfig/network` (directory containing network interface scripts and configurations) files.

Note: Reloading the auditd config to set active settings requires the `auditd` service to be restarted, and may require a system reboot.

#### Rationale

Monitoring `sethostname` and `setdomainname` will identify potential unauthorized changes to host and domainname of a system. The changing of these names could potentially break security parameters that are set based on those names. The `/etc/hosts` file is monitored for changes in the file that can indicate an unauthorized intruder is trying to change machine associations with IP addresses and trick users and processes into connecting to unintended machines. Monitoring `/etc/issue` and `/etc/issue.net` is important, as intruders could put disinformation into those files and trick users into providing information to the intruder. Monitoring `/etc/sysconfig/network` is important as it can show if network interfaces or scripts are being modified in a way that can lead to the machine becoming unavailable or compromised. All audit records will be tagged with the identifier "system-locale."

#### Audit

On a 32 bit system run the following commands:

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

On a 64 bit system run the following commands:

```
# grep system-locale /etc/audit/rules.d/*.rules
# auditctl -l | grep system-locale
```

Verify output of both matches:

```
-a always,exit -F arch=b64 -S sethostname -S setdomainname -k system-locale -a always,exit -F arch=b32 -S sethostname -S setdomainname -k system-locale -w /etc/issue -p wa -k system-locale
-w /etc/issue.net -p wa -k system-locale
-w /etc/hosts -p wa -k system-locale
-w /etc/sysconfig/network -p wa -k system-locale
```

#### Remediation

For 32 bit systems edit or create a file in the `/etc/audit/rules.d/` directory ending in

```
.rules
```

Example: `vi /etc/audit/rules.d/50-system_local.rules` Add the following lines:

```
-a always,exit -F arch=b32 -S sethostname -S setdomainname -k system-locale -w /etc/issue -p wa -k system-locale
-w /etc/issue.net -p wa -k system-locale
-w /etc/hosts -p wa -k system-locale
-w /etc/sysconfig/network -p wa -k system-locale
```

For 64 bit systems Edit or create a file in the `/etc/audit/rules.d/` directory ending in

```
.rules
```

Example: `vi /etc/audit/rules.d/50-system_local.rules` Add the following lines:

```
-a always,exit -F arch=b64 -S sethostname -S setdomainname -k system-locale -a always,exit -F arch=b32 -S sethostname -S setdomainname -k system-locale -w /etc/issue -p wa -k system-locale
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

<a id="rec-4-1-3-6"></a>

### 4.1.3.6 Ensure successful file system mounts are collected (Automated)

*PDF pages 526-528*

> **Derived for automation** (not CIS text): 4 audit rules

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

#### Description

Monitor the use of the `mount` system call. The `mount` (and `umount` ) system call controls the mounting and unmounting of file systems. The parameters below configure the system to create an audit record when the mount system call is used by a non-privileged user

**Note:** Systems may have been customized to change the default UID_MIN. To confirm the UID_MIN for your system, run the following command:

```
# awk '/^\s*UID_MIN/{print $2}' /etc/login.defs
```

If your systems' UID_MIN is not `1000`, replace `audit>=1000` with `audit>=<UID_MIN for` `your system>` in the Audit and Remediation procedures.

Reloading the auditd config to set active settings may require a system reboot.

#### Rationale

It is highly unusual for a non privileged user to `mount` file systems to the system. While tracking `mount` commands gives the system administrator evidence that external media may have been mounted (based on a review of the source of the mount and confirming it's an external media type), it does not conclusively indicate that data was exported to the media. System administrators who wish to determine if data were exported, would also have to track successful `open` , `creat` and `truncate` system calls requiring write access to a file under the mount point of the external media file system. This could give a fair indication that a write occurred. The only way to truly prove it, would be to track successful writes to the external media. Tracking write system calls could quickly fill up the audit log and is not recommended. Recommendations on configuration options to track data export to media is beyond the scope of this document.

#### Audit

On a 32 bit system run the following commands: Run the following command to check the auditd `.rules` files:

```
# grep mounts /etc/audit/rules.d/*.rules
```

Verify output matches:

```
-a always,exit -F arch=b32 -S mount -F auid>=1000 -F auid!=4294967295 -k mounts
```

Run the following command to check loaded auditd rules:

```
# auditctl -l | grep mounts
```

Verify output matches:

```
-a always,exit -F arch=b32 -S mount -F auid>=1000 -F auid!=-1 -k mounts
```

On a 64 bit system run the following commands: Run the following command to check the auditd `.rules` files:

```
# grep mounts /etc/audit/rules.d/*.rules
```

Verify output matches:

```
-a always,exit -F arch=b64 -S mount -F auid>=1000 -F auid!=4294967295 -k mounts
-a always,exit -F arch=b32 -S mount -F auid>=1000 -F auid!=4294967295 -k mounts
```

Run the following command to check loaded auditd rules:

```
# auditctl -l | grep mounts
```

Verify output matches:

```
-a always,exit -F arch=b64 -S mount -F auid>=1000 -F auid!=-1 -k mounts
-a always,exit -F arch=b32 -S mount -F auid>=1000 -F auid!=-1 -k mounts
```

#### Remediation

For 32 bit systems Edit or create a file in the `/etc/audit/rules.d/` directory ending in

```
.rules
```

Example: `vi /etc/audit/rules.d/50-mounts.rules` Add the following lines:

```
-a always,exit -F arch=b32 -S mount -F auid>=1000 -F auid!=4294967295 -k mounts
```

For 64 bit systems Edit or create a file in the `/etc/audit/rules.d/` directory ending in

```
.rules
```

Example: `vi /etc/audit/rules.d/50-mounts.rules` Add the following lines:

```
-a always,exit -F arch=b64 -S mount -F auid>=1000 -F auid!=4294967295 -k mounts
-a always,exit -F arch=b32 -S mount -F auid>=1000 -F auid!=4294967295 -k mounts
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

This tracks successful and unsuccessful mount commands.

File system mounts do not have to come from external media and this action still does not verify write (e.g. CD ROMS).

<a id="rec-4-1-3-7"></a>

### 4.1.3.7 Ensure kernel module loading and unloading is collected (Automated)

*PDF pages 529-532*

> **Derived for automation** (not CIS text): 7 audit rules; STIG RHEL-07-030820

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

  STIG

#### Description

Monitor the loading and unloading of kernel modules. The programs `insmod` (install a kernel module), `rmmod` (remove a kernel module), and `modprobe` (a more sophisticated program to load and unload modules, as well as some other features) control loading and unloading of modules. The `init_module` (load a module) and `delete_module` (delete a module) system calls control loading and unloading of modules. Any execution of the loading and unloading module programs and system calls will trigger an audit record with an identifier of "modules".

Note: Reloading the auditd config to set active settings requires the `auditd` service to be restarted, and may require a system reboot.

#### Rationale

Monitoring the use of `insmod` , `rmmod` and `modprobe` could provide system administrators with evidence that an unauthorized user loaded or unloaded a kernel module, possibly compromising the security of the system. Monitoring of the `init_module` and `delete_module` system calls would reflect an unauthorized user attempting to use a different program to load and unload modules.

#### Audit

On a 32 bit system run the following commands: Run the following command to check the auditd `.rules` files:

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

Run the following command to check loaded auditd rules:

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

On a 64 bit system run the following commands: Run the following command to check the auditd `.rules` files:

```
# grep modules /etc/audit/rules.d/*.rules
```

Verify output matches:

```
-w /sbin/insmod -p x -k modules
-w /sbin/rmmod -p x -k modules
-w /sbin/modprobe -p x -k modules
-a always,exit -F arch=b64 -S init_module -S delete_module -k modules
```

Run the following command to check loaded auditd rules:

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

For 32 bit systems edit or create a file in the `/etc/audit/rules.d/` directory ending in

```
.rules
```

Example: `vi /etc/audit/rules.d/50-modules.rules` Add the following lines:

```
-w /sbin/insmod -p x -k modules
-w /sbin/rmmod -p x -k modules
-w /sbin/modprobe -p x -k modules
-a always,exit -F arch=b32 -S init_module -S delete_module -k modules
```

For 64 bit systems Edit or create a file in the `/etc/audit/rules.d/` directory ending in

```
.rules
```

Example: `vi /etc/audit/rules.d/50-modules.rules` Add the following lines:

```
-w /sbin/insmod -p x -k modules
-w /sbin/rmmod -p x -k modules
-w /sbin/modprobe -p x -k modules
-a always,exit -F arch=b64 -S init_module -S delete_module -k modules
```

#### References

1. CCI-000172: The information system generates audit records for the events defined in AU-2 d with the content defined in AU-3

2. NIST SP 800-53 :: AU-12 c

3. NIST SP 800-53A :: AU-12.1 (iv)

4. NIST SP 800-53 Revision 4 :: AU-12 c

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204560
Rule ID: SV-204560r603261_rule
STIG ID: RHEL-07-030820
Severity: CAT II

Vul ID: V-204562
Rule ID: SV-204562r603261_rule
STIG ID: RHEL-07-030830

Severity: CAT II
```

<a id="rec-4-1-3-8"></a>

### 4.1.3.8 Ensure changes to system administration scope (sudoers) is collected (Automated)

*PDF pages 533-535*

> **Derived for automation** (not CIS text): 3 audit rules; STIG RHEL-07-030700

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

  STIG

#### Description

Monitor scope changes for system administrators. If the system has been properly configured to force system administrators to log in as themselves first and then use the `sudo` command to execute privileged commands, it is possible to monitor changes in scope. The file `/etc/sudoers` or a file in the `/etc/sudoers.d` directory will be written to when the file or its attributes have changed.

Note: Reloading the auditd config to set active settings may require a system reboot.

#### Rationale

Changes in the `/etc/sudoers` file, or a file in the `/etc/sudoers.d/` directory can indicate that an unauthorized change has been made to scope of system administrator activity.

#### Audit

Run the following command to check the auditd `.rules` files:

```
# grep scope /etc/audit/rules.d/*.rules
```

Verify output of matches:

```
-w /etc/sudoers -p wa -k scope
-w /etc/sudoers.d/ -p wa -k scope
```

Run the following command to check loaded auditd rules:

```
# auditctl -l | grep scope
```

Verify output matches:

```
-w /etc/sudoers -p wa -k scope
-w /etc/sudoers.d -p wa -k scope
```

#### Remediation

Edit or create a file in the `/etc/audit/rules.d/` directory ending in `.rules` _Example: `vi /etc/audit/rules.d/50-scope.rules` Add the following lines:

```
-w /etc/sudoers -p wa -k scope
-w /etc/sudoers.d/ -p wa -k scope
```

#### References

1. CCI: CCI-000130: The information system generates audit records containing information that establishes what type of event occurred.

2. NIST SP 800-53 :: AU-3

3. NIST SP 800-53A :: AU-3.1

4. NIST SP 800-53 Revision 4 :: AU-3

5. CCI-000135: The information system generates audit records containing the organization-defined additional, more detailed information that is to be included in the audit records.

6. NIST SP 800-53 :: AU-3 (1)

7. NIST SP 800-53A :: AU-3 (1).1 (ii)

8. NIST SP 800-53 Revision 4 :: AU-3 (1)

9. CCI-000172: The information system generates audit records for the events defined in AU-2 d with the content defined in AU-3.

10. NIST SP 800-53 :: AU-12 c

11. NIST SP 800-53A :: AU-12.1 (iv)

12. NIST SP 800-53 Revision 4 :: AU-12 c

13. CCI-002884: The organization audits nonlocal maintenance and diagnostic sessions' organization-defined audit events.

14. NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 4.8 Log and Alert on Changes to Administrative Group Membership<br>Configure systems to issue a log entry and alert when an account is added to or removed from any group assigned administrative privileges. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204549
Rule ID: SV-204549r603261_rule
STIG ID: RHEL-07-030700
Severity: CAT II
```

<a id="rec-4-1-3-9"></a>

### 4.1.3.9 Ensure file deletion events by users are collected (Automated)

*PDF pages 536-539*

> **Derived for automation** (not CIS text): 4 audit rules; STIG RHEL-07-030880

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

  STIG

#### Description

Monitor the use of system calls associated with the deletion or renaming of files and file attributes. This configuration statement sets up monitoring for following system calls and tags them with the identifier "delete":

 `unlink` - remove a file  `unlinkat` - remove a file attribute  `rename` - rename a file  `renameat` - rename a file attribute

**Note:** Systems may have been customized to change the default UID_MIN. To confirm the UID_MIN for your system, run the following command:

```
# awk '/^\s*UID_MIN/{print $2}' /etc/login.defs
```

If your systems' UID_MIN is not `1000`, replace `audit>=1000` with `audit>=<UID_MIN for` `your system>` in the Audit and Remediation procedures.

Reloading the auditd config to set active settings may require a system reboot.

#### Rationale

Monitoring these calls from non-privileged users could provide a system administrator with evidence that inappropriate removal of files and file attributes associated with protected files is occurring. While this audit option will look at all events, system administrators will want to look for specific privileged files that are being deleted or altered.

#### Audit

On a 32 bit system run the following commands: Run the following command to check the auditd `.rules` files:

```
# grep delete /etc/audit/rules.d/*.rules
```

Verify output matches:

```
-a always,exit -F arch=b32 -S unlink -S unlinkat -S rename -S renameat -F auid>=1000 -F auid!=4294967295 -k delete
```

Run the following command to check loaded auditd rules:

```
# auditctl -l | grep delete
```

Verify output matches:

```
-a always,exit -F arch=b32 -S unlink -S unlinkat -S rename -S renameat -F auid>=1000 -F auid!=4294967295 -k delete
```

On a 64 bit system run the following commands: Run the following command to check the auditd `.rules` files:

```
# grep delete /etc/audit/rules.d/*.rules
```

Verify output matches:

```
-a always,exit -F arch=b64 -S unlink -S unlinkat -S rename -S renameat -F auid>=1000 -F auid!=4294967295 -k delete
-a always,exit -F arch=b32 -S unlink -S unlinkat -S rename -S renameat -F auid>=1000 -F auid!=4294967295 -k delete
```

Run the following command to check loaded auditd rules:

```
# auditctl -l | grep delete
```

Verify output matches:

```
-a always,exit -F arch=b64 -S unlink -S unlinkat -S rename -S renameat -F auid>=1000 -F auid!=-1 -k delete
-a always,exit -F arch=b32 -S unlink -S unlinkat -S rename -S renameat -F auid>=1000 -F auid!=-1 -k delete
```

#### Remediation

For 32 bit systems edit or create a file in the `/etc/audit/rules.d/` directory ending in

```
.rules
```

Example: `vi /etc/audit/rules.d/50-deletion.rules` Add the following lines:

```
-a always,exit -F arch=b32 -S unlink -S unlinkat -S rename -S renameat -F auid>=1000 -F auid!=4294967295 -k delete
```

For 64 bit systems edit or create a file in the `/etc/audit/rules.d/` directory ending in

```
.rules
```

Example: `vi /etc/audit/rules.d/50-deletion.rules` Add the following lines:

```
-a always,exit -F arch=b64 -S unlink -S unlinkat -S rename -S renameat -F auid>=1000 -F auid!=4294967295 -k delete
-a always,exit -F arch=b32 -S unlink -S unlinkat -S rename -S renameat -F auid>=1000 -F auid!=4294967295 -k delete
```

#### References

1. CCI-000172: The information system generates audit records for the events defined in AU-2 d with the content defined in AU-3

2. NIST SP 800-53 :: AU-12 c

3. NIST SP 800-53A :: AU-12.1 (iv)

4. NIST SP 800-53 Revision 4 :: AU-12 c

5. CCI-002884: The organization audits nonlocal maintenance and diagnostic sessions' organization-defined audit events

6. NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

At a minimum, configure the audit system to collect file deletion events for all users and root.

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204569
Rule ID: SV-204569r603261_rule
STIG ID: RHEL-07-030880
Severity: CAT II

Vul ID: V-204570
Rule ID: SV-204570r603261_rule
STIG ID: RHEL-07-030890
Severity: CAT II
```

<a id="rec-4-1-3-10"></a>

### 4.1.3.10 Ensure use of privileged commands is collected (Automated)

*PDF pages 540-542*

> **Derived for automation** (not CIS text): STIG RHEL-07-030690

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

  STIG

#### Description

Monitor privileged programs (those that have the setuid and/or setgid bit set on execution) to determine if unprivileged users are running these commands.

**Note:** Systems may have been customized to change the default UID_MIN. To confirm the UID_MIN for your system, run the following command:

```
# awk '/^\s*UID_MIN/{print $2}' /etc/login.defs
```

If your systems' UID_MIN is not `1000`, replace `audit>=1000` with `audit>=<UID_MIN for` `your system>` in the Audit and Remediation procedures.

Reloading the auditd config to set active settings may require a system reboot.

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

 `-F path=" $1 "` - will populate each file name found through the find command and processed by awk.  `-F perm=x` - will write an audit record if the file is executed.  `-F audit>=1000` - will write a record if the user executing the command is not a privileged user.  `-F auid!= 4294967295` - will ignore Daemon events

All audit records should be tagged with the identifier "privileged". Run the following command replacing with a list of partitions where programs can be executed from on your system:

```
# find <partition> -xdev \( -perm -4000 -o -perm -2000 \) -type f | awk '{print "-a always,exit -F path=" $1 " -F perm=x -F auid>='"$(awk '/^\s*UID_MIN/{print $2}' /etc/login.defs)"' -F auid!=4294967295 -k privileged" }'
```

Edit or create a file in the `/etc/audit/rules.d/` directory ending in `.rules` and add all resulting lines to the file. Example:

```
# find / -xdev \( -perm -4000 -o -perm -2000 \) -type f | awk '{print "-a always,exit -F path=" $1 " -F perm=x -F auid>='"$(awk '/^\s*UID_MIN/{print $2}' /etc/login.defs)"' -F auid!=4294967295 -k privileged" }' >> /etc/audit/rules.d/50-privileged.rules
```

#### References

1. CCI: CCI-000130: The information system generates audit records containing information that establishes what type of event occurred.

2. NIST SP 800-53 :: AU-3

3. NIST SP 800-53A :: AU-3.1

4. NIST SP 800-53 Revision 4 :: AU-3

5. CCI-000135: The information system generates audit records containing the organization-defined additional, more detailed information that is to be included in the audit records.

6. NIST SP 800-53 :: AU-3 (1)

7. NIST SP 800-53A :: AU-3 (1).1 (ii)

8. NIST SP 800-53 Revision 4 :: AU-3 (1)

9. CCI-000172: The information system generates audit records for the events defined in AU-2 d with the content defined in AU-3.

10. NIST SP 800-53 :: AU-12 c

11. NIST SP 800-53A :: AU-12.1 (iv)

12. NIST SP 800-53 Revision 4 :: AU-12 c

13. CCI-002884: The organization audits nonlocal maintenance and diagnostic sessions' organization-defined audit events.

14. NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204548
Rule ID: SV-204548r603261_rule
STIG ID: RHEL-07-030690
Severity: CAT II
```

<a id="rec-4-1-3-11"></a>

### 4.1.3.11 Ensure unsuccessful unauthorized file access attempts are collected (Automated)

*PDF pages 543-546*

> **Derived for automation** (not CIS text): 8 audit rules; STIG RHEL-07-030500

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

  STIG

#### Description

Monitor for unsuccessful attempts to access files. The parameters below are associated with system calls that control creation ( `creat` ), opening ( `open` , `openat` ) and truncation ( `truncate` , `ftruncate` ) of files. An audit log record will only be written if the user is a non-privileged user (auid>=1000), is not a Daemon event (auid=4294967295) and if the system call returned EACCES (permission denied to the file) or EPERM (some other permanent error associated with the specific system call). All audit records will be tagged with the identifier "access."

**Note:** Systems may have been customized to change the default UID_MIN. To confirm the UID_MIN for your system, run the following command:

```
# awk '/^\s*UID_MIN/{print $2}' /etc/login.defs
```

If your systems' UID_MIN is not `1000`, replace `audit>=1000` with `audit>=<UID_MIN for` `your system>` in the Audit and Remediation procedures.

Reloading the auditd config to set active settings may require a system reboot.

#### Rationale

Failed attempts to open, create or truncate files could be an indication that an individual or process is trying to gain unauthorized access to the system.

#### Audit

On a 32 bit system run the following commands: Run the following command to check the auditd `.rules` files:

```
# grep access /etc/audit/rules.d/*.rules
```

Verify output matches:

```
-a always,exit -F arch=b32 -S creat -S open -S openat -S truncate -S ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=4294967295 -k access
-a always,exit -F arch=b32 -S creat -S open -S openat -S truncate -S ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=4294967295 -k access
```

Run the following command to check loaded auditd rules:

```
# auditctl -l | grep access
```

Verify output matches:

```
-a always,exit -F arch=b32 -S creat -S open -S openat -S truncate -S ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=-1 -k access
-a always,exit -F arch=b32 -S creat -S open -S openat -S truncate -S ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=-1 -k access
```

On a 64 bit system run the following commands: Run the following command to check the auditd `.rules` files:

```
# grep access /etc/audit/rules.d/*.rules
```

Verify output matches:

```
-a always,exit -F arch=b64 -S creat -S open -S openat -S truncate -S ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=4294967295 -k access
-a always,exit -F arch=b32 -S creat -S open -S openat -S truncate -S ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=4294967295 -k access
-a always,exit -F arch=b64 -S creat -S open -S openat -S truncate -S ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=4294967295 -k access
-a always,exit -F arch=b32 -S creat -S open -S openat -S truncate -S ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=4294967295 -k access
```

Run the following command to check loaded auditd rules:

```
# auditctl -l | grep access
```

Verify output matches:

```
-a always,exit -F arch=b64 -S creat -S open -S openat -S truncate -S ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=-1 -k access
-a always,exit -F arch=b32 -S creat -S open -S openat -S truncate -S ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=-1 -k access
-a always,exit -F arch=b64 -S creat -S open -S openat -S truncate -S ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=-1 -k access
-a always,exit -F arch=b32 -S creat -S open -S openat -S truncate -S ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=-1 -k access
```

#### Remediation

For 32 bit systems Edit or create a file in the `/etc/audit/rules.d/` directory ending in

```
.rules
```

Example: `vi /etc/audit/rules.d/50-access.rules` Add the following lines:

```
-a always,exit -F arch=b32 -S creat -S open -S openat -S truncate -S ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=4294967295 -k access
-a always,exit -F arch=b32 -S creat -S open -S openat -S truncate -S ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=4294967295 -k access
```

For 64 bit systems Edit or create a file in the `/etc/audit/rules.d/` directory ending in

```
.rules
```

Example: `vi /etc/audit/rules.d/50-access.rules` Add the following lines:

```
-a always,exit -F arch=b64 -S creat -S open -S openat -S truncate -S ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=4294967295 -k access
-a always,exit -F arch=b32 -S creat -S open -S openat -S truncate -S ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=4294967295 -k access
-a always,exit -F arch=b64 -S creat -S open -S openat -S truncate -S ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=4294967295 -k access
-a always,exit -F arch=b32 -S creat -S open -S openat -S truncate -S ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=4294967295 -k access
```

#### References

1. CCI: CCI-000172: The information system generates audit records for the events defined in AU-2 d with the content defined in AU-3.

2. NIST SP 800-53 :: AU-12 c

3. NIST SP 800-53A :: AU-12.1 (iv)

4. NIST SP 800-53 Revision 4 :: AU-12 c

5. CCI-002884: The organization audits nonlocal maintenance and diagnostic sessions' organization-defined audit events.

6. NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 14.9 Enforce Detail Logging for Access or Changes to Sensitive Data<br>Enforce detailed audit logging for access to sensitive data or changes to sensitive data (utilizing tools such as File Integrity Monitoring or Security Information and Event Monitoring). |  |  | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204530
Rule ID: SV-204530r603261_rule
STIG ID: RHEL-07-030500
Severity: CAT II

Vul ID: V-204531
Rule ID: SV-204531r603261_rule
STIG ID: RHEL-07-030510
Severity: CAT II

Vul ID: V-204532
Rule ID: SV-204532r603261_rule
STIG ID: RHEL-07-030520
Severity: CAT II

Vul ID: V-204533
Rule ID: SV-204533r603261_rule
STIG ID: RHEL-07-030530
Severity: CAT II

Vul ID: V-204534
Rule ID: SV-204534r603261_rule
STIG ID: RHEL-07-030540
Severity: CAT II

Vul ID: V-204535
Rule ID: SV-204535r603261_rule
STIG ID: RHEL-07-030550
Severity: CAT II
```

<a id="rec-4-1-3-12"></a>

### 4.1.3.12 Ensure discretionary access control permission modification events are collected (Automated)

*PDF pages 547-551*

> **Derived for automation** (not CIS text): 12 audit rules; STIG RHEL-07-030370

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

  STIG

#### Description

Monitor changes to file permissions, attributes, ownership and group. The parameters in this section track changes for system calls that affect file permissions and attributes. The `chmod` , `fchmod` and `fchmodat` system calls affect the permissions associated with a file. The `chown` , `fchown` , `fchownat` and `lchown` system calls affect owner and group attributes on a file. The `setxattr` , `lsetxattr` , `fsetxattr` (set extended file attributes) and `removexattr` , `lremovexattr` , `fremovexattr` (remove extended file attributes) control extended file attributes. In all cases, an audit record will only be written for non-system user ids (auid >=1000) and will ignore Daemon events (auid = 4294967295). All audit records will be tagged with the identifier "perm_mod."

**Note:** Systems may have been customized to change the default UID_MIN. To confirm the UID_MIN for your system, run the following command:

```
# awk '/^\s*UID_MIN/{print $2}' /etc/login.defs
```

If your systems' UID_MIN is not `1000`, replace `audit>=1000` with `audit>=<UID_MIN for` `your system>` in the Audit and Remediation procedures.

Reloading the auditd config to set active settings may require a system reboot.

#### Rationale

Monitoring for changes in file attributes could alert a system administrator to activity that could indicate intruder activity or policy violation.

#### Audit

On a 32 bit system run the following commands: Run the following command to check the auditd `.rules` files:

```
# grep perm_mod /etc/audit/rules.d/*.rules
```

Verify output matches:

```
-a always,exit -F arch=b32 -S chmod -S fchmod -S fchmodat -F auid>=1000 -F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b32 -S chown -S fchown -S fchownat -S lchown -F auid>=1000 -F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b32 -S setxattr -S lsetxattr -S fsetxattr -S removexattr -S lremovexattr -S fremovexattr -F auid>=1000 -F auid!=4294967295 -k perm_mod
```

Run the following command to check loaded auditd rules:

```
# auditctl -l | grep perm_mod
```

Verify output matches:

```
-a always,exit -F arch=b32 -S chmod,fchmod,fchmodat -F auid>=1000 -F auid!=-1 -F key=perm_mod
-a always,exit -F arch=b32 -S lchown,fchown,chown,fchownat -F auid>=1000 -F auid!=-1 -F key=perm_mod
-a always,exit -F arch=b32 -S setxattr,lsetxattr,fsetxattr,removexattr,lremovexattr,fremovexattr -F auid>=1000 -F auid!=-1 -F key=perm_mod
```

On a 64 bit system run the following commands: Run the following command to check the auditd `.rules` files:

```
# grep perm_mod /etc/audit/rules.d/*.rules
```

Verify output matches:

```
-a always,exit -F arch=b64 -S chmod -S fchmod -S fchmodat -F auid>=1000 -F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b32 -S chmod -S fchmod -S fchmodat -F auid>=1000 -F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b64 -S chown -S fchown -S fchownat -S lchown -F auid>=1000 -F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b32 -S chown -S fchown -S fchownat -S lchown -F auid>=1000 -F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b64 -S setxattr -S lsetxattr -S fsetxattr -S removexattr -S lremovexattr -S fremovexattr -F auid>=1000 -F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b32 -S setxattr -S lsetxattr -S fsetxattr -S removexattr -S lremovexattr -S fremovexattr -F auid>=1000 -F auid!=4294967295 -k perm_mod
```

Run the following command to check loaded auditd rules:

```
# auditctl -l | grep auditctl -l | grep perm_mod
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

For 32 bit systems edit or create a file in the `/etc/audit/rules.d/` directory ending in

```
.rules
```

Example: `vi /etc/audit/rules.d/50-perm_mod.rules` Add the following lines:

```
-a always,exit -F arch=b32 -S chmod -S fchmod -S fchmodat -F auid>=1000 -F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b32 -S chown -S fchown -S fchownat -S lchown -F auid>=1000 -F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b32 -S setxattr -S lsetxattr -S fsetxattr -S removexattr -S lremovexattr -S fremovexattr -F auid>=1000 -F auid!=4294967295 -k perm_mod
```

For 64 bit systems Edit or create a file in the `/etc/audit/rules.d/` directory ending in

```
.rules
```

Example: `vi /etc/audit/rules.d/50-perm_mod.rules` Add the following lines:

```
-a always,exit -F arch=b64 -S chmod -S fchmod -S fchmodat -F auid>=1000 -F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b32 -S chmod -S fchmod -S fchmodat -F auid>=1000 -F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b64 -S chown -S fchown -S fchownat -S lchown -F auid>=1000 -F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b32 -S chown -S fchown -S fchownat -S lchown -F auid>=1000 -F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b64 -S setxattr -S lsetxattr -S fsetxattr -S removexattr -S lremovexattr -S fremovexattr -F auid>=1000 -F auid!=4294967295 -k perm_mod
-a always,exit -F arch=b32 -S setxattr -S lsetxattr -S fsetxattr -S removexattr -S lremovexattr -S fremovexattr -F auid>=1000 -F auid!=4294967295 -k perm_mod
```

#### References

1. CCI: CCI-000126: The organization determines that the organization-defined subset of the auditable events defined in AU-2 are to be audited within the information system.

2. NIST SP 800-53 :: AU-2 d

3. NIST SP 800-53A :: AU-2.1 (v)

4. NIST SP 800-53 Revision 4 :: AU-2 d

5. CCI-000172: The information system generates audit records for the events defined in AU-2 d with the content defined in AU-3.

6. NIST SP 800-53 :: AU-12 c

7. NIST SP 800-53A :: AU-12.1 (iv)

8. NIST SP 800-53 Revision 4 :: AU-12 c

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204517
Rule ID: SV-204517r603261_rule
STIG ID: RHEL-07-030370

Severity: CAT II

Vul ID: V-204518
Rule ID: SV-204518r603261_rule
STIG ID: RHEL-07-030380
Severity: CAT II

Vul ID: V-204519
Rule ID: SV-204519r603261_rule
STIG ID: RHEL-07-030390
Severity: CAT II

Vul ID: V-204520
Rule ID: SV-204520r603261_rule
STIG ID: RHEL-07-030400
Severity: CAT II

Vul ID: V-204521
Rule ID: SV-204521r603261_rule
STIG ID: RHEL-07-030410
Severity: CAT II

Vul ID: V-204522
Rule ID: SV-204522r603261_rule
STIG ID: RHEL-07-030420
Severity: CAT II

Vul ID: V-204523
Rule ID: SV-204523r603261_rule
STIG ID: RHEL-07-030430
Severity: CAT II

Vul ID: V-204524
Rule ID: SV-204524r603261_rule
STIG ID: RHEL-07-030440
Severity: CAT II


Vul ID: V-204525
Rule ID: SV-204525r603261_rule
STIG ID: RHEL-07-030450
Severity: CAT II

Vul ID: V-204526
Rule ID: SV-204526r603261_rule
STIG ID: RHEL-07-030460
Severity: CAT II


Vul ID: V-204527
Rule ID: SV-204527r603261_rule
STIG ID: RHEL-07-030470
Severity: CAT II

Vul ID: V-204528
Rule ID: SV-204528r603261_rule
STIG ID: RHEL-07-030480
Severity: CAT II

Vul ID: V-204529
Rule ID: SV-204529r603261_rule
STIG ID: RHEL-07-030490
Severity: CAT II
```

<a id="rec-4-1-3-13"></a>

### 4.1.3.13 Ensure login and logout events are collected (Automated)

*PDF pages 552-554*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-07-030610

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

  STIG

#### Description

Monitor login and logout events. The parameters below track changes to files associated with login/logout events.

 The file `/var/log/lastlog` maintain records of the last time a user successfully logged in.  The `/var/run/faillock/` directory maintains records of login failures via the `pam_faillock` module.

Note: Reloading the auditd config to set active settings requires the `auditd` service to be restarted, and may require a system reboot.

#### Rationale

Monitoring login/logout events could provide a system administrator with information associated with brute force attacks against user logins.

#### Audit

Run the following commands:

```
# grep logins /etc/audit/rules.d/*.rules
# auditctl -l | grep logins
```

Verify output of both includes:

```
-w /var/log/lastlog -p wa -k logins
-w /var/run/faillock/ -p wa -k logins
```

#### Remediation

Edit or create a file in the `/etc/audit/rules.d/` directory ending in `.rules` Example: `vi /etc/audit/rules.d/50-logins.rules` Add the following lines:

```
-w /var/log/lastlog -p wa -k logins
-w /var/run/faillock/ -p wa -k logins
```

#### References

1. CCI: CCI-000126: The organization determines that the organization-defined subset of the auditable events defined in AU-2 are to be audited within the information system.

2. NIST SP 800-53 :: AU-2 d

3. NIST SP 800-53A :: AU-2.1 (v)

4. NIST SP 800-53 Revision 4 :: AU-2 d

5. CCI-000172: The information system generates audit records for the events defined in AU-2 d with the content defined in AU-3.

6. NIST SP 800-53 :: AU-12 c

7. NIST SP 800-53A :: AU-12.1 (iv)

8. NIST SP 800-53 Revision 4 :: AU-12 c

9. CCI-002884: The organization audits nonlocal maintenance and diagnostic sessions' organization-defined audit events.

10. NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 4.9 Log and Alert on Unsuccessful Administrative Account Login<br>Configure systems to issue a log entry and alert on unsuccessful logins to an administrative account. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 16.13 Alert on Account Login Behavior Deviation<br>Alert when users deviate from normal login behavior, such as time-of-day, workstation location and duration. |  |  | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204540
Rule ID: SV-204540r603261_rule
STIG ID: RHEL-07-030610
Severity: CAT II

Vul ID: V-204541
Rule ID: SV-204541r603261_rule
STIG ID: RHEL-07-030620
Severity: CAT II
```

<a id="rec-4-1-3-14"></a>

### 4.1.3.14 Ensure events that modify user/group information are collected (Automated)

*PDF pages 555-557*

> **Derived for automation** (not CIS text): 5 audit rules; STIG RHEL-07-030870

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

  STIG

#### Description

Record events affecting the `group` , `passwd` (user IDs), `shadow` and `gshadow` (passwords) or `/etc/security/opasswd` (old passwords, based on remember parameter in the PAM configuration) files. The parameters in this section will watch the files to see if they have been opened for write or have had attribute changes (e.g. permissions) and tag them with the identifier "identity" in the audit log file.

Note: Reloading the `auditd` config to set active settings may require a system reboot.

#### Rationale

Unexpected changes to these files could be an indication that the system has been compromised and that an unauthorized user is attempting to hide their activities or compromise additional accounts.

#### Audit

Run the following command to check the auditd `.rules` files:

```
# grep identity /etc/audit/rules.d/*.rules
```

Verify the output matches:

```
-w /etc/group -p wa -k identity
-w /etc/passwd -p wa -k identity
-w /etc/gshadow -p wa -k identity
-w /etc/shadow -p wa -k identity
-w /etc/security/opasswd -p wa -k identity
```

Run the following command to check loaded auditd rules:

```
# auditctl -l | grep identity
```

Verify the output matches:

```
-w /etc/group -p wa -k identity
-w /etc/passwd -p wa -k identity
-w /etc/gshadow -p wa -k identity
-w /etc/shadow -p wa -k identity
-w /etc/security/opasswd -p wa -k identity
```

#### Remediation

Edit or create a file in the `/etc/audit/rules.d/` directory ending in `.rules` Example: `vi /etc/audit/rules.d/50-identity.rules` Add the following lines:

```
-w /etc/group -p wa -k identity
-w /etc/passwd -p wa -k identity
-w /etc/gshadow -p wa -k identity
-w /etc/shadow -p wa -k identity
-w /etc/security/opasswd -p wa -k identity
```

#### References

1. CCI-000018: The information system automatically audits account creation actions

2. NIST SP 800-53 :: AC-2 (4)

3. NIST SP 800-53A :: AC-2 (4).1 (i&ii)

4. NIST SP 800-53 Revision 4 :: AC-2 (4)

5. CCI-000172: The information system generates audit records for the events defined in AU-2 d with the content defined in AU-3

6. NIST SP 800-53 :: AU-12 c

7. NIST SP 800-53A :: AU-12.1 (iv)

8. NIST SP 800-53 Revision 4 :: AU-12 c

9. CCI-001403: The information system automatically audits account modification actions

10. NIST SP 800-53 :: AC-2 (4)

11. NIST SP 800-53A :: AC-2 (4).1 (i&ii)

12. NIST SP 800-53 Revision 4 :: AC-2 (4)

13. CCI-002130: The information system automatically audits account enabling actions

14. NIST SP 800-53 Revision 4 :: AC-2 (4)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 4.8 Log and Alert on Changes to Administrative Group Membership<br>Configure systems to issue a log entry and alert when an account is added to or removed from any group assigned administrative privileges. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204564
Rule ID: SV-204564r603261_rule
STIG ID: RHEL-07-030870
Severity: CAT II

Vul ID: V-204565
Rule ID: SV-204565r603261_rule
STIG ID: RHEL-07-030871
Severity: CAT II

Vul ID: V-204566
Rule ID: SV-204566r603261_rule
STIG ID: RHEL-07-030872
Severity: CAT II

Vul ID: V-204567
Rule ID: SV-204567r603261_rule
STIG ID: RHEL-07-030873
Severity: CAT II

Vul ID: V-204568
Rule ID: SV-204568r744115_rule
STIG ID: RHEL-07-030874
Severity: CAT II
```

<a id="rec-4-1-3-15"></a>

### 4.1.3.15 Ensure all uses of the passwd command are audited. (Automated)

*PDF pages 558-560*

> **Derived for automation** (not CIS text): 1 audit rules; STIG RHEL-07-030630

#### Profile Applicability

  STIG

#### Description

The operating system must audit all uses of the passwd command.

#### Rationale

Reconstruction of harmful events or forensic analysis is not possible if audit records do not contain enough information.

At a minimum, the organization must audit the full-text recording of privileged password commands. The organization must maintain audit trails in sufficient detail to reconstruct events to determine the cause and impact of compromise.

#### Audit

Verify the operating system generates audit records when successful/unsuccessful attempts to use the `passwd` command occur. Check the file system rule in `/etc/audit/audit.rules` with the following command:

```
# grep -i /usr/bin/passwd /etc/audit/audit.rules

-a always,exit -F path=/usr/bin/passwd -F auid>=1000 -F auid!=4294967295 -k privileged-passwd
```

If the command does not return any output, refer to the remediation procedure below.

#### Remediation

Configure the operating system to generate audit records when successful/unsuccessful attempts to use the `passwd` command occur. Add or update the following rule in `/etc/audit/rules.d/audit.rules`: Example: `vim /etc/audit/rules.d/audit.rules` Add, update or uncomment this line below

```
-a always,exit -F path=/usr/bin/passwd -F auid>=1000 -F auid!=4294967295 -k privileged-passwd
```

The audit daemon must be restarted for the changes to take effect.

```
# service auditd restart
```

#### References

1. CCI: CCI-000135: The information system generates audit records containing the organization-defined additional, more detailed information that is to be included in the audit records.

2. NIST SP 800-53 :: AU-3 (1)

3. NIST SP 800-53A :: AU-3 (1).1 (ii)

4. NIST SP 800-53 Revision 4 :: AU-3 (1)

5. CCI-000172: The information system generates audit records for the events defined in AU-2 d with the content defined in AU-3.

6. NIST SP 800-53 :: AU-12 c

7. NIST SP 800-53A :: AU-12.1 (iv)

8. NIST SP 800-53 Revision 4 :: AU-12 c

9. CCI-002884: The organization audits nonlocal maintenance and diagnostic sessions' organization-defined audit events.

10. NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204542
Rule ID: SV-204542r603261_rule
STIG ID: RHEL-07-030630
Severity: CAT II
```

<a id="rec-4-1-3-16"></a>

### 4.1.3.16 Ensure auditing of the unix_chkpwd command (Automated)

*PDF pages 561-563*

> **Derived for automation** (not CIS text): 1 audit rules; STIG RHEL-07-030640

#### Profile Applicability

  STIG

#### Description

The operating system must audit all uses of the unix_chkpwd command.

#### Rationale

Reconstruction of harmful events or forensic analysis is not possible if audit records do not contain enough information.

At a minimum, the organization must audit the full-text recording of privileged password commands. The organization must maintain audit trails in sufficient detail to reconstruct events to determine the cause and impact of compromise.

#### Audit

Verify the operating system generates audit records when successful/unsuccessful attempts to use the `unix_chkpwd` command occur. Check the file system rule in `/etc/audit/audit.rules` with the following command:

```
# grep -iw /usr/sbin/unix_chkpwd /etc/audit/audit.rules

-a always,exit -F path=/usr/sbin/unix_chkpwd -F auid>=1000 -F auid!=4294967295 -k privileged-passwd
```

If the command does not return any output, refer to the remediation procedure below.

#### Remediation

Configure the operating system to generate audit records when successful/unsuccessful attempts to use the `unix_chkpwd` command occur. Add or update the following rule in `/etc/audit/rules.d/audit.rules`: Example: `vim /etc/audit/rules.d/audit.rules` Add, uncomment or update this line:

```
-a always,exit -F path=/usr/sbin/unix_chkpwd -F auid>=1000 -F auid!=4294967295 -k privileged-passwd
```

The audit daemon must be restarted for the changes to take effect.

```
# service auditd restart
```

#### References

1. CCI: CCI-000135: The information system generates audit records containing the organization-defined additional, more detailed information that is to be included in the audit records.

2. NIST SP 800-53 :: AU-3 (1)

3. NIST SP 800-53A :: AU-3 (1).1 (ii)

4. NIST SP 800-53 Revision 4 :: AU-3 (1)

5. CCI-000172: The information system generates audit records for the events defined in AU-2 d with the content defined in AU-3.

6. NIST SP 800-53 :: AU-12 c

7. NIST SP 800-53A :: AU-12.1 (iv)

8. NIST SP 800-53 Revision 4 :: AU-12 c

9. CCI-002884: The organization audits nonlocal maintenance and diagnostic sessions' organization-defined audit events.

10. NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204543
Rule ID: SV-204543r603261_rule
STIG ID: RHEL-07-030640
Severity: CAT I
```

<a id="rec-4-1-3-17"></a>

### 4.1.3.17 Ensure audit of the gpasswd command (Automated)

*PDF pages 564-566*

> **Derived for automation** (not CIS text): 1 audit rules; STIG RHEL-07-030650

#### Profile Applicability

  STIG

#### Description

The operating system must audit all uses of the gpasswd command.

#### Rationale

Reconstruction of harmful events or forensic analysis is not possible if audit records do not contain enough information.

At a minimum, the organization must audit the full-text recording of privileged password commands. The organization must maintain audit trails in sufficient detail to reconstruct events to determine the cause and impact of compromise.

#### Audit

Verify the operating system generates audit records when successful/unsuccessful attempts to use the `gpasswd` command occur. Check the file system rule in `/etc/audit/audit.rules` with the following command:

```
# grep -i /usr/bin/gpasswd /etc/audit/audit.rules

-a always,exit -F path=/usr/bin/gpasswd -F auid>=1000 -F auid!=4294967295 -k privileged-passwd
```

If the command does not return any output, refer to the remediation procedure below.

#### Remediation

Configure the operating system to generate audit records when successful/unsuccessful attempts to use the `gpasswd` command occur. Add or update the following rule in `/etc/audit/rules.d/audit.rules`: Example: `vim /etc/audit/rules.d/audit.rules` Add, uncomment or update the following line:

```
-a always,exit -F path=/usr/bin/gpasswd -F auid>=1000 -F auid!=4294967295 -k privileged-passwd
```

The audit daemon must be restarted for the changes to take effect.

```
# service auditd restart
```

#### References

1. CCI: CCI-000135: The information system generates audit records containing the organization-defined additional, more detailed information that is to be included in the audit records.

2. NIST SP 800-53 :: AU-3 (1)

3. NIST SP 800-53A :: AU-3 (1).1 (ii)

4. NIST SP 800-53 Revision 4 :: AU-3 (1)

5. CCI-000172: The information system generates audit records for the events defined in AU-2 d with the content defined in AU-3.

6. NIST SP 800-53 :: AU-12 c

7. NIST SP 800-53A :: AU-12.1 (iv)

8. NIST SP 800-53 Revision 4 :: AU-12 c

9. CCI-002884: The organization audits nonlocal maintenance and diagnostic sessions' organization-defined audit events.

10. NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204544
Rule ID: SV-204544r603261_rule
STIG ID: RHEL-07-030650
Severity: CAT II
```

<a id="rec-4-1-3-18"></a>

### 4.1.3.18 Ensure audit all uses of chage (Automated)

*PDF pages 567-569*

> **Derived for automation** (not CIS text): 1 audit rules; STIG RHEL-07-030660

#### Profile Applicability

  STIG

#### Description

The operating system must audit all uses of the chage command.

#### Rationale

Reconstruction of harmful events or forensic analysis is not possible if audit records do not contain enough information.

At a minimum, the organization must audit the full-text recording of privileged password commands. The organization must maintain audit trails in sufficient detail to reconstruct events to determine the cause and impact of compromise.

#### Audit

Verify the operating system generates audit records when successful/unsuccessful attempts to use the `chage` command occur. Check the file system rule in `/etc/audit/audit.rules` with the following command:

```
# grep -i /usr/bin/chage /etc/audit/audit.rules

-a always,exit -F path=/usr/bin/chage -F auid>=1000 -F auid!=4294967295 -k privileged-passwd
```

If the command does not return any output, refer to the remediation procedure below.

#### Remediation

Configure the operating system to generate audit records when successful/unsuccessful attempts to use the `chage` command occur. Add or update the following rule in `/etc/audit/rules.d/audit.rules`: Example: `vim /etc/audit/rules.d/audit.rules` Add, uncomment or update the line:

```
-a always,exit -F path=/usr/bin/chage -F auid>=1000 -F auid!=4294967295 -k privileged-passwd
```

The audit daemon must be restarted for the changes to take effect.

```
# service auditd restart
```

#### References

1. CCI: CCI-000135: The information system generates audit records containing the organization-defined additional, more detailed information that is to be included in the audit records.

2. NIST SP 800-53 :: AU-3 (1)

3. NIST SP 800-53A :: AU-3 (1).1 (ii)

4. NIST SP 800-53 Revision 4 :: AU-3 (1)

5. CCI-000172: The information system generates audit records for the events defined in AU-2 d with the content defined in AU-3.

6. NIST SP 800-53 :: AU-12 c

7. NIST SP 800-53A :: AU-12.1 (iv)

8. NIST SP 800-53 Revision 4 :: AU-12 c

9. CCI-002884: The organization audits nonlocal maintenance and diagnostic sessions' organization-defined audit events.

10. NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204545
Rule ID: SV-204545r603261_rule
STIG ID: RHEL-07-030660
Severity: CAT II
```

<a id="rec-4-1-3-19"></a>

### 4.1.3.19 Ensure audit all uses of the chsh command. (Automated)

*PDF pages 570-572*

> **Derived for automation** (not CIS text): 1 audit rules; STIG RHEL-07-030720

#### Profile Applicability

  STIG

#### Description

The operating system must audit all uses of the chsh command.

#### Rationale

Reconstruction of harmful events or forensic analysis is not possible if audit records do not contain enough information.

At a minimum, the organization must audit the full-text recording of privileged access commands. The organization must maintain audit trails in sufficient detail to reconstruct events to determine the cause and impact of compromise.

#### Audit

Verify the operating system generates audit records when successful/unsuccessful attempts to use the `chsh` command occur. Check that the following system call is being audited by performing the following command to check the file system rules in `/etc/audit/audit.rules`:

```
# grep -i /usr/bin/chsh /etc/audit/audit.rules

-a always,exit -F path=/usr/bin/chsh -F auid>=1000 -F auid!=4294967295 -k privileged-priv_change
```

If the command does not return any output, refer to the remediation procedure below.

#### Remediation

Configure the operating system to generate audit records when successful/unsuccessful attempts to use the `chsh` command occur. Add or update the following rule in `/etc/audit/rules.d/audit.rules`: Example: `vim /etc/audit/rules.d/audit.rules` Add, uncomment or update the following line:

```
-a always,exit -F path=/usr/bin/chsh -F auid>=1000 -F auid!=4294967295 -k privileged-priv_change
```

The audit daemon must be restarted for the changes to take effect.

```
# service auditd restart
```

#### References

1. CCI: CCI-000130: The information system generates audit records containing information that establishes what type of event occurred.

2. NIST SP 800-53 :: AU-3

3. NIST SP 800-53A :: AU-3.1

4. NIST SP 800-53 Revision 4 :: AU-3

5. CCI-000135: The information system generates audit records containing the organization-defined additional, more detailed information that is to be included in the audit records.

6. NIST SP 800-53 :: AU-3 (1)

7. NIST SP 800-53A :: AU-3 (1).1 (ii)

8. NIST SP 800-53 Revision 4 :: AU-3 (1)

9. CCI-000172: The information system generates audit records for the events defined in AU-2 d with the content defined in AU-3.

10. NIST SP 800-53 :: AU-12 c

11. NIST SP 800-53A :: AU-12.1 (iv)

12. NIST SP 800-53 Revision 4 :: AU-12 c

13. CCI-002884: The organization audits nonlocal maintenance and diagnostic sessions' organization-defined audit events.

14. NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204551
Rule ID: SV-204551r603261_rule
STIG ID: RHEL-07-030720
Severity: CAT II
```

<a id="rec-4-1-3-20"></a>

### 4.1.3.20 Ensure audit the umount command (Automated)

*PDF pages 573-575*

> **Derived for automation** (not CIS text): 1 audit rules; STIG RHEL-07-030750

#### Profile Applicability

  STIG

#### Description

The operating system must audit all uses of the umount command.

#### Rationale

Reconstruction of harmful events or forensic analysis is not possible if audit records do not contain enough information.

At a minimum, the organization must audit the full-text recording of privileged mount commands. The organization must maintain audit trails in sufficient detail to reconstruct events to determine the cause and impact of compromise.

#### Audit

Verify the operating system generates audit records when successful/unsuccessful attempts to use the `umount` command occur. Check that the following system call is being audited by performing the following series of commands to check the file system rules in `/etc/audit/audit.rules`:

```
# grep -iw "/usr/bin/umount" /etc/audit/audit.rules

-a always,exit -F path=/usr/bin/umount -F auid>=1000 -F auid!=4294967295 -k privileged-mount
```

If the command does not return any output, refer to the remediation procedure below.

#### Remediation

Configure the operating system to generate audit records when successful/unsuccessful attempts to use the `umount` command occur. Add or update the following rule in `/etc/audit/rules.d/audit.rules`: Example: `vim /etc/audit/rules.d/audit.rules` Add, uncomment or update the following line:

```
-a always,exit -F path=/usr/bin/umount -F auid>=1000 -F auid!=4294967295 -k privileged-mount
```

The audit daemon must be restarted for the changes to take effect.

```
# service auditd restart
```

#### References

1. CCI: CCI-000135: The information system generates audit records containing the organization-defined additional, more detailed information that is to be included in the audit records.

2. NIST SP 800-53 :: AU-3 (1)

3. NIST SP 800-53A :: AU-3 (1).1 (ii)

4. NIST SP 800-53 Revision 4 :: AU-3 (1)

5. CCI-002884: The organization audits nonlocal maintenance and diagnostic sessions' organization-defined audit events.

6. NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204553
Rule ID: SV-204553r603261_rule
STIG ID: RHEL-07-030750
Severity: CAT II
```

<a id="rec-4-1-3-21"></a>

### 4.1.3.21 Ensure audit of postdrop command (Automated)

*PDF pages 576-578*

> **Derived for automation** (not CIS text): 1 audit rules; STIG RHEL-07-030760

#### Profile Applicability

  STIG

#### Description

The operating system must audit all uses of the postdrop command.

#### Rationale

Reconstruction of harmful events or forensic analysis is not possible if audit records do not contain enough information.

At a minimum, the organization must audit the full-text recording of privileged postfix commands. The organization must maintain audit trails in sufficient detail to reconstruct events to determine the cause and impact of compromise.

#### Audit

Verify the operating system generates audit records when successful/unsuccessful attempts to use the `postdrop` command occur. Check that the following system call is being audited by performing the following command to check the file system rules in `/etc/audit/audit.rules`:

```
# grep -iw /usr/sbin/postdrop /etc/audit/audit.rules

-a always,exit -F path=/usr/sbin/postdrop -F auid>=1000 -F auid!=4294967295 -k privileged-postfix
```

If the command does not return any output, refer to the remediation procedure below.

#### Remediation

Configure the operating system to generate audit records when successful/unsuccessful attempts to use the `postdrop` command occur. Add or update the following rule in `/etc/audit/rules.d/audit.rules`: Example: `vim /etc/audit/rules.d/audit.rules` Add, uncomment or update the following line:

```
-a always,exit -F path=/usr/sbin/postdrop -F auid>=1000 -F auid!=4294967295 -k privileged-postfix
```

The audit daemon must be restarted for the changes to take effect.

```
# service auditd restart
```

#### References

1. CCI: CCI-000135: The information system generates audit records containing the organization-defined additional, more detailed information that is to be included in the audit records.

2. NIST SP 800-53 :: AU-3 (1)

3. NIST SP 800-53A :: AU-3 (1).1 (ii)

4. NIST SP 800-53 Revision 4 :: AU-3 (1)

5. CCI-002884: The organization audits nonlocal maintenance and diagnostic sessions' organization-defined audit events.

6. NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204554
Rule ID: SV-204554r603261_rule
STIG ID: RHEL-07-030760
Severity: CAT II
```

<a id="rec-4-1-3-22"></a>

### 4.1.3.22 Ensure audit of postqueue command. (Automated)

*PDF pages 579-581*

> **Derived for automation** (not CIS text): 1 audit rules; STIG RHEL-07-030770

#### Profile Applicability

  STIG

#### Description

The operating system must audit all uses of the postqueue command.

#### Rationale

Reconstruction of harmful events or forensic analysis is not possible if audit records do not contain enough information.

At a minimum, the organization must audit the full-text recording of privileged postfix commands. The organization must maintain audit trails in sufficient detail to reconstruct events to determine the cause and impact of compromise.

#### Audit

Verify the operating system generates audit records when successful/unsuccessful attempts to use the `postqueue` command occur. Check that the following system call is being audited by performing the following command to check the file system rules in `/etc/audit/audit.rules`:

```
# grep -iw /usr/sbin/postqueue /etc/audit/audit.rules

-a always,exit -F path=/usr/sbin/postqueue -F auid>=1000 -F auid!=4294967295 -k privileged-postfix
```

If the command does not return any output, refer to the remediation procedure below.

#### Remediation

Configure the operating system to generate audit records when successful/unsuccessful attempts to use the `postqueue` command occur. Add or update the following rule in /etc/audit/rules.d/audit.rules`: Example: `vim /etc/audit/rules.d/audit.rules` Add, uncomment or update the following line:

```
-a always,exit -F path=/usr/sbin/postqueue -F auid>=1000 -F auid!=4294967295 -k privileged-postfix
```

The audit daemon must be restarted for the changes to take effect.

```
# service auditd restart
```

#### References

1. CCI: CCI-000135: The information system generates audit records containing the organization-defined additional, more detailed information that is to be included in the audit records.

2. NIST SP 800-53 :: AU-3 (1)

3. NIST SP 800-53A :: AU-3 (1).1 (ii)

4. NIST SP 800-53 Revision 4 :: AU-3 (1)

5. CCI-002884: The organization audits nonlocal maintenance and diagnostic sessions' organization-defined audit events.

6. NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204555
Rule ID: SV-204555r603261_rule
STIG ID: RHEL-07-030770
Severity: CAT II
```

<a id="rec-4-1-3-23"></a>

### 4.1.3.23 Ensure audit ssh-keysign command. (Automated)

*PDF pages 582-584*

> **Derived for automation** (not CIS text): 1 audit rules; STIG RHEL-07-030780

#### Profile Applicability

  STIG

#### Description

The operating system must audit all uses of the ssh-keysign command.

#### Rationale

Reconstruction of harmful events or forensic analysis is not possible if audit records do not contain enough information.

At a minimum, the organization must audit the full-text recording of privileged ssh commands. The organization must maintain audit trails in sufficient detail to reconstruct events to determine the cause and impact of compromise.

#### Audit

Verify the operating system generates audit records when successful/unsuccessful attempts to use the `ssh-keysign` command occur. Check that the following system call is being audited by performing the following command to check the file system rules in `/etc/audit/audit.rules`:

```
# grep -iw /usr/libexec/openssh/ssh-keysign /etc/audit/audit.rules

-a always,exit -F path=/usr/libexec/openssh/ssh-keysign -F auid>=1000 -F auid!=4294967295 -k privileged-ssh
```

If the command does not return any output, refer to the remediation procedure below.

#### Remediation

Configure the operating system to generate audit records when successful/unsuccessful attempts to use the `ssh-keysign` command occur. Add or update the following rule in `/etc/audit/rules.d/audit.rules`: Example: `vim /etc/audit/rules.d/audit.rules` Add, uncomment or update the following line:

```
-a always,exit -F path=/usr/libexec/openssh/ssh-keysign -F auid>=1000 -F auid!=4294967295 -k privileged-ssh
```

The audit daemon must be restarted for the changes to take effect.

```
# service auditd restart
```

#### References

1. CCI-000135: The information system generates audit records containing the organization-defined additional, more detailed information that is to be included in the audit records.

2. NIST SP 800-53 :: AU-3 (1)

3. NIST SP 800-53A :: AU-3 (1).1 (ii)

4. NIST SP 800-53 Revision 4 :: AU-3 (1)

5. CCI-000172: The information system generates audit records for the events defined in AU-2 d with the content defined in AU-3.

6. NIST SP 800-53 :: AU-12 c

7. NIST SP 800-53A :: AU-12.1 (iv)

8. NIST SP 800-53 Revision 4 :: AU-12 c

9. CCI-002884: The organization audits nonlocal maintenance and diagnostic sessions' organization-defined audit events.

10. NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204556
Rule ID: SV-204556r603261_rule
STIG ID: RHEL-07-030780
Severity: CAT II
```

<a id="rec-4-1-3-24"></a>

### 4.1.3.24 Ensure audit of crontab command (Automated)

*PDF pages 585-587*

> **Derived for automation** (not CIS text): 1 audit rules; STIG RHEL-07-030800

#### Profile Applicability

  STIG

#### Description

The operating system must audit all uses of the crontab command.

#### Rationale

Reconstruction of harmful events or forensic analysis is not possible if audit records do not contain enough information.

At a minimum, the organization must audit the full-text recording of privileged commands. The organization must maintain audit trails in sufficient detail to reconstruct events to determine the cause and impact of compromise.

#### Audit

Verify the operating system generates audit records when successful/unsuccessful attempts to use the `crontab` command occur. Check that the following system call is being audited by performing the following command to check the file system rules in `/etc/audit/audit.rules`:

```
# grep -iw /usr/bin/crontab /etc/audit/audit.rules

-a always,exit -F path=/usr/bin/crontab -F auid>=1000 -F auid!=4294967295 -k privileged-cron
```

If the command does not return any output, refer to the remediation procedure below.

#### Remediation

Configure the operating system to generate audit records when successful/unsuccessful attempts to use the `crontab` command occur. Add or update the following rule in `/etc/audit/rules.d/audit.rules`: Example: `vim /etc/audit/rules.d/audit.rules` Add, uncomment or update the following line:

```
-a always,exit -F path=/usr/bin/crontab -F auid>=1000 -F auid!=4294967295 -k privileged-cron
```

The audit daemon must be restarted for the changes to take effect.

```
# service auditd restart
```

#### References

1. CCI-000135: The information system generates audit records containing the organization-defined additional, more detailed information that is to be included in the audit records.

2. NIST SP 800-53 :: AU-3 (1)

3. NIST SP 800-53A :: AU-3 (1).1 (ii)

4. NIST SP 800-53 Revision 4 :: AU-3 (1)

5. CCI-000172: The information system generates audit records for the events defined in AU-2 d with the content defined in AU-3.

6. NIST SP 800-53 :: AU-12 c

7. NIST SP 800-53A :: AU-12.1 (iv)

8. NIST SP 800-53 Revision 4 :: AU-12 c

9. CCI-002884: The organization audits nonlocal maintenance and diagnostic sessions' organization-defined audit events.

10. NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204557
Rule ID: SV-204557r603261_rule
STIG ID: RHEL-07-030800
Severity: CAT II
```

<a id="rec-4-1-3-25"></a>

### 4.1.3.25 Ensure audit of kmod command (Automated)

*PDF pages 588-589*

> **Derived for automation** (not CIS text): 1 audit rules; STIG RHEL-07-030840

#### Profile Applicability

  STIG

#### Description

The operating system must audit all uses of the kmod command.

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the operating system generates audit records when successful/unsuccessful attempts to use the `kmod` command occur. Check the auditing rules in `/etc/audit/audit.rules` with the following command:

```
# grep -iw kmod /etc/audit/audit.rules

-w /usr/bin/kmod -p x -F auid!=4294967295 -k module-change
```

If the command does not return any output, refer to the remediation procedure below.

#### Remediation

Configure the operating system to generate audit records when successful/unsuccessful attempts to use the `kmod` command occur. Add or update the following rule in `/etc/audit/rules.d/audit.rules`: Example: `vim /etc/audit/rules.d/audit.rules` Add, uncomment or update the following line:

```
-w /usr/bin/kmod -p x -F auid!=4294967295 -k module-change
```

The audit daemon must be restarted for the changes to take effect.

```
# service auditd restart
```

#### References

1. CCI-000172: The information system generates audit records for the events defined in AU-2 d with the content defined in AU-3

2. NIST SP 800-53 :: AU-12 c

3. NIST SP 800-53A :: AU-12.1 (iv)

4. NIST SP 800-53 Revision 4 :: AU-12 c

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204563
Rule ID: SV-204563r603261_rule
STIG ID: RHEL-07-030840
Severity: CAT II
```

<a id="rec-4-1-3-26"></a>

### 4.1.3.26 Ensure audit of the rmdir syscall (Automated)

*PDF pages 590-592*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-07-030900

#### Profile Applicability

  STIG

#### Description

The operating system must audit all uses of the rmdir syscall.

#### Rationale

If the system is not configured to audit certain activities and write them to an audit log, it is more difficult to detect and track system compromises and damages incurred during a system compromise.

#### Audit

Verify the operating system generates audit records when successful/unsuccessful attempts to use the `rmdir` syscall occur. Check the file system rules in `/etc/audit/audit.rules` with the following commands: Note: The output lines of the command are duplicated to cover both 32-bit and 64-bit architectures. Only the lines appropriate for the system architecture must be present.

```
# grep -iw rmdir /etc/audit/audit.rules

-a always,exit -F arch=b32 -S rmdir -F auid>=1000 -F auid!=4294967295 -k delete
-a always,exit -F arch=b64 -S rmdir -F auid>=1000 -F auid!=4294967295 -k delete
```

If there are no audit rules defined for the `rmdir` syscall, refer to the remediation procedure below.

#### Remediation

Configure the operating system to generate audit records when successful/unsuccessful attempts to use the `rmdir` syscall occur. Add the following rules in `/etc/audit/rules.d/audit.rules`: Note: The rules are duplicated to cover both 32-bit and 64-bit architectures. Only the lines appropriate for the system architecture must be configured. Example: `vim /etc/audit/rules.d/audit.rules` Add, uncomment or update the following line that fits your system architecture:

```
-a always,exit -F arch=b32 -S rmdir -F auid>=1000 -F auid!=4294967295 -k delete

-a always,exit -F arch=b64 -S rmdir -F auid>=1000 -F auid!=4294967295 -k delete
```

The audit daemon must be restarted for the changes to take effect.

```
# service auditd restart
```

#### References

1. CCI-000172: The information system generates audit records for the events defined in AU-2 d with the content defined in AU-3

2. NIST SP 800-53 :: AU-12 c

3. NIST SP 800-53A :: AU-12.1 (iv)

4. NIST SP 800-53 Revision 4 :: AU-12 c

5. CCI-002884: The organization audits nonlocal maintenance and diagnostic sessions' organization-defined audit events

6. NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204571
Rule ID: SV-204571r603261_rule
STIG ID: RHEL-07-030900
Severity: CAT II
```

<a id="rec-4-1-3-27"></a>

### 4.1.3.27 Ensure audit of unlink syscall (Automated)

*PDF pages 593-595*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-07-030910

#### Profile Applicability

  STIG

#### Description

The operating system must audit all uses of the unlink syscall.

#### Rationale

If the system is not configured to audit certain activities and write them to an audit log, it is more difficult to detect and track system compromises and damages incurred during a system compromise.

#### Audit

Verify the operating system generates audit records when successful/unsuccessful attempts to use the `unlink` syscall occur. Check the file system rules in `/etc/audit/audit.rules` with the following commands: Note: The output lines of the command are duplicated to cover both 32-bit and 64-bit architectures. Only the lines appropriate for the system architecture must be present.

```
# grep -iw unlink /etc/audit/audit.rules

-a always,exit -F arch=b32 -S unlink -F auid>=1000 -F auid!=4294967295 -k delete
-a always,exit -F arch=b64 -S unlink -F auid>=1000 -F auid!=4294967295 -k delete
```

If there are no audit rules defined for the `unlink` syscall, refer to the remediation procedure below.

#### Remediation

Configure the operating system to generate audit records when successful/unsuccessful attempts to use the `unlink` syscall occur. Add the following rules in `/etc/audit/rules.d/audit.rules`: Example: `vim /etc/audit/rules.d/audit.rules` Add, uncomment or update the following line depending on your system architecture: Note: The rules are duplicated to cover both 32-bit and 64-bit architectures. Only the lines appropriate for the system architecture must be configured.

```
-a always,exit -F arch=b32 -S unlink -F auid>=1000 -F auid!=4294967295 -k delete

-a always,exit -F arch=b64 -S unlink -F auid>=1000 -F auid!=4294967295 -k delete
```

The audit daemon must be restarted for the changes to take effect.

```
# service auditd restart
```

#### References

1. CCI-000172: The information system generates audit records for the events defined in AU-2 d with the content defined in AU-3

2. NIST SP 800-53 :: AU-12 c

3. NIST SP 800-53A :: AU-12.1 (iv)

4. NIST SP 800-53 Revision 4 :: AU-12 c

5. CCI-002884: The organization audits nonlocal maintenance and diagnostic sessions' organization-defined audit events

6. NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204572
Rule ID: SV-204572r603261_rule
STIG ID: RHEL-07-030910
Severity: CAT II
```

<a id="rec-4-1-3-28"></a>

### 4.1.3.28 Ensure audit unlinkat syscall (Automated)

*PDF pages 596-598*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-07-030920

#### Profile Applicability

  STIG

#### Description

The operating system must audit all uses of the unlinkat syscall.

#### Rationale

If the system is not configured to audit certain activities and write them to an audit log, it is more difficult to detect and track system compromises and damages incurred during a system compromise.

#### Audit

Verify the operating system generates audit records when successful/unsuccessful attempts to use the `unlinkat` syscall occur. Check the file system rules in `/etc/audit/audit.rules` with the following commands: Note: The output lines of the command are duplicated to cover both 32-bit and 64-bit architectures. Only the lines appropriate for the system architecture must be present.

```
# grep -iw unlinkat /etc/audit/audit.rules

-a always,exit -F arch=b32 -S unlinkat -F auid>=1000 -F auid!=4294967295 -k delete
-a always,exit -F arch=b64 -S unlinkat -F auid>=1000 -F auid!=4294967295 -k delete
```

If there are no audit rules defined for the `unlinkat` syscall, refer to the remediation procedure below.

#### Remediation

Configure the operating system to generate audit records when successful/unsuccessful attempts to use the `unlinkat` syscall occur. Add the following rules in `/etc/audit/rules.d/audit.rules`: Example: `vim /etc/audit/rules.d/audit.rules` Add, uncomment, update the following line for the appropriate system architecture. Note: The rules are duplicated to cover both 32-bit and 64-bit architectures. Only the lines appropriate for the system architecture must be configured.

```
-a always,exit -F arch=b32 -S unlinkat -F auid>=1000 -F auid!=4294967295 -k delete

-a always,exit -F arch=b64 -S unlinkat -F auid>=1000 -F auid!=4294967295 -k delete
```

The audit daemon must be restarted for the changes to take effect.

```
# service auditd restart
```

#### References

1. CCI-000172: The information system generates audit records for the events defined in AU-2 d with the content defined in AU-3

2. NIST SP 800-53 :: AU-12 c

3. NIST SP 800-53A :: AU-12.1 (iv)

4. NIST SP 800-53 Revision 4 :: AU-12 c

5. CCI-002884: The organization audits nonlocal maintenance and diagnostic sessions' organization-defined audit events

6. NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204573
Rule ID: SV-204573r603261_rule
STIG ID: RHEL-07-030920
Severity: CAT II
```

<a id="rec-4-1-3-29"></a>

### 4.1.3.29 Ensure audit pam_timestamp_check command (Automated)

*PDF pages 599-600*

> **Derived for automation** (not CIS text): 1 audit rules; STIG RHEL-07-030810

#### Profile Applicability

  STIG

#### Description

The operating system must audit all uses of the pam_timestamp_check command.

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

#### Audit

Verify the operating system generates audit records when successful/unsuccessful attempts to use the `pam_timestamp_check` command occur. Check the auditing rules in `/etc/audit/audit.rules` with the following command:

```
# grep -iw "/usr/sbin/pam_timestamp_check" /etc/audit/audit.rules

-a always,exit -F path=/usr/sbin/pam_timestamp_check -F auid>=1000 -F auid!=4294967295 -k privileged-pam
```

If the command does not return any output, refer to the remediation procedure below.

#### Remediation

Configure the operating system to generate audit records when successful/unsuccessful attempts to use the `pam_timestamp_check` command occur. Add or update the following rule in `/etc/audit/rules.d/audit.rules`: Example: `vim /etc/audit/rules.d/audit.rules` Add, uncomment or update the following line:

```
-a always,exit -F path=/usr/sbin/pam_timestamp_check -F auid>=1000 -F auid!=4294967295 -k privileged-pam
```

The audit daemon must be restarted for the changes to take effect.

```
# service auditd restart
```

#### References

1. CCI-000172: The information system generates audit records for the events defined in AU-2 d with the content defined in AU-3.

2. NIST SP 800-53 :: AU-12 c

3. NIST SP 800-53A :: AU-12.1 (iv)

4. NIST SP 800-53 Revision 4 :: AU-12 c

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204558
Rule ID: SV-204558r603261_rule
STIG ID: RHEL-07-030810
Severity: CAT II
```

<a id="rec-4-1-3-30"></a>

### 4.1.3.30 Ensure audit of the finit_module syscall (Automated)

*PDF pages 601-603*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-07-030821

#### Profile Applicability

  STIG

#### Description

The operating system must audit all uses of the finit_module syscall.

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the operating system generates audit records when successful/unsuccessful attempts to use the `finit_module` syscall occur. Check the auditing rules in `/etc/audit/audit.rules` with the following command: Note: The output lines of the command are duplicated to cover both 32-bit and 64-bit architectures. Only the line appropriate for the system architecture must be present.

```
# grep -iw finit_module /etc/audit/audit.rules

-a always,exit -F arch=b32 -S finit_module -k module-change
-a always,exit -F arch=b64 -S finit_module -k module-change
```

If there are no audit rules defined for `finit_module`, refer to the remediation below.

#### Remediation

Configure the operating system to generate audit records when successful/unsuccessful attempts to use the `finit_module` syscall occur. Add or update the following rules in `/etc/audit/rules.d/audit.rules`: Example: `vim /etc/audit/rules.d/audit.rules` Note: The rules are duplicated to cover both 32-bit and 64-bit architectures. Only the lines appropriate for the system architecture must be configured. Add, uncomment or update the following line for the appropriate architecture:

```
-a always,exit -F arch=b32 -S finit_module -k module-change

-a always,exit -F arch=b64 -S finit_module -k module-change
```

The audit daemon must be restarted for the changes to take effect.

```
# service auditd restart
```

#### References

1. CCI-000172: The information system generates audit records for the events defined in AU-2 d with the content defined in AU-3

2. NIST SP 800-53 :: AU-12 c

3. NIST SP 800-53A :: AU-12.1 (iv)

4. NIST SP 800-53 Revision 4 :: AU-12 c

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204561
Rule ID: SV-204561r603261_rule
STIG ID: RHEL-07-030821
Severity: CAT II
```

<a id="rec-4-1-3-31"></a>

### 4.1.3.31 Ensure audit of the create_module syscall (Automated)

*PDF pages 604-606*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-07-030819

#### Profile Applicability

  STIG

#### Description

The operating system must audit all uses of the create_module syscall.

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the operating system generates audit records when successful/unsuccessful attempts to use the `create_module` syscall occur. Check the auditing rules in `/etc/audit/audit.rules` with the following command: Note: The output lines of the command are duplicated to cover both 32-bit and 64-bit architectures. Only the line appropriate for the system architecture must be present.

```
# grep -iw create_module /etc/audit/audit.rules

-a always,exit -F arch=b32 -S create_module -k module-change
-a always,exit -F arch=b64 -S create_module -k module-change
```

If there are no audit rules defined for `create_module`, refer to the remediation procedure below.

#### Remediation

Configure the operating system to generate audit records when successful/unsuccessful attempts to use the `create_module` syscall occur. Add or update the following rules in `/etc/audit/rules.d/audit.rules`: Example: `vim /etc/audit/rules.d/audit.rules` Note: The rules are duplicated to cover both 32-bit and 64-bit architectures. Only the lines appropriate for the system architecture must be configured. Add, uncomment or update the following line appropriate for the architecture you are running.

```
-a always,exit -F arch=b32 -S create_module -k module-change

-a always,exit -F arch=b64 -S create_module -k module-change
```

The audit daemon must be restarted for the changes to take effect.

```
# service auditd restart
```

#### References

1. CCI-000172: The information system generates audit records for the events defined in AU-2 d with the content defined in AU-3.

2. NIST SP 800-53 :: AU-12 c

3. NIST SP 800-53A :: AU-12.1 (iv)

4. NIST SP 800-53 Revision 4 :: AU-12 c

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204559
Rule ID: SV-204559r603261_rule
STIG ID: RHEL-07-030819
Severity: CAT II
```

<a id="rec-4-1-3-32"></a>

### 4.1.3.32 Ensure auditing of all privileged functions (Automated)

*PDF pages 607-608*

> **Derived for automation** (not CIS text): 4 audit rules; STIG RHEL-07-030360

#### Profile Applicability

  STIG

#### Description

The operating system must audit all executions of privileged functions.

#### Rationale

Misuse of privileged functions, either intentionally or unintentionally by authorized users, or by unauthorized external entities that have compromised information system accounts, is a serious and ongoing concern and can have significant adverse impacts on organizations. Auditing the use of privileged functions is one way to detect such misuse and identify the risk from insider threats and the advanced persistent threat.

#### Audit

Verify the operating system audits the execution of privileged functions using the following command: Note: The output lines of the command are duplicated to cover both 32-bit and 64-bit architectures. Only the lines appropriate for the system architecture must be present.

```
# grep -iw execve /etc/audit/audit.rules

-a always,exit -F arch=b32 -S execve -C uid!=euid -F euid=0 -k setuid
-a always,exit -F arch=b64 -S execve -C uid!=euid -F euid=0 -k setuid
-a always,exit -F arch=b32 -S execve -C gid!=egid -F egid=0 -k setgid
-a always,exit -F arch=b64 -S execve -C gid!=egid -F egid=0 -k setgid
```

If the audit rule for `SUID` files is not defined, refer to the remediation procedure below. If the audit rule for `SGID` files is not defined, refer to the remediation procedure below.

#### Remediation

Configure the operating system to audit the execution of privileged functions. Add or update the following rule in `/etc/audit/rules.d/audit.rules`: Example: `vim /etc/audit/rules.d/audit.rules` Note: The rules are duplicated to cover both 32-bit and 64-bit architectures. Only the lines appropriate for the system architecture must be configured.

```
-a always,exit -F arch=b32 -S execve -C uid!=euid -F euid=0 -k setuid
-a always,exit -F arch=b64 -S execve -C uid!=euid -F euid=0 -k setuid
-a always,exit -F arch=b32 -S execve -C gid!=egid -F egid=0 -k setgid
-a always,exit -F arch=b64 -S execve -C gid!=egid -F egid=0 -k setgid
```

The audit daemon must be restarted for the changes to take effect.

```
# service auditd restart
```

#### References

1. CCI: CCI-002234: The information system audits the execution of privileged functions.

2. NIST SP 800-53 Revision 4 :: AC-6 (9)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204516
Rule ID: SV-204516r603261_rule
STIG ID: RHEL-07-030360

Severity: CAT II
```

<a id="rec-4-1-3-33"></a>

### 4.1.3.33 Ensure audit of semanage command (Automated)

*PDF pages 609-611*

> **Derived for automation** (not CIS text): 1 audit rules; STIG RHEL-07-030560

#### Profile Applicability

  STIG

#### Description

The operating system must audit all uses of the semanage command.

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the operating system generates audit records when successful/unsuccessful attempts to use the `semanage` command occur. Check the file system rule in `/etc/audit/audit.rules` with the following command:

```
# grep -i /usr/sbin/semanage /etc/audit/audit.rules

-a always,exit -F path=/usr/sbin/semanage -F auid>=1000 -F auid!=4294967295 -k privileged-priv_change
```

If the command does not return any output, refer to the remediation procedure below.

#### Remediation

Configure the operating system to generate audit records when successful/unsuccessful attempts to use the `semanage` command occur. Add or update the following rule in `/etc/audit/rules.d/audit.rules`: Example: `vim /etc/audit/rules.d/audit.rules` Add, uncomment or update the following line:

```
-a always,exit -F path=/usr/sbin/semanage -F auid>=1000 -F auid!=4294967295 -k privileged-priv_change
```

The audit daemon must be restarted for the changes to take effect.

```
# service auditd restart
```

#### References

1. CCI: CCI-000172: The information system generates audit records for the events defined in AU-2 d with the content defined in AU-3.

2. NIST SP 800-53 :: AU-12 c

3. NIST SP 800-53A :: AU-12.1 (iv)

4. NIST SP 800-53 Revision 4 :: AU-12 c

5. CCI-002884: The organization audits nonlocal maintenance and diagnostic sessions' organization-defined audit events.

6. NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204536
Rule ID: SV-204536r603261_rule
STIG ID: RHEL-07-030560
Severity: CAT II
```

<a id="rec-4-1-3-34"></a>

### 4.1.3.34 Ensure audit of the setsebool command. (Automated)

*PDF pages 612-614*

> **Derived for automation** (not CIS text): 1 audit rules; STIG RHEL-07-030570

#### Profile Applicability

  STIG

#### Description

The operating system must audit all uses of the setsebool command.

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the operating system generates audit records when successful/unsuccessful attempts to use the `setsebool` command occur. Check the file system rule in `/etc/audit/audit.rules` with the following command:

```
# grep -i /usr/sbin/setsebool /etc/audit/audit.rules

-a always,exit -F path=/usr/sbin/setsebool -F auid>=1000 -F auid!=4294967295 -k privileged-priv_change
```

If the command does not return any output, refer to the remediation procedure below.

#### Remediation

Configure the operating system to generate audit records when successful/unsuccessful attempts to use the `setsebool` command occur. Add or update the following rule in `/etc/audit/rules.d/audit.rules`: Example: `vim /etc/audit/rules.d/audit.rules` Add, uncomment or update the following line:

```
-a always,exit -F path=/usr/sbin/setsebool -F auid>=1000 -F auid!=4294967295 -k privileged-priv_change
```

The audit daemon must be restarted for the changes to take effect.

```
# service auditd restart
```

#### References

1. CCI: CCI-000172: The information system generates audit records for the events defined in AU-2 d with the content defined in AU-3.

2. NIST SP 800-53 :: AU-12 c

3. NIST SP 800-53A :: AU-12.1 (iv)

4. NIST SP 800-53 Revision 4 :: AU-12 c

5. CCI-002884: The organization audits nonlocal maintenance and diagnostic sessions' organization-defined audit events.

6. NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204537
Rule ID: SV-204537r603261_rule
STIG ID: RHEL-07-030570

Severity: CAT II
```

<a id="rec-4-1-3-35"></a>

### 4.1.3.35 Ensure audit of the chcon command (Automated)

*PDF pages 615-617*

> **Derived for automation** (not CIS text): 1 audit rules; STIG RHEL-07-030580

#### Profile Applicability

  STIG

#### Description

The operating system must audit all uses of the chcon command.

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the operating system generates audit records when successful/unsuccessful attempts to use the `chcon`` command occur. Check the file system rule in `/etc/audit/audit.rules` with the following command:

```
# grep -i /usr/bin/chcon /etc/audit/audit.rules

-a always,exit -F path=/usr/bin/chcon -F auid>=1000 -F auid!=4294967295 -k privileged-priv_change
```

If the command does not return any output, refer to the remediation procedure below.

#### Remediation

Configure the operating system to generate audit records when successful/unsuccessful attempts to use the `chcon` command occur. Add or update the following rule in `/etc/audit/rules.d/audit.rules`: Example: `vim /etc/audit/rules.d/audit.rules` Add, uncomment or update the following line:

```
-a always,exit -F path=/usr/bin/chcon -F auid>=1000 -F auid!=4294967295 -k privileged-priv_change
```

The audit daemon must be restarted for the changes to take effect.

```
# service auditd restart
```

#### References

1. CCI: CCI-000172: The information system generates audit records for the events defined in AU-2 d with the content defined in AU-3.

2. NIST SP 800-53 :: AU-12 c

3. NIST SP 800-53A :: AU-12.1 (iv)

4. NIST SP 800-53 Revision 4 :: AU-12 c

5. CCI-002884: The organization audits nonlocal maintenance and diagnostic sessions' organization-defined audit events.

6. NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204538
Rule ID: SV-204538r603261_rule
STIG ID: RHEL-07-030580
Severity: CAT II
```

<a id="rec-4-1-3-36"></a>

### 4.1.3.36 Ensure audit of the userhelper command (Automated)

*PDF pages 618-620*

> **Derived for automation** (not CIS text): 1 audit rules; STIG RHEL-07-030670

#### Profile Applicability

  STIG

#### Description

The operating system must audit all uses of the userhelper command.

#### Rationale

Reconstruction of harmful events or forensic analysis is not possible if audit records do not contain enough information.

At a minimum, the organization must audit the full-text recording of privileged password commands. The organization must maintain audit trails in sufficient detail to reconstruct events to determine the cause and impact of compromise.

#### Audit

Verify the operating system generates audit records when successful/unsuccessful attempts to use the `userhelper` command occur. Check the file system rule in `/etc/audit/audit.rules` with the following command:

```
# grep -i /usr/sbin/userhelper /etc/audit/audit.rules

-a always,exit -F path=/usr/sbin/userhelper -F auid>=1000 -F auid!=4294967295 -k privileged-passwd
```

If the command does not return any output, refer to the remediation procedure below.

#### Remediation

Configure the operating system to generate audit records when successful/unsuccessful attempts to use the `userhelper` command occur. Add or update the following rule in `/etc/audit/rules.d/audit.rules`: Example: `vim /etc/audit/rules.d/audit.rules` Add, uncomment or update the following line:

```
-a always,exit -F path=/usr/sbin/userhelper -F auid>=1000 -F auid!=4294967295 -k privileged-passwd
```

The audit daemon must be restarted for the changes to take effect.

```
# service auditd restart
```

#### References

1. CCI: CCI-000135: The information system generates audit records containing the organization-defined additional, more detailed information that is to be included in the audit records.

2. NIST SP 800-53 :: AU-3 (1)

3. NIST SP 800-53A :: AU-3 (1).1 (ii)

4. NIST SP 800-53 Revision 4 :: AU-3 (1)

5. CCI-000172: The information system generates audit records for the events defined in AU-2 d with the content defined in AU-3.

6. NIST SP 800-53 :: AU-12 c

7. NIST SP 800-53A :: AU-12.1 (iv)

8. NIST SP 800-53 Revision 4 :: AU-12 c

9. CCI-002884: The organization audits nonlocal maintenance and diagnostic sessions' organization-defined audit events.

10. NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204546
Rule ID: SV-204546r603261_rule
STIG ID: RHEL-07-030670
Severity: CAT II
```

<a id="rec-4-1-3-37"></a>

### 4.1.3.37 Ensure audit of the mount command and syscall (Automated)

*PDF pages 621-623*

> **Derived for automation** (not CIS text): 3 audit rules; STIG RHEL-07-030740

#### Profile Applicability

  STIG

#### Description

The operating system must audit all uses of the mount command and syscall.

#### Rationale

Reconstruction of harmful events or forensic analysis is not possible if audit records do not contain enough information.

At a minimum, the organization must audit the full-text recording of privileged mount commands. The organization must maintain audit trails in sufficient detail to reconstruct events to determine the cause and impact of compromise.

#### Audit

Verify the operating system generates audit records when successful/unsuccessful attempts to use the `mount` command and syscall occur. Check that the following system call is being audited by performing the following series of commands to check the file system rules in `/etc/audit/audit.rules`:

```
# grep -iw "mount" /etc/audit/audit.rules

-a always,exit -F arch=b32 -S mount -F auid>=1000 -F auid!=4294967295 -k privileged-mount
-a always,exit -F arch=b64 -S mount -F auid>=1000 -F auid!=4294967295 -k privileged-mount
-a always,exit -F path=/usr/bin/mount -F auid>=1000 -F auid!=4294967295 -k privileged-mount
```

If all uses of the `mount` command and syscall are not being audited, refer to the remediation procedure below.

#### Remediation

Configure the operating system to generate audit records when successful/unsuccessful attempts to use the `mount` command and syscall occur. Add or update the following rules in `/etc/audit/rules.d/audit.rules`: Example: `vim /etc/audit/rules.d/audit.rules` Note: The rules are duplicated to cover both 32-bit and 64-bit architectures. Only the lines appropriate for the system architecture must be configured. Add the following lines appropriate for the architecture:

```
-a always,exit -F arch=b32 -S mount -F auid>=1000 -F auid!=4294967295 -k privileged-mount
-a always,exit -F arch=b64 -S mount -F auid>=1000 -F auid!=4294967295 -k privileged-mount
-a always,exit -F path=/usr/bin/mount -F auid>=1000 -F auid!=4294967295 -k privileged-mount
```

The audit daemon must be restarted for the changes to take effect.

```
# service auditd restart
```

#### References

1. CCI: CCI-000135: The information system generates audit records containing the organization-defined additional, more detailed information that is to be included in the audit records.

2. NIST SP 800-53 :: AU-3 (1)

3. NIST SP 800-53A :: AU-3 (1).1 (ii)

4. NIST SP 800-53 Revision 4 :: AU-3 (1)

5. CCI-002884: The organization audits nonlocal maintenance and diagnostic sessions' organization-defined audit events.

6. NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204552
Rule ID: SV-204552r603261_rule
STIG ID: RHEL-07-030740
Severity: CAT II
```

<a id="rec-4-1-3-38"></a>

### 4.1.3.38 Ensure audit of the su command (Automated)

*PDF pages 624-626*

> **Derived for automation** (not CIS text): 1 audit rules; STIG RHEL-07-030680

#### Profile Applicability

  STIG

#### Description

The operating system must audit all uses of the su command.

#### Rationale

Reconstruction of harmful events or forensic analysis is not possible if audit records do not contain enough information.

At a minimum, the organization must audit the full-text recording of privileged access commands. The organization must maintain audit trails in sufficient detail to reconstruct events to determine the cause and impact of compromise.

#### Audit

Verify the operating system generates audit records when successful/unsuccessful attempts to use the `su` command occur. Check that the following system call is being audited by performing the following command to check the file system rules in `/etc/audit/audit.rules`:

```
# grep -iw /usr/bin/su /etc/audit/audit.rules

-a always,exit -F path=/usr/bin/su -F auid>=1000 -F auid!=4294967295 -k privileged-priv_change
```

If the command does not return any output, refer to the remediation procedure below.

#### Remediation

Configure the operating system to generate audit records when successful/unsuccessful attempts to use the `su` command occur. Add or update the following rule in `/etc/audit/rules.d/audit.rules`: Example: `vim /etc/audit/rules.d/audit.rules` Add the following line:

```
-a always,exit -F path=/usr/bin/su -F auid>=1000 -F auid!=4294967295 -k privileged-priv_change
```

The audit daemon must be restarted for the changes to take effect.

```
# service auditd restart
```

#### References

1. CCI: CCI-000130: The information system generates audit records containing information that establishes what type of event occurred.

2. NIST SP 800-53 :: AU-3

3. NIST SP 800-53A :: AU-3.1

4. NIST SP 800-53 Revision 4 :: AU-3

5. CCI-000135: The information system generates audit records containing the organization-defined additional, more detailed information that is to be included in the audit records.

6. NIST SP 800-53 :: AU-3 (1)

7. NIST SP 800-53A :: AU-3 (1).1 (ii)

8. NIST SP 800-53 Revision 4 :: AU-3 (1)

9. CCI-000172: The information system generates audit records for the events defined in AU-2 d with the content defined in AU-3.

10. NIST SP 800-53 :: AU-12 c

11. NIST SP 800-53A :: AU-12.1 (iv)

12. NIST SP 800-53 Revision 4 :: AU-12 c

13. CCI-002884: The organization audits nonlocal maintenance and diagnostic sessions' organization-defined audit events.

14. NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204547
Rule ID: SV-204547r603261_rule
STIG ID: RHEL-07-030680
Severity: CAT II
```

<a id="rec-4-1-3-39"></a>

### 4.1.3.39 Ensure audit of setfiles command (Automated)

*PDF pages 627-629*

> **Derived for automation** (not CIS text): 1 audit rules; STIG RHEL-07-030590

#### Profile Applicability

  STIG

#### Description

The operating system must audit all uses of the setfiles command.

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the operating system generates audit records when successful/unsuccessful attempts to use the `setfiles` command occur. Check the file system rule in `/etc/audit/audit.rules` with the following command:

```
# grep -iw /usr/sbin/setfiles /etc/audit/audit.rules

-a always,exit -F path=/usr/sbin/setfiles -F auid>=1000 -F auid!=4294967295 -k privileged-priv_change
```

If the command does not return any output, refer to the remediation procedure below.

#### Remediation

Configure the operating system to generate audit records when successful/unsuccessful attempts to use the `setfiles` command occur. Add or update the following rule in `/etc/audit/rules.d/audit.rules`: Example: `vim /etc/audit/rules.d/audit.rules` Add, uncomment or update the following line:

```
-a always,exit -F path=/usr/sbin/setfiles -F auid>=1000 -F auid!=4294967295 -k privileged-priv_change
```

The audit daemon must be restarted for the changes to take effect.

```
# service auditd restart
```

#### References

1. CCI: CCI-000172: The information system generates audit records for the events defined in AU-2 d with the content defined in AU-3.

2. NIST SP 800-53 :: AU-12 c

3. NIST SP 800-53A :: AU-12.1 (iv)

4. NIST SP 800-53 Revision 4 :: AU-12 c

5. CCI-002884: The organization audits nonlocal maintenance and diagnostic sessions' organization-defined audit events.

6. NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204539
Rule ID: SV-204539r603261_rule
STIG ID: RHEL-07-030590
Severity: CAT II
```

<a id="rec-4-1-3-40"></a>

### 4.1.3.40 Ensure audit all uses of the newgrp command (Automated)

*PDF pages 630-632*

> **Derived for automation** (not CIS text): 1 audit rules; STIG RHEL-07-030710

#### Profile Applicability

  STIG

#### Description

The operating system must audit all uses of the newgrp command.

#### Rationale

Reconstruction of harmful events or forensic analysis is not possible if audit records do not contain enough information.

At a minimum, the organization must audit the full-text recording of privileged access commands. The organization must maintain audit trails in sufficient detail to reconstruct events to determine the cause and impact of compromise.

#### Audit

Verify the operating system generates audit records when successful/unsuccessful attempts to use the `newgrp` command occur. Check that the following system call is being audited by performing the following command to check the file system rules in `/etc/audit/audit.rules`:

```
# grep -i /usr/bin/newgrp /etc/audit/audit.rules

-a always,exit -F path=/usr/bin/newgrp -F auid>=1000 -F auid!=4294967295 -k privileged-priv_change
```

If the command does not return any output, refer to the remediation procedure below.

#### Remediation

Configure the operating system to generate audit records when successful/unsuccessful attempts to use the `newgrp` command occur. Add or update the following rule in `/etc/audit/rules.d/audit.rules`: Example: `vim /etc/audit/rules.d/audit.rules` Add, uncomment or update the following line:

```
-a always,exit -F path=/usr/bin/newgrp -F auid>=1000 -F auid!=4294967295 -k privileged-priv_change
```

The audit daemon must be restarted for the changes to take effect.

```
# service auditd restart
```

#### References

1. CCI: CCI-000130: The information system generates audit records containing information that establishes what type of event occurred.

2. NIST SP 800-53 :: AU-3

3. NIST SP 800-53A :: AU-3.1

4. NIST SP 800-53 Revision 4 :: AU-3

5. CCI-000135: The information system generates audit records containing the organization-defined additional, more detailed information that is to be included in the audit records.

6. NIST SP 800-53 :: AU-3 (1)

7. NIST SP 800-53A :: AU-3 (1).1 (ii)

8. NIST SP 800-53 Revision 4 :: AU-3 (1)

9. CCI-000172: The information system generates audit records for the events defined in AU-2 d with the content defined in AU-3.

10. NIST SP 800-53 :: AU-12 c

11. NIST SP 800-53A :: AU-12.1 (iv)

12. NIST SP 800-53 Revision 4 :: AU-12 c

13. CCI-002884: The organization audits nonlocal maintenance and diagnostic sessions' organization-defined audit events.

14. NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204550
Rule ID: SV-204550r603261_rule
STIG ID: RHEL-07-030710
Severity: CAT II
```

<a id="rec-4-1-3-41"></a>

### 4.1.3.41 Ensure the audit configuration is immutable (Automated)

*PDF pages 633-634*

> **Derived for automation** (not CIS text): 1 audit rules

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

#### Description

Set system audit so that audit rules cannot be modified with `auditctl` . Setting the flag "-e 2" forces audit to be put in immutable mode. Audit changes can only be made on system reboot.

Note: This setting will require the system to be rebooted to update the active `auditd` configuration settings.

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

## 4.1.4 Configure auditd file access

Without the capability to restrict which roles and individuals can select which events are audited, unauthorized personnel may be able to prevent the auditing of critical events.

<a id="rec-4-1-4-1"></a>

### 4.1.4.1 Ensure Audit logs are owned by root and mode 0600 or less permissive (Automated)

*PDF pages 636-638*

> **Derived for automation** (not CIS text): STIG RHEL-07-910055

#### Profile Applicability

  STIG

#### Description

The Linux operating system must protect audit information from unauthorized read, modification, or deletion.

#### Rationale

If audit information were to become compromised, then forensic analysis and discovery of the true source of potentially malicious system activity is impossible to achieve.

To ensure the veracity of audit information, the operating system must protect audit information from unauthorized modification.

Audit information includes all information (e.g., audit records, audit settings, audit reports) needed to successfully audit information system activity.

Satisfies: SRG-OS-000057-GPOS-00027, SRG-OS-000058-GPOS-00028, SRG-OS-000059-GPOS-00029, SRG-OS-000206-GPOS-00084

#### Audit

Verify the operating system audit records have proper permissions and ownership. List the full permissions and ownership of the audit log files with the following command.

```
# ls -la /var/log/audit

total 4512
drwx------. 2 root root 23 Apr 25 16:53 .
drwxr-xr-x. 17 root root 4096 Aug 9 13:09 ..
-rw-------. 1 root root 8675309 Aug 9 12:54 audit.log
```

Audit logs must be mode 0600 or less permissive. If any are more permissive, this is a finding. The owner and group owner of all audit log files must both be "root". If any other owner or group owner is listed, this is a finding.

#### Remediation

Change the mode of the audit log files with the following command:

```
# chmod 0600 [audit_file]
```

Change the owner and group owner of the audit log files with the following command:

```
# chown root:root [audit_file]
```

#### References

1. CCI-000162: The information system protects audit information from unauthorized access

2. NIST SP 800-53 :: AU-9

3. NIST SP 800-53A :: AU-9.1

4. NIST SP 800-53 Revision 4 :: AU-9

5. CCI-000163: The information system protects audit information from unauthorized modification.

6. NIST SP 800-53 :: AU-9

7. NIST SP 800-53A :: AU-9.1

8. NIST SP 800-53 Revision 4 :: AU-9

9. CCI-000164: The information system protects audit information from unauthorized deletion.

10. NIST SP 800-53 :: AU-9

11. NIST SP 800-53A :: AU-9.1

12. NIST SP 800-53 Revision 4 :: AU-9

13. CCI-001314: The information system reveals error messages only to organization-defined personnel or roles

14. NIST SP 800-53 :: SI-11 c

15. NIST SP 800-53A :: SI-11.1 (iv)

16. NIST SP 800-53 Revision 4 :: SI-11 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-228564
Rule ID: SV-228564r606407_rule
STIG ID: RHEL-07-910055
Severity: CAT II
```

## 4.2 Configure Logging

Logging services should be configured to prevent information leaks and to aggregate logs on a remote server so that they can be reviewed in the event of a system compromise and ease log analysis.

## 4.2.1 Configure rsyslog

The `rsyslog` software is recommended as a replacement for the `syslogd` daemon and provides improvements over `syslogd`, such as connection-oriented (i.e. TCP) transmission of logs, the option to log to database formats, and the encryption of log data en route to a central logging server.

Notes:

 This section only applies if `rsyslog` is installed on the system  If another logging software like `syslog-ng` is in use on the system: `o` This section may be skipped `o` Ensure that logging software is configured in accordance with local site policy

<a id="rec-4-2-1-1"></a>

### 4.2.1.1 Ensure rsyslog is installed (Automated)

*PDF pages 641-642*

> **Derived for automation** (not CIS text): packages query: rsyslog; packages install: rsyslog

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `rsyslog` software is a recommended replacement to the original `syslogd` daemon.

`rsyslog` provides improvements over `syslogd`, including:

 connection-oriented (i.e. TCP) transmission of logs  The option to log to database formats  Encryption of log data en route to a central logging server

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
# yum install rsyslog
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-4-2-1-2"></a>

### 4.2.1.2 Ensure rsyslog Service is enabled and running (Automated)

*PDF pages 643-644*

> **Derived for automation** (not CIS text): systemctl is-enabled: rsyslog; systemctl status: rsyslog; systemctl enable --now: rsyslog

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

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

*PDF pages 645-646*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

`rsyslog` will create logfiles that do not already exist on the system. This setting controls what permissions will be applied to these newly created files.

The `$FileCreateMode` parameter specifies the file creation mode with which rsyslogd creates new files. If not specified, the value 0644 is used.

Notes:

 The value given must always be a 4-digit octal number, with the initial digit being zero.  This setting can be overridden by a less restrictive setting in any file ending in `.conf` in the `/etc/rsyslog.d/` directory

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

*PDF pages 647-649*

> **Derived for automation** (not CIS text): systemctl restart: rsyslog; STIG RHEL-07-021100

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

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

2. CCI: CCI-000366: The organization implements the security configuration settings.

3. NIST SP 800-53 :: CM-6 b

4. NIST SP 800-53A :: CM-6.1 (iv)

5. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204489
Rule ID: SV-204489r744109_rule
STIG ID: RHEL-07-021100
Severity: CAT II
```

<a id="rec-4-2-1-5"></a>

### 4.2.1.5 Ensure rsyslog is configured to send logs to a remote log host (Automated)

*PDF pages 650-652*

> **Derived for automation** (not CIS text): systemctl restart: rsyslog; STIG RHEL-07-031000

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

#### Description

The `rsyslog` utility supports the ability to send logs it gathers to a remote log host running `syslogd(8)` or to receive messages from remote hosts, reducing administrative overhead.

**Note:** Ensure that the selection of logfiles being sent follows local site policy

#### Rationale

Storing log data on a remote host protects log integrity from local attacks. If an attacker gains root access on the local system, they could tamper with or remove log data that is stored on the local system

#### Audit

Review the `/etc/rsyslog.conf` and `/etc/rsyslog.d/*.conf` files and verify that logs are sent to a central host.

```
# grep -E '^\s*([^#]+\s+)?action\(([^#]+\s+)?\btarget=\"?[^#"]+\"?\b' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
```

Output should include `target=<FQDN or IP of remote loghost>` OR

```
# grep -E '^[^#]\s*\S+\.\*\s+@' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
```

Output should include either the FQDN or the IP of the remote loghost

#### Remediation

Edit the `/etc/rsyslog.conf` and `/etc/rsyslog.d/*.conf` files and add one of the following lines: Newer syntax:

```
<files to sent to the remote log server> action(type="omfwd" target="<FQDN or ip of loghost>" port="<port number>" protocol="tcp"


action.resumeRetryCount="<number of re-tries>"

                                                queue.type="LinkedList" queue.size=<number of messages to queue>")
```

Example:

```
*.* action(type="omfwd" target="192.168.2.100" port="514" protocol="tcp"
           action.resumeRetryCount="100"
           queue.type="LinkedList" queue.size="1000")
```

Older syntax:

```
*.* @@<FQDN or ip of loghost>
```

Example:

```
*.* @@192.168.2.100
```

Run the following command to reload the `rsyslog` configuration:

```
# systemctl restart rsyslog
```

#### References

1. See the rsyslog.conf(5) man page for more information.

2. CCI-000366: The organization implements the security configuration settings

3. NIST SP 800-53 :: CM-6 b

4. NIST SP 800-53A :: CM-6.1 (iv)

5. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.9 Centralize Audit Logs<br>Centralize, to the extent possible, audit log collection and retention across enterprise assets. |  | ● | ● |
| v7 | 6.6 Deploy SIEM or Log Analytic tool<br>Deploy Security Information and Event Management (SIEM) or log analytic tool for log correlation and analysis. |  | ● | ● |
| v7 | 6.8 Regularly Tune SIEM<br>On a regular basis, tune your SIEM system to better identify actionable events and decrease event noise. |  |  | ● |

#### Additional Information

The double "at" sign (`@@`) directs `rsyslog` to use TCP to send log messages to the server, which is a more reliable transport mechanism than the default UDP protocol

The `*.*` is a "wildcard" to send all logs to the remote loghost

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204574
Rule ID: SV-204574r603261_rule
STIG ID: RHEL-07-031000
Severity: CAT II
```

<a id="rec-4-2-1-6"></a>

### 4.2.1.6 Ensure remote rsyslog messages are only accepted on designated log hosts. (Manual)

*PDF pages 653-655*

> **Derived for automation** (not CIS text): systemctl restart: rsyslog; STIG RHEL-07-031010

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

#### Description

By default, `rsyslog` does not listen for log messages coming in from remote systems. The `ModLoad` tells `rsyslog` to load the `imtcp.so` module so it can listen over a network via TCP. The `InputTCPServerRun` option instructs `rsyslogd` to listen on the specified TCP port.

Note: The `$ModLoad imtcp` line can have the `.so` extension added to the end of the module, or use the full path to the module.

#### Rationale

The guidance in the section ensures that remote log hosts are configured to only accept `rsyslog` data from hosts within the specified domain and that those systems that are not designed to be log hosts do not accept any remote `rsyslog` messages. This provides protection from spoofed log data and ensures that system administrators are reviewing reasonably complete syslog data in a central location.

#### Audit

Run the following commands and verify the resulting lines are uncommented on designated log hosts and commented or removed on all others:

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

2. CCI-000318: The organization audits and reviews activities associated with configuration controlled changes to the system

3. NIST SP 800-53 :: CM-3 e

4. NIST SP 800-53A :: CM-3.1 (v)

5. NIST SP 800-53 Revision 4 :: CM-3 f

6. CCI-000368: The organization documents any deviations from the established configuration settings for organization-defined information system components based on organization-defined operational requirements

7. NIST SP 800-53 :: CM-6 c

8. NIST SP 800-53A :: CM-6.1 (v)

9. NIST SP 800-53 Revision 4 :: CM-6 c

10. CCI-001812: The information system prohibits user installation of software without explicit privileged status

11. NIST SP 800-53 Revision 4 :: CM-11 (2)

12. CCI-001813: The information system enforces access restrictions

13. NIST SP 800-53 Revision 4 :: CM-5 (1)

14. CCI-001814: The Information system supports auditing of the enforcement actions

15. NIST SP 800-53 Revision 4 :: CM-5 (1)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204575
Rule ID: SV-204575r603261_rule
STIG ID: RHEL-07-031010
Severity: CAT II
```

## 4.2.2 Configure journald

systemd-journald is a system service that collects and stores logging data. It creates and maintains structured, indexed journals based on logging information that is received from a variety of sources: Kernel log messages, via kmsg

Note: Any changes made to the systemd-journald configuration will require a re-start of systemd-journald

<a id="rec-4-2-2-1"></a>

### 4.2.2.1 Ensure journald is configured to send logs to rsyslog (Automated)

*PDF pages 657-658*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Data from journald may be stored in volatile memory or persisted locally on the server. Utilities exist to accept remote export of journald logs, however, use of the rsyslog service provides a consistent means of log collection and export.

Notes:

 This recommendation assumes that recommendation 4.2.1.5, "Ensure rsyslog is configured to send logs to a remote log host" has been implemented.  The main configuration file `/etc/systemd/journald.conf` is read before any of the custom *.conf files. If there are custom configs present, they override the main configuration parameters  As noted in the journald man pages: journald logs may be exported to rsyslog either through the process mentioned here, or through a facility like `systemd-``journald.service`. There are trade-offs involved in each implementation, where `ForwardToSyslog` will immediately capture all events (and forward to an external log server, if properly configured), but may not capture all boot-up activities. Mechanisms such as `systemd-journald.service`, on the other hand, will record bootup events, but may delay sending the information to rsyslog, leading to the potential for log manipulation prior to export. Be aware of the limitations of all tools employed to secure a system.

#### Rationale

Storing log data on a remote host protects log integrity from local attacks. If an attacker gains root access on the local system, they could tamper with or remove log data that is stored on the local system.

#### Audit

Review `/etc/systemd/journald.conf` and verify that logs are forwarded to syslog

```
# grep -E ^\s*ForwardToSyslog /etc/systemd/journald.conf
```

```
ForwardToSyslog=yes
```

#### Remediation

Edit the `/etc/systemd/journald.conf` file and add the following line:

```
ForwardToSyslog=yes
```

#### References

1. https://github.com/konstruktoid/hardening/blob/master/systemd.adoc#etcsystemdjournaldconf

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.9 Centralize Audit Logs<br>Centralize, to the extent possible, audit log collection and retention across enterprise assets. |  | ● | ● |
| v7 | 6.5 Central Log Management<br>Ensure that appropriate logs are being aggregated to a central log management system for analysis and review. |  | ● | ● |

<a id="rec-4-2-2-2"></a>

### 4.2.2.2 Ensure journald is configured to compress large log files (Automated)

*PDF pages 659-660*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The journald system includes the capability of compressing overly large files to avoid filling up the system with logs or making the logs unmanageably large.

Note: The main configuration file `/etc/systemd/journald.conf` is read before any of the custom *.conf files. If there are custom configs present, they override the main configuration parameters

#### Rationale

Uncompressed large files may unexpectedly fill a filesystem leading to resource unavailability. Compressing logs prior to write can prevent sudden, unexpected filesystem impacts.

#### Audit

Review `/etc/systemd/journald.conf` and verify that large files will be compressed:

```
# grep -E ^\s*Compress /etc/systemd/journald.conf

Compress=yes
```

#### Remediation

Edit the `/etc/systemd/journald.conf` file and add the following line:

```
Compress=yes
```

#### References

1. https://github.com/konstruktoid/hardening/blob/master/systemd.adoc#etcsystemdjournaldconf

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. |  | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

<a id="rec-4-2-2-3"></a>

### 4.2.2.3 Ensure journald is configured to write logfiles to persistent disk (Automated)

*PDF pages 661-662*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Data from journald may be stored in volatile memory or persisted locally on the server. Logs in memory will be lost upon a system reboot. By persisting logs to local disk on the server they are protected from loss.

Note: The main configuration file `/etc/systemd/journald.conf` is read before any of the custom *.conf files. If there are custom configs present, they override the main configuration parameters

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

### 4.2.3 Ensure logrotate is configured (Manual)

*PDF pages 663-664*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The system includes the capability of rotating log files regularly to avoid filling up the system with logs or making the logs unmanageably large. The file `/etc/logrotate.d/syslog` is the configuration file used to rotate log files created by `syslog` or `rsyslog`.

Note: If no `maxage` setting is set for logrotate a situation can occur where logrotate is interrupted and fails to delete rotated logfiles. It is recommended to set this to a value greater than the longest any log file should exist on your system to ensure that any such logfile is removed but standard rotation settings are not overridden.

#### Rationale

By keeping the log files smaller and more manageable, a system administrator can easily archive these files to another system and spend less time looking through inordinately large log files.

#### Audit

Review `/etc/logrotate.conf` and `/etc/logrotate.d/*` and verify logs are rotated according to site policy.

#### Remediation

Edit `/etc/logrotate.conf` and `/etc/logrotate.d/*` to ensure logs are rotated according to site policy.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. |  | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

<a id="rec-4-2-4"></a>

### 4.2.4 Ensure permissions on all logfiles are configured (Manual)

*PDF pages 665-666*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Log files stored in /var/log/ contain logged information from many services on the system, or on log hosts others as well.

#### Rationale

It is important to ensure that log files have the correct permissions to ensure that sensitive data is archived and protected. Other/world should not have the ability to view this information. Group should not have the ability to modify this information.

#### Audit

Run the following command and verify that other has no permissions on any files and group does not have write or execute permissions on any files:

```
# find /var/log -type f -perm /g+wx,o+rwx  -exec ls -l {} \;

Nothing should be returned
```

#### Remediation

Run the following commands to set permissions on all existing log files:

```
# find /var/log -type f -exec chmod g-wx,o-rwx "{}" +
```

Note: The configuration for your logging software or services may need to also be modified for any logs that had incorrect permissions, otherwise, the permissions may be reverted to the incorrect permissions

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |
