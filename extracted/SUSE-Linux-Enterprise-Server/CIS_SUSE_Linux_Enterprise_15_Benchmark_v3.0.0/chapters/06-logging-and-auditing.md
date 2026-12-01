# CIS SUSE Linux Enterprise 15 Benchmark v3.0.0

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

This section will cover the minimum best practices for the usage of **either** `rsyslog` **-** **OR -** `journald`. The recommendations are written such that each is wholly independent of each other and **only one is implemented**.

- If your organization makes use of an enterprise wide logging system completely outside of `rsyslog` or `journald`, then the following recommendations do not directly apply. However, the principals of the recommendations should be followed regardless of what solution is implemented. If the enterprise solution incorporates either of these tools, careful consideration should be given to the following recommendations to determine exactly what applies.

- Should your organization make use of both `rsyslog` and `journald`, take care how the recommendations may or may not apply to you.

**What is not covered**

- Enterprise logging systems not utilizing `rsyslog` or `journald`. As logging is very situational and dependent on the local environment, not everything can be covered here.

- Transport layer security should be applied to all remote logging functionality. Both `rsyslog` and `journald` supports secure transport and should be configured as such.

- The log server. There are a multitude of reasons for a centralized log server (and keeping a short period logging on the local system), but the log server is out of scope for these recommendations.

## 6.1.1 Configure journald

`systemd-journald` is a system service that collects and stores logging data. It creates and maintains structured, indexed journals based on logging information that is received from a variety of sources:

- Kernel log messages, via kmsg

- Simple system log messages, via the libc syslog call

- Structured system log messages via the native Journal API

- Standard output and standard error of service units

- Audit records, originating from the kernel audit subsystem The daemon will implicitly collect numerous metadata fields for each log messages in a secure and unfakeable way. See systemd.journal-fields man page for more information about the collected metadata.

The journal service stores log data either persistently below `/var/log/journal` or in a volatile way below `/run/log/journal/`. By default, log data is stored persistently if `/var/log/journal/` exists during boot, with an implicit fallback to volatile storage. Use `Storage=` in `journald.conf` to configure where log data is placed, independently of the existence of `/var/log/journal/`.

On systems where `/var/log/journal/` does not exist but where persistent logging is desired, and the default `journald.conf` is used, it is sufficient to create the directory and ensure it has the correct access modes and ownership.

**Note:** `systemd-journald.service` must be configured appropriately for either `journald` **- OR -** `rsyslog` to operate effectively.

<a id="rec-6-1-1-1"></a>

### 6.1.1.1 Ensure journald service is active (Automated)

*PDF pages 736-737*

> **Derived for automation** (not CIS text): systemctl is-enabled: systemd-journald.service; systemctl is-active: systemd-journald.service; systemctl unmask: systemd-journald.service; systemctl start: systemd-journald.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Ensure that the `systemd-journald` service is enabled to allow capturing of logging events.

#### Rationale

If the `systemd-journald` service is not enabled to start on boot, the system will not capture logging events.

#### Audit

Run the following command to verify `systemd-journald` is enabled:

```
# systemctl is-enabled systemd-journald.service

static
```

**Note:** By default the `systemd-journald` service does not have an `[Install]` section and thus cannot be enabled / disabled. It is meant to be referenced as `Requires` or `Wants` by other unit files. As such, if the status of `systemd-journald` is not `static`, investigate why

Run the following command to verify `systemd-journald` is active:

```
# systemctl is-active systemd-journald.service

active
```

#### Remediation

Run the following commands to unmask and start `systemd-journald.service`

```
# systemctl unmask systemd-journald.service
# systemctl start systemd-journald.service
```

#### References

1. GRID: NIX-00000268

2. NIST SP 800-53:rev5:AU-12 a

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

<a id="rec-6-1-1-2"></a>

### 6.1.1.2 Ensure systemd-journal-remote service is not in use (Automated)

*PDF pages 738-739*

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

#### Audit

Run the following command to verify `systemd-journal-remote.socket` and `systemd-journal-remote.service` are not enabled:

```
# systemctl is-enabled systemd-journal-remote.socket systemd-journal-remote.service | grep -P -- '^enabled'
```

Nothing should be returned

Run the following command to verify `systemd-journal-remote.socket` and `systemd-journal-remote.service` are not active:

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

2. NIST SP 800-53:rev5:CM-7 b

3. NIST CSF 2.0: PR.PS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-6-1-1-3"></a>

### 6.1.1.3 Ensure journald ForwardToSyslog is disabled (Automated)

*PDF pages 740-742*

> **Derived for automation** (not CIS text): systemctl reload: systemd-journald

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Data from `journald` should be kept in the confines of the service and not forwarded to other services.

#### Rationale

**- IF -** `journald` is the method for capturing logs, all logs of the system should be handled by `journald` and not forwarded to other logging mechanisms.

**Note:** This recommendation **only applies if** `journald` **is the chosen method for** **client side logging**. Do not apply this recommendation if `rsyslog` is used.

#### Audit

**- IF -** `journald` is the method for capturing logs

Run the following script to verify `ForwardToSyslog` in not set to `yes`:

```
#!/usr/bin/env bash

{
   l_analyze_cmd="$(readlink -e /bin/systemd-analyze || \
   readlink -e /usr/bin/systemd-analyze)"
   l_conf_file="systemd/journald.conf" l_block="Journal"
   l_option="ForwardToSyslog" l_option_value="no" a_output=()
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

**- IF -** `rsyslog` is the preferred method for capturing logs, this section and Recommendation should be skipped and the "Configure rsyslog" section followed.

**- IF -** `journald` is the preferred method for capturing logs:

Set the following parameter in the `[Journal]` section in `/etc/systemd/journald.conf` or a file in `/etc/systemd/journald.conf.d/` ending in `.conf`:

```
ForwardToSyslog=no
```

Example:

```
#!/usr/bin/env bash

{
   [ ! -d /etc/systemd/journald.conf.d/ ] && mkdir -p /etc/systemd/journald.conf.d/
   if grep -Psq -- '^\h*\[Journal\]' /etc/systemd/journald.conf.d/60-journald.conf; then
      printf '%s\n' "" "ForwardToSyslog=no" >> /etc/systemd/journald.conf.d/60-journald.conf
   else
      printf '%s\n' "" "[Journal]" "ForwardToSyslog=no" >> /etc/systemd/journald.conf.d/60-journald.conf
   fi
}
```

**Note:** Drop-in configuration files have higher precedence and override the main configuration file. Files in the `*.conf.d/` configuration subdirectories are sorted by their filename in lexicographic order, regardless of in which of the subdirectories they reside. When multiple files specify the same option, for options which accept just a single value, the entry in the file sorted last takes precedence, and for options which accept a list of values, entries are collected as they occur in the sorted files.

Run to following command to update the parameters in the service:

```
# systemctl reload-or-restart systemd-journald
```

#### Default Value

ForwardToSyslog=no

#### References

1. GRID: NIX-00000264

2. NIST SP 800-53:rev5:CM-7 b

3. NIST CSF 2.0: PR.PS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-6-1-1-4"></a>

### 6.1.1.4 Ensure journald Compress is configured (Automated)

*PDF pages 743-745*

> **Derived for automation** (not CIS text): systemctl reload: systemd-journald

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The journald system includes the capability of compressing overly large files to avoid filling up the system with logs or making the logs unmanageably large.

#### Rationale

Uncompressed large files may unexpectedly fill a filesystem leading to resource unavailability. Compressing logs prior to write can prevent sudden, unexpected filesystem impacts.

**Note:** This recommendation **only applies if** `journald` **is the chosen method for** **client side logging**. Do not apply this recommendation if `rsyslog` is used.

#### Audit

Run the following command to verify `Compress` is set to `yes`:

```
# systemd-analyze cat-config systemd/journald.conf systemd/journald.conf.d/* | grep -E "^Compress=yes"

Compress=yes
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
   [ ! -d /etc/systemd/journald.conf.d/ ] && mkdir /etc/systemd/journald.conf.d/
   if grep -Psq -- '^\h*\[Journal\]' /etc/systemd/journald.conf.d/60-journald.conf; then
      printf '%s\n' "Compress=yes" >> /etc/systemd/journald.conf.d/60-journald.conf
   else
      printf '%s\n' "[Journal]" "Compress=yes" >> /etc/systemd/journald.conf.d/60-journald.conf
   fi
}
```

**Note:** If this setting appears in a canonically later file, or later in the same file, the setting will be overwritten

Run to following command to update the parameters in the service:

```
# systemctl reload-or-restart systemd-journald
```

#### References

1. GRID: NIX-00000263

2. NIST SP 800-53:rev5:AU-4

3. NIST CSF 2.0: PR.IR-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. | ● | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

<a id="rec-6-1-1-5"></a>

### 6.1.1.5 Ensure journald Storage is configured (Automated)

*PDF pages 746-748*

> **Derived for automation** (not CIS text): systemctl reload: systemd-journald

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Data from journald may be stored in volatile memory or persisted locally on the server. Logs in memory will be lost upon a system reboot. By persisting logs to local disk on the server they are protected from loss due to a reboot.

#### Rationale

Writing log data to disk will provide the ability to forensically reconstruct events which may have impacted the operations or security of a system even after a system crash or reboot.

**Note:** This recommendation **only applies if** `journald` **is the chosen method for** **client side logging**. Do not apply this recommendation if `rsyslog` is used.

#### Audit

Run the following command to verify `Storage` is set to `persistent`:

```
# systemd-analyze cat-config systemd/journald.conf systemd/journald.conf.d/* | grep -E "^Storage=persistent"

Storage=persistent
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
   [ ! -d /etc/systemd/journald.conf.d/ ] && mkdir /etc/systemd/journald.conf.d/
   if grep -Psq -- '^\h*\[Journal\]' /etc/systemd/journald.conf.d/60-journald.conf; then
      printf '%s\n' "Storage=persistent" >> /etc/systemd/journald.conf.d/60-journald.conf
   else
      printf '%s\n' "[Journal]" "Storage=persistent" >> /etc/systemd/journald.conf.d/60-journald.conf
   fi
}
```

**Note:** If this setting appears in a canonically later file, or later in the same file, the setting will be overwritten

Run to following command to update the parameters in the service:

```
# systemctl reload-or-restart systemd-journald
```

#### References

1. GRID: NIX-00000270

2. NIST SP 800-53:rev5:AU-11

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.10 Retain Audit Logs<br>Retain audit logs across enterprise assets for a minimum of 90 days. |  | ● | ● |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-6-1-1-6"></a>

### 6.1.1.6 Ensure journald log file rotation is configured (Manual)

*PDF pages 749-751*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Journald includes the capability of rotating log files regularly to avoid filling up the system with logs or making the logs unmanageably large. The file `/etc/systemd/journald.conf` is the configuration file used to specify how logs generated by Journald should be rotated.

#### Rationale

By keeping the log files smaller and more manageable, a system administrator can easily archive these files to another system and spend less time looking through inordinately large log files.

#### Audit

Review `/etc/systemd/journald.conf` and files in the `/etc/systemd/journald.conf.d/` directory ending in `.conf`. Verify logs are rotated according to site policy. The specific parameters for log rotation are:

```
SystemMaxUse=
SystemKeepFree=
RuntimeMaxUse=
RuntimeKeepFree=
MaxFileSec=
```

#### Remediation

Edit `/etc/systemd/journald.conf` or a file ending in `.conf` the `/etc/systemd/journald.conf.d/` directory. Set the following parameters in the `[Journal]` section to ensure logs are rotated according to site policy. The settings should be carefully understood as there are specific edge cases and prioritization of parameters.

The specific parameters for log rotation are:

```
SystemMaxUse=
SystemKeepFree=
RuntimeMaxUse=
RuntimeKeepFree=
MaxFileSec=
```

**Note:** If these settings appear in a canonically later file, or later in the same file, the setting will be overwritten

#### References

1. GRID: NIX-00000267

2. NIST SP 800-53:rev5:AU-4

3. NIST CSF 2.0: PR.IR-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. | ● | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

#### Additional Information

See `man 5 journald.conf` for detailed information regarding the parameters in use.

<a id="rec-6-1-1-7"></a>

### 6.1.1.7 Ensure journald log file access is configured (Manual)

*PDF pages 752-755*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Journald will create logfiles that do not already exist on the system. This setting controls what permissions will be applied to these newly created files.

#### Rationale

It is important to ensure that log files have the correct permissions to ensure that sensitive data is archived and protected.

#### Audit

First determine if there is an override file `/etc/tmpfiles.d/systemd.conf`. If so, this file will override all default settings as defined in `/usr/lib/tmpfiles.d/systemd.conf` and should be inspected.

If no override file exists, inspect the default `/usr/lib/tmpfiles.d/systemd.conf` against the site specific requirements.

Ensure that file permissions are mode `0640` or more restrictive.

Run the following script to verify if an override file exists or not and if the files permissions are mode `640` or more restrictive:

```
#!/usr/bin/env bash

{
    l_output="" file_path=""
    # Check for the existence of an override file
    if [ -f /etc/tmpfiles.d/systemd.conf ]; then
        file_path="/etc/tmpfiles.d/systemd.conf"
    elif [ -f /usr/lib/tmpfiles.d/systemd.conf ]; then
        file_path="/usr/lib/tmpfiles.d/systemd.conf"
    fi
    if [ -n "$file_path" ]; then # Ensure a file path is found
        higher_permissions_found=false  # Initialize a flag to check if higher permissions are found
        # Read the file line by line and check for permissions higher than 0640
        while IFS= read -r line; do
            if echo "$line" | grep -Piq '^\s*[a-z]+\s+[^\s]+\s+0*([6-7][4-7][1-7]|7[0-7][0-7])\s+'; then
                higher_permissions_found=true
                break
            fi
        done < "$file_path"
        if $higher_permissions_found; then
            echo -e "\n - permissions other than 0640 found in $file_path"
                        l_output="$l_output\n - Inspect $file_path"
        else
            echo -e "All permissions inside $file_path are 0640 or more restrictive."
        fi
    fi
   if [ -z "$l_output" ]; then # Provide output from checks
      echo -e "\n- Audit Result:\n  ** PASS **\n$file_path exists and has correct permissions set\n"
   else
      echo -e "\n- Audit Result:\n  ** REVIEW **\n$l_output\n - Review permissions to ensure they are set IAW site policy"
   fi
}
```

#### Remediation

If the default configuration is not appropriate for the site specific requirements, copy `/usr/lib/tmpfiles.d/systemd.conf` to `/etc/tmpfiles.d/systemd.conf` and modify as required. Requirements is either `0640` or site policy if that is less restrictive.

#### References

1. GRID: NIX-00000266

2. NIST SP 800-53:rev5:AU-9 a

3. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

See `man 5 tmpfiles.d` for detailed information on the permission sets for the relevant log files. Further information with examples can be found at https://www.freedesktop.org/software/systemd/man/tmpfiles.d.html

## 6.1.2 Configure rsyslog

The `rsyslog` software package may be used instead of the default `journald` logging mechanism.

Rsyslog has evolved over several decades. For this reason it supports three different configuration formats (“languages”):

- `basic` - previously known as the `sysklogd` format, this is the format best used to express basic things, such as where the statement fits on a single line.

- It stems back to the original syslog.conf format, in use now for several decades.

- The most common use case is matching on facility/severity and writing matching messages to a log file.

- `advanced` - previously known as the `RainerScript` format, this format was first available in rsyslog v6 and is the current, best and most precise format for non-trivial use cases where more than one line is needed.

- Prior to v7, there was a performance impact when using this format that encouraged use of the basic format for best results. Current versions of rsyslog do not suffer from this (historical) performance impact.

- This new style format is specifically targeted towards more advanced use cases like forwarding to remote hosts that might be partially offline.

- `obsolete legacy` - previously known simply as the `legacy` format, this format is exactly what its name implies: it is obsolete and should not be used when writing new configurations. It was created in the early days (up to rsyslog version

5) where we expected that rsyslog would extend sysklogd just mildly. Consequently, it was primarily aimed at small additions to the original sysklogd format.

- Practice has shown that it was notoriously hard to use for more advanced use cases, and thus we replaced it with the advanced format.

- In essence, everything that needs to be written on a single line that starts with a dollar sign is legacy format. Users of this format are encouraged to migrate to the basic or advanced formats.

**Note:** This section only applies if `rsyslog` is the chosen method for client side logging. Do not apply this section if `journald` is used.

<a id="rec-6-1-2-1"></a>

### 6.1.2.1 Ensure rsyslog is installed (Automated)

*PDF pages 757-758*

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
# rpm -q rsyslog
```

Verify the output matches:

```
rsyslog-<version>
```

#### Remediation

Run the following command to install `rsyslog`:

```
# zypper install rsyslog
```

#### Default Value

Installed

#### References

1. GRID: NIX-00000276

2. NIST SP 800-53:rev5:AU-12 a

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

<a id="rec-6-1-2-2"></a>

### 6.1.2.2 Ensure rsyslog service is enabled and active (Automated)

*PDF pages 759-760*

> **Derived for automation** (not CIS text): systemctl is-enabled: rsyslog; systemctl is-active: rsyslog.service; systemctl unmask: rsyslog.service; systemctl enable: rsyslog.service; systemctl start: rsyslog.service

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
# systemctl is-enabled rsyslog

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

2. NIST SP 800-53:rev5:AU-12 a

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

<a id="rec-6-1-2-3"></a>

### 6.1.2.3 Ensure journald is configured to send logs to rsyslog (Automated)

*PDF pages 761-764*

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

Run the following script to verify that logs are forwarded to `rsyslog` by setting `ForwardToSyslog` to `yes` in the systemd-journald configuration:

```
#!/usr/bin/env bash

{
   l_analyze_cmd="$(readlink -e /bin/systemd-analyze || \
   readlink -e /usr/bin/systemd-analyze)"
   l_conf_file="systemd/journald.conf" l_block="Journal"
   l_option="ForwardToSyslog" l_option_value="yes" a_output=()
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
      l_file="/etc/$l_conf_file"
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

Run the following command to verify `systemd-journald.service` and `rsyslog.service` are loaded and active:

```
# systemctl list-units --type service | grep -P -- '(journald|rsyslog)'
```

Output should be similar to:

```
rsyslog.service                                       loaded active running System Logging Service
systemd-journald.service                              loaded active running Journal Service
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
   [ ! -d /etc/systemd/journald.conf.d/ ] && mkdir /etc/systemd/journald.conf.d/
   if grep -Psq -- '^\h*\[Journal\] /etc/systemd/journald.conf.d/60-journald.conf; then
      printf '%s\n' "ForwardToSyslog=yes" >> /etc/systemd/journald.conf.d/60-journald.conf
   else
      printf '%s\n' "[Journal]" "ForwardToSyslog=yes" >> /etc/systemd/journald.conf.d/60-journald.conf
   fi
}
```

<details><summary>Corrected copy (not CIS text): closing quote of the grep pattern is missing in the PDF</summary>

```
#!/usr/bin/env bash

{
   [ ! -d /etc/systemd/journald.conf.d/ ] && mkdir /etc/systemd/journald.conf.d/
   if grep -Psq -- '^\h*\[Journal\]' /etc/systemd/journald.conf.d/60-journald.conf; then
      printf '%s\n' "ForwardToSyslog=yes" >> /etc/systemd/journald.conf.d/60-journald.conf
   else
      printf '%s\n' "[Journal]" "ForwardToSyslog=yes" >> /etc/systemd/journald.conf.d/60-journald.conf
   fi
}
```

</details>

**Note:** Drop-in configuration files have higher precedence and override the main configuration file. Files in the *.conf.d/ configuration subdirectories are sorted by their filename in lexicographic order, regardless of in which of the subdirectories they reside. When multiple files specify the same option, for options which accept just a single value, the entry in the file sorted last takes precedence, and for options which accept a list of values, entries are collected as they occur in the sorted files.

Run to following command to update the parameters in the service:

Restart `systemd-journald.service`:

```
# systemctl reload-or-restart systemd-journald.service
```

#### References

1. GRID: NIX-00000265

2. NIST SP 800-53:rev5:AU-12 (1)

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

As noted in the `systemd-journald` man pages, `systemd-journald` logs may be exported to `rsyslog` either through the process mentioned here, or through a facility like `systemd-journald.service`. There are trade-offs involved in each implementation, where `ForwardToSyslog` will immediately capture all events (and forward to an external log server, if properly configured), but may not capture all boot-up activities. Mechanisms such as `systemd-journald.service`, on the other hand, will record bootup events, but may delay sending the information to `rsyslog`, leading to the potential for log manipulation prior to export. Be aware of the limitations of all tools employed to secure a system.

<a id="rec-6-1-2-4"></a>

### 6.1.2.4 Ensure rsyslog log file creation mode is configured (Automated)

*PDF pages 765-766*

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

Run the following command

Run the following command to verify `$FileCreateMode`:

```
# grep -Ps '^\h*\$FileCreateMode\h+0[0,2,4,6][0,2,4]0\b' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
```

Verify the output is includes `0640` or more restrictive:

```
$FileCreateMode 0640
```

Should a site policy dictate less restrictive permissions, ensure to follow said policy.

**Note:** More restrictive permissions such as `0600` is implicitly sufficient.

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

2. NIST SP 800-53:rev5:AU-9 a

3. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-1-2-5"></a>

### 6.1.2.5 Ensure rsyslog logging is configured (Manual)

*PDF pages 767-768*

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
auth,authpriv.*                          /var/log/secure
mail.*                                  -/var/log/mail
mail.info                               -/var/log/mail.info
mail.warning                            -/var/log/mail.warn
mail.err                                 /var/log/mail.err
cron.*                                   /var/log/cron
*.=warning;*.=err                       -/var/log/warn
*.crit                                   /var/log/warn
*.*;mail.none;news.none                 -/var/log/messages
local0,local1.*                         -/var/log/localmessages
local2,local3.*                         -/var/log/localmessages
local4,local5.*                         -/var/log/localmessages
local6,local7.*                         -/var/log/localmessages
```

Run the following command to reload the `rsyslogd` configuration:

```
# systemctl restart rsyslog
```

#### References

1. GRID: NIX-00000279

2. NIST SP 800-53:rev5:AU-2 c

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

<a id="rec-6-1-2-6"></a>

### 6.1.2.6 Ensure rsyslog is configured to send logs to a remote log host (Manual)

*PDF pages 769-770*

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
# grep "^*.*[^I][^I]*@" /etc/rsyslog.conf /etc/rsyslog.d/*.conf
```

Output should include `@@<FQDN or IP of remote loghost>`:

Example:

```
*.* @@loghost.example.com
```

**advanced format**

```
# grep -Psi -- '^\s*([^#]+\s+)?action\(([^#]+\s+)?\btarget=\"?[^#"]+\"?\b' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
```

Output should include `target=<FQDN or IP of remote loghost>`:

Example:

```
*.* action(type="omfwd" target="loghost.example.com" port="514" protocol="tcp"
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

2. NIST SP 800-53:rev5:AU-9 (2)

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.9 Centralize Audit Logs<br>Centralize, to the extent possible, audit log collection and retention across enterprise assets. |  | ● | ● |
| v7 | 6.5 Central Log Management<br>Ensure that appropriate logs are being aggregated to a central log management system for analysis and review. |  | ● | ● |

#### Additional Information

In addition, see the rsyslog documentation for implementation details of TLS.

<a id="rec-6-1-2-7"></a>

### 6.1.2.7 Ensure rsyslog is not configured to receive logs from a remote client (Automated)

*PDF pages 771-772*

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

**advanced format**

```
# grep -Psi -- '^\h*module\(load=\"?imtcp\"?\)' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
# grep -Psi -- '^\h*input\(type=\"?imtcp\"?\b' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
```

Nothing should be returned

**obsolete legacy format**

```
# grep -Psi -- '^\h*\$ModLoad\h+imtcp\b' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
# grep -Psi -- '^\h*\$InputTCPServerRun\b' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
```

Nothing should be returned

#### Remediation

Should there be any active log server configuration found in the auditing section, modify those files and remove the specific lines highlighted by the audit. Verify none of the following entries are present in any of `/etc/rsyslog.conf` or `/etc/rsyslog.d/*.conf`.

**advanced format**

```
module(load="imtcp")
input(type="imtcp" port="514")
```

**deprecated legacy format**

```
$ModLoad imtcp
$InputTCPServerRun
```

Restart the service:

```
# systemctl restart rsyslog
```

#### References

1. GRID: NIX-00000277

2. NIST SP 800-53:rev5:CM-7 b

3. NIST CSF 2.0: PR.PS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-6-1-2-8"></a>

### 6.1.2.8 Ensure logrotate is configured (Manual)

*PDF pages 773-774*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The system includes the capability of rotating log files regularly to avoid filling up the system with logs or making the logs unmanageably large. The file `/etc/logrotate.d/syslog` is the configuration file used to rotate log files created by `syslog` or `rsyslog`.

#### Rationale

By keeping the log files smaller and more manageable, a system administrator can easily archive these files to another system and spend less time looking through inordinately large log files.

#### Audit

Review `/etc/logrotate.conf` and `/etc/logrotate.d/*` and verify logs are rotated according to site policy.

#### Remediation

Edit `/etc/logrotate.conf` and `/etc/logrotate.d/*` to ensure logs are rotated according to site policy.

#### References

1. GRID: NIX-00000271

2. NIST SP 800-53:rev5:AU-4

3. NIST CSF 2.0: PR.IR-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. | ● | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

#### Additional Information

If no `maxage` setting is set for `logrotate` a situation can occur where `logrotate` is interrupted and fails to delete rotated log files. It is recommended to set this to a value greater than the longest any log file should exist on your system to ensure that any such log file is removed but standard rotation settings are not overridden.

<a id="rec-6-1-2-9"></a>

### 6.1.2.9 Ensure rsyslog-gnutls is installed (Automated)

*PDF pages 775-776*

> **Derived for automation** (not CIS text): packages query: rsyslog-module-gtls; packages install: rsyslog-module-gtls

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

TLS protocol support for rsyslog (GnuTLS). This netstream plugin allows rsyslog to send and receive encrypted syslog messages via the syslog-transport-tls IETF standard protocol using GnuTLS.

#### Rationale

Traditional syslog is a clear-text protocol that means anyone with a sniffer can have a peek at your data. `rsyslog-module-gtls` is a secure communications library implementing the SSL, TLS and DTLS protocols and technologies around them, and provides an easy way to encrypt syslog communication.

#### Impact

Enabling TLS support using `rsyslog-module-gtls` requires certificate management to ensure reliable encrypted logging. If misconfigured, remote log forwarding may fail until valid certificates and trusted CAs are applied.

#### Audit

Run the following command and verify `rsyslog-module-gtls` is installed:

```
# rpm -q rsyslog-module-gtls
```

Verify the output matches:

```
rsyslog-module-gtls-<version>
```

#### Remediation

Run the following command to install `rsyslog-module-gtlss`:

```
# zypper install rsyslog-module-gtls
```

#### References

1. GRID: NIX-00000281

2. NIST SP 800-53:rev5:SC-8 (1)

3. NIST CSF 2.0: PR.DS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

<a id="rec-6-1-2-10"></a>

### 6.1.2.10 Ensure rsyslog forwarding uses gtls (Automated)

*PDF pages 777-778*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Network stream drivers are a layer between various parts of `rsyslogd` (e.g. the imtcp module) and the transport layer. They provide sequenced delivery, authentication and confidentiality to the upper layers. Drivers implement different capabilities.

#### Rationale

`StreamDriver` must be set to `gtls` to enable TLS for encrypting syslog traffic.

#### Impact

Users need to know about netstream drivers because they need to configure the proper driver, and proper driver properties, to achieve desired results.

#### Audit

Run the following command and verify

```
#  grep -Psi -- '^\h*StreamDriver=\"gtls\"' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
```

Example Output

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

2. NIST SP 800-53:rev5:SC-8 (1)

3. NIST CSF 2.0: PR.DS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

<a id="rec-6-1-2-11"></a>

### 6.1.2.11 Ensure rsyslog CA certificates are configured (Manual)

*PDF pages 779-780*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The Certificate Authority (CA) is the trusted root certificate used to verify the authenticity of the remote system's TLS certificate during encrypted log forwarding.

#### Rationale

The certificate authority certificates ensures that the client only trusts and connects to `rsyslog` servers presenting a certificated signed by the CA preventing data leakage or exposure in transit.

#### Impact

Proper certificate management is required to prevent misconfiguration and log forwarding failures until the trust chain is restored.

#### Audit

Run the following command and verify `rsyslog` is configured to use CA certificate:

```
# grep -Psi -- 'DefaultNetstreamDriver' /etc/rsyslog.conf /etc/rsyslog.d/*
```

Example Output

```
/etc/rsyslog.d/40-forward.conf:DefaultNetstreamDriverCAFile="/path/to/contrib/gnutls/ca.pem"
```

**Note**:

- The audit only checks for the CA certificate `DefaultNetstreamDriverCAFile` parameter for a `ca.pem` file path, it does not check the validity of the certificate. However, the CA certificate should not be a self-signed certificate and should come from a known trusted source.

#### Remediation

Edit `rsyslog.conf` or a `.conf` file in `/etc/rsyslog.d/` to the correct path for the CA certificate:

Example

```
# certificate files - just CA for a client
global(DefaultNetstreamDriverCAFile="/path/to/contrib/gnutls/ca.pem")
```

#### References

1. GRID: NIX-00000273

2. NIST SP 800-53:rev5:SC-23 (5)

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

## 6.1.3 Configure Logfiles

<a id="rec-6-1-3-1"></a>

### 6.1.3.1 Ensure access to all logfiles has been configured (Automated)

*PDF pages 782-788*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Log files contain information from many services on the the local system, or in the event of a centralized log server, others systems logs as well.

In general log files are found in `/var/log/`, although application can be configured to store logs elsewhere. Should your application store logs in another, ensure to run the same test on that location.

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
         a_out2+=("   o Mode: \"$l_mode\" should be \"$maxperm\" or more restrictive")
      [[ ! "$l_user" =~ $l_auser ]] && \
         a_out2+=("   o Owned by: \"$l_user\" and should be owned by \"${l_auser//|/ or }\"")
      [[ ! "$l_group" =~ $l_agroup ]] && \
         a_out2+=("   o Group owned by: \"$l_group\" and should be group owned by \"${l_agroup//|/ or }\"")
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
                  file_test_chk ;;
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
                  if [ "$l_user" = "root" ] || ! grep -Pq -- "^\h*$(awk -F: '$1=="'"$l_user"'" {print $7}' /etc/passwd)\b" /etc/shells; then
                     ! grep -Pq -- "$l_auser" <<< "$l_user" && l_auser="(root|syslog|$l_user)"
                     ! grep -Pq -- "$l_agroup" <<< "$l_group" && l_agroup="(root|adm|$l_group)"
                  fi
                  f_file_test_chk ;;
            esac
         fi
      done < <(stat -Lc '%n:%#a:%U:%G' "$l_file")
   done < <(find -L /var/log -type f \( -perm /0137 -o ! -user root -o ! -group root \) -print0)
   if [ "${#a_output2[@]}" -le 0 ]; then
      a_output+=("  - All files in \"/var/log/\" have appropriate permissions and ownership")
      printf '\n%s' "- Audit Result:" "  ** PASS **" "${a_output[@]}" ""
   else
      printf '\n%s' "- Audit Result:" "  ** FAIL **" " - Reason(s) for audit failure:" "${a_output2[@]}" ""
   fi
}
```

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
         a_out2+=("   o Mode: \"$l_mode\" should be \"$maxperm\" or more restrictive" "     x Removing excess permissions")
         chmod "$l_rperms" "$l_fname"
      fi
      if [[ ! "$l_user" =~ $l_auser ]]; then
         a_out2+=("   o Owned by: \"$l_user\" and should be owned by \"${l_auser//|/ or }\"" "     x Changing ownership to: \"$l_fix_account\"")
         chown "$l_fix_account" "$l_fname"
      fi
      if [[ ! "$l_group" =~ $l_agroup ]]; then
         a_out2+=("   o Group owned by: \"$l_group\" and should be group owned by \"${l_agroup//|/ or }\"" "     x Changing group ownership to: \"$l_fix_account\"")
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
                  file_test_fix ;;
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
                  if [ "$l_user" = "root" ] || ! grep -Pq -- "^\h*$(awk -F: '$1=="'"$l_user"'" {print $7}' /etc/passwd)\b" /etc/shells; then
                     ! grep -Pq -- "$l_auser" <<< "$l_user" && l_auser="(root|syslog|$l_user)"
                     ! grep -Pq -- "$l_agroup" <<< "$l_group" && l_agroup="(root|adm|$l_group)"
                  fi
                  f_file_test_fix ;;
            esac
         fi
      done < <(stat -Lc '%n:%#a:%U:%G' "$l_file")
   done < <(find -L /var/log -type f \( -perm /0137 -o ! -user root -o ! -group root \) -print0)
   if [ "${#a_output2[@]}" -le 0 ]; then # If all files passed, then we report no changes
      a_output+=("  - All files in \"/var/log/\" have appropriate permissions and ownership")
      printf '\n%s' "- All files in \"/var/log/\" have appropriate permissions and ownership" "  o No changes required" ""
   else
      printf '\n%s' "${a_output2[@]}" ""
   fi
}
```

**Note:** You may also need to change the configuration for your logging software or services for any logs that had incorrect permissions.

If there are services that log to other locations, ensure that those log files have the appropriate access configured.

#### References

1. GRID: NIX-00000262

2. NIST SP 800-53:rev5:AU-9 a

3. NIST CSF 2.0: PR.AA-05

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

- For 64 bit systems that have `arch` as a rule parameter, you will need two rules: one for 64 bit and one for 32 bit systems calls. For 32 bit systems, only one rule is needed.

- If the auditing system is configured to be locked (`-e 2`), a system reboot will be required in order to load any changes.

- Key names are optional on the rules and will not be used in compliance auditing. The usage of key names is highly recommended as it facilitates organization and searching; as such, all remediation steps will have key names supplied.

- It is best practice to store the rules, in number prepended files, in `/etc/audit/rules.d/`. Rules must end in a `.rules` suffix. This then requires the use of `augenrules` to merge all the rules into `/etc/audit/audit.rules` based on their alphabetical (lexical) sort order. All benchmark recommendations follow this best practice for remediation, specifically using the prefix of `50` which is center weighed if all rule sets make use of the number prepending naming convention.

- Your system may have been customized to change the default `UID_MIN`. All sample output uses `1000`, but this value will not be used in compliance auditing. To confirm the `UID_MIN` for your system, run the following command: `awk` `'/^\s*UID_MIN/{print $2}' /etc/login.defs`

**Normalization** The Audit system normalizes some entries, so when you look at the sample output keep in mind that:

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

The capturing of system events provides system administrators with information to allow them to determine if unauthorized access to their system is occurring.

<a id="rec-6-2-1-1"></a>

### 6.2.1.1 Ensure auditd packages are installed (Automated)

*PDF pages 791-791*

> **Derived for automation** (not CIS text): packages query: audit; packages install: audit

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

`auditd` is the userspace component to the Linux Auditing System. It's responsible for writing audit records to the disk.

#### Rationale

The capturing of system events provides system administrators with information to allow them to determine if unauthorized access to their system is occurring.

#### Audit

Run the following command and verify `audit` package is installed:

```
# rpm -q audit

audit-<version>
```

#### Remediation

Run the following command to install `audit`:

```
# zypper install audit
```

#### References

1. GRID: NIX-00000300

2. NIST SP 800-53:rev5:AU-12 a

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

<a id="rec-6-2-1-2"></a>

### 6.2.1.2 Ensure auditing for processes that start prior to auditd is enabled (Automated)

*PDF pages 792-793*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Configure `grub2` so that processes that are capable of being audited can be audited even if they start up prior to `auditd` startup.

#### Rationale

Audit events need to be captured on processes that start up prior to `auditd` , so that potential malicious activity cannot go undetected.

#### Audit

**Note:** `/etc/default/grub` should be checked because the `grub2-mkconfig -o` command will overwrite `grub.cfg` with parameters listed in `/etc/default/grub`.

Run the following command to verify that the `audit=1` parameter has been set in `/etc/default/grub`:

```
# grep -Psoi -- '^\h*GRUB_CMDLINE_LINUX=\"([^#\n\r]+\h+)?audit=1\b' /etc/default/grub
```

Example output:

```
GRUB_CMDLINE_LINUX="quiet audit=1"
```

**Note:** Other parameters may also be listed

#### Remediation

Edit `/etc/default/grub` and add `audit=1` to the `GRUB_CMDLINE_LINUX=` line between the opening and closing double quotes:

Example:

```
GRUB_CMDLINE_LINUX="quiet audit=1"
```

**Note:** Other parameters may also be listed

Run the following command to update the `grub2` configuration:

```
# grub2-mkconfig -o /boot/grub2/grub.cfg
```

#### References

1. GRID: NIX-00000302

2. NIST SP 800-53:rev5:AU-12 a

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

<a id="rec-6-2-1-3"></a>

### 6.2.1.3 Ensure audit_backlog_limit is configured (Automated)

*PDF pages 794-795*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The `audit_backlog_limit` parameter determines how auditd records can be held in the auditd backlog. The default setting of 64 may be insufficient to store all audit events during boot.

#### Rationale

During boot if `audit=1`, then the backlog will hold 64 records. If more than 64 records are created during boot, auditd records will be lost and potential malicious activity could go undetected.

#### Audit

**Note:** `/etc/default/grub` should be checked because the `grub2-mkconfig -o` command will overwrite `grub.cfg` with parameters listed in `/etc/default/grub`.

Run the following command to verify that the `audit_backlog_limit=<BACKLOG` `SIZE>` parameter has been set in `/etc/default/grub`:

```
# grep -Psoi -- '^\h*GRUB_CMDLINE_LINUX=\"([^#\n\r]+\h+)?\baudit_backlog_limit=\d+\b' /etc/default/grub
```

Example output:

```
GRUB_CMDLINE_LINUX="quiet audit_backlog_limit=8192"
```

**Note:** Other parameters may also be listed

#### Remediation

Edit `/etc/default/grub` and add `audit_backlog_limit=<BACKLOG SIZE>` to the `GRUB_CMDLINE_LINUX=` line between the opening and closing double quotes:

Example:

```
GRUB_CMDLINE_LINUX="quiet audit_backlog_limit=8192"
```

**Note:** Other parameters may also be listed

Run the following command to update the `grub2` configuration:

```
# grub2-mkconfig -o /boot/grub2/grub.cfg
```

#### References

1. GRID: NIX-00000299

2. NIST SP 800-53:rev5:AU-4

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

<a id="rec-6-2-1-4"></a>

### 6.2.1.4 Ensure auditd service is enabled and active (Automated)

*PDF pages 796-797*

> **Derived for automation** (not CIS text): systemctl is-enabled: auditd; systemctl is-active: auditd; systemctl unmask: auditd; systemctl enable: auditd; systemctl start: auditd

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

2. NIST SP 800-53:rev5:AU-12 a

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Additional methods of enabling a service exist. Consult your distribution documentation for appropriate methods.

## 6.2.2 Configure Data Retention

When auditing, it is important to carefully configure the storage requirements for audit logs. By default, auditd will max out the log files at 5MB and retain only 4 copies of them. Older versions will be deleted. It is possible on a system that the 20 MBs of audit logs may fill up the system causing loss of audit data. While the recommendations here provide guidance, check your site policy for audit storage requirements.

<a id="rec-6-2-2-1"></a>

### 6.2.2.1 Ensure audit log storage size is configured (Automated)

*PDF pages 799-800*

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

2. NIST SP 800-53:rev5:AU-4

3. NIST CSF 2.0: PR.IR-04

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

*PDF pages 801-802*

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

#### Default Value

max_log_file_action = ROTATE

#### References

1. GRID: NIX-00000295

2. NIST SP 800-53:rev5:AU-11

3. NIST CSF 2.0: PR.DS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.10 Retain Audit Logs<br>Retain audit logs across enterprise assets for a minimum of 90 days. |  | ● | ● |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-6-2-2-3"></a>

### 6.2.2.3 Ensure system is disabled when audit logs are full (Automated)

*PDF pages 803-805*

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
# grep -P -- '^\h*disk_full_action\h*=\h*(halt|single)\b' /etc/audit/auditd.conf

disk_full_action = <halt|single>
```

Run the following command and verify the `disk_error_action` is set to `syslog`, `single`, or `halt`:

```
# grep -P -- '^\h*disk_error_action\h*=\h*(syslog|single|halt)\b' /etc/audit/auditd.conf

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

2. NIST SP 800-53:rev5:AU-5 (4)

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-6-2-2-4"></a>

### 6.2.2.4 Ensure system warns when audit logs are low on space (Automated)

*PDF pages 806-808*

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
# grep -P -- '^\h*space_left_action\h*=\h*(email|exec|single|halt)\b' /etc/audit/auditd.conf
```

Verify the output is `email`, `exec`, `single`, or `halt`

Example output

```
space_left_action = email
```

Run the following command and verify the `admin_space_left_action` is set to `single` **- OR -** `halt`:

```
# grep -P -- '^\h*admin_space_left_action\h*=\h*(single|halt)\b' /etc/audit/auditd.conf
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

#### Default Value

space_left_action = SYSLOG

admin_space_left_action = SUSPEND

#### References

1. GRID: NIX-00000339

2. NIST SP 800-53:rev5:AU-5

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. | ● | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

## 6.2.3 Configure auditd Rules

The Audit system operates on a set of rules that define what is to be captured in the log files. The following types of Audit rules can be specified:

- **Control rules:** Allow the Audit system's behavior and some of its configuration to be modified.

- **File system rules:** Allow the auditing of access to a particular file or a directory (also known as file watches). These watch rules generally follow the format: `-a` `always,exit -F arch=b64 -F path=path-to-file -F` `perm=permissions -F key=keyname`

- **System call rules:** Allow logging of system calls that any specified program makes. Syscall rules take the general form: `-a action,list -S syscall -``F field=value -k keyname`

Audit rules can be set:

- On the command line using the `auditctl` utility; these rules are not persistent across reboots.

- In a file ending in `.rules` in the `/etc/audit/rules.d/` directory.

**General guidance for auditd rules (applies to all recommendations in** **this section)**

**Rule format.** Each rule begins with `-a always,exit`. A watch is anchored by a `-F` `path=<file>` or `-F dir=<directory>` target together with a `-F perm=<perms>` permission set (e.g., `wa`; broader sets such as `rwxa` are also acceptable). A `-k` `<name>` / `-F key=<name>` label is recommended (any name may be used). `-S all` places no restriction on the system call - for a path/dir-anchored watch the rule triggers on any system call that accesses the target with the listed permissions; `auditctl` adds `-S all` automatically if it is omitted from a watch rule.

**Loading and immutability.** Rules placed in `/etc/audit/rules.d/*.rules` are merged and loaded with `augenrules --load`. If the configuration is immutable (`-e` `2`), new rules are not loaded into the running configuration and a reboot is required to apply them (and `augenrules --load` will not warn that they were not loaded):

```
# augenrules --load
# if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi
```

**Architecture (**`arch=`**).** Supplying `-F arch=` is recommended for performance (omitting it evaluates every system call). On EL9-family x86_64 systems both the 64-bit and 32-bit Application Binary Interfaces (ABIs) are present by default, so the rules in this benchmark target **both** (`-F arch=b64` and `-F arch=b32`); a separate rule is included for each ABI so that 32-bit (compat) system calls are audited as well as 64-bit ones. On non-x86 architectures (e.g., aarch64, ppc64le, s390x) the system-call set and the correct `-F arch=` token differ; verify the appropriate `-F arch=` filter for the platform and confirm the rules load with `augenrules --load`.

**Deprecated** `-w` **(watch) form.** The legacy `-w <path> -p <perms>` form is deprecated; it still functions but is expected to be removed in a future release. Either the legacy `-w` form or the modern `-a always,exit ... -F path=<path>`/`-F` `dir=<path>` ... `-F perm=<perms>` form is acceptable, and **both are a passing state** for this section's automated checks - a watch already written in the legacy `-w` form is reported as **passing and does not need to be changed**, though updating it to the modern form is recommended. The Remediation Procedures create rules in the modern form only.

`auid>=` **/ UID_MIN.** Where a rule includes `-F auid>=1000`, use the system's `UID_MIN` value from `/etc/login.defs` (1000 on a default install).

**Watch-target existence.** An auditd rule whose `-F path=`/`-F dir=` (or legacy `-w`) target does not exist will fail to load. A watch rule is therefore added only when its target is present; if the target does not exist on a given host, the recommendation does not apply to that host until the target is created (re-run the remediation afterward).

**Verifying audit rules.** Rules are written to `/etc/audit/rules.d/*.rules` in the form shown in each recommendation's Remediation. Multiple system calls may be placed on a single rule line (preferred for performance - see `man 7 audit.rules`) or split across several; the groupings are equivalent. When the rules are loaded, the kernel normalizes some fields, so `auditctl -l` output differs from the on-disk text - for example `-F auid!=unset` is shown as `-F auid!=-1`, `-k <key>` as `-F` `key=<key>`, and `-C euid!=uid` as `-C uid!=euid`. The order of rules, of system calls within a `-S` clause, and of fields may also differ. A rule is satisfied when an **equivalent** rule is present, regardless of these differences.

**Self-determining remediation.** Each remediation derives its rules from the running kernel rather than hard-coding a fixed set, so it does not add rules the kernel cannot use. For each ABI, a rule is included for a given system call only when that call exists for that ABI (resolved with `ausyscall <b64|b32> <name>`), so version-specific calls (for example, `fchmodat2` on newer kernels, or `create_module`/`query_module` on older ones) are included or omitted automatically; watch rules are added only when their path or directory exists. This keeps each recommendation portable across kernel versions and across both ABIs without manual edits.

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

*PDF pages 813-815*

> **Derived for automation** (not CIS text): 2 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Monitor scope changes for system administrators. If the system has been properly configured to force system administrators to log in as themselves first and then use the `sudo` command to execute privileged commands, it is possible to monitor changes in scope. The file `/etc/sudoers`, or files in `/etc/sudoers.d`, will be written to when the file(s) or related attributes have changed. The audit records will be tagged with the identifier "scope".

#### Rationale

Changes in the `/etc/sudoers` and `/etc/sudoers.d` files can indicate that an unauthorized change has been made to the scope of system administrator activity.

#### Audit

1. Run the following command to verify the rule(s) are present in a rules file:

```
# grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/sudoers' /etc/audit/rules.d/*.rules
```

Verify a watch rule covering each target below is present — in either the modern `-F` `path=`/`-F dir=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

```
-a always,exit -S all -F path=/etc/sudoers -F perm=wa -F key=scope
-a always,exit -S all -F dir=/etc/sudoers.d -F perm=wa -F key=scope
```

2. Run the following command to verify the rule(s) are loaded in the running configuration:

```
# auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/sudoers'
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

1. GRID: NIX-00000330

2. NIST SP 800-53:rev5:AC-6 (9)

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 4.8 Log and Alert on Changes to Administrative Group Membership<br>Configure systems to issue a log entry and alert when an account is added to or removed from any group assigned administrative privileges. |  | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-2"></a>

### 6.2.3.2 Ensure actions as another user are always logged (Automated)

*PDF pages 816-818*

> **Derived for automation** (not CIS text): 4 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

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

1. GRID: NIX-00000286

2. NIST SP 800-53:rev5:AC-6 (9)

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.8 Collect Command-Line Audit Logs<br>Collect command-line audit logs. Example implementations include collecting audit logs from PowerShell®, BASH™, and remote administrative terminals. |  | ● | ● |
| v7 | 8.8 Enable Command-line Audit Logging<br>Enable command-line audit logging for command shells, such as Microsoft Powershell and Bash. |  | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-3"></a>

### 6.2.3.3 Ensure events that modify the sudo log file are collected (Automated)

*PDF pages 819-822*

> **Derived for automation** (not CIS text): 1 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Monitor the `sudo` log file. If the system has been properly configured to disable the use of the `su` command and force all administrators to have to log in first and then use `sudo` to execute privileged commands, then all administrator commands will be logged to `/var/log/sudo.log` . Any time a command is executed, an audit event will be triggered as the `/var/log/sudo.log` file will be opened for write and the executed administration command will be written to the log.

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

2. Run the following command to verify the rule is present in a rules file:

```
# grep -Ps -- 'sudo.log' /etc/audit/rules.d/*.rules
```

Verify a watch rule covering the target below is present — in either the modern `-F` `path=`/`-F dir=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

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

1. GRID: NIX-00000320

2. NIST SP 800-53:rev5:AC-6 (9)

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-4"></a>

### 6.2.3.4 Ensure events that modify date and time information are collected (Automated)

*PDF pages 823-826*

> **Derived for automation** (not CIS text): 10 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Capture events where the system date and/or time has been modified. The parameters in this section are set to determine if the;

- `adjtimex` - tune kernel clock

- `settimeofday` - set time using `timeval` and `timezone` structures

- `clock_settime` - allows for the setting of several internal clocks and timers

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

1. GRID: NIX-00000318

2. NIST SP 800-53:rev5:AU-2 c

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-5"></a>

### 6.2.3.5 Ensure events that modify sethostname and setdomainname are collected (Automated)

*PDF pages 827-829*

> **Derived for automation** (not CIS text): 4 audit rules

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

1. GRID: NIX-00000319

2. NIST SP 800-53:rev5:AU-2 c

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-6"></a>

### 6.2.3.6 Ensure events that modify /etc/issue and /etc/issue.net are collected (Automated)

*PDF pages 830-832*

> **Derived for automation** (not CIS text): 2 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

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

Verify a watch rule covering each target below is present — in either the modern `-F` `path=`/`-F dir=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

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

1. GRID: NIX-00000310

2. NIST SP 800-53:rev5:AU-2 c

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-7"></a>

### 6.2.3.7 Ensure events that modify /etc/hosts and /etc/hostname are collected (Automated)

*PDF pages 833-835*

> **Derived for automation** (not CIS text): 2 audit rules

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

1. Run the following command to verify the rule(s) are present in a rules file:

```
# grep -Ps -- '/etc/host' /etc/audit/rules.d/*.rules
```

Verify a watch rule covering each target below is present — in either the modern `-F` `path=`/`-F dir=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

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

1. GRID: NIX-00000309

2. NIST SP 800-53:rev5:AU-2 c

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-8"></a>

### 6.2.3.8 Ensure events that modify /etc/sysconfig/network and /etc/NetworkManager/system-connections/ are collected (Automated)

*PDF pages 836-838*

> **Derived for automation** (not CIS text): 2 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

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

Verify a watch rule covering each target below is present — in either the modern `-F` `path=`/`-F dir=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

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

#### Default Value

By default, no audit rule is present to monitor changes to `/etc/sysconfig/network` and `/etc/NetworkManager/system-connections`.

#### References

1. GRID: NIX-00000317

2. NIST SP 800-53:rev5:AU-2 c

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-9"></a>

### 6.2.3.9 Ensure events that modify /etc/NetworkManager directory are collected (Automated)

*PDF pages 839-841*

> **Derived for automation** (not CIS text): 1 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Record changes to network environment files or system calls. The files being monitored are:

- `/etc/NetworkManager/` - directory contains configuration files and settings used by the `NetworkManager`

#### Rationale

Monitoring the `/etc/NetworkManager/` directory will identify potential unauthorized changes to network configuration files.

#### Audit

1. Run the following command to verify the rule(s) are present in a rules file:

```
# grep -Ps -- '/etc/NetworkManager' /etc/audit/rules.d/*.rules
```

Verify a watch rule covering the target below is present — in either the modern `-F` `path=`/`-F dir=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

```
-a always,exit -S all -F dir=/etc/NetworkManager -F perm=wa -F key=system-locale
```

2. Run the following command to verify the rule(s) are loaded in the running configuration:

```
# auditctl -l | grep -Ps -- '/etc/NetworkManager'
```

Verify the same watch rule is loaded (either form is accepted):

```
-a always,exit -S all -F dir=/etc/NetworkManager -F perm=wa -F key=system-locale
```

#### Remediation

1. Add the audit rule(s) that monitor changes to `/etc/NetworkManager`. The procedure adds each rule only for targets that exist, so `augenrules --load` does not error. Run:

```
#!/usr/bin/env bash

{
   [ -d /etc/NetworkManager ] && printf '%s\n' "-a always,exit -S all -F dir=/etc/NetworkManager -F perm=wa -F key=system-locale"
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

By default, no audit rule is present to monitor changes to `/etc/NetworkManager`.

#### References

1. GRID: NIX-00000311

2. NIST SP 800-53:rev5:AU-2 c

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-10"></a>

### 6.2.3.10 Ensure use of privileged commands are collected (Automated)

*PDF pages 842-846*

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

1. GRID: NIX-00000346

2. NIST SP 800-53:rev5:AC-6 (9)

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.8 Collect Command-Line Audit Logs<br>Collect command-line audit logs. Example implementations include collecting audit logs from PowerShell®, BASH™, and remote administrative terminals. |  | ● | ● |
| v7 | 8.8 Enable Command-line Audit Logging<br>Enable command-line audit logging for command shells, such as Microsoft Powershell and Bash. |  | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-11"></a>

### 6.2.3.11 Ensure unsuccessful file access attempts are collected (Automated)

*PDF pages 847-850*

> **Derived for automation** (not CIS text): 8 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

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

1. GRID: NIX-00000345

2. NIST SP 800-53:rev5:AU-2 c

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-12"></a>

### 6.2.3.12 Ensure events that modify /etc/group information are collected (Automated)

*PDF pages 851-853*

> **Derived for automation** (not CIS text): 1 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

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

Verify a watch rule covering the target below is present — in either the modern `-F` `path=`/`-F dir=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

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

1. GRID: NIX-00000308

2. NIST SP 800-53:rev5:AC-2 (4)

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 4.8 Log and Alert on Changes to Administrative Group Membership<br>Configure systems to issue a log entry and alert when an account is added to or removed from any group assigned administrative privileges. |  | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-13"></a>

### 6.2.3.13 Ensure events that modify /etc/passwd information are collected (Automated)

*PDF pages 854-856*

> **Derived for automation** (not CIS text): 1 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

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

Verify a watch rule covering the target below is present — in either the modern `-F` `path=`/`-F dir=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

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

1. GRID: NIX-00000314

2. NIST SP 800-53:rev5:AC-2 (4)

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-14"></a>

### 6.2.3.14 Ensure events that modify /etc/shadow and /etc/gshadow are collected (Automated)

*PDF pages 857-859*

> **Derived for automation** (not CIS text): 2 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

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

Verify a watch rule covering each target below is present — in either the modern `-F` `path=`/`-F dir=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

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

1. GRID: NIX-00000316

2. NIST SP 800-53:rev5:AC-2 (4)

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.14 Log Sensitive Data Access<br>Log sensitive data access, including modification and disposal. |  |  | ● |
| v7 | 14.9 Enforce Detail Logging for Access or Changes to Sensitive Data<br>Enforce detailed audit logging for access to sensitive data or changes to sensitive data (utilizing tools such as File Integrity Monitoring or Security Information and Event Monitoring). |  |  | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-15"></a>

### 6.2.3.15 Ensure events that modify /etc/security/opasswd are collected (Automated)

*PDF pages 860-862*

> **Derived for automation** (not CIS text): 1 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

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

Verify a watch rule covering the target below is present — in either the modern `-F` `path=`/`-F dir=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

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

1. GRID: NIX-00000315

2. NIST SP 800-53:rev5:AU-2 c

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.14 Log Sensitive Data Access<br>Log sensitive data access, including modification and disposal. |  |  | ● |
| v7 | 14.9 Enforce Detail Logging for Access or Changes to Sensitive Data<br>Enforce detailed audit logging for access to sensitive data or changes to sensitive data (utilizing tools such as File Integrity Monitoring or Security Information and Event Monitoring). |  |  | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-16"></a>

### 6.2.3.16 Ensure events that modify /etc/nsswitch.conf file are collected (Automated)

*PDF pages 863-865*

> **Derived for automation** (not CIS text): 1 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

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

Verify a watch rule covering the target below is present — in either the modern `-F` `path=`/`-F dir=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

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

1. GRID: NIX-00000312

2. NIST SP 800-53:rev5:AU-2 c

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-17"></a>

### 6.2.3.17 Ensure events that modify /etc/pam.conf and /etc/pam.d/ information are collected (Automated)

*PDF pages 866-868*

> **Derived for automation** (not CIS text): 2 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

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

Verify a watch rule covering each target below is present — in either the modern `-F` `path=`/`-F dir=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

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

1. GRID: NIX-00000313

2. NIST SP 800-53:rev5:AU-2 c

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-18"></a>

### 6.2.3.18 Ensure discretionary access control permission modification events chmod,fchmod,fchmodat are collected (Automated)

*PDF pages 869-871*

> **Derived for automation** (not CIS text): 4 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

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

1. GRID: NIX-00000305

2. NIST SP 800-53:rev5:AU-2 c

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-19"></a>

### 6.2.3.19 Ensure discretionary access control permission modification events chown,fchown,lchown,fchownat are collected (Automated)

*PDF pages 872-874*

> **Derived for automation** (not CIS text): 4 audit rules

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

1. GRID: NIX-00000306

2. NIST SP 800-53:rev5:AU-2 c

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-20"></a>

### 6.2.3.20 Ensure discretionary access control permission modification events setxattr,lsetxattr,fsetxattr,removexattr,lremovexattr,fremovexattr collected (Automated)

*PDF pages 875-877*

> **Derived for automation** (not CIS text): 4 audit rules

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

1. GRID: NIX-00000307

2. NIST SP 800-53:rev5:AU-2 c

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-21"></a>

### 6.2.3.21 Ensure successful file system mounts are collected (Automated)

*PDF pages 878-880*

> **Derived for automation** (not CIS text): 4 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Monitor the use of the `mount` system call. The `mount` (and `umount` ) system call controls the mounting and unmounting of file systems. The parameters below configure the system to create an audit record when the mount system call is used by a non-privileged user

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

1. GRID: NIX-00000337

2. NIST SP 800-53:rev5:AC-6 (9)

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-22"></a>

### 6.2.3.22 Ensure session initiation information is collected (Automated)

*PDF pages 881-883*

> **Derived for automation** (not CIS text): 3 audit rules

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

1. Run the following command to verify the rule(s) are present in a rules file:

```
# grep -Ps -- '(utmp|wtmp|btmp)' /etc/audit/rules.d/*.rules
```

Verify a watch rule covering each target below is present — in either the modern `-F` `path=`/`-F dir=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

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

1. GRID: NIX-00000332

2. NIST SP 800-53:rev5:AU-2 c

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-23"></a>

### 6.2.3.23 Ensure login and logout events are collected (Automated)

*PDF pages 884-886*

> **Derived for automation** (not CIS text): 2 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Monitor login and logout events. The parameters below track changes to files associated with login/logout events.

- `/var/log/lastlog` - maintain records of the last time a user successfully logged in.

- `/var/run/faillock` - directory maintains records of login failures via the `pam_faillock` module.

#### Rationale

Monitoring login/logout events could provide a system administrator with information associated with brute force attacks against user logins.

#### Audit

1. Run the following command to verify the rule(s) are present in a rules file:

```
# grep -Ps -- '(lastlog|faillock)' /etc/audit/rules.d/*.rules
```

Verify a watch rule covering each target below is present — in either the modern `-F` `path=`/`-F dir=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

```
-a always,exit -S all -F path=/var/log/lastlog -F perm=wa -F key=logins
-a always,exit -S all -F path=/var/run/faillock -F perm=wa -F key=logins
```

2. Run the following command to verify the rule(s) are loaded in the running configuration:

```
# auditctl -l | grep -Ps -- '(lastlog|faillock)'
```

Verify the same watch rules are loaded (either form is accepted):

```
-a always,exit -S all -F path=/var/log/lastlog -F perm=wa -F key=logins
-a always,exit -S all -F path=/var/run/faillock -F perm=wa -F key=logins
```

#### Remediation

1. Add the audit rule(s) that monitor changes to `/var/log/lastlog` and `/var/run/faillock`. The procedure adds each rule only for targets that exist, so `augenrules --load` does not error. Run:

```
#!/usr/bin/env bash

{
   [ -e /var/log/lastlog ] && printf '%s\n' "-a always,exit -S all -F path=/var/log/lastlog -F perm=wa -F key=logins"
   [ -e /var/run/faillock ] && printf '%s\n' "-a always,exit -S all -F path=/var/run/faillock -F perm=wa -F key=logins"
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

1. GRID: NIX-00000329

2. NIST SP 800-53:rev5:AU-2 c

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-24"></a>

### 6.2.3.24 Ensure unlink file deletion events by users are collected (Automated)

*PDF pages 887-889*

> **Derived for automation** (not CIS text): 4 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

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

1. GRID: NIX-00000344

2. NIST SP 800-53:rev5:AU-2 c

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-25"></a>

### 6.2.3.25 Ensure rename file deletion events by users are collected (Automated)

*PDF pages 890-892*

> **Derived for automation** (not CIS text): 4 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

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

1. GRID: NIX-00000331

2. NIST SP 800-53:rev5:AU-2 c

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.14 Log Sensitive Data Access<br>Log sensitive data access, including modification and disposal. |  |  | ● |
| v7 | 14.9 Enforce Detail Logging for Access or Changes to Sensitive Data<br>Enforce detailed audit logging for access to sensitive data or changes to sensitive data (utilizing tools such as File Integrity Monitoring or Security Information and Event Monitoring). |  |  | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-26"></a>

### 6.2.3.26 Ensure events that modify the system's Mandatory Access Controls are collected (Automated)

*PDF pages 893-895*

> **Derived for automation** (not CIS text): 3 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Monitor AppArmor, an implementation of mandatory access controls. The parameters below monitor any write access (potential additional, deletion or modification of files in the directory) or attribute changes to the `/etc/apparmor/`, `/usr/share/apparmor/`, and `/var/lib/apparmor/` directories.

**Note:** If a different Mandatory Access Control method is used, changes to the corresponding directories should be audited.

#### Rationale

Changes to files in the `/etc/apparmor/`, `/usr/share/apparmor/`, and `/var/lib/apparmor/` directories could indicate that an unauthorized user is attempting to modify access controls and change security contexts, leading to a compromise of the system.

#### Audit

1. Run the following command to verify the rule(s) are present in a rules file:

```
# grep -Ps -- 'apparmor' /etc/audit/rules.d/*.rules
```

Verify a watch rule covering each target below is present — in either the modern `-F` `path=`/`-F dir=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

```
-a always,exit -S all -F path=/etc/apparmor -F perm=wa -F key=MAC-policy
-a always,exit -S all -F path=/usr/share/apparmor -F perm=wa -F key=MAC-policy
-a always,exit -S all -F path=/var/lib/apparmor -F perm=wa -F key=MAC-policy
```

2. Run the following command to verify the rule(s) are loaded in the running configuration:

```
# auditctl -l | grep -Ps -- 'apparmor'
```

Verify the same watch rules are loaded (either form is accepted):

```
-a always,exit -S all -F path=/etc/apparmor -F perm=wa -F key=MAC-policy
-a always,exit -S all -F path=/usr/share/apparmor -F perm=wa -F key=MAC-policy
-a always,exit -S all -F path=/var/lib/apparmor -F perm=wa -F key=MAC-policy
```

#### Remediation

1. Add the audit rule(s) that monitor changes to `/etc/apparmor`, `/usr/share/apparmor`, and `/var/lib/apparmor`. The procedure adds each rule only for targets that exist, so `augenrules --load` does not error. Run:

```
#!/usr/bin/env bash

{
   [ -e /etc/apparmor ] && printf '%s\n' "-a always,exit -S all -F path=/etc/apparmor -F perm=wa -F key=MAC-policy"
   [ -e /usr/share/apparmor ] && printf '%s\n' "-a always,exit -S all -F path=/usr/share/apparmor -F perm=wa -F key=MAC-policy"
   [ -e /var/lib/apparmor ] && printf '%s\n' "-a always,exit -S all -F path=/var/lib/apparmor -F perm=wa -F key=MAC-policy"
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

By default, no audit rule is present to monitor changes to `/etc/apparmor`, `/usr/share/apparmor`, and `/var/lib/apparmor`.

#### References

1. GRID: NIX-00000321

2. NIST SP 800-53:rev5:AU-2 c

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-27"></a>

### 6.2.3.27 Ensure successful and unsuccessful attempts to use the chcon command are collected (Automated)

*PDF pages 896-898*

> **Derived for automation** (not CIS text): 2 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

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

Verify a watch rule covering the command below is present — in either the modern `-F` `path=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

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

1. GRID: NIX-00000334

2. NIST SP 800-53:rev5:AC-6 (9)

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.8 Collect Command-Line Audit Logs<br>Collect command-line audit logs. Example implementations include collecting audit logs from PowerShell®, BASH™, and remote administrative terminals. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-28"></a>

### 6.2.3.28 Ensure successful and unsuccessful attempts to use the setfacl command are collected (Automated)

*PDF pages 899-901*

> **Derived for automation** (not CIS text): 2 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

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

Verify a watch rule covering the command below is present — in either the modern `-F` `path=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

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

1. GRID: NIX-00000335

2. NIST SP 800-53:rev5:AU-2 c

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-29"></a>

### 6.2.3.29 Ensure successful and unsuccessful attempts to use the chacl command are collected (Automated)

*PDF pages 902-904*

> **Derived for automation** (not CIS text): 2 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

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

Verify a watch rule covering the command below is present — in either the modern `-F` `path=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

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

1. GRID: NIX-00000333

2. NIST SP 800-53:rev5:AU-2 c

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-30"></a>

### 6.2.3.30 Ensure successful and unsuccessful attempts to use the usermod command are collected (Automated)

*PDF pages 905-907*

> **Derived for automation** (not CIS text): 2 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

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

Verify a watch rule covering the command below is present — in either the modern `-F` `path=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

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

1. GRID: NIX-00000336

2. NIST SP 800-53:rev5:AC-6 (9)

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-31"></a>

### 6.2.3.31 Ensure kernel module loading unloading and modification is collected (Automated)

*PDF pages 908-910*

> **Derived for automation** (not CIS text): 2 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Monitor the loading and unloading of kernel modules. All the loading / listing / dependency checking of modules is done by `kmod` via symbolic links.

#### Rationale

Monitoring the use of all the various ways to manipulate kernel modules could provide system administrators with evidence that an unauthorized change was made to a kernel module, possibly compromising the security of the system.

#### Audit

1. Run the following command to verify the rule is present in a rules file:

```
# grep -Ps -- '/usr/bin/kmod' /etc/audit/rules.d/*.rules
```

Verify a watch rule covering the command below is present — in either the modern `-F` `path=` form shown (preferred) or the legacy `-w <path> -p <perms>` form; both are a passing state:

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

1. GRID: NIX-00000327

2. NIST SP 800-53:rev5:AC-6 (9)

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-32"></a>

### 6.2.3.32 Ensure kernel "init_module" and "finit_module" loading unloading and modification is collected (Automated)

*PDF pages 911-913*

> **Derived for automation** (not CIS text): 4 audit rules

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

1. GRID: NIX-00000326

2. NIST SP 800-53:rev5:AC-6 (9)

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-33"></a>

### 6.2.3.33 Ensure kernel "delete_module" loading unloading and modification is collected (Automated)

*PDF pages 914-916*

> **Derived for automation** (not CIS text): 4 audit rules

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

1. GRID: NIX-00000325

2. NIST SP 800-53:rev5:AC-6 (9)

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-34"></a>

### 6.2.3.34 Ensure the audit configuration is loaded regardless of errors (Automated)

*PDF pages 917-918*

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

1. GRID: NIX-00000341

2. NIST SP 800-53:rev5:AU-5 b

3. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

**Potential reboot required**

If the auditing configuration is locked (`-e 2`), then `augenrules` will not warn in any way that rules could not be loaded into the running configuration. A system reboot will be required to load the rules into the running configuration.

<a id="rec-6-2-3-35"></a>

### 6.2.3.35 Ensure the audit configuration is immutable (Automated)

*PDF pages 919-920*

> **Derived for automation** (not CIS text): 1 audit rules

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Set system audit so that audit rules cannot be modified with `auditctl` . Setting the flag "-e 2" forces audit to be put in immutable mode. Audit changes can only be made on system reboot.

**Note:** This setting will require the system to be rebooted to update the active `auditd` configuration settings.

#### Rationale

In immutable mode, unauthorized users cannot execute changes to the audit system to potentially hide malicious activity and then put the audit rules back. Users would most likely notice a system reboot and that could alert administrators of an attempt to make unauthorized audit changes.

#### Impact

Once the audit configuration is made immutable, any change to audit rules requires a system reboot to take effect.

#### Audit

1. Run the following command to verify the immutable flag is set in a rules file. This on-disk setting is the persistent compliance determinant:

```
# grep -Ph -- '^\h*-e\h+2\b' /etc/audit/rules.d/*.rules | tail -1

-e 2
```

2. Run the following command to check whether the immutable flag is active in the running configuration:

```
# auditctl -s | grep 'enabled'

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

1. GRID: NIX-00000340

2. NIST SP 800-53:rev5:AU-9 a

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

Refer to the "Configure auditd Rules" section overview for general guidance applicable to all recommendations in this section: rule syntax, the `arch=` field, the deprecated `-w` form, `auid>=`/UID_MIN, watch-target existence, system-call line structure, and reboot behavior with an immutable (`-e 2`) configuration.

<a id="rec-6-2-3-36"></a>

### 6.2.3.36 Ensure the running and on disk configuration is the same (Automated)

*PDF pages 921-922*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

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

/usr/sbin/augenrules: No change
```

Should there be any drift, run `augenrules --load` to merge and load all rules.

#### Remediation

If the rules are not aligned across all three areas (the `*.rules` files in `/etc/audit/rules.d/`, the merged `/etc/audit/audit.rules`, and the running kernel configuration), run the following command to merge and load all rules:

```
# augenrules --load
```

Check if reboot is required.

```
if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then echo "Reboot required to load rules"; fi
```

#### References

1. GRID: NIX-00000343

2. NIST SP 800-53:rev5:CM-6 b

3. NIST CSF 2.0: PR.PS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

**Potential reboot required**

If the auditing configuration is locked (`-e 2`), then `augenrules` will not warn in any way that rules could not be loaded into the running configuration. A system reboot will be required to load the rules into the running configuration.

## 6.2.4 Configure auditd File Access

Without the capability to restrict which roles and individuals can select which events are audited, unauthorized personnel may be able to prevent the auditing of critical events.

<a id="rec-6-2-4-1"></a>

### 6.2.4.1 Ensure the audit log file directory mode is configured (Automated)

*PDF pages 924-926*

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

2. NIST SP 800-53:rev5:AU-9 a

3. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-2-4-2"></a>

### 6.2.4.2 Ensure audit log files mode is configured (Automated)

*PDF pages 927-929*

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
   l_output="" l_output2=""
   l_perm_mask="0137"
   if [ -e "/etc/audit/auditd.conf" ]; then
      l_audit_log_directory="$(dirname "$(awk -F= '/^\s*log_file\s*/{print $2}' /etc/audit/auditd.conf | xargs)")"
      if [ -d "$l_audit_log_directory" ]; then
         l_maxperm="$(printf '%o' $(( 0777 & ~$l_perm_mask )) )"
         while IFS= read -r -d $'\0' l_file; do
            while IFS=: read -r l_file_mode l_hr_file_mode; do
               l_output2="$l_output2\n  - File: \"$l_file\" is mode: \"$l_file_mode\"\n     (should be mode: \"$l_maxperm\" or more restrictive)\n"
            done <<< "$(stat -Lc '%#a:%A' "$l_file")"
         done < <(find "$l_audit_log_directory" -maxdepth 1 -type f -perm /"$l_perm_mask" -print0)
      else
         l_output2="$l_output2\n  - Log file directory not set in \"/etc/audit/auditd.conf\" please set log file directory"
      fi
   else
      l_output2="$l_output2\n  - File: \"/etc/audit/auditd.conf\" not found.\n  - ** Verify auditd is installed **"
   fi
   if [ -z "$l_output2" ]; then
      l_output="$l_output\n  - All files in \"$l_audit_log_directory\" are mode: \"$l_maxperm\" or more restrictive"
      echo -e "\n- Audit Result:\n  ** PASS **\n - * Correctly configured
* :$l_output"
   else
      echo -e "\n- Audit Result:\n  ** FAIL **\n - * Reasons for audit failure
* :$l_output2\n"
   fi
}
```

#### Remediation

Run the following command to remove more permissive mode than `0640` from audit log files:

```
# [ -f /etc/audit/auditd.conf ] && find "$(dirname $(awk -F "=" '/^\s*log_file/
{print $2}' /etc/audit/auditd.conf | xargs))" -type f -perm /0137 -exec chmod u-x,g-wx,o-rwx {} +
```

#### References

1. GRID: NIX-00000291

2. NIST SP 800-53:rev5:AU-9 a

3. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-2-4-3"></a>

### 6.2.4.3 Ensure audit log files owner is configured (Automated)

*PDF pages 930-932*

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
      echo -e "\n- Audit Result:\n  ** PASS **\n - * Correctly configured
* :$l_output"
   else
      echo -e "\n- Audit Result:\n  ** FAIL **\n - * Reasons for audit failure
* :$l_output2\n"
   fi
}
```

#### Remediation

Run the following command to configure the audit log files to be owned by the `root` user:

```
# [ -f /etc/audit/auditd.conf ] && find "$(dirname $(awk -F "=" '/^\s*log_file/
{print $2}' /etc/audit/auditd.conf | xargs))" -type f ! -user root -exec chown root
{} +
```

#### References

1. GRID: NIX-00000292

2. NIST SP 800-53:rev5:AU-9 a

3. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-2-4-4"></a>

### 6.2.4.4 Ensure audit log files group owner is configured (Automated)

*PDF pages 933-937*

> **Derived for automation** (not CIS text): systemctl restart: auditd

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Audit log files contain information about the system and system activity.

#### Rationale

Access to audit records can reveal system and configuration data to attackers, potentially compromising its confidentiality.

#### Audit

Run the following script to verify:

- `log_group` parameter is set to either `audit` or `root` in `/etc/audit/auditd.conf`

- audit log files are group owned by the group `root` or `audit`

```
#!/usr/bin/env bash

{
   l_output="" l_output2=""
   if [ -e "/etc/audit/auditd.conf" ]; then
      l_audit_log_directory="$(dirname "$(awk -F= '/^\s*log_file\s*/{print $2}' /etc/audit/auditd.conf | xargs)")"
      l_audit_log_group="$(awk -F= '/^\s*log_group\s*/{print $2}' /etc/audit/auditd.conf | xargs)"
      if grep -Pq -- '^\h*(root|audit)\h*$' <<< "$l_audit_log_group"; then
         l_output="$l_output\n  - Log file group correctly set to: \"$l_audit_log_group\" in \"/etc/audit/auditd.conf\""
      else
         l_output2="$l_output2\n  - Log file group is set to: \"$l_audit_log_group\" in \"/etc/audit/auditd.conf\"\n     (should be set to group: \"root or audit\")\n"
      fi
      if [ -d "$l_audit_log_directory" ]; then
         while IFS= read -r -d $'\0' l_file; do
            l_output2="$l_output2\n  - File: \"$l_file\" is group owned by group: \"$(stat -Lc '%G' "$l_file")\"\n     (should be group owned by group: \"root or audit\")\n"
         done < <(find "$l_audit_log_directory" -maxdepth 1 -type f \( ! -group root -a ! -group audit \) -print0)
      else
         l_output2="$l_output2\n  - Log file directory not set in \"/etc/audit/auditd.conf\" please set log file directory"
      fi
   else
      l_output2="$l_output2\n  - File: \"/etc/audit/auditd.conf\" not found.\n  - ** Verify auditd is installed **"
   fi
   if [ -z "$l_output2" ]; then
      l_output="$l_output\n  - All files in \"$l_audit_log_directory\" are group owned by group: \"root or audit\"\n"
      echo -e "\n- Audit Result:\n  ** PASS **\n - * Correctly configured
* :$l_output"
   else
      echo -e "\n- Audit Result:\n  ** FAIL **\n - * Reasons for audit failure
* :$l_output2\n"
      [ -n "$l_output" ] && echo -e " - * Correctly configured * :\n$l_output\n"
   fi
}
```

#### Remediation

**Note** The following scripts will set the group to either `audit` or `root` based on the existence of the group `audit`. If the group `audit` doesn't exist, or the `log_group` parameter is already set to `root`, the appropriate group is determined to be the group `root` Run the following script to configure the audit log files to be owned by appropriate group:

```
#!/usr/bin/env bash

{
   l_group=""; grep -Pq '^audit:' /etc/group && l_group="audit"
   [ -z "$l_group" ] || [ "$(awk -F= '$1~/^\s*log_group\s*$/{print $2}' /etc/audit/auditd.conf | xargs)" = root ] && l_group="root"
   find $(dirname $(awk -F"=" '/^\s*log_file\s*=\s*/ {print $2}' /etc/audit/auditd.conf | xargs)) -type f \( ! -group root -a ! -group audit \) -exec chgrp "$l_group" {} +
}
```

Run the following script to configure the audit log files to be owned by the `audit` appropriate group:

```
#!/usr/bin/env bash

{
   l_group=""; grep -Pq '^audit:' /etc/group && l_group="audit"
   [ -z "$l_group" ] || [ "$(awk -F= '$1~/^\s*log_group\s*$/{print $2}' /etc/audit/auditd.conf | xargs)" = root ] && l_group="root"
   chgrp "$l_group" /var/log/audit/
}
```

Run the following script to set the `log_group` parameter in the audit configuration file to `log_group = <appropriate_group>`:

```
#!/usr/bin/env bash

{
   l_group=""; grep -Pq '^audit:' /etc/group && l_group="audit"
   [ -z "$l_group" ] || [ "$(awk -F= '$1~/^\s*log_group\s*$/{print $2}' /etc/audit/auditd.conf | xargs)" = root ] && l_group="root"
   sed -ri 's/^\s*#?\s*log_group\s*=\s*\S+(\s*#.*)?.*$/log_group = '"$l_group"'\1/' /etc/audit/auditd.conf
}
```

Run the following command to restart the audit daemon to reload the configuration file:

```
# systemctl restart auditd
```

#### References

1. GRID: NIX-00000290

2. NIST SP 800-53:rev5:AU-9 a

3. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-2-4-5"></a>

### 6.2.4.5 Ensure audit configuration files mode is configured (Automated)

*PDF pages 938-940*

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

Run the following command to remove more permissive mode than 0640 from the audit configuration files:

```
# find /etc/audit/ -type f \( -name '*.conf' -o -name '*.rules' \) -exec chmod u-x,g-wx,o-rwx {} +
```

#### References

1. GRID: NIX-00000288

2. NIST SP 800-53:rev5:AU-9 a

3. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-2-4-6"></a>

### 6.2.4.6 Ensure audit configuration files owner is configured (Automated)

*PDF pages 941-942*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Audit configuration files control auditd and what events are audited.

#### Rationale

Access to the audit configuration files could allow unauthorized personnel to prevent the auditing of critical events.

Misconfigured audit configuration files may prevent the auditing of critical events or impact the system's performance by overwhelming the audit log. Misconfiguration of the audit configuration files may also make it more difficult to establish and investigate events relating to an incident.

#### Audit

Run the following command to verify that the audit configuration files have mode 640 or more restrictive and are owned by the root user and root group:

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

2. NIST SP 800-53:rev5:AU-9 a

3. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-2-4-7"></a>

### 6.2.4.7 Ensure audit configuration files group owner is configured (Automated)

*PDF pages 943-944*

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

2. NIST SP 800-53:rev5:AU-9 a

3. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-2-4-8"></a>

### 6.2.4.8 Ensure audit tools mode is configured (Automated)

*PDF pages 945-947*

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
   a_audit_tools=("/sbin/auditctl" "/sbin/aureport" "/sbin/ausearch" "/sbin/autrace" "/sbin/auditd" "/sbin/augenrules")
   for l_audit_tool in "${a_audit_tools[@]}"; do
      l_mode="$(stat -Lc '%#a' "$l_audit_tool")"
      if [ $(( "$l_mode" & "$l_perm_mask" )) -gt 0 ]; then
         l_output2="$l_output2\n - Audit tool \"$l_audit_tool\" is mode: \"$l_mode\" and should be mode: \"$l_maxperm\" or more restrictive"
      else
         l_output="$l_output\n - Audit tool \"$l_audit_tool\" is correctly configured to mode: \"$l_mode\""
      fi
   done
   if [ -z "$l_output2" ]; then
      echo -e "\n- Audit Result:\n  ** PASS **\n - * Correctly configured
* :$l_output"
   else
      echo -e "\n- Audit Result:\n  ** FAIL **\n - * Reasons for audit failure
* :$l_output2\n"
      [ -n "$l_output" ] && echo -e "\n - * Correctly configured * :\n$l_output\n"
   fi
   unset a_audit_tools
}
```

#### Remediation

Run the following command to remove more permissive mode from the audit tools:

```
# chmod go-w /sbin/auditctl /sbin/aureport /sbin/ausearch /sbin/autrace /sbin/auditd /sbin/augenrules
```

#### References

1. GRID: NIX-00000297

2. NIST SP 800-53:rev5:AU-9 a

3. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-6-2-4-9"></a>

### 6.2.4.9 Ensure audit tools owner is configured (Automated)

*PDF pages 948-949*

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
# stat -Lc "%n %U" /sbin/auditctl /sbin/aureport /sbin/ausearch /sbin/autrace /sbin/auditd /sbin/augenrules | awk '$2 != "root" {print}'
```

Nothing should be returned

#### Remediation

Run the following command to change the owner of the audit tools to the `root` user:

```
# chown root /sbin/auditctl /sbin/aureport /sbin/ausearch /sbin/autrace /sbin/auditd /sbin/augenrules
```

#### References

1. GRID: NIX-00000298

2. NIST SP 800-53:rev5:AU-9 a

3. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-6-2-4-10"></a>

### 6.2.4.10 Ensure audit tools group owner is configured (Automated)

*PDF pages 950-951*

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
# stat -Lc "%n %G" /sbin/auditctl /sbin/aureport /sbin/ausearch /sbin/autrace /sbin/auditd /sbin/augenrules | awk '$2 != "root" {print}'
```

Nothing should be returned

#### Remediation

Run the following command to change group ownership to the group `root`:

```
# chgrp root /sbin/auditctl /sbin/aureport /sbin/ausearch /sbin/autrace /sbin/auditd /sbin/augenrules
```

#### References

1. GRID: NIX-00000296

2. NIST SP 800-53:rev5:AU-9 a

3. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

## 6.3 Configure Integrity Checking

AIDE is a file integrity checking tool. While it cannot prevent intrusions, it can detect unauthorized changes to configuration files by alerting when the files are changed. When setting up AIDE, decide internally what the site policy will be concerning integrity checking. Review the AIDE quick start guide and AIDE documentation before proceeding.

**Note: - IF -** another local site approved solution is used, and configured to provide the capabilities covered by AIDE in this section, this section may be skipped.

<a id="rec-6-3-1"></a>

### 6.3.1 Ensure AIDE is installed (Automated)

*PDF pages 953-954*

> **Derived for automation** (not CIS text): packages query: aide; packages install: aide

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Advanced Intrusion Detection Environment (AIDE) is a intrusion detection tool that uses predefined rules to check the integrity of files and directories in the Linux operating system. AIDE has its own database to check the integrity of files and directories.

`aide` takes a snapshot of files and directories including modification times, permissions, and file hashes which can then be used to compare against the current state of the filesystem to detect modifications to the system.

#### Rationale

By monitoring the filesystem state compromised files can be detected to prevent or limit the exposure of accidental or malicious misconfigurations or modified binaries.

#### Audit

Run the following command and verify `aide` is installed:

```
# rpm -q aide

aide-<version>
```

#### Remediation

Run the following command to install `aide`:

```
# zypper install aide
```

Configure `aide` as appropriate for your environment. Consult the `aide` documentation for options.

Initialize `aide`:

Run the following commands:

```
# aide -i
```

```
# mv /var/lib/aide/aide.db.new /var/lib/aide/aide.db
```

#### References

1. GRID: NIX-00000347

2. NIST SP 800-53:rev5:SI-7 a

3. NIST CSF 2.0: DE.CM-09

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 13.2 Deploy a Host-Based Intrusion Detection Solution<br>Deploy a host-based intrusion detection solution on enterprise assets, where appropriate and/or supported. |  | ● | ● |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

The prelinking feature can interfere with `aide` because it alters binaries to speed up their start up times. Run `prelink -ua` to restore the binaries to their prelinked state, thus avoiding false positives from `aide`.

<a id="rec-6-3-2"></a>

### 6.3.2 Ensure filesystem integrity is regularly checked (Automated)

*PDF pages 955-957*

> **Derived for automation** (not CIS text): systemctl is-enabled: aidecheck.service aidecheck.timer; systemctl status: aidecheck.timer; systemctl enable: aidecheck.service; systemctl enable --now: aidecheck.timer; /etc/systemd/system/aidecheck.* owner=root group=root; /etc/systemd/system/aidecheck.* mode=0644

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Periodic checking of the filesystem integrity is needed to detect changes to the filesystem.

#### Rationale

Periodic file checking allows the system administrator to determine on a regular basis if critical files have been changed in an unauthorized fashion.

#### Audit

Run the following commands to verify a cron job scheduled to run the aide check.

```
# grep -Ers '^([^#]+\s+)?(\/usr\/s?bin\/|^\s*)aide(\.wrapper)?\s(--?\S+\s)*(--(check|update)|\$AIDEARGS)\b' /etc/cron.* /etc/crontab /var/spool/cron/
```

Ensure a cron job in compliance with site policy is returned.

**- OR -**

Run the following commands to verify that `aidecheck.service` and `aidecheck.timer` are enabled and `aidcheck.timer` is running

```
# systemctl is-enabled aidecheck.service
# systemctl is-enabled aidecheck.timer
# systemctl status aidecheck.timer
```

#### Remediation

**- IF -** `cron` will be used to schedule and run aide check

Run the following command:

```
# crontab -u root -e
```

Add the following line to the crontab:

```
0 5 * * * /usr/bin/aide --check
```

**- OR -**

**- IF -** `aidecheck.service` and `aidecheck.timer` will be used to schedule and run aide check:

Create or edit the file `/etc/systemd/system/aidecheck.service` and add the following lines:

```
[Unit]
Description=Aide Check

[Service]
Type=simple
ExecStart=/usr/bin/aide --check

[Install]
WantedBy=multi-user.target
```

Create or edit the file `/etc/systemd/system/aidecheck.timer` and add the following lines:

```
[Unit]
Description=Aide check every day at 5AM

[Timer]
OnCalendar=*-*-* 05:00:00
Unit=aidecheck.service

[Install]
WantedBy=multi-user.target
```

Run the following commands:

```
# chown root:root /etc/systemd/system/aidecheck.*
# chmod 0644 /etc/systemd/system/aidecheck.*
# systemctl daemon-reload
# systemctl enable aidecheck.service
# systemctl --now enable aidecheck.timer
```

#### References

1. GRID: NIX-00000349

2. NIST SP 800-53:rev5:SI-7 (1)

3. NIST CSF 2.0: DE.CM-09

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 13.2 Deploy a Host-Based Intrusion Detection Solution<br>Deploy a host-based intrusion detection solution on enterprise assets, where appropriate and/or supported. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |

#### Additional Information

The checking in this recommendation occurs every day at 5am. Alter the frequency and time of the checks in compliance with site policy.

<a id="rec-6-3-3"></a>

### 6.3.3 Ensure cryptographic mechanisms are used to protect the integrity of audit tools (Automated)

*PDF pages 958-963*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Audit tools include, but are not limited to, vendor-provided and open source audit tools needed to successfully view and manipulate audit information system activity and records. Audit tools include custom queries and report generators.

#### Rationale

Protecting the integrity of the tools used for auditing purposes is a critical step toward ensuring the integrity of audit information. Audit information includes all information (e.g., audit records, audit settings, and audit reports) needed to successfully audit information system activity.

Attackers may replace the audit tools or inject code into the existing tools with the purpose of providing the capability to hide or erase system activity from the audit logs.

Audit tools should be cryptographically signed in order to provide the capability to identify when the audit tools have been modified, manipulated, or replaced. An example is a checksum hash of the file or files.

#### Audit

Verify that Advanced Intrusion Detection Environment (AIDE) is properly configured .

Run the following script to verify:

- AIDE is configured to use cryptographic mechanisms to protect the integrity of audit tools:

- The following audit tool files include the options "p, i, n, u, g, s, b, acl, xattrs and sha512"

- auditctl

- auditd

- ausearch

- aureport

- autrace

- augenrules

```
#!/usr/bin/env bash

{
   a_output=();a_output2=();a_output3=();a_parlist=()
   l_systemd_analyze="$(whereis systemd-analyze | awk '{print $2}')"
   a_audit_files=("auditctl" "auditd" "ausearch" "aureport" "autrace" "augenrules")
   f_parameter_chk()
   {
      for l_tool_file in "${a_parlist[@]}"; do
         if grep -Pq -- '\b'"$l_tool_file"'\b' <<< "${!A_out[*]}"; then
            for l_string in "${!A_out[@]}"; do
               l_check="$(grep -Po -- '^\h*(\/usr)?\/sbin\/'"$l_tool_file"'\b' <<< "$l_string")"
               if [ -n "$l_check" ]; then
                  l_fname="$(printf '%s' "${A_out[$l_string]}")"
                  [ "$l_check" != "$(readlink -f "$l_check")" ] && \
                  a_output3+=("  - \"$l_check\" should be updated to: \"$(readlink -f "$l_check")\"" "    in: \"$l_fname\"")
                  a_missing=()
                  for l_var in "${a_items[@]}"; do
                     if ! grep -Pq -- "\b$l_var\b" <<< "$l_string"; then
                        a_missing+=("\"$l_var\"")
                     fi
                  done
                  if [ "${#a_missing[@]}" -gt 0 ]; then
                     a_output2+=(" - Option(s): ( ${a_missing[*]} ) are missing from: \"$l_tool_file\" in: \"$l_fname\"")
                  else
                     a_output+=(" - Audit tool file \"$l_tool_file\" exists as:" " \"$l_string\"" "   in the configuration file: \"$l_fname\"")
                  fi
               fi
            done
         else
            a_output2+=(" - Audit tool file \"$l_tool_file\" doesn't exist in an AIDE configuration file")
         fi
      done
   }
   f_aide_conf()
   {
      l_config_file="$(whereis aide.conf | awk '{print $2}')"
      if [ -f "$l_config_file" ]; then
         a_items=("p" "i" "n" "u" "g" "s" "b" "acl" "xattrs" "sha512")
         declare -A A_out
         while IFS= read -r l_out; do
            if grep -Pq -- '^\h*\#\h*\/[^#\n\r]+\.conf\b' <<< "$l_out"; then
               l_file="${l_out//# /}"
            else
               for i in "${a_parlist[@]}"; do
                  grep -Pq -- '^\h*(\/usr)?\/sbin\/'"$i"'\b' <<< "$l_out" && A_out+=(["$l_out"]="$l_file")
               done
            fi
         done < <("$l_systemd_analyze" cat-config "$l_config_file" | grep -Pio '^\h*([^#\n\r]+|#\h*\/[^#\n\r\h]+\.conf\b)')
         if [ "${#A_out[@]}" -gt 0 ]; then
            f_parameter_chk
         else
            a_output2+=(" - No audit tool files are configured in an AIDE configuration file")
         fi
      else
         a_output2+=(" - AIDE configuration file not found." "   Please verify AIDE is installed on the system")
      fi
   }
   for l_audit_file in "${a_audit_files[@]}"; do
      if [ -f "$(readlink -f "/sbin/$l_audit_file")" ]; then
         a_parlist+=("$l_audit_file")
      else
         a_output+=(" - Audit tool file \"$(readlink -f "/sbin/$l_audit_file")\" doesn't exist")
      fi
   done
   [ "${#a_parlist[@]}" -gt 0 ] && f_aide_conf
   if [ "${#a_output2[@]}" -le 0 ]; then
      printf '%s\n' "" "- Audit Result:" "  ** PASS **" "${a_output[@]}"
      [ "${#a_output3[@]}" -gt 0 ] && printf '%s\n' "" "  ** WARNING **" "${a_output3[@]}"
   else
      printf '%s\n' "" "- Audit Result:" "  ** FAIL **" "  * Reasons for audit failure *" "${a_output2[@]}" ""
      [ "${#a_output3[@]}" -gt 0 ] && printf '%s\n' "" "  ** WARNING **" "${a_output3[@]}"
      [ "${#a_output[@]}" -gt 0 ] && printf '%s\n' "- Correctly set:" "${a_output[@]}"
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

Edit `/etc/aide.conf` and add or update the following selection lines replacing `<PATH>` with the correct path returned in the command above:

```
# Audit Tools
<PATH>/auditctl p+i+n+u+g+s+b+acl+xattrs+sha512
<PATH>/auditd p+i+n+u+g+s+b+acl+xattrs+sha512
<PATH>/ausearch p+i+n+u+g+s+b+acl+xattrs+sha512
<PATH>/aureport p+i+n+u+g+s+b+acl+xattrs+sha512
<PATH>/autrace p+i+n+u+g+s+b+acl+xattrs+sha512
<PATH>/augenrules p+i+n+u+g+s+b+acl+xattrs+sha512
```

Example

```
# printf '\n%s' "# Audit Tools" "$(readlink -f /sbin/auditctl) p+i+n+u+g+s+b+acl+xattrs+sha512" "$(readlink -f /sbin/auditd) p+i+n+u+g+s+b+acl+xattrs+sha512" "$(readlink -f /sbin/ausearch) p+i+n+u+g+s+b+acl+xattrs+sha512" "$(readlink -f /sbin/aureport) p+i+n+u+g+s+b+acl+xattrs+sha512" "$(readlink -f /sbin/autrace) p+i+n+u+g+s+b+acl+xattrs+sha512" "$(readlink -f /sbin/augenrules) p+i+n+u+g+s+b+acl+xattrs+sha512" >> /etc/aide.conf
```

**Note: - IF -** `/etc/aide.conf` includes a `@@x_include` statement:

Example:

```
@@x_include /etc/aide.conf.d ^[a-zA-Z0-9_-]+$
```

- `@@x_include` FILE

- `@@x_include` DIRECTORY REGEX

- `@x_include` is identical to `@@include`, except that if a config file is executable it is run and the output is used as config.

- If the executable file exits with status greater than zero or writes to stderr aide stops with an error.

- For security reasons DIRECTORY and each executable config file must be owned by the current user and must not be group or world-writable.

#### References

1. GRID: NIX-00000348

2. NIST SP 800-53:rev5:AU-9 (3)

3. NIST CSF 2.0: DE.CM-09

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 13.2 Deploy a Host-Based Intrusion Detection Solution<br>Deploy a host-based intrusion detection solution on enterprise assets, where appropriate and/or supported. |  | ● | ● |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
