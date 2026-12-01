# CIS Microsoft Windows Server 2012 R2 Benchmark v2.4.0

[Back to index](../README.md)

## 9 Windows Firewall with Advanced Security

This section contains recommendations for configuring the Windows Firewall.

## 9.1 Domain Profile

This section contains recommendations for the Domain Profile of the Windows Firewall.

<a id="rec-9-1-1"></a>

### 9.1.1 (L1) Ensure 'Windows Firewall: Domain: Firewall state' is set to 'On (recommended)' (Scored)

*PDF pages 323-325*

> **Derived for automation** (not CIS text): Windows Firewall: Domain: Firewall state = On (recommended); HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\EnableFirewall

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Select On (recommended) to have Windows Firewall with Advanced Security use the settings for this profile to filter network traffic. If you select Off, Windows Firewall with Advanced Security will not use any of the firewall rules or connection security rules for this profile.

The recommended state for this setting is: `On (recommended)`.

#### Rationale

If the firewall is turned off all traffic will be able to access the system and an attacker may be more easily able to remotely exploit a weakness in a network service.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\EnableFirewall
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `On` `(recommended)`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Domain Profile\Firewall state
```

#### Default Value

On (recommended). (The Windows Firewall with Advanced Security will be active in this profile.)

#### References

1. CCE-36062-8

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v6 | 9.2 Leverage Host-based Firewalls<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |
| v7 | 11.1 Maintain Standard Security Configurations for Network Devices<br>Maintain standard, documented security configuration standards for all authorized network devices. |  |  |  |
| v7 | 11.2 Document Traffic Configuration Rules<br>All configuration rules that allow traffic to flow through network devices should be documented in a configuration management system with a specific business reason for each rule, a specific individual’s name responsible for that business need, and an expected duration of the need. |  |  |  |
| v7 | 11.3 Use Automated Tools to Verify Standard Device Configurations and Detect Changes<br>Compare all network device configuration against approved security configurations defined for each network device in use and alert when any deviations are discovered. |  |  |  |

<a id="rec-9-1-2"></a>

### 9.1.2 (L1) Ensure 'Windows Firewall: Domain: Inbound connections' is set to 'Block (default)' (Scored)

*PDF pages 326-327*

> **Derived for automation** (not CIS text): Windows Firewall: Domain: Inbound connections = Block (default); HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\DefaultInboundAction

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This setting determines the behavior for inbound connections that do not match an inbound firewall rule.

The recommended state for this setting is: `Block (default)`.

#### Rationale

If the firewall allows all traffic to access the system then an attacker may be more easily able to remotely exploit a weakness in a network service.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\DefaultInboundAction
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Block` `(default)`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Domain Profile\Inbound connections
```

#### Default Value

Block (default). (The Windows Firewall with Advanced Security will block all inbound connections that do not match an inbound firewall rule in this profile.)

#### References

1. CCE-38117-8

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v6 | 9.2 Leverage Host-based Firewalls<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |
| v7 | 11.2 Document Traffic Configuration Rules<br>All configuration rules that allow traffic to flow through network devices should be documented in a configuration management system with a specific business reason for each rule, a specific individual’s name responsible for that business need, and an expected duration of the need. |  |  |  |
| v7 | 11.3 Use Automated Tools to Verify Standard Device Configurations and Detect Changes<br>Compare all network device configuration against approved security configurations defined for each network device in use and alert when any deviations are discovered. |  |  |  |

<a id="rec-9-1-3"></a>

### 9.1.3 (L1) Ensure 'Windows Firewall: Domain: Outbound connections' is set to 'Allow (default)' (Scored)

*PDF pages 328-329*

> **Derived for automation** (not CIS text): Windows Firewall: Domain: Outbound connections = Allow (default); HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\DefaultOutboundAction

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This setting determines the behavior for outbound connections that do not match an outbound firewall rule.

The recommended state for this setting is: `Allow (default)`.

#### Rationale

Some people believe that it is prudent to block all outbound connections except those specifically approved by the user or administrator. Microsoft disagrees with this opinion, blocking outbound connections by default will force users to deal with a large number of dialog boxes prompting them to authorize or block applications such as their web browser or instant messaging software. Additionally, blocking outbound traffic has little value because if an attacker has compromised the system they can reconfigure the firewall anyway.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\DefaultOutboundAction
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Allow` `(default)`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Domain Profile\Outbound connections
```

#### Default Value

Allow (default). (The Windows Firewall with Advanced Security will allow all outbound connections in this profile unless there is a firewall rule explicitly blocking it.)

#### References

1. CCE-36146-9

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v6 | 9.2 Leverage Host-based Firewalls<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |
| v7 | 11.2 Document Traffic Configuration Rules<br>All configuration rules that allow traffic to flow through network devices should be documented in a configuration management system with a specific business reason for each rule, a specific individual’s name responsible for that business need, and an expected duration of the need. |  |  |  |
| v7 | 11.3 Use Automated Tools to Verify Standard Device Configurations and Detect Changes<br>Compare all network device configuration against approved security configurations defined for each network device in use and alert when any deviations are discovered. |  |  |  |

<a id="rec-9-1-4"></a>

### 9.1.4 (L1) Ensure 'Windows Firewall: Domain: Settings: Display a notification' is set to 'No' (Scored)

*PDF pages 330-331*

> **Derived for automation** (not CIS text): Windows Firewall: Domain: Settings: Display a notification = No; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\DisableNotifications

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Select this option to have Windows Firewall with Advanced Security display notifications to the user when a program is blocked from receiving inbound connections.

The recommended state for this setting is: `No`.

**Note:** When the `Apply local firewall rules` setting is configured to `No`, it's recommended to also configure the `Display a notification setting` to `No`. Otherwise, users will continue to receive messages that ask if they want to unblock a restricted inbound connection, but the user's response will be ignored.

#### Rationale

Firewall notifications can be complex and may confuse the end users, who would not be able to address the alert.

#### Impact

Windows Firewall will not display a notification when a program is blocked from receiving inbound connections.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\DisableNotifications
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `No`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Domain Profile\Settings Customize\Display a notification
```

#### Default Value

Yes. (Windows Firewall with Advanced Security will display a notification when a program is blocked from receiving inbound connections.)

#### References

1. CCE-38041-0

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 11.2 Document Traffic Configuration Rules<br>All configuration rules that allow traffic to flow through network devices should be documented in a configuration management system with a specific business reason for each rule, a specific individual’s name responsible for that business need, and an expected duration of the need. |  |  |  |
| v7 | 11.3 Use Automated Tools to Verify Standard Device Configurations and Detect Changes<br>Compare all network device configuration against approved security configurations defined for each network device in use and alert when any deviations are discovered. |  |  |  |

<a id="rec-9-1-5"></a>

### 9.1.5 (L1) Ensure 'Windows Firewall: Domain: Logging: Name' is set to '%SystemRoot%\System32\logfiles\firewall\domainfw.log' (Scored)

*PDF pages 332-333*

> **Derived for automation** (not CIS text): Windows Firewall: Domain: Logging: Name = %SystemRoot%\System32\logfiles\firewall\domainfw.log; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\Logging\LogFilePath

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Use this option to specify the path and name of the file in which Windows Firewall will write its log information.

The recommended state for this setting is: `%SystemRoot%\System32\logfiles\firewall\domainfw.log`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users.

#### Impact

The log file will be stored in the specified file.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\Logging\LogFilePath
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `%SystemRoot%\System32\logfiles\firewall\domainfw.log`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Domain Profile\Logging Customize\Name
```

#### Default Value

```
%SystemRoot%\System32\logfiles\firewall\pfirewall.log
```

#### References

1. CCE-37482-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v6 | 6.2 Ensure Audit Log Settings Support Appropriate Log Entry Formatting<br>Validate audit log settings for each hardware device and the software installed on it, ensuring that logs include a date, timestamp, source addresses, destination addresses, and various other useful elements of each packet and/or transaction. Systems should record logs in a standardized format such as syslog entries or those outlined by the Common Event Expression initiative. If systems cannot generate logs in a standardized format, log normalization tools can be deployed to convert logs into such a format. |  |  |  |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. |  |  |  |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  |  |  |
| v7 | 6.5 Central Log Management<br>Ensure that appropriate logs are being aggregated to a central log management system for analysis and review. |  |  |  |

<a id="rec-9-1-6"></a>

### 9.1.6 (L1) Ensure 'Windows Firewall: Domain: Logging: Size limit (KB)' is set to '16,384 KB or greater' (Scored)

*PDF pages 334-335*

> **Derived for automation** (not CIS text): Windows Firewall: Domain: Logging: Size limit (KB) = 16,384 KB or greater; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\Logging\LogFileSize

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Use this option to specify the size limit of the file in which Windows Firewall will write its log information.

The recommended state for this setting is: `16,384 KB or greater`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users.

#### Impact

The log file size will be limited to the specified size, old events will be overwritten by newer ones when the limit is reached.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\Logging\LogFileSize
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `16,384 KB` `or greater`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Domain Profile\Logging Customize\Size limit (KB)
```

#### Default Value

4,096 KB.

#### References

1. CCE-36088-3

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v6 | 6.3 Ensure Audit Logging Systems Are Not Subject To Loss (i.e. rotation/archive)<br>Ensure that all systems that store logs have adequate storage space for the logs generated on a regular basis, so that log files will not fill up between log rotation intervals. The logs must be archived and digitally signed on a periodic basis. |  |  |  |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  |  |  |
| v7 | 6.5 Central Log Management<br>Ensure that appropriate logs are being aggregated to a central log management system for analysis and review. |  |  |  |

<a id="rec-9-1-7"></a>

### 9.1.7 (L1) Ensure 'Windows Firewall: Domain: Logging: Log dropped packets' is set to 'Yes' (Scored)

*PDF pages 336-337*

> **Derived for automation** (not CIS text): Windows Firewall: Domain: Logging: Log dropped packets = Yes; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\Logging\LogDroppedPackets

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Use this option to log when Windows Firewall with Advanced Security discards an inbound packet for any reason. The log records why and when the packet was dropped. Look for entries with the word `DROP` in the action column of the log.

The recommended state for this setting is: `Yes`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users.

#### Impact

Information about dropped packets will be recorded in the firewall log file.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\Logging\LogDroppedPackets
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Yes`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Domain Profile\Logging Customize\Log dropped packets
```

#### Default Value

No (default). (Information about dropped packets will not be recorded in the firewall log file.)

#### References

1. CCE-37523-8

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v6 | 6.2 Ensure Audit Log Settings Support Appropriate Log Entry Formatting<br>Validate audit log settings for each hardware device and the software installed on it, ensuring that logs include a date, timestamp, source addresses, destination addresses, and various other useful elements of each packet and/or transaction. Systems should record logs in a standardized format such as syslog entries or those outlined by the Common Event Expression initiative. If systems cannot generate logs in a standardized format, log normalization tools can be deployed to convert logs into such a format. |  |  |  |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. |  |  |  |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  |  |  |
| v7 | 6.5 Central Log Management<br>Ensure that appropriate logs are being aggregated to a central log management system for analysis and review. |  |  |  |

<a id="rec-9-1-8"></a>

### 9.1.8 (L1) Ensure 'Windows Firewall: Domain: Logging: Log successful connections' is set to 'Yes' (Scored)

*PDF pages 338-339*

> **Derived for automation** (not CIS text): Windows Firewall: Domain: Logging: Log successful connections = Yes; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\Logging\LogSuccessfulConnections

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Use this option to log when Windows Firewall with Advanced Security allows an inbound connection. The log records why and when the connection was formed. Look for entries with the word `ALLOW` in the action column of the log.

The recommended state for this setting is: `Yes`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users.

#### Impact

Information about successful connections will be recorded in the firewall log file.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\DomainProfile\Logging\LogSuccessfulConnections
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Yes`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Domain Profile\Logging Customize\Log successful connections
```

#### Default Value

No (default). (Information about successful connections will not be recorded in the firewall log file.)

#### References

1. CCE-36393-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v6 | 6.2 Ensure Audit Log Settings Support Appropriate Log Entry Formatting<br>Validate audit log settings for each hardware device and the software installed on it, ensuring that logs include a date, timestamp, source addresses, destination addresses, and various other useful elements of each packet and/or transaction. Systems should record logs in a standardized format such as syslog entries or those outlined by the Common Event Expression initiative. If systems cannot generate logs in a standardized format, log normalization tools can be deployed to convert logs into such a format. |  |  |  |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. |  |  |  |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  |  |  |
| v7 | 6.5 Central Log Management<br>Ensure that appropriate logs are being aggregated to a central log management system for analysis and review. |  |  |  |

## 9.2 Private Profile

This section contains recommendations for the Private Profile of the Windows Firewall.

<a id="rec-9-2-1"></a>

### 9.2.1 (L1) Ensure 'Windows Firewall: Private: Firewall state' is set to 'On (recommended)' (Scored)

*PDF pages 340-341*

> **Derived for automation** (not CIS text): Windows Firewall: Private: Firewall state = On (recommended); HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\PrivateProfile:EnableFirewall

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Select On (recommended) to have Windows Firewall with Advanced Security use the settings for this profile to filter network traffic. If you select Off, Windows Firewall with Advanced Security will not use any of the firewall rules or connection security rules for this profile.

The recommended state for this setting is: `On (recommended)`.

#### Rationale

If the firewall is turned off all traffic will be able to access the system and an attacker may be more easily able to remotely exploit a weakness in a network service.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\PrivateProfile:EnableFirewall
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `On` `(recommended)`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Private Profile\Firewall state
```

#### Default Value

On (recommended). (The Windows Firewall with Advanced Security will be active in this profile.)

#### References

1. CCE-38239-0

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v6 | 9.2 Leverage Host-based Firewalls<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |
| v7 | 11.2 Document Traffic Configuration Rules<br>All configuration rules that allow traffic to flow through network devices should be documented in a configuration management system with a specific business reason for each rule, a specific individual’s name responsible for that business need, and an expected duration of the need. |  |  |  |
| v7 | 11.3 Use Automated Tools to Verify Standard Device Configurations and Detect Changes<br>Compare all network device configuration against approved security configurations defined for each network device in use and alert when any deviations are discovered. |  |  |  |

<a id="rec-9-2-2"></a>

### 9.2.2 (L1) Ensure 'Windows Firewall: Private: Inbound connections' is set to 'Block (default)' (Scored)

*PDF pages 342-343*

> **Derived for automation** (not CIS text): Windows Firewall: Private: Inbound connections = Block (default); HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\PrivateProfile:DefaultInboundAction

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This setting determines the behavior for inbound connections that do not match an inbound firewall rule.

The recommended state for this setting is: `Block (default)`.

#### Rationale

If the firewall allows all traffic to access the system then an attacker may be more easily able to remotely exploit a weakness in a network service.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\PrivateProfile:DefaultInboundAction
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Block` `(default)`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Private Profile\Inbound connections
```

#### Default Value

Block (default). (The Windows Firewall with Advanced Security will block all inbound connections that do not match an inbound firewall rule in this profile.)

#### References

1. CCE-38042-8

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v6 | 9.2 Leverage Host-based Firewalls<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |
| v7 | 11.2 Document Traffic Configuration Rules<br>All configuration rules that allow traffic to flow through network devices should be documented in a configuration management system with a specific business reason for each rule, a specific individual’s name responsible for that business need, and an expected duration of the need. |  |  |  |
| v7 | 11.3 Use Automated Tools to Verify Standard Device Configurations and Detect Changes<br>Compare all network device configuration against approved security configurations defined for each network device in use and alert when any deviations are discovered. |  |  |  |

<a id="rec-9-2-3"></a>

### 9.2.3 (L1) Ensure 'Windows Firewall: Private: Outbound connections' is set to 'Allow (default)' (Scored)

*PDF pages 344-345*

> **Derived for automation** (not CIS text): Windows Firewall: Private: Outbound connections = Allow (default); HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\PrivateProfile:DefaultOutboundAction

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This setting determines the behavior for outbound connections that do not match an outbound firewall rule.

The recommended state for this setting is: `Allow (default)`.

**Note:** If you set Outbound connections to Block and then deploy the firewall policy by using a GPO, computers that receive the GPO settings cannot receive subsequent Group Policy updates unless you create and deploy an outbound rule that enables Group Policy to work. Predefined rules for Core Networking include outbound rules that enable Group Policy to work. Ensure that these outbound rules are active, and thoroughly test firewall profiles before deploying.

#### Rationale

Some people believe that it is prudent to block all outbound connections except those specifically approved by the user or administrator. Microsoft disagrees with this opinion, blocking outbound connections by default will force users to deal with a large number of dialog boxes prompting them to authorize or block applications such as their web browser or instant messaging software. Additionally, blocking outbound traffic has little value because if an attacker has compromised the system they can reconfigure the firewall anyway.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\PrivateProfile:DefaultOutboundAction
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Allow` `(default)`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Private Profile\Outbound connections
```

#### Default Value

Allow (default). (The Windows Firewall with Advanced Security will allow all outbound connections in this profile unless there is a firewall rule explicitly blocking it.)

#### References

1. CCE-38332-3

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v6 | 9.2 Leverage Host-based Firewalls<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |
| v7 | 11.2 Document Traffic Configuration Rules<br>All configuration rules that allow traffic to flow through network devices should be documented in a configuration management system with a specific business reason for each rule, a specific individual’s name responsible for that business need, and an expected duration of the need. |  |  |  |
| v7 | 11.3 Use Automated Tools to Verify Standard Device Configurations and Detect Changes<br>Compare all network device configuration against approved security configurations defined for each network device in use and alert when any deviations are discovered. |  |  |  |

<a id="rec-9-2-4"></a>

### 9.2.4 (L1) Ensure 'Windows Firewall: Private: Settings: Display a notification' is set to 'No' (Scored)

*PDF pages 346-347*

> **Derived for automation** (not CIS text): Windows Firewall: Private: Settings: Display a notification = No; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\PrivateProfile:DisableNotifications

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Select this option to have Windows Firewall with Advanced Security display notifications to the user when a program is blocked from receiving inbound connections.

The recommended state for this setting is: `No`.

**Note:** When the `Apply local firewall rules` setting is configured to `No`, it's recommended to also configure the `Display a notification` setting to `No`. Otherwise, users will continue to receive messages that ask if they want to unblock a restricted inbound connection, but the user's response will be ignored.

#### Rationale

Firewall notifications can be complex and may confuse the end users, who would not be able to address the alert.

#### Impact

Windows Firewall will not display a notification when a program is blocked from receiving inbound connections.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\PrivateProfile:DisableNotifications
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `No`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Private Profile\Settings Customize\Display a notification
```

#### Default Value

Yes. (Windows Firewall with Advanced Security will display a notification when a program is blocked from receiving inbound connections.)

#### References

1. CCE-37621-0

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 11.2 Document Traffic Configuration Rules<br>All configuration rules that allow traffic to flow through network devices should be documented in a configuration management system with a specific business reason for each rule, a specific individual’s name responsible for that business need, and an expected duration of the need. |  |  |  |
| v7 | 11.3 Use Automated Tools to Verify Standard Device Configurations and Detect Changes<br>Compare all network device configuration against approved security configurations defined for each network device in use and alert when any deviations are discovered. |  |  |  |

<a id="rec-9-2-5"></a>

### 9.2.5 (L1) Ensure 'Windows Firewall: Private: Logging: Name' is set to '%SystemRoot%\System32\logfiles\firewall\privatefw.log' (Scored)

*PDF pages 348-349*

> **Derived for automation** (not CIS text): Windows Firewall: Private: Logging: Name = %SystemRoot%\System32\logfiles\firewall\privatefw.log; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\PrivateProfile\Logging:LogFilePath

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Use this option to specify the path and name of the file in which Windows Firewall will write its log information.

The recommended state for this setting is: `%SystemRoot%\System32\logfiles\firewall\privatefw.log`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users.

#### Impact

The log file will be stored in the specified file.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\PrivateProfile\Logging:LogFilePath
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `%SystemRoot%\System32\logfiles\firewall\privatefw.log`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Private Profile\Logging Customize\Name
```

#### Default Value

```
%SystemRoot%\System32\logfiles\firewall\pfirewall.log
```

#### References

1. CCE-37569-1

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v6 | 6.2 Ensure Audit Log Settings Support Appropriate Log Entry Formatting<br>Validate audit log settings for each hardware device and the software installed on it, ensuring that logs include a date, timestamp, source addresses, destination addresses, and various other useful elements of each packet and/or transaction. Systems should record logs in a standardized format such as syslog entries or those outlined by the Common Event Expression initiative. If systems cannot generate logs in a standardized format, log normalization tools can be deployed to convert logs into such a format. |  |  |  |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. |  |  |  |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  |  |  |
| v7 | 6.5 Central Log Management<br>Ensure that appropriate logs are being aggregated to a central log management system for analysis and review. |  |  |  |

<a id="rec-9-2-6"></a>

### 9.2.6 (L1) Ensure 'Windows Firewall: Private: Logging: Size limit (KB)' is set to '16,384 KB or greater' (Scored)

*PDF pages 350-351*

> **Derived for automation** (not CIS text): Windows Firewall: Private: Logging: Size limit (KB) = 16,384 KB or greater; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\PrivateProfile\Logging:LogFileSize

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Use this option to specify the size limit of the file in which Windows Firewall will write its log information.

The recommended state for this setting is: `16,384 KB or greater`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users.

#### Impact

The log file size will be limited to the specified size, old events will be overwritten by newer ones when the limit is reached.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\PrivateProfile\Logging:LogFileSize
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `16,384 KB` `or greater`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Private Profile\Logging Customize\Size limit (KB)
```

#### Default Value

4,096 KB.

#### References

1. CCE-38178-0

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v6 | 6.3 Ensure Audit Logging Systems Are Not Subject To Loss (i.e. rotation/archive)<br>Ensure that all systems that store logs have adequate storage space for the logs generated on a regular basis, so that log files will not fill up between log rotation intervals. The logs must be archived and digitally signed on a periodic basis. |  |  |  |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  |  |  |
| v7 | 6.5 Central Log Management<br>Ensure that appropriate logs are being aggregated to a central log management system for analysis and review. |  |  |  |

<a id="rec-9-2-7"></a>

### 9.2.7 (L1) Ensure 'Windows Firewall: Private: Logging: Log dropped packets' is set to 'Yes' (Scored)

*PDF pages 352-353*

> **Derived for automation** (not CIS text): Windows Firewall: Private: Logging: Log dropped packets = Yes; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\PrivateProfile\Logging:LogDroppedPackets

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Use this option to log when Windows Firewall with Advanced Security discards an inbound packet for any reason. The log records why and when the packet was dropped. Look for entries with the word `DROP` in the action column of the log.

The recommended state for this setting is: `Yes`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users.

#### Impact

Information about dropped packets will be recorded in the firewall log file.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\PrivateProfile\Logging:LogDroppedPackets
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Yes`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Private Profile\Logging Customize\Log dropped packets
```

#### Default Value

No (default). (Information about dropped packets will not be recorded in the firewall log file.)

#### References

1. CCE-35972-9

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v6 | 6.2 Ensure Audit Log Settings Support Appropriate Log Entry Formatting<br>Validate audit log settings for each hardware device and the software installed on it, ensuring that logs include a date, timestamp, source addresses, destination addresses, and various other useful elements of each packet and/or transaction. Systems should record logs in a standardized format such as syslog entries or those outlined by the Common Event Expression initiative. If systems cannot generate logs in a standardized format, log normalization tools can be deployed to convert logs into such a format. |  |  |  |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. |  |  |  |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  |  |  |
| v7 | 6.5 Central Log Management<br>Ensure that appropriate logs are being aggregated to a central log management system for analysis and review. |  |  |  |

<a id="rec-9-2-8"></a>

### 9.2.8 (L1) Ensure 'Windows Firewall: Private: Logging: Log successful connections' is set to 'Yes' (Scored)

*PDF pages 354-355*

> **Derived for automation** (not CIS text): Windows Firewall: Private: Logging: Log successful connections = Yes; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\PrivateProfile\Logging:LogSuccessfulConnections

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Use this option to log when Windows Firewall with Advanced Security allows an inbound connection. The log records why and when the connection was formed. Look for entries with the word `ALLOW` in the action column of the log.

The recommended state for this setting is: `Yes`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users.

#### Impact

Information about successful connections will be recorded in the firewall log file.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\PrivateProfile\Logging:LogSuccessfulConnections
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Yes`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Private Profile\Logging Customize\Log successful connections
```

#### Default Value

No (default). (Information about successful connections will not be recorded in the firewall log file.)

#### References

1. CCE-37387-8

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v6 | 6.2 Ensure Audit Log Settings Support Appropriate Log Entry Formatting<br>Validate audit log settings for each hardware device and the software installed on it, ensuring that logs include a date, timestamp, source addresses, destination addresses, and various other useful elements of each packet and/or transaction. Systems should record logs in a standardized format such as syslog entries or those outlined by the Common Event Expression initiative. If systems cannot generate logs in a standardized format, log normalization tools can be deployed to convert logs into such a format. |  |  |  |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. |  |  |  |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  |  |  |
| v7 | 6.5 Central Log Management<br>Ensure that appropriate logs are being aggregated to a central log management system for analysis and review. |  |  |  |

## 9.3 Public Profile

This section contains recommendations for the Public Profile of the Windows Firewall.

<a id="rec-9-3-1"></a>

### 9.3.1 (L1) Ensure 'Windows Firewall: Public: Firewall state' is set to 'On (recommended)' (Scored)

*PDF pages 356-357*

> **Derived for automation** (not CIS text): Windows Firewall: Public: Firewall state = On (recommended); HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\PublicProfile:EnableFirewall

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Select On (recommended) to have Windows Firewall with Advanced Security use the settings for this profile to filter network traffic. If you select Off, Windows Firewall with Advanced Security will not use any of the firewall rules or connection security rules for this profile.

The recommended state for this setting is: `On (recommended)`.

#### Rationale

If the firewall is turned off all traffic will be able to access the system and an attacker may be more easily able to remotely exploit a weakness in a network service.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\PublicProfile:EnableFirewall
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `On`

```
(recommended):
```

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Public Profile\Firewall state
```

#### Default Value

On (recommended). (The Windows Firewall with Advanced Security will be active in this profile.)

#### References

1. CCE-37862-0

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v6 | 9.2 Leverage Host-based Firewalls<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |
| v7 | 11.2 Document Traffic Configuration Rules<br>All configuration rules that allow traffic to flow through network devices should be documented in a configuration management system with a specific business reason for each rule, a specific individual’s name responsible for that business need, and an expected duration of the need. |  |  |  |
| v7 | 11.3 Use Automated Tools to Verify Standard Device Configurations and Detect Changes<br>Compare all network device configuration against approved security configurations defined for each network device in use and alert when any deviations are discovered. |  |  |  |

<a id="rec-9-3-2"></a>

### 9.3.2 (L1) Ensure 'Windows Firewall: Public: Inbound connections' is set to 'Block (default)' (Scored)

*PDF pages 358-359*

> **Derived for automation** (not CIS text): Windows Firewall: Public: Inbound connections = Block (default); HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\PublicProfile:DefaultInboundAction

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This setting determines the behavior for inbound connections that do not match an inbound firewall rule.

The recommended state for this setting is: `Block (default)`.

#### Rationale

If the firewall allows all traffic to access the system then an attacker may be more easily able to remotely exploit a weakness in a network service.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\PublicProfile:DefaultInboundAction
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Block` `(default)`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Public Profile\Inbound connections
```

#### Default Value

Block (default). (The Windows Firewall with Advanced Security will block all inbound connections that do not match an inbound firewall rule in this profile.)

#### References

1. CCE-36057-8

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v6 | 9.2 Leverage Host-based Firewalls<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |
| v7 | 11.2 Document Traffic Configuration Rules<br>All configuration rules that allow traffic to flow through network devices should be documented in a configuration management system with a specific business reason for each rule, a specific individual’s name responsible for that business need, and an expected duration of the need. |  |  |  |
| v7 | 11.3 Use Automated Tools to Verify Standard Device Configurations and Detect Changes<br>Compare all network device configuration against approved security configurations defined for each network device in use and alert when any deviations are discovered. |  |  |  |

<a id="rec-9-3-3"></a>

### 9.3.3 (L1) Ensure 'Windows Firewall: Public: Outbound connections' is set to 'Allow (default)' (Scored)

*PDF pages 360-361*

> **Derived for automation** (not CIS text): Windows Firewall: Public: Outbound connections = Allow (default); HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\PublicProfile:DefaultOutboundAction

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This setting determines the behavior for outbound connections that do not match an outbound firewall rule.

The recommended state for this setting is: `Allow (default)`.

**Note:** If you set Outbound connections to Block and then deploy the firewall policy by using a GPO, computers that receive the GPO settings cannot receive subsequent Group Policy updates unless you create and deploy an outbound rule that enables Group Policy to work. Predefined rules for Core Networking include outbound rules that enable Group Policy to work. Ensure that these outbound rules are active, and thoroughly test firewall profiles before deploying.

#### Rationale

Some people believe that it is prudent to block all outbound connections except those specifically approved by the user or administrator. Microsoft disagrees with this opinion, blocking outbound connections by default will force users to deal with a large number of dialog boxes prompting them to authorize or block applications such as their web browser or instant messaging software. Additionally, blocking outbound traffic has little value because if an attacker has compromised the system they can reconfigure the firewall anyway.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\PublicProfile:DefaultOutboundAction
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Allow` `(default)`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Public Profile\Outbound connections
```

#### Default Value

Allow (default). (The Windows Firewall with Advanced Security will allow all outbound connections in this profile unless there is a firewall rule explicitly blocking it.)

#### References

1. CCE-37434-8

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v6 | 9.2 Leverage Host-based Firewalls<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |
| v7 | 11.2 Document Traffic Configuration Rules<br>All configuration rules that allow traffic to flow through network devices should be documented in a configuration management system with a specific business reason for each rule, a specific individual’s name responsible for that business need, and an expected duration of the need. |  |  |  |
| v7 | 11.3 Use Automated Tools to Verify Standard Device Configurations and Detect Changes<br>Compare all network device configuration against approved security configurations defined for each network device in use and alert when any deviations are discovered. |  |  |  |

<a id="rec-9-3-4"></a>

### 9.3.4 (L1) Ensure 'Windows Firewall: Public: Settings: Display a notification' is set to 'No' (Scored)

*PDF pages 362-363*

> **Derived for automation** (not CIS text): Windows Firewall: Public: Settings: Display a notification = No; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\PublicProfile:DisableNotifications

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Select this option to have Windows Firewall with Advanced Security display notifications to the user when a program is blocked from receiving inbound connections.

The recommended state for this setting is: `No`.

#### Rationale

Some organizations may prefer to avoid alarming users when firewall rules block certain types of network activity. However, notifications can be helpful when troubleshooting network issues involving the firewall.

#### Impact

Windows Firewall will not display a notification when a program is blocked from receiving inbound connections.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\PublicProfile:DisableNotifications
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to 'No':

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Public Profile\Settings Customize\Display a notification
```

#### Default Value

Yes. (Windows Firewall with Advanced Security will display a notification when a program is blocked from receiving inbound connections.)

#### References

1. CCE-38043-6

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 11.2 Document Traffic Configuration Rules<br>All configuration rules that allow traffic to flow through network devices should be documented in a configuration management system with a specific business reason for each rule, a specific individual’s name responsible for that business need, and an expected duration of the need. |  |  |  |
| v7 | 11.3 Use Automated Tools to Verify Standard Device Configurations and Detect Changes<br>Compare all network device configuration against approved security configurations defined for each network device in use and alert when any deviations are discovered. |  |  |  |

<a id="rec-9-3-5"></a>

### 9.3.5 (L1) Ensure 'Windows Firewall: Public: Settings: Apply local firewall rules' is set to 'No' (Scored)

*PDF pages 364-365*

> **Derived for automation** (not CIS text): Windows Firewall: Public: Settings: Apply local firewall rules = No; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\PublicProfile:AllowLocalPolicyMerge

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This setting controls whether local administrators are allowed to create local firewall rules that apply together with firewall rules configured by Group Policy.

The recommended state for this setting is: `No`.

**Note:** When the `Apply local firewall rules` setting is configured to `No`, it's recommended to also configure the `Display a notification` setting to `No`. Otherwise, users will continue to receive messages that ask if they want to unblock a restricted inbound connection, but the user's response will be ignored.

#### Rationale

When in the Public profile, there should be no special local firewall exceptions per computer. These settings should be managed by a centralized policy.

#### Impact

Administrators can still create firewall rules, but the rules will not be applied.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\PublicProfile:AllowLocalPolicyMerge
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `No`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Public Profile\Settings Customize\Apply local firewall rules
```

#### Default Value

Yes (default). (Firewall rules created by administrators will be applied.)

#### References

1. CCE-37861-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v6 | 5.1 Minimize And Sparingly Use Administrative Privileges<br>Minimize administrative privileges and only use administrative accounts when they are required. Implement focused auditing on the use of administrative privileged functions and monitor for anomalous behavior. |  |  |  |
| v7 | 11.2 Document Traffic Configuration Rules<br>All configuration rules that allow traffic to flow through network devices should be documented in a configuration management system with a specific business reason for each rule, a specific individual’s name responsible for that business need, and an expected duration of the need. |  |  |  |
| v7 | 11.3 Use Automated Tools to Verify Standard Device Configurations and Detect Changes<br>Compare all network device configuration against approved security configurations defined for each network device in use and alert when any deviations are discovered. |  |  |  |

<a id="rec-9-3-6"></a>

### 9.3.6 (L1) Ensure 'Windows Firewall: Public: Settings: Apply local connection security rules' is set to 'No' (Scored)

*PDF pages 366-367*

> **Derived for automation** (not CIS text): Windows Firewall: Public: Settings: Apply local connection security rules = No; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\PublicProfile:AllowLocalIPsecPolicyMerge

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This setting controls whether local administrators are allowed to create connection security rules that apply together with connection security rules configured by Group Policy.

The recommended state for this setting is: `No`.

#### Rationale

Users with administrative privileges might create firewall rules that expose the system to remote attack.

#### Impact

Administrators can still create local connection security rules, but the rules will not be applied.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\PublicProfile:AllowLocalIPsecPolicyMerge
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `No`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Public Profile\Settings Customize\Apply local connection security rules
```

#### Default Value

Yes (default). (Local connection security rules created by administrators will be applied.)

#### References

1. CCE-36268-1

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v6 | 5.1 Minimize And Sparingly Use Administrative Privileges<br>Minimize administrative privileges and only use administrative accounts when they are required. Implement focused auditing on the use of administrative privileged functions and monitor for anomalous behavior. |  |  |  |
| v7 | 11.2 Document Traffic Configuration Rules<br>All configuration rules that allow traffic to flow through network devices should be documented in a configuration management system with a specific business reason for each rule, a specific individual’s name responsible for that business need, and an expected duration of the need. |  |  |  |
| v7 | 11.3 Use Automated Tools to Verify Standard Device Configurations and Detect Changes<br>Compare all network device configuration against approved security configurations defined for each network device in use and alert when any deviations are discovered. |  |  |  |

<a id="rec-9-3-7"></a>

### 9.3.7 (L1) Ensure 'Windows Firewall: Public: Logging: Name' is set to '%SystemRoot%\System32\logfiles\firewall\publicfw.log' (Scored)

*PDF pages 368-369*

> **Derived for automation** (not CIS text): Windows Firewall: Public: Logging: Name = %SystemRoot%\System32\logfiles\firewall\publicfw.log; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\PublicProfile\Logging:LogFilePath

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Use this option to specify the path and name of the file in which Windows Firewall will write its log information.

The recommended state for this setting is: `%SystemRoot%\System32\logfiles\firewall\publicfw.log`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users.

#### Impact

The log file will be stored in the specified file.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\PublicProfile\Logging:LogFilePath
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `%SystemRoot%\System32\logfiles\firewall\publicfw.log`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Public Profile\Logging Customize\Name
```

#### Default Value

```
%SystemRoot%\System32\logfiles\firewall\pfirewall.log
```

#### References

1. CCE-37266-4

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v6 | 6.2 Ensure Audit Log Settings Support Appropriate Log Entry Formatting<br>Validate audit log settings for each hardware device and the software installed on it, ensuring that logs include a date, timestamp, source addresses, destination addresses, and various other useful elements of each packet and/or transaction. Systems should record logs in a standardized format such as syslog entries or those outlined by the Common Event Expression initiative. If systems cannot generate logs in a standardized format, log normalization tools can be deployed to convert logs into such a format. |  |  |  |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. |  |  |  |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  |  |  |
| v7 | 6.5 Central Log Management<br>Ensure that appropriate logs are being aggregated to a central log management system for analysis and review. |  |  |  |

<a id="rec-9-3-8"></a>

### 9.3.8 (L1) Ensure 'Windows Firewall: Public: Logging: Size limit (KB)' is set to '16,384 KB or greater' (Scored)

*PDF pages 370-371*

> **Derived for automation** (not CIS text): Windows Firewall: Public: Logging: Size limit (KB) = 16,384 KB or greater; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\PublicProfile\Logging:LogFileSize

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Use this option to specify the size limit of the file in which Windows Firewall will write its log information.

The recommended state for this setting is: `16,384 KB or greater`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users.

#### Impact

The log file size will be limited to the specified size, old events will be overwritten by newer ones when the limit is reached.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\PublicProfile\Logging:LogFileSize
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `16,384 KB` `or greater`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Public Profile\Logging Customize\Size limit (KB)
```

#### Default Value

4,096 KB.

#### References

1. CCE-36395-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v6 | 6.3 Ensure Audit Logging Systems Are Not Subject To Loss (i.e. rotation/archive)<br>Ensure that all systems that store logs have adequate storage space for the logs generated on a regular basis, so that log files will not fill up between log rotation intervals. The logs must be archived and digitally signed on a periodic basis. |  |  |  |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  |  |  |
| v7 | 6.5 Central Log Management<br>Ensure that appropriate logs are being aggregated to a central log management system for analysis and review. |  |  |  |

<a id="rec-9-3-9"></a>

### 9.3.9 (L1) Ensure 'Windows Firewall: Public: Logging: Log dropped packets' is set to 'Yes' (Scored)

*PDF pages 372-373*

> **Derived for automation** (not CIS text): Windows Firewall: Public: Logging: Log dropped packets = Yes; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\PublicProfile\Logging:LogDroppedPackets

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Use this option to log when Windows Firewall with Advanced Security discards an inbound packet for any reason. The log records why and when the packet was dropped. Look for entries with the word `DROP` in the action column of the log.

The recommended state for this setting is: `Yes`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users.

#### Impact

Information about dropped packets will be recorded in the firewall log file.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\PublicProfile\Logging:LogDroppedPackets
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Yes`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Public Profile\Logging Customize\Log dropped packets
```

#### Default Value

No (default). (Information about dropped packets will not be recorded in the firewall log file.)

#### References

1. CCE-37265-6

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v6 | 6.2 Ensure Audit Log Settings Support Appropriate Log Entry Formatting<br>Validate audit log settings for each hardware device and the software installed on it, ensuring that logs include a date, timestamp, source addresses, destination addresses, and various other useful elements of each packet and/or transaction. Systems should record logs in a standardized format such as syslog entries or those outlined by the Common Event Expression initiative. If systems cannot generate logs in a standardized format, log normalization tools can be deployed to convert logs into such a format. |  |  |  |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. |  |  |  |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  |  |  |
| v7 | 6.5 Central Log Management<br>Ensure that appropriate logs are being aggregated to a central log management system for analysis and review. |  |  |  |

<a id="rec-9-3-10"></a>

### 9.3.10 (L1) Ensure 'Windows Firewall: Public: Logging: Log successful connections' is set to 'Yes' (Scored)

*PDF pages 374-375*

> **Derived for automation** (not CIS text): Windows Firewall: Public: Logging: Log successful connections = Yes; HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall\PublicProfile\Logging:LogSuccessfulConnections

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Use this option to log when Windows Firewall with Advanced Security allows an inbound connection. The log records why and when the connection was formed. Look for entries with the word `ALLOW` in the action column of the log.

The recommended state for this setting is: `Yes`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users.

#### Impact

Information about successful connections will be recorded in the firewall log file.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsFirewall\PublicProfile\Logging:LogSuccessfulConnections
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Yes`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Public Profile\Logging Customize\Log successful connections
```

#### Default Value

No (default). (Information about successful connections will not be recorded in the firewall log file.)

#### References

1. CCE-36394-5

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v6 | 6.2 Ensure Audit Log Settings Support Appropriate Log Entry Formatting<br>Validate audit log settings for each hardware device and the software installed on it, ensuring that logs include a date, timestamp, source addresses, destination addresses, and various other useful elements of each packet and/or transaction. Systems should record logs in a standardized format such as syslog entries or those outlined by the Common Event Expression initiative. If systems cannot generate logs in a standardized format, log normalization tools can be deployed to convert logs into such a format. |  |  |  |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. |  |  |  |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  |  |  |
| v7 | 6.5 Central Log Management<br>Ensure that appropriate logs are being aggregated to a central log management system for analysis and review. |  |  |  |
