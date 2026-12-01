# CIS Bottlerocket Benchmark v1.0.0

[Back to index](../README.md)

## 4 Logging and Auditing

The items in this section describe how to configure logging using tools included in the distribution.

In addition to the local log files created by the steps in this section, it is also recommended that sites collect copies of their system logs on a secure, centralized log server via an encrypted connection. Not only does centralized logging help sites correlate events that may be occurring on multiple systems, but having a second copy of the system log information may be critical after a system compromise where the attacker has modified the local log files on the affected system(s). If a log correlation system is deployed, configure it to process the logs described in this section.

Because it is often necessary to correlate log information from many different systems (particularly after a security incident) it is recommended that the time be synchronized among systems and devices connected to the local network. The standard Internet protocol for time synchronization is the Network Time Protocol (NTP), which is supported by most network-ready devices.

It is important that all logs described in this section be monitored on a regular basis and correlated to determine trends. A seemingly innocuous entry in one log could be more significant when compared to an entry in another log.

## 4.1 Configure Logging

Logging services should be configured to prevent information leaks and to aggregate logs on a remote server so that they can be reviewed in the event of a system compromise and ease log analysis.

Bottlerocket ensures that all of its own logs are stored in the systemd journal. However, it does not provide direct support for shipping these logs to a remote server.

Log aggregation agents must be deployed through containers instead. You should configure your preferred log aggregation agent to read from the systemd journal, along with any other directories where container logs might be stored. The specific agent to deploy, and the details of its configuration, are a matter of site policy and will vary across organizations.

## 4.1.1 Configure journald

systemd-journald is a system service that collects and stores logging data. It creates and maintains structured, indexed journals based on logging information that is received from a variety of sources.

<a id="rec-4-1-1-1"></a>

### 4.1.1.1 Ensure journald is configured to write logs to persistent disk (Automated)

*PDF pages 75-76*

#### Profile Applicability

- Level 1 - Server

#### Description

Data from the journal may be stored in volatile memory or persisted locally on the server. Logs in memory will be lost upon a system reboot. By persisting logs to local disk on the server they are protected from loss.

#### Rationale

Writing log data to disk will provide the ability to forensically reconstruct events which may have impacted the operations or security of a system even after a system crash or reboot.

#### Audit

Review `/usr/lib/systemd/journald.conf.d/journald.conf` and verify that logs are persisted to disk:

```
# grep -Fw Storage /usr/lib/systemd/journald.conf.d/journald.conf Storage=persistent
```

#### Remediation

Update to a version of the OS with the correct journald configuration.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-4-1-2"></a>

### 4.1.2 Ensure permissions on journal files are configured (Automated)

*PDF pages 77-77*

#### Profile Applicability

- Level 1 - Server

#### Description

The journal is stored in `/var/log/journal`, and contains logged information from all services on the system.

#### Rationale

It is important to ensure that log files have the correct permissions to ensure that sensitive data is archived and protected.

#### Audit

Run the following command and verify that other has no permissions on any files and group does not have write or execute permissions on any files:

```
# find /var/log/journal -type f -perm /g+wx,o+rwx
```

#### Remediation

Run the following commands to set permissions on all existing log files:

```
# find /var/log/journal -type f -perm /g+wx,o+rwx -exec chmod g-wx,o-rwx "{}" +
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |
