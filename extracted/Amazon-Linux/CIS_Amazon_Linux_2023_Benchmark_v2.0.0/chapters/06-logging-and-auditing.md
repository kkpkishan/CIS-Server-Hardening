# CIS Amazon Linux 2023 Benchmark v2.0.0

[Back to index](../README.md)

## 6 Logging and Auditing

The Recommendations in this section describe how to configure logging, log monitoring, and auditing, using tools included in most distributions.

It is recommended that `rsyslog` be used for logging (with `logwatch` providing summarization) and `auditd` be used for auditing (with `aureport` providing summarization) to automatically monitor logs for intrusion attempts and other suspicious system behavior.

In addition to the local log files created by the steps in this section, it is also recommended that sites collect copies of their system logs on a secure, centralized log server via an encrypted connection. Not only does centralized logging help sites correlate events that may be occurring on multiple systems, but having a second copy of the system log information may be critical after a system compromise where the attacker has modified the local log files on the affected system(s). If a log correlation system is deployed, configure it to process the logs described in this section.

Because it is often necessary to correlate log information from many different systems (particularly after a security incident) it is recommended that the time be synchronized among systems and devices connected to the local network. The standard Internet protocol for time synchronization is the Network Time Protocol (NTP), which is supported by most network-ready devices. Refer to the chrony documentation (https://chrony-project.org/) for more information on configuring chrony.

It is important that all logs described in this section be monitored on a regular basis and correlated to determine trends. A seemingly innocuous entry in one log could be more significant when compared to an entry in another log.

**Log file permissions**

There really isn't a "one size fits all" solution to the permissions on log files. Many sites utilize group permissions so that administrators who are in a defined security group, such as "wheel" do not have to elevate privileges to root in order to read log files. Also, if a third party log aggregation tool is used, it may need to have group permissions to read the log files, which is preferable to having it run setuid to root. Therefore, there are two remediation and audit steps for log file permissions. One is for systems that do not have a secured group method implemented that only permits root to read the log files (`root:root 600`). The other is for sites that do have such a setup and are designated as `root:securegrp 640` where `securegrp` is the defined security group (in some cases `wheel`).

## 6.1 System Logging

The Recommendations in this subsection cover system logging with systemd-journald and rsyslog, and access to the log files.

Logging services should be configured to prevent information leaks and to aggregate logs on a remote server so that they can be reviewed in the event of a system compromise. A centralized log server provides a single point of entry for further analysis, monitoring and filtering.

**Security principles for logging**

- Ensure transport layer security is implemented between the client and the log server.

- Ensure that logs are rotated as per the environment requirements.

- Ensure all locally generated logs have the appropriate permissions.

- Ensure all security logs are sent to a remote log server.

- Ensure the required events are logged.

**What is covered**

This section covers system logging where systemd-journald and rsyslog work together: systemd-journald is always running and is the first collector of log data, and rsyslog reads the messages that journald collects and writes the persistent text logs under `/var/log`. On Amazon Linux 2023, rsyslog is not installed by default; the recommendations in this section install and enable it. This guidance focuses on rsyslog as the persistent logging service and configures journald in its role as the collector that feeds rsyslog. It also covers restricting access to the log files under `/var/log/` so their contents cannot be read or altered by unauthorized users.

Configuring journald as a standalone persistent log store in place of rsyslog is out of scope: these recommendations focus on the rsyslog path and do not cover running journald as the sole logging system.

If your organization makes use of an enterprise-wide logging system completely outside of rsyslog and journald, the following recommendations do not directly apply; however, the principles of the recommendations should be followed regardless of what solution is implemented. If the enterprise solution incorporates either of these tools, careful consideration should be given to the relevant recommendations to determine exactly what applies.

**What is not covered**

- Enterprise logging systems not utilizing rsyslog or journald. As logging is very situational and dependent on the local environment, not everything can be covered here.

- Transport layer security should be applied to all remote logging functionality. Both rsyslog and journald support secure transport and should be configured as such.

- The log server. There are a multitude of reasons for a centralized log server (and keeping a short period of logging on the local system), but the log server is out of scope for these recommendations.

## 6.1.1 Configure journald

The Recommendations in this subsection configure the systemd journal service, systemd-journald. The recommendations ensure the journald service is active, that it is configured to forward events to rsyslog, that its journal files are rotated and their access is restricted, and that it is not used as an unintended remote log receiver.

Included in the systemd suite is a journaling service called systemd-journald.service for the collection and storage of logging data. It creates and maintains structured, indexed journals based on logging information received from a variety of sources such as:

- Classic RFC3164 BSD syslog via the `/dev/log` socket

- STDOUT/STDERR of programs via `StandardOutput=journal` and `StandardError=journal` in service files (both of which are default settings)

- Kernel log messages via the `/dev/kmsg` device node

- Audit records via the kernel's audit subsystem

- Structured log messages via journald's native protocol

On this platform systemd-journald is a static, socket-activated unit that is always present and is started by systemd rather than enabled on boot. It serves as the initial collector of log events and feeds rsyslog, the persistent logging service these recommendations use (see the System Logging section overview). On Amazon Linux 2023, journald also persists its journal under `/var/log/journal` by default (`Storage=auto`, and the directory is present), and rsyslog, once installed, writes text logs under `/var/log`; the two coexist rather than replace one another. Configuring journald as a standalone persistent log store or as a remote-logging mechanism in place of rsyslog is out of scope.

journald is configured in `/etc/systemd/journald.conf` and in drop-in files ending in `.conf` under `/etc/systemd/journald.conf.d/`. Drop-in files are the recommended method for local configuration; administrator drop-ins use the 60-90 filename range, and where the same setting appears more than once the highest-precedence (last-sorted) entry wins. The effective configuration can be reviewed with `systemd-analyze cat-config systemd/journald.conf`.

Any changes made to the systemd-journald configuration will require a restart of systemd-journald.

<a id="rec-6-1-1-1"></a>

### 6.1.1.1 Ensure journald service is active (Automated)

*PDF pages 774-775*

> **Derived for automation** (not CIS text): systemctl is-active: systemd-journald.service; systemctl unmask: systemd-journald.service; systemctl start: systemd-journald.service

#### Profile Applicability

- Level 1 - Server

#### Description

systemd-journald is the systemd journaling service that collects and stores system log data. It is a static, socket-activated unit that is always present as the initial collector of log events on a systemd-based system; it is started by systemd rather than enabled to start on boot.

#### Rationale

systemd-journald must be running for the system to capture log events. If the service is not active, log events are not collected, removing the local record needed to detect, investigate, and respond to security-relevant activity.

#### Audit

Run the following command to verify `systemd-journald` is active:

```
# systemctl is-active systemd-journald.service
```

Verify the output is:

```
active
```

#### Remediation

Run the following commands to unmask and start `systemd-journald.service`:

```
# systemctl unmask systemd-journald.service
# systemctl start systemd-journald.service
```

#### Default Value

`systemd-journald` is `active` (a static unit).

#### References

1. NIST SP 800-53:rev5:AU-12 a

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

<a id="rec-6-1-1-2"></a>

### 6.1.1.2 Ensure systemd-journal-remote is not in use (Automated)

*PDF pages 776-777*

> **Derived for automation** (not CIS text): systemctl stop: systemd-journal-remote.socket systemd-journal-remote.service; systemctl mask: systemd-journal-remote.socket systemd-journal-remote.service

#### Profile Applicability

- Level 1 - Server

#### Description

The systemd-journal-remote package provides the ability to receive journal log entries from remote hosts over the network, which makes the receiving host a log server. The same package supplies both the sending and the receiving functions; the receiving side is handled by two units, systemd-journal-remote.socket and systemd-journal-remote.service.

#### Rationale

If a client is configured to also receive log data, thus turning it into a log server, the client system is acting outside its operational boundary. Disabling the systemd-journal-remote receiver is collector hygiene that applies regardless of whether rsyslog or journald is the primary log path.

#### Audit

Run the following command to verify the systemd-journal-remote receiver is not in use. It reports any of its units that are enabled (including enabled-runtime) or active:

```
# systemctl show -p Id -p UnitFileState -p ActiveState systemd-journal-remote.socket systemd-journal-remote.service | awk -v RS='' '{ id=""; u=0; for(i=1;i<=NF;i++){ if($i ~ /^Id=/) id=substr($i,4); if($i ~ /^UnitFileState=(enabled|enabled-runtime)$/) u=1; if($i ~ /^ActiveState=active$/) u=1 } if(u) print id " is in use" }'
```

Nothing should be returned.

#### Remediation

Run the following commands to stop and mask `systemd-journal-remote.socket` and `systemd-journal-remote.service`:

```
# systemctl stop systemd-journal-remote.socket systemd-journal-remote.service
# systemctl mask systemd-journal-remote.socket systemd-journal-remote.service
```

#### Default Value

`systemd-journal-remote` is not installed.

#### References

1. NIST SP 800-53:rev5:CM-7 b

2. NIST CSF 2.0: PR.PS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-6-1-1-3"></a>

### 6.1.1.3 Ensure journald is configured to send logs to rsyslog (Automated)

*PDF pages 778-780*

> **Derived for automation** (not CIS text): systemctl reload: systemd-journald.service

#### Profile Applicability

- Level 1 - Server

#### Description

Data from `systemd-journald` may be stored in volatile memory or persisted locally on the server. Utilities exist to accept remote export of `systemd-journald` logs, however, use of the `rsyslog` service provides a consistent means of log collection and export.

#### Rationale

systemd-journald is always present and acts as the initial collector of system log events. Forwarding those events to rsyslog provides a single, consistent path for log processing and export, including reliable delivery to a centralized log server for retention and correlation. When forwarding is not enabled, events collected by journald are not passed to rsyslog for further processing.

#### Impact

With forwarding enabled, events collected by systemd-journald are duplicated into rsyslog in addition to being retained by journald. Ensure rsyslog log storage and rotation are sized to accommodate the additional log volume this forwarding generates.

#### Audit

Run the following command to verify that `ForwardToSyslog` is effectively set to yes, using the highest-precedence active setting across the main configuration file and any drop-ins:

```
# systemd-analyze cat-config systemd/journald.conf | grep -Pi -- '^\h*ForwardToSyslog\h*=' | tail -n 1
```

Verify the output:

```
ForwardToSyslog=yes
```

#### Remediation

Ensure `ForwardToSyslog` is set to `yes` and that no other entry overrides it.

1. Run the following command to locate every file that sets `ForwardToSyslog`:

```
# grep -PHrs -- '^\h*ForwardToSyslog\h*=' /etc/systemd/journald.conf /etc/systemd/journald.conf.d/
```

2. In each file returned, remove or comment out the `ForwardToSyslog` line so the setting is defined in only one place.

3. Set `ForwardToSyslog=yes` in a drop-in file in `/etc/systemd/journald.conf.d/` ending in `.conf`.

Example:

```
# [ ! -d /etc/systemd/journald.conf.d ] && mkdir -p /etc/systemd/journald.conf.d
# printf '%s\n' "[Journal]" "ForwardToSyslog=yes" >> /etc/systemd/journald.conf.d/60-journald.conf
```

Run the following command to apply the change to the running service:

```
# systemctl reload-or-restart systemd-journald.service
```

**Note:** Amazon Linux 2023 does not install rsyslog by default; the rsyslog recommendations in this section install it. Once installed, rsyslog reads the journal directly: the default `/etc/rsyslog.conf` loads the `imjournal` module and sets `SysSock.Use="off"` on `imuxsock`, so rsyslog does not read the socket that `ForwardToSyslog` writes to. With the default Amazon Linux 2023 configuration, this setting does not change which messages rsyslog receives.

#### Default Value

`ForwardToSyslog` is not set; journald's default is `no`.

#### References

1. NIST SP 800-53:rev5:AU-12 (1)

2. NIST CSF 2.0: PR.PS-04

3. SYSTEMD-JOURNALD.SERVICE(8)

4. JOURNALD.CONF(5)

5. systemd journald.conf(5): https://www.freedesktop.org/software/systemd/man/latest/journald.conf.html

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Events generated very early in boot, before the forwarding path is available, are retained by journald and may not be forwarded.

<a id="rec-6-1-1-4"></a>

### 6.1.1.4 Ensure journald log file rotation is configured (Manual)

*PDF pages 781-783*

#### Profile Applicability

- Level 1 - Server

#### Description

Journald includes the capability of rotating log files regularly to avoid filling up the system with logs or making the logs unmanageably large. Journal rotation is configured in `/etc/systemd/journald.conf` and in drop-in files under `/etc/systemd/journald.conf.d/`.

#### Rationale

By keeping the log files smaller and more manageable, a system administrator can easily archive these files to another system and spend less time looking through inordinately large log files.

#### Audit

Review `/etc/systemd/journald.conf` and the files ending in `.conf` under `/etc/systemd/journald.conf.d/`, and verify that journal rotation is configured according to site policy. The following command lists the effective (highest-precedence) rotation settings:

```
# systemd-analyze cat-config systemd/journald.conf | tac | grep -Psi -- '^\h*(SystemMaxUse|SystemKeepFree|SystemMaxFileSize|RuntimeMaxUse|RuntimeKeepFree|RuntimeMaxFileSize|MaxFileSec)\h*='
```

One or more of the following should be set according to site policy:

```
SystemMaxUse=
SystemKeepFree=
SystemMaxFileSize=
RuntimeMaxUse=
RuntimeKeepFree=
RuntimeMaxFileSize=
MaxFileSec=
```

#### Remediation

Set the journal rotation parameters in a drop-in file in `/etc/systemd/journald.conf.d/` ending in `.conf`. Set the parameters in the `[Journal]` section, adjusting the values to site policy, and ensure no other file overrides them.

Example:

```
[Journal]
SystemMaxUse=1G
SystemKeepFree=500M
SystemMaxFileSize=100M
RuntimeMaxUse=200M
RuntimeKeepFree=50M
RuntimeMaxFileSize=50M
MaxFileSec=1month
```

**Note:** These parameters have specific edge cases and interactions; review `journald.conf(5)` for the exact semantics.

#### Default Value

No rotation keys are set; journald's built-in limits apply.

#### References

1. NIST SP 800-53:rev5:AU-4

2. NIST CSF 2.0: PR.IR-04

3. systemd journald.conf(5): https://www.freedesktop.org/software/systemd/man/latest/journald.conf.html

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. | ● | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

<a id="rec-6-1-1-5"></a>

### 6.1.1.5 Ensure journald log file access is configured (Manual)

*PDF pages 784-786*

#### Profile Applicability

- Level 1 - Server

#### Description

Journald creates log files that do not already exist on the system. The permissions applied to these newly created files are governed by systemd-tmpfiles directives in `/usr/lib/tmpfiles.d/systemd.conf`, which an administrator may override in `/etc/tmpfiles.d/systemd.conf`.

#### Rationale

Journal files can contain sensitive information such as usernames, IP addresses, and details of system and user activity. Restricting access to these files to their owner and group prevents unauthorized users from reading that information or tampering with the local log record.

#### Audit

Journald applies the modes defined by systemd-tmpfiles directives in `/usr/lib/tmpfiles.d/systemd.conf` (or an override in `/etc/tmpfiles.d/systemd.conf`, which takes precedence) to the log files it creates. Existing files keep their current mode until recreated, so review both the directive and the files on disk.

1. Run the following command to review the mode field (the third column) of the journald log file directives:

```
# systemd-tmpfiles --cat-config | grep -P -- '/var/log/journal/.*\.journal'
```

The mode on each `z` (or `f`) directive should be `0640` or more restrictive. `a+` lines set ACLs and show `-` in the mode field.

2. Run the following command to list any journald log files on disk with permissions less restrictive than `0640`:

```
# find /var/log/journal /run/log/journal -type f -name '*.journal*' -perm /0137
```

Nothing should be returned.

#### Remediation

Set the journald log file mode to `0640` (or a more restrictive value per site policy), then correct any existing files.

1. Run the following command to create a local override of the tmpfiles configuration, if it does not already exist, so the change survives package updates:

```
# [ -f /etc/tmpfiles.d/systemd.conf ] || cp /usr/lib/tmpfiles.d/systemd.conf /etc/tmpfiles.d/systemd.conf
```

2. Edit `/etc/tmpfiles.d/systemd.conf` and set the mode field (the third column) of each journald log file directive to `0640` or more restrictive.

Run the following command to apply the updated tmpfiles configuration:

```
# systemd-tmpfiles --create
```

Run the following command to correct the mode of any existing journald log files that are looser than 0640 (this removes only the excess permission bits and does not loosen files that are already more restrictive):

```
# find /var/log/journal /run/log/journal -type f -name '*.journal*' -perm /0137 -exec chmod u-x,g-wx,o-rwx {} +
```

#### Default Value

`/usr/lib/tmpfiles.d/systemd.conf` sets `z` `/var/log/journal/%m/system.journal 0640 root systemd-journal`, with ACL read access for the `adm` and `wheel` groups; journal files are mode `0640`.

#### References

1. NIST SP 800-53:rev5:AU-9 a

2. NIST CSF 2.0: PR.AA-05

3. systemd tmpfiles.d(5): https://www.freedesktop.org/software/systemd/man/latest/tmpfiles.d.html

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

## 6.1.2 Configure rsyslog

The Recommendations in this subsection configure the rsyslog logging service. The recommendations ensure that rsyslog is installed and active, that the log files it creates and its own configuration and spool files are appropriately protected, that the host does not act as a remote log server, that local logging and, where used, encrypted forwarding to a central log host are configured, and that logs are rotated to bound disk use.

rsyslog is the persistent logging service these recommendations use. On Amazon Linux 2023, rsyslog is not installed by default; the recommendations in this subsection install and enable it. With the default Amazon Linux 2023 configuration, rsyslog reads the messages that systemd-journald collects through its `imjournal` module and writes them to the text log files under `/var/log`. This guidance treats rsyslog as the persistent logging path and remediates toward a secure, best-practice rsyslog configuration; systemd-journald remains present as the collector that feeds it and is addressed in the Configure journald subsection. Running systemd-journald as a standalone persistent store in place of rsyslog is out of scope. Where a different logging system is in use and approved by local site policy, the recommendations in this section are Not Applicable and the section may be skipped.

This subsection follows the rsyslog lifecycle:

- Foundation: install the rsyslog package and enable and activate the service.

- File-permission posture: constrain the mode of the log files rsyslog creates (the log file creation mode and umask), and separately restrict ownership and access to rsyslog's own configuration files (`/etc/rsyslog.conf` and the `.conf` drop-ins under `/etc/rsyslog.d/`), the `/etc/rsyslog.d/` directory, and the work (queue-spool) directory (default `/var/lib/rsyslog`). These are distinct concerns: the creation-mode recommendation governs the permissions rsyslog applies to the log files it writes, whereas the access recommendations govern who may read or modify rsyslog's own configuration and spool files. These configuration and spool objects are static and administrator-managed: rsyslog does not recreate them or reset their permissions at runtime, so the hardened modes are durable once applied.

- Logging behavior: ensure the host does not act as a log server (does not receive remote messages), that local logging rules are configured, and, where used, that logs are forwarded to a central log host.

- Encrypted transport: where logs are forwarded over the network, secure that transport with TLS: install a TLS network stream driver, require the forwarding action to use TLS, configure a trusted CA certificate so the sender validates the receiver, and, where the receiver requires client authentication, configure a client certificate so the sender authenticates to the receiver (mutual TLS). These apply only where remote forwarding over TLS is used; see the rsyslog documentation for driver and certificate implementation details.

- Retention: rotate log files with logrotate to bound disk use.

rsyslog configuration may be written in three formats: the basic (sysklogd) format; the advanced (RainerScript; `global(...)` / `action(...)`) format, which is the current best practice; and the obsolete legacy `$`-directive format, which is deprecated and should be migrated to the advanced format. Audit and remediation steps in this subsection accept the advanced and legacy forms where both exist; write new configuration in the advanced format.

<a id="rec-6-1-2-1"></a>

### 6.1.2.1 Ensure rsyslog is installed (Automated)

*PDF pages 789-790*

> **Derived for automation** (not CIS text): packages query: rsyslog; packages install: rsyslog

#### Profile Applicability

- Level 1 - Server

#### Description

rsyslog is a reliable, feature-rich system logging service. The `rsyslog` package provides the rsyslogd daemon, which collects log messages from the kernel, system services, and applications (including those gathered by the systemd journal) and writes them to persistent on-disk log files under `/var/log`, and can filter, rate-limit, and forward them to a central log host.

#### Rationale

Persistent, reliable logging is fundamental to security operations: it preserves the record of system and security events needed for accountability, threat detection, incident investigation, and forensic analysis. On Amazon Linux 2023 the systemd journal is persistent by default, but it is a binary store on the local host; rsyslog writes the text log files under `/var/log` that the following recommendations protect, rotate and forward. Installing rsyslog establishes durable text log retention and the foundation for later centralization and protection of that log data.

#### Impact

On Amazon Linux 2023, rsyslog is not installed by default; the platform's default logging service is systemd-journald. Applying this recommendation therefore installs an additional package (rsyslog) and enables its service. The operational impact of installing and enabling rsyslog is negligible.

#### Audit

Run the following command to verify the `rsyslog` package is installed:

```
# rpm -q rsyslog
```

Example output:

```
rsyslog-8.2204.0-3.amzn2023.0.4.x86_64
```

A package name and version should be returned.

#### Remediation

Run the following command to install `rsyslog`:

```
# dnf install rsyslog
```

#### Default Value

`rsyslog` is not installed.

#### References

1. NIST SP 800-53:rev5:AU-12 a

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

<a id="rec-6-1-2-2"></a>

### 6.1.2.2 Ensure rsyslog service is enabled and active (Automated)

*PDF pages 791-792*

> **Derived for automation** (not CIS text): systemctl is-enabled: rsyslog.service; systemctl is-active: rsyslog.service; systemctl unmask: rsyslog.service; systemctl enable: rsyslog.service; systemctl start: rsyslog.service

#### Profile Applicability

- Level 1 - Server

#### Description

The rsyslog service (rsyslogd) runs the logging daemon. It must be enabled so it starts automatically at boot and active so it is running in the current session; an enabled-and-active service ensures log collection begins at boot and continues without manual intervention.

#### Rationale

If the rsyslog service is not running and enabled at boot, the system stops capturing and persisting log messages, leaving gaps in the record of system and security events that accountability, detection, and investigation depend on.

#### Impact

On Amazon Linux 2023, rsyslog is not installed by default. When the package is installed, the vendor preset enables `rsyslog.service`, but the service does not run until it is started or the system is rebooted. Enabling and starting the service has negligible operational impact.

#### Audit

1. Run the following command to verify `rsyslog.service` is enabled:

```
# systemctl is-enabled rsyslog.service
```

Example output:

```
enabled
```

2. Run the following command to verify `rsyslog.service` is active:

```
# systemctl is-active rsyslog.service
```

Example output:

```
active
```

#### Remediation

Run the following commands to unmask, enable, and start `rsyslog.service`:

```
# systemctl unmask rsyslog.service
# systemctl enable rsyslog.service
# systemctl start rsyslog.service
```

#### Default Value

`rsyslog` is not installed, so `rsyslog.service` does not exist. When the package is installed, the vendor preset (`enable rsyslog.*`) enables the service.

#### References

1. NIST SP 800-53:rev5:AU-12 a

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

<a id="rec-6-1-2-3"></a>

### 6.1.2.3 Ensure rsyslog log file creation mode is configured (Automated)

*PDF pages 793-796*

> **Derived for automation** (not CIS text): systemctl restart: rsyslog

#### Profile Applicability

- Level 1 - Server

#### Description

rsyslog sets the permissions on the log files it creates. The file creation mode is set by the legacy `$FileCreateMode` directive, which applies to the basic-format (selector) rules that follow it, or by the `fileCreateMode` parameter of an advanced-format `action(type="omfile" ...)`, which applies to that action only. The mode is further constrained by the umask of the rsyslog process: rsyslog's `global(umask=...)` or legacy `$umask`, or the umask the service starts with. The value is a four-digit octal mode; if no creation mode is set, rsyslog uses 0644 before the umask is applied. This recommendation governs that creation mode so newly created log files are not world-readable.

#### Rationale

Log files routinely contain sensitive event data: usernames, source addresses, service and command detail, and occasionally secrets logged in error. If rsyslog creates log files readable by group or other, any local user can read that data. Constraining the creation mode to 0640 or more restrictive ensures newly created logs are readable only by root (and the log group).

#### Impact

Restricting the creation mode removes read access for accounts other than root (and the root/log group); rsyslog runs as root and is unaffected. On Amazon Linux 2023, `rsyslog.service` sets `UMask=0066`, so log files are created with mode 0600 when no creation mode is set; a creation mode of 0640 is masked to 0600 by the same umask and does not loosen the files.

#### Audit

Run the following script to assemble the effective rsyslog configuration and verify the log file creation mode is 0640 or more restrictive. The check matches the legacy `$FileCreateMode` directive and the `fileCreateMode` parameter of an `omfile` action:

```
#!/usr/bin/env bash

{
   a_conf=(/etc/rsyslog.conf /etc/rsyslog.d/*.conf)
   while IFS= read -r l_inc; do
      for l_f in $l_inc; do
         [ -d "$l_f" ] && a_conf+=("$l_f"/*.conf) || a_conf+=("$l_f")
      done
   done < <(grep -Psoih -- '^\h*(?:\$IncludeConfig\h+|include\h*\(\h*file\h*=\h*"?)\K[^")\h]+' "${a_conf[@]}" 2>/dev/null)
   grep -Psi -- '^\h*(\$FileCreateMode\h+|[^#]*\btype\h*=\h*"?omfile"?[^#]*\bfileCreateMode\h*=\h*"?)0[0-7]{3}' "${a_conf[@]}" 2>/dev/null
}
```

Example output:

```
$FileCreateMode 0640
```

A value of `0640` or more restrictive (for example `0640`, `0600`, `0400`) should be configured. Where site policy dictates a different mode, follow that policy.

**Note:**

- A `umask` setting (`$umask`, `global(umask=...)` or the service `UMask=`) is a separate, coarser control that masks permission bits and does not by itself satisfy this recommendation.

- `fileCreateMode` is not a `global()` parameter: rsyslog rejects `global(fileCreateMode=...)` as an unknown parameter and the line has no effect.

- A `fileCreateMode` parameter on the `builtin:omfile` module does not apply to basic-format rules.

#### Remediation

1. Run the following command to list any existing file-creation-mode directives:

```
# grep -PHrs -- '^\h*(\$FileCreateMode\b|[^#]*\bfileCreateMode\h*=)' /etc/rsyslog.conf /etc/rsyslog.d/
```

Remove or correct any `$FileCreateMode` or `fileCreateMode=` line more permissive than `0640`, and remove any `global(fileCreateMode=...)` line, which rsyslog rejects.

2. Create a drop-in file (for example `/etc/rsyslog.d/20-file-create-``mode.conf`) with the following content, setting the mode to `0640` or more restrictive:

```
$FileCreateMode 0640
```

3. Run the following command to restart `rsyslog`:

```
# systemctl restart rsyslog
```

**Note:** On Amazon Linux 2023 the default rules in `/etc/rsyslog.conf` use the basic format, and `/etc/rsyslog.conf` includes the `/etc/rsyslog.d/*.conf` drop-ins before those rules, so a `$FileCreateMode` directive in a drop-in applies to them. An advanced-format `action(type="omfile" ...)` can instead set `fileCreateMode="0640"` on that action.

#### Default Value

No file creation mode is set. `rsyslog.service` sets `UMask=0066`, so rsyslog creates log files with mode 0600; the package also creates `/var/log/messages`, `/var/log/secure`, `/var/log/maillog` and `/var/log/spooler` with umask 066 at install.

#### References

1. NIST SP 800-53:rev5:AU-9 a

2. NIST CSF 2.0: PR.AA-05

3. RSYSLOG.CONF(5)

4. https://www.rsyslog.com/doc/

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-1-2-4"></a>

### 6.1.2.4 Ensure access to rsyslog configuration files is configured (Automated)

*PDF pages 797-799*

> **Derived for automation** (not CIS text): /etc/rsyslog.conf owner=root group=root; /etc/rsyslog.conf mode=u-x,g-wx,o-rwx

#### Profile Applicability

- Level 1 - Server

#### Description

The main rsyslog configuration file `/etc/rsyslog.conf` and the drop-in configuration files ending in `.conf` under `/etc/rsyslog.d/` control how rsyslog collects, filters, stores, and forwards system log data. These files should be owned by root, group-owned by root, and no more permissive than mode 0640, so that they can be modified only by root and are not readable by any account other than root.

#### Rationale

The rsyslog configuration governs which events are recorded and where they are sent. If a non-privileged account can modify these files, it could disable logging of critical events, redirect logs away from a central collector, or alter filters to hide activity, undermining the integrity and availability of the audit trail. Restricting access to root protects the logging configuration from unauthorized tampering and disclosure.

#### Impact

The recommended mode 0640 removes read access for accounts other than root and the root group; rsyslog runs as root and is unaffected. The rsyslog package ships these files world-readable (mode 0644) by default, so applying this recommendation changes their permissions on a default system. This is consistent with the more restrictive 0640 convention already applied to the audit configuration files in this benchmark.

#### Audit

Verify that the rsyslog configuration files are owned by root, group-owned by root, and mode 0640 or more restrictive.

1. Run the following command to list the main configuration file if it is not owned by root, not group-owned by root, or less restrictive than mode 0640:

```
# find /etc/rsyslog.conf -not -type l \( ! -user root -o ! -group root -o -perm /0137 \) 2>/dev/null
```

Nothing should be returned.

2. Run the following command to list any `.conf` drop-in under `/etc/rsyslog.d/` that is not owned by root, not group-owned by root, or less restrictive than mode 0640:

```
# find /etc/rsyslog.d/ -type f -name '*.conf' \( ! -user root -o ! -group root -o -perm /0137 \) 2>/dev/null
```

Nothing should be returned.

**Note:** This recommendation applies when rsyslog is installed. On Amazon Linux 2023 the `cloud-init` package ships `/etc/rsyslog.d/21-``cloudinit.conf` (mode 0644) even when rsyslog is not installed, so step 2 can return that file on a system without rsyslog.

#### Remediation

Run the following commands to set ownership to root:root and remove group write, all access for other accounts, and all execute bits from the rsyslog configuration files, resulting in mode 0640 or more restrictive:

```
# chown root:root /etc/rsyslog.conf
# chmod u-x,g-wx,o-rwx /etc/rsyslog.conf
# find /etc/rsyslog.d/ -type f -name '*.conf' -exec chown root:root {} +
# find /etc/rsyslog.d/ -type f -name '*.conf' -exec chmod u-x,g-wx,o-rwx {} +
```

#### Default Value

`/etc/rsyslog.conf` is mode 0644, owner root, group root (`rsyslog` package). `/etc/rsyslog.d/21-cloudinit.conf` is mode 0644, owner root, group root (`cloud-init` package, present without rsyslog).

#### References

1. NIST SP 800-53:rev5:AU-9 a

2. NIST CSF 2.0: PR.AA-05

3. https://www.rsyslog.com/doc/configuration/index.html

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

The target mode 0640 (owner read and write, group read, no access for other accounts) matches the convention applied to the audit configuration files in this benchmark and is more restrictive than the rsyslog package default of 0644. These are static, administrator-managed configuration files: rsyslog does not recreate them or reset their permissions at runtime, so the hardened mode is durable once applied.

<a id="rec-6-1-2-5"></a>

### 6.1.2.5 Ensure access to the /etc/rsyslog.d directory is configured (Automated)

*PDF pages 800-801*

> **Derived for automation** (not CIS text): /etc/rsyslog.d owner=root group=root; /etc/rsyslog.d mode=g-w,o-w

#### Profile Applicability

- Level 1 - Server

#### Description

The `/etc/rsyslog.d/` directory holds drop-in rsyslog configuration files ending in `.conf`. The directory should be owned by root, group-owned by root, and not writable by any account other than root so that unauthorized users cannot add, remove, or replace rsyslog configuration fragments.

#### Rationale

Because rsyslog reads every .conf file in /etc/rsyslog.d/, an account able to write to this directory could introduce a new configuration fragment that disables logging, changes filters, or redirects log forwarding, without altering any existing file. Restricting write access to the directory to root prevents unauthorized modification of the effective logging configuration.

#### Impact

None. The recommended ownership and permissions match the rsyslog package default (0755 root:root), so applying this recommendation does not change default system behavior.

#### Audit

Verify that the `/etc/rsyslog.d/` directory is owned by root, group-owned by root, and mode 0755 or more restrictive (that is, not group- or world-writable).

Run the following command to list the directory if it is not owned by root, not group-owned by root, or less restrictive than mode 0755:

```
# find /etc/rsyslog.d/ -maxdepth 0 -type d \( ! -user root -o ! -group root -o -perm /0022 \) 2>/dev/null
```

Nothing should be returned.

**Note:** This recommendation applies when rsyslog is installed. On Amazon Linux 2023, `/etc/rsyslog.d/` is also owned by the `cloud-init` package and is present even when rsyslog is not installed.

#### Remediation

Run the following commands to set ownership to root:root and remove group and other write from the directory:

```
# chown root:root /etc/rsyslog.d
# chmod g-w,o-w /etc/rsyslog.d
```

#### Default Value

`/etc/rsyslog.d/` is mode 0755, owner root, group root (owned by the `rsyslog` and `cloud-init` packages).

#### References

1. NIST SP 800-53:rev5:AU-9 a

2. NIST CSF 2.0: PR.AA-05

3. https://www.rsyslog.com/doc/configuration/index.html

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-1-2-6"></a>

### 6.1.2.6 Ensure access to the rsyslog work directory is configured (Automated)

*PDF pages 802-804*

> **Derived for automation** (not CIS text): /var/lib/rsyslog owner=root group=root; /var/lib/rsyslog mode=go-rwx

#### Profile Applicability

- Level 1 - Server

#### Description

rsyslog's work directory, set by the global `$WorkDirectory` or `global(workDirectory=...)` directive and defaulting to `/var/lib/rsyslog`, stores disk-assisted queue spool files. These files can hold buffered log data written to disk when in-memory queues are exhausted or a forwarding action is retrying. The work directory should be owned by root, group-owned by root, and accessible only to root.

#### Rationale

Spooled queue files under the rsyslog work directory can contain log records, potentially including sensitive event data, held on disk before delivery. If the work directory is readable or writable by non-privileged accounts, buffered log data could be disclosed, altered, or deleted before it reaches its destination. Restricting the work directory to root protects buffered log data at rest.

#### Impact

None. The recommended ownership and permissions match the rsyslog package default (0700 root:root), so applying this recommendation does not change default system behavior. If a non-default work directory is configured, the same ownership and mode should be applied to it.

#### Audit

Verify that the rsyslog work directory is owned by root, group-owned by root, and mode 0700 or more restrictive. The work directory is set by the `$WorkDirectory` or `global(workDirectory=...)` directive and defaults to `/var/lib/rsyslog`.

1. Run the following command to determine the configured work directory:

```
# grep -Psi -- '^[^#]*(WorkDirectory|workDirectory)\s*[= ]' /etc/rsyslog.conf /etc/rsyslog.d/*.conf 2>/dev/null
```

If a line is returned, use the path it sets in the next command; if nothing is returned, the default `/var/lib/rsyslog` applies.

2. Run the following command to list the work directory if it is not owned by root, not group-owned by root, or less restrictive than mode 0700 (substitute the configured path if the work directory is set to a non-default location):

```
# find /var/lib/rsyslog -maxdepth 0 -type d \( ! -user root -o ! -group root -o -perm /0077 \) 2>/dev/null
```

Nothing should be returned.

**Note:** If rsyslog is not installed, the work directory may not exist; the command returns nothing and this recommendation is Not Applicable.

#### Remediation

Run the following commands to set ownership to root:root and remove all group and other access from the work directory (substitute a non-default work directory path if configured):

```
# chown root:root /var/lib/rsyslog
# chmod go-rwx /var/lib/rsyslog
```

#### Default Value

`/var/lib/rsyslog` is mode 0700, owner root, group root (`rsyslog` package); `/etc/rsyslog.conf` sets `global(workDirectory="/var/lib/rsyslog")`.

#### References

1. NIST SP 800-53:rev5:AU-9 a

2. NIST CSF 2.0: PR.DS-01

3. https://www.rsyslog.com/doc/rainerscript/global.html

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-1-2-7"></a>

### 6.1.2.7 Ensure rsyslog is not configured as a log server (Automated)

*PDF pages 805-808*

> **Derived for automation** (not CIS text): systemctl restart: rsyslog

#### Profile Applicability

- Level 1 - Server

#### Description

rsyslog can be configured to receive log messages from remote hosts over the network by loading a remote-input module (imtcp, imudp, imptcp, or imrelp) and starting a listener, which makes the host act as a central log server.

#### Rationale

A general-purpose host that is not intended to be a central log collector should not run a syslog listener. Accepting remote log messages opens a network-facing service that increases the attack surface and exposes the host to remote log injection or poisoning (which can corrupt the local log store) and to resource exhaustion from unsolicited traffic. Only hosts explicitly designated and hardened as log servers should receive remote logs.

#### Impact

None for a host that is not intended to receive remote logs. A host intentionally deployed as a central log server is outside the scope of this recommendation and should not apply it.

#### Audit

Review the effective rsyslog configuration and verify the system is not configured to accept incoming logs from remote hosts. A log server may be configured with any of the input modules `imtcp`, `imudp`, `imptcp`, or `imrelp`. Run the following script (it assembles the effective configuration, including non-standard includes, then checks for remote-input modules in both the modern and legacy syntax):

```
#!/usr/bin/env bash

{
   a_conf=(/etc/rsyslog.conf /etc/rsyslog.d/*.conf)
   while IFS= read -r l_inc; do
      for l_f in $l_inc; do
         [ -d "$l_f" ] && a_conf+=("$l_f"/*.conf) || a_conf+=("$l_f")
      done
   done < <(grep -Psoih -- '^\h*(?:\$IncludeConfig\h+|include\h*\(\h*file\h*=\h*"?)\K[^")\h]+' "${a_conf[@]}" 2>/dev/null)
   grep -Psi -- '^\h*module\(load="?(imtcp|imudp|imptcp|imrelp)"?\)' "${a_conf[@]}" 2>/dev/null
   grep -Psi -- '^\h*input\(type="?(imtcp|imudp|imptcp|imrelp)"?' "${a_conf[@]}" 2>/dev/null
   grep -Psi -- '^\h*\$ModLoad\h+(imtcp|imudp|imptcp|imrelp)\b' "${a_conf[@]}" 2>/dev/null
   grep -Psi -- '^\h*\$(InputTCPServerRun|UDPServerRun|InputPTCPServerRun|InputRELPServerRun)\b' "${a_conf[@]}" 2>/dev/null
}
```

Nothing should be returned. If any output is returned, a remote-input module or network listener is configured and the system is acting as a log server, which does not meet this recommendation.

#### Remediation

1. Should any active log server configuration be found by the audit, edit the file(s) where those directives appear (`/etc/rsyslog.conf`, a drop-in under `/etc/rsyslog.d/`, or any non-standard file identified by the audit's configuration discovery) and remove or comment out the remote-input module load, input, and run directives for all of `imtcp`, `imudp`, `imptcp`, and `imrelp`. Ensure none of the following entries are present:

**advanced format**

```
module(load="imtcp")
module(load="imudp")
module(load="imptcp")
module(load="imrelp")
input(type="imtcp" port="514")
input(type="imudp" port="514")
input(type="imptcp" port="514")
input(type="imrelp" port="2514")
```

**deprecated legacy format**

```
$ModLoad imtcp
$ModLoad imudp
$ModLoad imptcp
$ModLoad imrelp
$InputTCPServerRun 514
$UDPServerRun 514
$InputPTCPServerRun 514
$InputRELPServerRun 2514
```

2. Run the following command to restart `rsyslog`:

```
# systemctl restart rsyslog
```

#### Default Value

No remote input is configured; the `imudp` and `imtcp` lines in `/etc/rsyslog.conf` are commented out.

#### References

1. NIST SP 800-53:rev5:CM-7 b

2. NIST CSF 2.0: PR.PS-01

3. https://www.rsyslog.com/doc/index.html

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-6-1-2-8"></a>

### 6.1.2.8 Ensure rsyslog logging rules are configured (Manual)

*PDF pages 809-811*

> **Derived for automation** (not CIS text): systemctl restart: rsyslog

#### Profile Applicability

- Level 1 - Server

#### Description

The `/etc/rsyslog.conf` file and the drop-in files ending in `.conf` under `/etc/rsyslog.d/` specify rsyslog's logging rules: which classes of messages (by facility and severity) are recorded and which files they are written to.

#### Rationale

Security-relevant events, such as authentication successes and failures, privilege escalation, and root activity, are recorded through rsyslog. If logging rules are not configured to capture and retain these events, the records needed for accountability, detection, and investigation may never be written.

#### Audit

1. Run the following script to assemble the effective rsyslog configuration and review the active logging rules; verify appropriate logging is set per site policy:

```
#!/usr/bin/env bash

{
   a_conf=(/etc/rsyslog.conf /etc/rsyslog.d/*.conf)
   while IFS= read -r l_inc; do
      for l_f in $l_inc; do
         [ -d "$l_f" ] && a_conf+=("$l_f"/*.conf) || a_conf+=("$l_f")
      done
   done < <(grep -Psoih -- '^\h*(?:\$IncludeConfig\h+|include\h*\(\h*file\h*=\h*"?)\K[^")\h]+' "${a_conf[@]}" 2>/dev/null)
   grep -Ph -- '^\h*[^#[:space:]]' "${a_conf[@]}" 2>/dev/null
}
```

The active logging rules across the effective configuration are listed. Rules should route the security-relevant facilities (for example authpriv, auth, cron, mail) to log files under `/var/log/` per site policy.

Example output:

```
module(load="imuxsock")
global(workDirectory="/var/lib/rsyslog")
include(file="/etc/rsyslog.d/*.conf" mode="optional") *.info;mail.none;authpriv.none;cron.none    /var/log/messages
authpriv.*                                  /var/log/secure
mail.*                                      -/var/log/maillog
cron.*                                      /var/log/cron
*.emerg                                     :omusrmsg:*
```

2. Run the following command to verify the expected log files exist and are being written to:

```
# ls -l /var/log/
```

Example output:

```
-rw-------.  1 root root  102400 Jul 31 10:15 messages
-rw-------.  1 root root   20480 Jul 31 10:15 secure
-rw-------.  1 root root    8192 Jul 31 10:14 cron
-rw-------.  1 root root    4096 Jul 31 10:10 maillog
```

Recent modification times on the security-relevant log files indicate rsyslog is actively writing to them.

#### Remediation

1. Edit the logging rules in `/etc/rsyslog.conf` and `/etc/rsyslog.d/*.conf` as appropriate for your environment. The following rules are the Amazon Linux 2023 defaults:

```
*.info;mail.none;authpriv.none;cron.none                /var/log/messages authpriv.*                                              /var/log/secure
mail.*                                                  -/var/log/maillog
cron.*                                                  /var/log/cron
*.emerg                                                 :omusrmsg:*
uucp,news.crit                                          /var/log/spooler
local7.*                                                /var/log/boot.log
```

**Note:** The configuration above is shown for example purposes only. Due care should be given to how the organization wishes to store log data.

2. Run the following command to restart `rsyslog`:

```
# systemctl restart rsyslog
```

#### Default Value

`/etc/rsyslog.conf` routes `*.info` (except mail, authpriv and cron) to `/var/log/messages`, `authpriv.*` to `/var/log/secure`, `mail.*` to `/var/log/maillog`, `cron.*` to `/var/log/cron`, `uucp,news.crit` to `/var/log/spooler` and `local7.*` to `/var/log/boot.log`. The `cloud-init` drop-in `/etc/rsyslog.d/21-cloudinit.conf` routes its messages to `/var/log/cloud-init.log`.

#### References

1. NIST SP 800-53:rev5:AU-2 c

2. NIST CSF 2.0: PR.PS-04

3. See the rsyslog.conf(5) man page for more information.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

<a id="rec-6-1-2-9"></a>

### 6.1.2.9 Ensure rsyslog is configured to send logs to a remote log host (Manual)

*PDF pages 812-814*

> **Derived for automation** (not CIS text): systemctl restart: rsyslog

#### Profile Applicability

- Level 1 - Server

#### Description

rsyslog can forward the log events it collects to a remote log host over the network (for example, with an omfwd action), sending a copy of local log data to a central collector for centralized log management.

#### Rationale

Storing log data on a remote host protects log integrity from local attacks. If an attacker gains root access on the local system, they could tamper with or remove log data that is stored on the local system.

#### Impact

Forwarding introduces a dependency on the remote collector and the network path to it; it does not replace local logging. Forwarded log volume consumes network bandwidth and collector storage, which should be sized accordingly.

#### Audit

Run the following script to assemble the effective rsyslog configuration and verify logs are forwarded to a central log host. Both the basic and advanced configuration formats are accepted:

```
#!/usr/bin/env bash

{
   a_conf=(/etc/rsyslog.conf /etc/rsyslog.d/*.conf)
   while IFS= read -r l_inc; do
      for l_f in $l_inc; do
         [ -d "$l_f" ] && a_conf+=("$l_f"/*.conf) || a_conf+=("$l_f")
      done
   done < <(grep -Psoih -- '^\h*(?:\$IncludeConfig\h+|include\h*\(\h*file\h*=\h*"?)\K[^")\h]+' "${a_conf[@]}" 2>/dev/null)
   grep -Psi -- '^\h*[^#]\S*\h+@@\S+' "${a_conf[@]}" 2>/dev/null
   grep -Psi -- '^\h*[^#]*\baction\h*\((?=[^#]*\bprotocol\h*=\h*"?tcp\b)[^#]*\btarget\h*=\h*"?[^#"\h)]+' "${a_conf[@]}" 2>/dev/null
}
```

A forwarding line naming the remote log host should be returned: either a basic-format line or an advanced `omfwd` action that sets `protocol="tcp"`.

Example output:

```
*.* @@loghost.example.com
*.* action(type="omfwd" target="loghost.example.com" port="514" protocol="tcp")
```

**Note:** `@@` denotes a TCP connection and a single `@` denotes UDP. An `omfwd` action uses UDP unless `protocol="tcp"` is set. UDP forwarding does not meet this recommendation.

#### Remediation

1. Edit the `/etc/rsyslog.conf` and `/etc/rsyslog.d/*.conf` files and add a forwarding action (where `loghost.example.com` is the name of your central log host; the `target` directive may be a fully qualified domain name or an IP address):

```
*.* action(type="omfwd" target="loghost.example.com" port="514" protocol="tcp"
           action.resumeRetryCount="100"
           queue.type="LinkedList" queue.size="1000")
```

2. Run the following command to restart `rsyslog`:

```
# systemctl restart rsyslog
```

#### Default Value

No forwarding is configured; the sample `omfwd` rule in `/etc/rsyslog.conf` is commented out.

#### References

1. NIST SP 800-53:rev5:AU-9 (2)

2. NIST CSF 2.0: PR.PS-04

3. See the rsyslog.conf(5) man page for more information.

4. https://www.rsyslog.com/doc/

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.9 Centralize Audit Logs<br>Centralize, to the extent possible, audit log collection and retention across enterprise assets. |  | ● | ● |
| v7 | 6.5 Central Log Management<br>Ensure that appropriate logs are being aggregated to a central log management system for analysis and review. |  | ● | ● |

<a id="rec-6-1-2-10"></a>

### 6.1.2.10 Ensure a rsyslog TLS network stream driver is installed (Automated)

*PDF pages 815-816*

> **Derived for automation** (not CIS text): packages query: rsyslog-openssl; packages install: rsyslog-openssl

#### Profile Applicability

- Level 2 - Server

#### Description

rsyslog encrypts forwarded syslog traffic using a TLS network stream driver, a layer between rsyslog and the transport that provides confidentiality, integrity, and peer authentication for messages sent over the network using the syslog-transport-tls standard. rsyslog supports two drivers: the GnuTLS driver `gtls` (package `rsyslog-``gnutls`) and the OpenSSL driver `ossl` (package `rsyslog-openssl`). Amazon Linux 2023 packages only the OpenSSL driver; `rsyslog-gnutls` is not built for the platform, so `rsyslog-openssl` is the driver package to install.

Installing a TLS network stream driver ensures the capability to forward logs over an encrypted, authenticated channel is available whenever remote forwarding is used.

#### Rationale

Traditional syslog forwarding is a clear-text protocol, so anyone able to observe the network can read forwarded log data. A TLS network stream driver implements the SSL/TLS protocols that encrypt syslog communication in transit and authenticate the remote peer. The driver package must be installed before rsyslog can select a TLS driver, so installing `rsyslog-openssl` is the prerequisite for any encrypted forwarding configuration.

#### Impact

Installing a TLS driver package enables, but does not by itself activate, encrypted forwarding; it must be paired with driver, CA, and (for mutual authentication) certificate configuration. Once TLS forwarding is enabled, ongoing certificate lifecycle management is required: an expired or misconfigured certificate or trust path will cause forwarding to fail until the trust chain is restored.

#### Audit

Run the following command to verify the `rsyslog-openssl` package, which provides the OpenSSL (`ossl`) TLS network stream driver, is installed:

```
# rpm -q rsyslog-openssl
```

Example output:

```
rsyslog-openssl-8.2204.0-3.amzn2023.0.4.x86_64
```

A package name and version should be returned.

#### Remediation

Run the following command to install the `rsyslog-openssl` package, which provides the OpenSSL (`ossl`) driver:

```
# dnf install rsyslog-openssl
```

**Note:** `rsyslog-gnutls` is not available for Amazon Linux 2023.

#### Default Value

Not installed. rsyslog is not installed by default, and the `rsyslog-openssl` driver package is not installed with it.

#### References

1. NIST SP 800-53:rev5:SC-8 (1)

2. NIST CSF 2.0: PR.DS-02

3. https://www.rsyslog.com/doc/concepts/netstrm_drvr.html

4. https://www.rsyslog.com/doc/tutorials/tls.html

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

<a id="rec-6-1-2-11"></a>

### 6.1.2.11 Ensure rsyslog network forwarding uses TLS (Automated)

*PDF pages 817-820*

> **Derived for automation** (not CIS text): systemctl restart: rsyslog

#### Profile Applicability

- Level 2 - Server

#### Description

When rsyslog forwards logs to a remote host, the omfwd output action can wrap the connection in TLS by selecting a TLS network stream driver (`gtls` or `ossl`; Amazon Linux 2023 provides `ossl`), running that driver in TLS-only mode, and setting a peer authentication mode. The driver may be selected globally (`DefaultNetstreamDriver`) or per action (`StreamDriver`), using either the modern advanced (`global(...)` / `action(...)`) syntax or the legacy `$`-directive syntax. This recommendation applies only where rsyslog forwards to a remote host; hosts that do not forward syslog over the network may document it as Not Applicable.

#### Rationale

If forwarding is not wrapped in TLS, syslog traffic crosses the network in clear text and is subject to interception, modification, or silent loss. Selecting a TLS stream driver and forcing TLS-only mode ensures the connection is encrypted, and setting an authentication mode ensures rsyslog will only deliver logs to a verified remote peer, defeating passive sniffing and man-in-the-middle attacks against the log stream.

#### Impact

Enabling TLS forwarding requires that the remote collector also accept TLS on the encrypted port and that the necessary CA (and, for mutual authentication, client certificate and key) material be present and current. Using TLS-only mode means forwarding will not silently fall back to clear text: if the TLS handshake fails, messages queue or drop rather than being sent unencrypted, so certificate or connectivity problems become forwarding outages until corrected.

#### Audit

Verify that rsyslog forwards logs over TLS. A compliant forwarding action selects a TLS network stream driver (`gtls` or `ossl`; Amazon Linux 2023 provides only `ossl`), runs it in TLS-only mode, and sets a peer authentication mode. All three elements must be in effect for the same forwarding action, either set on the action or inherited from the global settings. The checks accept either driver and both the modern advanced syntax (`global(...)` / `action(...)`) and the legacy `$`-directive syntax; legacy directives are deprecated and should be migrated to the advanced format.

1. Identify all active rsyslog configuration files. In addition to `/etc/rsyslog.conf` and the `.conf` drop-ins under `/etc/rsyslog.d/`, rsyslog may include further files via `$IncludeConfig` or `include()`. Run the following command and include any files it returns in the searches below:

```
# grep -Psoih -- '^\h*(?:\$IncludeConfig\h+|include\h*\(\h*file\h*=\h*"?)\K[^")\h]+' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
```

On a system that uses only the standard configuration paths, nothing is returned.

2. Run the following command to verify a TLS network stream driver (`gtls` or `ossl`) is selected:

```
# grep -Psi --
'^[^#]*(StreamDriver|DefaultNetstreamDriver)(\.Name)?\s*[= ]\s*"?(gtls|ossl)"?' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
```

A line setting the driver to `gtls` or `ossl` should be returned (for example `StreamDriver="gtls"`, or the legacy `$DefaultNetstreamDriver gtls`).

3. Run the following command to verify the driver runs in TLS-only mode (mode `1`):

```
# grep -Psi -- '^[^#]*(StreamDriverMode\s*=\s*"?1"?|ActionSendStreamDriverMode\s+1)' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
```

A line setting the driver mode to `1` should be returned (for example `StreamDriverMode="1"`, or the legacy `$ActionSendStreamDriverMode 1`).

4. Run the following command to verify a peer authentication mode is set:

```
# grep -Psi -- '^[^#]*(StreamDriverAuthMode\s*=\s*"?(x509/name|x509/certvalid|x509/fingerprint|anon)"?|ActionSendStreamDriverAuthMode\s+(x509/name|x509/certvalid|x509/fingerprint|anon))' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
```

A line setting the authentication mode should be returned (for example `StreamDriverAuthMode="x509/name"`, or the legacy `$ActionSendStreamDriverAuthMode x509/name`). `x509/name` is recommended because it validates the remote certificate chain and matches the peer identity; `anon` encrypts but does not authenticate the peer and should be avoided in production.

5. Run the following command to review the port the forwarding action targets:

```
# grep -Psi -- '^[^#]*(port\s*=\s*"?6514"?|:6514)' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
```

The IANA port for syslog over TLS is `6514` (for example `port="6514"`, or the legacy `@@loghost:6514`); a different port is acceptable where the log host uses one.

The elements in steps 2 to 4 must all be in effect for the same forwarding action.

#### Remediation

Configure rsyslog to forward over TLS using a drop-in file, the recommended method for local rsyslog configuration, and ensure no plaintext forwarding action remains.

1. Run the following command to locate any existing forwarding actions for review:

```
# grep -PHns -- 'type="omfwd"|^\h*[^#]*@' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
```

2. In each file returned, remove or convert to TLS any forwarding action that is not already TLS-secured, so the only remaining forwarding path uses TLS.

3. Create a drop-in file such as `/etc/rsyslog.d/60-forward-tls.conf` with the TLS forwarding configuration. The example below uses the OpenSSL driver (`ossl`), the driver available on Amazon Linux 2023:

```
# Select the TLS driver and trust material globally
global(
  DefaultNetstreamDriver="ossl"
  DefaultNetstreamDriverCAFile="/etc/pki/tls/certs/ca-bundle.crt"
)

# Forward all messages to the remote collector over TLS only
*.* action(type="omfwd"
           target="loghost.example.com" port="6514" protocol="tcp"
           StreamDriver="ossl"
           StreamDriverMode="1"
           StreamDriverAuthMode="x509/name"
           StreamDriverPermittedPeers="loghost.example.com"
           action.resumeRetryCount="100"
           queue.type="LinkedList" queue.size="1000")
```

4. Run the following command to restart `rsyslog`:

```
# systemctl restart rsyslog
```

#### Default Value

No TLS driver configured; forwarding, if any, is plain TCP or UDP in clear text.

#### References

1. NIST SP 800-53:rev5:SC-8 (1)

2. NIST CSF 2.0: PR.DS-02

3. https://www.rsyslog.com/doc/tutorials/tls_cert_client.html

4. https://www.rsyslog.com/doc/concepts/netstrm_drvr.html

5. https://www.rsyslog.com/doc/configuration/modules/omfwd.html

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

<a id="rec-6-1-2-12"></a>

### 6.1.2.12 Ensure rsyslog TLS CA certificate is configured (Manual)

*PDF pages 821-824*

> **Derived for automation** (not CIS text): systemctl restart: rsyslog

#### Profile Applicability

- Level 2 - Server

#### Description

When rsyslog forwards logs over TLS, it uses a Certificate Authority (CA) certificate to verify the remote collector's TLS certificate. The CA is specified with the global `DefaultNetstreamDriverCAFile` directive, or per action with `StreamDriver.CAFile` (rsyslog 8.2108.0 and later). For mutual authentication, the client also presents its own certificate and key (`DefaultNetstreamDriverCertFile` / `DefaultNetstreamDriverKeyFile`, or the per-action `StreamDriver.CertFile` / `StreamDriver.KeyFile`). This recommendation applies where rsyslog forwards over TLS.

#### Rationale

A trusted CA certificate ensures rsyslog only connects to log servers whose TLS certificates are signed by a known, trusted authority. Without a properly configured CA, forwarding can proceed without verifying the server's identity, exposing the host to man-in-the-middle attacks that intercept, tamper with, or silently discard forwarded logs, resulting in undetected data leakage or loss of audit-trail integrity.

#### Impact

A CA certificate (and, for mutual authentication, a client certificate and key) must be provisioned and kept current. If the referenced file is missing, expired, or points to the wrong path, TLS forwarding fails until the trust chain is restored. On systems with SELinux enforcing, a CA file placed outside the paths rsyslogd is allowed to read will be blocked even when ownership and permissions are correct, so custom certificate locations require an SELinux file-context adjustment in addition to the rsyslog configuration.

#### Audit

Verify that rsyslog is configured with a trusted CA certificate for TLS forwarding. The CA certificate may be set globally with `DefaultNetstreamDriverCAFile` or per forwarding action with `StreamDriver.CAFile` (rsyslog 8.2108.0 and later); either form satisfies this recommendation. Both the modern advanced syntax and the legacy `$`-directive syntax are accepted; legacy directives are deprecated and should be migrated when possible.

1. Identify all active rsyslog configuration files. In addition to `/etc/rsyslog.conf` and the `.conf` drop-ins under `/etc/rsyslog.d/`, rsyslog may include further files via `$IncludeConfig` or `include()`. Run the following command and include any files it returns in the search below:

```
# grep -Psoih -- '^\h*(?:\$IncludeConfig\h+|include\h*\(\h*file\h*=\h*"?)\K[^")\h]+' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
```

On a system that uses only the standard configuration paths, nothing is returned.

2. Run the following command to verify a CA certificate file is configured:

```
# grep -Psi -- '^[^#]*(DefaultNetstreamDriverCAFile|StreamDriver\.CAFile)\s*[= ]' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
```

A line naming a CA certificate file should be returned (for example `DefaultNetstreamDriverCAFile="/etc/pki/tls/certs/ca-bundle.crt"`).

3. For each CA file configured in step 2, run the following command to confirm the file exists and is a readable certificate (substitute the path returned above):

```
# openssl x509 -in /etc/pki/tls/certs/ca-bundle.crt -noout -subject
```

A certificate subject line should be returned (for example `subject=C = US, O =` `Example, CN = Example Logging CA`). If the file is missing or unreadable, or `openssl` reports an error, the CA certificate is not correctly configured.

Confirm the CA originates from a known, trusted authority appropriate to the environment and local site policy: a public CA or an organization-managed internal enterprise CA. Avoid ad-hoc or untrusted self-signed certificates in production; the steps above confirm a CA file is configured and readable but do not establish that the issuing authority is trusted.

#### Remediation

Configure rsyslog with the CA certificate that signs the remote log server's TLS certificate.

1. Add the global CA directive to the drop-in file that defines the TLS forwarding action (for example `/etc/rsyslog.d/60-forward-tls.conf`):

```
global(DefaultNetstreamDriverCAFile="/etc/pki/tls/certs/ca-bundle.crt")
```

Set the path to the CA that signed the log server certificate: use the system trust bundle `/etc/pki/tls/certs/ca-bundle.crt` when the server certificate chains to a CA already in the system trust store, or a dedicated CA file (for example `/etc/pki/rsyslog/ca.pem`) for an internal certificate authority.

2. Run the following command to restart `rsyslog`:

```
# systemctl restart rsyslog
```

**Note:** On rsyslog 8.2108.0 and later (Amazon Linux 2023 provides 8.2204), the CA may instead be set per forwarding action with `StreamDriver.CAFile="..."` inside the `action(type="omfwd" ...)` block, preferred when different targets use different CA chains.

If a non-default CA path is used on a system with SELinux in enforcing mode, label the path so rsyslogd can read it, for example:

```
# semanage fcontext -a -t cert_t '/etc/pki/rsyslog(/.*)?'
# restorecon -Rv /etc/pki/rsyslog
```

#### Default Value

No CA certificate is configured. The system trust bundle `/etc/pki/tls/certs/ca-``bundle.crt` is present.

#### References

1. NIST SP 800-53:rev5:SC-23 (5)

2. NIST CSF 2.0: PR.PS-04

3. https://www.rsyslog.com/doc/tutorials/tls_cert_ca.html

4. https://www.rsyslog.com/doc/tutorials/tls.html

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

#### Additional Information

On EL-family systems the default MAC framework is SELinux, and rsyslogd runs confined in the rsyslogd_t domain. Certificates under the system trust store (/etc/pki/tls/certs/, /etc/pki/ca-trust/) are readable by default. A CA or key file placed elsewhere may be denied by SELinux even with correct ownership and permissions, producing TLS handshake failures rather than an obvious permission error. Diagnose with ausearch -m avc -c rsyslogd or journalctl (look for AVC ... denied ... comm="rsyslogd"), and relabel custom paths with semanage fcontext + restorecon as shown in the remediation. On Amazon Linux 2023, SELinux is in permissive mode by default, so such denials are logged but not enforced unless enforcing mode is configured.

<a id="rec-6-1-2-13"></a>

### 6.1.2.13 Ensure rsyslog TLS client certificate is configured (Manual)

*PDF pages 825-827*

> **Derived for automation** (not CIS text): systemctl restart: rsyslog; /etc/pki/tls/private/rsyslog-client.key mode=0600

#### Profile Applicability

- Level 2 - Server

#### Description

In mutual (two-way) TLS, the rsyslog forwarding client presents its own X.509 certificate and private key so the receiving log server can authenticate it, in addition to the client verifying the server against a trusted CA. The client certificate and key are configured with the modern advanced parameters `DefaultNetstreamDriverCertFile` / `DefaultNetstreamDriverKeyFile` (or the per-action `StreamDriver.CertFile` / `StreamDriver.KeyFile`), or the equivalent legacy `$DefaultNetstreamDriverCertFile` / `$DefaultNetstreamDriverKeyFile` directives.

#### Rationale

With one-way TLS the forwarding client verifies the receiver, but the receiver cannot verify the forwarder: any host that can reach the collector and present a certificate chaining to a trusted CA (or connect with an anonymous authentication mode) can establish a session and inject log records. Configuring a client certificate enables mutual authentication so the receiving log server can confirm the identity of each connecting forwarder, preventing unauthorized or spoofed hosts from injecting or poisoning the central log store.

#### Impact

Mutual TLS requires a client certificate and key on each forwarding host and the corresponding client identity to be authorized on the receiving log server, and those certificates must be maintained and rotated. A missing, mismatched, or expired client certificate will prevent the forwarder from connecting, interrupting log delivery until it is corrected.

#### Audit

This recommendation applies only where rsyslog forwards logs over TLS.

Verify that rsyslog presents a client certificate and private key for mutual TLS authentication. The certificate and key may be set globally (`DefaultNetstreamDriverCertFile` / `DefaultNetstreamDriverKeyFile`) or per forwarding action (`StreamDriver.CertFile` / `StreamDriver.KeyFile`); either form satisfies this recommendation. Legacy `$`-directive forms are also accepted but are deprecated and should be migrated to the advanced format.

1. Identify all active rsyslog configuration files. In addition to `/etc/rsyslog.conf` and the `.conf` drop-ins under `/etc/rsyslog.d/`, rsyslog may include further files via `$IncludeConfig` or `include()`. Run the following command and include any files it returns in the searches below:

```
# grep -Psoih -- '^\h*(?:\$IncludeConfig\h+|include\h*\(\h*file\h*=\h*"?)\K[^")\h]+' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
```

On a system that uses only the standard configuration paths, nothing is returned.

2. Run the following command to verify a client certificate file is configured:

```
# grep -Psi -- '(DefaultNetstreamDriverCertFile|StreamDriver\.CertFile)\h*[= ]' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
```

A line naming a client certificate file should be returned (for example `DefaultNetstreamDriverCertFile="/etc/pki/tls/certs/rsyslog-``client.crt"`).

3. Run the following command to verify a client private key file is configured:

```
# grep -Psi -- '(DefaultNetstreamDriverKeyFile|StreamDriver\.KeyFile)\h*[= ]' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
```

A line naming a private key file should be returned (for example `DefaultNetstreamDriverKeyFile="/etc/pki/tls/private/rsyslog-``client.key"`).

4. For the certificate and key files configured in steps 2 and 3, run the following command to confirm each file exists and to check the private key's ownership and access (substitute the paths returned above):

```
# ls -l /etc/pki/tls/certs/rsyslog-client.crt /etc/pki/tls/private/rsyslog-client.key
```

Both files should exist. The private key file should be owned by `root` and not readable by group or other (for example `-rw------- 1 root root`).

Confirm the client certificate is issued by a certificate authority the receiving log server trusts and matches the forwarding host's identity.

#### Remediation

Provision a client certificate and private key issued by a CA the receiving log server trusts, then configure rsyslog to present them.

1. Add the following to a drop-in such as `/etc/rsyslog.d/60-forward-``tls.conf`:

```
global(
  DefaultNetstreamDriver="ossl"
  DefaultNetstreamDriverCAFile="/etc/pki/tls/certs/ca-bundle.crt"
  DefaultNetstreamDriverCertFile="/etc/pki/tls/certs/rsyslog-client.crt"
  DefaultNetstreamDriverKeyFile="/etc/pki/tls/private/rsyslog-client.key"
)
```

2. Run the following command to restrict permissions on the private key:

```
# chmod 0600 /etc/pki/tls/private/rsyslog-client.key
```

3. Run the following command to restart `rsyslog`:

```
# systemctl restart rsyslog
```

On the receiving log server, require and authorize client certificates (for example `StreamDriverAuthMode="x509/name"` with an appropriate `permittedPeer` list) so only authenticated forwarders may connect.

#### Default Value

No client certificate or private key is configured.

#### References

1. NIST SP 800-53:rev5:IA-3 (1)

2. NIST CSF 2.0: PR.AA-03

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 1.8 Utilize Client Certificates to Authenticate Hardware Assets<br>Use client certificates to authenticate hardware assets connecting to the organization's trusted network. |  |  | ● |

<a id="rec-6-1-2-14"></a>

### 6.1.2.14 Ensure logrotate is configured (Manual)

*PDF pages 828-830*

#### Profile Applicability

- Level 1 - Server

#### Description

logrotate manages the automatic rotation, compression, and removal of log files so they do not grow without bound. The log files produced by rsyslog are rotated according to `/etc/logrotate.conf` and the drop-in files under `/etc/logrotate.d/`. On Amazon Linux 2023 the rsyslog log files are listed in `/etc/logrotate.d/rsyslog`, provided by the `rsyslog-logrotate` package.

#### Rationale

Without log rotation, log files grow without bound and can consume all available space on their filesystem, disrupting logging itself and other services that share that filesystem. Rotating and aging logs bounds disk use while retaining recent records for the period required by site policy.

#### Impact

Enforcing log rotation ages out and removes log files once they pass the configured retention window. If the rotation and retention settings are more aggressive than the organization's requirements, historical logs needed for investigation or compliance may be removed prematurely; retention should be set to satisfy the applicable log-retention policy.

#### Audit

Run the following command to review the configured log rotation settings across the main configuration file and the drop-in files:

```
# grep -PH '^\h*(daily|weekly|monthly|rotate|maxage|compress|create)\b' /etc/logrotate.conf /etc/logrotate.d/*
```

The output should show a rotation schedule (for example `daily`, `weekly`, or `monthly`), a bounded retention count (`rotate`), and, where required by site policy, a maximum age (`maxage`) and compression (`compress`). Verify the settings meet the organization's log-retention policy.

Example output:

```
/etc/logrotate.conf:weekly
/etc/logrotate.conf:rotate 13
/etc/logrotate.conf:maxage 90
/etc/logrotate.conf:compress
/etc/logrotate.conf:create
```

#### Remediation

Edit `/etc/logrotate.conf` (and any files under `/etc/logrotate.d/`) to rotate logs on a fixed schedule, retain a bounded number of rotations, compress old logs, and set a maximum age. Apply the following baseline in `/etc/logrotate.conf`:

```
# rotate log files weekly
weekly

# keep 13 weeks of backlogs
rotate 13

# remove rotated logs older than 90 days
maxage 90

# compress rotated logs
compress

# create new (empty) log files after rotating old ones
create
```

**Note:**

- Tune the `weekly`, `rotate`, and `maxage` values to your organization's log-retention policy; the values above are a recommended starting point.

- On Amazon Linux 2023, `/etc/logrotate.d/rsyslog` comes from the `rsyslog-logrotate` package, which `dnf` installs with `rsyslog` as a weak dependency. Where weak dependencies are disabled (`install_weak_deps=False`), install it with `dnf` `install rsyslog-logrotate`; otherwise the rsyslog log files are not rotated.

- `/etc/logrotate.d/rsyslog` lists `/var/log/cron`, `/var/log/maillog`, `/var/log/messages`, `/var/log/secure` and `/var/log/spooler`. `/var/log/boot.log`, written by the default `local7.*` rule, is not rotated unless it is added.

#### Default Value

`logrotate` is installed and runs from `logrotate.timer`. `/etc/logrotate.conf` sets `weekly`, `rotate 4`, `create` and `dateext`; `compress` is commented out and no `maxage` is set.

#### References

1. NIST SP 800-53:rev5:AU-4

2. NIST CSF 2.0: PR.IR-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. | ● | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

#### Additional Information

If no `maxage` setting is set for `logrotate` a situation can occur where `logrotate` is interrupted and fails to delete rotated log files. It is recommended to set this to a value greater than the longest any log file should exist on your system to ensure that any such log file is removed but standard rotation settings are not overridden.

## 6.1.3 Configure Logfiles

The Recommendations in this subsection restrict access to log files so their contents cannot be read, modified, or removed by unauthorized users. Log files are typically stored under `/var/log/`, though applications may write elsewhere; they record information from the many services on the local system (and, where a centralized log server is used, from other systems) and frequently contain sensitive information, so their access must be controlled. Access requirements vary by log class: sensitive system and authentication logs are held most strictly, while login-accounting, journal, and package or cloud logs follow their platform defaults.

<a id="rec-6-1-3-1"></a>

### 6.1.3.1 Ensure access to all logfiles has been configured (Automated)

*PDF pages 832-837*

#### Profile Applicability

- Level 1 - Server

#### Description

Log files contain information from many services on the local system, or in the event of a centralized log server, other systems' logs as well.

In general log files are found in `/var/log/`, although applications can be configured to store logs elsewhere. Should your application store logs in another location, apply the same audit to that location.

#### Rationale

It is important that log files have the correct permissions to ensure that sensitive data is protected and that only the appropriate users / groups have access to them.

#### Impact

Tightening permissions and ownership on files under `/var/log/` can disrupt services or tooling that rely on broader access. The remediation is applied per file type and is non-destructive, but capture its output in case a service's logging needs to be reconfigured.

#### Audit

Log files under `/var/log/` do not all share the same expected access: login-accounting, systemd journal, and package or cloud logs each have different owner, group, and mode requirements from the general system logs. The intent is to keep sensitive log data (the system and authentication logs) from being read or altered by unauthorized users, while accepting each platform's own default access for non-sensitive logs so that compliance stays stable across log rotation and reboot.

A file is compliant when its mode is the value shown (or more restrictive) and its owner and group are among those listed for its class:

**Log file(s)** **Owner** **Group** **Mode (or** **more** **restrictive****)**

General system logs: `messages`, `syslog`, `secure*`, `auth.log`, and `root` or `syslog` `root` or `adm` `0640` any other `/var/log` log not covered below

Login accounting: `wtmp*`, `btmp*`, `lastlog*` `root` `root` or `utmp` `0664`

systemd journal: `*.journal`, `*.journal~` `root` `root` or `systemd-``journal` `0640`

Documentation link: `README` (the systemd symlink to `/usr/share/doc/systemd/READM``E.logs`) `root` `root` `0644`

Package-manager logs: files written by the system package manager: `/var/log/apt/*` (apt), `/var/log/dnf.*`, `/var/log/dnf5.log`, `/var/log/hawkey.log*` (dnf/dnf5), `/var/log/zypp/*` and `/var/log/zypper.log*` (zypper), `/var/log/yum.log*` (legacy yum) `root` `root` or `adm` `0644`

Cloud or agent logs: `cloud-``init.log*`, `localmessages*`, `waagent.log*` `root` or `syslog` `root` or `adm` `0644`

Service-account logs: a log written by a dedicated service account (an account whose login shell is not listed in `/etc/shells`) that account, `root`, or `syslog` that account's group, `root`, or `adm` `0640` Run the following command to list every file under `/var/log/` whose mode, owner, or group differs from the strictest baseline (mode `0640`, owner `root`, group `root`); these are the files to compare against the table. The output columns are the file name, owner, group, and octal mode, matching the table order:

```
# find -L /var/log -type f \( -perm /0137 -o ! -user root -o ! -group root \) -exec stat -Lc '%n %U %G %#a' {} +
```

For each file returned, find its class in the table and confirm its mode is the listed value (or more restrictive) and its owner and group are among those listed. Files that are not returned are already mode `0640` or more restrictive, owned by `root`, and group-owned by `root`, and need no further review.

Example output (`README` is returned because its target is mode `0644`, and `wtmp` because it is group `utmp` and mode `0664`; both match the access expected for their class, so they are compliant. A general system log returned at `0644` would not be compliant, because it would be world-readable):

```
/var/log/README root root 0644
/var/log/wtmp root utmp 0664
```

Any returned file whose mode, owner, or group does not match its class does not meet this recommendation. Application logs stored outside `/var/log/` should be held to the equivalent standard for their class.

#### Remediation

Log file access is most reliably enforced at the point of creation: if the mechanism that creates each log sets the correct mode and ownership, new and rotated logs are born compliant and the state does not drift back on the next rotation or reboot. Correct the creating mechanism first, then adjust any existing files.

1. Configure the log-creating mechanisms so new logs are created with restrictive access:

- For the general system and authentication logs written by rsyslog, set the file creation mode to `0640` or more restrictive (see the recommendation for configuring the rsyslog log file creation mode).

- For the sysstat data files under `/var/log/sa/`, set `UMASK=0027` in `/etc/sysconfig/sysstat` so new daily files are created mode `0640`.

- For the chrony logs under `/var/log/chrony/` (written because `/etc/chrony.conf` sets `log measurements statistics` `tracking` on Amazon Linux 2023), create a systemd drop-in for `chronyd.service` that sets `UMask=0027` (for example `/etc/systemd/system/chronyd.service.d/60-umask.conf` containing `[Service]` and `UMask=0027`), then run `systemctl` `daemon-reload` and restart `chronyd`, so new logs are created mode `0640`. If the chrony logs are not needed, remove the `log` directive instead.

- systemd journal files are created mode `0640`, group `systemd-journal` by systemd-journald; no change is required.

- For logs rotated by logrotate, use a `create` directive with the correct mode and ownership so rotated files retain the restrictive access (see the recommendation for configuring logrotate).

2. Correct existing files. For each file returned by the Audit, set its mode and ownership to match its class in the table. For a general system or authentication log that is more permissive than `0640`, or not owned by `root:root`, run the following commands to restrict its access and set its ownership:

```
# chmod u-x,g-wx,o-rwx <file>
# chown root:root <file>
```

For the other classes, apply the corresponding values instead:

- Login accounting (`wtmp*`, `btmp*`, `lastlog*`): mode `0664` or more restrictive, group `utmp`.

- systemd journal (`*.journal`, `*.journal~`): group `systemd-journal`.

- `README`: no change; it is a link to a package documentation file.

- Package-manager logs (files written by the system package manager, e.g. `/var/log/apt/`, `/var/log/dnf.*`, `/var/log/dnf5.log`, `/var/log/zypp/`): mode `0644` or more restrictive, group `root` or `adm`.

- Cloud or agent logs (`cloud-init.log*`, `localmessages*`, `waagent.log*`): mode `0644` or more restrictive.

- Service-account logs: keep that account as the owner and group; only remove world and any excess access. Do not force `root` ownership, as it can break the service that writes the log.

3. Re-run the Audit to confirm no files remain.

**Note:**

- Each class's ceiling matches the platform's default creation mode, so a file corrected to its class value stays compliant when the service or logrotate recreates it, provided the creating mechanism in step 1 is set correctly. Applying step 2 without step 1 may allow a sensitive log to be recreated world-readable on the next rotation.

- On Amazon Linux 2023, if `systemctl restart` `chronyd` fails with `ln: failed to create symbolic` `link '/run/chrony.d/ntp-pool.sources': File` `exists`, remove that link (`rm /run/chrony.d/ntp-``pool.sources`) and run `systemctl start chronyd`; the service recreates it.

#### Default Value

On a default Amazon Linux 2023 system, `/var/log/README` (the systemd documentation link) and the sysstat files `/var/log/sa/saDD` are mode 0644, owner root, group root (`/etc/sysconfig/sysstat` sets `UMASK=0022`); the dnf and hawkey logs are 0644 root:root; `wtmp` and `lastlog` are 0664 and `btmp` is 0660, group `utmp`; `cloud-init.log` and `cloud-init-output.log` are 0640 root:adm; journal files are 0640 root:systemd-journal; the chrony logs under `/var/log/chrony/` are 0644 chrony:chrony (`chronyd` runs with umask `0022`).

#### References

1. NIST SP 800-53:rev5:AU-9 a

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

## 6.2 System Auditing

The Recommendations in this subsection cover the Linux Auditing System: the audit daemon, audit data retention, audit rules, and access to the audit files.

The Linux Auditing System operates on a set of rules that collects certain types of system activity to facilitate incident investigation, detect unauthorized access or modification of data. By default events will be logged to `/var/log/audit/audit.log`, which can be configured in `/etc/audit/auditd.conf`.

The following types of audit rules can be specified:

- Control rules: Configuration of the auditing system.

- File system rules: Allow the auditing of access to a particular file or a directory. Also known as file watches.

- System call rules: Allow logging of system calls that any specified program makes.

Audit rules can be set:

- On the command line using the `auditctl` utility. These rules are not persistent across reboots.

- In `/etc/audit/audit.rules`. These rules have to be merged and loaded before they are active.

**Note:**

- For 64 bit systems that have `arch` as a rule parameter, you will need two rules: one for 64 bit and one for 32 bit systems calls. For 32 bit systems, only one rule is needed.

- If the auditing system is configured to be locked (`-e 2`), a system reboot will be required in order to load any changes.

- Key names are optional on the rules and are not used by the audit procedures. The usage of key names is highly recommended as it facilitates organization and searching; as such, all remediation steps will have key names supplied.

- It is best practice to store the rules, in number prepended files, in `/etc/audit/rules.d/`. Rules must end in a `.rules` suffix. This then requires the use of `augenrules` to merge all the rules into `/etc/audit/audit.rules` based on their alphabetical (lexical) sort order. All benchmark recommendations follow this best practice for remediation, specifically using the prefix of `50` which is center weighed if all rule sets make use of the number prepending naming convention.

- Your system may have been customized to change the default `UID_MIN`. All sample output uses `1000`, but the audit procedures do not depend on this value. To confirm the `UID_MIN` for your system, run the following command: `awk '/^\s*UID_MIN/{print $2}'` `/etc/login.defs`

**Normalization**

The Audit system normalizes some entries, so when you look at the sample output keep in mind that:

- With regards to users whose login UID is not set, the values `-1` / `unset` / `4294967295` are equivalent and normalized to `-1`.

- When comparing field types and both sides of the comparison is valid fields types, such as `euid!=uid`, then the auditing system may normalize such that the output is `uid!=euid`.

- Some parts of the rule may be rearranged whilst others are dependent on previous syntax. For example, the following two statements are the same:

```
-a always,exit -F arch=b64 -S execve -C uid!=euid -F auid!=-1 -F key=user_emulation
```

and

```
-a always,exit -F arch=b64 -C euid!=uid -F auid!=unset -S execve -k user_emulation
```

**Capacity planning**

The recommendations in this section implement auditing policies that not only produce large quantities of logged data, but may also negatively impact system performance. Capacity planning is critical in order not to adversely impact production environments.

- Disk space. If a significantly large set of events are captured, additional on system or off system storage may need to be allocated. If the logs are not sent to a remote log server, ensure that log rotation is implemented else the disk will fill up and the system will halt. Even when logs are sent to a log server, ensure sufficient disk space to allow caching of logs in the case of temporary network outages.

- Disk IO. It is not just the amount of data collected that should be considered, but the rate at which logs are generated.

- CPU overhead. System call rules might incur considerable CPU overhead. Test the systems open/close syscalls per second with and without the rules to gauge the impact of the rules.

## 6.2.1 Configure auditd Service

The Recommendations in this subsection cover baseline configuration of the Linux Audit daemon (`auditd`) service: installing the `audit` and `audit-libs` packages, enabling auditing early in the boot process (`audit=1`), setting an adequate kernel audit backlog limit (`audit_backlog_limit=`), and ensuring the `auditd` service is enabled and active.

The `audit=1` and `audit_backlog_limit=` settings are kernel boot parameters. These recommendations assume the `grub2` bootloader and use `grubby` to read the effective boot entries, with `/etc/default/grub` as the configuration file the audits also check; if a different bootloader is in use, apply the equivalent settings for that loader. On Amazon Linux 2023, `/etc/default/grub` has no `GRUB_CMDLINE_LINUX=` line by default (it sets only `GRUB_CMDLINE_LINUX_DEFAULT`), and new kernels take their boot options from `/etc/kernel/cmdline`, which `grubby --update-kernel ALL` keeps up to date. Changes to kernel boot parameters take effect on the next reboot.

<a id="rec-6-2-1-1"></a>

### 6.2.1.1 Ensure auditd packages are installed (Automated)

*PDF pages 841-842*

> **Derived for automation** (not CIS text): packages query: audit audit-libs; packages install: audit audit-libs

#### Profile Applicability

- Level 2 - Server

#### Description

`audit` is the userspace component of the Linux Auditing System. It is responsible for writing audit records to disk.

#### Rationale

The capturing of system events provides system administrators with information to allow them to determine if unauthorized access to their system is occurring.

#### Impact

With `auditd` installed and running, the system records audit events, which consumes some CPU and disk space for the audit logs; size audit log storage and retention accordingly.

#### Audit

Run the following command to verify that the `audit` and `audit-libs` packages are installed:

```
# rpm -q audit audit-libs
```

Verify the output includes:

```
audit-<version>
audit-libs-<version>
```

#### Remediation

Run the following command to install `audit` and `audit-libs`:

```
# dnf install audit audit-libs
```

#### Default Value

`audit` and `audit-libs` are installed (`audit-3.1.5-1.amzn2023.0.1`).

#### References

1. NIST SP 800-53:rev5:AU-12 a

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

<a id="rec-6-2-1-2"></a>

### 6.2.1.2 Ensure auditing for processes that start prior to auditd is enabled (Automated)

*PDF pages 843-845*

#### Profile Applicability

- Level 2 - Server

#### Description

The `audit=1` kernel boot parameter enables the Linux Auditing System early in the boot process, before the `auditd` service starts.

#### Rationale

Audit events need to be captured on processes that start up prior to `auditd`, so that potential malicious activity cannot go undetected.

#### Impact

Auditing processes that start before `auditd` increases the volume of audit records captured during early boot.

#### Audit

Both of the following must be true.

1. Run the following command to verify the `audit=1` parameter is set in the running boot configuration:

```
# grubby --info=ALL | grep -Po '\baudit=1\b'
```

Verify the output includes:

```
audit=1
```

`audit=1` may be returned multiple times.

2. Run the following command to verify the `audit=1` parameter is set in `/etc/default/grub`:

```
# grep -Psoi -- '^\h*GRUB_CMDLINE_LINUX="([^#\n\r]+\h+)?audit=1\b' /etc/default/grub
```

Example output:

```
GRUB_CMDLINE_LINUX="quiet audit=1"
```

#### Remediation

Run the following command to update the `grub2` configuration with `audit=1`:

```
# grubby --update-kernel ALL --args 'audit=1'
```

Edit `/etc/default/grub` and add `audit=1` to the `GRUB_CMDLINE_LINUX=` line between the opening and closing double quotes. If the file has no `GRUB_CMDLINE_LINUX=` line (the Amazon Linux 2023 default, which sets only `GRUB_CMDLINE_LINUX_DEFAULT`), add one; do not change `GRUB_CMDLINE_LINUX_DEFAULT`:

Example:

```
GRUB_CMDLINE_LINUX="quiet audit=1"
```

**Note:**

- `audit=1` is a kernel boot parameter; the change takes effect on the next reboot.

- On Amazon Linux 2023, new kernels take their boot options from `/etc/kernel/cmdline`, which `grubby --``update-kernel ALL` updates. `grubby` updates `/etc/default/grub` only when the file already has a `GRUB_CMDLINE_LINUX=` line.

#### Default Value

`audit=1` is not set; kernel auditing starts disabled and is enabled when `auditd` starts.

#### References

1. NIST SP 800-53:rev5:AU-12 a

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Service" section overview for bootloader guidance (`grub2`, `grubby`, `/etc/default/grub`) and kernel boot-parameter reboot behavior.

<a id="rec-6-2-1-3"></a>

### 6.2.1.3 Ensure audit_backlog_limit is configured (Automated)

*PDF pages 846-848*

#### Profile Applicability

- Level 2 - Server

#### Description

The `audit_backlog_limit` parameter determines how many audit records can be held in the audit backlog.

#### Rationale

During boot if `audit=1`, then the backlog will hold 64 records. If more than 64 records are created during boot, audit records will be lost and potential malicious activity could go undetected.

#### Impact

A larger `audit_backlog_limit` reserves more kernel memory for the boot-time audit backlog buffer; the default of 64 may be too small and drop early-boot audit records.

#### Audit

Both of the following must be true.

1. Run the following command to verify the `audit_backlog_limit=` parameter is set to an appropriate size for your organization:

```
# grubby --info=ALL | grep -Po "\baudit_backlog_limit=\d+\b"
```

Verify the output includes:

```
audit_backlog_limit=<BACKLOG SIZE>
```

It is recommended that this value be `8192` or larger.

2. Run the following command to verify the `audit_backlog_limit=` parameter is set in `/etc/default/grub`:

```
# grep -Psoi -- '^\h*GRUB_CMDLINE_LINUX="([^#\n\r]+\h+)?\baudit_backlog_limit=\d+\b' /etc/default/grub
```

Example output:

```
GRUB_CMDLINE_LINUX="quiet audit_backlog_limit=8192"
```

#### Remediation

Run the following command to add `audit_backlog_limit=<BACKLOG SIZE>` to the boot options of all installed kernels:

```
# grubby --update-kernel ALL --args 'audit_backlog_limit=<BACKLOG SIZE>'
```

Example:

```
# grubby --update-kernel ALL --args 'audit_backlog_limit=8192'
```

Edit `/etc/default/grub` and add `audit_backlog_limit=<BACKLOG SIZE>` to the `GRUB_CMDLINE_LINUX=` line between the opening and closing double quotes. If the file has no `GRUB_CMDLINE_LINUX=` line (the Amazon Linux 2023 default, which sets only `GRUB_CMDLINE_LINUX_DEFAULT`), add one; do not change `GRUB_CMDLINE_LINUX_DEFAULT`:

Example:

```
GRUB_CMDLINE_LINUX="quiet audit_backlog_limit=8192"
```

**Note:**

- `audit_backlog_limit` is a kernel boot parameter; the change takes effect on the next reboot.

- On Amazon Linux 2023, new kernels take their boot options from `/etc/kernel/cmdline`, which `grubby --``update-kernel ALL` updates. `grubby` updates `/etc/default/grub` only when the file already has a `GRUB_CMDLINE_LINUX=` line.

#### Default Value

`audit_backlog_limit` is not set; the kernel default backlog is 64.

#### References

1. NIST SP 800-53:rev5:AU-4

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

#### Additional Information

Refer to the "Configure auditd Service" section overview for bootloader guidance (`grub2`, `grubby`, `/etc/default/grub`) and kernel boot-parameter reboot behavior.

<a id="rec-6-2-1-4"></a>

### 6.2.1.4 Ensure auditd service is enabled and active (Automated)

*PDF pages 849-850*

> **Derived for automation** (not CIS text): systemctl is-enabled: auditd; systemctl is-active: auditd; systemctl unmask: auditd; systemctl enable: auditd; systemctl start: auditd

#### Profile Applicability

- Level 2 - Server

#### Description

The `auditd` service is the userspace daemon of the Linux Auditing System. When enabled and active it records system events to the audit log.

#### Rationale

The capturing of system events provides system administrators with information to allow them to determine if unauthorized access to their system is occurring.

#### Impact

Running `auditd` records system events, which consumes some CPU and disk space for the audit logs.

#### Audit

Both of the following must be true.

1. Run the following command to verify the `auditd` service is enabled:

```
# systemctl is-enabled auditd
```

Verify the output is:

```
enabled
```

2. Run the following command to verify the `auditd` service is active:

```
# systemctl is-active auditd
```

Verify the output is:

```
active
```

#### Remediation

Run the following commands to unmask, enable, and start `auditd`:

```
# systemctl unmask auditd
# systemctl enable auditd
# systemctl start auditd
```

#### Default Value

`auditd` is enabled (vendor preset `enabled`) and active.

#### References

1. NIST SP 800-53:rev5:AU-12 a

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Additional methods of enabling a service exist. Consult your distribution documentation for appropriate methods.

## 6.2.2 Configure Data Retention

The Recommendations in this subsection configure how the audit daemon (`auditd`) retains audit records on disk: the size of each audit log file (`max_log_file`), whether full logs are rotated and kept rather than deleted (`max_log_file_action`), and the actions taken when the partition holding the audit logs is full or low on space (`disk_full_action`, `disk_error_action`, `space_left_action`, `admin_space_left_action`).

By default `auditd` limits each audit log file to 8 MB (`max_log_file`) and rotates through five files (`num_logs = 5` on Amazon Linux 2023), so audit storage is bounded and, without adjustment, the oldest records are eventually overwritten. Size these settings and the disk-full and low-space actions to your site's audit-retention policy so that audit data is not lost.

<a id="rec-6-2-2-1"></a>

### 6.2.2.1 Ensure audit log storage size is configured (Automated)

*PDF pages 852-853*

#### Profile Applicability

- Level 2 - Server

#### Description

Configure the maximum size of the audit log file. Once the log reaches the maximum size, it will be rotated and a new log file will be started.

#### Rationale

It is important that an appropriate size is determined for log files so that they do not impact the system and audit data is not lost.

#### Impact

Log rotation at the configured `max_log_file` size keeps individual audit log files bounded. Sizing it too small rotates logs frequently (and, combined with a rotate/overwrite action, risks losing older events); sizing it too large can consume disk space. Size per site policy alongside the disk-full and low-space handling.

#### Audit

Run the following command to verify the `max_log_file` parameter is configured in accordance with site policy:

```
# grep -Po -- '^\h*max_log_file\h*=\h*\d+\b' /etc/audit/auditd.conf
```

Verify the output is:

```
max_log_file = <MB>
```

Compare the returned value with site policy; the command confirms only that a value is set. The Amazon Linux 2023 default is `max_log_file = 8` with `num_logs = 5`.

#### Remediation

Set the following parameter in `/etc/audit/auditd.conf` in accordance with site policy:

```
max_log_file = <MB>
```

#### Default Value

`max_log_file = 8`, with `num_logs = 5`, so about 40 MB of audit logs are kept.

#### References

1. NIST SP 800-53:rev5:AU-4

2. NIST CSF 2.0: PR.IR-04

3. AUDITD.CONF(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. | ● | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

#### Additional Information

The `max_log_file` parameter is measured in megabytes.

Other methods of log rotation may be appropriate based on site policy. One example is time-based rotation strategies which don't have native support in `auditd` configurations. Manual audit of custom configurations should be evaluated for effectiveness and completeness.

<a id="rec-6-2-2-2"></a>

### 6.2.2.2 Ensure audit logs are not automatically deleted (Automated)

*PDF pages 854-855*

#### Profile Applicability

- Level 2 - Server

#### Description

The `max_log_file_action` setting determines how to handle the audit log file reaching the max file size. A value of `keep_logs` will rotate the logs but never delete old logs.

#### Rationale

In high security contexts, the benefits of maintaining a long audit history exceed the cost of storing the audit history.

#### Impact

With `max_log_file_action = keep_logs`, audit logs are rotated but never automatically deleted, so audit log disk usage grows until logs are manually managed. Ensure adequate audit log storage is configured, that the disk-full and low-space handling (see "Ensure system is disabled when audit logs are full" and "Ensure system warns when audit logs are low on space") are in place, and monitor consumption.

#### Audit

Run the following command to verify the `max_log_file_action` parameter is set to `keep_logs`:

```
# grep -Pi -- '^\h*max_log_file_action\h*=\h*keep_logs\b' /etc/audit/auditd.conf
```

Verify the output is:

```
max_log_file_action = keep_logs
```

#### Remediation

Set the following parameter in `/etc/audit/auditd.conf`:

```
max_log_file_action = keep_logs
```

#### Default Value

`max_log_file_action = ROTATE`

#### References

1. NIST SP 800-53:rev5:AU-11

2. NIST CSF 2.0: PR.DS-01

3. AUDITD.CONF(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.10 Retain Audit Logs<br>Retain audit logs across enterprise assets for a minimum of 90 days. |  | ● | ● |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-6-2-2-3"></a>

### 6.2.2.3 Ensure system is disabled when audit logs are full (Automated)

*PDF pages 856-858*

#### Profile Applicability

- Level 2 - Server

#### Description

The `disk_full_action` parameter sets the action `auditd` takes when the partition holding the audit log files has no free space. The `disk_error_action` parameter sets the action `auditd` takes when an error is detected on that partition.

#### Rationale

In high security contexts, the risk of detecting unauthorized access or nonrepudiation exceeds the benefit of the system's availability.

#### Impact

`disk_full_action` parameter:

- Set to `halt`: the `auditd` daemon will shutdown the system when the disk partition containing the audit logs becomes full.

- Set to `single`: the `auditd` daemon will put the computer system in single user mode when the disk partition containing the audit logs becomes full.

`disk_error_action` parameter:

- Set to `halt`: the `auditd` daemon will shutdown the system when an error is detected on the partition that holds the audit log files.

- Set to `single`: the `auditd` daemon will put the computer system in single user mode when an error is detected on the partition that holds the audit log files.

- Set to `syslog`: the `auditd` daemon will issue no more than 5 consecutive warnings to syslog when an error is detected on the partition that holds the audit log files.

On Amazon Linux 2023, `/var/log/audit` is on the root filesystem unless a separate partition is configured, so these actions respond to the root filesystem filling up or failing.

#### Audit

Both of the following must be true.

1. Run the following command to verify `disk_full_action` is set to `halt` or `single`:

```
# grep -Pi -- '^\h*disk_full_action\h*=\h*(halt|single)\b' /etc/audit/auditd.conf
```

Verify the output is:

```
disk_full_action = <halt|single>
```

2. Run the following command to verify `disk_error_action` is set to `syslog`, `single`, or `halt`:

```
# grep -Pi -- '^\h*disk_error_action\h*=\h*(syslog|single|halt)\b' /etc/audit/auditd.conf
```

Verify the output is:

```
disk_error_action = <syslog|single|halt>
```

#### Remediation

Set both of the following parameters in `/etc/audit/auditd.conf`, choosing the values according to your local security policy:

```
disk_full_action = <halt|single>
disk_error_action = <syslog|single|halt>
```

Example:

```
disk_full_action = halt
disk_error_action = halt
```

#### Default Value

`disk_full_action = SUSPEND`

`disk_error_action = SUSPEND`

#### References

1. NIST SP 800-53:rev5:AU-5 (4)

2. NIST CSF 2.0: PR.PS-04

3. AUDITD.CONF(5)

4. https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/security_hardening/auditing-the-system_security-hardening#configuring-auditd-for-a-secure-environment_auditing-the-system

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

`disk_full_action` valid values are `ignore`, `syslog`, `rotate`, `exec`, `suspend`, `single`, and `halt`:

- `ignore`: the audit daemon does nothing

- `syslog`: the audit daemon issues a warning to syslog

- `rotate`: the audit daemon rotates the logs, discarding the oldest to free space

- `exec /path-to-script`: runs the script (no parameters); the script must resume auditd logging when done

- `suspend`: the audit daemon stops writing records to disk

- `single`: the audit daemon puts the system in single user mode

- `halt`: the audit daemon shuts the system down

`disk_error_action` valid values are `ignore`, `syslog`, `exec`, `suspend`, `single`, and `halt` (same meanings; `syslog` issues no more than 5 consecutive warnings).

<a id="rec-6-2-2-4"></a>

### 6.2.2.4 Ensure system warns when audit logs are low on space (Automated)

*PDF pages 859-861*

#### Profile Applicability

- Level 2 - Server

#### Description

The `space_left_action` parameter sets the action `auditd` takes when free space on the partition holding the audit log files drops below the `space_left` threshold. The `admin_space_left_action` parameter sets the action `auditd` takes when free space drops below the lower `admin_space_left` threshold.

#### Rationale

In high security contexts, the risk of detecting unauthorized access or nonrepudiation exceeds the benefit of the system's availability.

#### Impact

If `space_left_action` is set to `email`, a Mail Transfer Agent must be available to deliver the low-space warning. If `space_left_action` or `admin_space_left_action` is set to `single`, `auditd` puts the system in single user mode when the corresponding threshold is reached; if set to `halt`, `auditd` shuts the system down. Choose actions consistent with your availability requirements.

On Amazon Linux 2023, `/var/log/audit` is on the root filesystem unless a separate partition is configured, so these actions respond to the root filesystem filling up or failing.

#### Audit

Both of the following must be true.

1. Run the following command to verify `space_left_action` is set to `email`, `exec`, `single`, or `halt`:

```
# grep -Pi -- '^\h*space_left_action\h*=\h*(email|exec|single|halt)\b' /etc/audit/auditd.conf
```

Verify the output is:

```
space_left_action = email
```

2. Run the following command to verify `admin_space_left_action` is set to `single` or `halt`:

```
# grep -Pi -- '^\h*admin_space_left_action\h*=\h*(single|halt)\b' /etc/audit/auditd.conf
```

Verify the output is:

```
admin_space_left_action = single
```

#### Remediation

1. Set the `space_left_action` parameter in `/etc/audit/auditd.conf` to `email`, `exec`, `single`, or `halt`:

```
space_left_action = email
```

2. Set the `admin_space_left_action` parameter in `/etc/audit/auditd.conf` to `single` or `halt`:

```
admin_space_left_action = single
```

**Note:** A Mail Transfer Agent (MTA) must be installed and configured to use `space_left_action = email`. Amazon Linux 2023 does not install an MTA by default; without one, choose `exec`, `single`, or `halt`, or install and configure an MTA.

#### Default Value

`space_left_action = SYSLOG`

`admin_space_left_action = SUSPEND`

#### References

1. NIST SP 800-53:rev5:AU-5

2. NIST CSF 2.0: PR.PS-04

3. AUDITD.CONF(5)

4. https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/security_hardening/auditing-the-system_security-hardening#configuring-auditd-for-a-secure-environment_auditing-the-system

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. | ● | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

#### Additional Information

`space_left_action` valid values are `ignore`, `syslog`, `rotate`, `email`, `exec`, `suspend`, `single`, and `halt`. `admin_space_left_action` accepts the same values. `email` sends a warning to the account named by `action_mail_acct` and requires a configured Mail Transfer Agent (MTA); the other values behave as for `disk_full_action`.

## 6.2.3 Configure auditd Rules

The Recommendations in this subsection cover the audit rules that define which events are recorded.

The Audit system operates on a set of rules that define what is to be captured in the log files. The following types of Audit rules can be specified:

- **Control rules:** Allow the Audit system's behavior and some of its configuration to be modified.

- **File system rules:** Allow the auditing of access to a particular file or a directory (also known as file watches). These watch rules generally follow the format: `-a` `always,exit -F arch=b64 -F path=path-to-file -F` `perm=permissions -F key=keyname`

- **System call rules:** Allow logging of system calls that any specified program makes. Syscall rules take the general form: `-a action,list -S syscall -``F field=value -k keyname`

Audit rules can be set:

- On the command line using the `auditctl` utility; these rules are not persistent across reboots.

- In a file ending in `.rules` in the `/etc/audit/rules.d/` directory.

**General guidance for auditd rules (applies to all recommendations in** **this section)**

**Rule format.** Each rule begins with `-a always,exit`. A watch is anchored by a `-F` `path=<file>` or `-F dir=<directory>` target together with a `-F perm=<perms>` permission set (e.g., `wa`; broader sets such as `rwxa` are also acceptable). A `-k` `<name>` / `-F key=<name>` label is recommended (any name may be used). `-S all` places no restriction on the system call: for a path/dir-anchored watch the rule triggers on any system call that accesses the target with the listed permissions; `auditctl` adds `-S all` automatically if it is omitted from a watch rule.

**Loading and immutability.** Rules placed in `/etc/audit/rules.d/*.rules` are merged and loaded with `augenrules --load`. If the configuration is immutable (`-e` `2`), new rules are not loaded into the running configuration and a reboot is required to apply them (and `augenrules --load` will not warn that they were not loaded):

```
# augenrules --load
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

**Architecture (**`arch=`**).** Supplying `-F arch=` is recommended for performance (omitting it evaluates every system call). On Amazon Linux 2023 x86_64 systems (`CONFIG_IA32_EMULATION=y`) both the 64-bit and 32-bit Application Binary Interfaces (ABIs) are present by default, so the rules in this benchmark target **both** (`-F` `arch=b64` and `-F arch=b32`); a separate rule is included for each ABI so that 32-bit (compat) system calls are audited as well as 64-bit ones. On non-x86 architectures (e.g., aarch64, ppc64le, s390x) the system-call set and the correct `-F arch=` token differ; verify the appropriate `-F arch=` filter for the platform and confirm the rules load with `augenrules --load`.

**Deprecated** `-w` **(watch) form.** The legacy `-w <path> -p <perms>` form is deprecated; it still functions but is expected to be removed in a future release. Either the legacy `-w` form or the modern `-a always,exit ... -F path=<path>`/`-F` `dir=<path>` ... `-F perm=<perms>` form is acceptable, and **both are a passing** **state**: a watch already written in the legacy `-w` form **meets the recommendation and** **does not need to be changed**, though updating it to the modern form is recommended. The Remediation Procedures create rules in the modern form only.

`auid>=` **/ UID_MIN.** Where a rule includes `-F auid>=1000`, use the system's `UID_MIN` value from `/etc/login.defs` (1000 on a default install).

**Watch-target existence.** An auditd rule whose `-F path=`/`-F dir=` (or legacy `-w`) target does not exist will fail to load. A watch rule is therefore added only when its target is present; if the target does not exist on a given host, the recommendation does not apply to that host until the target is created (re-run the remediation afterward).

**Verifying audit rules.** Rules are written to `/etc/audit/rules.d/*.rules` in the form shown in each recommendation's Remediation. Multiple system calls may be placed on a single rule line (preferred for performance; see `man 7 audit.rules`) or split across several; the groupings are equivalent. When the rules are loaded, the kernel normalizes some fields, so `auditctl -l` output differs from the on-disk text; for example `-F auid!=unset` is shown as `-F auid!=-1`, `-k <key>` as `-F` `key=<key>`, and `-C euid!=uid` as `-C uid!=euid`. The order of rules, of system calls within a `-S` clause, and of fields may also differ. A rule is satisfied when an **equivalent** rule is present, regardless of these differences.

**System-call auditing must not be suppressed.** Amazon Linux 2023 ships `/etc/audit/rules.d/audit.rules` with `-a task,never`. While this rule is present, no system-call or file watch rule in this section records an event, even though the rules are loaded and their audits pass. See "Ensure the audit task list is configured".

**Self-determining remediation.** Each remediation derives its rules from the running kernel rather than hard-coding a fixed set, so it does not add rules the kernel cannot use. For each ABI, a rule is included for a given system call only when that call exists for that ABI (resolved with `ausyscall <b64|b32> <name>`), so version-specific calls (for example, `fchmodat2` on newer kernels, or `create_module`/`query_module` on older ones) are included or omitted automatically; watch rules are added only when their path or directory exists. On Amazon Linux 2023, `ausyscall` (audit 3.1.5) does not resolve `fchmodat2`, so the rule omits it even when a newer kernel provides the call. This keeps each recommendation portable across kernel versions and across both ABIs without manual edits.

**Audit log volume.** Enabling the audit rules in this section increases the number of records `auditd` writes and therefore audit log disk usage. Rules covering high-frequency system calls (for example `chmod`, `chown`, `open`/`openat`, `execve`, `unlink`) generate the most records and can have a minor performance impact under heavy load; rules that watch configuration files or specific commands generate records only when those targets are modified or used. Size audit log storage and configure rotation/retention accordingly (see the "Configure Data Retention" recommendations).

The following script creates and runs a function called `f_audit_rules_format_chk` that may be used to determine if audit rules have deprecated `-w` format or missing `arch=` option:

```
#!/usr/bin/env bash

f_audit_rules_format_chk()
{
   rules_dir="/etc/audit/rules.d"
   deprecated_flag="-w"
   a_output=()
   for file in "$rules_dir"/*rules; do
   [[ -e "$file" ]] || continue
   while IFS= read -r line; do
   # Skip empty or commented lines
   [[ "$line" =~ ^\s*# ]] || [[ -z "$line" ]] && continue
   # Check for deprecated -w
   if [[ "$line" == *"$deprecated_flag"* ]]; then
   a_output+=("Deprecated '-w' found in $file
   Rule:
   $(wrap_text "$line")
   Flag: $deprecated_flag")
   fi
   # Check for missing -F arch
   if [[ "$line" =~ ^-a[[:space:]]+always,exit ]] && [[ "$line" != *"-F arch="* ]] \
   ; then
   a_output+=("Missing '-F arch=' in $file
   Rule:
   $(wrap_text "$line")
   Flag: Missing arch")
   fi
   done < "$file"
   done
   if [ ${#a_output[@]} -eq 0 ]; then
   echo -e "No issues found in audit rules files"
   else
   echo -e "\nAudit rules issue detected:"
   for output in "${a_output[@]}"; do
   echo -e "\n$output"
   done
   fi
}
# wrap_text function for formatting
wrap_text() {
    echo "$1"
}
f_audit_rules_format_chk
```

<a id="rec-6-2-3-1"></a>

### 6.2.3.1 Ensure modification of the /etc/sudoers file is collected (Automated)

*PDF pages 866-868*

> **Derived for automation** (not CIS text): 2 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

Monitor scope changes for system administrators. If the system has been properly configured to force system administrators to log in as themselves first and then use the `sudo` command to execute privileged commands, it is possible to monitor changes in scope. The file `/etc/sudoers`, or files in `/etc/sudoers.d`, will be written to when the file(s) or related attributes have changed. The audit records will be tagged with the identifier "scope".

#### Rationale

Changes in the `/etc/sudoers` and `/etc/sudoers.d` files can indicate that an unauthorized change has been made to the scope of system administrator activity.

#### Audit

1. Run the following command to verify the rule(s) are present in a rules file:

```
# grep -Ps -- '\bsudoers(\.d)?\b' /etc/audit/rules.d/*.rules
```

Verify a watch rule covering each target below is present: in either the modern `-F` `path=`/`-F dir=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

```
-a always,exit -S all -F path=/etc/sudoers -F perm=wa -F key=scope
-a always,exit -S all -F dir=/etc/sudoers.d -F perm=wa -F key=scope
```

2. Run the following command to verify the rule(s) are loaded in the running configuration:

```
# auditctl -l | grep -Ps -- '\bsudoers(\.d)?\b'
```

Verify the same watch rules are loaded (either form is accepted):

```
-a always,exit -S all -F path=/etc/sudoers -F perm=wa -F key=scope
-a always,exit -S all -F dir=/etc/sudoers.d -F perm=wa -F key=scope
```

#### Remediation

1. Add the audit rule(s) that monitor changes to `/etc/sudoers` and `/etc/sudoers.d`. The procedure adds each rule only for targets that exist, so `augenrules --load` does not error. Run:

```
#!/usr/bin/env bash

{
   [ -e /etc/sudoers ] && printf '%s\n' "-a always,exit -S all -F path=/etc/sudoers -F perm=wa -F key=scope"
   [ -e /etc/sudoers.d ] && printf '%s\n' "-a always,exit -S all -F dir=/etc/sudoers.d -F perm=wa -F key=scope"
} >> /etc/audit/rules.d/50-scope.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, no audit rule is present to monitor changes to `/etc/sudoers` and `/etc/sudoers.d`.

#### References

1. NIST SP 800-53:rev5:AC-6 (9)

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 4.8 Log and Alert on Changes to Administrative Group Membership<br>Configure systems to issue a log entry and alert when an account is added to or removed from any group assigned administrative privileges. |  | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-2"></a>

### 6.2.3.2 Ensure actions as another user are always logged (Automated)

*PDF pages 869-871*

> **Derived for automation** (not CIS text): 4 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

`sudo` provides users with temporary elevated privileges to perform operations, either as the superuser or another user.

#### Rationale

Creating an audit log of users with temporary elevated privileges and the operation(s) they performed is essential to reporting. Administrators will want to correlate the events written to the audit trail with the records written to `sudo`'s logfile to verify if unauthorized commands have been executed.

#### Audit

1. Run the following command to verify the rule(s) are present in a rules file:

```
# grep -Ps -- 'execve' /etc/audit/rules.d/*.rules
```

Verify a rule equivalent to each line below is present:

```
-a always,exit -F arch=b64 -C euid!=uid -F auid!=unset -S execve,execveat -k user_emulation
-a always,exit -F arch=b32 -C euid!=uid -F auid!=unset -S execve,execveat -k user_emulation
```

2. Run the following command to verify the rule(s) are loaded in the running configuration:

```
# auditctl -l | grep -Ps -- 'execve'
```

Verify the same rules are loaded; `auditctl -l` displays them in the normalized form below:

```
-a always,exit -F arch=b64 -S execve,execveat -C uid!=euid -F auid!=-1 -F key=user_emulation
-a always,exit -F arch=b32 -S execve,execveat -C uid!=euid -F auid!=-1 -F key=user_emulation
```

#### Remediation

1. Add the audit rule(s) for the `execve` and `execveat` system calls. The procedure adds a rule for each audit ABI (b64/b32) the running kernel supports and skips any unsupported ABI or system call, so `augenrules --load` does not error. Run:

```
for ARCH in b64 b32; do
   CALLS=""; for C in execve execveat; do ausyscall "$ARCH" "$C" >/dev/null 2>&1 && CALLS="${CALLS:+$CALLS,}$C"; done
   [ -n "$CALLS" ] && printf '%s\n' "-a always,exit -F arch=$ARCH -C euid!=uid -F auid!=unset -S $CALLS -k user_emulation"
done >> /etc/audit/rules.d/50-user_emulation.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, no audit rule is present to record the `execve` system call.

#### References

1. NIST SP 800-53:rev5:AC-6 (9)

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.8 Collect Command-Line Audit Logs<br>Collect command-line audit logs. Example implementations include collecting audit logs from PowerShell®, BASH™, and remote administrative terminals. |  | ● | ● |
| v7 | 8.8 Enable Command-line Audit Logging<br>Enable command-line audit logging for command shells, such as Microsoft Powershell and Bash. |  | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-3"></a>

### 6.2.3.3 Ensure events that modify the sudo log file are collected (Automated)

*PDF pages 872-875*

> **Derived for automation** (not CIS text): 1 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

Monitor the `sudo` log file. If the system has been properly configured to disable the use of the `su` command and force all administrators to have to log in first and then use `sudo` to execute privileged commands, then all administrator commands will be logged to `/var/log/sudo.log`. Any time a command is executed, an audit event will be triggered as the `/var/log/sudo.log` file will be opened for write and the executed administration command will be written to the log.

#### Rationale

Changes in `/var/log/sudo.log` indicate that an administrator has executed a command or the log file itself has been tampered with. Administrators will want to correlate the events written to the audit trail with the records written to `/var/log/sudo.log` to verify if unauthorized commands have been executed.

#### Audit

1. Run the following command to verify that sudo has a custom log file configured:

```
# grep -rPsi "^\\h*Defaults\\h+([^#]+,\\h*)?logfile\\h*=\\h*(\"|\')?\\H+(\"|\')?(,\\h*\\H+\\h*)*\\h*(#.*)?$" /etc/sudoers*
```

Example output:

```
Defaults logfile="/var/log/sudo.log"
```

2. Run the following command to verify the rule is present in a rules file (if the log file configured in step 1 has a different name, search for that name instead):

```
# grep -Ps -- 'sudo.log' /etc/audit/rules.d/*.rules
```

Verify a watch rule covering the target below is present: in either the modern `-F` `path=`/`-F dir=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

```
-a always,exit -S all -F path=/var/log/sudo.log -F perm=wa -F key=sudo_log_file
```

3. Run the following command to verify the rule is loaded in the running configuration:

```
# auditctl -l | grep -Ps -- 'sudo.log'
```

Verify the same watch rule is loaded (either form is accepted):

```
-a always,exit -S all -F path=/var/log/sudo.log -F perm=wa -F key=sudo_log_file
```

#### Remediation

1. Edit the file `/etc/sudoers` or a file in `/etc/sudoers.d/` with `visudo -f` `<PATH TO FILE>` and add the following line:

```
Defaults logfile="<PATH TO CUSTOM LOG FILE>"
```

Example:

```
Defaults logfile="/var/log/sudo.log"
```

2. Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor events that modify the sudo log file. The rule is added only if the configured log file exists.

Example:

```
[ -e /var/log/sudo.log ] && printf '%s\n' "-a always,exit -S all -F path=/var/log/sudo.log -F perm=wa -F key=sudo_log_file" >> /etc/audit/rules.d/50-sudo.rules
```

3. Merge and load the rules into active configuration:

```
# augenrules --load
```

4. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, no audit rule is present to monitor the configured sudo log file.

#### References

1. NIST SP 800-53:rev5:AC-6 (9)

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-4"></a>

### 6.2.3.4 Ensure events that modify date and time information are collected (Automated)

*PDF pages 876-879*

> **Derived for automation** (not CIS text): 10 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

Capture events where the system date and/or time has been modified. The parameters in this section are set to determine if the following

- `adjtimex`: tune kernel clock

- `settimeofday`: set time using `timeval` and `timezone` structures

- `clock_settime`: allows for the setting of several internal clocks and timers

system calls have been executed. Further, ensure to write an audit record to the configured audit log file upon exit, tagging the records with a unique identifier such as "time-change".

#### Rationale

Unexpected changes in system date and/or time could be a sign of malicious activity on the system.

#### Audit

1. Run the following command to verify the rule(s) are present in a rules file:

```
# grep -Ps -- '(adjtimex|settimeofday|clock_settime|/etc/localtime)' /etc/audit/rules.d/*.rules
```

Verify a rule equivalent to each line below is present:

```
-a always,exit -F arch=b64 -S adjtimex,settimeofday -k time-change
-a always,exit -F arch=b32 -S adjtimex,settimeofday -k time-change
-a always,exit -F arch=b64 -S clock_settime -F a0=0x0 -k time-change
-a always,exit -F arch=b32 -S clock_settime -F a0=0x0 -k time-change
-a always,exit -S all -F path=/etc/localtime -F perm=wa -k time-change
```

The `/etc/localtime` watch (last line) may be written in either the modern `-F path=` form shown or the legacy `-w /etc/localtime -p wa` form; both are a passing state (the system-call rules above have no `-w` equivalent).

2. Run the following command to verify the rule(s) are loaded in the running configuration:

```
# auditctl -l | grep -Ps -- '(adjtimex|settimeofday|clock_settime|/etc/localtime)'
```

Verify the same rules are loaded; `auditctl -l` displays them in the normalized form below:

```
-a always,exit -F arch=b64 -S adjtimex,settimeofday -F key=time-change
-a always,exit -F arch=b32 -S adjtimex,settimeofday -F key=time-change
-a always,exit -F arch=b64 -S clock_settime -F a0=0x0 -F key=time-change
-a always,exit -F arch=b32 -S clock_settime -F a0=0x0 -F key=time-change
-a always,exit -S all -F path=/etc/localtime -F perm=wa -F key=time-change
```

#### Remediation

1. Add the audit rule(s) for the `adjtimex`, `settimeofday`, and `clock_settime` system calls and changes to `/etc/localtime`. The procedure adds a rule for each audit ABI (b64/b32) the running kernel supports, skips any unsupported ABI or system call, and adds the watch only when its target exists, so `augenrules` `--load` does not error. Run:

```
for ARCH in b64 b32; do
   CALLS=""; for C in adjtimex settimeofday; do ausyscall "$ARCH" "$C" >/dev/null 2>&1 && CALLS="${CALLS:+$CALLS,}$C"; done
   [ -n "$CALLS" ] && printf '%s\n' "-a always,exit -F arch=$ARCH -S $CALLS -k time-change"
   CALLS=""; for C in clock_settime; do ausyscall "$ARCH" "$C" >/dev/null 2>&1 && CALLS="${CALLS:+$CALLS,}$C"; done
   [ -n "$CALLS" ] && printf '%s\n' "-a always,exit -F arch=$ARCH -S $CALLS -F a0=0x0 -k time-change"
done >> /etc/audit/rules.d/50-time-change.rules
[ -e /etc/localtime ] && printf '%s\n' "-a always,exit -S all -F path=/etc/localtime -F perm=wa -F key=time-change" >> /etc/audit/rules.d/50-time-change.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, no audit rule is present to record the `adjtimex`, `settimeofday`, and `clock_settime` system calls and changes to `/etc/localtime`.

#### References

1. NIST SP 800-53:rev5:AU-2 c

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-5"></a>

### 6.2.3.5 Ensure events that modify sethostname and setdomainname are collected (Automated)

*PDF pages 880-882*

> **Derived for automation** (not CIS text): 4 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

Record changes to network environment files or system calls. The below parameters monitor the following system calls, and write an audit event on system call exit:

- `sethostname`: set the systems host name

- `setdomainname`: set the systems domain name

#### Rationale

Monitoring `sethostname` and `setdomainname` will identify potential unauthorized changes to host and domain name of a system. The changing of these names could potentially break security parameters that are set based on those names.

#### Audit

1. Run the following command to verify the rule(s) are present in a rules file:

```
# grep -Ps -- 'sethostname' /etc/audit/rules.d/*.rules
```

Verify a rule equivalent to each line below is present:

```
-a always,exit -F arch=b64 -S sethostname,setdomainname -k system-locale
-a always,exit -F arch=b32 -S sethostname,setdomainname -k system-locale
```

2. Run the following command to verify the rule(s) are loaded in the running configuration:

```
# auditctl -l | grep -Ps -- 'sethostname'
```

Verify the same rules are loaded; `auditctl -l` displays them in the normalized form below:

```
-a always,exit -F arch=b64 -S sethostname,setdomainname -F key=system-locale
-a always,exit -F arch=b32 -S sethostname,setdomainname -F key=system-locale
```

#### Remediation

1. Add the audit rule(s) for the `sethostname` and `setdomainname` system calls. The procedure adds a rule for each audit ABI (b64/b32) the running kernel supports and skips any unsupported ABI or system call, so `augenrules --``load` does not error. Run:

```
#!/usr/bin/env bash

{
   for ARCH in b64 b32; do
      CALLS=""; for C in sethostname setdomainname; do ausyscall "$ARCH"
"$C" >/dev/null 2>&1 && CALLS="${CALLS:+$CALLS,}$C"; done
      [ -n "$CALLS" ] && printf '%s\n' "-a always,exit -F arch=$ARCH -S $CALLS -k system-locale"
   done >> /etc/audit/rules.d/50-system_locale.rules
}
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, no audit rule is present to record the `sethostname` and `setdomainname` system calls.

#### References

1. NIST SP 800-53:rev5:AU-2 c

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-6"></a>

### 6.2.3.6 Ensure events that modify /etc/issue and /etc/issue.net are collected (Automated)

*PDF pages 883-885*

> **Derived for automation** (not CIS text): 2 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

Record changes to network environment files or system calls. The files being monitored are:

- `/etc/issue` and `/etc/issue.net` - messages displayed pre-login

#### Rationale

Monitoring `/etc/issue` and `/etc/issue.net` is important, as intruders could put disinformation into those files and trick users into providing information to the intruder.

#### Audit

1. Run the following command to verify the rule(s) are present in a rules file:

```
# grep -Ps -- '/etc/issue' /etc/audit/rules.d/*.rules
```

Verify a watch rule covering each target below is present: in either the modern `-F` `path=`/`-F dir=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

```
-a always,exit -S all -F path=/etc/issue -F perm=wa -F key=system-locale
-a always,exit -S all -F path=/etc/issue.net -F perm=wa -F key=system-locale
```

2. Run the following command to verify the rule(s) are loaded in the running configuration:

```
# auditctl -l | grep -Ps -- '/etc/issue'
```

Verify the same watch rules are loaded (either form is accepted):

```
-a always,exit -S all -F path=/etc/issue -F perm=wa -F key=system-locale
-a always,exit -S all -F path=/etc/issue.net -F perm=wa -F key=system-locale
```

#### Remediation

1. Add the audit rule(s) that monitor changes to `/etc/issue` and `/etc/issue.net`. The procedure adds each rule only for targets that exist, so `augenrules --load` does not error. Run:

```
#!/usr/bin/env bash

{
   [ -e /etc/issue ] && printf '%s\n' "-a always,exit -S all -F path=/etc/issue -F perm=wa -F key=system-locale"
   [ -e /etc/issue.net ] && printf '%s\n' "-a always,exit -S all -F path=/etc/issue.net -F perm=wa -F key=system-locale"
} >> /etc/audit/rules.d/50-system_locale.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, no audit rule is present to monitor changes to `/etc/issue` and `/etc/issue.net`.

#### References

1. NIST SP 800-53:rev5:AU-2 c

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-7"></a>

### 6.2.3.7 Ensure events that modify /etc/hosts and /etc/hostname are collected (Automated)

*PDF pages 886-888*

> **Derived for automation** (not CIS text): 2 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

Record changes to network environment files or system calls. The files being monitored are:

- `/etc/hosts` - file containing host names and associated IP addresses

- `/etc/hostname` - file contains the system's host name

#### Rationale

The `/etc/hosts` file is monitored for changes that can indicate an unauthorized intruder is trying to change machine associations with IP addresses and trick users and processes into connecting to unintended machines.

#### Audit

1. Run the following command to verify the rule(s) are present in a rules file:

```
# grep -Ps -- '/etc/host' /etc/audit/rules.d/*.rules
```

Verify a watch rule covering each target below is present: in either the modern `-F` `path=`/`-F dir=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

```
-a always,exit -S all -F path=/etc/hosts -F perm=wa -F key=system-locale
-a always,exit -S all -F path=/etc/hostname -F perm=wa -F key=system-locale
```

2. Run the following command to verify the rule(s) are loaded in the running configuration:

```
# auditctl -l | grep -Ps -- '/etc/host'
```

Verify the same watch rules are loaded (either form is accepted):

```
-a always,exit -S all -F path=/etc/hosts -F perm=wa -F key=system-locale
-a always,exit -S all -F path=/etc/hostname -F perm=wa -F key=system-locale
```

#### Remediation

1. Add the audit rule(s) that monitor changes to `/etc/hosts` and `/etc/hostname`. The procedure adds each rule only for targets that exist, so `augenrules --load` does not error. Run:

```
#!/usr/bin/env bash

{
   [ -e /etc/hosts ] && printf '%s\n' "-a always,exit -S all -F path=/etc/hosts -F perm=wa -F key=system-locale"
   [ -e /etc/hostname ] && printf '%s\n' "-a always,exit -S all -F path=/etc/hostname -F perm=wa -F key=system-locale"
} >> /etc/audit/rules.d/50-system_locale.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, no audit rule is present to monitor changes to `/etc/hosts` and `/etc/hostname`.

#### References

1. NIST SP 800-53:rev5:AU-2 c

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-8"></a>

### 6.2.3.8 Ensure events that modify /etc/sysconfig/network and /etc/NetworkManager/system-connections/ are collected (Automated)

*PDF pages 889-891*

> **Derived for automation** (not CIS text): 2 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

Record changes to network environment files or system calls. The files being monitored are:

- `/etc/sysconfig/network` - additional information that is valid to all network interfaces

- `/etc/NetworkManager/system-connections/` - directory containing user-created, persistent network configuration files in a keyfile format.

#### Rationale

Monitoring /etc/sysconfig/network is important as it can show if network interfaces or scripts are being modified in a way that can lead to the machine becoming unavailable or compromised. All audit records should have a relevant tag associated with them.

#### Audit

1. Run the following command to verify the rule(s) are present in a rules file:

```
# grep -Ps -- '(sysconfig/network|system-connections)' /etc/audit/rules.d/*.rules
```

Verify a watch rule covering each target below is present: in either the modern `-F` `path=`/`-F dir=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

```
-a always,exit -S all -F path=/etc/sysconfig/network -F perm=wa -F key=system-locale
-a always,exit -S all -F dir=/etc/NetworkManager/system-connections -F perm=wa -F key=system-locale
```

2. Run the following command to verify the rule(s) are loaded in the running configuration:

```
# auditctl -l | grep -Ps -- '(sysconfig/network|system-connections)'
```

Verify the same watch rules are loaded (either form is accepted):

```
-a always,exit -S all -F path=/etc/sysconfig/network -F perm=wa -F key=system-locale
-a always,exit -S all -F dir=/etc/NetworkManager/system-connections -F perm=wa -F key=system-locale
```

#### Remediation

1. Add the audit rule(s) that monitor changes to `/etc/sysconfig/network` and `/etc/NetworkManager/system-connections`. The procedure adds each rule only for targets that exist, so `augenrules --load` does not error. Run:

```
#!/usr/bin/env bash

{
   [ -e /etc/sysconfig/network ] && printf '%s\n' "-a always,exit -S all -F path=/etc/sysconfig/network -F perm=wa -F key=system-locale"
   [ -d /etc/NetworkManager/system-connections ] && printf '%s\n' "-a always,exit -S all -F dir=/etc/NetworkManager/system-connections -F perm=wa -F key=system-locale"
} >> /etc/audit/rules.d/50-system_locale.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

**Note:** NetworkManager is not installed on Amazon Linux 2023 by default; the `/etc/NetworkManager/system-connections` rule applies only where NetworkManager is installed. Amazon Linux 2023 configures its network interfaces with `systemd-networkd` (`/etc/systemd/network`), which is covered by the recommendation for the `/etc/systemd/network` directory.

#### Default Value

By default, no audit rule is present to monitor changes to `/etc/sysconfig/network` and `/etc/NetworkManager/system-connections`.

#### References

1. NIST SP 800-53:rev5:AU-2 c

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-9"></a>

### 6.2.3.9 Ensure events that modify the /etc/systemd/network directory are collected (Automated)

*PDF pages 892-893*

> **Derived for automation** (not CIS text): 1 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

Record changes to network environment files. The directory being monitored is:

- `/etc/systemd/network`: the `systemd-networkd` configuration files (`.network`, `.netdev` and `.link`), which Amazon Linux 2023 uses to configure its network interfaces. NetworkManager is not installed by default.

#### Rationale

Monitoring the `/etc/NetworkManager/` directory will identify potential unauthorized changes to network configuration files.

#### Audit

1. Run the following command to verify the rule(s) are present in a rules file:

```
# grep -Ps -- '/etc/systemd/network' /etc/audit/rules.d/*.rules
```

Verify a watch rule covering the target below is present: in either the modern `-F` `path=`/`-F dir=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

```
-a always,exit -S all -F dir=/etc/systemd/network -F perm=wa -F key=system-locale
```

2. Run the following command to verify the rule(s) are loaded in the running configuration:

```
# auditctl -l | grep -Ps -- '/etc/systemd/network'
```

Verify the same watch rule is loaded (either form is accepted):

```
-a always,exit -S all -F dir=/etc/systemd/network -F perm=wa -F key=system-locale
```

#### Remediation

1. Add the audit rule(s) that monitor changes to `/etc/systemd/network`. The procedure adds each rule only for targets that exist, so `augenrules --load` does not error. Run:

```
#!/usr/bin/env bash

{
   [ -d /etc/systemd/network ] && printf '%s\n' "-a always,exit -S all -F dir=/etc/systemd/network -F perm=wa -F key=system-locale"
} >> /etc/audit/rules.d/50-system_locale.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, no audit rule is present to monitor changes to `/etc/systemd/network`.

#### References

1. NIST SP 800-53:rev5:AU-2 c

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-10"></a>

### 6.2.3.10 Ensure use of privileged commands are collected (Automated)

*PDF pages 894-898*

#### Profile Applicability

- Level 2 - Server

#### Description

Monitor privileged programs, those that have the `setuid` and/or `setgid` bit set on execution, to determine if unprivileged users are running these commands.

#### Rationale

Execution of privileged commands by non-privileged users could be an indication of someone trying to gain unauthorized access to the system.

#### Impact

Both the audit and remediation section of this recommendation will traverse all mounted file systems that are not mounted with either `noexec` or `nosuid` mount options. If there are large file systems without these mount options, **such traversal will be significantly** **detrimental to the performance of the system.**

Before running either the audit or remediation section, inspect the output of the following command to determine exactly which file systems will be traversed:

```
# findmnt -n -l -k -it $(awk '/nodev/ { print $2 }' /proc/filesystems | paste -sd,) | grep -Pv "noexec|nosuid"
```

To exclude a particular file system due to adverse performance impacts, update the audit and remediation sections by adding a sufficiently unique string to the `grep` statement. The above command can be used to test the modified exclusions.

#### Audit

Privileged programs are those with the setuid and/or setgid bit set on execution. For each such program on a device-backed filesystem (excluding `noexec`/`nosuid` mounts and the ephemeral container/snap paths noted below), verify an auditd rule records its execution by unprivileged users, both on disk and in the running configuration.

**On disk configuration**

Run the following script. Nothing should be returned (any output names a privileged program lacking a compliant on-disk rule):

```
#!/usr/bin/env bash

{
   UID_MIN="$(awk '/^\s*UID_MIN/{print $2}' /etc/login.defs)"
   for PARTITION in $(findmnt -n -l -k -it $(awk '/nodev/ { print $2 }' /proc/filesystems | paste -sd,) | grep -Pv "noexec|nosuid" | awk '{print $1}'); do
      while IFS= read -r FILE; do
         ok=""
         while IFS= read -r L; do
            grep -Pq -- '-a\s+(always,exit|exit,always)' <<< "$L" \
            && grep -Pq -- '-F\s+perm=x' <<< "$L" \
            && grep -Pq -- "-F\s+auid>=${UID_MIN}" <<< "$L" \
            && grep -Pq -- '-F\s+auid!=(unset|-1|4294967295)' <<< "$L" && ok="Y"
         done < <(grep -h -- "path=${FILE}" /etc/audit/rules.d/*.rules 2>/dev/null)
         [ -z "$ok" ] && printf 'MISSING or incomplete on-disk rule: %s\n' "$FILE"
      done < <(find "${PARTITION}" -xdev \( -path "*/containers/storage/*" -o -path "*/containerd/*" -o -path "*/kubelet/*" -o -path "/snap/*" \) -prune -o -perm /6000 -type f -print)
   done
}
```

**Running configuration**

Run the following script. Nothing should be returned (any output names a privileged program not covered by a loaded rule):

```
#!/usr/bin/env bash

{
   UID_MIN="$(awk '/^\s*UID_MIN/{print $2}' /etc/login.defs)"
   RUNNING="$(auditctl -l)"
   for PARTITION in $(findmnt -n -l -k -it $(awk '/nodev/ { print $2 }' /proc/filesystems | paste -sd,) | grep -Pv "noexec|nosuid" | awk '{print $1}'); do
      while IFS= read -r FILE; do
         ok=""
         while IFS= read -r L; do
            grep -Pq -- '-a\s+(always,exit|exit,always)' <<< "$L" \
            && grep -Pq -- '-F\s+perm=x' <<< "$L" \
            && grep -Pq -- "-F\s+auid>=${UID_MIN}" <<< "$L" \
            && grep -Pq -- '-F\s+auid!=(unset|-1|4294967295)' <<< "$L" && ok="Y"
         done < <(printf '%s\n' "$RUNNING" | grep -- "path=${FILE}")
         [ -z "$ok" ] && printf 'MISSING or incomplete loaded rule: %s\n' "$FILE"
      done < <(find "${PARTITION}" -xdev \( -path "*/containers/storage/*" -o -path "*/containerd/*" -o -path "*/kubelet/*" -o -path "/snap/*" \) -prune -o -perm /6000 -type f -print)
   done
}
```

The running configuration normalizes some fields (for example `-F auid!=unset` is shown as `-F auid!=-1`, and `-k key` as `-F key=key`); the checks above accept these equivalent forms.

**Excluded paths.** `noexec`/`nosuid` mounts confer no execution or privilege and are out of scope. Ephemeral, runtime-managed container and snap layer paths (`*/containers/storage/*`, `*/containerd/*`, `*/kubelet/*`, `/snap/*`) are also excluded: their setuid files live in versioned/overlay paths that churn and execute inside container namespaces, so a host `-F path=` rule cannot usefully audit them. The control targets unprivileged use of host privileged commands.

#### Remediation

Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor the use of privileged commands.

Example script:

```
#!/usr/bin/env bash

{
  UID_MIN=$(awk '/^\s*UID_MIN/{print $2}' /etc/login.defs)
  AUDIT_RULE_FILE="/etc/audit/rules.d/50-privileged.rules"
  # Emit a rule only for the audit ABIs the running kernel supports
  ARCHES=""; for ARCH in b64 b32; do ausyscall "$ARCH" execve >/dev/null 2>&1 && ARCHES="${ARCHES:+$ARCHES }$ARCH"; done
  NEW_DATA=()
  for PARTITION in $(findmnt -n -l -k -it $(awk '/nodev/ { print $2 }' /proc/filesystems | paste -sd,) | grep -Pv "noexec|nosuid" | awk '{print $1}'); do
    while IFS= read -r FILE; do
      for ARCH in $ARCHES; do
        NEW_DATA+=("-a always,exit -F arch=$ARCH -S all -F path=${FILE} -F perm=x -F auid>=${UID_MIN} -F auid!=unset -k privileged")
      done
    done < <(find "${PARTITION}" -xdev \( -path "*/containers/storage/*" -o -path "*/containerd/*" -o -path "*/kubelet/*" -o -path "/snap/*" \) -prune -o -perm /6000 -type f -print)
  done
  readarray &> /dev/null -t OLD_DATA < "${AUDIT_RULE_FILE}"
  COMBINED_DATA=( "${OLD_DATA[@]}" "${NEW_DATA[@]}" )
  printf '%s\n' "${COMBINED_DATA[@]}" | sort -u > "${AUDIT_RULE_FILE}"
}
```

Merge and load the rules into active configuration:

```
# augenrules --load
```

Check if reboot is required.

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

**Special mount points**

If there are any special mount points that are not visible by default from just scanning `/`, change the `PARTITION` variable to the appropriate partition and re-run the remediation.

**Excluded paths.** `noexec`/`nosuid` mounts, and the ephemeral container/snap layer paths pruned above (`*/containers/storage/*`, `*/containerd/*`, `*/kubelet/*`, `/snap/*`), are intentionally out of scope: those setuid files live in versioned/overlay paths that churn and execute inside container namespaces, so a host `-F path=` rule cannot usefully audit them. The recommendation targets unprivileged use of host privileged commands.

#### Default Value

By default, no audit rules are present to monitor the use of privileged (setuid/setgid) commands.

#### References

1. NIST SP 800-53:rev5:AC-6 (9)

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.8 Collect Command-Line Audit Logs<br>Collect command-line audit logs. Example implementations include collecting audit logs from PowerShell®, BASH™, and remote administrative terminals. |  | ● | ● |
| v7 | 8.8 Enable Command-line Audit Logging<br>Enable command-line audit logging for command shells, such as Microsoft Powershell and Bash. |  | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-11"></a>

### 6.2.3.11 Ensure unsuccessful file access attempts are collected (Automated)

*PDF pages 899-902*

> **Derived for automation** (not CIS text): 8 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

Monitor for unsuccessful attempts to access files. The following parameters are associated with system calls that control files:

- creation - `creat`

- opening - `open` , `openat`

- truncation - `truncate` , `ftruncate`

An audit log record will only be written if all of the following criteria is met for the user when trying to access a file:

- a non-privileged user (`auid>=UID_MIN`)

- is not a Daemon event (`auid=4294967295/unset/-1`)

- if the system call returned `EACCES` (permission denied) or EPERM (some other permanent error associated with the specific system call)

#### Rationale

Failed attempts to open, create or truncate files could be an indication that an individual or process is trying to gain unauthorized access to the system.

#### Audit

1. Run the following command to verify the rule(s) are present in a rules file:

```
# grep -Ps -- '(EACCES|EPERM)' /etc/audit/rules.d/*.rules
```

Verify a rule equivalent to each line below is present, one per audit ABI the kernel supports:

```
-a always,exit -F arch=b64 -S creat,open,openat,truncate,ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=unset -k access
-a always,exit -F arch=b32 -S creat,open,openat,truncate,ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=unset -k access
-a always,exit -F arch=b64 -S creat,open,openat,truncate,ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=unset -k access
-a always,exit -F arch=b32 -S creat,open,openat,truncate,ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=unset -k access
```

2. Run the following command to verify the rule(s) are loaded in the running configuration:

```
# auditctl -l | grep -Ps -- '(EACCES|EPERM)'
```

Verify the same rules are loaded; `auditctl -l` displays them in the normalized form below:

```
-a always,exit -F arch=b64 -S creat,open,openat,truncate,ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=-1 -F key=access
-a always,exit -F arch=b32 -S creat,open,openat,truncate,ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=-1 -F key=access
-a always,exit -F arch=b64 -S creat,open,openat,truncate,ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=-1 -F key=access
-a always,exit -F arch=b32 -S creat,open,openat,truncate,ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=-1 -F key=access
```

#### Remediation

1. Add the audit rule(s) for the `creat`, `open`, `openat`, `truncate`, and `ftruncate` system calls. The procedure adds a rule for each audit ABI (b64/b32) the running kernel supports and skips any unsupported ABI or system call, so `augenrules` `--load` does not error. Run:

```
#!/usr/bin/env bash

{
   UID_MIN="$(awk '/^[[:space:]]*UID_MIN/{print $2}' /etc/login.defs)"
   for ARCH in b64 b32; do
      CALLS=""; for C in creat open openat truncate ftruncate; do ausyscall "$ARCH" "$C" >/dev/null 2>&1 && CALLS="${CALLS:+$CALLS,}$C"; done
      [ -n "$CALLS" ] && printf '%s\n' "-a always,exit -F arch=$ARCH -S $CALLS -F exit=-EACCES -F auid>=$UID_MIN -F auid!=unset -k access"
      [ -n "$CALLS" ] && printf '%s\n' "-a always,exit -F arch=$ARCH -S $CALLS -F exit=-EPERM -F auid>=$UID_MIN -F auid!=unset -k access"
   done >> /etc/audit/rules.d/50-access.rules
}
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, no audit rule is present to record the `creat`, `open`, `openat`, `truncate`, and `ftruncate` system calls.

#### References

1. NIST SP 800-53:rev5:AU-2 c

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-12"></a>

### 6.2.3.12 Ensure events that modify /etc/group information are collected (Automated)

*PDF pages 903-905*

> **Derived for automation** (not CIS text): 1 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

Record events affecting the modification of user or group information, including that of passwords and old passwords if in use.

- `/etc/group` - system groups

#### Rationale

Unexpected changes to these files could be an indication that the system has been compromised and that an unauthorized user is attempting to hide their activities or compromise additional accounts.

#### Audit

1. Run the following command to verify the rule(s) are present in a rules file:

```
# grep -Ps -- '/etc/group' /etc/audit/rules.d/*.rules
```

Verify a watch rule covering the target below is present: in either the modern `-F` `path=`/`-F dir=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

```
-a always,exit -S all -F path=/etc/group -F perm=wa -F key=identity
```

2. Run the following command to verify the rule(s) are loaded in the running configuration:

```
# auditctl -l | grep -Ps -- '/etc/group'
```

Verify the same watch rule is loaded (either form is accepted):

```
-a always,exit -S all -F path=/etc/group -F perm=wa -F key=identity
```

#### Remediation

1. Add the audit rule(s) that monitor changes to `/etc/group`. The procedure adds each rule only for targets that exist, so `augenrules --load` does not error. Run:

```
#!/usr/bin/env bash

{
   [ -e /etc/group ] && printf '%s\n' "-a always,exit -S all -F path=/etc/group -F perm=wa -F key=identity"
} >> /etc/audit/rules.d/50-identity.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, no audit rule is present to monitor changes to `/etc/group`.

#### References

1. NIST SP 800-53:rev5:AC-2 (4)

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 4.8 Log and Alert on Changes to Administrative Group Membership<br>Configure systems to issue a log entry and alert when an account is added to or removed from any group assigned administrative privileges. |  | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-13"></a>

### 6.2.3.13 Ensure events that modify /etc/passwd information are collected (Automated)

*PDF pages 906-907*

> **Derived for automation** (not CIS text): 1 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

Record events affecting the modification of user or group information, including that of passwords and old passwords if in use.

- `/etc/passwd` - system users

#### Rationale

Unexpected changes to these files could be an indication that the system has been compromised and that an unauthorized user is attempting to hide their activities or compromise additional accounts.

#### Audit

1. Run the following command to verify the rule(s) are present in a rules file:

```
# grep -Ps -- '/etc/passwd' /etc/audit/rules.d/*.rules
```

Verify a watch rule covering the target below is present: in either the modern `-F` `path=`/`-F dir=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

```
-a always,exit -S all -F path=/etc/passwd -F perm=wa -F key=identity
```

2. Run the following command to verify the rule(s) are loaded in the running configuration:

```
# auditctl -l | grep -Ps -- '/etc/passwd'
```

Verify the same watch rule is loaded (either form is accepted):

```
-a always,exit -S all -F path=/etc/passwd -F perm=wa -F key=identity
```

#### Remediation

1. Add the audit rule(s) that monitor changes to `/etc/passwd`. The procedure adds each rule only for targets that exist, so `augenrules --load` does not error. Run:

```
#!/usr/bin/env bash

{
   [ -e /etc/passwd ] && printf '%s\n' "-a always,exit -S all -F path=/etc/passwd -F perm=wa -F key=identity"
} >> /etc/audit/rules.d/50-identity.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, no audit rule is present to monitor changes to `/etc/passwd`.

#### References

1. NIST SP 800-53:rev5:AC-2 (4)

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-14"></a>

### 6.2.3.14 Ensure events that modify /etc/shadow and /etc/gshadow are collected (Automated)

*PDF pages 908-910*

> **Derived for automation** (not CIS text): 2 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

Record events affecting the modification of user or group information, including that of passwords and old passwords if in use.

- `/etc/gshadow` - encrypted password for each group

- `/etc/shadow` - system user passwords

#### Rationale

Unexpected changes to these files could be an indication that the system has been compromised and that an unauthorized user is attempting to hide their activities or compromise additional accounts.

#### Audit

1. Run the following command to verify the rule(s) are present in a rules file:

```
# grep -Ps -- 'shadow' /etc/audit/rules.d/*.rules
```

Verify a watch rule covering each target below is present: in either the modern `-F` `path=`/`-F dir=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

```
-a always,exit -S all -F path=/etc/shadow -F perm=wa -F key=identity
-a always,exit -S all -F path=/etc/gshadow -F perm=wa -F key=identity
```

2. Run the following command to verify the rule(s) are loaded in the running configuration:

```
# auditctl -l | grep -Ps -- 'shadow'
```

Verify the same watch rules are loaded (either form is accepted):

```
-a always,exit -S all -F path=/etc/shadow -F perm=wa -F key=identity
-a always,exit -S all -F path=/etc/gshadow -F perm=wa -F key=identity
```

#### Remediation

1. Add the audit rule(s) that monitor changes to `/etc/gshadow` and `/etc/shadow`. The procedure adds each rule only for targets that exist, so `augenrules --load` does not error. Run:

```
#!/usr/bin/env bash

{
   [ -e /etc/gshadow ] && printf '%s\n' "-a always,exit -S all -F path=/etc/gshadow -F perm=wa -F key=identity"
   [ -e /etc/shadow ] && printf '%s\n' "-a always,exit -S all -F path=/etc/shadow -F perm=wa -F key=identity"
} >> /etc/audit/rules.d/50-identity.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, no audit rule is present to monitor changes to `/etc/gshadow` and `/etc/shadow`.

#### References

1. NIST SP 800-53:rev5:AC-2 (4)

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.14 Log Sensitive Data Access<br>Log sensitive data access, including modification and disposal. |  |  | ● |
| v7 | 14.9 Enforce Detail Logging for Access or Changes to Sensitive Data<br>Enforce detailed audit logging for access to sensitive data or changes to sensitive data (utilizing tools such as File Integrity Monitoring or Security Information and Event Monitoring). |  |  | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-15"></a>

### 6.2.3.15 Ensure events that modify /etc/security/opasswd are collected (Automated)

*PDF pages 911-912*

> **Derived for automation** (not CIS text): 1 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

Record events affecting the modification of user or group information, including that of passwords and old passwords if in use.

- `/etc/security/opasswd` - storage of old passwords if the relevant PAM module is in use

#### Rationale

Unexpected changes to these files could be an indication that the system has been compromised and that an unauthorized user is attempting to hide their activities or compromise additional accounts.

#### Audit

1. Run the following command to verify the rule(s) are present in a rules file:

```
# grep -Ps -- 'opasswd' /etc/audit/rules.d/*.rules
```

Verify a watch rule covering the target below is present: in either the modern `-F` `path=`/`-F dir=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

```
-a always,exit -S all -F path=/etc/security/opasswd -F perm=wa -F key=identity
```

2. Run the following command to verify the rule(s) are loaded in the running configuration:

```
# auditctl -l | grep -Ps -- 'opasswd'
```

Verify the same watch rule is loaded (either form is accepted):

```
-a always,exit -S all -F path=/etc/security/opasswd -F perm=wa -F key=identity
```

#### Remediation

1. Add the audit rule(s) that monitor changes to `/etc/security/opasswd`. The procedure adds each rule only for targets that exist, so `augenrules --load` does not error. Run:

```
#!/usr/bin/env bash

{
   [ -e /etc/security/opasswd ] && printf '%s\n' "-a always,exit -S all -F path=/etc/security/opasswd -F perm=wa -F key=identity"
} >> /etc/audit/rules.d/50-identity.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, no audit rule is present to monitor changes to `/etc/security/opasswd`.

#### References

1. NIST SP 800-53:rev5:AU-2 c

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.14 Log Sensitive Data Access<br>Log sensitive data access, including modification and disposal. |  |  | ● |
| v7 | 14.9 Enforce Detail Logging for Access or Changes to Sensitive Data<br>Enforce detailed audit logging for access to sensitive data or changes to sensitive data (utilizing tools such as File Integrity Monitoring or Security Information and Event Monitoring). |  |  | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-16"></a>

### 6.2.3.16 Ensure events that modify /etc/nsswitch.conf file are collected (Automated)

*PDF pages 913-914*

> **Derived for automation** (not CIS text): 1 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

Record events affecting the modification of user or group information, including that of passwords and old passwords if in use.

- `/etc/nsswitch.conf` - file configures how the system uses various databases and name resolution mechanisms

#### Rationale

Unexpected changes to these files could be an indication that the system has been compromised and that an unauthorized user is attempting to hide their activities or compromise additional accounts.

#### Audit

1. Run the following command to verify the rule(s) are present in a rules file:

```
# grep -Ps -- 'nsswitch' /etc/audit/rules.d/*.rules
```

Verify a watch rule covering the target below is present: in either the modern `-F` `path=`/`-F dir=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

```
-a always,exit -S all -F path=/etc/nsswitch.conf -F perm=wa -F key=identity
```

2. Run the following command to verify the rule(s) are loaded in the running configuration:

```
# auditctl -l | grep -Ps -- 'nsswitch'
```

Verify the same watch rule is loaded (either form is accepted):

```
-a always,exit -S all -F path=/etc/nsswitch.conf -F perm=wa -F key=identity
```

#### Remediation

1. Add the audit rule(s) that monitor changes to `/etc/nsswitch.conf`. The procedure adds each rule only for targets that exist, so `augenrules --load` does not error. Run:

```
#!/usr/bin/env bash

{
   [ -e /etc/nsswitch.conf ] && printf '%s\n' "-a always,exit -S all -F path=/etc/nsswitch.conf -F perm=wa -F key=identity"
} >> /etc/audit/rules.d/50-identity.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, no audit rule is present to monitor changes to `/etc/nsswitch.conf`.

#### References

1. NIST SP 800-53:rev5:AU-2 c

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-17"></a>

### 6.2.3.17 Ensure events that modify /etc/pam.conf and /etc/pam.d/ information are collected (Automated)

*PDF pages 915-917*

> **Derived for automation** (not CIS text): 2 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

Record events affecting the modification of user or group information, including that of passwords and old passwords if in use.

- `/etc/pam.conf` - file determines the authentication services to be used, and the order in which the services are used.

- `/etc/pam.d` - directory contains the PAM configuration files for each PAM-aware application.

#### Rationale

Unexpected changes to these files could be an indication that the system has been compromised and that an unauthorized user is attempting to hide their activities or compromise additional accounts.

#### Audit

1. Run the following command to verify the rule(s) are present in a rules file:

```
# grep -Ps -- 'pam' /etc/audit/rules.d/*.rules
```

Verify a watch rule covering each target below is present: in either the modern `-F` `path=`/`-F dir=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

```
-a always,exit -S all -F path=/etc/pam.conf -F perm=wa -F key=identity
-a always,exit -S all -F dir=/etc/pam.d -F perm=wa -F key=identity
```

2. Run the following command to verify the rule(s) are loaded in the running configuration:

```
# auditctl -l | grep -Ps -- 'pam'
```

Verify the same watch rules are loaded (either form is accepted):

```
-a always,exit -S all -F path=/etc/pam.conf -F perm=wa -F key=identity
-a always,exit -S all -F dir=/etc/pam.d -F perm=wa -F key=identity
```

#### Remediation

1. Add the audit rule(s) that monitor changes to `/etc/pam.conf` and `/etc/pam.d`. The procedure adds each rule only for targets that exist, so `augenrules --load` does not error. Run:

```
#!/usr/bin/env bash

{
   [ -e /etc/pam.conf ] && printf '%s\n' "-a always,exit -S all -F path=/etc/pam.conf -F perm=wa -F key=identity"
   [ -d /etc/pam.d ] && printf '%s\n' "-a always,exit -S all -F dir=/etc/pam.d -F perm=wa -F key=identity"
} >> /etc/audit/rules.d/50-identity.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, no audit rule is present to monitor changes to `/etc/pam.conf` and `/etc/pam.d`.

#### References

1. NIST SP 800-53:rev5:AU-2 c

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-18"></a>

### 6.2.3.18 Ensure discretionary access control permission modification events chmod,fchmod,fchmodat are collected (Automated)

*PDF pages 918-920*

> **Derived for automation** (not CIS text): 4 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

Monitor changes to file permissions, attributes, ownership and group. The parameters in this section track changes for system calls that affect file permissions and attributes. The following commands and system calls effect the permissions, ownership and various attributes of files.

- `chmod`: changes the mode of the file

- `fchmod`: changes the mode of the file referred to by the open file descriptor

- `fchmodat`: change permissions of a file

In all cases, an audit record will only be written for non-system user ids and will ignore Daemon events. All audit records will be tagged with the identifier "perm_mod."

#### Rationale

Monitoring for changes in file attributes could alert a system administrator to activity that could indicate intruder activity or policy violation.

#### Audit

1. Run the following command to verify the rule(s) are present in a rules file:

```
# grep -Ps -- 'chmod' /etc/audit/rules.d/*.rules
```

Verify a rule equivalent to each line below is present:

```
-a always,exit -F arch=b64 -S chmod,fchmod,fchmodat -F auid>=1000 -F auid!=unset -F key=perm_mod
-a always,exit -F arch=b32 -S chmod,fchmod,fchmodat -F auid>=1000 -F auid!=unset -F key=perm_mod
```

2. Run the following command to verify the rule(s) are loaded in the running configuration:

```
# auditctl -l | grep -Ps -- 'chmod'
```

Verify the same rules are loaded; `auditctl -l` displays them in the normalized form below:

```
-a always,exit -F arch=b64 -S chmod,fchmod,fchmodat -F auid>=1000 -F auid!=-1 -F key=perm_mod
-a always,exit -F arch=b32 -S chmod,fchmod,fchmodat -F auid>=1000 -F auid!=-1 -F key=perm_mod
```

#### Remediation

1. Add the audit rule(s) for the `chmod`, `fchmod`, and `fchmodat` system calls. The procedure adds a rule for each audit ABI (b64/b32) the running kernel supports and skips any unsupported ABI or system call, so `augenrules --load` does not error. Run:

```
#!/usr/bin/env bash

{
   UID_MIN="$(awk '/^[[:space:]]*UID_MIN/{print $2}' /etc/login.defs)"
   for ARCH in b64 b32; do
      CALLS=""; for C in chmod fchmod fchmodat; do ausyscall "$ARCH"
"$C" >/dev/null 2>&1 && CALLS="${CALLS:+$CALLS,}$C"; done
      [ -n "$CALLS" ] && printf '%s\n' "-a always,exit -F arch=$ARCH -S $CALLS -F auid>=$UID_MIN -F auid!=unset -F key=perm_mod"
   done >> /etc/audit/rules.d/50-perm_mod.rules
}
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, no audit rule is present to record the `chmod`, `fchmod`, and `fchmodat` system calls.

#### References

1. NIST SP 800-53:rev5:AU-2 c

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-19"></a>

### 6.2.3.19 Ensure discretionary access control permission modification events chown,fchown,lchown,fchownat are collected (Automated)

*PDF pages 921-923*

> **Derived for automation** (not CIS text): 4 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

Monitor changes to file permissions, attributes, ownership and group. The parameters in this section track changes for system calls that affect file permissions and attributes. The following commands and system calls effect the permissions, ownership and various attributes of files.

- `chown`: changes the user and/or group ownership of each given file

- `fchown`: changes the ownership of the file referred to by the open file descriptor

- `fchownat`: change ownership of a file relative to a directory file descriptor

- `lchown`: change the owner and group of a file

In all cases, an audit record will only be written for non-system user ids and will ignore Daemon events. All audit records will be tagged with the identifier "perm_mod."

#### Rationale

Monitoring for changes in file attributes could alert a system administrator to activity that could indicate intruder activity or policy violation.

#### Audit

1. Run the following command to verify the rule(s) are present in a rules file:

```
# grep -Ps -- 'chown' /etc/audit/rules.d/*.rules
```

Verify a rule equivalent to each line below is present:

```
-a always,exit -F arch=b64 -S chown,fchown,lchown,fchownat -F auid>=1000 -F auid!=unset -F key=perm_mod
-a always,exit -F arch=b32 -S chown,fchown,lchown,fchownat -F auid>=1000 -F auid!=unset -F key=perm_mod
```

2. Run the following command to verify the rule(s) are loaded in the running configuration:

```
# auditctl -l | grep -Ps -- 'chown'
```

Verify the same rules are loaded; `auditctl -l` displays them in the normalized form below:

```
-a always,exit -F arch=b64 -S chown,fchown,lchown,fchownat -F auid>=1000 -F auid!=-1 -F key=perm_mod
-a always,exit -F arch=b32 -S chown,fchown,lchown,fchownat -F auid>=1000 -F auid!=-1 -F key=perm_mod
```

#### Remediation

1. Add the audit rule(s) for the `chown`, `fchown`, `lchown`, and `fchownat` system calls. The procedure adds a rule for each audit ABI (b64/b32) the running kernel supports and skips any unsupported ABI or system call, so `augenrules --``load` does not error. Run:

```
#!/usr/bin/env bash

{
   UID_MIN="$(awk '/^[[:space:]]*UID_MIN/{print $2}' /etc/login.defs)"
   for ARCH in b64 b32; do
      CALLS=""; for C in chown fchown lchown fchownat; do ausyscall "$ARCH"
"$C" >/dev/null 2>&1 && CALLS="${CALLS:+$CALLS,}$C"; done
      [ -n "$CALLS" ] && printf '%s\n' "-a always,exit -F arch=$ARCH -S $CALLS -F auid>=$UID_MIN -F auid!=unset -F key=perm_mod"
   done >> /etc/audit/rules.d/50-perm_mod.rules
}
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, no audit rule is present to record the `chown`, `fchown`, `lchown`, and `fchownat` system calls.

#### References

1. NIST SP 800-53:rev5:AU-2 c

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-20"></a>

### 6.2.3.20 Ensure discretionary access control permission modification events setxattr,lsetxattr,fsetxattr,removexattr,lremovexattr,fremovexattr collected (Automated)

*PDF pages 924-926*

> **Derived for automation** (not CIS text): 4 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

Monitor changes to file permissions, attributes, ownership and group. The parameters in this section track changes for system calls that affect file permissions and attributes. The following commands and system calls effect the permissions, ownership and various attributes of files.

- `setxattr`

- `lsetxattr`

- `fsetxattr`

- `removexattr`

- `lremovexattr`

- `fremovexattr`

In all cases, an audit record will only be written for non-system user ids and will ignore Daemon events. All audit records will be tagged with the identifier "perm_mod."

#### Rationale

Monitoring for changes in file attributes could alert a system administrator to activity that could indicate intruder activity or policy violation.

#### Audit

1. Run the following command to verify the rule(s) are present in a rules file:

```
# grep -Ps -- 'xattr' /etc/audit/rules.d/*.rules
```

Verify a rule equivalent to each line below is present:

```
-a always,exit -F arch=b64 -S setxattr,lsetxattr,fsetxattr,removexattr,lremovexattr,fremovexattr -F auid>=1000 -F auid!=unset -F key=perm_mod
-a always,exit -F arch=b32 -S setxattr,lsetxattr,fsetxattr,removexattr,lremovexattr,fremovexattr -F auid>=1000 -F auid!=unset -F key=perm_mod
```

2. Run the following command to verify the rule(s) are loaded in the running configuration:

```
# auditctl -l | grep -Ps -- 'xattr'
```

Verify the same rules are loaded; `auditctl -l` displays them in the normalized form below:

```
-a always,exit -F arch=b64 -S setxattr,lsetxattr,fsetxattr,removexattr,lremovexattr,fremovexattr -F auid>=1000 -F auid!=-1 -F key=perm_mod
-a always,exit -F arch=b32 -S setxattr,lsetxattr,fsetxattr,removexattr,lremovexattr,fremovexattr -F auid>=1000 -F auid!=-1 -F key=perm_mod
```

#### Remediation

1. Add the audit rule(s) for the `setxattr`, `lsetxattr`, `fsetxattr`, `removexattr`, `lremovexattr`, and `fremovexattr` system calls. The procedure adds a rule for each audit ABI (b64/b32) the running kernel supports and skips any unsupported ABI or system call, so `augenrules --load` does not error. Run:

```
#!/usr/bin/env bash

{
   UID_MIN="$(awk '/^[[:space:]]*UID_MIN/{print $2}' /etc/login.defs)"
   for ARCH in b64 b32; do
      CALLS=""; for C in setxattr lsetxattr fsetxattr removexattr lremovexattr fremovexattr; do ausyscall "$ARCH" "$C" >/dev/null 2>&1 && CALLS="${CALLS:+$CALLS,}$C"; done
      [ -n "$CALLS" ] && printf '%s\n' "-a always,exit -F arch=$ARCH -S $CALLS -F auid>=$UID_MIN -F auid!=unset -F key=perm_mod"
   done >> /etc/audit/rules.d/50-perm_mod.rules
}
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, no audit rule is present to record the `setxattr`, `lsetxattr`, `fsetxattr`, `removexattr`, `lremovexattr`, and `fremovexattr` system calls.

#### References

1. NIST SP 800-53:rev5:AU-2 c

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-21"></a>

### 6.2.3.21 Ensure successful file system mounts are collected (Automated)

*PDF pages 927-929*

> **Derived for automation** (not CIS text): 4 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

Monitor the use of the `mount` system call. The `mount` (and `umount`) system call controls the mounting and unmounting of file systems. The parameters below configure the system to create an audit record when the mount system call is used by a non-privileged user.

#### Rationale

It is highly unusual for a non privileged user to `mount` file systems to the system. While tracking `mount` commands gives the system administrator evidence that external media may have been mounted (based on a review of the source of the mount and confirming it's an external media type), it does not conclusively indicate that data was exported to the media. System administrators who wish to determine if data were exported, would also have to track successful `open`, `creat` and `truncate` system calls requiring write access to a file under the mount point of the external media file system. This could give a fair indication that a write occurred. The only way to truly prove it, would be to track successful writes to the external media. Tracking write system calls could quickly fill up the audit log and is not recommended. Recommendations on configuration options to track data export to media is beyond the scope of this document.

#### Audit

1. Run the following command to verify the rule(s) are present in a rules file:

```
# grep -Ps -- 'mount' /etc/audit/rules.d/*.rules
```

Verify a rule equivalent to each line below is present:

```
-a always,exit -F arch=b64 -S mount -F auid>=1000 -F auid!=unset -k mounts
-a always,exit -F arch=b32 -S mount -F auid>=1000 -F auid!=unset -k mounts
```

2. Run the following command to verify the rule(s) are loaded in the running configuration:

```
# auditctl -l | grep -Ps -- 'mount'
```

Verify the same rules are loaded; `auditctl -l` displays them in the normalized form below:

```
-a always,exit -F arch=b64 -S mount -F auid>=1000 -F auid!=-1 -F key=mounts
-a always,exit -F arch=b32 -S mount -F auid>=1000 -F auid!=-1 -F key=mounts
```

#### Remediation

1. Add the audit rule(s) for the `mount` system call. The procedure adds a rule for each audit ABI (b64/b32) the running kernel supports and skips any unsupported ABI or system call, so `augenrules --load` does not error. Run:

```
#!/usr/bin/env bash

{
   UID_MIN="$(awk '/^[[:space:]]*UID_MIN/{print $2}' /etc/login.defs)"
   for ARCH in b64 b32; do
      CALLS=""; for C in mount; do ausyscall "$ARCH" "$C" >/dev/null 2>&1 && CALLS="${CALLS:+$CALLS,}$C"; done
      [ -n "$CALLS" ] && printf '%s\n' "-a always,exit -F arch=$ARCH -S $CALLS -F auid>=$UID_MIN -F auid!=unset -k mounts"
   done >> /etc/audit/rules.d/50-mounts.rules
}
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, no audit rule is present to record the `mount` system call.

#### References

1. NIST SP 800-53:rev5:AC-6 (9)

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-22"></a>

### 6.2.3.22 Ensure session initiation information is collected (Automated)

*PDF pages 930-932*

> **Derived for automation** (not CIS text): 3 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

Monitor session initiation events. The parameters in this section track changes to the files associated with session events.

- `/var/run/utmp` - tracks all currently logged in users.

- `/var/log/wtmp` - file tracks logins, logouts, shutdown, and reboot events.

- `/var/log/btmp` - keeps track of failed login attempts and can be read by entering the command `/usr/bin/last -f /var/log/btmp`.

All audit records will be tagged with the identifier "session."

#### Rationale

Monitoring these files for changes could alert a system administrator to logins occurring at unusual hours, which could indicate intruder activity (i.e. a user logging in at a time when they do not normally log in).

#### Audit

1. Run the following command to verify the rule(s) are present in a rules file:

```
# grep -Ps -- '(utmp|wtmp|btmp)' /etc/audit/rules.d/*.rules
```

Verify a watch rule covering each target below is present: in either the modern `-F` `path=`/`-F dir=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

```
-a always,exit -S all -F path=/var/run/utmp -F perm=wa -F key=session
-a always,exit -S all -F path=/var/log/wtmp -F perm=wa -F key=session
-a always,exit -S all -F path=/var/log/btmp -F perm=wa -F key=session
```

2. Run the following command to verify the rule(s) are loaded in the running configuration:

```
# auditctl -l | grep -Ps -- '(utmp|wtmp|btmp)'
```

Verify the same watch rules are loaded (either form is accepted):

```
-a always,exit -S all -F path=/var/run/utmp -F perm=wa -F key=session
-a always,exit -S all -F path=/var/log/wtmp -F perm=wa -F key=session
-a always,exit -S all -F path=/var/log/btmp -F perm=wa -F key=session
```

#### Remediation

1. Add the audit rule(s) that monitor changes to `/var/run/utmp`, `/var/log/wtmp`, and `/var/log/btmp`. The procedure adds each rule only for targets that exist, so `augenrules --load` does not error. Run:

```
#!/usr/bin/env bash

{
   [ -e /var/run/utmp ] && printf '%s\n' "-a always,exit -S all -F path=/var/run/utmp -F perm=wa -F key=session"
   [ -e /var/log/wtmp ] && printf '%s\n' "-a always,exit -S all -F path=/var/log/wtmp -F perm=wa -F key=session"
   [ -e /var/log/btmp ] && printf '%s\n' "-a always,exit -S all -F path=/var/log/btmp -F perm=wa -F key=session"
} >> /etc/audit/rules.d/50-session.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, no audit rule is present to monitor changes to `/var/run/utmp`, `/var/log/wtmp`, and `/var/log/btmp`.

#### References

1. NIST SP 800-53:rev5:AU-2 c

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-23"></a>

### 6.2.3.23 Ensure login and logout events are collected (Automated)

*PDF pages 933-935*

> **Derived for automation** (not CIS text): 2 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

Monitor login and logout events. The parameters below track changes to files associated with login/logout events.

- `/var/log/lastlog`: maintain records of the last time a user successfully logged in.

- `/var/run/faillock`: directory maintains records of login failures via the `pam_faillock` module.

#### Rationale

Monitoring login/logout events could provide a system administrator with information associated with brute force attacks against user logins.

#### Audit

1. Run the following command to verify the rule(s) are present in a rules file:

```
# grep -Ps -- '(lastlog|faillock)' /etc/audit/rules.d/*.rules
```

Verify a watch rule covering each target below is present: in either the modern `-F` `path=`/`-F dir=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

```
-a always,exit -S all -F path=/var/log/lastlog -F perm=wa -F key=logins
-a always,exit -S all -F dir=/var/run/faillock -F perm=wa -F key=logins
```

2. Run the following command to verify the rule(s) are loaded in the running configuration:

```
# auditctl -l | grep -Ps -- '(lastlog|faillock)'
```

Verify the same watch rules are loaded (either form is accepted):

```
-a always,exit -S all -F path=/var/log/lastlog -F perm=wa -F key=logins
-a always,exit -S all -F dir=/var/run/faillock -F perm=wa -F key=logins
```

#### Remediation

1. Add the audit rule(s) that monitor changes to `/var/log/lastlog` and `/var/run/faillock`. The procedure adds each rule only for targets that exist, so `augenrules --load` does not error. Run:

```
#!/usr/bin/env bash

{
   [ -e /var/log/lastlog ] && printf '%s\n' "-a always,exit -S all -F path=/var/log/lastlog -F perm=wa -F key=logins"
   [ -d /var/run/faillock ] && printf '%s\n' "-a always,exit -S all -F dir=/var/run/faillock -F perm=wa -F key=logins"
} >> /etc/audit/rules.d/50-login.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, no audit rule is present to monitor changes to `/var/log/lastlog` and `/var/run/faillock`.

#### References

1. NIST SP 800-53:rev5:AU-2 c

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-24"></a>

### 6.2.3.24 Ensure unlink file deletion events by users are collected (Automated)

*PDF pages 936-938*

> **Derived for automation** (not CIS text): 4 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

Monitor the use of system calls associated with the deletion or renaming of files and file attributes. This configuration statement sets up monitoring for:

- `unlink` - remove a file

- `unlinkat` - remove a file attribute system calls and tags them with the identifier "delete".

#### Rationale

Monitoring these calls from non-privileged users could provide a system administrator with evidence that inappropriate removal of files and file attributes associated with protected files is occurring. While this audit option will look at all events, system administrators will want to look for specific privileged files that are being deleted or altered.

#### Audit

1. Run the following command to verify the rule(s) are present in a rules file:

```
# grep -Ps -- 'unlink' /etc/audit/rules.d/*.rules
```

Verify a rule equivalent to each line below is present:

```
-a always,exit -F arch=b64 -S unlink,unlinkat -F auid>=1000 -F auid!=unset -F key=delete
-a always,exit -F arch=b32 -S unlink,unlinkat -F auid>=1000 -F auid!=unset -F key=delete
```

2. Run the following command to verify the rule(s) are loaded in the running configuration:

```
# auditctl -l | grep -Ps -- 'unlink'
```

Verify the same rules are loaded; `auditctl -l` displays them in the normalized form below:

```
-a always,exit -F arch=b64 -S unlink,unlinkat -F auid>=1000 -F auid!=-1 -F key=delete
-a always,exit -F arch=b32 -S unlink,unlinkat -F auid>=1000 -F auid!=-1 -F key=delete
```

#### Remediation

1. Add the audit rule(s) for the `unlink` and `unlinkat` system calls. The procedure adds a rule for each audit ABI (b64/b32) the running kernel supports and skips any unsupported ABI or system call, so `augenrules --load` does not error. Run:

```
#!/usr/bin/env bash

{
   UID_MIN="$(awk '/^[[:space:]]*UID_MIN/{print $2}' /etc/login.defs)"
   for ARCH in b64 b32; do
      CALLS=""; for C in unlink unlinkat; do ausyscall "$ARCH" "$C" >/dev/null 2>&1 && CALLS="${CALLS:+$CALLS,}$C"; done
      [ -n "$CALLS" ] && printf '%s\n' "-a always,exit -F arch=$ARCH -S $CALLS -F auid>=$UID_MIN -F auid!=unset -F key=delete"
   done >> /etc/audit/rules.d/50-delete.rules
}
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, no audit rule is present to record the `unlink` and `unlinkat` system calls.

#### References

1. NIST SP 800-53:rev5:AU-2 c

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-25"></a>

### 6.2.3.25 Ensure rename file deletion events by users are collected (Automated)

*PDF pages 939-941*

> **Derived for automation** (not CIS text): 4 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

Monitor the use of system calls associated with the deletion or renaming of files and file attributes. This configuration statement sets up monitoring for:

- `rename`: rename a file

- `renameat`: rename a file attribute

- `renameat2`: rename a file relative to directory file descriptors system calls and tags them with the identifier "delete".

#### Rationale

Monitoring these calls from non-privileged users could provide a system administrator with evidence that inappropriate removal of files and file attributes associated with protected files is occurring. While this audit option will look at all events, system administrators will want to look for specific privileged files that are being deleted or altered.

#### Audit

1. Run the following command to verify the rule(s) are present in a rules file:

```
# grep -Ps -- 'rename' /etc/audit/rules.d/*.rules
```

Verify a rule equivalent to each line below is present:

```
-a always,exit -F arch=b64 -S rename,renameat,renameat2 -F auid>=1000 -F auid!=unset -F key=delete
-a always,exit -F arch=b32 -S rename,renameat,renameat2 -F auid>=1000 -F auid!=unset -F key=delete
```

2. Run the following command to verify the rule(s) are loaded in the running configuration:

```
# auditctl -l | grep -Ps -- 'rename'
```

Verify the same rules are loaded; `auditctl -l` displays them in the normalized form below:

```
-a always,exit -F arch=b64 -S rename,renameat,renameat2 -F auid>=1000 -F auid!=-1 -F key=delete
-a always,exit -F arch=b32 -S rename,renameat,renameat2 -F auid>=1000 -F auid!=-1 -F key=delete
```

#### Remediation

1. Add the audit rule(s) for the `rename`, `renameat`, and `renameat2` system calls. The procedure adds a rule for each audit ABI (b64/b32) the running kernel supports and skips any unsupported ABI or system call, so `augenrules --``load` does not error. Run:

```
#!/usr/bin/env bash

{
   UID_MIN="$(awk '/^[[:space:]]*UID_MIN/{print $2}' /etc/login.defs)"
   for ARCH in b64 b32; do
      CALLS=""; for C in rename renameat renameat2; do ausyscall "$ARCH"
"$C" >/dev/null 2>&1 && CALLS="${CALLS:+$CALLS,}$C"; done
      [ -n "$CALLS" ] && printf '%s\n' "-a always,exit -F arch=$ARCH -S $CALLS -F auid>=$UID_MIN -F auid!=unset -F key=delete"
   done >> /etc/audit/rules.d/50-delete.rules
}
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, no audit rule is present to record the `rename`, `renameat`, and `renameat2` system calls.

#### References

1. NIST SP 800-53:rev5:AU-2 c

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.14 Log Sensitive Data Access<br>Log sensitive data access, including modification and disposal. |  |  | ● |
| v7 | 14.9 Enforce Detail Logging for Access or Changes to Sensitive Data<br>Enforce detailed audit logging for access to sensitive data or changes to sensitive data (utilizing tools such as File Integrity Monitoring or Security Information and Event Monitoring). |  |  | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-26"></a>

### 6.2.3.26 Ensure events that modify the system's Mandatory Access Controls are collected (Automated)

*PDF pages 942-944*

> **Derived for automation** (not CIS text): 3 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

Monitor SELinux, an implementation of mandatory access controls. The parameters below monitor any write access (potential additional, deletion or modification of files in the directory) or attribute changes to the `/etc/selinux/`, `/usr/share/selinux/`, and `/var/lib/selinux/` directories.

**Note:** If a different Mandatory Access Control method is used, changes to the corresponding directories should be audited.

#### Rationale

Changes to files in the `/etc/selinux/`, `/usr/share/selinux/`, and `/var/lib/selinux/` directories could indicate that an unauthorized user is attempting to modify access controls and change security contexts, leading to a compromise of the system.

#### Audit

1. Run the following command to verify the rule(s) are present in a rules file:

```
# grep -Ps -- 'selinux' /etc/audit/rules.d/*.rules
```

Verify a watch rule covering each target below is present: in either the modern `-F` `path=`/`-F dir=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

```
-a always,exit -S all -F dir=/etc/selinux -F perm=wa -F key=MAC-policy
-a always,exit -S all -F dir=/usr/share/selinux -F perm=wa -F key=MAC-policy
-a always,exit -S all -F dir=/var/lib/selinux -F perm=wa -F key=MAC-policy
```

2. Run the following command to verify the rule(s) are loaded in the running configuration:

```
# auditctl -l | grep -Ps -- 'selinux'
```

Verify the same watch rules are loaded (either form is accepted):

```
-a always,exit -S all -F dir=/etc/selinux -F perm=wa -F key=MAC-policy
-a always,exit -S all -F dir=/usr/share/selinux -F perm=wa -F key=MAC-policy
-a always,exit -S all -F dir=/var/lib/selinux -F perm=wa -F key=MAC-policy
```

#### Remediation

1. Add the audit rule(s) that monitor changes to `/etc/selinux`, `/usr/share/selinux`, and `/var/lib/selinux`. The procedure adds each rule only for targets that exist, so `augenrules --load` does not error. Run:

```
#!/usr/bin/env bash

{
   [ -d /etc/selinux ] && printf '%s\n' "-a always,exit -S all -F dir=/etc/selinux -F perm=wa -F key=MAC-policy"
   [ -d /usr/share/selinux ] && printf '%s\n' "-a always,exit -S all -F dir=/usr/share/selinux -F perm=wa -F key=MAC-policy"
   [ -d /var/lib/selinux ] && printf '%s\n' "-a always,exit -S all -F dir=/var/lib/selinux -F perm=wa -F key=MAC-policy"
} >> /etc/audit/rules.d/50-MAC-policy.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, no audit rule is present to monitor changes to `/etc/selinux`, `/usr/share/selinux`, and `/var/lib/selinux`.

#### References

1. NIST SP 800-53:rev5:AU-2 c

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-27"></a>

### 6.2.3.27 Ensure successful and unsuccessful attempts to use the chcon command are collected (Automated)

*PDF pages 945-946*

> **Derived for automation** (not CIS text): 2 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the `chcon` command.

#### Rationale

The `chcon` command is used to change file security context. Without generating audit records that are specific to the security and needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

1. Run the following command to verify the rule is present in a rules file:

```
# grep -Ps -- 'chcon' /etc/audit/rules.d/*.rules
```

Verify a watch rule covering the command below is present: in either the modern `-F` `path=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

```
-a always,exit -S all -F path=/usr/bin/chcon -F perm=x -F auid>=1000 -F auid!=unset -k perm_chng
```

2. Run the following command to verify the rule is loaded in the running configuration:

```
# auditctl -l | grep -Ps -- 'chcon'
```

Verify the same watch rule is loaded (either form is accepted; `auditctl -l` shows the kernel-normalized values below):

```
-a always,exit -S all -F path=/usr/bin/chcon -F perm=x -F auid>=1000 -F auid!=-1 -F key=perm_chng
```

#### Remediation

1. Add the audit rule(s) that monitor use of the `/usr/bin/chcon` command. The procedure adds the rule only when the command exists, so `augenrules --``load` does not error. Run:

```
#!/usr/bin/env bash

{
   UID_MIN="$(awk '/^[[:space:]]*UID_MIN/{print $2}' /etc/login.defs)"
   [ -e /usr/bin/chcon ] && printf '%s\n' "-a always,exit -S all -F path=/usr/bin/chcon -F perm=x -F auid>=$UID_MIN -F auid!=unset -k perm_chng"
} >> /etc/audit/rules.d/50-perm_chng.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, no audit rule is present to monitor use of the `/usr/bin/chcon` command.

#### References

1. NIST SP 800-53:rev5:AC-6 (9)

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.8 Collect Command-Line Audit Logs<br>Collect command-line audit logs. Example implementations include collecting audit logs from PowerShell®, BASH™, and remote administrative terminals. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-28"></a>

### 6.2.3.28 Ensure successful and unsuccessful attempts to use the setfacl command are collected (Automated)

*PDF pages 947-949*

> **Derived for automation** (not CIS text): 2 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the `setfacl` command

#### Rationale

This utility sets Access Control Lists (ACLs) of files and directories. Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

1. Run the following command to verify the rule is present in a rules file:

```
# grep -Ps -- 'setfacl' /etc/audit/rules.d/*.rules
```

Verify a watch rule covering the command below is present: in either the modern `-F` `path=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

```
-a always,exit -S all -F path=/usr/bin/setfacl -F perm=x -F auid>=1000 -F auid!=unset -k perm_chng
```

2. Run the following command to verify the rule is loaded in the running configuration:

```
# auditctl -l | grep -Ps -- 'setfacl'
```

Verify the same watch rule is loaded (either form is accepted; `auditctl -l` shows the kernel-normalized values below):

```
-a always,exit -S all -F path=/usr/bin/setfacl -F perm=x -F auid>=1000 -F auid!=-1 -F key=perm_chng
```

#### Remediation

1. Add the audit rule(s) that monitor use of the `/usr/bin/setfacl` command. The procedure adds the rule only when the command exists, so `augenrules -``-load` does not error. Run:

```
#!/usr/bin/env bash

{
   UID_MIN="$(awk '/^[[:space:]]*UID_MIN/{print $2}' /etc/login.defs)"
   [ -e /usr/bin/setfacl ] && printf '%s\n' "-a always,exit -S all -F path=/usr/bin/setfacl -F perm=x -F auid>=$UID_MIN -F auid!=unset -k perm_chng"
} >> /etc/audit/rules.d/50-perm_chng.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, no audit rule is present to monitor use of the `/usr/bin/setfacl` command.

#### References

1. NIST SP 800-53:rev5:AU-2 c

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-29"></a>

### 6.2.3.29 Ensure successful and unsuccessful attempts to use the chacl command are collected (Automated)

*PDF pages 950-951*

> **Derived for automation** (not CIS text): 2 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the `chacl` command.

`chacl` is an IRIX-compatibility command, and is maintained for those users who are familiar with its use from either XFS or IRIX.

#### Rationale

`chacl` changes the ACL(s) for a file or directory. Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

1. Run the following command to verify the rule is present in a rules file:

```
# grep -Ps -- 'chacl' /etc/audit/rules.d/*.rules
```

Verify a watch rule covering the command below is present: in either the modern `-F` `path=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

```
-a always,exit -S all -F path=/usr/bin/chacl -F perm=x -F auid>=1000 -F auid!=unset -k perm_chng
```

2. Run the following command to verify the rule is loaded in the running configuration:

```
# auditctl -l | grep -Ps -- 'chacl'
```

Verify the same watch rule is loaded (either form is accepted; `auditctl -l` shows the kernel-normalized values below):

```
-a always,exit -S all -F path=/usr/bin/chacl -F perm=x -F auid>=1000 -F auid!=-1 -F key=perm_chng
```

#### Remediation

1. Add the audit rule(s) that monitor use of the `/usr/bin/chacl` command. The procedure adds the rule only when the command exists, so `augenrules --``load` does not error. Run:

```
#!/usr/bin/env bash

{
   UID_MIN="$(awk '/^[[:space:]]*UID_MIN/{print $2}' /etc/login.defs)"
   [ -e /usr/bin/chacl ] && printf '%s\n' "-a always,exit -S all -F path=/usr/bin/chacl -F perm=x -F auid>=$UID_MIN -F auid!=unset -k perm_chng"
} >> /etc/audit/rules.d/50-perm_chng.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, no audit rule is present to monitor use of the `/usr/bin/chacl` command.

#### References

1. NIST SP 800-53:rev5:AU-2 c

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-30"></a>

### 6.2.3.30 Ensure successful and unsuccessful attempts to use the usermod command are collected (Automated)

*PDF pages 952-954*

> **Derived for automation** (not CIS text): 2 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the `usermod` command.

#### Rationale

The `usermod` command modifies the system account files to reflect the changes that are specified on the command line. Without generating audit records that are specific to the security and needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

1. Run the following command to verify the rule is present in a rules file:

```
# grep -Ps -- 'usermod' /etc/audit/rules.d/*.rules
```

Verify a watch rule covering the command below is present: in either the modern `-F` `path=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

```
-a always,exit -S all -F path=/usr/sbin/usermod -F perm=x -F auid>=1000 -F auid!=unset -k usermod
```

2. Run the following command to verify the rule is loaded in the running configuration:

```
# auditctl -l | grep -Ps -- 'usermod'
```

Verify the same watch rule is loaded (either form is accepted; `auditctl -l` shows the kernel-normalized values below):

```
-a always,exit -S all -F path=/usr/sbin/usermod -F perm=x -F auid>=1000 -F auid!=-1 -F key=usermod
```

#### Remediation

1. Add the audit rule(s) that monitor use of the `/usr/sbin/usermod` command. The procedure adds the rule only when the command exists, so `augenrules -``-load` does not error. Run:

```
#!/usr/bin/env bash

{
   UID_MIN="$(awk '/^[[:space:]]*UID_MIN/{print $2}' /etc/login.defs)"
   [ -e /usr/sbin/usermod ] && printf '%s\n' "-a always,exit -S all -F path=/usr/sbin/usermod -F perm=x -F auid>=$UID_MIN -F auid!=unset -k usermod"
} >> /etc/audit/rules.d/50-usermod.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, no audit rule is present to monitor use of the `/usr/sbin/usermod` command.

#### References

1. NIST SP 800-53:rev5:AC-6 (9)

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-31"></a>

### 6.2.3.31 Ensure kernel module loading unloading and modification is collected (Automated)

*PDF pages 955-956*

> **Derived for automation** (not CIS text): 2 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

Monitor the loading and unloading of kernel modules. All the loading / listing / dependency checking of modules is done by `kmod` via symbolic links.

#### Rationale

Monitoring the use of all the various ways to manipulate kernel modules could provide system administrators with evidence that an unauthorized change was made to a kernel module, possibly compromising the security of the system.

#### Audit

1. Run the following command to verify the rule is present in a rules file:

```
# grep -Ps -- '/usr/bin/kmod' /etc/audit/rules.d/*.rules
```

Verify a watch rule covering the command below is present: in either the modern `-F` `path=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

```
-a always,exit -S all -F path=/usr/bin/kmod -F perm=x -F auid>=1000 -F auid!=unset -k kernel_modules
```

2. Run the following command to verify the rule is loaded in the running configuration:

```
# auditctl -l | grep -Ps -- '/usr/bin/kmod'
```

Verify the same watch rule is loaded (either form is accepted; `auditctl -l` shows the kernel-normalized values below):

```
-a always,exit -S all -F path=/usr/bin/kmod -F perm=x -F auid>=1000 -F auid!=-1 -F key=kernel_modules
```

#### Remediation

1. Add the audit rule(s) that monitor use of the `/usr/bin/kmod` command. The procedure adds each rule only for targets that exist, so `augenrules --load` does not error. Run:

```
#!/usr/bin/env bash

{
   UID_MIN="$(awk '/^[[:space:]]*UID_MIN/{print $2}' /etc/login.defs)"
   [ -e /usr/bin/kmod ] && printf '%s\n' "-a always,exit -S all -F path=/usr/bin/kmod -F perm=x -F auid>=$UID_MIN -F auid!=unset -k kernel_modules"
} >> /etc/audit/rules.d/50-kernel_modules.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, no audit rule is present to monitor use of the `/usr/bin/kmod` command.

#### References

1. NIST SP 800-53:rev5:AC-6 (9)

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-32"></a>

### 6.2.3.32 Ensure kernel "init_module" and "finit_module" loading unloading and modification is collected (Automated)

*PDF pages 957-959*

> **Derived for automation** (not CIS text): 4 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

The following system calls control loading and unloading of modules:

- `init_module` - load a module

- `finit_module` - load a module (used when the overhead of using cryptographically signed modules to determine the authenticity of a module can be avoided)

Any execution of the loading and unloading module programs and system calls will trigger an audit record with an identifier of `modules`.

#### Rationale

Monitoring the use of all the various ways to manipulate kernel modules could provide system administrators with evidence that an unauthorized change was made to a kernel module, possibly compromising the security of the system.

#### Audit

1. Run the following command to verify the rule(s) are present in a rules file:

```
# grep -Ps -- 'init_module' /etc/audit/rules.d/*.rules
```

Verify a rule equivalent to each line below is present:

```
-a always,exit -F arch=b64 -S init_module,finit_module -F auid>=1000 -F auid!=unset -k kernel_modules
-a always,exit -F arch=b32 -S init_module,finit_module -F auid>=1000 -F auid!=unset -k kernel_modules
```

2. Run the following command to verify the rule(s) are loaded in the running configuration:

```
# auditctl -l | grep -Ps -- 'init_module'
```

Verify the same rules are loaded; `auditctl -l` displays them in the normalized form below:

```
-a always,exit -F arch=b64 -S init_module,finit_module -F auid>=1000 -F auid!=-1 -F key=kernel_modules
-a always,exit -F arch=b32 -S init_module,finit_module -F auid>=1000 -F auid!=-1 -F key=kernel_modules
```

#### Remediation

1. Add the audit rule(s) for the `init_module` and `finit_module` system calls. The procedure adds a rule for each audit ABI (b64/b32) the running kernel supports and skips any unsupported ABI or system call, so `augenrules --``load` does not error. Run:

```
#!/usr/bin/env bash

{
   UID_MIN="$(awk '/^[[:space:]]*UID_MIN/{print $2}' /etc/login.defs)"
   for ARCH in b64 b32; do
      CALLS=""; for C in init_module finit_module; do ausyscall "$ARCH"
"$C" >/dev/null 2>&1 && CALLS="${CALLS:+$CALLS,}$C"; done
      [ -n "$CALLS" ] && printf '%s\n' "-a always,exit -F arch=$ARCH -S $CALLS -F auid>=$UID_MIN -F auid!=unset -k kernel_modules"
   done >> /etc/audit/rules.d/50-kernel_modules.rules
}
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, no audit rule is present to record the `init_module` and `finit_module` system calls.

#### References

1. NIST SP 800-53:rev5:AC-6 (9)

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-33"></a>

### 6.2.3.33 Ensure kernel "delete_module" loading unloading and modification is collected (Automated)

*PDF pages 960-962*

> **Derived for automation** (not CIS text): 4 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

Monitor the loading and unloading of kernel modules. All the loading / listing / dependency checking of modules is done by `kmod` via symbolic links.

The following system calls control loading and unloading of modules:

- `delete_module` - delete a module

Any execution of the loading and unloading module programs and system calls will trigger an audit record with an identifier of `modules`.

#### Rationale

Monitoring the use of all the various ways to manipulate kernel modules could provide system administrators with evidence that an unauthorized change was made to a kernel module, possibly compromising the security of the system.

#### Audit

1. Run the following command to verify the rule(s) are present in a rules file:

```
# grep -Ps -- 'delete_module' /etc/audit/rules.d/*.rules
```

Verify a rule equivalent to each line below is present:

```
-a always,exit -F arch=b64 -S delete_module -F auid>=1000 -F auid!=unset -k kernel_modules
-a always,exit -F arch=b32 -S delete_module -F auid>=1000 -F auid!=unset -k kernel_modules
```

2. Run the following command to verify the rule(s) are loaded in the running configuration:

```
# auditctl -l | grep -Ps -- 'delete_module'
```

Verify the same rules are loaded; `auditctl -l` displays them in the normalized form below:

```
-a always,exit -F arch=b64 -S delete_module -F auid>=1000 -F auid!=-1 -F key=kernel_modules
-a always,exit -F arch=b32 -S delete_module -F auid>=1000 -F auid!=-1 -F key=kernel_modules
```

#### Remediation

1. Add the audit rule(s) for the `delete_module` system call. The procedure adds a rule for each audit ABI (b64/b32) the running kernel supports and skips any unsupported ABI or system call, so `augenrules --load` does not error. Run:

```
#!/usr/bin/env bash

{
   UID_MIN="$(awk '/^[[:space:]]*UID_MIN/{print $2}' /etc/login.defs)"
   for ARCH in b64 b32; do
      CALLS=""; for C in delete_module; do ausyscall "$ARCH" "$C" >/dev/null 2>&1 && CALLS="${CALLS:+$CALLS,}$C"; done
      [ -n "$CALLS" ] && printf '%s\n' "-a always,exit -F arch=$ARCH -S $CALLS -F auid>=$UID_MIN -F auid!=unset -k kernel_modules"
   done >> /etc/audit/rules.d/50-kernel_modules.rules
}
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, no audit rule is present to record the `delete_module` system call.

#### References

1. NIST SP 800-53:rev5:AC-6 (9)

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-34"></a>

### 6.2.3.34 Ensure the audit task list is configured (Automated)

*PDF pages 963-964*

#### Profile Applicability

- Level 2 - Server

#### Description

The audit `task` list is evaluated when a process is created and decides whether the kernel tracks that process's system calls. A `-a task,never` rule (shown by `auditctl` `-l` as `-a never,task`) turns system-call auditing off for every process created after the rule is loaded.

#### Rationale

While the rule is present, the system-call and file watch rules in this section are loaded but never record an event, so the permission changes, file deletions, time changes and other events they target go unrecorded.

#### Impact

Removing the rule enables system-call auditing, so the rules in this section begin recording events. This increases the number of audit records and adds a small per-system-call overhead (see "Audit log volume" in the section overview). Processes started while the rule was in effect are not audited until they are restarted; reboot after making the change.

#### Audit

1. Run the following command to verify no rules file suppresses system-call auditing:

```
# grep -Phs -- '^\h*-[aA]\h*(task,never|never,task)\b' /etc/audit/rules.d/*.rules
```

Nothing should be returned.

2. Run the following command to verify the running configuration does not suppress system-call auditing:

```
# auditctl -l | grep -P -- '^-a\h+never,task\b'
```

Nothing should be returned.

#### Remediation

Comment out any `-a task,never` or `-a never,task` line (including the `-A` form) in the audit rules files:

```
# sed -ri 's/^(\s*-[aA]\s*(task,never|never,task)\b.*)$/# \1/' /etc/audit/rules.d/*.rules
```

Merge and load the rules, then reboot so that every process, including services started at boot, is created with system-call auditing enabled:

```
# augenrules --load
# reboot
```

#### Default Value

The `audit` package's `/etc/audit/rules.d/audit.rules` contains `-a` `task,never` (the running configuration shows `-a never,task`); system-call auditing is suppressed.

#### References

1. NIST SP 800-53:rev5:AU-12 c

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

See the `audit.rules(7)` manual page ("task" list) and `auditctl(8)`.

<a id="rec-6-2-3-35"></a>

### 6.2.3.35 Ensure the audit configuration is loaded regardless of errors (Automated)

*PDF pages 965-966*

#### Profile Applicability

- Level 2 - Server

#### Description

Set `-c` flag so that `auditctl` will continue loading rules in spite of an error. The exit code will not be success if any rule fails to load.

#### Rationale

The default behaviour of `auditctl` is to stop loading any further rules if it encounters an error in the rules (for example a file watcher referencing a non-existent file). This can lead to auditd running without valid rules being present. It is best to have all valid rules loaded and active rather than a subset.

#### Audit

Run the following command to verify the `-c` flag is set in a rules file:

```
# grep -Ph -- '^\h*-c\b' /etc/audit/rules.d/*.rules | tail -1
```

Verify the output is:

```
-c
```

#### Remediation

Edit or create the file `/etc/audit/rules.d/01-initialize.rules` and add the line `-c` at the end of the file:

Example:

```
# printf '%s\n' "" "-c" >> /etc/audit/rules.d/01-initialize.rules
```

**Load audit rules**

Merge and load the rules into active configuration:

```
# augenrules --load
```

Check if reboot is required.

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, the `-c` directive is not configured; audit rule loading halts when an error is encountered.

#### References

1. NIST SP 800-53:rev5:AU-5 b

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

**Potential reboot required**

If the auditing configuration is locked (`-e 2`), then `augenrules` will not warn in any way that rules could not be loaded into the running configuration. A system reboot will be required to load the rules into the running configuration.

<a id="rec-6-2-3-36"></a>

### 6.2.3.36 Ensure the audit configuration is immutable (Automated)

*PDF pages 967-969*

> **Derived for automation** (not CIS text): 1 audit rules

#### Profile Applicability

- Level 2 - Server

#### Description

Set system audit so that audit rules cannot be modified with `auditctl`. Setting the flag "-e 2" forces audit to be put in immutable mode. Audit changes can only be made on system reboot.

**Note:** This setting will require the system to be rebooted to update the active `auditd` configuration settings.

#### Rationale

In immutable mode, unauthorized users cannot execute changes to the audit system to potentially hide malicious activity and then put the audit rules back. Users would most likely notice a system reboot and that could alert administrators of an attempt to make unauthorized audit changes.

#### Impact

Once the audit configuration is made immutable, any change to audit rules requires a system reboot to take effect.

#### Audit

1. Run the following command to verify the immutable flag is set in a rules file. This on-disk setting is the persistent compliance determinant:

```
# grep -Ph -- '^\h*-e\h+2\b' /etc/audit/rules.d/*.rules | tail -1
```

Verify the output is:

```
-e 2
```

2. Run the following command to check whether the immutable flag is active in the running configuration:

```
# auditctl -s | grep 'enabled'
```

Verify the output is:

```
enabled 2
```

A running value of `enabled 2` confirms the configuration is currently immutable. If step 1 returns `-e 2` but this returns `enabled 1`, the immutable flag is configured on disk but not yet active in the running kernel; it takes effect when the audit rules are reloaded at the next reboot. This is expected immediately after applying the audit rules (immutability is finalized on reboot so that rule changes are not locked out mid-configuration) and is not, on its own, a finding.

#### Remediation

Edit or create the file `/etc/audit/rules.d/99-finalize.rules` and add the line `-e 2` at the end of the file:

Example:

```
# printf '%s\n' "" "-e 2" >> /etc/audit/rules.d/99-finalize.rules
```

**Load audit rules**

Merge and load the rules into active configuration:

```
# augenrules --load
```

Check if reboot is required.

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### Default Value

By default, the audit configuration is not immutable (the `-e 2` directive is not set).

#### References

1. NIST SP 800-53:rev5:AU-9 a

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-37"></a>

### 6.2.3.37 Ensure the running and on disk configuration is the same (Automated)

*PDF pages 970-971*

#### Profile Applicability

- Level 2 - Server

#### Description

The Audit system have both on disk and running configuration. It is possible for these configuration settings to differ.

**Note:** Due to the limitations of `augenrules` and `auditctl`, it is not absolutely guaranteed that loading the rule sets via `augenrules --load` will result in all rules being loaded or even that the user will be informed if there was a problem loading the rules.

#### Rationale

Configuration differences between what is currently running and what is on disk could cause unexpected problems or may give a false impression of compliance requirements.

#### Audit

**Merged rule sets**

Ensure that all rules in `/etc/audit/rules.d` have been merged into `/etc/audit/audit.rules`:

```
# augenrules --check
```

Verify the output is:

```
/usr/sbin/augenrules: No change
```

Should there be any drift, run `augenrules --load` to merge and load all rules.

#### Remediation

If the rules are not aligned across all three areas (the `*.rules` files in `/etc/audit/rules.d/`, the merged `/etc/audit/audit.rules`, and the running kernel configuration), run the following command to merge and load all rules:

```
# augenrules --load
```

Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then echo "Reboot required to load rules"; fi
```

#### Default Value

`augenrules --check` reports `No change` on a default system.

#### References

1. NIST SP 800-53:rev5:CM-6 b

2. NIST CSF 2.0: PR.PS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

**Potential reboot required**

If the auditing configuration is locked (`-e 2`), then `augenrules` will not warn in any way that rules could not be loaded into the running configuration. A system reboot will be required to load the rules into the running configuration.

## 6.2.4 Configure auditd File Access

The Recommendations in this subsection restrict access to the components of the audit system: the audit **log files** and their directory (derived from `log_file` in `/etc/audit/auditd.conf`), the audit **configuration files** (`*.conf` and `*.rules` under `/etc/audit/`), and the audit **tools** (`auditctl`, `aureport`, `ausearch`, `autrace`, `auditd`, `augenrules`). Each is checked for an appropriately restrictive mode and correct user/group ownership so that unauthorized users cannot read, alter, or remove audit data, tamper with audit configuration, or misuse the audit utilities. On Amazon Linux 2023 the audit log group (`log_group` in `/etc/audit/auditd.conf`) is `root` by default; `adm` is also accepted.

<a id="rec-6-2-4-1"></a>

### 6.2.4.1 Ensure the audit log file directory mode is configured (Automated)

*PDF pages 973-974*

#### Profile Applicability

- Level 2 - Server

#### Description

The audit log directory contains audit log files.

#### Rationale

Audit information includes all information including: audit records, audit settings and audit reports. This information is needed to successfully audit system activity. This information must be protected from unauthorized modification or deletion. If this information were to be compromised, forensic analysis and discovery of the true source of potentially malicious system activity is impossible to achieve.

#### Impact

Overly restrictive permissions on the audit log directory could prevent processes or the log-management group from accessing the audit logs.

#### Audit

Run the following command to verify the audit log file directory is mode `0750` or more restrictive:

```
# stat -Lc '%n %a' "$(dirname "$(awk -F= '/^\s*log_file\s*/{print $2}' /etc/audit/auditd.conf | xargs)")"
```

Example output:

```
/var/log/audit 750
```

The mode should be `0750` or more restrictive (no write access for group and no access for other).

#### Remediation

Run the following command to configure the audit log directory to have a mode of `0750` or more restrictive:

```
# chmod g-w,o-rwx "$(dirname "$(awk -F= '/^\s*log_file\s*/{print $2}' /etc/audit/auditd.conf | xargs)")"
```

#### Default Value

The `audit` package installs `/var/log/audit` with mode `0700`.

#### References

1. NIST SP 800-53:rev5:AU-9 a

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-2-4-2"></a>

### 6.2.4.2 Ensure audit log files mode is configured (Automated)

*PDF pages 975-976*

#### Profile Applicability

- Level 2 - Server

#### Description

Audit log files contain information about the system and system activity.

#### Rationale

Access to audit records can reveal system and configuration data to attackers, potentially compromising its confidentiality.

#### Impact

Restricting audit log file permissions to the recommended mode may prevent tools or users that previously relied on broader access from reading the logs.

#### Audit

Run the following command to verify all audit log files are mode `0640` or more restrictive:

```
# [ -f /etc/audit/auditd.conf ] && find "$(dirname "$(awk -F= '/^\s*log_file\s*/{print $2}' /etc/audit/auditd.conf | xargs)")" -maxdepth 1 -type f -perm /0137
```

Nothing should be returned.

#### Remediation

Run the following command to remove more permissive mode than `0640` from audit log files:

```
# [ -f /etc/audit/auditd.conf ] && find "$(dirname "$(awk -F= '/^\s*log_file\s*/{print $2}' /etc/audit/auditd.conf | xargs)")" -maxdepth 1 -type f -perm /0137 -exec chmod u-x,g-wx,o-rwx {} +
```

#### Default Value

`/var/log/audit/audit.log` is mode `0600`.

#### References

1. NIST SP 800-53:rev5:AU-9 a

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-2-4-3"></a>

### 6.2.4.3 Ensure audit log files owner is configured (Automated)

*PDF pages 977-978*

#### Profile Applicability

- Level 2 - Server

#### Description

Audit log files contain information about the system and system activity.

#### Rationale

Access to audit records can reveal system and configuration data to attackers, potentially compromising its confidentiality.

#### Impact

Restricting audit log file ownership to `root` may prevent non-root accounts that previously read the logs from accessing them.

#### Audit

Run the following command to verify all audit log files are owned by the `root` user:

```
# [ -f /etc/audit/auditd.conf ] && find "$(dirname "$(awk -F= '/^\s*log_file\s*/{print $2}' /etc/audit/auditd.conf | xargs)")" -maxdepth 1 -type f ! -user root
```

Nothing should be returned.

#### Remediation

Run the following command to configure the audit log files to be owned by the `root` user:

```
# [ -f /etc/audit/auditd.conf ] && find "$(dirname "$(awk -F= '/^\s*log_file\s*/{print $2}' /etc/audit/auditd.conf | xargs)")" -maxdepth 1 -type f ! -user root -exec chown root {} +
```

#### Default Value

The audit log files in `/var/log/audit` are owned by `root`.

#### References

1. NIST SP 800-53:rev5:AU-9 a

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-2-4-4"></a>

### 6.2.4.4 Ensure audit log files group owner is configured (Automated)

*PDF pages 979-981*

#### Profile Applicability

- Level 2 - Server

#### Description

Audit log files contain information about the system and system activity.

#### Rationale

Access to audit records can reveal system and configuration data to attackers, potentially compromising its confidentiality.

#### Impact

Restricting audit log file group ownership to `root` (or `adm`) may prevent groups that previously relied on access from reading the logs.

#### Audit

Both of the following must be true.

1. Run the following command to verify the `log_group` parameter is set to `root` or `adm`:

```
# grep -Po '^\s*log_group\s*=\s*\K\S+' /etc/audit/auditd.conf
```

The returned value should be `root` or `adm`.

2. Run the following command to verify all audit log files are group-owned by `root` or `adm`:

```
# [ -f /etc/audit/auditd.conf ] && find "$(dirname "$(awk -F= '/^\s*log_file\s*/{print $2}' /etc/audit/auditd.conf | xargs)")" -maxdepth 1 -type f \( ! -group root -a ! -group adm \)
```

Nothing should be returned.

#### Remediation

1. Run the following command to configure the audit log files to be group-owned by the `root` group:

```
# [ -f /etc/audit/auditd.conf ] && find "$(dirname "$(awk -F= '/^\s*log_file\s*/{print $2}' /etc/audit/auditd.conf | xargs)")" -maxdepth 1 -type f \( ! -group root -a ! -group adm \) -exec chgrp root {} +
```

2. Run the following command to set the `log_group` parameter in the audit configuration file to `log_group = root`:

```
# sed -ri 's/^\s*#?\s*log_group\s*=\s*\S+(\s*#.*)?.*$/log_group = root\1/' /etc/audit/auditd.conf
```

3. Run the following command to restart the audit daemon to reload the configuration file:

```
# service auditd restart
```

**Note:**

- If the audit log file directory is not configured (`log_file` is unset in `/etc/audit/auditd.conf`), set a valid `log_file` location before applying the steps above.

- The `adm` group is also accepted. On Amazon Linux 2023, cloud-init adds the default user `ec2-user` to `adm`, so use `log_group = adm` only where every member of `adm` may read the audit logs.

#### Default Value

`log_group = root` is set in `/etc/audit/auditd.conf`, and the audit log files are group-owned by `root`.

#### References

1. NIST SP 800-53:rev5:AU-9 a

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-2-4-5"></a>

### 6.2.4.5 Ensure audit configuration files mode is configured (Automated)

*PDF pages 982-983*

#### Profile Applicability

- Level 2 - Server

#### Description

Audit configuration files control auditd and what events are audited.

#### Rationale

Access to the audit configuration files could allow unauthorized personnel to prevent the auditing of critical events.

Misconfigured audit configuration files may prevent the auditing of critical events or impact the system's performance by overwhelming the audit log. Misconfiguration of the audit configuration files may also make it more difficult to establish and investigate events relating to an incident.

#### Impact

Restricting audit configuration file permissions to the recommended mode may prevent tools or users that previously relied on broader access from reading them.

#### Audit

Run the following command to verify all audit configuration files are mode `0640` or more restrictive:

```
# find /etc/audit/ -type f \( -name '*.conf' -o -name '*.rules' \) -perm /0137
```

Nothing should be returned.

#### Remediation

Run the following command to remove more permissive mode than `0640` from the audit configuration files:

```
# find /etc/audit/ -type f \( -name '*.conf' -o -name '*.rules' \) -exec chmod u-x,g-wx,o-rwx {} +
```

**Note:** Rules files created by the remediations in "Configure auditd Rules" (for example `/etc/audit/rules.d/50-*.rules`) take the shell's umask; with the default umask `0022` they are created with mode `0644`. Run this remediation after those remediations.

#### Default Value

The `audit` package installs `/etc/audit/auditd.conf`, `/etc/audit/audit.rules` and `/etc/audit/audit-stop.rules` with mode `0640`, and `/etc/audit/rules.d/audit.rules` with mode `0600`.

#### References

1. NIST SP 800-53:rev5:AU-9 a

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-2-4-6"></a>

### 6.2.4.6 Ensure audit configuration files owner is configured (Automated)

*PDF pages 984-985*

#### Profile Applicability

- Level 2 - Server

#### Description

Audit configuration files control auditd and what events are audited.

#### Rationale

Access to the audit configuration files could allow unauthorized personnel to prevent the auditing of critical events.

Misconfigured audit configuration files may prevent the auditing of critical events or impact the system's performance by overwhelming the audit log. Misconfiguration of the audit configuration files may also make it more difficult to establish and investigate events relating to an incident.

#### Impact

Restricting audit configuration file ownership to `root` may prevent non-root accounts that previously had access from reading or changing them.

#### Audit

Run the following command to verify all audit configuration files are owned by the `root` user:

```
# find /etc/audit/ -type f \( -name '*.conf' -o -name '*.rules' \) ! -user root
```

Nothing should be returned.

#### Remediation

Run the following command to change ownership to `root` user:

```
# find /etc/audit/ -type f \( -name '*.conf' -o -name '*.rules' \) ! -user root -exec chown root {} +
```

#### Default Value

The audit configuration files in `/etc/audit/` are owned by `root`.

#### References

1. NIST SP 800-53:rev5:AU-9 a

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-2-4-7"></a>

### 6.2.4.7 Ensure audit configuration files group owner is configured (Automated)

*PDF pages 986-987*

#### Profile Applicability

- Level 2 - Server

#### Description

Audit configuration files control auditd and what events are audited.

#### Rationale

Access to the audit configuration files could allow unauthorized personnel to prevent the auditing of critical events.

Misconfigured audit configuration files may prevent the auditing of critical events or impact the system's performance by overwhelming the audit log. Misconfiguration of the audit configuration files may also make it more difficult to establish and investigate events relating to an incident.

#### Impact

Restricting audit configuration file group ownership to `root` may prevent groups that previously had access from reading or changing them.

#### Audit

Run the following command to verify all audit configuration files are group-owned by the `root` group:

```
# find /etc/audit/ -type f \( -name '*.conf' -o -name '*.rules' \) ! -group root
```

Nothing should be returned.

#### Remediation

Run the following command to change group to `root`:

```
# find /etc/audit/ -type f \( -name '*.conf' -o -name '*.rules' \) ! -group root -exec chgrp root {} +
```

#### Default Value

The audit configuration files in `/etc/audit/` are group-owned by `root`.

#### References

1. NIST SP 800-53:rev5:AU-9 a

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-2-4-8"></a>

### 6.2.4.8 Ensure audit tools mode is configured (Automated)

*PDF pages 988-989*

> **Derived for automation** (not CIS text): /sbin/auditctl mode=go-w; /sbin/aureport mode=go-w; /sbin/ausearch mode=go-w

#### Profile Applicability

- Level 2 - Server

#### Description

Audit tools include, but are not limited to, vendor-provided and open source audit tools needed to successfully view and manipulate audit information, system activity and records. Audit tools include custom queries and report generators.

#### Rationale

Protecting audit information includes identifying and protecting the tools used to view and manipulate log data. Protecting audit tools is necessary to prevent unauthorized operation on audit information.

#### Impact

Removing group and other write access to the audit tools prevents unauthorized modification; normal use of the tools is unaffected.

#### Audit

Run the following command to verify all audit tools are mode `0755` or more restrictive:

```
# stat -Lc '%n %a' /sbin/auditctl /sbin/aureport /sbin/ausearch /sbin/autrace /sbin/auditd /sbin/augenrules
```

Example output:

```
/sbin/auditctl 755
/sbin/aureport 755
/sbin/ausearch 755
/sbin/autrace 750
/sbin/auditd 755
/sbin/augenrules 755
```

Each audit tool should be mode `0755` or more restrictive (no write access for group or other).

#### Remediation

Run the following command to remove more permissive mode from the audit tools:

```
# chmod go-w /sbin/auditctl /sbin/aureport /sbin/ausearch /sbin/autrace /sbin/auditd /sbin/augenrules
```

#### Default Value

The `audit` package installs the audit tools with mode `0755`, except `/sbin/autrace`, which is `0750`.

#### References

1. NIST SP 800-53:rev5:AU-9 a

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-6-2-4-9"></a>

### 6.2.4.9 Ensure audit tools owner is configured (Automated)

*PDF pages 990-991*

> **Derived for automation** (not CIS text): /sbin/auditctl owner=root; /sbin/aureport owner=root; /sbin/ausearch owner=root

#### Profile Applicability

- Level 2 - Server

#### Description

Audit tools include, but are not limited to, vendor-provided and open source audit tools needed to successfully view and manipulate audit information, system activity and records. Audit tools include custom queries and report generators.

#### Rationale

Protecting audit information includes identifying and protecting the tools used to view and manipulate log data. Protecting audit tools is necessary to prevent unauthorized operation on audit information.

#### Impact

Setting audit tool ownership to `root` prevents non-root accounts from modifying them; normal use is unaffected.

#### Audit

Run the following command to verify all audit tools are owned by the `root` user:

```
# stat -Lc "%n %U" /sbin/auditctl /sbin/aureport /sbin/ausearch /sbin/autrace /sbin/auditd /sbin/augenrules | awk '$2 != "root" {print}'
```

Nothing should be returned.

#### Remediation

Run the following command to change the owner of the audit tools to the `root` user:

```
# chown root /sbin/auditctl /sbin/aureport /sbin/ausearch /sbin/autrace /sbin/auditd /sbin/augenrules
```

#### Default Value

The audit tools are owned by `root`.

#### References

1. NIST SP 800-53:rev5:AU-9 a

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-2-4-10"></a>

### 6.2.4.10 Ensure audit tools group owner is configured (Automated)

*PDF pages 992-993*

> **Derived for automation** (not CIS text): /sbin/auditctl group=root; /sbin/aureport group=root; /sbin/ausearch group=root

#### Profile Applicability

- Level 2 - Server

#### Description

Audit tools include, but are not limited to, vendor-provided and open source audit tools needed to successfully view and manipulate audit information, system activity and records. Audit tools include custom queries and report generators.

#### Rationale

Protecting audit information includes identifying and protecting the tools used to view and manipulate log data. Protecting audit tools is necessary to prevent unauthorized operation on audit information.

#### Impact

Setting audit tool group ownership to `root` prevents unauthorized group modification; normal use is unaffected.

#### Audit

Run the following command to verify all audit tools are group-owned by the `root` group:

```
# stat -Lc "%n %G" /sbin/auditctl /sbin/aureport /sbin/ausearch /sbin/autrace /sbin/auditd /sbin/augenrules | awk '$2 != "root" {print}'
```

Nothing should be returned.

#### Remediation

Run the following command to change group ownership to the group `root`:

```
# chgrp root /sbin/auditctl /sbin/aureport /sbin/ausearch /sbin/autrace /sbin/auditd /sbin/augenrules
```

#### Default Value

The audit tools are group-owned by `root`.

#### References

1. NIST SP 800-53:rev5:AU-9 a

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

## 6.3 Configure Integrity Checking

The Recommendations in this subsection configure file integrity monitoring with AIDE (Advanced Intrusion Detection Environment): installing AIDE, scheduling regular integrity checks, and using AIDE to protect the integrity of the audit tools. AIDE cannot prevent intrusions, but it detects unauthorized changes to files by comparing the current filesystem state against a baseline database. When setting up AIDE, decide internally what the site policy will be concerning integrity checking; review the AIDE documentation before proceeding. On Amazon Linux 2023 the `aide` package is not installed by default; it is available from the Amazon Linux repository.

**Note:** If another local site approved solution is used, and configured to provide the capabilities covered by AIDE in this section, this section may be skipped.

<a id="rec-6-3-1"></a>

### 6.3.1 Ensure AIDE is installed (Automated)

*PDF pages 995-996*

> **Derived for automation** (not CIS text): packages query: aide; packages install: aide

#### Profile Applicability

- Level 1 - Server

#### Description

Advanced Intrusion Detection Environment (AIDE) is an intrusion detection tool that uses predefined rules to check the integrity of files and directories in the Linux operating system. AIDE has its own database to check the integrity of files and directories.

`aide` takes a snapshot of files and directories including modification times, permissions, and file hashes which can then be used to compare against the current state of the filesystem to detect modifications to the system.

#### Rationale

By monitoring the filesystem state compromised files can be detected to prevent or limit the exposure of accidental or malicious misconfigurations or modified binaries.

#### Impact

Installing AIDE and initializing its database consumes CPU, I/O, and disk space; the initial `aide --init` may take time on large filesystems.

#### Audit

Run the following command to verify the `aide` package is installed:

```
# rpm -q aide
```

Example output:

```
aide-<version>
```

#### Remediation

1. Run the following command to install `aide`:

```
# dnf install aide
```

2. Configure `aide` as appropriate for your environment. Consult the `aide` documentation for options.

3. Run the following command to initialize `aide`:

```
# aide --init
```

4. Run the following command to create a baseline copy of the AIDE database:

```
# mv /var/lib/aide/aide.db.new.gz /var/lib/aide/aide.db.gz
```

#### Default Value

`aide` is not installed by default; it is available from the Amazon Linux 2023 repository.

#### References

1. NIST SP 800-53:rev5:SI-7 a

2. NIST CSF 2.0: DE.CM-09

3. AIDE: https://aide.github.io/

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 13.2 Deploy a Host-Based Intrusion Detection Solution<br>Deploy a host-based intrusion detection solution on enterprise assets, where appropriate and/or supported. |  | ● | ● |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

`prelink` is not available on Amazon Linux 2023, so binaries are not prelinked and no prelink step is needed before initializing AIDE.

<a id="rec-6-3-2"></a>

### 6.3.2 Ensure filesystem integrity is regularly checked (Automated)

*PDF pages 997-1000*

> **Derived for automation** (not CIS text): systemctl enable --now: aidecheck.timer; /etc/systemd/system/aidecheck.service owner=root group=root; /etc/systemd/system/aidecheck.timer owner=root group=root; /etc/systemd/system/aidecheck.service mode=0644

#### Profile Applicability

- Level 1 - Server

#### Description

Periodic checking of filesystem integrity detects unauthorized changes to files. AIDE (Advanced Intrusion Detection Environment) compares the current state of the filesystem against a previously initialized baseline database; this recommendation ensures that comparison runs automatically on a regular schedule rather than only on demand.

#### Rationale

Periodic file checking allows the system administrator to determine on a regular basis if critical files have been changed in an unauthorized fashion. Running the integrity check on a defined schedule, rather than manually or ad hoc, ensures changes are detected consistently and reduces the window in which unauthorized modifications can go unnoticed.

#### Impact

Scheduled integrity checks consume CPU and I/O when they run; choose a schedule and time that balance timely detection against system load.

#### Audit

A periodic AIDE integrity check should be scheduled through cron or an enabled or active systemd timer. At least one of the following should return a matching entry.

1. Run the following command to list cron-scheduled AIDE checks:

```
# grep -rEi 'aide[[:space:]]+(--check|--update)' /var/spool/cron/ /etc/crontab /etc/cron.d /etc/cron.hourly /etc/cron.daily /etc/cron.weekly /etc/cron.monthly 2>/dev/null
```

Example output:

```
/etc/cron.d/aidecheck:0 5 * * * root /usr/sbin/aide --check
```

2. Run the following command to list enabled or active systemd timers that run AIDE:

```
#!/usr/bin/env bash

{
   for t in $(systemctl list-unit-files --type=timer --no-legend | awk '{print $1}'); do
      en="$(systemctl is-enabled "$t" 2>/dev/null)"; ac="$(systemctl is-active "$t" 2>/dev/null)"
      [ "$en" = "enabled" ] || [ "$ac" = "active" ] || continue
      s="$(systemctl show -p Unit --value "$t")"; [ -z "$s" ] && s="${t%.timer}.service"
      systemctl cat "$s" 2>/dev/null | grep -Eq 'ExecStart=.*aide[[:space:]]+(--check|--update)' && echo "$t -> $s"
   done
}
```

Example output:

```
aidecheck.timer -> aidecheck.service
```

At least one of the two commands above should return a matching entry, confirming that a periodic AIDE integrity check is scheduled (via cron or a systemd timer).

#### Remediation

Configure a systemd timer to run a periodic AIDE integrity check.

1. Create the file `/etc/systemd/system/aidecheck.service` with the following content:

```
[Unit]
Description=Aide Check

[Service]
Type=oneshot
ExecStart=/usr/sbin/aide --check
```

2. Create the file `/etc/systemd/system/aidecheck.timer` with the following content:

```
[Unit]
Description=Aide check every day at 5AM

[Timer]
OnCalendar=*-*-* 05:00:00
Persistent=true
Unit=aidecheck.service

[Install]
WantedBy=timers.target
```

3. Run the following commands to set access on the unit files, reload systemd, and enable the timer:

```
# chown root:root /etc/systemd/system/aidecheck.service /etc/systemd/system/aidecheck.timer
# chmod 0644 /etc/systemd/system/aidecheck.service /etc/systemd/system/aidecheck.timer
# systemctl daemon-reload
# systemctl enable --now aidecheck.timer
```

#### Default Value

No AIDE integrity check is scheduled. The `aide` package installs no timer or cron job, and `cronie` is not installed by default.

#### References

1. NIST SP 800-53:rev5:SI-7 (1)

2. NIST CSF 2.0: DE.CM-09

3. https://github.com/konstruktoid/hardening/blob/master/config/aidecheck.service

4. https://github.com/konstruktoid/hardening/blob/master/config/aidecheck.timer

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 13.2 Deploy a Host-Based Intrusion Detection Solution<br>Deploy a host-based intrusion detection solution on enterprise assets, where appropriate and/or supported. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |

#### Additional Information

The checking in this recommendation occurs every day at 5am. Alter the frequency and time of the checks in compliance with site policy.

<a id="rec-6-3-3"></a>

### 6.3.3 Ensure cryptographic mechanisms are used to protect the integrity of audit tools (Automated)

*PDF pages 1001-1004*

#### Profile Applicability

- Level 1 - Server

#### Description

Audit tools include the vendor-provided and open-source utilities used to view and manipulate audit records and settings (for example `auditctl`, `auditd`, `ausearch`, `aureport`, `autrace`, and `augenrules`, along with custom queries and report generators). This recommendation uses AIDE (Advanced Intrusion Detection Environment) to protect the integrity of those tools by recording cryptographic hashes and file attributes, so that modification or replacement of a tool can be detected.

#### Rationale

Protecting the integrity of the tools used for auditing purposes is a critical step toward ensuring the integrity of audit information. Audit information includes all information (e.g., audit records, audit settings, and audit reports) needed to successfully audit information system activity.

Attackers may replace the audit tools or inject code into the existing tools with the purpose of providing the capability to hide or erase system activity from the audit logs.

Audit tools should be cryptographically signed in order to provide the capability to identify when the audit tools have been modified, manipulated, or replaced. An example is a checksum hash of the file or files.

#### Impact

After a legitimate update to an audit tool (for example, a package update), AIDE will report the change until its database is refreshed (`aide --update`, or re-initialize the database); refresh the AIDE database after patching so the new binaries are accepted as the baseline.

#### Audit

Run the following command to verify that AIDE is configured to monitor the integrity of the audit tools:

```
# grep -E '/(auditctl|auditd|ausearch|aureport|autrace|augenrules)\b' /etc/aide.conf
```

Each of the six audit tools (`auditctl`, `auditd`, `ausearch`, `aureport`, `autrace` and `augenrules`, at their absolute path, `/usr/sbin` on Amazon Linux 2023) should have its own selection line naming at least the attributes `p+i+n+u+g+s+b+acl+xattrs+sha512`.

Example output:

```
/usr/sbin/auditctl p+i+n+u+g+s+b+acl+xattrs+sha512
/usr/sbin/auditd p+i+n+u+g+s+b+acl+xattrs+sha512
/usr/sbin/ausearch p+i+n+u+g+s+b+acl+xattrs+sha512
/usr/sbin/aureport p+i+n+u+g+s+b+acl+xattrs+sha512
/usr/sbin/autrace p+i+n+u+g+s+b+acl+xattrs+sha512
/usr/sbin/augenrules p+i+n+u+g+s+b+acl+xattrs+sha512
```

**Note:** If `/etc/aide.conf` uses an `@@x_include` statement, also check the included configuration files.

#### Remediation

1. Run the following command to determine the absolute path to the non-symlinked version of the audit tools:

```
# readlink -f /sbin
```

The output will be either `/usr/sbin` or `/sbin`. On Amazon Linux 2023 `/sbin` is a symlink to `/usr/sbin`, so the command returns `/usr/sbin`. Use the path returned.

2. Edit `/etc/aide.conf` and add or update the following selection lines, replacing `<PATH>` with the path returned by the command above:

```
# Audit Tools
<PATH>/auditctl p+i+n+u+g+s+b+acl+xattrs+sha512
<PATH>/auditd p+i+n+u+g+s+b+acl+xattrs+sha512
<PATH>/ausearch p+i+n+u+g+s+b+acl+xattrs+sha512
<PATH>/aureport p+i+n+u+g+s+b+acl+xattrs+sha512
<PATH>/autrace p+i+n+u+g+s+b+acl+xattrs+sha512
<PATH>/augenrules p+i+n+u+g+s+b+acl+xattrs+sha512
```

Example:

```
# printf '\n%s' "# Audit Tools" "$(readlink -f /sbin/auditctl) p+i+n+u+g+s+b+acl+xattrs+sha512" "$(readlink -f /sbin/auditd) p+i+n+u+g+s+b+acl+xattrs+sha512" "$(readlink -f /sbin/ausearch) p+i+n+u+g+s+b+acl+xattrs+sha512" "$(readlink -f /sbin/aureport) p+i+n+u+g+s+b+acl+xattrs+sha512" "$(readlink -f /sbin/autrace) p+i+n+u+g+s+b+acl+xattrs+sha512" "$(readlink -f /sbin/augenrules) p+i+n+u+g+s+b+acl+xattrs+sha512" >> /etc/aide.conf
```

**Note:** `/etc/aide.conf` may include other configuration files with an `@@x_include` statement, for example `@@x_include /etc/aide.conf.d` `^[a-zA-Z0-9_-]+$`, and the selection lines may be placed in an included file:

- `@@x_include FILE` and `@@x_include DIRECTORY` `REGEX` include configuration files in the same way as `@@include`, except that an executable configuration file is run and its output is used as configuration.

- If an executable configuration file exits with a status greater than zero, or writes to stderr, AIDE stops with an error.

- For security reasons, the directory and each executable configuration file must be owned by the current user and must not be group or world writable.

#### Default Value

The packaged `/etc/aide.conf` has no selection lines for the audit tools; they are covered only by the general `/usr NORMAL` rule, which does not include `b` (block count).

#### References

1. NIST SP 800-53:rev5:AU-9 (3)

2. NIST CSF 2.0: DE.CM-09

3. AIDE.CONF(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 13.2 Deploy a Host-Based Intrusion Detection Solution<br>Deploy a host-based intrusion detection solution on enterprise assets, where appropriate and/or supported. |  | ● | ● |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-6-3-4"></a>

### 6.3.4 Ensure report_url is configured (Automated)

*PDF pages 1005-1007*

#### Profile Applicability

- Level 1 - Server

#### Description

The `report_url` directive in `aide.conf` names the destinations to which AIDE writes each integrity check's report. It accepts multiple destinations and supports a `syslog:<facility>` target, where `<facility>` is a syslog facility such as one of `LOG_LOCAL0` through `LOG_LOCAL7`, that sends the report to the system log rather than, or in addition to, a local file. AIDE has no built-in mail transport; syslog is its native mechanism for directing the report to the system logging service.

#### Rationale

A scheduled integrity check is only useful if its findings reach a monitored location. When the report is written only to a local file, or to standard output that the scheduling job discards, an unauthorized addition, modification, or deletion of a critical system file or audit tool can be recorded where no one is watching, and on the same host an attacker may be able to alter or delete it. Writing the report to the system log routes integrity findings into the centrally collected, retained, and access-controlled log stream, so discrepancies are preserved off the checked file's local context and are available for review and alerting.

#### Impact

Integrity-check reports written to the system log add to log volume, and a ruleset that has not been tuned to exclude files expected to change frequently can generate sizable or noisy log entries. The system logging service must be configured (see the logging recommendations) for the report to be collected and retained.

#### Audit

Run the following command to verify that AIDE writes its integrity-check report to the system log. Review the effective `aide.conf`, including any files pulled in by `@@include` or `@@x_include` directives:

```
# grep -P '^\h*report_url' /etc/aide.conf
```

A `report_url` directive sending the report to syslog should be returned.

Example output:

```
report_url=file:@@{LOGDIR}/aide.log
report_url=stdout
report_url=syslog:LOG_LOCAL0
```

Additional `report_url` destinations (such as `report_url=file:@@{LOGDIR}/aide.log`) may also be present; at least one `syslog:` destination should be configured. If nothing is returned, or `report_url` resolves only to a non-logging destination, AIDE is not sending its report to the system log.

#### Remediation

Edit `/etc/aide.conf` and add a `report_url` directive that writes the check report to the system log, using a syslog facility that the system logging service is configured to collect (the local-use facilities `LOG_LOCAL0` through `LOG_LOCAL7` are commonly used for this):

```
report_url=syslog:<facility>
```

Example:

```
report_url=syslog:LOG_LOCAL0
```

AIDE supports multiple `report_url` destinations, so an existing destination (such as `report_url=file:@@{LOGDIR}/aide.log`) may be kept alongside the syslog entry. Ensure the system logging service is configured to collect and retain the selected facility (see the logging recommendations) so the report is captured in the central log stream.

**Note:** The comment in the packaged `/etc/aide.conf` that marks `report_url=syslog:` as not implemented is out of date: AIDE 0.18.6 on Amazon Linux 2023 supports it. On Amazon Linux 2023 `/dev/log` is provided by `systemd-journald`.

#### Default Value

The packaged `/etc/aide.conf` sets `report_url=file:@@{LOGDIR}/aide.log` and `report_url=stdout`; no `syslog:` destination is configured.

#### References

1. NIST SP 800-53:rev5:SI-7 (8)

2. NIST CSF 2.0: PR.PS-04

3. aide.conf(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
