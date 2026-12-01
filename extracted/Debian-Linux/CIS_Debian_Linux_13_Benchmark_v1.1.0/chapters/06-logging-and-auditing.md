# CIS Debian Linux 13 Benchmark v1.1.0

[Back to index](../README.md)

## 6 Logging and Auditing

The items in this section describe how to configure logging, log monitoring, and auditing, using tools included in most distributions.

It is recommended that `rsyslog` be used for logging (with `logwatch` providing summarization) and `auditd` be used for auditing (with `aureport` providing summarization) to automatically monitor logs for intrusion attempts and other suspicious system behavior.

In addition to the local log files created by the steps in this section, it is also recommended that sites collect copies of their system logs on a secure, centralized log server via an encrypted connection. Not only does centralized logging help sites correlate events that may be occurring on multiple systems, but having a second copy of the system log information may be critical after a system compromise where the attacker has modified the local log files on the affected system(s). If a log correlation system is deployed, configure it to process the logs described in this section.

Because it is often necessary to correlate log information from many different systems (particularly after a security incident) it is recommended that the time be synchronized among systems and devices connected to the local network. The standard Internet protocol for time synchronization is the Network Time Protocol (NTP), which is supported by most network-ready devices. Reference <http://chrony.tuxfamily.org/> manual page for more information on configuring chrony.

It is important that all logs described in this section be monitored on a regular basis and correlated to determine trends. A seemingly innocuous entry in one log could be more significant when compared to an entry in another log.

**Note on log file permissions:** There really isn't a "one size fits all" solution to the permissions on log files. Many sites utilize group permissions so that administrators who are in a defined security group, such as "wheel" do not have to elevate privileges to root in order to read log files. Also, if a third party log aggregation tool is used, it may need to have group permissions to read the log files, which is preferable to having it run setuid to root. Therefore, there are two remediation and audit steps for log file permissions. One is for systems that do not have a secured group method implemented that only permits root to read the log files (`root:root 600`). The other is for sites that do have such a setup and are designated as `root:securegrp 640` where `securegrp` is the defined security group (in some cases `wheel`).

## 6.1 System Logging

Logging services should be configured to prevent information leaks and to aggregate logs on a remote server so that they can be reviewed in the event of a system compromise. A centralized log server provides a single point of entry for further analysis, monitoring and filtering.

**Security principals for logging**

- Ensure transport layer security is implemented between the client and the log server.

- Ensure that logs are rotated as per the environment requirements.

- Ensure all locally generated logs have the appropriate permissions.

- Ensure all security logs are sent to a remote log server.

- Ensure the required events are logged.

**What is covered**

This section will cover the minimum best practices for the usage of **either** `rsyslog` **or** `journald`. The recommendations are written such that each is wholly independent of each other and **only one is implemented**.

- If your organization makes use of an enterprise wide logging system completely outside of `rsyslog` or `journald`, then the following recommendations do not directly apply. However, the principals of the recommendations should be followed regardless of what solution is implemented. If the enterprise solution incorporates either of these tools, careful consideration should be given to the following recommendations to determine exactly what applies.

- Should your organization make use of both `rsyslog` and `journald`, take care how the recommendations may or may not apply to you.

**What is not covered**

- Enterprise logging systems not utilizing `rsyslog` or `journald`.

As logging is very situational and dependent on the local environment, not everything can be covered here.

- Transport layer security should be applied to all remote logging functionality. Both `rsyslog` and `journald` supports secure transport and should be configured as such.

- The log server. There are a multitude of reasons for a centralized log server (and keeping a short period of logging on the local system), but the log server is out of scope for these recommendations.

## 6.1.1 Configure journald

Included in the systemd suite is a journaling service called `systemd-``journald.service` for the collection and storage of logging data. It creates and maintains structured, indexed journals based on logging information that is received from a variety of sources such as:

- Classic RFC3164 BSD syslog via the /dev/log socket

- STDOUT/STDERR of programs via StandardOutput=journal + StandardError=journal in service files (both of which are default settings)

- Kernel log messages via the /dev/kmsg device node

- Audit records via the kernel’s audit subsystem

- Structured log messages via journald’s native protocol

Any changes made to the `systemd-journald` configuration will require a re-start of `systemd-journald`

## 6.1.1.1 Configure journald

`systemd-journald` is a system service that collects and stores logging data. It creates and maintains structured, indexed journals based on logging information that is received from a variety of sources:

- Kernel log messages, via kmsg

- Simple system log messages, via the libc syslog call

- Structured system log messages via the native Journal API

- Standard output and standard error of service units

- Audit records, originating from the kernel audit subsystem

The daemon will implicitly collect numerous metadata fields for each log messages in a secure and unfakeable way. See systemd.journal-fields man page for more information about the collected metadata.

The journal service stores log data either persistently below `/var/log/journal` or in a volatile way below `/run/log/journal/`. By default, log data is stored persistently if `/var/log/journal/` exists during boot, with an implicit fallback to volatile storage. Use `Storage=` in `journald.conf` to configure where log data is placed, independently of the existence of `/var/log/journal/`.

On systems where `/var/log/journal/` does not exist but where persistent logging is desired, and the default `journald.conf` is used, it is sufficient to create the directory and ensure it has the correct access modes and ownership.

<a id="rec-6-1-1-1-1"></a>

### 6.1.1.1.1 Ensure journald service is active (Automated)

*PDF pages 765-766*

> **Derived for automation** (not CIS text): systemctl is-active: systemd-journald.service; systemctl unmask: systemd-journald.service; systemctl enable --now: systemd-journald.service; STIG RHEL-09-211040

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Ensure that the `systemd-journald` service is enabled to allow capturing of logging events.

#### Rationale

If the `systemd-journald` service is not enabled to start on boot, the system will not capture logging events.

#### Impact

Restarting systemd-journald may briefly interrupt log collection.

#### Audit

Run the following command to verify `systemd-journald` is active:

```
# systemctl is-active systemd-journald.service

active
```

#### Remediation

Run the following commands to unmask, enable, and start `systemd-``journald.service`

```
# systemctl unmask systemd-journald.service
# systemctl --now enable systemd-journald.service
```

#### References

1. GRID: NIX-00000268

2. CCI-001665

3. NIST SP 800-53 :: SC-24

4. NIST SP 800-53A :: SC-24.1 (v)

5. STIG ID: RHEL-09-211040 | RULE ID: SV-257783r991562 | CAT II

6. STIG ID: ALMA-09-041490 | RULE ID: SV-269428r1050311 | CAT II

7. STIG ID: OL09-00-002400 | RULE ID: SV-271739r1091929 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-6-1-1-1-2"></a>

### 6.1.1.1.2 Ensure systemd-journal-remote service is not in use (Automated)

*PDF pages 767-768*

> **Derived for automation** (not CIS text): systemctl is-enabled: systemd-journal-remote.socket systemd-journal-remote.service; systemctl is-active: systemd-journal-remote.socket systemd-journal-remote.service; systemctl stop: systemd-journal-remote.socket systemd-journal-remote.service; systemctl mask: systemd-journal-remote.socket systemd-journal-remote.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Journald `systemd-journal-remote` supports the ability to receive messages from remote hosts, thus acting as a log server. Clients should not receive data from other hosts.

**Note:**

- The same package, `systemd-journal-remote`, is used for both sending logs to remote hosts and receiving incoming logs.

- With regards to receiving logs, there are two services; `systemd-journal-``remote.socket` and `systemd-journal-remote.service`.

#### Rationale

If a client is configured to also receive data, thus turning it into a server, the client system is acting outside it's operational boundary.

**Note:** This recommendation **only applies if** `journald` **is the chosen method for** **client side logging**. Do not apply this recommendation if `rsyslog` is used.

#### Impact

Disabling systemd-journal-remote may break log forwarding if the service was intentionally configured; verify with the operations team before disabling.

#### Audit

Run the following command to verify `systemd-journal-remote.socket` and `systemd-``journal-remote.service` are not enabled:

```
# systemctl is-enabled systemd-journal-remote.socket systemd-journal-remote.service | grep -P -- '^enabled'
```

Nothing should be returned

Run the following command to verify `systemd-journal-remote.socket` and `systemd-``journal-remote.service` are not active:

```
# systemctl is-active systemd-journal-remote.socket systemd-journal-remote.service | grep -P -- '^active'
```

Nothing should be returned

#### Remediation

Run the following commands to stop and mask `systemd-journal-remote.socket` and systemd-journal-remote.service:

```
# systemctl stop systemd-journal-remote.socket systemd-journal-remote.service
# systemctl mask systemd-journal-remote.socket systemd-journal-remote.service
```

#### References

1. GRID: NIX-00000283

2. NIST SP 800-53 Rev. 5: AU-2, AU-7 AU-12

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-6-1-1-1-3"></a>

### 6.1.1.1.3 Ensure journald is configured to send logs to rsyslog (Automated)

*PDF pages 769-771*

> **Derived for automation** (not CIS text): systemctl reload: systemd-journald.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Data from `systemd-journald` may be stored in volatile memory or persisted locally on the server. Utilities exist to accept remote export of `systemd-journald` logs, however, use of the `rsyslog` service provides a consistent means of log collection and export.

#### Rationale

**- IF -** `rsyslog` is the preferred method for capturing logs, all logs of the system should be sent to it for further processing.

**Note:** This recommendation **only applies if** `rsyslog` **is the chosen** **method for client side logging**. Do not apply this recommendation if `systemd-journald` is used.

#### Audit

**- IF -** `rsyslog` is the preferred method for capturing logs

Run the following command to verify journald is configured to forward logs to `rsyslog` (the value should be `yes`):

```
# systemd-analyze cat-config systemd/journald.conf | grep -Pi -- '^\h*ForwardToSyslog\h*=\h*yes\b'
```

`ForwardToSyslog=yes` should be returned.

Run the following command to verify `systemd-journald.service` and `rsyslog.service` are loaded and active:

```
# systemctl list-units --type service | grep -P -- '(journald|rsyslog)'
```

Output should be similar to:

```
rsyslog.service loaded active running System Logging Service systemd-journald.service loaded active running Journal Service
```

#### Remediation

**- IF -** `Journald` is the preferred method for capturing logs, this section and Recommendation should be skipped and the "Configure Journald" section followed.

**- IF -** `rsyslog` is the preferred method for capturing logs:

Set the following parameter in the `[Journal]` section in `/etc/systemd/journald.conf` or a file in `/etc/systemd/journald.conf.d/` ending in `.conf`:

```
ForwardToSyslog=yes
```

Example:

```
#!/usr/bin/env bash

{
 [ ! -d /etc/systemd/journald.conf.d/ ] && mkdir -p /etc/systemd/journald.conf.d/
 if grep -Psq -- '^\h*\[Journal\]' /etc/systemd/journald.conf.d/60-journald.conf; then
 printf '%s\n' "ForwardToSyslog=yes" >> /etc/systemd/journald.conf.d/60-journald.conf
 else
 printf '%s\n' "[Journal]" "ForwardToSyslog=yes" >> /etc/systemd/journald.conf.d/60-journald.conf
 fi
}
```

**Note:** Drop-in configuration files have higher precedence and override the main configuration file. Files in the *.conf.d/ configuration subdirectories are sorted by their filename in lexicographic order, regardless of in which of the subdirectories they reside. When multiple files specify the same option, for options which accept just a single value, the entry in the file sorted last takes precedence, and for options which accept a list of values, entries are collected as they occur in the sorted files.

Run to following command to update the parameters in the service:

Restart `systemd-journald.service`:

```
# systemctl reload-or-restart systemd-journald.service
```

#### References

1. GRID: NIX-00000265

2. NIST SP 800-53 Rev. 5: AC-3, AU-2, AU-4, AU-12, MP-2

3. SYSTEMD-JOURNALD.SERVICE(8)

4. JOURNALD.CONF(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v8 | 8.9 Centralize Audit Logs<br>Centralize, to the extent possible, audit log collection and retention across enterprise assets. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |
| v7 | 6.5 Central Log Management<br>Ensure that appropriate logs are being aggregated to a central log management system for analysis and review. |  | ● | ● |

#### Additional Information

As noted in the `systemd-journald` man pages, `systemd-journald` logs may be exported to `rsyslog` either through the process mentioned here, or through a facility like `systemd-journald.service`. There are trade-offs involved in each implementation, where `ForwardToSyslog` will immediately capture all events (and forward to an external log server, if properly configured), but may not capture all boot-up activities. Mechanisms such as `systemd-journald.service`, on the other hand, will record bootup events, but may delay sending the information to `rsyslog`, leading to the potential for log manipulation prior to export. Be aware of the limitations of all tools employed to secure a system.

<a id="rec-6-1-1-1-4"></a>

### 6.1.1.1.4 Ensure journald log file access is configured (Manual)

*PDF pages 772-774*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Journald will create logfiles that do not already exist on the system. This setting controls what permissions will be applied to these newly created files.

#### Rationale

It is important to ensure that log files have the correct permissions to ensure that sensitive data is archived and protected.

#### Impact

Restricting journal directory permissions may break tooling that reads log files as a non-root user; audit dependent tooling before applying.

#### Audit

First determine if there is an override file `/etc/tmpfiles.d/systemd.conf`. If so, this file overrides all default settings defined in `/usr/lib/tmpfiles.d/systemd.conf` and should be inspected.

If no override file exists, inspect the default `/usr/lib/tmpfiles.d/systemd.conf` against the site specific requirements.

Ensure that the mode of any journald log file referenced by these `tmpfiles.d` entries is `0640` or more restrictive (i.e. the forbidden bits `0137` — group-write, group-execute, and any “other” access — are clear). Because this rec is **Manual**, the script below is an assist that lists files for the operator to review; it does not render a pass/fail verdict.

Run the following script to list any journald log file (referenced by an `f` entry in the `tmpfiles.d` configuration) whose current mode grants any of the forbidden `0137` bits:

```
#!/usr/bin/env bash

{
 config_files=(/etc/tmpfiles.d/systemd.conf /usr/lib/tmpfiles.d/systemd.conf)
 a_review=()
 for file in "${config_files[@]}"; do
 [ -f "$file" ] || continue
 while read -r type path perm _; do
 if [[ "$type" == "f" && "$perm" =~ ^0?[0-7]{3,4}$ && -f "$path" ]]; then
 actual="$(stat -c '%a' "$path" 2>/dev/null)"
 if [ -n "$actual" ] && [ $(( 0$actual & 0137 )) -ne 0 ]; then
 a_review+=(" - File: \"$path\" | Mode: \"$actual\" | Defined in: \"$file\" (should be 0640 or more restrictive)")
 fi
 fi
 done < "$file"
 done
 if [ "${#a_review[@]}" -eq 0 ]; then
 printf '%s\n' "No tmpfiles.d-defined journald log files are more permissive than 0640."
 else
 printf '%s\n' "Files to review:" "${a_review[@]}"
 fi
}
```

Nothing should be returned.

Any file listed is more permissive than `0640` and should be reviewed against site policy. If site policy mandates a less restrictive mode, follow that policy.

#### Remediation

If the default configuration is not appropriate for the site specific requirements, copy `/usr/lib/tmpfiles.d/systemd.conf` to `/etc/tmpfiles.d/systemd.conf` and modify as required. Requirements is either `0640` or site policy if that is less restrictive.

#### References

1. GRID: NIX-00000266

2. NIST SP 800-53 Rev. 5: AC-3, AU-2, AU-12, MP-2, SI-5

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

See `man 5 tmpfiles.d` for detailed information on the permission sets for the relevant log files. Further information with examples can be found at https://www.freedesktop.org/software/systemd/man/tmpfiles.d.html

<a id="rec-6-1-1-1-5"></a>

### 6.1.1.1.5 Ensure journald log file rotation is configured (Manual)

*PDF pages 775-776*

> **Derived for automation** (not CIS text): systemctl reload: systemd-journald

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Journald includes the capability of rotating log files regularly to avoid filling up the system with logs or making the logs unmanageably large. The file `/etc/systemd/journald.conf` is the configuration file used to specify how logs generated by Journald should be rotated.

#### Rationale

By keeping the log files smaller and more manageable, a system administrator can easily archive these files to another system and spend less time looking through inordinately large log files.

#### Impact

Log rotation limits may cause older entries to be dropped sooner; review the configured thresholds against local retention requirements before applying.

#### Audit

Review `/etc/systemd/journald.conf` and files in the `/etc/systemd/journald.conf.d/` directory ending in `.conf`. Verify logs are rotated according to site policy.

Run the following command and ensure logs are rotated according to site policy:

```
# grep -Prsi -- '\b(SystemMaxUse|SystemKeepFree|RuntimeMaxUse|RuntimeKeepFree|MaxFileSec)=' /etc/systemd/journald.conf /etc/systemd/journald.conf.d/
SystemMaxUse=
SystemKeepFree=
RuntimeMaxUse=
RuntimeKeepFree=
MaxFileSec=
```

#### Remediation

Edit `/etc/systemd/journald.conf` or a file ending in `.conf` the `/etc/systemd/journald.conf.d/` directory. Set the following parameters in the `[Journal]` section to ensure logs are rotated according to site policy. The settings should be carefully understood as there are specific edge cases and prioritization of parameters.

Example Configuration

```
[Journal]
SystemMaxUse=1G
SystemKeepFree=500M
RuntimeMaxUse=200M
RuntimeKeepFree=50M
MaxFileSec=1month
```

**Note:** If these settings appear in a canonically later file, or later in the same file, the setting will be overwritten

Run the following command to apply the configuration change:

```
# systemctl reload-or-restart systemd-journald
```

#### References

1. GRID: NIX-00000267

2. NIST SP 800-53 Rev. 5: AU-2, AU-7, AU-12

3. https://man7.org/linux/man-pages/man5/journald.conf.5.html

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

See `man 5 journald.conf` for detailed information regarding the parameters in use.

<a id="rec-6-1-1-1-6"></a>

### 6.1.1.1.6 Ensure journald Storage is configured (Automated)

*PDF pages 777-779*

> **Derived for automation** (not CIS text): systemctl reload: systemd-journald

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Data from journald may be stored in volatile memory or persisted locally on the server. Logs in memory will be lost upon a system reboot. By persisting logs to local disk on the server they are protected from loss due to a reboot.

#### Rationale

Writing log data to disk will provide the ability to forensically reconstruct events which may have impacted the operations or security of a system even after a system crash or reboot.

#### Audit

Run the following script to verify `Storage` is set to `persistent`:

```
#!/usr/bin/env bash

{
   l_analyze_cmd="$(readlink -e /bin/systemd-analyze || \
   readlink -e /usr/bin/systemd-analyze)"
   l_conf_file="systemd/journald.conf" l_block="Journal"
   l_option="Storage" l_option_value="persistent" a_output=()
   while IFS= read -r l_file; do
      l_file="${l_file//# /}"
      l_opt="$(awk '/\['"$l_block"'\]/{a=1;next}/\[/{a=0}a' "$l_file" \
      2>/dev/null | grep -Poi '^\h*'"$l_option"'\h*=\h*\H+\b' | tail -n 1)"
         l_option_value="$(cut -d= -f2 <<< "$l_opt" | xargs)"
      [ -n "$l_option_value" ] && \
      a_output+=(" - \"$l_option\" is set to: \"$l_option_value\"" \
      "    in: \"$l_file\"")
   done < <("$l_analyze_cmd" cat-config "$l_conf_file" | tac | \
   grep -Pio '^\h*#\h*\/[^#\n\r\h]+\.conf\b')
   if [ "${#a_output[@]}" -le "0" ]; then
      l_file="$(readlink -e /etc/"$l_conf_file" || \
      readlink -e /usr/lib/"$l_conf_file")"
      l_opt="$(awk '/\['"$l_block"'\]/{a=1;next}/\[/{a=0}a' "$l_file" \
      2>/dev/null | grep -Poim 1 '^(\h*#)?\h*'"$l_option"'\h*=\h*\H+\b')"
      l_option_value="$(cut -d= -f2 <<< "${l_opt//# /}" | xargs)"
      [ -n "$l_option_value" ] && \
      a_output+=(" - The default value: \"${l_opt//#/}\"" \
      "    is being used in the configuration")
   fi
   [ "${#a_output[@]}" -gt "0" ] && printf '%s\n' "" "${a_output[@]}" ""
}
```

#### Remediation

Set the following parameter in the `[Journal]` section in `/etc/systemd/journald.conf` or a file in `/etc/systemd/journald.conf.d/` ending in `.conf`:

```
Storage=persistent
```

Example:

```
#!/usr/bin/env bash

{
   [ ! -d /etc/systemd/journald.conf.d/ ] && mkdir -p /etc/systemd/journald.conf.d/
   if grep -Psq -- '^\h*\[Journal\]' /etc/systemd/journald.conf.d/60-journald.conf; then
      printf '%s\n' "Storage=persistent" >> /etc/systemd/journald.conf.d/60-journald.conf
   else
      printf '%s\n' "" "[Journal]" "Storage=persistent" >> /etc/systemd/journald.conf.d/60-journald.conf
   fi
}
```

**Note:** Drop-in configuration files have higher precedence and override the main configuration file. Files in the `*.conf.d/` configuration subdirectories are sorted by their filename in lexicographic order, regardless of in which of the subdirectories they reside. When multiple files specify the same option, for options which accept just a single value, the entry in the file sorted last takes precedence, and for options which accept a list of values, entries are collected as they occur in the sorted files.

Run to following command to update the parameters in the service:

```
# systemctl reload-or-restart systemd-journald
```

#### References

1. GRID: NIX-00000270

2. NIST SP 800-53 Rev. 5: AU-3, AU-12

3. journald.conf(5) - Linux manual page: https://man7.org/linux/man-pages/man5/journald.conf.5.html

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-6-1-1-1-7"></a>

### 6.1.1.1.7 Ensure journald Compress is configured (Automated)

*PDF pages 780-783*

> **Derived for automation** (not CIS text): systemctl reload: systemd-journald

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The journald system includes the capability of compressing overly large files to avoid filling up the system with logs or making the logs unmanageably large.

#### Rationale

Uncompressed large files may unexpectedly fill a filesystem leading to resource unavailability. Compressing logs prior to write can prevent sudden, unexpected filesystem impacts.

#### Audit

Run the following script to verify `Compress` is set to `yes`:

```
#!/usr/bin/env bash

{
   l_analyze_cmd="$(readlink -e /bin/systemd-analyze || \
   readlink -e /usr/bin/systemd-analyze)"
   l_conf_file="systemd/journald.conf" l_block="Journal"
   l_option="Compress" l_option_value="yes" a_output=()
   while IFS= read -r l_file; do
      l_file="${l_file//# /}"
      l_opt="$(awk '/\['"$l_block"'\]/{a=1;next}/\[/{a=0}a' "$l_file" \
      2>/dev/null | grep -Poi '^\h*'"$l_option"'\h*=\h*\H+\b' | tail -n 1)"
         l_option_value="$(cut -d= -f2 <<< "$l_opt" | xargs)"
      [ -n "$l_option_value" ] && \
      a_output+=(" - \"$l_option\" is set to: \"$l_option_value\"" \
      "    in: \"$l_file\"")
   done < <("$l_analyze_cmd" cat-config "$l_conf_file" | tac | \
   grep -Pio '^\h*#\h*\/[^#\n\r\h]+\.conf\b')
   if [ "${#a_output[@]}" -le "0" ]; then
      l_file="$(readlink -e /etc/"$l_conf_file" || \
      readlink -e /usr/lib/"$l_conf_file")"
      l_opt="$(awk '/\['"$l_block"'\]/{a=1;next}/\[/{a=0}a' "$l_file" \
      2>/dev/null | grep -Poim 1 '^(\h*#)?\h*'"$l_option"'\h*=\h*\H+\b')"
      l_option_value="$(cut -d= -f2 <<< "${l_opt//# /}" | xargs)"
      [ -n "$l_option_value" ] && \
      a_output+=(" - The default value: \"${l_opt//#/}\"" \
      "    is being used in the configuration")
   fi
   [ "${#a_output[@]}" -gt "0" ] && printf '%s\n' "" "${a_output[@]}" ""
}
```

#### Remediation

Set the following parameter in the `[Journal]` section in `/etc/systemd/journald.conf` or a file in `/etc/systemd/journald.conf.d/` ending in `.conf`:

```
Compress=yes
```

Example:

```
#!/usr/bin/env bash

{
   [ ! -d /etc/systemd/journald.conf.d/ ] && mkdir -p /etc/systemd/journald.conf.d/
   if grep -Psq -- '^\h*\[Journal\]' /etc/systemd/journald.conf.d/60-journald.conf; then
      printf '%s\n' "" "Compress=yes" >> /etc/systemd/journald.conf.d/60-journald.conf
   else
      printf '%s\n' "" "[Journal]" "Compress=yes" >> /etc/systemd/journald.conf.d/60-journald.conf
   fi
}
```

**Note:** Drop-in configuration files have higher precedence and override the main configuration file. Files in the `*.conf.d/` configuration subdirectories are sorted by their filename in lexicographic order, regardless of in which of the subdirectories they reside. When multiple files specify the same option, for options which accept just a single value, the entry in the file sorted last takes precedence, and for options which accept a list of values, entries are collected as they occur in the sorted files.

Run to following command to update the parameters in the service:

```
# systemctl reload-or-restart systemd-journald
```

#### References

1. GRID: NIX-00000263

2. NIST SP 800-53 Rev. 5: AU-4

3. journald.conf(5) - Linux manual page: https://man7.org/linux/man-pages/man5/journald.conf.5.html

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

## 6.1.2 Configure rsyslog

The `rsyslog` software package may be used instead of the default `journald` logging mechanism.

Rsyslog has evolved over several decades. For this reason it supports three different configuration formats (“languages”):

- `basic` - previously known as the `sysklogd` format, this is the format best used to express basic things, such as where the statement fits on a single line. `o` It stems back to the original syslog.conf format, in use now for several decades. `o` The most common use case is matching on facility/severity and writing matching messages to a log file.

- `advanced` - previously known as the `RainerScript` format, this format was first available in rsyslog v6 and is the current, best and most precise format for non-trivial use cases where more than one line is needed. `o` Prior to v7, there was a performance impact when using this format that encouraged use of the basic format for best results. Current versions of rsyslog do not suffer from this (historical) performance impact. `o` This new style format is specifically targeted towards more advanced use cases like forwarding to remote hosts that might be partially offline.

- `obsolete legacy` - previously known simply as the `legacy` format, this format is exactly what its name implies: it is obsolete and should not be used when writing new configurations. It was created in the early days (up to rsyslog version 5) where we expected that rsyslog would extend sysklogd just mildly. Consequently, it was primarily aimed at small additions to the original sysklogd format. `o` Practice has shown that it was notoriously hard to use for more advanced use cases, and thus we replaced it with the advanced format. `o` In essence, everything that needs to be written on a single line that starts with a dollar sign is legacy format. Users of this format are encouraged to migrate to the basic or advanced formats.

**Note:** This section only applies if `rsyslog` is the chosen method for client side logging. Do not apply this section if `journald` is used.

<a id="rec-6-1-2-1"></a>

### 6.1.2.1 Ensure rsyslog is installed (Automated)

*PDF pages 785-786*

> **Derived for automation** (not CIS text): packages query: rsyslog; packages install: rsyslog

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `rsyslog` software is recommended in environments where `journald` does not meet operation requirements.

#### Rationale

The security enhancements of `rsyslog` such as connection-oriented (i.e. TCP) transmission of logs, the option to log to database formats, and the encryption of log data en route to a central logging server) justify installing and configuring the package.

#### Audit

**- IF -** `rsyslog` is being used for logging on the system:

Run the following command to verify `rsyslog` is installed:

```
# dpkg-query -s rsyslog &>/dev/null && echo "rsyslog is installed"
```

Verify the output matches:

```
rsyslog is installed
```

#### Remediation

Run the following command to install `rsyslog`:

```
# apt install rsyslog
```

#### Default Value

Installed

#### References

1. GRID: NIX-00000276

2. NIST SP 800-53 Rev. 5: AU-2, AU-3, AU-12

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-6-1-2-2"></a>

### 6.1.2.2 Ensure rsyslog service is enabled and active (Automated)

*PDF pages 787-788*

> **Derived for automation** (not CIS text): systemctl is-enabled: rsyslog.service; systemctl is-active: rsyslog.service; systemctl unmask: rsyslog.service; systemctl enable: rsyslog.service; systemctl start: rsyslog.service; STIG RHEL-08-010561

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Once the `rsyslog` package is installed, ensure that the service is enabled.

#### Rationale

If the `rsyslog` service is not enabled to start on boot, the system will not capture logging events.

#### Audit

**- IF -** `rsyslog` is being used for logging on the system:

Run the following command to verify `rsyslog.service` is enabled:

```
# systemctl is-enabled rsyslog.service

enabled
```

Run the following command to verify `rsyslog.service` is active:

```
# systemctl is-active rsyslog.service

active
```

#### Remediation

**- IF -** `rsyslog` is being used for logging on the system:

Run the following commands to unmask, enable, and start `rsyslog.service`:

```
# systemctl unmask rsyslog.service
# systemctl enable rsyslog.service
# systemctl start rsyslog.service
```

#### References

1. GRID: NIX-00000280

2. CCI-000366

3. NIST SP 800-53 :: CM-6 b

4. NIST SP 800-53A :: CM-6.1 (iv)

5. STIG ID: RHEL-08-010561 | RULE ID: SV-230298r1017108 | CAT II

6. STIG ID: OL08-00-010561 | RULE ID: SV-248615r991589 | CAT II

7. STIG ID: ALMA-09-053150 | RULE ID: SV-269518r1050401 | CAT II

8. STIG ID: UBTU-22-652010 | RULE ID: SV-260588r991562 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-6-1-2-3"></a>

### 6.1.2.3 Ensure rsyslog log file creation mode is configured (Automated)

*PDF pages 789-790*

> **Derived for automation** (not CIS text): systemctl restart: rsyslog

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`rsyslog` will create logfiles that do not already exist on the system.

The `global()` configuration object `umask`, available in rsyslog 8.26.0+, sets the rsyslogd process’ umask. If not specified, the system-provided default is used. The value given must always be a 4-digit octal number, with the initial digit being zero.

The legacy `$umask` parameter sets the `rsyslogd` process' umask. If not specified, the system-provided default is used. The value given must always be a 4-digit octal number, with the initial digit being zero.

The legacy `$FileCreateMode` parameter allows the setting of the mode with which `rsyslogd` creates new files. If not specified, the value `0644` is used. The value given must always be a 4-digit octal number, with the initial digit being zero. Please note that the actual permission depend on `rsyslogd` process `umask`. If in doubt, use `$umask` `0000` right at the beginning of the configuration file to remove any restrictions.

The legacy `$FileCreateMode` may be specified multiple times. If so, it specifies the creation mode for all selector lines that follow until the next `$FileCreateMode` parameter. Order of lines is vitally important.

#### Rationale

It is important to ensure that log files have the correct permissions to ensure that sensitive data is archived and protected.

#### Audit

Run the following command to find any configured `$FileCreateMode` directive:

```
# grep -Psi -- '^\h*\$FileCreateMode\h+0[0-7]{3}\b' /etc/rsyslog.conf /etc/rsyslog.d/*.conf 2>/dev/null
```

Example output:

```
/etc/rsyslog.conf:$FileCreateMode 0640
```

Verify the returned value is `0640` or more restrictive (e.g., `0600`, `0440`, `0400`). If no output is returned, the default mode `0644` applies, which is non-compliant — add a `$FileCreateMode` directive set to `0640` or more restrictive.

#### Remediation

Edit either `/etc/rsyslog.conf` or a dedicated `.conf` file in `/etc/rsyslog.d/` and set `$FileCreateMode` to `0640` or more restrictive:

```
$FileCreateMode 0640
```

Restart the service:

```
# systemctl restart rsyslog
```

#### References

1. GRID: NIX-00000278

2. RSYSLOG.CONF(5)

3. NIST SP 800-53 Rev. 5: AC-3, AC-6, MP-2

4. https://www.rsyslog.com/doc/

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-6-1-2-4"></a>

### 6.1.2.4 Ensure rsyslog logging is configured (Manual)

*PDF pages 791-792*

> **Derived for automation** (not CIS text): systemctl restart: rsyslog

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/rsyslog.conf` and `/etc/rsyslog.d/*.conf` files specifies rules for logging and which files are to be used to log certain classes of messages.

#### Rationale

A great deal of important security-related information is sent via `rsyslog` (e.g., successful and failed su attempts, failed login attempts, root login attempts, etc.).

#### Audit

Review the contents of `/etc/rsyslog.conf` and `/etc/rsyslog.d/*.conf` files to ensure appropriate logging is set. In addition, run the following command and verify that the log files are logging information as expected:

```
# ls -l /var/log/
```

#### Remediation

Edit the following lines in the `/etc/rsyslog.conf` and `/etc/rsyslog.d/*.conf` files as appropriate for your environment.

**Note:** The below configuration is shown for example purposes only. Due care should be given to how the organization wishes to store log data.

```
*.emerg                                  :omusrmsg:*
auth,authpriv.*                          /var/log/auth.log
mail.*                                  -/var/log/mail
mail.info                               -/var/log/mail.info
mail.warning                            -/var/log/mail.warn
mail.err                                 /var/log/mail.err
cron.*                                   /var/log/cron
*.=warning;*.=err                       -/var/log/warn
*.crit                                   /var/log/warn *.*;mail.none;news.none                 -/var/log/messages
local0,local1.*                         -/var/log/localmessages local2,local3.*                         -/var/log/localmessages local4,local5.*                         -/var/log/localmessages local6,local7.*                         -/var/log/localmessages
```

Run the following command to reload the `rsyslogd` configuration:

```
# systemctl restart rsyslog
```

#### References

1. GRID: NIX-00000279

2. See the rsyslog.conf(5) man page for more information.

3. NIST SP 800-53 Rev. 5: AU-2, AU-7, AU-12

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-6-1-2-5"></a>

### 6.1.2.5 Ensure rsyslog is configured to send logs to a remote log host (Manual)

*PDF pages 793-794*

> **Derived for automation** (not CIS text): systemctl reload: rsyslog.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`rsyslog` supports the ability to send log events it gathers to a remote log host or to receive messages from remote hosts, thus enabling centralized log management.

#### Rationale

Storing log data on a remote host protects log integrity from local attacks. If an attacker gains root access on the local system, they could tamper with or remove log data that is stored on the local system.

#### Audit

Review the `/etc/rsyslog.conf` and `/etc/rsyslog.d/*.conf` files and verify that logs are sent to a central host:

**basic format**

```
# grep -Psi -- '^\h*\*\.\*\h+@{1,2}\H+' /etc/rsyslog.conf /etc/rsyslog.d/*.conf 2>/dev/null
```

Output should include `@@<FQDN or IP of remote loghost>`:

Example:

```
*.* @@loghost.example.com
```

**advanced format**

```
# grep -Psiz -- '^\s*([^#]+\s+)?action\(([^#]+\s+)?\btarget=\"?[^#\"]+\"?\b' \
  /etc/rsyslog.conf /etc/rsyslog.d/*.conf 2>/dev/null
```

Output should include `target=<FQDN or IP of remote loghost>`:

Example:

```
*.* action(type="omfwd" target="loghost.example.com" port="514" protocol="tcp"
           action.resumeRetryCount="100" queue.type="LinkedList" queue.size="1000")
```

#### Remediation

Edit the `/etc/rsyslog.conf` and `/etc/rsyslog.d/*.conf` files and add the following line (where `loghost.example.com` is the name of your central log host). The `target` directive may either be a fully qualified domain name or an IP address.

Example:

```
*.* action(type="omfwd" target="loghost.example.com" port="514" protocol="tcp"
           action.resumeRetryCount="100"
           queue.type="LinkedList" queue.size="1000")
```

Run the following command to reload `rsyslog.service`:

```
# systemctl reload-or-restart rsyslog.service
```

#### References

1. GRID: NIX-00000275

2. See the rsyslog.conf(5) man page for more information.

3. NIST SP 800-53 Rev. 5: AU-6

4. https://www.rsyslog.com/doc/

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-6-1-2-6"></a>

### 6.1.2.6 Ensure rsyslog is not configured to receive logs from a remote client (Automated)

*PDF pages 795-796*

> **Derived for automation** (not CIS text): systemctl restart: rsyslog

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`rsyslog` supports the ability to receive messages from remote hosts, thus acting as a log server. Clients should not receive data from other hosts.

#### Rationale

If a client is configured to also receive data, thus turning it into a server, the client system is acting outside its operational boundary.

#### Audit

Review the `/etc/rsyslog.conf` and `/etc/rsyslog.d/*.conf` files and verify that the system is not configured to accept incoming logs.

**advanced format — TCP**

```
# grep -Psi -- '^\h*module\(load=\"?imtcp\"?\)' /etc/rsyslog.conf /etc/rsyslog.d/*.conf 2>/dev/null
# grep -Psi -- '^\h*input\(type=\"?imtcp\"?\b' /etc/rsyslog.conf /etc/rsyslog.d/*.conf 2>/dev/null
```

Nothing should be returned

**advanced format — UDP**

```
# grep -Psi -- '^\h*module\(load=\"?imudp\"?\)' /etc/rsyslog.conf /etc/rsyslog.d/*.conf 2>/dev/null
# grep -Psi -- '^\h*input\(type=\"?imudp\"?\b' /etc/rsyslog.conf /etc/rsyslog.d/*.conf 2>/dev/null
```

Nothing should be returned

**obsolete legacy format — TCP**

```
# grep -Psi -- '^\h*\$ModLoad\h+imtcp\b' /etc/rsyslog.conf /etc/rsyslog.d/*.conf 2>/dev/null
# grep -Psi -- '^\h*\$InputTCPServerRun\b' /etc/rsyslog.conf /etc/rsyslog.d/*.conf 2>/dev/null
```

Nothing should be returned

**obsolete legacy format — UDP**

```
# grep -Psi -- '^\h*\$ModLoad\h+imudp\b' /etc/rsyslog.conf /etc/rsyslog.d/*.conf 2>/dev/null
# grep -Psi -- '^\h*\$UDPServerRun\b' /etc/rsyslog.conf /etc/rsyslog.d/*.conf 2>/dev/null
```

Nothing should be returned

#### Remediation

Should there be any active log server configuration found in the auditing section, modify those files and remove the specific lines highlighted by the audit. Verify none of the following entries are present in any of `/etc/rsyslog.conf` or `/etc/rsyslog.d/*.conf`.

**advanced format**

```
module(load="imtcp")
input(type="imtcp" port="514")
module(load="imudp")
input(type="imudp" port="514")
```

**deprecated legacy format**

```
$ModLoad imtcp
$InputTCPServerRun
$ModLoad imudp
$UDPServerRun
```

Restart the service:

```
# systemctl restart rsyslog
```

#### References

1. GRID: NIX-00000277

2. NIST SP 800-53 Rev. 5: AU-2, AU-7, AU-12, CM-6

3. https://www.rsyslog.com/doc/index.html

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-6-1-2-7"></a>

### 6.1.2.7 Ensure logrotate is configured (Manual)

*PDF pages 798-799*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The system includes the capability of rotating log files regularly to avoid filling up the system with logs or making the logs unmanageably large. The file `/etc/logrotate.d/rsyslog` is the configuration file used to rotate log files created by `syslog` or `rsyslog`.

#### Rationale

By keeping the log files smaller and more manageable, a system administrator can easily archive these files to another system and spend less time looking through inordinately large log files.

#### Audit

Review `/etc/logrotate.conf` and `/etc/logrotate.d/*` and verify logs are rotated according to site policy.

#### Remediation

Edit `/etc/logrotate.conf` and `/etc/logrotate.d/*` to ensure logs are rotated according to site policy.

#### References

1. GRID: NIX-00000271

2. NIST SP 800-53 Rev. 5: AU-8

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. | ● | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

#### Additional Information

If no `maxage` setting is set for `logrotate` a situation can occur where `logrotate` is interrupted and fails to delete rotated log files. It is recommended to set this to a value greater than the longest any log file should exist on your system to ensure that any such log file is removed but standard rotation settings are not overridden.

<a id="rec-6-1-2-8"></a>

### 6.1.2.8 Ensure rsyslog-gnutls is installed (Automated)

*PDF pages 800-801*

> **Derived for automation** (not CIS text): packages query: rsyslog-gnutls; packages install: rsyslog-gnutls

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

TLS protocol support for rsyslog (GnuTLS). This netstream plugin allows rsyslog to send and receive encrypted syslog messages via the syslog-transport-tls IETF standard protocol using GnuTLS.

**Note:** While this recommendation uses the GnuTLS stream driver (gtls / rsyslog-gnutls package), the OpenSSL stream driver (ossl / rsyslog-openssl package) is also an acceptable alternative. If using OpenSSL, replace DefaultNetstreamDriver gtls with DefaultNetstreamDriver ossl and ensure the rsyslog-openssl package is installed instead of rsyslog-gnutls.

#### Rationale

Traditional syslog is a clear-text protocol that means anyone with a sniffer can have a peek at your data. `rsyslog-gnutls` is a secure communications library implementing the SSL, TLS and DTLS protocols and technologies around them, and provides an easy way to encrypt syslog communication.

#### Impact

Enabling TLS support using `rsyslog-gnutls` requires certificate management to ensure reliable encrypted logging. If misconfigured, remote log forwarding may fail until valid certificates and trusted CAs are applied.

#### Audit

Run the following command and verify `rsyslog-gnutls` is installed:

```
# dpkg-query -s rsyslog-gnutls &>/dev/null && echo "rsyslog-gnutls is installed"

rsyslog-gnutls is installed
```

#### Remediation

Run the following command to install `rsyslog-gnutls`:

```
# apt install rsyslog-gnutls
```

#### References

1. GRID: NIX-00000281

2. https://www.rsyslog.com/doc/tutorials/tls.html

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-6-1-2-9"></a>

### 6.1.2.9 Ensure rsyslog forwarding uses gtls (Automated)

*PDF pages 802-803*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Network stream drivers are a layer between various parts of `rsyslogd` (e.g. the imtcp module) and the transport layer. They provide sequenced delivery, authentication and confidentiality to the upper layers. Drivers implement different capabilities.

**Note:** While gtls (GnuTLS) is used in this recommendation, ossl (OpenSSL via rsyslog-openssl) is an acceptable alternative stream driver. Replace DefaultNetstreamDriver gtls with DefaultNetstreamDriver ossl and ensure rsyslog-openssl is installed if using the OpenSSL driver.

#### Rationale

`StreamDriver` must be set to `gtls` to enable TLS for encrypting syslog traffic.

#### Impact

If the TLS stream driver is not configured, syslog traffic is transmitted in cleartext and is susceptible to interception. Certificate management overhead is required; if the CA certificate expires or the path is misconfigured, encrypted log forwarding will fail until the trust chain is restored.

#### Audit

Run the following command and verify that `StreamDriver` is set to `gtls` wherever the netstream driver is configured:

```
# grep -Psi -- '^[^#]*StreamDriver\s*=\s*"?gtls"?' /etc/rsyslog.conf /etc/rsyslog.d/*.conf 2>/dev/null
```

A match indicates `gtls` is in use (pass). The pattern uses `^[^#]*` to allow `StreamDriver` to appear anywhere on a non-commented line, whether it is set on its own line, inside an `action(...)` block, or in a `global(...)` directive, and whether or not the value is quoted.

Example Output:

```
/etc/rsyslog.d/40-forward.conf: StreamDriver="gtls" StreamDriverMode="1" StreamDriverAuthMode="anon")
```

#### Remediation

Edit `rsyslog.conf` or a `.conf` file in `/etc/rsyslog.d/` to use `gtls`:

Example /etc/rsyslog.d/40-forward.conf

```
# certificate files - just CA for a client
global(DefaultNetstreamDriverCAFile="/path/to/contrib/gnutls/ca.pem")

# set up the action for all messages
action(type="omfwd" protocol="tcp" target="s.example.net" port="6514"
       StreamDriver="gtls" StreamDriverMode="1" StreamDriverAuthMode="anon")
```

#### References

1. GRID: NIX-00000274

2. https://www.rsyslog.com/doc/tutorials/tls_cert_client.html

3. https://www.rsyslog.com/doc/rainerscript/global.html

4. https://www.rsyslog.com/doc/concepts/netstrm_drvr.html

5. https://www.rsyslog.com/doc/concepts/ns_gtls.html

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

<a id="rec-6-1-2-10"></a>

### 6.1.2.10 Ensure rsyslog CA certificates are configured (Manual)

*PDF pages 804-806*

> **Derived for automation** (not CIS text): systemctl restart: rsyslog

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

When rsyslog forwards log data to a remote host over TLS, it uses a Certificate Authority (CA) certificate to verify the authenticity of the remote server's TLS certificate. The CA certificate is specified using the `DefaultNetstreamDriverCAFile` global option in rsyslog configuration.

#### Rationale

Configuring a trusted CA certificate ensures that rsyslog only connects to log servers whose TLS certificates are signed by a known, trusted authority. Without a properly configured CA certificate, log forwarding may proceed without server identity verification, exposing the system to man-in-the-middle attacks that could intercept, tamper with, or silently discard forwarded log data. This could result in undetected data leakage or loss of audit trail integrity.

#### Impact

Proper certificate management is required. If the CA certificate file is missing, expired, or points to an incorrect path, TLS-encrypted log forwarding will fail until the trust chain is restored. Self-signed certificates should not be used as the CA certificate for production environments.

#### Audit

Run the following command and verify `rsyslog` is configured to use a CA certificate. Both the global form (`DefaultNetstreamDriverCAFile`) and the per-target form (`StreamDriver.CAFile`) are accepted:

```
# grep -PEsi -- '(DefaultNetstreamDriverCAFile|StreamDriver\.CAFile)\s*=' /etc/rsyslog.conf /etc/rsyslog.d/*.conf 2>/dev/null
```

Example output (global form):

```
/etc/rsyslog.d/40-forward.conf:DefaultNetstreamDriverCAFile="/etc/ssl/certs/ca-certificates.crt"
```

Example output (per-target form):

```
/etc/rsyslog.d/40-forward.conf: StreamDriver.CAFile="/etc/ssl/certs/ca-certificates.crt"
```

Verify each returned path points to a valid, readable CA certificate file:

```
# for f in $(grep -Pso '(?<=StreamDriver\.CAFile=")[^"]+' /etc/rsyslog.conf /etc/rsyslog.d/*.conf 2>/dev/null) \
 $(grep -Pso '(?<=DefaultNetstreamDriverCAFile=")[^"]+' /etc/rsyslog.conf /etc/rsyslog.d/*.conf 2>/dev/null); do
 [ -n "$f" ] && openssl verify "$f"
done
```

**Note:** The audit checks only that a CA file is configured (in either form) and that it points to an existing file. It does not validate the certificate chain against the remote server. The CA certificate should come from a known trusted source and must not be self-signed for production log forwarding. Per-target configuration (`action(...` `StreamDriver.CAFile="...")`) is also a valid configuration starting with rsyslog 8.2108.0 (Debian 12+, Ubuntu 22.04+).

#### Remediation

Edit `/etc/rsyslog.conf` or a `.conf` file in `/etc/rsyslog.d/` to configure the correct path to the CA certificate file. Choose one of the three forms below.

Example 1 — global form, system CA bundle:

```
global(DefaultNetstreamDriverCAFile="/etc/ssl/certs/ca-certificates.crt")
```

Example 2 — global form, dedicated CA certificate:

```
global(DefaultNetstreamDriverCAFile="/etc/rsyslog/tls/ca.pem")
```

Example 3 — per-target form (rsyslog 8.2108.0+, Debian 12+ / Ubuntu 22.04+):

```
*.* action(type="omfwd" target="loghost.example.com" port="6514" protocol="tcp"
 StreamDriver="gtls" StreamDriverMode="1" StreamDriverAuthMode="anon"
 StreamDriver.CAFile="/etc/ssl/certs/ca-certificates.crt"
 action.resumeRetryCount="100"
 queue.type="LinkedList" queue.size="1000")
```

**Note:** Example 3 is preferred when forwarding to multiple targets with distinct CA chains; each `action(...)` block can carry its own `StreamDriver.CAFile=`. This form requires rsyslog 8.2108.0 or newer.

After editing, restart rsyslog to apply the change:

```
# systemctl restart rsyslog
```

**Note:** Ensure the chosen CA path is readable under AppArmor. `/etc/ssl/certs/` and `/etc/rsyslog.d/` are allowed by the default Debian rsyslog profile; a custom path (e.g. `/etc/rsyslog/tls/ca.pem`) requires an AppArmor profile change (see Additional Information).

#### References

1. GRID: NIX-00000273

2. https://www.rsyslog.com/doc/tutorials/tls_cert_ca.html

3. https://www.rsyslog.com/doc/tutorials/tls.html#client-setup

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v8 | 8.9 Centralize Audit Logs<br>Centralize, to the extent possible, audit log collection and retention across enterprise assets. |  | ● | ● |
| v7 | 6.5 Central Log Management<br>Ensure that appropriate logs are being aggregated to a central log management system for analysis and review. |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

#### Additional Information

AppArmor (the default Debian 13 / Ubuntu MAC) confines `rsyslogd` and only permits it to read CA certificate files in profile-allowed paths. The shipped Debian profile allows `/etc/rsyslog.d/` and the system trust store `/etc/ssl/certs/` out of the box. A CA file placed elsewhere (for example a custom `/etc/rsyslog/tls/ca.pem`) will be denied even when ownership/permissions are correct, producing confusing TLS handshake failures rather than an obvious permission error. If a non-default CA path is used, either relocate the CA file under an allowed path or extend the rsyslog AppArmor profile (e.g. a drop-in under `/etc/apparmor.d/local/usr.sbin.rsyslogd` granting `r` on the chosen path) and reload with `apparmor_parser -r`. Check `dmesg` / `journalctl` `-k | grep -i apparmor` for `DENIED ... rsyslogd ... <capability/file>` entries when diagnosing.

## 6.1.3 Configure Logfiles

<a id="rec-6-1-3-1"></a>

### 6.1.3.1 Ensure access to all logfiles has been configured (Automated)

*PDF pages 808-813*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Log files contain information from many services on the the local system, or in the event of a centralized log server, others systems logs as well.

In general log files are found in `/var/log/`, although application can be configured to store logs elsewhere. Should your application store logs in another, ensure to run the same test on that location.

The immediate remediation is not durable on its own — files re-created by their service or by log rotation revert to the service default mode; see the "Permanent fix" section of the Remediation for the logrotate `create` and application-umask companion changes.

#### Rationale

It is important that log files have the correct permissions to ensure that sensitive data is protected and that only the appropriate users / groups have access to them.

#### Audit

Run the following script to verify that files in `/var/log/` have appropriate permissions and ownership:

```
#!/usr/bin/env bash

{
 a_output=(); a_output2=()
 f_file_test_chk()
 {
 a_out2=()
 maxperm="$( printf '%o' $(( 0777 & ~$perm_mask)) )"
 [ $(( $l_mode & $perm_mask )) -gt 0 ] && \
 a_out2+=(" o Mode: \"$l_mode\" should be \"$maxperm\" or more restrictive")
 [[ ! "$l_user" =~ $l_auser ]] && \
 a_out2+=(" o Owned by: \"$l_user\" and should be owned by \"${l_auser//|/ or
}\"")
 [[ ! "$l_group" =~ $l_agroup ]] && \
 a_out2+=(" o Group owned by: \"$l_group\" and should be group owned by \"${l_agroup//|/ or }\"")
 [ "${#a_out2[@]}" -gt 0 ] && a_output2+=(" - File: \"$l_fname\" is:" "${a_out2[@]}")
 }
 while IFS= read -r -d $'\0' l_file; do
 while IFS=: read -r l_fname l_mode l_user l_group; do
 if grep -Pq -- '\/(apt)\h*$' <<< "$(dirname "$l_fname")"; then
 perm_mask='0133' l_auser="root" l_agroup="(root|adm)"; f_file_test_chk
 else
 case "$(basename "$l_fname")" in
 lastlog | lastlog.* | wtmp | wtmp.* | wtmp-* | btmp | btmp.* | btmp-* | README)
 perm_mask='0113' l_auser="root" l_agroup="(root|utmp)"
 f_file_test_chk ;;
 cloud-init.log* | localmessages* | waagent.log*)
 perm_mask='0133' l_auser="(root|syslog)" l_agroup="(root|adm)"
 f_file_test_chk ;;
 secure{,*.*,.*,-*} | auth.log | syslog | messages)
 perm_mask='0137' l_auser="(root|syslog)" l_agroup="(root|adm)"
 f_file_test_chk ;;
 SSSD | sssd)
 perm_mask='0117' l_auser="(root|SSSD)" l_agroup="(root|SSSD)"
 f_file_test_chk ;;
 gdm | gdm3)
 perm_mask='0117' l_auser="root" l_agroup="(root|gdm|gdm3)"
 f_file_test_chk ;;
 *.journal | *.journal~)
 perm_mask='0137' l_auser="root" l_agroup="(root|systemd-journal)"
 f_file_test_chk ;;
 *)
 perm_mask='0137' l_auser="(root|syslog)" l_agroup="(root|adm)"
 if [ "$l_user" = "root" ] || ! grep -Pq -- "^\h*$(awk -F: '$1=="'"$l_user"'"
{print $7}' /etc/passwd)\b" /etc/shells; then
 ! grep -Pq -- "$l_auser" <<< "$l_user" && l_auser="(root|syslog|$l_user)"
 ! grep -Pq -- "$l_agroup" <<< "$l_group" && l_agroup="(root|adm|$l_group)"
 fi
 f_file_test_chk ;;
 esac
 fi
 done < <(stat -Lc '%n:%#a:%U:%G' "$l_file")
 done < <(find -L /var/log -type f \( -perm /0137 -o ! -user root -o ! -group root \) -print0)
 if [ "${#a_output2[@]}" -gt 0 ]; then
 printf '%s\n' "${a_output2[@]}"
 fi
}
```

Any file listed in the output is non-compliant and must be corrected. If nothing is returned, all files in `/var/log/` have appropriate permissions and ownership and the system is compliant.

#### Remediation

Run the following script to update permissions and ownership on files in `/var/log`.

Although the script is not destructive, ensure that the output is captured in the event that the remediation causes issues.

```
#!/usr/bin/env bash

{
 a_output2=()
 f_file_test_fix()
 {
 a_out2=()
 maxperm="$( printf '%o' $(( 0777 & ~$perm_mask)) )"
 if [ $(( $l_mode & $perm_mask )) -gt 0 ]; then
 a_out2+=(" o Mode: \"$l_mode\" should be \"$maxperm\" or more restrictive" " x Removing excess permissions")
 chmod "$l_rperms" "$l_fname"
 fi
 if [[ ! "$l_user" =~ $l_auser ]]; then
 a_out2+=(" o Owned by: \"$l_user\" and should be owned by \"${l_auser//|/ or
}\"" " x Changing ownership to: \"$l_fix_account\"")
 chown "$l_fix_account" "$l_fname"
 fi
 if [[ ! "$l_group" =~ $l_agroup ]]; then
 a_out2+=(" o Group owned by: \"$l_group\" and should be group owned by \"${l_agroup//|/ or }\"" " x Changing group ownership to: \"$l_fix_account\"")
 chgrp "$l_fix_account" "$l_fname"
 fi
 [ "${#a_out2[@]}" -gt 0 ] && a_output2+=(" - File: \"$l_fname\" is:" "${a_out2[@]}")
 }
 l_fix_account='root'
 while IFS= read -r -d $'\0' l_file; do
 while IFS=: read -r l_fname l_mode l_user l_group; do
 if grep -Pq -- '\/(apt)\h*$' <<< "$(dirname "$l_fname")"; then
 perm_mask='0133' l_rperms="u-x,go-wx" l_auser="root" l_agroup="(root|adm)"; f_file_test_fix
 else
 case "$(basename "$l_fname")" in
 lastlog | lastlog.* | wtmp | wtmp.* | wtmp-* | btmp | btmp.* | btmp-* | README)
 perm_mask='0113' l_rperms="ug-x,o-wx" l_auser="root" l_agroup="(root|utmp)"
 f_file_test_fix ;;
 cloud-init.log* | localmessages* | waagent.log*)
 perm_mask='0133' l_rperms="u-x,go-wx" l_auser="(root|syslog)" l_agroup="(root|adm)"
 f_file_test_fix ;;
 secure | auth.log | syslog | messages)
 perm_mask='0137' l_rperms="u-x,g-wx,o-rwx" l_auser="(root|syslog)" l_agroup="(root|adm)"
 f_file_test_fix ;;
 SSSD | sssd)
 perm_mask='0117' l_rperms="ug-x,o-rwx" l_auser="(root|SSSD)" l_agroup="(root|SSSD)"
 f_file_test_fix ;;
 gdm | gdm3)
 perm_mask='0117' l_rperms="ug-x,o-rwx" l_auser="root" l_agroup="(root|gdm|gdm3)"
 f_file_test_fix ;;
 *.journal | *.journal~)
 perm_mask='0137' l_rperms="u-x,g-wx,o-rwx" l_auser="root" l_agroup="(root|systemd-journal)"
 f_file_test_fix ;;
 *)
 perm_mask='0137' l_rperms="u-x,g-wx,o-rwx" l_auser="(root|syslog)" l_agroup="(root|adm)"
 if [ "$l_user" = "root" ] || ! grep -Pq -- "^\h*$(awk -F: '$1=="'"$l_user"'"
{print $7}' /etc/passwd)\b" /etc/shells; then
 ! grep -Pq -- "$l_auser" <<< "$l_user" && l_auser="(root|syslog|$l_user)"
 ! grep -Pq -- "$l_agroup" <<< "$l_group" && l_agroup="(root|adm|$l_group)"
 fi
 f_file_test_fix ;;
 esac
 fi
 done < <(stat -Lc '%n:%#a:%U:%G' "$l_file")
 done < <(find -L /var/log -type f \( -perm /0137 -o ! -user root -o ! -group root \) -print0)
 if [ "${#a_output2[@]}" -le 0 ]; then # If all files passed, then we report no changes
 a_output+=(" - All files in \"/var/log/\" have appropriate permissions and ownership")
 printf '\n%s' "- All files in \"/var/log/\" have appropriate permissions and ownership" " o No changes required" ""
 else
 printf '\n%s' "${a_output2[@]}" ""
 fi
}
```

**Note:** You may also need to change the configuration for your logging software or services for any logs that had incorrect permissions.

If there are services that log to other locations, ensure that those log files have the appropriate access configured.

**Permanent fix — preventing re-flagging after log rotation** The script above corrects existing files, but log files re-created by their owning service or by log rotation are born with the service's default mode (often `0644`) and will flag again. Make the correct mode durable:

1. **logrotate** `create` **directive** — for each affected file, edit `/etc/logrotate.d/<service>` and set `create <mode> <user> <group>` so rotated files are created compliant. Example for sysstat — in `/etc/logrotate.d/sysstat`:

```
create 0640 root adm
```

2. **Application umask** — for daemons that write logs outside the logrotate lifecycle, tighten the application's own umask. Example — add near the top of `/usr/libexec/sysstat/sa1`:

```
umask 0027
```

so `sa<DD>` files are created `0640` rather than `0644`.

**Observed-in-practice on a minimal CIS-hardened Debian 13 install** (each with the `/etc/logrotate.d/` file to edit):

- `/var/log/sysstat/sa*` → `/etc/logrotate.d/sysstat` (plus the `sa1` umask above)

- `/var/log/usbguard/usbguard-audit.log*` → `/etc/logrotate.d/usbguard`

- `/var/log/alternatives.log*` → `/etc/logrotate.d/alternatives`

#### References

1. GRID: NIX-00000262

2. NIST SP 800-53 Rev. 5: AC-3, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

## 6.2 System Auditing

The Linux Auditing System operates on a set of rules that collects certain types of system activity to facilitate incident investigation, detect unauthorized access or modification of data. By default events will be logged to `/var/log/audit/audit.log`, which can be configured in `/etc/audit/auditd.conf`.

The following types of audit rules can be specified:

- Control rules: Configuration of the auditing system.

- File system rules: Allow the auditing of access to a particular file or a directory. Also known as file watches.

- System call rules: Allow logging of system calls that any specified program makes.

Audit rules can be set:

- On the command line using the `auditctl` utility. These rules are not persistent across reboots.

- In `/etc/audit/audit.rules`. These rules have to be merged and loaded before they are active.

**Notes:**

- For 64 bit systems that have `arch` as a rule parameter, you will need two rules: one for 64 bit and one for 32 bit systems calls.

- If the auditing system is configured to be locked (`-e 2`), a system reboot will be required in order to load any changes.

- Key names are optional on the rules and will not be used as a compliance auditing. The usage of key names is highly recommended as it facilitates organization and searching, as such, all remediation steps will have key names supplied.

- It is best practice to store the rules, in number prepended files, in `/etc/audit/rules.d/`. Rules must end in a `.rules` suffix. This then requires the use of `augenrules` to merge all the rules into `/etc/audit/audit.rules` based on their their alphabetical (lexical) sort order. All benchmark recommendations follow this best practice for remediation, specifically using the prefix of `50` which is centre weighed if all rule sets make use of the number prepending naming convention.

- Your system may have been customized to change the default `UID_MIN`. All samples output uses `1000`, but this value will not be used in compliance auditing. To confirm the `UID_MIN` for your system, run the following command: `awk` `'/^\s*UID_MIN/{print $2}' /etc/login.defs`

**Normalization**

The Audit system normalizes some entries, so when you look at the sample output keep in mind that:

- With regards to users whose login UID is not set, the values `-1` / `unset` / `4294967295` are equivalent and normalized to `-1`.

- When comparing field types and both sides of the comparison is valid fields types, such as`euid!=uid`, then the auditing system may normalize such that the output is `uid!=euid`.

- Some parts of the rule may be rearranged whilst others are dependant on previous syntax. For example, the following two statements are the same:

```
-a always,exit -F arch=b64 -S execve -C uid!=euid -F auid!=-1 -F key=user_emulation
```

and

```
-a always,exit -F arch=b64 -C euid!=uid -F auid!=unset -S execve -k user_emulation
```

**Capacity planning**

The recommendations in this section implement auditing policies that not only produces large quantities of logged data, but may also negatively impact system performance. Capacity planning is critical in order not to adversely impact production environments.

- Disk space. If a significantly large set of events are captured, additional on system or off system storage may need to be allocated. If the logs are not sent to a remote log server, ensure that log rotation is implemented else the disk will fill up and the system will halt. Even when logs are sent to a log server, ensure sufficient disk space to allow caching of logs in the case of temporary network outages.

- Disk IO. It is not just the amount of data collected that should be considered, but the rate at which logs are generated.

- CPU overhead. System call rules might incur considerable CPU overhead. Test the systems open/close syscalls per second with and without the rules to gauge the impact of the rules.

## 6.2.1 Configure auditd Service

The capturing of system events provides system administrators with information to allow them to determine if unauthorized access to their system is occurring.

<a id="rec-6-2-1-1"></a>

### 6.2.1.1 Ensure auditd packages are installed (Automated)

*PDF pages 817-818*

> **Derived for automation** (not CIS text): packages query: auditd audispd-plugins; packages install: auditd audispd-plugins; STIG UBTU-20-010182

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

auditd is the userspace component to the Linux Auditing System. It's responsible for writing audit records to the disk

#### Rationale

The capturing of system events provides system administrators with information to allow them to determine if unauthorized access to their system is occurring.

#### Audit

Run the following command and verify `auditd` is installed:

```
# dpkg-query -s auditd &>/dev/null && echo auditd is installed

auditd is installed
```

Run the following command to verify `audispd-plugins` is installed:

```
# dpkg-query -s audispd-plugins &>/dev/null && echo audispd-plugins is installed

audispd-plugins is installed
```

#### Remediation

Run the following command to Install `auditd` and `audispd-plugins`

```
# apt install auditd audispd-plugins
```

#### References

1. GRID: NIX-00000300

2. STIG ID: UBTU-20-010182 | RULE ID: SV-238298r958506 | CAT II

3. STIG ID: UBTU-22-653015 | RULE ID: SV-260591r1015023 | CAT II

4. NIST SP 800-53 Rev. 5: AU-2, AU-3, AU-12, SI-5

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

<a id="rec-6-2-1-2"></a>

### 6.2.1.2 Ensure auditd service is enabled and active (Automated)

*PDF pages 819-820*

> **Derived for automation** (not CIS text): systemctl is-enabled: auditd; systemctl is-active: auditd; systemctl unmask: auditd; systemctl enable: auditd; systemctl start: auditd; STIG UBTU-20-010182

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
# systemctl is-enabled auditd | grep '^enabled'

enabled
```

Verify result is "enabled".

Run the following command to verify `auditd` is active:

```
# systemctl is-active auditd | grep '^active'

active
```

Verify result is active

#### Remediation

Run the following commands to unmask, enable and start `auditd`:

```
# systemctl unmask auditd
# systemctl enable auditd
# systemctl start auditd
```

#### References

1. GRID: NIX-00000301

2. NIST SP 800-53 Rev. 5: AU-2, AU-12, SI-5

3. STIG ID: UBTU-20-010182 | RULE ID: SV-238298r958506 | CAT II

4. STIG ID: UBTU-22-653015 | RULE ID: SV-260591r1015023 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-6-2-1-3"></a>

### 6.2.1.3 Ensure auditing for processes that start prior to auditd is enabled (Automated)

*PDF pages 821-822*

> **Derived for automation** (not CIS text): STIG UBTU-20-010198

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Configure `grub2` so that processes that are capable of being audited can be audited even if they start up prior to `auditd` startup.

#### Rationale

Audit events need to be captured on processes that start up prior to `auditd` , so that potential malicious activity cannot go undetected.

#### Audit

Run the following command:

```
# find /boot -type f -name 'grub.cfg' -exec grep -Ph -- '^\h*linux' {} + | grep -v 'audit=1'
```

Nothing should be returned.

#### Remediation

Edit `/etc/default/grub` or a file in `/etc/default/grub.d/` ending in `.cfg` and append `audit=1` to the existing `GRUB_CMDLINE_LINUX` value.

**Note:** Files in `/etc/default/grub.d/` are sourced sequentially by `/etc/default/grub`. A bare assignment like `GRUB_CMDLINE_LINUX="audit=1"` will **replace** any existing value (silently dropping parameters such as `quiet splash`). Always expand the existing variable when appending.

Example:

```
# printf '\nGRUB_CMDLINE_LINUX="${GRUB_CMDLINE_LINUX} audit=1"\n' >> /etc/default/grub.d/40-custom.cfg
```

Run the following command to update the `grub2` configuration:

```
# update-grub
```

A reboot is required for the kernel command-line parameter to take effect.

#### References

1. GRID: NIX-00000302

2. NIST SP 800-53 Rev. 5: AU-2, AU-3, AU-12

3. STIG ID: UBTU-20-010198 | RULE ID: SV-238299r991555 | CAT II

4. STIG ID: UBTU-22-212015 | RULE ID: SV-260471r991555 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

This recommendation is designed around the grub2 bootloader, if another bootloader is in use in your environment enact equivalent settings.

<a id="rec-6-2-1-4"></a>

### 6.2.1.4 Ensure audit_backlog_limit is configured (Automated)

*PDF pages 823-824*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

In the kernel-level audit subsystem, a socket buffer queue is used to hold audit events. Whenever a new audit event is received, it is logged and prepared to be added to this queue.

The kernel boot parameter `audit_backlog_limit=N`, with `N` representing the amount of messages, will ensure that a queue cannot grow beyond a certain size. If an audit event is logged which would grow the queue beyond this limit, then a failure occurs and is handled according to the system configuration

#### Rationale

If an audit event is logged which would grow the queue beyond the `audit_backlog_limit`, then a failure occurs, auditd records will be lost, and potential malicious activity could go undetected.

#### Audit

Run the following command and verify the `audit_backlog_limit=` parameter is set:

```
# find /boot -type f -name 'grub.cfg' -exec grep -Ph -- '^\h*linux' {} + | grep -Pv 'audit_backlog_limit=\d+\b'
```

Nothing should be returned.

#### Remediation

Edit `/etc/default/grub` or a file in `/etc/default/grub.d/` ending in `.cfg` and append `audit_backlog_limit=N` to the existing `GRUB_CMDLINE_LINUX` value. The recommended size for `N` is `8192` or larger.

**Note:** Files in `/etc/default/grub.d/` are sourced sequentially by `/etc/default/grub`. A bare assignment like `GRUB_CMDLINE_LINUX="audit_backlog_limit=8192"` will **replace** any existing value (silently dropping parameters such as `audit=1`, `quiet`, `splash`). Always expand the existing variable when appending.

Example:

```
# printf '\nGRUB_CMDLINE_LINUX="${GRUB_CMDLINE_LINUX} audit_backlog_limit=8192"\n' >> /etc/default/grub.d/40-custom.cfg
```

If you are applying both this recommendation and 6.2.1.3 (`audit=1`), combine both parameters in a single assignment to avoid one overriding the other:

```
# printf '\nGRUB_CMDLINE_LINUX="${GRUB_CMDLINE_LINUX} audit=1 audit_backlog_limit=8192"\n' >> /etc/default/grub.d/40-custom.cfg
```

Run the following command to update the `grub2` configuration:

```
# update-grub
```

A reboot is required for the kernel command-line parameter to take effect.

#### Default Value

if `audit_backlog_limit` is not set, the system defaults to `audit_backlog_limit=64`

#### References

1. GRID: NIX-00000299

2. NIST SP 800-53 Rev. 5: AU-2, AU-3, AU-12

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

## 6.2.2 Configure Data Retention

When auditing, it is important to carefully configure the storage requirements for audit logs. By default, auditd will max out the log files at 5MB and retain only 4 copies of them. Older versions will be deleted. It is possible on a system that the 20 MBs of audit logs may fill up the system causing loss of audit data. While the recommendations here provide guidance, check your site policy for audit storage requirements.

<a id="rec-6-2-2-1"></a>

### 6.2.2.1 Ensure audit log storage size is configured (Automated)

*PDF pages 826-827*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Configure the maximum size of the audit log file. Once the log reaches the maximum size, it will be rotated and a new log file will be started.

#### Rationale

It is important that an appropriate size is determined for log files so that they do not impact the system and audit data is not lost.

#### Audit

Run the following command and ensure output is in compliance with site policy:

```
# grep -Po -- '^\h*max_log_file\h*=\h*\d+\b' /etc/audit/auditd.conf

max_log_file = <MB>
```

#### Remediation

Set the following parameter in `/etc/audit/auditd.conf` in accordance with site policy:

```
max_log_file = <MB>
```

#### Default Value

`max_log_file = 8`

#### References

1. GRID: NIX-00000294

2. NIST SP 800-53 Rev. 5: AU-8

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. | ● | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

#### Additional Information

The `max_log_file` parameter is measured in megabytes.

Other methods of log rotation may be appropriate based on site policy. One example is time-based rotation strategies which don't have native support in auditd configurations. Manual audit of custom configurations should be evaluated for effectiveness and completeness.

<a id="rec-6-2-2-2"></a>

### 6.2.2.2 Ensure audit logs are not automatically deleted (Automated)

*PDF pages 828-828*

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

#### References

1. GRID: NIX-00000295

2. NIST SP 800-53 Rev. 5: AU-8

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. | ● | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

<a id="rec-6-2-2-3"></a>

### 6.2.2.3 Ensure system is disabled when audit logs are full (Automated)

*PDF pages 830-832*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The `auditd` daemon can be configured to halt the system or put the system in single user mode, if no free space is available or an error is detected on the partition that holds the audit log files.

The `disk_full_action` parameter tells the system what action to take when no free space is available on the partition that holds the audit log files. Valid values are `ignore`, `syslog`, `rotate`, `exec`, `suspend`, `single`, and `halt`.

- `ignore`, the audit daemon will issue a syslog message but no other action is taken

- `syslog`, the audit daemon will issue a warning to syslog

- `rotate`, the audit daemon will rotate logs, losing the oldest to free up space

- `exec`, /path-to-script will execute the script. You cannot pass parameters to the script. The script is also responsible for telling the auditd daemon to resume logging once its completed its action

- `suspend`, the audit daemon will stop writing records to the disk

- `single`, the audit daemon will put the computer system in single user mode

- `halt`, the audit daemon will shut down the system

The `disk_error_action` parameter tells the system what action to take when an error is detected on the partition that holds the audit log files. Valid values are `ignore`, `syslog`, `exec`, `suspend`, `single`, and `halt`.

- `ignore`, the audit daemon will not take any action

- `syslog`, the audit daemon will issue no more than 5 consecutive warnings to syslog

- `exec`, /path-to-script will execute the script. You cannot pass parameters to the script

- `suspend`, the audit daemon will stop writing records to the disk

- `single`, the audit daemon will put the computer system in single user mode

- `halt`, the audit daemon will shut down the system

#### Rationale

In high security contexts, the risk of detecting unauthorized access or nonrepudiation exceeds the benefit of the system's availability.

#### Impact

`disk_full_action` parameter:

- Set to `halt` - the `auditd` daemon will shutdown the system when the disk partition containing the audit logs becomes full.

- Set to `single` - the `auditd` daemon will put the computer system in single user mode when the disk partition containing the audit logs becomes full.

`disk_error_action` parameter:

- Set to `halt` - the `auditd` daemon will shutdown the system when an error is detected on the partition that holds the audit log files.

- Set to `single` - the `auditd` daemon will put the computer system in single user mode when an error is detected on the partition that holds the audit log files.

- Set to `syslog` - the `auditd` daemon will issue no more than 5 consecutive warnings to syslog when an error is detected on the partition that holds the audit log files.

#### Audit

Run the following command and verify the `disk_full_action` is set to either `halt` or `single`:

```
# grep -Pi -- '^\h*disk_full_action\h*=\h*(halt|single)\b' /etc/audit/auditd.conf

disk_full_action = <halt|single>
```

Run the following command and verify the `disk_error_action` is set to `syslog`, `single`, or `halt`:

```
# grep -Pi -- '^\h*disk_error_action\h*=\h*(syslog|single|halt)\b' /etc/audit/auditd.conf

disk_error_action = <syslog|single|halt>
```

#### Remediation

Set one of the following parameters in `/etc/audit/auditd.conf` depending on your local security policies.

```
disk_full_action = <halt|single>
disk_error_action = <syslog|single|halt>
```

Example:

```
disk_full_action = halt
disk_error_action = halt
```

#### References

1. GRID: NIX-00000338

2. NIST SP 800-53 Rev. 5: AU-2, AU-8, AU-12, SI-5

3. AUDITD.CONF(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. | ● | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

<a id="rec-6-2-2-4"></a>

### 6.2.2.4 Ensure system warns when audit logs are low on space (Automated)

*PDF pages 833-835*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The `auditd` daemon can be configured to halt the system, put the system in single user mode or send a warning message, if the partition that holds the audit log files is low on space.

The `space_left_action` parameter tells the system what action to take when the system has detected that it is starting to get low on disk space. Valid values are `ignore`, `syslog`, `rotate`, `email`, `exec`, `suspend`, `single`, and `halt`.

- `ignore`, the audit daemon does nothing

- `syslog`, the audit daemon will issue a warning to syslog

- `rotate`, the audit daemon will rotate logs, losing the oldest to free up space

- `email`, the audit daemon will send a warning to the email account specified in `action_mail_acct` as well as sending the message to syslog

- `exec`, /path-to-script will execute the script. You cannot pass parameters to the script. The script is also responsible for telling the auditd daemon to resume logging once its completed its action

- `suspend`, the audit daemon will stop writing records to the disk

- `single`, the audit daemon will put the computer system in single user mode

- `halt`, the audit daemon will shut down the system

The `admin_space_left_action` parameter tells the system what action to take when the system has detected that it is low on disk space. Valid values are `ignore`, `syslog`, `rotate`, `email`, `exec`, `suspend`, `single`, and `halt`.

- `ignore`, the audit daemon does nothing

- `syslog`, the audit daemon will issue a warning to syslog

- `rotate`, the audit daemon will rotate logs, losing the oldest to free up space

- `email`, the audit daemon will send a warning to the email account specified in `action_mail_acct` as well as sending the message to syslog

- `exec`, /path-to-script will execute the script. You cannot pass parameters to the script. The script is also responsible for telling the auditd daemon to resume logging once its completed its action

- `suspend`, the audit daemon will stop writing records to the disk

- `single`, the audit daemon will put the computer system in single user mode

- `halt`, the audit daemon will shut down the system

#### Rationale

In high security contexts, the risk of detecting unauthorized access or nonrepudiation exceeds the benefit of the system's availability.

#### Impact

If the `admin_space_left_action` is set to `single` the audit daemon will put the computer system in single user mode.

#### Audit

Run the following command and verify the `space_left_action` is set to `email`, `exec`, `single`, or `halt`:

```
grep -Pi -- '^\h*space_left_action\h*=\h*(email|exec|single|halt)\b' /etc/audit/auditd.conf
```

Verify the output is `email`, `exec`, `single`, or `halt`

Example output

```
space_left_action = email
```

Run the following command and verify the `admin_space_left_action` is set to `single`

**- OR -** `halt`:

```
grep -Pi -- '^\h*admin_space_left_action\h*=\h*(single|halt)\b' /etc/audit/auditd.conf
```

Verify the output is `single` or `halt`

Example output:

```
admin_space_left_action = single
```

**Note:** A Mail Transfer Agent (MTA) must be installed and configured properly to set `space_left_action = email`

#### Remediation

Set the `space_left_action` parameter in `/etc/audit/auditd.conf` to `email`, `exec`, `single`, or `halt`:

Example:

```
space_left_action = email
```

Set the `admin_space_left_action` parameter in `/etc/audit/auditd.conf` to `single` or `halt`:

Example:

```
admin_space_left_action = single
```

**Note:** A Mail Transfer Agent (MTA) must be installed and configured properly to set `space_left_action = email`

#### References

1. GRID: NIX-00000339

2. NIST SP 800-53 Rev. 5: AU-2, AU-8, AU-12, SI-5

3. AUDITD.CONF(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. | ● | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

## 6.2.3 Configure auditd Rules

The Audit system operates on a set of rules that define what is to be captured in the log files. The following types of Audit rules can be specified:

- **Control rules:** Allow the Audit system's behavior and some of its configuration to be modified.

- **File system rules:** Allow the auditing of access to a particular file or a directory (Also known as file watches).

The syntax of these watch rules generally follow this format: `-a always,exit -``F arch=b64 -F path=path-to-file -F perm=permissions -F` `key=keyname`

- **System call rules:** Allow logging of system calls that any specified program makes.

Syscall rules take the general form of: `-a action,list -S syscall -F` `field=value -k keyname`

Audit rules can be set:

- On the command line using the `auditctl` utility, these rules are not persistent across reboots.

- In a file ending in `.rules` in the `/etc/audit/rules.d/` directory.

**Note:**

- The rule must start with `-a always,exit`

- The `arch=` field e.g. `arch=b64` is optional but strongly recommended for best performance. `b64` is used in the example, but the arch can also be what is on your system (x86_64, aarch64, ppc64le, s390x, etc).

- The field `-S` all will be added by `auditctl` if it is not included in the rule.

- The rule must include the `path=` field shown in the example output.

- The rule must include the `perm=` field shown in the example output. The options e.g. `wa` may include additional options e.g. `rwxa`

- The `key=` field e.g. `key=scope` is optional but strongly recommended. Though the name scope is used in the example, this can be set to any name.

- The `-w` option e.g. `-w /etc/sudoers -p wa -k scope` is deprecated. While the deprecated `-w` is in a "passing" state, it is recommended to update the rule in accordance with the Remediation Procedure as the `-w` will soon be unsupported.

- File-watching rules that specify `-F perm=` do not require `-S all`; the kernel audit subsystem automatically limits evaluation to relevant syscalls via the filesystem auditing code path. Including `-S all` forces evaluation on every syscall, significantly increasing audit overhead and creating a local denial-of-service attack surface.

**Potential reboot required**

If the auditing configuration is locked (`-e 2`), then `augenrules` will not warn in any way that rules could not be loaded into the running configuration. A system reboot will be required to load the rules into the running configuration.

**System call structure**

For performance (`man 7 audit.rules`) reasons it is preferable to have all the system calls on one line. However, your configuration may have them on one line each or some other combination. This is important to understand for both the auditing and remediation sections as the examples given are optimized for performance as per the man page.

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

*PDF pages 839-841*

> **Derived for automation** (not CIS text): 4 audit rules; STIG RHEL-08-030171

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Monitor scope changes for system administrators. If the system has been properly configured to force system administrators to log in as themselves first and then use the `sudo` command to execute privileged commands, it is possible to monitor changes in scope. The file `/etc/sudoers`, or files in `/etc/sudoers.d`, will be written to when the file(s) or related attributes have changed. The audit records will be tagged with the identifier "scope".

#### Rationale

Changes in the `/etc/sudoers` and `/etc/sudoers.d` files can indicate that an unauthorized change has been made to the scope of system administrator activity.

Satisfies: SRG-OS-000062-GPOS-00031, SRG-OS-000004-GPOS-00004, SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000304-GPOS-00121, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000470-GPOS-00214, SRG-OS-000471-GPOS-00215, SRG-OS-000239-GPOS-00089, SRG-OS-000240-GPOS-00090, SRG-OS-000241-GPOS-00091, SRG-OS-000303-GPOS-00120, SRG-OS-000304-GPOS-00121, CCI-002884, SRG-OS-000466-GPOS-00210, SRG-OS-000476-GPOS-00221

#### Audit

**Note:** The `-w` option e.g. `-w /etc/sudoers -p wa -k scope` is deprecated and the rule should be updated in accordance with the Remediation Procedure

1. Run the following command to verify a rule exists in the running configuration:

```
# auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/sudoers'
```

Verify output includes:

```
-a always,exit -F path=/etc/sudoers -F perm=wa
-a always,exit -F dir=/etc/sudoers.d -F perm=wa
```

2. Run the following command to verify a rule exists in a rules file:

```
# grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/sudoers' /etc/audit/rules.d/*.rules
```

Example output:

```
/etc/audit/rules.d/50-scope.rules:-a always,exit -F arch=b64 -F path=/etc/sudoers -F perm=wa -k scope
/etc/audit/rules.d/50-scope.rules:-a always,exit -F arch=b64 -F dir=/etc/sudoers.d -F perm=wa -k scope
```

#### Remediation

**Note:**

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

- For best performance, the `arch` field should be supplied in the rule. The individual permissions will cause the selection of specific system calls that use that kind of access. Not supplying the `arch` will cause the selection of all system calls which will affect performance as all system calls will be evaluated.

1. Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor scope changes for system administrators.

Example:

```
# printf '%s\n' "
-a always,exit -F arch=b64 -F path=/etc/sudoers -F perm=wa -k scope
-a always,exit -F arch=b64 -F dir=/etc/sudoers.d -F perm=wa -k scope
" >> /etc/audit/rules.d/50-scope.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### References

1. GRID: NIX-00000330

2. NIST SP 800-53 :: AU-12 a

3. NIST SP 800-53A :: AU-12.1 (ii)

4. STIG ID: RHEL-08-030171 | RULE ID: SV-230409r627750 | CAT II

5. STIG ID: RHEL-08-030172 | RULE ID: SV-230410r627750 | CAT II

6. STIG ID: RHEL-09-654215 | RULE ID: SV-258217r1045436 | CAT II

7. STIG ID: RHEL-09-654220 | RULE ID: SV-258218r1045439 | CAT II

8. STIG ID: ALMA-09-004970 | RULE ID: SV-269129r1050011 | CAT II

9. STIG ID: ALMA-09-006070 | RULE ID: SV-269135r1050017 | CAT II

10. STIG ID: UBTU-22-654220 | RULE ID: SV-260646r991575 | CAT II

11. STIG ID: UBTU-22-654225 | RULE ID: SV-260647r991575 | CAT II

12. STIG ID: UBTU-24-900510 | RULE ID: SV-270807r1066910 | CAT II

13. STIG ID: UBTU-24-900520 | RULE ID: SV-270808r1067100 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 4.8 Log and Alert on Changes to Administrative Group Membership<br>Configure systems to issue a log entry and alert when an account is added to or removed from any group assigned administrative privileges. |  | ● | ● |

<a id="rec-6-2-3-2"></a>

### 6.2.3.2 Ensure actions as another user are always logged (Automated)

*PDF pages 842-844*

> **Derived for automation** (not CIS text): 4 audit rules; STIG RHEL-08-030000

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

`sudo` provides users with temporary elevated privileges to perform operations, either as the superuser or another user.

#### Rationale

Creating an audit log of users with temporary elevated privileges and the operation(s) they performed is essential to reporting. Administrators will want to correlate the events written to the audit trail with the records written to `sudo`'s logfile to verify if unauthorized commands have been executed.

Satisfies: SRG-OS-000326-GPOS-00126, SRG-OS-000327-GPOS-00127

#### Audit

**Note:**

- The deprecated `-w` format which allows for backwards compatibility at the expense of system performance is in a "passing" state. However, it is recommended to update the rule in accordance with the Remediation Procedure as the `-w` will soon be unsupported.

1. Run the following command to verify a rule exists in the running configuration:

```
# auditctl -l | grep execve
```

Verify the output includes:

```
-a always,exit -F arch=b64 -S execve,execveat -C uid!=euid -F auid!=-1 -F key=user_emulation
-a always,exit -F arch=b32 -S execve,execveat -C uid!=euid -F auid!=-1 -F key=user_emulation
```

2. Run the following command to verify a rule exists in a rules file:

```
# grep -Ps -- 'execve' /etc/audit/rules.d/*.rules
```

Example output:

```
/etc/audit/rules.d/50-user_emulation.rules:-a always,exit -F arch=b32 -C euid!=uid -F auid!=unset -S execve -k user_emulation /etc/audit/rules.d/50-user_emulation.rules:-a always,exit -F arch=b64 -C euid!=uid -F auid!=unset -S execve -k user_emulation
```

#### Remediation

**Note:**

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

- For best performance, the `arch` field should be supplied in the rule. The individual permissions will cause the selection of specific system calls that use that kind of access. Not supplying the `arch` will cause the selection of all system calls which will affect performance as all system calls will be evaluated

1. Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor elevated privileges.

Example:

```
# printf "
-a always,exit -F arch=b32 -C euid!=uid -F auid!=unset -S execve,execveat -k user_emulation
-a always,exit -F arch=b64 -C euid!=uid -F auid!=unset -S execve,execveat -k user_emulation
" >> /etc/audit/rules.d/50-user_emulation.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### References

1. GRID: NIX-00000286

2. NIST SP 800-53 Revision 5 :: AC-6 (8)

3. https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/considerations_in_adopting_rhel_10/architectures

4. STIG ID: RHEL-08-030000 | RULE ID: SV-230386r854037 | CAT II

5. STIG ID: RHEL-09-654010 | RULE ID: SV-258176r1045313 | CAT II

6. STIG ID: ALMA-09-007280 | RULE ID: SV-269146r1050028 | CAT II

7. STIG ID: UBTU-22-654230 | RULE ID: SV-260648r958730 | CAT II

8. STIG ID: UBTU-24-200580 | RULE ID: SV-270689r1066556 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 4.9 Log and Alert on Unsuccessful Administrative Account Login<br>Configure systems to issue a log entry and alert on unsuccessful logins to an administrative account. |  | ● | ● |

#### Additional Information

**Potential reboot required**

If the auditing configuration is locked (`-e 2`), then `augenrules` will not warn in any way that rules could not be loaded into the running configuration. A system reboot will be required to load the rules into the running configuration.

**System call structure**

For performance (`man 7 audit.rules`) reasons it is preferable to have all the system calls on one line. However, your configuration may have them on one line each or some other combination. This is important to understand for both the auditing and remediation sections as the examples given are optimized for performance as per the man page.

<a id="rec-6-2-3-3"></a>

### 6.2.3.3 Ensure events that modify the sudo log file are collected (Automated)

*PDF pages 845-847*

> **Derived for automation** (not CIS text): 2 audit rules; STIG UBTU-22-654235

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Monitor the `sudo` log file. If the system has been properly configured to disable the use of the `su` command and force all administrators to have to log in first and then use `sudo` to execute privileged commands, then all administrator commands will be logged to `/var/log/sudo.log` . Any time a command is executed, an audit event will be triggered as the `/var/log/sudo.log` file will be opened for write and the executed administration command will be written to the log.

#### Rationale

Changes in `/var/log/sudo.log` indicate that an administrator has executed a command or the log file itself has been tampered with. Administrators will want to correlate the events written to the audit trail with the records written to `/var/log/sudo.log` to verify if unauthorized commands have been executed.

#### Audit

**Note:**

- This recommendation requires that the sudo logfile is configured. For additional information see guidance provided in the recommendation "Ensure sudo log file exists"

1. Run the following command to verify that sudo has a custom log file configured:

```
# grep -rPsi "^\h*Defaults\h+([^#]+,\h*)?logfile\h*=\h*(\"|\')?\H+(\"|\')?(,\h*\H+\h*)*\h*(#.*)?$" /etc/sudoers*
```

Example output:

```
Defaults logfile="/var/log/sudo.log"
```

2. Run the following command to verify a rule exists in the running configuration:

```
# auditctl -l | grep -Ps -- 'sudo.log'
```

Verify the output includes:

```
-a always,exit -F path=/var/log/sudo.log -F perm=wa
```

3. Run the following command to verify a rule exists in a rules file:

```
# grep -Ps -- 'sudo.log' /etc/audit/rules.d/*.rules
```

Example output:

```
/etc/audit/rules.d/50-sudo.rules: -a always,exit -F arch=b64 -F path=/var/log/sudo.log -F perm=wa -k sudo_log_file
```

#### Remediation

**Note:**

- This recommendation requires that the `sudo` logfile is configured. For additional information see guidance provided in the recommendation "Ensure sudo log file exists".

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

- For best performance, the `arch` field should be supplied in the rule. The individual permissions will cause the selection of specific system calls that use that kind of access. Not supplying the `arch` will cause the selection of all system calls which will affect performance as all system calls will be evaluated.

1. Edit the file `/etc/sudoers` or a file in `/etc/sudoers.d/` with `visudo -f <PATH` `TO FILE>` and add the following line:

```
Defaults logfile="<PATH TO CUSTOM LOG FILE>"
```

Example:

```
Defaults logfile="/var/log/sudo.log"
```

2. Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor events that modify the sudo log file.

Example:

```
# printf "
-a always,exit -F arch=b64 -F path=/var/log/sudo.log -F perm=wa -k sudo_log_file
" >> /etc/audit/rules.d/50-sudo.rules
```

**Note**: `path=` should be set to the same sudo log file location as configured above in step 1.

3. Merge and load the rules into active configuration:

```
# augenrules --load
```

4. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### References

1. GRID: NIX-00000320

2. STIG ID: UBTU-22-654235 | RULE ID: SV-260649r986298 | CAT II

3. STIG ID: UBTU-24-500010 | RULE ID: SV-270740r1066709 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 4.9 Log and Alert on Unsuccessful Administrative Account Login<br>Configure systems to issue a log entry and alert on unsuccessful logins to an administrative account. |  | ● | ● |

<a id="rec-6-2-3-4"></a>

### 6.2.3.4 Ensure events that modify date and time information are collected (Automated)

*PDF pages 848-850*

> **Derived for automation** (not CIS text): 6 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Capture events where the system date and/or time has been modified. The parameters in this section are set to determine if the;

- `adjtimex` - tune kernel clock

- `settimeofday` - set time using `timeval` and `timezone` structures

- `stime` - using seconds since 1/1/1970

- `clock_settime` - allows for the setting of several internal clocks and timers

system calls have been executed. Further, ensure to write an audit record to the configured audit log file upon exit, tagging the records with a unique identifier such as "time-change".

#### Rationale

Unexpected changes in system date and/or time could be a sign of malicious activity on the system.

#### Audit

**Note:** The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

Run the following command to verify a rule exits in the running configuration:

1a. Verify a rule exists for `adjtimex`, `settimeofday`, `clock_settime` in the running configuration:

```
# auditctl -l | grep -Ps -- '(adjtimex|settimeofday|clock_settime)'
```

Verify output of matches:

```
-a always,exit -S adjtimex,settimeofday
-a always,exit -S clock_settime -F a0=0x0
```

1b. verify a rule for `time-change` exists in the running configuration:

```
# auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/localtime'
```

Verify the output matches:

```
-a always,exit -F path=/etc/localtime -F perm=wa
```

Run the following command to verify a rule exists in a rules file:

2a. Run the following command to verify a rule exists for `adjtimex`, `settimeofday`, `clock_settime` in a rules file:

```
# grep -Ps -- '(adjtimex|settimeofday|clock_settime)' /etc/audit/rules.d/*.rules
```

Example output:

```
/etc/audit/rules.d/50-time-change.rules:-a always,exit -F arch=b64 -S adjtimex,settimeofday -k time-change /etc/audit/rules.d/50-time-change.rules:-a always,exit -F arch=b64 -S clock_settime -F a0=0x0 -k time-change
```

2b. Run the following command to verify a rule exists for `/etc/localtime` in a rules file:

```
# grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/localtime' /etc/audit/rules.d/*.rules
```

Example output:

```
/etc/audit/rules.d/50-time-change.rules:-a always,exit -F arch=b64 -F path=/etc/localtime -F perm=wa -k localtime-change
```

#### Remediation

**Note:**

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

- For best performance, the `arch` field should be supplied in the rule. The individual permissions will cause the selection of specific system calls that use that kind of access. Not supplying the `arch` will cause the selection of all system calls which will affect performance as all system calls will be evaluated.

Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor events that modify date and time information.

1a. Create a rule for `adjtimex`, `settimeofday`, `clock_settime`:

Example

```
# printf "
-a always,exit -F arch=b64 -S adjtimex,settimeofday -k time-change
-a always,exit -F arch=b64 -S clock_settime -F a0=0x0 -k time-change
" >> /etc/audit/rules.d/50-time-change.rules
```

1b. Create a rule for `/etc/localtime`:

Example

```
# printf "
-a always,exit -F arch=b64 -F path=/etc/localtime -F perm=wa -k localtime-change
" >> /etc/audit/rules.d/50-local-time-change.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### References

1. GRID: NIX-00000318

2. NIST SP 800-53 Rev. 5: AU-3, CM-6

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |

<a id="rec-6-2-3-5"></a>

### 6.2.3.5 Ensure events that modify sethostname and setdomainname are collected (Automated)

*PDF pages 851-853*

> **Derived for automation** (not CIS text): 3 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Record changes to network environment files or system calls. The below parameters monitors the following system calls, and write an audit event on system call exit:

- `sethostname` - set the systems host name

- `setdomainname` - set the systems domain name

#### Rationale

Monitoring `sethostname` and `setdomainname` will identify potential unauthorized changes to host and domain name of a system. The changing of these names could potentially break security parameters that are set based on those names.

#### Audit

**Note:**

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

1. Run the following command to verify a rule exists in the running configuration:

```
# auditctl -l | grep -Ps -- 'sethostname|setdomainname'
```

Verify the output matches:

```
-a always,exit -S sethostname,setdomainname
```

2. Run the following command to verify a rule exists in a rules file:

```
# grep -Ps -- 'sethostname|setdomainname' /etc/audit/rules.d/*.rules
```

Example output:

```
/etc/audit/rules.d/50-system_locale.rules:-a always,exit -F arch=b32 -S sethostname,setdomainname -k system-locale /etc/audit/rules.d/50-system_locale.rules:-a always,exit -F arch=b64 -S sethostname,setdomainname -k system-locale
```

#### Remediation

**Note:**

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

- For best performance, the `arch` field should be supplied in the rule. The individual permissions will cause the selection of specific system calls that use that kind of access. Not supplying the `arch` will cause the selection of all system calls which will affect performance as all system calls will be evaluated.

1. Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor events that modify the system's network environment.

Example:

```
# printf "
-a always,exit -F arch=b32 -S sethostname,setdomainname -k system-locale
-a always,exit -F arch=b64 -S sethostname,setdomainname -k system-locale
" >> /etc/audit/rules.d/50-system_locale.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### References

1. GRID: NIX-00000319

2. NIST SP 800-53 Rev. 5: AU-3, CM-6

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |

<a id="rec-6-2-3-6"></a>

### 6.2.3.6 Ensure events that modify /etc/issue and /etc/issue.net are collected (Automated)

*PDF pages 854-855*

> **Derived for automation** (not CIS text): 4 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Record changes to network environment files or system calls. The files being monitored are:

- `/etc/issue` and `/etc/issue.net` - messages displayed pre-login

#### Rationale

Monitoring `/etc/issue` and `/etc/issue.net` is important, as intruders could put disinformation into those files and trick users into providing information to the intruder.

#### Audit

**Note:** The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

1. Run the following command to verify a rule exists in the running configuration:

```
# auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/issue'
```

Verify the output includes:

```
-a always,exit -F path=/etc/issue -F perm=wa
-a always,exit -F path=/etc/issue.net -F perm=wa
```

2. Run the following command to verify a rule exists in a rules file:

```
# grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/issue' /etc/audit/rules.d/*.rules
```

Example output:

```
/etc/audit/rules.d/50-etc_issue_system_locale.rules:-a always,exit -F arch=b64 -F path=/etc/issue -F perm=wa -k system-locale /etc/audit/rules.d/50-etc_issue_system_locale.rules:-a always,exit -F arch=b64 -F path=/etc/issue.net -F perm=wa -k system-locale
```

#### Remediation

**Note:**

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

- For best performance, the `arch` field should be supplied in the rule. The individual permissions will cause the selection of specific system calls that use that kind of access. Not supplying the `arch` will cause the selection of all system calls which will affect performance as all system calls will be evaluated.

1. Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor events that modify the system's network environment.

Example:

```
# printf "
-a always,exit -F arch=b64 -F path=/etc/issue -F perm=wa -k system-locale
-a always,exit -F arch=b64 -F path=/etc/issue.net -F perm=wa -k system-locale " >> /etc/audit/rules.d/50-etc_issue_system_locale.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### References

1. GRID: NIX-00000310

2. NIST SP 800-53 Rev. 5: AU-3, CM-6

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |

<a id="rec-6-2-3-7"></a>

### 6.2.3.7 Ensure events that modify /etc/hosts and /etc/hostname are collected (Automated)

*PDF pages 856-857*

> **Derived for automation** (not CIS text): 4 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Record changes to network environment files or system calls. The files being monitored are:

- `/etc/hosts` - file containing host names and associated IP addresses

- `/etc/hostname` - file contains the system's host name

#### Rationale

The `/etc/hosts` file is monitored for changes that can indicate an unauthorized intruder is trying to change machine associations with IP addresses and trick users and processes into connecting to unintended machines.

#### Audit

**Note:** The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

1. Run the following command to verify a rule exists in the running configuration:

```
# auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/host'
```

Verify the output includes:

```
-a always,exit -F path=/etc/hosts -F perm=wa
-a always,exit -F path=/etc/hostname -F perm=wa
```

2. Run the following command to verify a rule exists in a rules file:

```
# grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/host' /etc/audit/rules.d/*.rules
```

Example output:

```
/etc/audit/rules.d/50-etc_host_system_locale.rules:-a always,exit -F arch=b64 -F path=/etc/hosts -F perm=wa -k system-locale /etc/audit/rules.d/50-etc_host_system_locale.rules:-a always,exit -F arch=b64 -F path=/etc/hostname -F perm=wa -k system-locale
```

#### Remediation

**Note:**

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

- For best performance, the `arch` field should be supplied in the rule. The individual permissions will cause the selection of specific system calls that use that kind of access. Not supplying the `arch` will cause the selection of all system calls which will affect performance as all system calls will be evaluated.

1. Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor events that modify the system's network environment.

Example:

```
# printf "
-a always,exit -F arch=b64 -F path=/etc/hosts -F perm=wa -k system-locale
-a always,exit -F arch=b64 -F path=/etc/hostname -F perm=wa -k system-locale " >> /etc/audit/rules.d/50-etc_host_system_locale.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### References

1. GRID: NIX-00000309

2. NIST SP 800-53 Rev. 5: AU-3, CM-6

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |

<a id="rec-6-2-3-8"></a>

### 6.2.3.8 Ensure events that modify the system's network environment are collected (Automated)

*PDF pages 858-860*

> **Derived for automation** (not CIS text): 6 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Record changes to network environment files or system calls. The files being monitored are:

- `/etc/network/interfaces` - This file describes the network interfaces available on your

system # and how to activate them.

- `/etc/network/interfaces.d/` - directory containing network interface scripts and configurations files

- `/etc/netplan/` - central location for YAML networking configurations files

#### Rationale

Monitoring the systems network environment is important as it can show if network interfaces or scripts are being modified in a way that can lead to the machine becoming unavailable or compromised. All audit records should have a relevant tag associated with them.

#### Audit

1. Run the following command to verify a rule exists in the running configuration:

```
# auditctl -l | grep -Ps -- '\/etc/net'
```

Verify the output includes:

```
-a always,exit -F path=/etc/network/interfaces -F perm=wa
-a always,exit -F dir=/etc/network/interfaces.d -F perm=wa
-a always,exit -F dir=/etc/netplan/ -F perm=wa
```

2. Run the following command to verify a rule exists in a rules file:

```
# grep -Ps -- '\/etc/net' /etc/audit/rules.d/*.rules
```

Example output:

```
/etc/audit/rules.d/50-etc_sysconfig_system_locale.rules:-a always,exit -F arch=b64 -F path=/etc/network/interfaces -F perm=wa -k system-locale /etc/audit/rules.d/50-etc_sysconfig_system_locale.rules:-a always,exit -F arch=b64 -F dir=/etc/network/interfaces.d -F perm=wa -k system-locale /etc/audit/rules.d/50-etc_sysconfig_system_locale.rules:-a always,exit -F arch=b64 -F dir=/etc/netplan/ -F perm=wa -k system-locale
```

**Note:** If the directory does not exist by default, this is considered a passing state. Artifacts contain existence checks within the sce.

#### Remediation

**Note:**

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

- For best performance, the `arch` field should be supplied in the rule. The individual permissions will cause the selection of specific system calls that use that kind of access. Not supplying the `arch` will cause the selection of all system calls which will affect performance as all system calls will be evaluated.

1. Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor events that modify the system's network environment.

Example:

```
# printf "
-a always,exit -F arch=b64 -F path=/etc/network/interfaces -F perm=wa -k system-locale
-a always,exit -F arch=b64 -F dir=/etc/network/interfaces.d -F perm=wa -k system-locale
-a always,exit -F arch=b64 -F dir=/etc/netplan/ -F perm=wa -k system-locale
" >> /etc/audit/rules.d/50-etc_sysconfig_system_locale.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### References

1. GRID: NIX-00000322

2. NIST SP 800-53 Rev. 5: AU-3, CM-6

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |

<a id="rec-6-2-3-9"></a>

### 6.2.3.9 Ensure events that modify /etc/NetworkManager directory are collected (Automated)

*PDF pages 861-863*

> **Derived for automation** (not CIS text): 2 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Record changes to network environment files or system calls. The files being monitored are:

- `/etc/NetworkManager/` - directory contains configuration files and settings used by the `NetworkManager`

#### Rationale

Monitoring the `/etc/NetworkManager/` directory will identify potential unauthorized changes to network configuration files.

#### Audit

**Note:** The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

1. Run the following command to verify a rule exists in the running configuration:

```
# auditctl -l | grep -Ps -- '\/etc/NetworkManager'
```

Verify the output includes:

```
-a always,exit -F dir=/etc/NetworkManager/ -F perm=wa
```

2. Run the following command to verify a rule exists in a rules file:

```
# grep -Ps -- '\/etc\/NetworkManager' /etc/audit/rules.d/*.rules
```

Example output:

```
/etc/audit/rules.d/50-etc_NetworkManager_system_locale.rules:-a always,exit -F arch=b64 -F dir=/etc/NetworkManager/ -F perm=wa -k system-locale
```

**Note:** NetworkManager is not installed by default on Debian 13, this is considered a **PASSING** state. The artifact sce contain existence checks.

#### Remediation

**Note:**

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

- For best performance, the `arch` field should be supplied in the rule. The individual permissions will cause the selection of specific system calls that use that kind of access. Not supplying the `arch` will cause the selection of all system calls which will affect performance as all system calls will be evaluated.

1. Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor events that modify the system's network environment.

Example:

```
# printf "
-a always,exit -F arch=b64 -F dir=/etc/NetworkManager/ -F perm=wa -k system-locale
" >> /etc/audit/rules.d/50-etc_NetworkManager_system_locale.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### References

1. GRID: NIX-00000311

2. NIST SP 800-53 Rev. 5: AU-3, CM-6

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |

#### Additional Information

Ticket #27388: Remove -S all from file-watching audit rules (-F perm= present). Redundant flag is a local DoS attack surface. Adds rationale note.

<a id="rec-6-2-3-10"></a>

### 6.2.3.10 Ensure use of privileged commands are collected (Automated)

*PDF pages 864-867*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Monitor privileged programs, those that have the `setuid` and/or `setgid` bit set on execution, to determine if unprivileged users are running these commands.

#### Rationale

Execution of privileged commands by non-privileged users could be an indication of someone trying to gain unauthorized access to the system.

#### Impact

Both the audit and remediation section of this recommendation will traverse all mounted file systems that is not mounted with either `noexec` or `nosuid` mount options. If there are large file systems without these mount options, **such traversal will be significantly** **detrimental to the performance of the system.**

Before running either the audit or remediation section, inspect the output of the following command to determine exactly which file systems will be traversed:

```
# findmnt -n -l -k -it $(awk '/nodev/ { print $2 }' /proc/filesystems | paste -sd,) | grep -Pv "noexec|nosuid"
```

To exclude a particular file system due to adverse performance impacts, update the audit and remediation sections by adding a sufficiently unique string to the `grep` statement. The above command can be used to test the modified exclusions.

#### Audit

**On disk configuration**

Run the following script to check on disk rules:

```
#!/usr/bin/env bash

{
   for PARTITION in $(findmnt -n -l -k -it $(awk '/nodev/ { print $2 }' /proc/filesystems | paste -sd,) | grep -Pv "noexec|nosuid" | awk '{print $1}'); do
      for PRIVILEGED in $(find "${PARTITION}" -xdev -perm /6000 -type f); do
         grep -qr "${PRIVILEGED}" /etc/audit/rules.d && printf "OK: '${PRIVILEGED}' found in auditing rules.\n" || printf "Warning: '${PRIVILEGED}' not found in on disk configuration.\n"
      done
   done
}
```

Verify that all output is `OK`.

**Running configuration**

Run the following script to check loaded rules:

```
#!/usr/bin/env bash

{
   RUNNING=$(auditctl -l)
   [ -n "${RUNNING}" ] && for PARTITION in $(findmnt -n -l -k -it $(awk '/nodev/ { print $2 }' /proc/filesystems | paste -sd,) | grep -Pv "noexec|nosuid" | awk '{print $1}'); do
      for PRIVILEGED in $(find "${PARTITION}" -xdev -perm /6000 -type f); do
         printf -- "${RUNNING}" | grep -q "${PRIVILEGED}" && printf "OK: '${PRIVILEGED}' found in auditing rules.\n" || printf "Warning: '${PRIVILEGED}' not found in running configuration.\n"
      done
   done \
   || printf "ERROR: Variable 'RUNNING' is unset.\n"
}
```

Verify that all output is `OK`.

**Special mount points**

If there are any special mount points that are not visible by default from `findmnt` as per the above audit, said file systems would have to be manually audited.

#### Remediation

Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor the use of privileged commands.

Example script:

```
#!/usr/bin/env bash

{
  UID_MIN=$(awk '/^\s*UID_MIN/{print $2}' /etc/login.defs)
  AUDIT_RULE_FILE="/etc/audit/rules.d/50-privileged.rules"
  NEW_DATA=()
  for PARTITION in $(findmnt -n -l -k -it $(awk '/nodev/ { print $2 }' /proc/filesystems | paste -sd,) | grep -Pv "noexec|nosuid" | awk '{print $1}'); do
    readarray -t DATA < <(find "${PARTITION}" -xdev -perm /6000 -type f | awk -v UID_MIN=${UID_MIN} '{print "-a always,exit -F arch=b64 -S all -F path=" $1 " -F perm=x -F auid>="UID_MIN" -F auid!=unset -k privileged" }')
      for ENTRY in "${DATA[@]}"; do
        NEW_DATA+=("${ENTRY}")
      done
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

#### References

1. GRID: NIX-00000346

2. NIST SP 800-53 Rev. 5: AU-3, AU-3(1)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

**Potential reboot required**

If the auditing configuration is locked (`-e 2`), then `augenrules` will not warn in any way that rules could not be loaded into the running configuration. A system reboot will be required to load the rules into the running configuration.

**System call structure**

For performance (`man 7 audit.rules`) reasons it is preferable to have all the system calls on one line. However, your configuration may have them on one line each or some other combination. This is important to understand for both the auditing and remediation sections as the examples given are optimized for performance as per the man page.

<a id="rec-6-2-3-11"></a>

### 6.2.3.11 Ensure unsuccessful file access attempts are collected (Automated)

*PDF pages 868-871*

> **Derived for automation** (not CIS text): 4 audit rules; STIG RHEL-08-030420

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Monitor for unsuccessful attempts to access files. The following parameters are associated with system calls that control files:

- creation - `creat`

- opening - `open` , `openat`

- truncation - `truncate` , `ftruncate`

An audit log record will only be written if all of the following criteria is met for the user when trying to access a file:

- a non-privileged user (``auid>=``UID_MIN``)

- is not a Daemon event (``auid=``4294967295/unset/-1``)

- if the system call returned `EACCES` (permission denied) or EPERM (some other permanent error associated with the specific system call)

#### Rationale

Failed attempts to open, create or truncate files could be an indication that an individual or process is trying to gain unauthorized access to the system.

Satisfies: SRG-OS-000062-GPOS-00031, SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215, SRG-OS-000064-GPOS-00033

#### Audit

**Note:** The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

1. Run the following command to verify `UID_MIN` is set in `/etc/login.defs`

```
# awk '/^\s*UID_MIN/{print $2}' /etc/login.defs
```

Example output:

```
1000
```

2. Run the following command to verify a rule exists in the running configuration:

```
# auditctl -l | grep -Ps -- '(EACCES|EPERM)'
```

Verify the output matches:

```
-a always,exit -S creat,open,openat,truncate,ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=unset
-a always,exit -S creat,open,openat,truncate,ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=unset
```

3. Run the following command to verify a rule exists in a rules file:

```
# grep -Ps -- '(EACCES|EPERM)' /etc/audit/rules.d/*.rules
```

Example output:

```
/etc/audit/rules.d/50-access.rules:-a always,exit -F arch=b32 -S creat,open,openat,truncate,ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=unset -k access
/etc/audit/rules.d/50-access.rules:-a always,exit -F arch=b32 -S creat,open,openat,truncate,ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=unset -k access
/etc/audit/rules.d/50-access.rules:-a always,exit -F arch=b64 -S creat,open,openat,truncate,ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=unset -k access
/etc/audit/rules.d/50-access.rules:-a always,exit -F arch=b64 -S creat,open,openat,truncate,ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=unset -k access
```

#### Remediation

**Note:** The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

1. Edit the `/etc/login.defs` file and create or add the `UID_MIN` setting.

Example

```
UID_MIN 1000
```

2. Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor unsuccessful file access attempts.

Example:

```
# printf "
/etc/audit/rules.d/50-access.rules:-a always,exit -F arch=b32 -S creat,open,openat,truncate,ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=unset -k access
/etc/audit/rules.d/50-access.rules:-a always,exit -F arch=b32 -S creat,open,openat,truncate,ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=unset -k access
-a always,exit -F arch=b64 -S creat,open,openat,truncate,ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=unset -k access
-a always,exit -F arch=b64 -S creat,open,openat,truncate,ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=unset -k access
" >> /etc/audit/rules.d/50-access.rules
```

**Note**: The `auid>=` value should be set to the same value as `UID_MIN` value in `/etc/login.defs`.

3. Merge and load the rules into active configuration:

```
# augenrules --load
```

4. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### References

1. GRID: NIX-00000345

2. NIST SP 800-53 :: AU-12 a

3. NIST SP 800-53A :: AU-12.1 (ii)

4. STIG ID: RHEL-08-030420 | RULE ID: SV-230449r810455 | CAT II

5. STIG ID: RHEL-09-654070 | RULE ID: SV-258188r1045349 | CAT II

6. STIG ID: ALMA-09-048090 | RULE ID: SV-269475r1050358 | CAT II

7. STIG ID: UBTU-22-654165 | RULE ID: SV-260635r958446 | CAT II

8. STIG ID: UBTU-24-900160 | RULE ID: SV-270787r1068378 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 14.9 Enforce Detail Logging for Access or Changes to Sensitive Data<br>Enforce detailed audit logging for access to sensitive data or changes to sensitive data (utilizing tools such as File Integrity Monitoring or Security Information and Event Monitoring). |  |  | ● |

#### Additional Information

**Potential reboot required**

If the auditing configuration is locked (`-e 2`), then `augenrules` will not warn in any way that rules could not be loaded into the running configuration. A system reboot will be required to load the rules into the running configuration.

**System call structure**

For performance (`man 7 audit.rules`) reasons it is preferable to have all the system calls on one line. However, your configuration may have them on one line each or some other combination. This is important to understand for both the auditing and remediation sections as the examples given are optimized for performance as per the man page.

<a id="rec-6-2-3-12"></a>

### 6.2.3.12 Ensure events that modify /etc/group information are collected (Automated)

*PDF pages 872-874*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-08-030170

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Record events affecting the modification of user or group information, including that of passwords and old passwords if in use.

- `/etc/group` - system groups

#### Rationale

Unexpected changes to these files could be an indication that the system has been compromised and that an unauthorized user is attempting to hide their activities or compromise additional accounts.

Satisfies: SRG-OS-000062-GPOS-00031, SRG-OS-000004-GPOS-00004, SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000304-GPOS-00121, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000470-GPOS-00214, SRG-OS-000471-GPOS-00215, SRG-OS-000239-GPOS-00089, SRG-OS-000240-GPOS-00090, SRG-OS-000241-GPOS-00091, SRG-OS-000303-GPOS-00120, SRG-OS-000304-GPOS-00121, SRG-OS-000476-GPOS-00221

#### Audit

**Note:** The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

1. Run the following command to verify a rule exists in the running configuration:

```
# auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/group'
```

Verify the output includes:

```
-a always,exit -F path=/etc/group -F perm=wa
```

2. Run the following command to verify a rule exists in a rules file:

```
# grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/group' /etc/audit/rules.d/*.rules
```

Example output:

```
/etc/audit/rules.d/50-identity.rules:-a always,exit -F arch=b64 -F path=/etc/group -F perm=wa -k identity
```

#### Remediation

**Note:**

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

- For best performance, the `arch` field should be supplied in the rule. The individual permissions will cause the selection of specific system calls that use that kind of access. Not supplying the `arch` will cause the selection of all system calls which will affect performance as all system calls will be evaluated.

1. Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor events that modify user/group information.

Example:

```
# printf "
-a always,exit -F arch=b64 -F path=/etc/group -F perm=wa -k identity
" >> /etc/audit/rules.d/50-identity.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### References

1. GRID: NIX-00000308

2. https://manpages.debian.org/bookworm/manpages/nsswitch.conf.5.en.html

3. https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/6/html/managing_smart_cards/pam_configuration_files

4. NIST SP 800-53 :: AU-12 a

5. NIST SP 800-53A :: AU-12.1 (ii)

6. STIG ID: RHEL-08-030170 | RULE ID: SV-230408r1017214 | CAT II

7. STIG ID: RHEL-09-654225 | RULE ID: SV-258227r1014992 | CAT II

8. STIG ID: ALMA-09-005080 | RULE ID: SV-269129r1050011 | CAT II

9. STIG ID: UBTU-22-654130 | RULE ID: SV-260628r958368 | CAT II

10. STIG ID: UBTU-24-200290 | RULE ID: SV-270685r1066544 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 4.8 Log and Alert on Changes to Administrative Group Membership<br>Configure systems to issue a log entry and alert when an account is added to or removed from any group assigned administrative privileges. |  | ● | ● |

<a id="rec-6-2-3-13"></a>

### 6.2.3.13 Ensure events that modify /etc/passwd information are collected (Automated)

*PDF pages 875-877*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-08-030150

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Record events affecting the modification of user or group information, including that of passwords and old passwords if in use.

- `/etc/passwd` - system users

#### Rationale

Unexpected changes to these files could be an indication that the system has been compromised and that an unauthorized user is attempting to hide their activities or compromise additional accounts.

Satisfies: SRG-OS-000062-GPOS-00031, SRG-OS-000004-GPOS-00004, SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000304-GPOS-00121, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000470-GPOS-00214, SRG-OS-000471-GPOS-00215, SRG-OS-000239-GPOS-00089, SRG-OS-000240-GPOS-00090, SRG-OS-000241-GPOS-00091, SRG-OS-000303-GPOS-00120, SRG-OS-000304-GPOS-00121, SRG-OS-000476-GPOS-00221

#### Audit

**Note:** The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

1. Run the following command to verify a rule exists in the running configuration:

```
# auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/passwd'
```

Verify the output includes:

```
-a always,exit -F path=/etc/passwd -F perm=wa
```

2. Run the following command to verify a rule exists in a rules file:

```
# grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/passwd' /etc/audit/rules.d/*.rules
```

Example output:

```
/etc/audit/rules.d/50-identity.rules:-a always,exit -F arch=b64 -F path=/etc/passwd -F perm=wa -k identity
```

#### Remediation

**Note:**

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

- For best performance, the `arch` field should be supplied in the rule. The individual permissions will cause the selection of specific system calls that use that kind of access. Not supplying the `arch` will cause the selection of all system calls which will affect performance as all system calls will be evaluated.

1. Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor events that modify user/group information.

Example:

```
# printf "
-a always,exit -F arch=b64 -F path=/etc/passwd -F perm=wa -k identity
" >> /etc/audit/rules.d/50-identity.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### References

1. GRID: NIX-00000314

2. https://manpages.debian.org/bookworm/manpages/nsswitch.conf.5.en.html

3. https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/6/html/managing_smart_cards/pam_configuration_files

4. NIST SP 800-53 :: AU-12 a

5. NIST SP 800-53A :: AU-12.1 (ii)

6. STIG ID: RHEL-08-030150 | RULE ID: SV-230406r1017212 | CAT II

7. STIG ID: RHEL-09-654240 | RULE ID: SV-258230r958408 | CAT II

8. STIG ID: ALMA-09-005410 | RULE ID: SV-269133r1050015 | CAT II

9. STIG ID: UBTU-22-654145 | RULE ID:SV-260631r958368 | CAT II

10. STIG ID: UBTU-24-200280| RULE ID: SV-270684r1066541 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 4.8 Log and Alert on Changes to Administrative Group Membership<br>Configure systems to issue a log entry and alert when an account is added to or removed from any group assigned administrative privileges. |  | ● | ● |

<a id="rec-6-2-3-14"></a>

### 6.2.3.14 Ensure events that modify /etc/shadow and /etc/gshadow are collected (Automated)

*PDF pages 878-880*

> **Derived for automation** (not CIS text): 4 audit rules; STIG RHEL-08-030130

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Record events affecting the modification of user or group information, including that of passwords and old passwords if in use.

- `/etc/gshadow` - encrypted password for each group

- `/etc/shadow` - system user passwords

#### Rationale

Unexpected changes to these files could be an indication that the system has been compromised and that an unauthorized user is attempting to hide their activities or compromise additional accounts.

Satisfies: SRG-OS-000062-GPOS-00031, SRG-OS-000004-GPOS-00004, SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000304-GPOS-00121, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000470-GPOS-00214, SRG-OS-000471-GPOS-00215, SRG-OS-000239-GPOS-00089, SRG-OS-000240-GPOS-00090, SRG-OS-000241-GPOS-00091, SRG-OS-000303-GPOS-00120, SRG-OS-000304-GPOS-00121, SRG-OS-000476-GPOS-00221

#### Audit

**Note:** The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

1. Run the following command to verify a rule exists in the running configuration:

```
# auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*shadow'
```

Verify the output includes:

```
-a always,exit -F path=/etc/gshadow -F perm=wa
-a always,exit -F path=/etc/shadow -F perm=wa
```

2. Run the following command to verify a rule exists in a rules file:

```
# grep -Ps -- 'shadow' /etc/audit/rules.d/*.rules
```

Example output:

```
/etc/audit/rules.d/50-identity.rules:-a always,exit -F arch=b64 -F path=/etc/gshadow -F perm=wa -k identity /etc/audit/rules.d/50-identity.rules:-a always,exit -F arch=b64 -F path=/etc/shadow -F perm=wa -k identity
```

#### Remediation

**Note:**

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

- For best performance, the `arch` field should be supplied in the rule. The individual permissions will cause the selection of specific system calls that use that kind of access. Not supplying the `arch` will cause the selection of all system calls which will affect performance as all system calls will be evaluated.

1. Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor events that modify user/group information.

Example:

```
# printf "
-a always,exit -F arch=b64 -F path=/etc/gshadow -F perm=wa -k identity
-a always,exit -F arch=b64 -F path=/etc/shadow -F perm=wa -k identity
" >> /etc/audit/rules.d/50-identity.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### References

1. GRID: NIX-00000316

2. https://manpages.debian.org/bookworm/manpages/nsswitch.conf.5.en.html

3. https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/6/html/managing_smart_cards/pam_configuration_files

4. NIST SP 800-53 :: AU-12 a

5. NIST SP 800-53A :: AU-12.1 (ii)

6. STIG ID: RHEL-08-030130 | RULE ID: SV-230404r1017210 | CAT II

7. STIG ID: RHEL-09-654245 | RULE ID: SV-258231r1069375 | CAT II

8. STIG ID: ALMA-09-005960 | RULE ID: SV-269134r1050016 | CAT II

9. STIG ID: UBTU-22-654150 | RULE ID: SV-260632r958368 | CAT II

10. STIG ID: UBTU-24-200300 | RULE ID: SV-270686r1066547 | CAT II

11. STIG ID: RHEL-08-030160 | RULE ID: SV-230407r1017213 | CAT II

12. STIG ID: RHEL-09-654230 | RULE ID: SV-258228r991572 | CAT II

13. STIG ID: ALMA-09-005190 | RULE ID: SV-269131r1050013 | CAT II

14. STIG ID: UBTU-22-654135 | RULE ID: SV-260629r958368 | CAT II

15. STIG ID: UBTU-24-200310 | RULE ID: SV-270687r1066550 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 4.8 Log and Alert on Changes to Administrative Group Membership<br>Configure systems to issue a log entry and alert when an account is added to or removed from any group assigned administrative privileges. |  | ● | ● |

<a id="rec-6-2-3-15"></a>

### 6.2.3.15 Ensure events that modify /etc/security/opasswd are collected (Automated)

*PDF pages 881-883*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-08-030140

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Record events affecting the modification of user or group information, including that of passwords and old passwords if in use.

- `/etc/security/opasswd` - storage of old passwords if the relevant PAM module is in use

#### Rationale

Unexpected changes to these files could be an indication that the system has been compromised and that an unauthorized user is attempting to hide their activities or compromise additional accounts.

Satisfies: SRG-OS-000062-GPOS-00031, SRG-OS-000004-GPOS-00004, SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000304-GPOS-00121, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000470-GPOS-00214, SRG-OS-000471-GPOS-00215, SRG-OS-000239-GPOS-00089, SRG-OS-000240-GPOS-00090, SRG-OS-000241-GPOS-00091, SRG-OS-000303-GPOS-00120, SRG-OS-000304-GPOS-00121, SRG-OS-000476-GPOS-00221

#### Audit

**Note:** The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

1. Run the following command to verify a rule exists in the running configuration:

```
# auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/security\/opasswd'
```

Verify the output includes:

```
-a always,exit -F path=/etc/security/opasswd -F perm=wa
```

2. Run the following command to verify a rule exists in a rules file:

```
# grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/security\/opasswd' /etc/audit/rules.d/*.rules
```

Example output:

```
/etc/audit/rules.d/50-identity.rules:-a always,exit -F arch=b64 -F path=/etc/security/opasswd -F perm=wa -k identity
```

#### Remediation

**Note:**

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

- For best performance, the `arch` field should be supplied in the rule. The individual permissions will cause the selection of specific system calls that use that kind of access. Not supplying the `arch` will cause the selection of all system calls which will affect performance as all system calls will be evaluated.

1. Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor events that modify user/group information.

Example:

```
# printf "
-a always,exit -F arch=b64 -F path=/etc/security/opasswd -F perm=wa -k identity
" >> /etc/audit/rules.d/50-identity.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### References

1. GRID: NIX-00000315

2. https://manpages.debian.org/bookworm/manpages/nsswitch.conf.5.en.html

3. https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/6/html/managing_smart_cards/pam_configuration_files

4. NIST SP 800-53 :: AU-12 a

5. NIST SP 800-53A :: AU-12.1 (ii)

6. STIG ID: RHEL-08-030140| RULE ID: SV-230405r1017211 | CAT II

7. STIIG ID: RHEL-09-654235 | RULE ID: SV-258229r958434 | CAT II

8. STIG ID: ALMA-09-005300 | RULE ID: SV-269132r1050014 | CAT II

9. STIG ID: UBTU-22-654140 | RULE ID: SV-260630r958368 | CAT II

10. STIG ID: UBTU-24-200320 | RULE ID: SV-270688r1066553 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 4.8 Log and Alert on Changes to Administrative Group Membership<br>Configure systems to issue a log entry and alert when an account is added to or removed from any group assigned administrative privileges. |  | ● | ● |

<a id="rec-6-2-3-16"></a>

### 6.2.3.16 Ensure events that modify /etc/nsswitch.conf file are collected (Automated)

*PDF pages 884-886*

> **Derived for automation** (not CIS text): 2 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Record events affecting the modification of user or group information, including that of passwords and old passwords if in use.

- `/etc/nsswitch.conf` - file configures how the system uses various databases and name resolution mechanisms

#### Rationale

Unexpected changes to these files could be an indication that the system has been compromised and that an unauthorized user is attempting to hide their activities or compromise additional accounts.

Satisfies: SRG-OS-000062-GPOS-00031, SRG-OS-000004-GPOS-00004, SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000304-GPOS-00121, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000470-GPOS-00214, SRG-OS-000471-GPOS-00215, SRG-OS-000239-GPOS-00089, SRG-OS-000240-GPOS-00090, SRG-OS-000241-GPOS-00091, SRG-OS-000303-GPOS-00120, SRG-OS-000304-GPOS-00121, SRG-OS-000476-GPOS-00221

#### Audit

**Note:** The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

1. Run the following command to verify a rule exists in the running configuration:

```
# auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/nsswitch.conf'
```

Verify the output includes:

```
-a always,exit -F path=/etc/nsswitch.conf -F perm=wa
```

2. Run the following command to verify a rule exists in a rules file:

```
# grep -Ps -- 'nsswitch.conf' /etc/audit/rules.d/*.rules
```

Example output:

```
/etc/audit/rules.d/50-identity.rules:-a always,exit -F arch=b64 -F path=/etc/nsswitch.conf -F perm=wa -k identity
```

#### Remediation

**Note:**

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

- For best performance, the `arch` field should be supplied in the rule. The individual permissions will cause the selection of specific system calls that use that kind of access. Not supplying the `arch` will cause the selection of all system calls which will affect performance as all system calls will be evaluated.

1. Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor events that modify user/group information.

Example:

```
# printf "
-a always,exit -F arch=b64 -F path=/etc/nsswitch.conf -F perm=wa -k identity " >> /etc/audit/rules.d/50-identity.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### References

1. GRID: NIX-00000312

2. https://manpages.debian.org/bookworm/manpages/nsswitch.conf.5.en.html

3. https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/6/html/managing_smart_cards/pam_configuration_files

4. NIST SP 800-53 :: AU-12 a

5. NIST SP 800-53A :: AU-12.1 (ii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 4.8 Log and Alert on Changes to Administrative Group Membership<br>Configure systems to issue a log entry and alert when an account is added to or removed from any group assigned administrative privileges. |  | ● | ● |

<a id="rec-6-2-3-17"></a>

### 6.2.3.17 Ensure events that modify /etc/pam.conf and /etc/pam.d/ information are collected (Automated)

*PDF pages 887-889*

> **Derived for automation** (not CIS text): 4 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Record events affecting the modification of user or group information, including that of passwords and old passwords if in use.

- `/etc/pam.conf` - file determines the authentication services to be used, and the order in which the services are used.

- `/etc/pam.d` - directory contains the PAM configuration files for each PAM-aware application.

#### Rationale

Unexpected changes to these files could be an indication that the system has been compromised and that an unauthorized user is attempting to hide their activities or compromise additional accounts.

Satisfies: SRG-OS-000062-GPOS-00031, SRG-OS-000004-GPOS-00004, SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000304-GPOS-00121, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000470-GPOS-00214, SRG-OS-000471-GPOS-00215, SRG-OS-000239-GPOS-00089, SRG-OS-000240-GPOS-00090, SRG-OS-000241-GPOS-00091, SRG-OS-000303-GPOS-00120, SRG-OS-000304-GPOS-00121, SRG-OS-000476-GPOS-00221

#### Audit

**Note:** The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

1. Run the following command to verify a rule exists in the running configuration:

```
# auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/pam'
```

Verify the output includes:

```
-a always,exit -F path=/etc/pam.conf -F perm=wa
-a always,exit -F dir=/etc/pam.d -F perm=wa
```

2. Run the following command to verify a rule exists in a rules file:

```
# grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/pam' /etc/audit/rules.d/*.rules
```

Example output:

```
/etc/audit/rules.d/50-identity.rules:-a always,exit -F arch=b64 -F path=/etc/pam.conf -F perm=wa -k identity /etc/audit/rules.d/50-identity.rules:-a always,exit -F arch=b64 -F dir=/etc/pam.d -F perm=wa -k identity
```

#### Remediation

**Note:**

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

- For best performance, the `arch` field should be supplied in the rule. The individual permissions will cause the selection of specific system calls that use that kind of access. Not supplying the `arch` will cause the selection of all system calls which will affect performance as all system calls will be evaluated.

1. Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor events that modify user/group information.

Example:

```
# printf "
-a always,exit -F arch=b64 -F path=/etc/pam.conf -F perm=wa -k identity
-a always,exit -F arch=b64 -F dir=/etc/pam.d -F perm=wa -k identity
" >> /etc/audit/rules.d/50-identity.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### References

1. GRID: NIX-00000313

2. https://manpages.debian.org/bookworm/manpages/nsswitch.conf.5.en.html

3. https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/6/html/managing_smart_cards/pam_configuration_files

4. NIST SP 800-53 :: AU-12 a

5. NIST SP 800-53A :: AU-12.1 (ii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 4.8 Log and Alert on Changes to Administrative Group Membership<br>Configure systems to issue a log entry and alert when an account is added to or removed from any group assigned administrative privileges. |  | ● | ● |

<a id="rec-6-2-3-18"></a>

### 6.2.3.18 Ensure discretionary access control permission modification events chmod,fchmod,fchmodat,fchmodat2 are collected (Automated)

*PDF pages 890-892*

> **Derived for automation** (not CIS text): 3 audit rules; STIG RHEL-08-030490

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Monitor changes to file permissions, attributes, ownership and group. The parameters in this section track changes for system calls that affect file permissions and attributes. The following commands and system calls effect the permissions, ownership and various attributes of files.

- `chmod`: changes the mode of the file

- `fchmod`: changes the mode of the file referred to by the open file descriptor

- `fchmodat`: change permissions of a file

- `fchmodat2`: change permissions of a file relative to a directory file descriptor

In all cases, an audit record will only be written for non-system user ids and will ignore Daemon events. All audit records will be tagged with the identifier "perm_mod."

#### Rationale

Monitoring for changes in file attributes could alert a system administrator to activity that could indicate intruder activity or policy violation.

Satisfies: SRG-OS-000062-GPOS-00031, SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215, SRG-OS-000064-GPOS-00033, SRG-OS-000466-GPOS-00210

#### Audit

**Note:**

- Output showing all audited syscalls, e.g. (`-a always,exit -F arch=b64 -S` `chmod,fchmod,fchmodat,fchmodat2,setxattr,lsetxattr,fsetxattr,remo``vexattr,lremovexattr,fremovexattr -F auid>=1000 -F auid!=unset -F` `key=perm_mod`) is also acceptable. These have been separated by function on the displayed output for clarity.

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

1. Run the following command to verify a rule exists in the running configuration

```
# auditctl -l | grep -Ps -- 'chmod'
```

Verify the output includes:

```
-a always,exit -F arch=b64 -S chmod,fchmod,fchmodat,fchmodat2 -F auid>=1000 -F auid!=unset
```

2. Run the following command to verify a rule exists in a rules file:

```
# grep -Ps -- 'chmod' /etc/audit/rules.d/*.rules
```

Example output:

```
/etc/audit/rules.d/50-perm_mod.rules:-a always,exit -F arch=b32 -S chmod,fchmod,fchmodat,fchmodat2 -F auid>=1000 -F auid!=unset -k perm_mod /etc/audit/rules.d/50-perm_mod.rules:-a always,exit -F arch=b64 -S chmod,fchmod,fchmodat,fchmodat2 -F auid>=1000 -F auid!=unset -k perm_mod
```

#### Remediation

**Note:** The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

1. Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor discretionary access control permission modification events.

Example:

```
# printf "
-a always,exit -F arch=b32 -S chmod,fchmod,fchmodat,fchmodat2 -F auid>=1000 -F auid!=unset -k perm_mod
-a always,exit -F arch=b64 -S chmod,fchmod,fchmodat,fchmodat2 -F auid>=1000 -F auid!=unset -k perm_mod
" >> /etc/audit/rules.d/50-perm_mod.rules
```

**Note**: The `auid>=` value should be set to the same value as `UID_MIN` value in `/etc/login.defs`.

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### References

1. GRID: NIX-00000305

2. NIST SP 800-53 :: AU-12 a

3. NIST SP 800-53A :: AU-12.1 (ii)

4. STIG ID: RHEL-08-030490 | RULE ID: SV-230456r810462 | CAT II

5. STIG ID: RHEL-08-030200 | RULE ID: SV-230413r810463 | CAT II

6. STIG ID: RHEL-09-654015 | RULE ID: SV-258177r1045316 | CAT II

7. STIG ID: RHEL-09-654025 | RULE ID: SV-258179r1045322 | CAT II

8. STIG ID: ALMA-09-048640 | RULE ID: SV-269480r1050363 | CAT II

9. STIG ID: ALMA-09-051390 | RULE ID: SV-269505r1050388 | CAT II

10. STIG ID: UBTU-22-654160 | RULE ID: SV-260634r958446 | CAT II

11. STIG ID: UBTU-22-654180 | RULE ID: SV-260638r958446 | CAT II

12. STIG ID: UBTU-24-900140 | RULE ID: SV-270785r1068373 | CAT II

13. STIG ID: UBTU-24-900130 | RULE ID: SV-270784r1068371 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |

<a id="rec-6-2-3-19"></a>

### 6.2.3.19 Ensure discretionary access control permission modification events chown,fchown,lchown,fchownat are collected (Automated)

*PDF pages 893-895*

> **Derived for automation** (not CIS text): 3 audit rules; STIG RHEL-08-030490

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Monitor changes to file permissions, attributes, ownership and group. The parameters in this section track changes for system calls that affect file permissions and attributes. The following commands and system calls effect the permissions, ownership and various attributes of files.

- `chown`: changes the user and/or group ownership of each given file

- `fchown`: changes the ownership of the file referred to by the open file descriptor

- `fchownat`: change ownership of a file relative to a directory file descriptor

- `lchown`: change the owner and group of a file

In all cases, an audit record will only be written for non-system user ids and will ignore Daemon events. All audit records will be tagged with the identifier "perm_mod."

#### Rationale

Monitoring for changes in file attributes could alert a system administrator to activity that could indicate intruder activity or policy violation.

Satisfies: SRG-OS-000062-GPOS-00031, SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215, SRG-OS-000064-GPOS-00033, SRG-OS-000466-GPOS-00210

#### Audit

**Note:**

- Output showing all audited syscalls, e.g. (`-a always,exit -F arch=b64 -S` `chown,fchown,fchownat,lchown,setxattr,lsetxattr,fsetxattr,removex``attr,lremovexattr,fremovexattr -F auid>=1000 -F auid!=unset -F` `key=perm_mod`) is also acceptable. These have been separated by function on the displayed output for clarity.

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

1. Run the following command to verify a rule exists in the running configuration

```
# auditctl -l | grep -Ps -- 'chown'
```

Verify the output includes:

```
-a always,exit -F arch=b64 -S chown,fchown,lchown,fchownat -F auid>=1000 -F auid!=unset
```

2. Run the following command to verify a rule exists in a rules file:

```
# grep -Ps -- 'chown' /etc/audit/rules.d/*.rules
```

Example output:

```
/etc/audit/rules.d/50-perm_mod.rules:-a always,exit -F arch=b32 -S chown,fchown,lchown,fchownat -F auid>=1000 -F auid!=unset -k perm_mod /etc/audit/rules.d/50-perm_mod.rules:-a always,exit -F arch=b64 -S chown,fchown,lchown,fchownat -F auid>=1000 -F auid!=unset -k perm_mod
```

#### Remediation

**Note:** The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

1. Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor discretionary access control permission modification events.

Example:

```
# printf "
-a always,exit -F arch=b32 -S chown,fchown,lchown,fchownat -F auid>=1000 -F auid!=unset -k perm_mod
-a always,exit -F arch=b64 -S chown,fchown,lchown,fchownat -F auid>=1000 -F auid!=unset -k perm_mod
" >> /etc/audit/rules.d/50-perm_mod.rules
```

**Note**: The `auid>=` value should be set to the same value as `UID_MIN` value in `/etc/login.defs`.

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### References

1. GRID: NIX-00000306

2. NIST SP 800-53 :: AU-12 a

3. NIST SP 800-53A :: AU-12.1 (ii)

4. STIG ID: RHEL-08-030490 | RULE ID: SV-230456r810462 | CAT II

5. STIG ID: RHEL-08-030200 | RULE ID: SV-230413r810463 | CAT II

6. STIG ID: RHEL-09-654015 | RULE ID: SV-258177r1045316 | CAT II

7. STIG ID: RHEL-09-654025 | RULE ID: SV-258179r1045322 | CAT II

8. STIG ID: ALMA-09-048640 | RULE ID: SV-269480r1050363 | CAT II

9. STIG ID: ALMA-09-051390 | RULE ID: SV-269505r1050388 | CAT II

10. STIG ID: UBTU-22-654160 | RULE ID: SV-260634r958446 | CAT II

11. STIG ID: UBTU-22-654180 | RULE ID: SV-260638r958446 | CAT II

12. STIG ID: UBTU-24-900140 | RULE ID: SV-270785r1068373 | CAT II

13. STIG ID: UBTU-24-900130 | RULE ID: SV-270784r1068371 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |

#### Additional Information

**Potential reboot required**

If the auditing configuration is locked (`-e 2`), then `augenrules` will not warn in any way that rules could not be loaded into the running configuration. A system reboot will be required to load the rules into the running configuration.

**System call structure**

For performance (`man 7 audit.rules`) reasons it is preferable to have all the system calls on one line. However, your configuration may have them on one line each or some other combination. This is important to understand for both the auditing and remediation sections as the examples given are optimized for performance as per the man page.

<a id="rec-6-2-3-20"></a>

### 6.2.3.20 Ensure discretionary access control permission modification events setxattr,lsetxattr,fsetxattr,removexattr,lremovexattr,fremovexattr collected (Automated)

*PDF pages 897-900*

> **Derived for automation** (not CIS text): 3 audit rules; STIG RHEL-08-030490

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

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

Satisfies: SRG-OS-000062-GPOS-00031, SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215, SRG-OS-000064-GPOS-00033, SRG-OS-000466-GPOS-00210

#### Audit

**Note:**

- Output showing all audited syscalls, e.g. (`-a always,exit -F arch=b64 -S` `chmod,fchmod,fchmodat,fchmodat2,setxattr,lsetxattr,fsetxattr,remo``vexattr,lremovexattr,fremovexattr -F auid>=1000 -F auid!=unset -F` `key=perm_mod`) is also acceptable. These have been separated by function on the displayed output for clarity.

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

1. Run the following command to verify a rule exists in the running configuration

```
# auditctl -l | grep -Ps -- 'xattr'
```

Verify the output includes:

```
-a always,exit -F arch=b64 -S setxattr,lsetxattr,fsetxattr,removexattr,lremovexattr,fremovexattr -F auid>=1000 -F auid!=unset
```

2. Run the following command to verify a rule exists in a rules file:

```
# grep -Ps -- 'xattr' /etc/audit/rules.d/*.rules
```

Example output:

```
/etc/audit/rules.d/50-perm_mod.rules:-a always,exit -F arch=b32 -S setxattr,lsetxattr,fsetxattr,removexattr,lremovexattr,fremovexattr -F auid>=1000 -F auid!=unset -k perm_mod
/etc/audit/rules.d/50-perm_mod.rules:-a always,exit -F arch=b64 -S setxattr,lsetxattr,fsetxattr,removexattr,lremovexattr,fremovexattr -F auid>=1000 -F auid!=unset -k perm_mod
```

#### Remediation

**Note:** The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

1. Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor discretionary access control permission modification events.

Example:

```
# printf "
-a always,exit -F arch=b32 -S setxattr,lsetxattr,fsetxattr,removexattr,lremovexattr,fremovexattr -F auid>=1000 -F auid!=unset -k perm_mod
-a always,exit -F arch=b64 -S setxattr,lsetxattr,fsetxattr,removexattr,lremovexattr,fremovexattr -F auid>=1000 -F auid!=unset -k perm_mod
" >> /etc/audit/rules.d/50-perm_mod.rules
```

**Note**: The `auid>=` value should be set to the same value as `UID_MIN` value in `/etc/login.defs`.

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### References

1. GRID: NIX-00000307

2. NIST SP 800-53 :: AU-12 a

3. NIST SP 800-53A :: AU-12.1 (ii)

4. STIG ID: RHEL-08-030490 | RULE ID: SV-230456r810462 | CAT II

5. STIG ID: RHEL-08-030200 | RULE ID: SV-230413r810463 | CAT II

6. STIG ID: RHEL-09-654015 | RULE ID: SV-258177r1045316 | CAT II

7. STIG ID: RHEL-09-654025 | RULE ID: SV-258179r1045322 | CAT II

8. STIG ID: ALMA-09-048640 | RULE ID: SV-269480r1050363 | CAT II

9. STIG ID: ALMA-09-051390 | RULE ID: SV-269505r1050388 | CAT II

10. STIG ID: UBTU-22-654160 | RULE ID: SV-260634r958446 | CAT II

11. STIG ID: UBTU-22-654180 | RULE ID: SV-260638r958446 | CAT II

12. STIG ID: UBTU-24-900140 | RULE ID: SV-270785r1068373 | CAT II

13. STIG ID: UBTU-24-900130 | RULE ID: SV-270784r1068371 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |

#### Additional Information

**Potential reboot required**

If the auditing configuration is locked (`-e 2`), then `augenrules` will not warn in any way that rules could not be loaded into the running configuration. A system reboot will be required to load the rules into the running configuration.

**System call structure**

For performance (`man 7 audit.rules`) reasons it is preferable to have all the system calls on one line. However, your configuration may have them on one line each or some other combination. This is important to understand for both the auditing and remediation sections as the examples given are optimized for performance as per the man page.

<a id="rec-6-2-3-21"></a>

### 6.2.3.21 Ensure successful file system mounts are collected (Automated)

*PDF pages 901-903*

> **Derived for automation** (not CIS text): 3 audit rules; STIG RHEL-08-030302

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Monitor the use of the `mount` system call. The `mount` (and `umount` ) system call controls the mounting and unmounting of file systems. The parameters below configure the system to create an audit record when the mount system call is used by a non-privileged user

#### Rationale

It is highly unusual for a non privileged user to `mount` file systems to the system. While tracking `mount` commands gives the system administrator evidence that external media may have been mounted (based on a review of the source of the mount and confirming it's an external media type), it does not conclusively indicate that data was exported to the media. System administrators who wish to determine if data were exported, would also have to track successful `open`, `creat` and `truncate` system calls requiring write access to a file under the mount point of the external media file system. This could give a fair indication that a write occurred. The only way to truly prove it, would be to track successful writes to the external media. Tracking write system calls could quickly fill up the audit log and is not recommended. Recommendations on configuration options to track data export to media is beyond the scope of this document.

Satisfies: SRG-OS-000062-GPOS-00031, SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215

#### Audit

**Note:** The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

1. Run the following command to verify a rule exists in the running configuration:

```
# auditctl -l | grep -Ps -- '\-S mount'
```

Verify the output includes:

```
-a always,exit -F arch=b64 -S mount -F auid>=1000 -F auid!=unset
```

2. Run the following command to verify a rule exists in a rules file:

```
# grep -Ps -- '\-S mount' /etc/audit/rules.d/*.rules
```

Example output:

```
/etc/audit/rules.d/50-mounts.rules:-a always,exit -F arch=b32 -S mount -F auid>=1000 -F auid!=unset -k mounts
/etc/audit/rules.d/50-mounts.rules:-a always,exit -F arch=b64 -S mount -F auid>=1000 -F auid!=unset -k mounts
```

#### Remediation

**Note:** The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

1. Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor successful file system mounts.

Example:

```
# printf "
-a always,exit -F arch=b32 -S mount -F auid>=1000 -F auid!=unset -k mounts
-a always,exit -F arch=b64 -S mount -F auid>=1000 -F auid!=unset -k mounts
" >> /etc/audit/rules.d/50-mounts.rules
```

**Note**: The `auid>=` value should be set to the same value as `UID_MIN` value in `/etc/login.defs`.

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### References

1. GRID: NIX-00000337

2. NIST SP 800-53 :: AU-12 a

3. NIST SP 800-53A :: AU-12.1 (ii)

4. STIG ID: RHEL-08-030302 | RULE ID: SV-230425r627750 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

**Potential reboot required**

If the auditing configuration is locked (`-e 2`), then `augenrules` will not warn in any way that rules could not be loaded into the running configuration. A system reboot will be required to load the rules into the running configuration.

**System call structure**

For performance (`man 7 audit.rules`) reasons it is preferable to have all the system calls on one line. However, your configuration may have them on one line each or some other combination. This is important to understand for both the auditing and remediation sections as the examples given are optimized for performance as per the man page.

<a id="rec-6-2-3-22"></a>

### 6.2.3.22 Ensure session initiation information is collected (Automated)

*PDF pages 904-906*

> **Derived for automation** (not CIS text): 6 audit rules; STIG UBTU-24-900600

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Monitor session initiation events. The parameters in this section track changes to the files associated with session events.

- `/var/run/utmp` - tracks all currently logged in users.

- `/var/log/wtmp` - file tracks logins, logouts, shutdown, and reboot events.

- `/var/log/btmp` - keeps track of failed login attempts and can be read by entering the command `/usr/bin/last -f /var/log/btmp`.

All audit records will be tagged with the identifier "session."

#### Rationale

Monitoring these files for changes could alert a system administrator to logins occurring at unusual hours, which could indicate intruder activity (i.e. a user logging in at a time when they do not normally log in).

#### Audit

**Note:** The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

1. Run the following command to verify a rule exists in the running configuration:

```
# auditctl -l | grep -Ps -- '(\/var\/run\/utmp|\/var\/log\/wtmp|\/var\/log\/btmp)'
```

Verify the output matches:

```
-a always,exit -F path=/var/run/utmp -F perm=wa
-a always,exit -F path=/var/log/wtmp -F perm=wa
-a always,exit -F path=/var/log/btmp -F perm=wa
```

2. Run the following command to verify a rule exists in a rules file:

```
# grep -Ps -- '(\/var\/run\/utmp|\/var\/log\/wtmp|\/var\/log\/btmp)' /etc/audit/rules.d/*.rules
```

Verify the output matches:

```
/etc/audit/rules.d/50-session.rules:-a always,exit -F arch=b64 -F path=/var/run/utmp -F perm=wa -k session /etc/audit/rules.d/50-session.rules:-a always,exit -F arch=b64 -F path=/var/log/wtmp -F perm=wa -k session /etc/audit/rules.d/50-session.rules:-a always,exit -F arch=b64 -F path=/var/log/btmp -F perm=wa -k session
```

#### Remediation

**Note:**

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

- For best performance, the `arch` field should be supplied in the rule. The individual permissions will cause the selection of specific system calls that use that kind of access. Not supplying the `arch` will cause the selection of all system calls which will affect performance as all system calls will be evaluated.

1. Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor session initiation information.

Example:

```
# printf "
-a always,exit -F arch=b64 -F path=/var/run/utmp -F perm=wa -k session
-a always,exit -F arch=b64 -F path=/var/log/wtmp -F perm=wa -k session
-a always,exit -F arch=b64 -F path=/var/log/btmp -F perm=wa -k session
" >> /etc/audit/rules.d/50-session.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### References

1. GRID: NIX-00000332

2. NIST SP 800-53 Rev. 5: AU-3, AU-3

3. STIG ID: UBTU-24-900600 | RULE ID: SV-270811r1066922 | CAT II

4. STIG ID: UBTU-22-654205 | RULE ID: SV-260643r991581 | CAT II

5. STIG ID: UBTU-24-900590 | RULE ID: SV-270810r1066919 | CAT II

6. STIG ID: UBTU-22-654200 | RULE ID: SV-260642r991581 | CAT II

7. STIG ID: UBTU-24-900610 | RULE ID: SV-270812r1066925 | CAT II

8. STIG ID: UBTU-22-654195 | RULE ID: SV-260641r991581 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 4.9 Log and Alert on Unsuccessful Administrative Account Login<br>Configure systems to issue a log entry and alert on unsuccessful logins to an administrative account. |  | ● | ● |
| v7 | 16.13 Alert on Account Login Behavior Deviation<br>Alert when users deviate from normal login behavior, such as time-of-day, workstation location and duration. |  |  | ● |

<a id="rec-6-2-3-23"></a>

### 6.2.3.23 Ensure login and logout events are collected (Automated)

*PDF pages 907-909*

> **Derived for automation** (not CIS text): 4 audit rules; STIG RHEL-08-030600

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Monitor login and logout events. The parameters below track changes to files associated with login/logout events.

- `/var/log/lastlog` - maintain records of the last time a user successfully logged in.

- `/var/run/faillock` - directory maintains records of login failures via the `pam_faillock` module.

#### Rationale

Monitoring login/logout events could provide a system administrator with information associated with brute force attacks against user logins.

Satisfies: SRG-OS-000062-GPOS-00031, SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215, SRG-OS-000473-GPOS-00218

#### Audit

**Note:** The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

1. Run the following command to verify a rule exists in the running configuration:

```
# auditctl -l | grep -Ps -- '(lastlog|faillock)'
```

Verify the output includes:

```
-a always,exit -F path=/var/log/lastlog -F perm=wa
-a always,exit -F path=/var/run/faillock -F perm=wa
```

2. Run the following command to verify a rule exists in a rules file:

```
# grep -Ps -- '(lastlog|faillock)' /etc/audit/rules.d/*.rules
```

Example output:

```
/etc/audit/rules.d/50-login.rules:-a always,exit -F arch=b64 -F path=/var/log/lastlog -F perm=wa -k logins /etc/audit/rules.d/50-login.rules:-a always,exit -F arch=b64 -F path=/var/run/faillock -F perm=wa -k logins
```

#### Remediation

**Note:**

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

- For best performance, the `arch` field should be supplied in the rule. The individual permissions will cause the selection of specific system calls that use that kind of access. Not supplying the `arch` will cause the selection of all system calls which will affect performance as all system calls will be evaluated.

1. Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor login and logout events.

Example:

```
# printf "
-a always,exit -F arch=b64 -F path=/var/log/lastlog -F perm=wa -k logins
-a always,exit -F arch=b64 -F path=/var/run/faillock -F perm=wa -k logins
" >> /etc/audit/rules.d/50-login.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### References

1. GRID: NIX-00000329

2. NIST SP 800-53 :: AU-12 a

3. NIST SP 800-53A :: AU-12.1 (ii)

4. STIG ID: RHEL-08-030600 | RULE ID: SV-230467r627750 | CAT II

5. STIG ID: RHEL-09-654255 | RULE ID: SV-258225r1014990 | CAT II

6. STIG ID: ALMA-09-047540 | RULE ID: SV-269470r1050353 | CAT II

7. STIG ID: UBTU-24-900260 | RULE ID: SV-270797r1066880 | CAT II

8. STIG ID: UBTU-22-654215 | RULE ID: SV-260645r958446 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 4.9 Log and Alert on Unsuccessful Administrative Account Login<br>Configure systems to issue a log entry and alert on unsuccessful logins to an administrative account. |  | ● | ● |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |
| v7 | 16.13 Alert on Account Login Behavior Deviation<br>Alert when users deviate from normal login behavior, such as time-of-day, workstation location and duration. |  |  | ● |

<a id="rec-6-2-3-24"></a>

### 6.2.3.24 Ensure unlink file deletion events by users are collected (Automated)

*PDF pages 910-912*

> **Derived for automation** (not CIS text): 3 audit rules; STIG RHEL-08-030361

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Monitor the use of system calls associated with the deletion or renaming of files and file attributes. This configuration statement sets up monitoring for:

- `unlink` - remove a file

- `unlinkat` - remove a file attribute

system calls and tags them with the identifier "delete".

#### Rationale

Monitoring these calls from non-privileged users could provide a system administrator with evidence that inappropriate removal of files and file attributes associated with protected files is occurring. While this audit option will look at all events, system administrators will want to look for specific privileged files that are being deleted or altered.

Satisfies: SRG-OS-000062-GPOS-00031, SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215

#### Audit

**Note:**

- Output showing all audited syscalls, e.g. (`-a always,exit -S` `unlink,unlinkat,rename,renameat,renameat2 -F auid>=1000 -F` `auid!=unset`) is also acceptable. These have been separated by function on the displayed output for clarity.

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

1. Run the following command to verify a rule exists in the running configuration:

```
# auditctl -l | grep -Ps -- 'unlink'
```

Verify the output includes:

```
-a always,exit -S unlink,unlinkat -F auid>=1000 -F auid!=unset
```

2. Run the following command to verify a rule exists in a rules file:

```
# grep -Ps -- 'unlink' /etc/audit/rules.d/*.rules
```

Example output:

```
/etc/audit/rules.d/50-delete.rules:-a always,exit -F arch=b32 -S unlink,unlinkat -F auid>=1000 -F auid!=unset -k delete /etc/audit/rules.d/50-delete.rules:-a always,exit -F arch=b64 -S unlink,unlinkat -F auid>=1000 -F auid!=unset -k delete
```

#### Remediation

**Note:** The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure. For best performance, the arch field should be supplied in the rule. The individual permissions will cause the selection of specific system calls that use that kind of access. Not supplying the arch will cause the selection of all system calls which will affect performance as all system calls will be evaluated.

Edit or create a file in the `/etc/audit/rules.d/` directory, ending in .rules extension, with the relevant rules to monitor file deletion events by users.

Example:

```
# printf "
-a always,exit -F arch=b32 -S unlink,unlinkat -F auid>=1000 -F auid!=unset -k delete
-a always,exit -F arch=b64 -S unlink,unlinkat -F auid>=1000 -F auid!=unset -k delete
" >> /etc/audit/rules.d/50-delete.rules
```

**Note:** The `auid>=` value should be set to the same value as `UID_MIN` value in `/etc/login.defs`.

Merge and load the rules into active configuration:

```
# augenrules --load
```

Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### References

1. GRID: NIX-00000344

2. NIST SP 800-53 :: AU-12 a

3. NIST SP 800-53A :: AU-12.1 (ii)

4. STIG ID: RHEL-08-030361 | RULE ID: SV-230439r810465 | CAT II

5. STIG ID: RHEL-09-654065 | RULE ID: SV-258187r1045346 | CAT II

6. STIG ID: ALMA-09-048970 | RULE ID: SV-269483r1050366 | CAT II

7. STIG ID: UBTU-22-654185 | RULE ID: SV-260639r991577 | CAT II

8. STIG ID: UBTU-24-900540 | RULE ID: SV-270809r1068388 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

<a id="rec-6-2-3-25"></a>

### 6.2.3.25 Ensure rename file deletion events by users are collected (Automated)

*PDF pages 913-915*

> **Derived for automation** (not CIS text): 3 audit rules; STIG RHEL-08-030361

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Monitor the use of system calls associated with the deletion or renaming of files and file attributes. This configuration statement sets up monitoring for:

- `rename`: rename a file

- `renameat`: rename a file attribute

- `renameat2`: rename a file relative to directory file descriptors

system calls and tags them with the identifier "delete".

#### Rationale

Monitoring these calls from non-privileged users could provide a system administrator with evidence that inappropriate removal of files and file attributes associated with protected files is occurring. While this audit option will look at all events, system administrators will want to look for specific privileged files that are being deleted or altered.

Satisfies: SRG-OS-000062-GPOS-00031, SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215

#### Audit

**Note:**

- Output showing all audited syscalls, e.g. (`-a always,exit -S` `unlink,unlinkat,rename,renameat,renameat2 -F auid>=1000 -F` `auid!=unset`) is also acceptable. These have been separated by function on the displayed output for clarity.

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

1. Run the following command to verify a rule exists in the running configuration:

```
# auditctl -l | grep -Ps -- 'rename'
```

Verify the output includes:

```
-a always,exit -S rename,renameat,renameat2 -F auid>=1000 -F auid!=unset
```

2. Run the following command to verify a rule exists in a rules file:

```
# grep -Ps -- 'rename' /etc/audit/rules.d/*.rules
```

Example output:

```
/etc/audit/rules.d/50-delete.rules:-a always,exit -F arch=b32 -S rename,renameat,renameat2 -F auid>=1000 -F auid!=unset -k delete /etc/audit/rules.d/50-delete.rules:-a always,exit -F arch=b64 -S rename,renameat,renameat2 -F auid>=1000 -F auid!=unset -k delete
```

#### Remediation

**Note:**

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

- For best performance, the `arch` field should be supplied in the rule. The individual permissions will cause the selection of specific system calls that use that kind of access. Not supplying the `arch` will cause the selection of all system calls which will affect performance as all system calls will be evaluated.

1. Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor file deletion events by users.

Example:

```
# printf "
-a always,exit -F arch=b32 -S rename,renameat,renameat2 -F auid>=1000 -F auid!=unset -k delete
-a always,exit -F arch=b64 -S rename,renameat,renameat2 -F auid>=1000 -F auid!=unset -k delete
" >> /etc/audit/rules.d/50-delete.rules
```

**Note:** The `auid>=` value should be set to the same value as `UID_MIN` value in `/etc/login.defs`.

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### References

1. GRID: NIX-00000331

2. NIST SP 800-53 :: AU-12 a

3. NIST SP 800-53A :: AU-12.1 (ii)

4. STIG ID: RHEL-08-030361 | RULE ID: SV-230439r810465 | CAT II

5. STIG ID: RHEL-09-654065 | RULE ID: SV-258187r1045346 | CAT II

6. STIG ID: ALMA-09-048970 | RULE ID: SV-269483r1050366 | CAT II

7. STIG ID: UBTU-22-654185 | RULE ID: SV-260639r991577 | CAT II

8. STIG ID: UBTU-24-900540 | RULE ID: SV-270809r1068388 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

<a id="rec-6-2-3-26"></a>

### 6.2.3.26 Ensure events that modify the system's Mandatory Access Controls are collected (Automated)

*PDF pages 916-918*

> **Derived for automation** (not CIS text): 4 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Monitor AppArmor, an implementation of mandatory access controls. The parameters below monitor any write access (potential additional, deletion or modification of files in the directory) or attribute changes to the `/etc/apparmor/` and `/etc/apparmor.d/` directories.

**Note:** If a different Mandatory Access Control method is used, changes to the corresponding directories should be audited.

#### Rationale

Changes to files in the `/etc/apparmor/` and `/etc/apparmor.d/` directories could indicate that an unauthorized user is attempting to modify access controls and change security contexts, leading to a compromise of the system.

#### Audit

**Note:** The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

1. Run the following command to verify a rule exists in the running configuration:

```
# auditctl -l | grep -Ps -- 'apparmor'
```

Verify the output includes:

```
-a always,exit -F dir=/etc/apparmor -F perm=wa
-a always,exit -F dir=/etc/apparmor.d -F perm=wa
```

2. Run the following command to verify a rule exists in a rules file:

```
# grep -Ps -- 'apparmor' /etc/audit/rules.d/*.rules
```

Example output:

```
/etc/audit/rules.d/50-MAC-policy.rules:-a always,exit -F arch=b64 -F dir=/etc/apparmor -F perm=wa -k MAC-policy /etc/audit/rules.d/50-MAC-policy.rules:-a always,exit -F arch=b64 -F dir=/etc/apparmor.d -F perm=wa -k MAC-policy
```

#### Remediation

**Note:**

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

- For best performance, the `arch` field should be supplied in the rule. The individual permissions will cause the selection of specific system calls that use that kind of access. Not supplying the `arch` will cause the selection of all system calls which will affect performance as all system calls will be evaluated.

1. Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor events that modify the system's Mandatory Access Controls.

Example:

```
# printf "
-a always,exit -F arch=b64 -F dir=/etc/apparmor -F perm=wa -k MAC-policy
-a always,exit -F arch=b64 -F dir=/etc/apparmor.d -F perm=wa -k MAC-policy
" >> /etc/audit/rules.d/50-MAC-policy.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### References

1. GRID: NIX-00000321

2. NIST SP 800-53 Rev. 5: AU-3, CM-6

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |

<a id="rec-6-2-3-27"></a>

### 6.2.3.27 Ensure successful and unsuccessful attempts to use the chcon command are collected (Automated)

*PDF pages 919-921*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-08-030260

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the `chcon` command.

#### Rationale

The `chcon` command is used to change file security context. Without generating audit records that are specific to the security and needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

Satisfies: SRG-OS-000062-GPOS-00031, SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000468-GPOS-00212, SRG-OS-000471-GPOS-00215

#### Audit

**Note:** The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

1. Run the following command to verify a rule exits in the running configuration:

```
# auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*\/usr\/bin\/chcon'
```

Verify the output includes:

```
-a always,exit -F path=/usr/bin/chcon -F perm=x -F auid>=1000 -F auid!=unset
```

2. Run the following command to verify a rule exists in a rules file:

```
# grep -Ps -- '^\h*[^#\n\r]+\h*\/usr\/bin\/chcon' /etc/audit/rules.d/*.rules
```

Example output:

```
/etc/audit/rules.d/50-perm_chng.rules:-a always,exit -F arch=b64 -F path=/usr/bin/chcon -F perm=x -F auid>=1000 -F auid!=unset -k perm_chng
```

#### Remediation

**Note:**

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

- For best performance, the `arch` field should be supplied in the rule. The individual permissions will cause the selection of specific system calls that use that kind of access. Not supplying the `arch` will cause the selection of all system calls which will affect performance as all system calls will be evaluated.

1. Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor successful and unsuccessful attempts to use the `chcon` command.

Example:

```
# printf "
-a always,exit -F arch=b64 -F path=/usr/bin/chcon -F perm=x -F auid>=1000 -F auid!=unset -k perm_chng
" >> /etc/audit/rules.d/50-perm_chng.rules
```

**Note**: The `auid>=` value should be set to the same value as `UID_MIN` value in `/etc/login.defs`.

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### References

1. GRID: NIX-00000334

2. NIST SP 800-53 :: AU-12 a

3. NIST SP 800-53A :: AU-12.1 (ii)

4. STIG ID: RHEL-08-030260 | RULE ID: SV-230419r627750 | CAT II

5. STIG ID: RHEL-09-654045 | RULE ID: SV-258183r1045334 | CAT II

6. STIG ID: ALMA-09-048420 | RULE ID: SV-269478r1050361 | CAT II

7. STIG ID: UBTU-22-654025 | RULE ID: SV-260607r958446 | CAT II

8. STIG ID: UBTU-24-900210 | RULE ID: SV-270792r1066865 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

**Potential reboot required**

If the auditing configuration is locked (`-e 2`), then `augenrules` will not warn in any way that rules could not be loaded into the running configuration. A system reboot will be required to load the rules into the running configuration.

**System call structure**

For performance (`man 7 audit.rules`) reasons it is preferable to have all the system calls on one line. However, your configuration may have them on one line each or some other combination. This is important to understand for both the auditing and remediation sections as the examples given are optimized for performance as per the man page.

<a id="rec-6-2-3-28"></a>

### 6.2.3.28 Ensure successful and unsuccessful attempts to use the setfacl command are collected (Automated)

*PDF pages 922-924*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-08-030330

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the `setfacl` command

#### Rationale

This utility sets Access Control Lists (ACLs) of files and directories. Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

**Note:** The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

1. Run the following command to verify a rule exists in the running configuration:

```
# auditctl -l | grep -Ps '^\h*[^#\n\r]+\h*\/usr\/bin\/setfacl'
```

Verify the output includes:

```
-a always,exit -F path=/usr/bin/setfacl -F perm=x -F auid>=1000 -F auid!=unset
```

2. Run the following command to verify a rule exists in a rules file:

```
# grep -Ps '^\h*[^#\n\r]+\h*\/usr\/bin\/setfacl' /etc/audit/rules.d/*.rules
```

Example output:

```
/etc/audit/rules.d/50-perm_chng.rules:-a always,exit -F arch=b64 -F path=/usr/bin/setfacl -F perm=x -F auid>=1000 -F auid!=unset -k perm_chng
```

#### Remediation

**Note:**

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

- For best performance, the `arch` field should be supplied in the rule. The individual permissions will cause the selection of specific system calls that use that kind of access. Not supplying the `arch` will cause the selection of all system calls which will affect performance as all system calls will be evaluated.

1. Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor successful and unsuccessful attempts to use the `setfacl` command.

Example:

```
# printf "
-a always,exit -F arch=b64 -F path=/usr/bin/setfacl -F perm=x -F auid>=1000 -F auid!=unset -k perm_chng
" >> /etc/audit/rules.d/50-perm_chng.rules
```

**Note**: The `auid>=` value should be set to the same value as `UID_MIN` value in `/etc/login.defs`.

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### References

1. GRID: NIX-00000335

2. NIST SP 800-53 Rev. 5: AU-2, AU-12, SI-5

3. STIG ID: RHEL-08-030330 | RULE ID: SV-230435r627750 | CAT II

4. STIG ID: RHEL-09-654040 | RULE ID: SV-258182r1045331 | CAT II

5. STIG ID: ALMA-09-050180 | RULE ID: SV-269494r1050377 | CAT II

6. STIG ID: UBTU-22-654085 | RULE ID: SV-260619r958446 | CAT II

7. STIG ID: UBTU-24-900230 | RULE ID: SV-270794r1066871 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

<a id="rec-6-2-3-29"></a>

### 6.2.3.29 Ensure successful and unsuccessful attempts to use the chacl command are collected (Automated)

*PDF pages 925-927*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-08-030570

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the `chacl` command.

`chacl` is an IRIX-compatibility command, and is maintained for those users who are familiar with its use from either XFS or IRIX.

#### Rationale

`chacl` changes the ACL(s) for a file or directory. Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

Satisfies: SRG-OS-000062-GPOS-00031, SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215, SRG-OS-000466-GPOS-00210

#### Audit

**Note:** The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

1. Run the following command to verify a rule exists in the running configuration:

```
# auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*\/usr\/bin\/chacl'
```

Verify the output includes:

```
-a always,exit -F path=/usr/bin/chacl -F perm=x -F auid>=1000 -F auid!=unset
```

2. Run the following command to verify a rule exists in a rules file:

```
# grep -Ps -- '^\h*[^#\n\r]+\h*\/usr\/bin\/chacl' /etc/audit/rules.d/*.rules
```

Example output:

```
/etc/audit/rules.d/50-perm_chng.rules:-a always,exit -F arch=b64 -F path=/usr/bin/chacl -F perm=x -F auid>=1000 -F auid!=unset -k perm_chng
```

#### Remediation

**Note:**

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

- For best performance, the `arch` field should be supplied in the rule. The individual permissions will cause the selection of specific system calls that use that kind of access. Not supplying the `arch` will cause the selection of all system calls which will affect performance as all system calls will be evaluated.

1. Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor successful and unsuccessful attempts to use the `chacl` command.

Example:

```
# printf "
-a always,exit -F arch=b64 -F path=/usr/bin/chacl -F perm=x -F auid>=1000 -F auid!=unset -k perm_chng
" >> /etc/audit/rules.d/50-perm_chng.rules
```

**Note**: The `auid>=` value should be set to the same value as `UID_MIN` value in `/etc/login.defs`.

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### References

1. GRID: NIX-00000333

2. NIST SP 800-53 Rev. 5: AU-2, AU-12, SI-5

3. NIST SP 800-53A :: AU-12.1 (ii)

4. STIG ID: RHEL-08-030570 | RULE ID: SV-230464r627750 | CAT II

5. STIG ID: RHEL-09-654035 | RULE ID: SV-258181r1045328 | CAT II

6. STIG ID: ALMA-09-048200 | RULE ID: SV-269476r1050359 | CAT II

7. STIG ID: UBTU-22-654015 | RULE ID: SV-260605r958446 | CAT II

8. STIG ID: UBTU-24-900240 | RULE ID: SV-270795r1066874 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

<a id="rec-6-2-3-30"></a>

### 6.2.3.30 Ensure successful and unsuccessful attempts to use the usermod command are collected (Automated)

*PDF pages 928-930*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-08-030560

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the `usermod` command.

#### Rationale

The `usermod` command modifies the system account files to reflect the changes that are specified on the command line. Without generating audit records that are specific to the security and needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

Satisfies: SRG-OS-000062-GPOS-00031, SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215, SRG-OS-000466-GPOS-00210

#### Audit

**Note:** The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

1. Run the following command to verify a rule exists in the running configuration:

```
# auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*\/usr\/sbin\/usermod'
```

Verify the output includes:

```
-a always,exit -F path=/usr/sbin/usermod -F perm=x -F auid>=1000 -F auid!=unset
```

2. Run the following command to verify a rule exists in a rules file:

```
# grep -Ps -- '^\h*[^#\n\r]+\h*\/usr\/sbin\/usermod' /etc/audit/rules.d/*.rules
```

Example output:

```
/etc/audit/rules.d/50-usermod.rules:-a always,exit -F arch=b64 -F path=/usr/sbin/usermod -F perm=x -F auid>=1000 -F auid!=unset -k usermod
```

#### Remediation

**Note:**

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

- For best performance, the `arch` field should be supplied in the rule. The individual permissions will cause the selection of specific system calls that use that kind of access. Not supplying the `arch` will cause the selection of all system calls which will affect performance as all system calls will be evaluated.

1. Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor successful and unsuccessful attempts to use the `usermod` command.

Example:

```
# printf "
-a always,exit -F arch=b64 -F path=/usr/sbin/usermod -F perm=x -F auid>=1000 -F auid!=unset -k usermod
" >> /etc/audit/rules.d/50-usermod.rules
```

**Note**: The `auid>=` value should be set to the same value as `UID_MIN` value in `/etc/login.defs`.

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### References

1. GRID: NIX-00000336

2. NIST SP 800-53 :: AU-12 a

3. NIST SP 800-53A :: AU-12.1 (ii)

4. STIG ID: RHEL-08-030560 | RULE ID: SV-230463r627750 | CAT II

5. STIG ID: RHEL-09-654175 | RULE ID: SV-258209r1045412 | CAT II

6. STIG ID: ALMA-09-051280 | RULE ID: SV-269504r1050387 | CAT II

7. STIG ID: UBTU-22-654125 | RULE ID: SV-260627r958446 | CAT II

8. STIG ID: UBTU-24-900310 | RULE ID: SV-270802r1066895 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

<a id="rec-6-2-3-31"></a>

### 6.2.3.31 Ensure kernel module loading unloading and modification is collected (Automated)

*PDF pages 931-933*

> **Derived for automation** (not CIS text): 2 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Monitor the loading and unloading of kernel modules. All the loading / listing / dependency checking of modules is done by `kmod` via symbolic links.

#### Rationale

Monitoring the use of all the various ways to manipulate kernel modules could provide system administrators with evidence that an unauthorized change was made to a kernel module, possibly compromising the security of the system.

Satisfies: SRG-OS-000062-GPOS-00031, SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215, SRG-OS-000471-GPOS-00216, SRG-OS-000477-GPOS-00222

#### Audit

**Note:** The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

1. Run the following command to verify a rule exists in the running configuration:

```
# auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*\/usr\/bin\/kmod'
```

Verify the output includes:

```
-a always,exit -F path=/usr/bin/kmod -F perm=x -F auid>=1000 -F auid!=unset
```

2. Run the following command to verify a rule exists in a rules file:

```
# grep -Ps -- '^\h*[^#\n\r]+\h*\/usr\/bin\/kmod' /etc/audit/rules.d/*.rules
```

Example output:

```
/etc/audit/rules.d/50-kernel_modules.rules:-a always,exit -F arch=b64 -F path=/usr/bin/kmod -F perm=x -F auid>=1000 -F auid!=unset -k kernel_modules
```

**Symlink audit**

Run the following script to audit if the symlinks `kmod` accepts are indeed pointing at it:

```
#!/usr/bin/env bash

{
   a_files=("/usr/sbin/lsmod" "/usr/sbin/rmmod" "/usr/sbin/insmod" "/usr/sbin/modinfo" "/usr/sbin/modprobe" "/usr/sbin/depmod")
   for l_file in "${a_files[@]}"; do
      if [ "$(readlink -f "$l_file")" = "$(readlink -f /bin/kmod)" ]; then
         printf "OK: \"$l_file\"\n"
      else
         printf "Issue with symlink for file: \"$l_file\"\n"
      fi
   done
}
```

Verify the output states `OK`. If there is a symlink pointing to a different location it should be investigated

#### Remediation

**Note:**

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

- For best performance, the `arch` field should be supplied in the rule. The individual permissions will cause the selection of specific system calls that use that kind of access. Not supplying the `arch` will cause the selection of all system calls which will affect performance as all system calls will be evaluated.

1. Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor kernel module modification.

Example:

```
# printf "
-a always,exit -F arch=b64 -F path=/usr/bin/kmod -F perm=x -F auid>=1000 -F auid!=unset -k kernel_modules
" >> /etc/audit/rules.d/50-kernel_modules.rules
```

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### References

1. GRID: NIX-00000327

2. NIST SP 800-53 :: AU-12 a

3. NIST SP 800-53A :: AU-12.1 (ii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

<a id="rec-6-2-3-32"></a>

### 6.2.3.32 Ensure kernel "init_module" and "finit_module" loading unloading and modification is collected (Automated)

*PDF pages 934-936*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-08-030360

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The following system calls control loading and unloading of modules:

- `init_module` - load a module

- `finit_module` - load a module (used when the overhead of using cryptographically signed modules to determine the authenticity of a module can be avoided)

Any execution of the loading and unloading module programs and system calls will trigger an audit record with an identifier of `modules`.

#### Rationale

Monitoring the use of all the various ways to manipulate kernel modules could provide system administrators with evidence that an unauthorized change was made to a kernel module, possibly compromising the security of the system.

Satisfies: SRG-OS-000062-GPOS-00031, SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215, SRG-OS-000471-GPOS-00216, SRG-OS-000477-GPOS-00222

#### Audit

**Note:**

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

- Output showing all the audited syscalls combined (e.g. `-a always,exit -F` `arch=b64 -S init_module,finit_module -F auid>=1000 -F auid!=unset` `-k kernel_modules`) is also acceptable.

1. Run the following command to verify a rule exists in the running configuration:

```
# auditctl -l | grep -Ps -- 'init_module'
```

Verify the output includes both arch variants for `init_module` and `finit_module`:

```
-a always,exit -F arch=b32 -S init_module,finit_module -F auid>=1000 -F auid!=unset -k kernel_modules
-a always,exit -F arch=b64 -S init_module,finit_module -F auid>=1000 -F auid!=unset -k kernel_modules
```

2. Run the following command to verify a rule exists in a rules file:

```
# grep -Ps -- 'init_module' /etc/audit/rules.d/*.rules
```

Example output:

```
/etc/audit/rules.d/50-kernel_modules.rules:-a always,exit -F arch=b32 -S init_module,finit_module -F auid>=1000 -F auid!=unset -k kernel_modules /etc/audit/rules.d/50-kernel_modules.rules:-a always,exit -F arch=b64 -S init_module,finit_module -F auid>=1000 -F auid!=unset -k kernel_modules
```

#### Remediation

**Note:**

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

- For best performance, the `arch` field should be supplied in the rule. The individual permissions will cause the selection of specific system calls that use that kind of access. Not supplying the `arch` will cause the selection of all system calls which will affect performance as all system calls will be evaluated.

1. Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor kernel module loading.

Example:

```
# printf "
-a always,exit -F arch=b32 -S init_module,finit_module -F auid>=1000 -F auid!=unset -k kernel_modules
-a always,exit -F arch=b64 -S init_module,finit_module -F auid>=1000 -F auid!=unset -k kernel_modules
" >> /etc/audit/rules.d/50-kernel_modules.rules
```

**Note**: The `auid>=` value should be set to the same value as `UID_MIN` value in `/etc/login.defs`.

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### References

1. GRID: NIX-00000326

2. NIST SP 800-53 :: AU-12 a

3. NIST SP 800-53A :: AU-12.1 (ii)

4. STIG ID: RHEL-08-030360 | RULE ID: SV-230438r1017241 | CAT II

5. STIG ID: RHEL-09-654080 | RULE ID: SV-258198r1045379 | CAT II

6. STIG ID: ALMA-09-046660 | RULE ID: SV-269466r1050349 | CAT II

7. STIG ID: UBTU-22-654175 | RULE ID: SV-260637r958446 | CAT II

8. STIG ID: UBTU-24-900340 | RULE ID: SV-270805r1068384 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

<a id="rec-6-2-3-33"></a>

### 6.2.3.33 Ensure kernel "delete_module" loading unloading and modification is collected (Automated)

*PDF pages 937-939*

> **Derived for automation** (not CIS text): 3 audit rules; STIG RHEL-08-030390

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Monitor the loading and unloading of kernel modules. All the loading / listing / dependency checking of modules is done by `kmod` via symbolic links.

The following system calls control loading and unloading of modules:

- `delete_module` - delete a module

Any execution of the loading and unloading module programs and system calls will trigger an audit record with an identifier of `modules`.

#### Rationale

Monitoring the use of all the various ways to manipulate kernel modules could provide system administrators with evidence that an unauthorized change was made to a kernel module, possibly compromising the security of the system.

Satisfies: SRG-OS-000062-GPOS-00031, SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215, SRG-OS-000471-GPOS-00216, SRG-OS-000477-GPOS-00222

#### Audit

**Note:**

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

- Output showing all the audited syscalls, e.g. (`-a always,exit -F arch=b64 -``S init_module,finit_module,delete_module -F auid>=1000 -F` `auid!=unset -k kernel_modules`) is also acceptable. These have been separated by function on the displayed output for clarity.

1. Run the following command to verify a rule exists in the running configuration:

```
# auditctl -l | grep -Ps -- 'delete_module'
```

Verify the output includes `delete_module`:

```
-a always,exit -S init_module,finit_module,delete_module -F auid>=1000 -F auid!=unset
```

2. Run the following command to verify a rule exists in a rules file:

```
# grep -Ps -- 'delete_module' /etc/audit/rules.d/*.rules
```

Example output:

```
/etc/audit/rules.d/50-kernel_modules.rules:-a always,exit -F arch=b32 -S delete_module -F auid>=1000 -F auid!=unset -k kernel_modules /etc/audit/rules.d/50-kernel_modules.rules:-a always,exit -F arch=b64 -S delete_module -F auid>=1000 -F auid!=unset -k kernel_modules
```

#### Remediation

**Note:**

- The `-w` option is deprecated and the rule should be updated in accordance with the Remediation Procedure.

- For best performance, the `arch` field should be supplied in the rule. The individual permissions will cause the selection of specific system calls that use that kind of access. Not supplying the `arch` will cause the selection of all system calls which will affect performance as all system calls will be evaluated.

1. Edit or create a file in the `/etc/audit/rules.d/` directory, ending in `.rules` extension, with the relevant rules to monitor kernel module modification.

Example:

```
# printf "
-a always,exit -F arch=b32 -S delete_module -F auid>=1000 -F auid!=unset -k kernel_modules
-a always,exit -F arch=b64 -S delete_module -F auid>=1000 -F auid!=unset -k kernel_modules
" >> /etc/audit/rules.d/50-kernel_modules.rules
```

**Note**: The `auid>=` value should be set to the same value as `UID_MIN` value in `/etc/login.defs`.

2. Merge and load the rules into active configuration:

```
# augenrules --load
```

3. Check if reboot is required:

```
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

#### References

1. GRID: NIX-00000325

2. NIST SP 800-53 :: AU-12 a

3. NIST SP 800-53A :: AU-12.1 (ii)

4. STIG ID: RHEL-08-030390 | RULE ID: SV-230446r627750 | CAT II

5. STIG ID: RHEL-09-654075 | RULE ID: SV-258189r1045352 | CAT II

6. STIG ID: ALMA-09-046660 | RULE ID: SV-269466r1050349 | CAT II

7. STIG ID: UBTU-22-654170 | RULE ID: SV-260636r958446 | CAT II

8. STIG ID: UBTU-24-900350 | RULE ID: SV-270806r1068386 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

<a id="rec-6-2-3-34"></a>

### 6.2.3.34 Ensure the audit configuration is loaded regardless of errors (Automated)

*PDF pages 940-941*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Set `-c` flag so that `auditctl` will continue loading rules in spite of an error. The exit code will not be success if any rule fails to load.

#### Rationale

The default behaviour of `auditctl` is to stop loading any further rules if it encounters an error in the rules (for example a file watcher referencing a non-existent file). This can lead to auditd running without valid rules being present. It is best to have all valid rules loaded and active rather than a subset.

#### Audit

Run the following command and verify output matches:

```
# grep -Ph -- '^\h*-c\b' /etc/audit/rules.d/*.rules | tail -1

-c
```

#### Remediation

Edit or create the file `/etc/audit/rules.d/01-initialize.rules` and add the line `-``c` at the end of the file:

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

#### References

1. GRID: NIX-00000341

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

**Potential reboot required**

If the auditing configuration is locked (`-e 2`), then `augenrules` will not warn in any way that rules could not be loaded into the running configuration. A system reboot will be required to load the rules into the running configuration.

<a id="rec-6-2-3-35"></a>

### 6.2.3.35 Ensure the audit configuration is immutable (Automated)

*PDF pages 942-943*

> **Derived for automation** (not CIS text): 1 audit rules; STIG OL08-00-030121

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Set system audit so that audit rules cannot be modified with `auditctl` . Setting the flag "-e 2" forces audit to be put in immutable mode. Audit changes can only be made on system reboot.

**Note:** This setting will require the system to be rebooted to update the active `auditd` configuration settings.

#### Rationale

In immutable mode, unauthorized users cannot execute changes to the audit system to potentially hide malicious activity and then put the audit rules back. Users would most likely notice a system reboot and that could alert administrators of an attempt to make unauthorized audit changes.

#### Audit

Run the following command and verify output matches:

```
# grep -Ph -- '^\h*-e\h+2\b' /etc/audit/rules.d/*.rules | tail -1

-e 2
```

#### Remediation

Edit or create the file `/etc/audit/rules.d/99-finalize.rules` and add the line `-e` `2` at the end of the file:

Example:

```
# printf '\n%s' "-e 2" >> /etc/audit/rules.d/99-finalize.rules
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

#### References

1. GRID: NIX-00000340

2. NIST SP 800-53 :: AU-9

3. NIST SP 800-53A :: AU-9.1

4. STIG ID: OL08-00-030121 | RULE ID: SV-248738r958434 | CAT II

5. STIG ID: RHEL-08-030121 | RULE ID: SV-230402r1017208 | CAT II

6. STIG ID: RHEL-09-654275 | RULE ID: SV-258241r1051259 | CAT II

7. STIG ID: ALMA-09-057110 | RULE ID: SV-269195r1050078 | CAT II

8. STIG ID: OL09-00-008005 | RULE ID: SV-271886r1092370 | CAT II

9. STIG ID: UBTU-24-909000 | RULE ID: SV-270832r1068399 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-6-2-3-36"></a>

### 6.2.3.36 Ensure the running and on disk configuration is the same (Manual)

*PDF pages 944-945*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The Audit system has both on disk and running configuration. It is possible for these configuration settings to differ.

**Note:** Due to the limitations of `augenrules` and `auditctl`, it is not absolutely guaranteed that loading the rule sets via `augenrules --load` will result in all rules being loaded or even that the user will be informed if there was a problem loading the rules.

#### Rationale

Configuration differences between what is currently running and what is on disk could cause unexpected problems or may give a false impression of compliance requirements.

#### Audit

**Merged rule sets**

Ensure that all rules in `/etc/audit/rules.d` have been merged into `/etc/audit/audit.rules`:

```
# augenrules --check

/usr/sbin/augenrules: No change
```

Should there be any drift, run `augenrules --load` to merge and load all rules.

#### Remediation

If the rules are not aligned across all three (running, on-disk, and merged) areas, run the following command to merge and load all rules:

```
# augenrules --load
```

Check if reboot is required.

```
if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then echo "Reboot required to load rules"; fi
```

#### References

1. GRID: NIX-00000343

2. NIST SP 800-53 Rev. 5: AU-3

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

**Potential reboot required**

If the auditing configuration is locked (`-e 2`), then `augenrules` will not warn in any way that rules could not be loaded into the running configuration. A system reboot will be required to load the rules into the running configuration.

## 6.2.4 Configure auditd File Access

Without the capability to restrict which roles and individuals can select which events are audited, unauthorized personnel may be able to prevent the auditing of critical events.

<a id="rec-6-2-4-1"></a>

### 6.2.4.1 Ensure audit log files mode is configured (Automated)

*PDF pages 947-949*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Audit log files contain information about the system and system activity.

#### Rationale

Access to audit records can reveal system and configuration data to attackers, potentially compromising its confidentiality.

#### Audit

Run the following script to verify audit log files are mode `0640` or more restrictive:

```
#!/usr/bin/env bash

{
   l_perm_mask="0137"
   if [ -e "/etc/audit/auditd.conf" ]; then
      l_audit_log_directory="$(dirname "$(awk -F= '/^\s*log_file\s*/{print $2}' /etc/audit/auditd.conf | xargs)")"
      if [ -d "$l_audit_log_directory" ]; then
         l_maxperm="$(printf '%o' $(( 0777 & ~$l_perm_mask )) )"
         a_files=()
         while IFS= read -r -d $'\0' l_file; do
            [ -e "$l_file" ] && a_files+=("$l_file")
         done < <(find "$l_audit_log_directory" -maxdepth 1 -type f -perm /"$l_perm_mask" -print0)


                if (( "${#a_files[@]}" > 0 )); then
            for l_file in "${a_files[@]}"; do
               l_file_mode="$(stat -Lc '%#a' "$l_file")"
               echo -e "\n- Audit Result:\n  ** FAIL **\n  - File: \"$l_file\" is mode: \"$l_file_mode\"\n     (should be mode: \"$l_maxperm\" or more restrictive)\n"
            done
         else
            echo -e "\n- Audit Result:\n  ** PASS **\n  - All files in \"$l_audit_log_directory\" are mode: \"$l_maxperm\" or more restrictive"
         fi
      else
         echo -e "\n- Audit Result:\n  ** FAIL **\n  - Log file directory not set in \"/etc/audit/auditd.conf\" please set log file directory"
      fi
   else
      echo -e "\n- Audit Result:\n  ** FAIL **\n  - File: \"/etc/audit/auditd.conf\" not found.\n  - ** Verify auditd is installed **"
   fi
}
```

#### Remediation

Run the following command to remove more permissive mode than `0640` from audit log files:

```
# [ -f /etc/audit/auditd.conf ] && find "$(dirname $(awk -F "=" '/^\s*log_file/ {print $2}' /etc/audit/auditd.conf | xargs))" -type f -perm /0137 -exec chmod u-x,g-wx,o-rwx {} +
```

#### References

1. GRID: NIX-00000291

2. NIST SP 800-53 Rev. 5: AU-3

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-2-4-2"></a>

### 6.2.4.2 Ensure audit log files owner is configured (Automated)

*PDF pages 950-952*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Audit log files contain information about the system and system activity.

#### Rationale

Access to audit records can reveal system and configuration data to attackers, potentially compromising its confidentiality.

#### Audit

Run the following script to verify audit log files are owned by the `root` user:

```
#!/usr/bin/env bash

{
   l_output="" l_output2=""
   if [ -e "/etc/audit/auditd.conf" ]; then
      l_audit_log_directory="$(dirname "$(awk -F= '/^\s*log_file\s*/{print $2}' /etc/audit/auditd.conf | xargs)")"
      if [ -d "$l_audit_log_directory" ]; then
         while IFS= read -r -d $'\0' l_file; do
            l_output2="$l_output2\n  - File: \"$l_file\" is owned by user: \"$(stat -Lc '%U' "$l_file")\"\n     (should be owned by user: \"root\")\n"
         done < <(find "$l_audit_log_directory" -maxdepth 1 -type f ! -user root -print0)
      else
         l_output2="$l_output2\n  - Log file directory not set in \"/etc/audit/auditd.conf\" please set log file directory"
      fi
   else
      l_output2="$l_output2\n  - File: \"/etc/audit/auditd.conf\" not found.\n  - ** Verify auditd is installed **"
   fi
   if [ -z "$l_output2" ]; then
      l_output="$l_output\n  - All files in \"$l_audit_log_directory\" are owned by user: \"root\"\n"
      echo -e "\n- Audit Result:\n  ** PASS **\n - * Correctly configured * :$l_output"
   else
      echo -e "\n- Audit Result:\n  ** FAIL **\n - * Reasons for audit failure * :$l_output2\n"
   fi
}
```

#### Remediation

Run the following command to configure the audit log files to be owned by the `root` user:

```
# [ -f /etc/audit/auditd.conf ] && find "$(dirname $(awk -F "=" '/^\s*log_file/ {print $2}' /etc/audit/auditd.conf | xargs))" -type f ! -user root -exec chown root {} +
```

#### References

1. GRID: NIX-00000292

2. NIST SP 800-53 Rev. 5: AU-3

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-2-4-3"></a>

### 6.2.4.3 Ensure audit log files group owner is configured (Automated)

*PDF pages 953-954*

> **Derived for automation** (not CIS text): systemctl restart: auditd

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Audit log files contain information about the system and system activity.

#### Rationale

Access to audit records can reveal system and configuration data to attackers, potentially compromising its confidentiality.

#### Audit

Run the following command to verify `log_group` parameter is set to either `adm` or `root` in `/etc/audit/auditd.conf`:

```
#  grep -Piws -- '^\h*log_group\h*=\h*\H+\b' /etc/audit/auditd.conf | grep -Pvi -- '(adm)'
```

Nothing should be returned

Using the path of the directory containing the audit logs, verify audit log files are owned by the "root" or "adm" group by running the following script:

```
#!/usr/bin/env bash

{
  if [ -e /etc/audit/auditd.conf ]; then
      l_fpath="$(dirname "$(awk -F "=" '/^\s*log_file/ {print $2}' /etc/audit/auditd.conf | xargs)")"
      find -L "$l_fpath" -not -path "$l_fpath"/lost+found -type f \( ! -group root -a ! -group adm \) -exec ls -l {} +
   fi
}
```

Nothing should be returned

#### Remediation

Run the following command to configure the audit log files to be group owned by `adm`:

```
# find $(dirname $(awk -F"=" '/^\s*log_file/ {print $2}' /etc/audit/auditd.conf | xargs)) -type f \( ! -group adm -a ! -group root \) -exec chgrp adm {} +
```

Run the following command to set the `log_group` parameter in the audit configuration file to `log_group = adm`:

```
# sed -ri 's/^\s*#?\s*log_group\s*=\s*\S+(\s*#.*)?.*$/log_group = adm\1/' /etc/audit/auditd.conf
```

Run the following command to restart the audit daemon to reload the configuration file:

```
# systemctl restart auditd
```

#### References

1. GRID: NIX-00000290

2. NIST SP 800-53 Rev. 5: AU-3

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-2-4-4"></a>

### 6.2.4.4 Ensure the audit log file directory mode is configured (Automated)

*PDF pages 955-957*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The audit log directory contains audit log files.

#### Rationale

Audit information includes all information including: audit records, audit settings and audit reports. This information is needed to successfully audit system activity. This information must be protected from unauthorized modification or deletion. If this information were to be compromised, forensic analysis and discovery of the true source of potentially malicious system activity is impossible to achieve.

#### Audit

Run the following script to verify the audit log directory is mode 0750 or more restrictive:

```
#!/usr/bin/env bash

{
   l_perm_mask="0027"
   if [ -e "/etc/audit/auditd.conf" ]; then
      l_audit_log_directory="$(dirname "$(awk -F= '/^\s*log_file\s*/{print $2}' /etc/audit/auditd.conf | xargs)")"
      if [ -d "$l_audit_log_directory" ]; then
         l_maxperm="$(printf '%o' $(( 0777 & ~$l_perm_mask )) )"
         l_directory_mode="$(stat -Lc '%#a' "$l_audit_log_directory")"
         if [ $(( $l_directory_mode & $l_perm_mask )) -gt 0 ]; then
            echo -e "\n- Audit Result:\n  ** FAIL **\n  - Directory: \"$l_audit_log_directory\" is mode: \"$l_directory_mode\"\n     (should be mode: \"$l_maxperm\" or more restrictive)\n"
         else
            echo -e "\n- Audit Result:\n  ** PASS **\n  - Directory: \"$l_audit_log_directory\" is mode: \"$l_directory_mode\"\n     (should be mode: \"$l_maxperm\" or more restrictive)\n"
         fi
      else
         echo -e "\n- Audit Result:\n  ** FAIL **\n  - Log file directory not set in \"/etc/audit/auditd.conf\" please set log file directory"
      fi
   else
      echo -e "\n- Audit Result:\n  ** FAIL **\n  - File: \"/etc/audit/auditd.conf\" not found\n  - ** Verify auditd is installed **"
   fi
}
```

#### Remediation

Run the following command to configure the audit log directory to have a mode of "0750" or less permissive:

```
# chmod g-w,o-rwx "$(dirname "$(awk -F= '/^\s*log_file\s*/{print $2}' /etc/audit/auditd.conf | xargs)")"
```

#### Default Value

750

#### References

1. GRID: NIX-00000342

2. NIST SP 800-53 Rev. 5: AU-3

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-2-4-5"></a>

### 6.2.4.5 Ensure audit configuration files mode is configured (Automated)

*PDF pages 958-959*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Audit configuration files control auditd and what events are audited.

#### Rationale

Access to the audit configuration files could allow unauthorized personnel to prevent the auditing of critical events.

Misconfigured audit configuration files may prevent the auditing of critical events or impact the system's performance by overwhelming the audit log. Misconfiguration of the audit configuration files may also make it more difficult to establish and investigate events relating to an incident.

#### Audit

Run the following script to verify that the audit configuration files are mode `0640` or more restrictive:

```
#!/usr/bin/env bash

{
   l_output="" l_output2="" l_perm_mask="0137"
   l_maxperm="$( printf '%o' $(( 0777 & ~$l_perm_mask )) )"
   while IFS= read -r -d $'\0' l_fname; do
      l_mode=$(stat -Lc '%#a' "$l_fname")
      if [ $(( "$l_mode" & "$l_perm_mask" )) -gt 0 ]; then
         l_output2="$l_output2\n - file: \"$l_fname\" is mode: \"$l_mode\" (should be mode: \"$l_maxperm\" or more restrictive)"
      fi
   done < <(find /etc/audit/ -type f \( -name "*.conf" -o -name '*.rules' \) -print0)
   if [ -z "$l_output2" ]; then
      echo -e "\n- Audit Result:\n  ** PASS **\n - All audit configuration files are mode: \"$l_maxperm\" or more restrictive"
   else
      echo -e "\n- Audit Result:\n  ** FAIL **\n$l_output2"
   fi
}
```

#### Remediation

Run the following command to remove more permissive mode than `0640` from the audit configuration files:

```
# find /etc/audit/ -type f \( -name '*.conf' -o -name '*.rules' \) -exec chmod u-x,g-wx,o-rwx {} +
```

#### References

1. GRID: NIX-00000288

2. NIST SP 800-53 Rev. 5: AU-3

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-2-4-6"></a>

### 6.2.4.6 Ensure audit configuration files owner is configured (Automated)

*PDF pages 960-961*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Audit configuration files control auditd and what events are audited.

#### Rationale

Access to the audit configuration files could allow unauthorized personnel to prevent the auditing of critical events.

Misconfigured audit configuration files may prevent the auditing of critical events or impact the system's performance by overwhelming the audit log. Misconfiguration of the audit configuration files may also make it more difficult to establish and investigate events relating to an incident.

#### Audit

Run the following command to verify that the audit configuration files are owned by the root user:

```
# find /etc/audit/ -type f \( -name '*.conf' -o -name '*.rules' \) ! -user root
```

Nothing should be returned

#### Remediation

Run the following command to change ownership to `root` user:

```
# find /etc/audit/ -type f \( -name '*.conf' -o -name '*.rules' \) ! -user root -exec chown root {} +
```

#### References

1. GRID: NIX-00000289

2. NIST SP 800-53 Rev. 5: AU-3

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-2-4-7"></a>

### 6.2.4.7 Ensure audit configuration files group owner is configured (Automated)

*PDF pages 962-963*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Audit configuration files control auditd and what events are audited.

#### Rationale

Access to the audit configuration files could allow unauthorized personnel to prevent the auditing of critical events.

Misconfigured audit configuration files may prevent the auditing of critical events or impact the system's performance by overwhelming the audit log. Misconfiguration of the audit configuration files may also make it more difficult to establish and investigate events relating to an incident.

#### Audit

Run the following command to verify that the audit configuration files are owned by the group `root`:

```
# find /etc/audit/ -type f \( -name '*.conf' -o -name '*.rules' \) ! -group root
```

Nothing should be returned

#### Remediation

Run the following command to change group to `root`:

```
# find /etc/audit/ -type f \( -name '*.conf' -o -name '*.rules' \) ! -group root -exec chgrp root {} +
```

#### References

1. GRID: NIX-00000287

2. NIST SP 800-53 Rev. 5: AU-3

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-2-4-8"></a>

### 6.2.4.8 Ensure audit tools mode is configured (Automated)

*PDF pages 964-966*

> **Derived for automation** (not CIS text): /sbin/auditctl mode=go-w; /sbin/aureport mode=go-w; /sbin/ausearch mode=go-w

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Audit tools include, but are not limited to, vendor-provided and open source audit tools needed to successfully view and manipulate audit information system activity and records. Audit tools include custom queries and report generators.

#### Rationale

Protecting audit information includes identifying and protecting the tools used to view and manipulate log data. Protecting audit tools is necessary to prevent unauthorized operation on audit information.

#### Audit

Run the following script to verify the audit tools are mode `0755` or more restrictive:

```
#!/usr/bin/env bash

{
   l_output="" l_output2="" l_perm_mask="0022"
   l_maxperm="$( printf '%o' $(( 0777 & ~$l_perm_mask )) )"
   a_audit_tools=("/sbin/auditctl" "/sbin/aureport" "/sbin/ausearch" "/sbin/auditd" "/sbin/augenrules")
   for l_audit_tool in "${a_audit_tools[@]}"; do
      l_mode="$(stat -Lc '%#a' "$l_audit_tool")"
      if [ $(( "$l_mode" & "$l_perm_mask" )) -gt 0 ]; then
         l_output2="$l_output2\n - Audit tool \"$l_audit_tool\" is mode: \"$l_mode\" and should be mode: \"$l_maxperm\" or more restrictive"
      else
         l_output="$l_output\n - Audit tool \"$l_audit_tool\" is correctly configured to mode: \"$l_mode\""
      fi
   done
   if [ -z "$l_output2" ]; then
      echo -e "\n- Audit Result:\n  ** PASS **\n - * Correctly configured * :$l_output"
   else
      echo -e "\n- Audit Result:\n  ** FAIL **\n - * Reasons for audit failure * :$l_output2\n"
      [ -n "$l_output" ] && echo -e "\n - * Correctly configured * :\n$l_output\n"
   fi
   unset a_audit_tools
}
```

#### Remediation

Run the following command to remove more permissive mode from the audit tools:

```
# chmod go-w /sbin/auditctl /sbin/aureport /sbin/ausearch /sbin/auditd /sbin/augenrules
```

#### References

1. GRID: NIX-00000297

2. NIST SP 800-53 Rev. 5: AU-3

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-2-4-9"></a>

### 6.2.4.9 Ensure audit tools owner is configured (Automated)

*PDF pages 967-968*

> **Derived for automation** (not CIS text): /sbin/auditctl owner=root; /sbin/aureport owner=root; /sbin/ausearch owner=root

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Audit tools include, but are not limited to, vendor-provided and open source audit tools needed to successfully view and manipulate audit information system activity and records. Audit tools include custom queries and report generators.

#### Rationale

Protecting audit information includes identifying and protecting the tools used to view and manipulate log data. Protecting audit tools is necessary to prevent unauthorized operation on audit information.

#### Audit

Run the following command to verify the audit tools are owned by the `root` user:

```
# stat -Lc "%n %U" /sbin/auditctl /sbin/aureport /sbin/ausearch /sbin/auditd /sbin/augenrules | awk '$2 != "root" {print}'
```

Nothing should be returned

#### Remediation

Run the following command to change the owner of the audit tools to the `root` user:

```
# chown root /sbin/auditctl /sbin/aureport /sbin/ausearch /sbin/auditd /sbin/augenrules
```

#### References

1. GRID: NIX-00000298

2. NIST SP 800-53 Rev. 5: AU-3

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-2-4-10"></a>

### 6.2.4.10 Ensure audit tools group owner is configured (Automated)

*PDF pages 969-970*

> **Derived for automation** (not CIS text): /sbin/auditctl group=root; /sbin/aureport group=root; /sbin/ausearch group=root

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Audit tools include, but are not limited to, vendor-provided and open source audit tools needed to successfully view and manipulate audit information system activity and records. Audit tools include custom queries and report generators.

#### Rationale

Protecting audit information includes identifying and protecting the tools used to view and manipulate log data. Protecting audit tools is necessary to prevent unauthorized operation on audit information.

#### Audit

Run the following command to verify the audit tools are owned by the group `root`

```
# stat -Lc "%n %G" /sbin/auditctl /sbin/aureport /sbin/ausearch /sbin/auditd /sbin/augenrules | awk '$2 != "root" {print}'
```

Nothing should be returned

#### Remediation

Run the following command to change group ownership to the group `root`:

```
# chgrp root /sbin/auditctl /sbin/aureport /sbin/ausearch /sbin/auditd /sbin/augenrules
```

#### References

1. GRID: NIX-00000296

2. NIST SP 800-53 Rev. 5: AU-3

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

## 6.3 Configure Integrity Checking

AIDE is a file integrity checking tool, similar in nature to Tripwire. While it cannot prevent intrusions, it can detect unauthorized changes to configuration files by alerting when the files are changed. When setting up AIDE, decide internally what the site policy will be concerning integrity checking. Review the AIDE quick start guide and AIDE documentation before proceeding.

<a id="rec-6-3-1"></a>

### 6.3.1 Ensure AIDE is installed (Automated)

*PDF pages 972-973*

> **Derived for automation** (not CIS text): packages query: aide aide-common; packages install: aide aide-common; STIG UBTU-20-010450

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

AIDE takes a snapshot of filesystem state including modification times, permissions, and file hashes which can then be used to compare against the current state of the filesystem to detect modifications to the system.

#### Rationale

By monitoring the filesystem state compromised files can be detected to prevent or limit the exposure of accidental or malicious misconfigurations or modified binaries.

#### Audit

Run the following command to verify `aide` is installed:

```
# dpkg-query -s aide &>/dev/null && echo "aide is installed"

aide is installed
```

Run the following command to verify `aide-common` is installed:

```
# dpkg-query -s aide-common &>/dev/null && echo "aide-common is installed"

aide-common is installed
```

#### Remediation

Install AIDE using the appropriate package manager or manual installation:

```
# apt install aide aide-common
```

Configure AIDE as appropriate for your environment. Consult the AIDE documentation for options.

Run the following commands to initialize AIDE:

```
# aideinit
# mv /var/lib/aide/aide.db.new /var/lib/aide/aide.db
```

#### References

1. GRID: NIX-00000347

2. NIST SP 800-53 Rev. 5: AU-2

3. STIG ID: UBTU-20-010450 | Rule ID: SV-238371r958944 | CAT II

4. STIG ID: UBTU-22-651010 | Rule ID: SV-260582r958944 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.14 Log Sensitive Data Access<br>Log sensitive data access, including modification and disposal. |  |  | ● |
| v7 | 14.9 Enforce Detail Logging for Access or Changes to Sensitive Data<br>Enforce detailed audit logging for access to sensitive data or changes to sensitive data (utilizing tools such as File Integrity Monitoring or Security Information and Event Monitoring). |  |  | ● |

#### Additional Information

The prelinking feature can interfere with AIDE because it alters binaries to speed up their start up times. Run `prelink -ua` to restore the binaries to their prelinked state, thus avoiding false positives from AIDE.

<a id="rec-6-3-2"></a>

### 6.3.2 Ensure filesystem integrity is regularly checked (Automated)

*PDF pages 974-975*

> **Derived for automation** (not CIS text): systemctl is-active: dailyaidecheck.timer; systemctl unmask: dailyaidecheck.timer dailyaidecheck.service; systemctl enable --now: dailyaidecheck.timer

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Periodic checking of the filesystem integrity is needed to detect changes to the filesystem.

#### Rationale

Periodic file checking allows the system administrator to determine on a regular basis if critical files have been changed in an unauthorized fashion.

#### Audit

Run the following command:

```
# systemctl list-unit-files | awk '$1~/^dailyaidecheck\.(timer|service)$/{print $1 "\t" $2}'
```

Example output:

```
dailyaidecheck.service  static
dailyaidecheck.timer    enabled
```

Verify `dailyaidecheck.timer` is `enabled` and `dailyaidecheck.service` is either `static` or `enabled`.

Run the following command to verify `dailyaidecheck.timer` is `active`:

```
# systemctl is-active dailyaidecheck.timer

active
```

#### Remediation

Run the following command to unmask `dailyaidecheck.timer` and `dailyaidecheck.service`:

```
# systemctl unmask dailyaidecheck.timer dailyaidecheck.service
```

Run the following command to enable and start `dailyaidecheck.timer`:

```
# systemctl --now enable dailyaidecheck.timer
```

#### References

1. GRID: NIX-00000349

2. https://github.com/konstruktoid/hardening/blob/master/config/aidecheck.service

3. https://github.com/konstruktoid/hardening/blob/master/config/aidecheck.timer

4. NIST SP 800-53 Rev. 5: AU-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.14 Log Sensitive Data Access<br>Log sensitive data access, including modification and disposal. |  |  | ● |
| v7 | 14.9 Enforce Detail Logging for Access or Changes to Sensitive Data<br>Enforce detailed audit logging for access to sensitive data or changes to sensitive data (utilizing tools such as File Integrity Monitoring or Security Information and Event Monitoring). |  |  | ● |

#### Additional Information

The checking in this recommendation occurs every day at 5am. Alter the frequency and time of the checks in compliance with site policy

systemd timers, timer file `aidecheck.timer` and service file `aidecheck.service`, have been included as an optional alternative to using `cron`

Ubuntu advises using `/usr/bin/aide.wrapper` rather than calling `/usr/bin/aide` directly in order to protect the database and prevent conflicts

<a id="rec-6-3-3"></a>

### 6.3.3 Ensure cryptographic mechanisms are used to protect the integrity of audit tools (Automated)

*PDF pages 976-979*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Audit tools include, but are not limited to, vendor-provided and open source audit tools needed to successfully view and manipulate audit information system activity and records. Audit tools include custom queries and report generators.

`aide.conf` is case-sensitive. Leading and trailing white spaces are ignored. Each config lines must end with new line.

`AIDE` uses the backslash character `\` as escape character for ' ' (space), '@' and '' (backslash) (e.g. '\ ' or '@'). To literally match a '' in a file path with a regular expression you have to escape the backslash twice (i.e. '\\').

There are three types of lines in `aide.conf`:

- The configuration options which are used to set configuration parameters and define groups.

- (restricted) rules that are used to indicate which files are added to the database.

- Macro lines define or undefine variables within the config file.

**Note:** Lines beginning with `#` are ignored as comments.

`@@include` <FILE> - Include <FILE>.

- The content of the file is used as if it were inserted in this part of the config file.

- The maximum depth of nested includes is 16.

`@@include <DIRECTORY> <REGEX> - [RULE_PREFIX] (added in AIDE v0.17)

- Include all (regular) files found in <DIRECTORY> matching regular expression <REGEX> (sub-directories are ignored).

- The file are included in lexical sort order.

- If `RULE_PREFIX` is set, all rules included by the statement are prefixed with given <RULE_PREFIX> (added in AIDE v0.18). Prefixes from nested include statements are concatenated.

- The content of the files is used as if it were inserted in this part of the config file.

`@x_include`:

- is identical to `@@include`, except that if a config file is executable is is run and the output is used as config.

- If the executable file exits with status greater than zero or writes to stderr aide stops with an error.

- For security reasons <DIRECTORY> and each executable config file must be owned by the current user or root. They must not be group- or world-writable.

- `@@x_include _<FILE>_` (added in AIDE v0.17):

- `@@x_include <DIRECTORY> <REGEX> [RULE_PREFIX] (added in AIDE v0.17)

`@@x_include_setenv` <VAR> <VALUE> (added in AIDE v0.17)

- Adds the variable <VAR> with the value <VALUE> to the environment used for config file execution.

- Environment variable names are limited to alphanumeric characters (A-Za-z0-9) and the underscore '_' and must not begin with a digit.

#### Rationale

Protecting the integrity of the tools used for auditing purposes is a critical step toward ensuring the integrity of audit information. Audit information includes all information (e.g., audit records, audit settings, and audit reports) needed to successfully audit information system activity.

Attackers may replace the audit tools or inject code into the existing tools with the purpose of providing the capability to hide or erase system activity from the audit logs.

Audit tools should be cryptographically signed in order to provide the capability to identify when the audit tools have been modified, manipulated, or replaced. An example is a checksum hash of the file or files.

#### Audit

Verify that Advanced Intrusion Detection Environment (AIDE) is properly configured .

Run the following script to verify:

- AIDE is configured to use cryptographic mechanisms to protect the integrity of audit tools:

- The following audit tool files include the options "p, i, n, u, g, s, b, acl, xattrs and sha512" `o` auditctl `o` auditd `o` ausearch `o` aureport `o` augenrules

```
#!/usr/bin/env bash

{
   a_output=() a_output2=() l_tool_dir="$(readlink -f /sbin)"
   a_items=("p" "i" "n" "u" "g" "s" "b" "acl" "xattrs" "sha512")
   l_aide_cmd="$(whereis aide | awk '{print $2}')"
   a_audit_files=("auditctl" "auditd" "ausearch" "aureport" "augenrules")
   if [ -f "$l_aide_cmd" ] && command -v "$l_aide_cmd" &>/dev/null; then
      a_aide_conf_files=("$(find -L /etc -type f -name 'aide.conf')")
      f_file_par_chk()
      {
         a_out2=()
         for l_item in "${a_items[@]}"; do
            ! grep -Psiq -- '(\h+|\+)'"$l_item"'(\h+|\+)' <<< "$l_out" && \
            a_out2+=("  - Missing the \"$l_item\" option")
         done
         if [ "${#a_out2[@]}" -gt "0" ]; then
            a_output2+=(" - Audit tool file: \"$l_file\"" "${a_out2[@]}")
         else
            a_output+=(" - Audit tool file: \"$l_file\" includes:" " \"${a_items[*]}\"")
         fi
      }
      for l_file in "${a_audit_files[@]}"; do
         if [ -f "$l_tool_dir/$l_file" ]; then
            l_out="$("$l_aide_cmd" --config "${a_aide_conf_files[@]}" -p f:"$l_tool_dir/$l_file")"
            f_file_par_chk
         else
            a_output+=("  - Audit tool file \"$l_file\" doesn't exist")
         fi
      done
   else
      a_output2+=("  - The command \"aide\" was not found"  "    Please install AIDE")
   fi
   if [ "${#a_output2[@]}" -le 0 ]; then
      printf '%s\n' "" "- Audit Result:" "  ** PASS **" "${a_output[@]}" ""
   else
      printf '%s\n' "" "- Audit Result:" "  ** FAIL **" " - Reason(s) for audit failure:" "${a_output2[@]}"
      [ "${#a_output[@]}" -gt 0 ] && printf '%s\n' "" "- Correctly set:" "${a_output[@]}" ""
   fi
}
```

**Note:** The script is written to read the "winning" configuration setting, to include any configuration settings in files included as part of the `@@x_include` setting.

#### Remediation

Run the following command to determine the absolute path to the non-symlinked version on the audit tools:

```
# readlink -f /sbin
```

The output will be either `/usr/sbin` **- OR -** `/sbin`. Ensure the correct path is used.

Edit `/etc/aide/aide.conf` and add or update the following selection lines replacing `<PATH>` with the correct path returned in the command above:

```
# Audit Tools
<PATH>/auditctl p+i+n+u+g+s+b+acl+xattrs+sha512
<PATH>/auditd p+i+n+u+g+s+b+acl+xattrs+sha512
<PATH>/ausearch p+i+n+u+g+s+b+acl+xattrs+sha512
<PATH>/aureport p+i+n+u+g+s+b+acl+xattrs+sha512
<PATH>/augenrules p+i+n+u+g+s+b+acl+xattrs+sha512
```

Example

```
# printf '%s\n' "" "# Audit Tools" "$(readlink -f /sbin/auditctl) p+i+n+u+g+s+b+acl+xattrs+sha512" "$(readlink -f /sbin/auditd) p+i+n+u+g+s+b+acl+xattrs+sha512" "$(readlink -f /sbin/ausearch) p+i+n+u+g+s+b+acl+xattrs+sha512" "$(readlink -f /sbin/aureport) p+i+n+u+g+s+b+acl+xattrs+sha512" "$(readlink -f /sbin/augenrules) p+i+n+u+g+s+b+acl+xattrs+sha512" >> /etc/aide/aide.conf
```

**Note: - IF -** `/etc/aide/aide.conf` includes a `@@x_include` statement:

- <DIRECTORY> and each executable config file must be owned by the current user or root

- They must not be group or world-writable

Example:

```
@@x_include /etc/aide.conf.d ^[a-zA-Z0-9_-]+$
```

#### References

1. GRID: NIX-00000348

2. AIDE.CONF(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
