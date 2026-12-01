# CIS Microsoft Windows Server 2012 R2 v2.1.0

[Back to index](../README.md)

## 9 Windows Firewall With Advanced Security

This section contains recommendations for configuring the Windows Firewall.

## 9.1 Domain Profile

This section contains recommendations for the Domain Profile of the Windows Firewall.

<a id="rec-9-1-1"></a>

### 9.1.1 (L1) Set 'Windows Firewall: Domain: Firewall state' to 'On (recommended)' (Scored)

*PDF pages 265-266*

> **Derived for automation** (not CIS text): Windows Firewall: Domain: Firewall state = On (recommended); HKLM\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\EnableFirewall

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Select On (recommended) to have Windows Firewall with Advanced Security use the settings for this profile to filter network traffic. If you select Off, Windows Firewall with Advanced Security will not use any of the firewall rules or connection security rules for this profile.

The recommended state for this setting is: `On (recommended)`.

#### Rationale

If the firewall is turned off all traffic will be able to access the system and an attacker may be more easily able to remotely exploit a weakness in a network service.

#### Impact

None, this is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\EnableFirewall
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `On` `(recommended)`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Domain Profile\Firewall state
```

#### Default Value

On

#### References

1. CCE-36062-8

<a id="rec-9-1-2"></a>

### 9.1.2 (L1) Set 'Windows Firewall: Domain: Inbound connections' to 'Block (default)' (Scored)

*PDF pages 267-268*

> **Derived for automation** (not CIS text): Windows Firewall: Domain: Inbound connections = Block (default); HKLM\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\DefaultInboundAction

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This setting determines the behavior for inbound connections that do not match an inbound firewall rule. The default behavior is to block connections unless there are firewall rules to allow the connection.

The recommended state for this setting is: `Block (default)`.

#### Rationale

If the firewall allows all traffic to access the system then an attacker may be more easily able to remotely exploit a weakness in a network service.

#### Impact

None, this is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\DefaultInboundAction
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Block` `(default)`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Domain Profile\Inbound connections
```

#### Default Value

Block

#### References

1. CCE-38117-8

<a id="rec-9-1-3"></a>

### 9.1.3 (L1) Set 'Windows Firewall: Domain: Outbound connections' to 'Allow (default)' (Scored)

*PDF pages 269-270*

> **Derived for automation** (not CIS text): Windows Firewall: Domain: Outbound connections = Allow (default); HKLM\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\DefaultOutboundAction

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This setting determines the behavior for outbound connections that do not match an outbound firewall rule. In Windows Vista / Server 2008 and above, the default behavior is to allow connections unless there are firewall rules that block the connection.

The recommended state for this setting is: `Allow (default)`.

#### Rationale

Some people believe that it is prudent to block all outbound connections except those specifically approved by the user or administrator. Microsoft disagrees with this opinion, blocking outbound connections by default will force users to deal with a large number of dialog boxes prompting them to authorize or block applications such as their web browser or instant messaging software. Additionally, blocking outbound traffic has little value because if an attacker has compromised the system they can reconfigure the firewall anyway.

#### Impact

None, this is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\DefaultOutboundAction
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Allow` `(default)`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Domain Profile\Outbound connections
```

#### Default Value

Allow

#### References

1. CCE-36146-9

<a id="rec-9-1-4"></a>

### 9.1.4 (L1) Set 'Windows Firewall: Domain: Settings: Display a notification' to 'Yes' (Scored)

*PDF pages 271-272*

> **Derived for automation** (not CIS text): Windows Firewall: Domain: Settings: Display a notification = Yes; HKLM\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\DisableNotifications

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Select this option to have Windows Firewall with Advanced Security display notifications to the user when a program is blocked from receiving inbound connections.

**Note:** When the Apply local firewall rules setting is configured to `No`, it's recommended to also configure the `Display a notification setting` to `No`. Otherwise, users will continue to receive messages that ask if they want to unblock a restricted inbound connection, but the user's response will be ignored.

The recommended state for this setting is: `Yes`.

#### Rationale

Some organizations may prefer to avoid alarming users when firewall rules block certain types of network activity. However, notifications can be helpful when troubleshooting network issues involving the firewall.

#### Impact

If you configure this policy setting to Yes, Windows Firewall will display these notifications.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\DisableNotifications
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Yes`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Domain Profile\Settings Customize\Display a notification
```

#### Default Value

Yes

#### References

1. CCE-38041-0

<a id="rec-9-1-5"></a>

### 9.1.5 (L1) Set 'Windows Firewall: Domain: Settings: Allow unicast response' to 'No' (Scored)

*PDF pages 273-274*

> **Derived for automation** (not CIS text): Windows Firewall: Domain: Settings: Allow unicast response = No; HKLM\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\DisableUnicastResponsesToMulticastBroadcast

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This option is useful if you need to control whether this computer receives unicast responses to its outgoing multicast or broadcast messages.

The recommended state for this setting is: `No`.

#### Rationale

An attacker could respond to broadcast or multicast message with malicious payloads.

#### Impact

If you enable this setting and this computer sends multicast or broadcast messages to other computers, Windows Firewall with Advanced Security waits as long as three seconds for unicast responses from the other computers and then blocks all later responses. If you disable this setting and this computer sends a multicast or broadcast message to other computers, Windows Firewall with Advanced Security blocks the unicast responses sent by those other computers.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\DisableUnicastResponsesToMulticastBroadcast
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `No`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Domain Profile\Settings Customize\Allow unicast response
```

#### Default Value

Yes

#### References

1. CCE-37859-6

<a id="rec-9-1-6"></a>

### 9.1.6 (L1) Set 'Windows Firewall: Domain: Settings: Apply local firewall rules' to 'Yes (default)' (Scored)

*PDF pages 275-276*

> **Derived for automation** (not CIS text): Windows Firewall: Domain: Settings: Apply local firewall rules = Yes (default); HKLM\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\AllowLocalPolicyMerge

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This setting controls whether local administrators are allowed to create local firewall rules that apply together with firewall rules configured by Group Policy.

The recommended state for this setting is: `Yes (default)`.

#### Rationale

Users with administrative privileges might create firewall rules that expose the system to remote attack.

#### Impact

If you configure this setting to No, administrators can still create firewall rules, but the rules will not be applied. This setting is available only when configuring the policy through Group Policy.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\AllowLocalPolicyMerge
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Yes` `(default)`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Domain Profile\Settings Customize\Apply local firewall rules
```

#### Default Value

Yes

#### References

1. CCE-37860-4

<a id="rec-9-1-7"></a>

### 9.1.7 (L1) Set 'Windows Firewall: Domain: Settings: Apply local connection security rules' to 'Yes (default)' (Scored)

*PDF pages 277-278*

> **Derived for automation** (not CIS text): Windows Firewall: Domain: Settings: Apply local connection security rules = Yes (default); HKLM\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\AllowLocalIPsecPolicyMerge

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This setting controls whether local administrators are allowed to create connection security rules that apply together with connection security rules configured by Group Policy.

The recommended state for this setting is: `Yes (default)`.

#### Rationale

Users with administrative privileges might create firewall rules that expose the system to remote attack.

#### Impact

If you configure this setting to No, administrators can still create firewall rules, but the rules will not be applied. This setting is available only when configuring the policy through Group Policy.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\AllowLocalIPsecPolicyMerge
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Yes` `(default)`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Domain Profile\Settings Customize\Apply local connection security rules
```

#### Default Value

Yes

#### References

1. CCE-38040-2

<a id="rec-9-1-8"></a>

### 9.1.8 (L1) Set 'Windows Firewall: Domain: Logging: Name' to '%SYSTEMROOT%\System32\logfiles\firewall\domainfw.log' (Scored)

*PDF pages 279-280*

> **Derived for automation** (not CIS text): Windows Firewall: Domain: Logging: Name = %SYSTEMROOT%\System32\logfiles\firewall\domainfw.log; HKLM\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\Logging\LogFilePath

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Use this option to specify the path and name of the file in which Windows Firewall will write its log information.

The recommended state for this setting is: `%SYSTEMROOT%\System32\logfiles\firewall\domainfw.log`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users.

#### Impact

The log file will be stored in the specified file.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\Logging\LogFilePath
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `%SYSTEMROOT%\System32\logfiles\firewall\domainfw.log`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Domain Profile\Logging Customize\Name
```

#### Default Value

Not configured

#### References

1. CCE-37482-7

<a id="rec-9-1-9"></a>

### 9.1.9 (L1) Set 'Windows Firewall: Domain: Logging: Size limit (KB)' to '16,384 KB or greater' (Scored)

*PDF pages 281-282*

> **Derived for automation** (not CIS text): Windows Firewall: Domain: Logging: Size limit (KB) = 16,384 KB or greater; HKLM\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\Logging\LogFileSize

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
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\Logging\LogFileSize
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `16,384 KB` `or greater`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Domain Profile\Logging Customize\Size limit (KB)
```

#### Default Value

Not configured

#### References

1. CCE-36088-3

<a id="rec-9-1-10"></a>

### 9.1.10 (L1) Set 'Windows Firewall: Domain: Logging: Log dropped packets' to 'Yes' (Scored)

*PDF pages 283-284*

> **Derived for automation** (not CIS text): Windows Firewall: Domain: Logging: Log dropped packets = Yes; HKLM\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\Logging\LogDroppedPackets

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Use this option to log when Windows Firewall with Advanced Security discards an inbound packet for any reason. The log records why and when the packet was dropped. Look for entries with the word DROP in the action column of the log.

The recommended state for this setting is: `Yes`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users.

#### Impact

Information about dropped packets will be recorded in the firewall log file.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\Logging\LogDroppedPackets
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Yes`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Domain Profile\Logging Customize\Log dropped packets
```

#### Default Value

Not configured

#### References

1. CCE-37523-8

<a id="rec-9-1-11"></a>

### 9.1.11 (L1) Set 'Windows Firewall: Domain: Logging: Log successful connections' to 'Yes' (Scored)

*PDF pages 285-286*

> **Derived for automation** (not CIS text): Windows Firewall: Domain: Logging: Log successful connections = Yes; HKLM\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\Logging\LogSuccessfulConnections

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Use this option to log when Windows Firewall with Advanced Security allows an inbound connection. The log records why and when the connection was formed. Look for entries with the word ALLOW in the action column of the log.

The recommended state for this setting is: `Yes`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users.

#### Impact

Information about successful connections will be recorded in the firewall log file.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\Logging\LogSuccessfulConnections
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Yes`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Domain Profile\Logging Customize\Log successful connections
```

#### Default Value

Not configured

#### References

1. CCE-36393-7

## 9.2 Private Profile

This section contains recommendations for the Private Profile of the Windows Firewall.

<a id="rec-9-2-1"></a>

### 9.2.1 (L1) Set 'Windows Firewall: Private: Firewall state' to 'On (recommended)' (Scored)

*PDF pages 287-288*

> **Derived for automation** (not CIS text): Windows Firewall: Private: Firewall state = On (recommended); HKLM\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\EnableFirewall

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Select On (recommended) to have Windows Firewall with Advanced Security use the settings for this profile to filter network traffic. If you select Off, Windows Firewall with Advanced Security will not use any of the firewall rules or connection security rules for this profile.

The recommended state for this setting is: `On (recommended)`.

#### Rationale

If the firewall is turned off all traffic will be able to access the system and an attacker may be more easily able to remotely exploit a weakness in a network service.

#### Impact

None, this is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\EnableFirewall
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `On` `(recommended)`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Private Profile\Firewall state
```

#### Default Value

On

#### References

1. CCE-38239-0

<a id="rec-9-2-2"></a>

### 9.2.2 (L1) Set 'Windows Firewall: Private: Inbound connections' to 'Block (default)' (Scored)

*PDF pages 289-290*

> **Derived for automation** (not CIS text): Windows Firewall: Private: Inbound connections = Block (default); HKLM\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\DefaultInboundAction

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This setting determines the behavior for inbound connections that do not match an inbound firewall rule. The default behavior is to block connections unless there are firewall rules to allow the connection.

The recommended state for this setting is: `Block (default)`.

#### Rationale

If the firewall allows all traffic to access the system then an attacker may be more easily able to remotely exploit a weakness in a network service.

#### Impact

None, this is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\DefaultInboundAction
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Block` `(default)`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Private Profile\Inbound connections
```

#### Default Value

Block

#### References

1. CCE-38042-8

<a id="rec-9-2-3"></a>

### 9.2.3 (L1) Set 'Windows Firewall: Private: Outbound connections' to 'Allow (default)' (Scored)

*PDF pages 291-292*

> **Derived for automation** (not CIS text): Windows Firewall: Private: Outbound connections = Allow (default); HKLM\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\DefaultOutboundAction

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This setting determines the behavior for outbound connections that do not match an outbound firewall rule. The default behavior is to allow connections unless there are firewall rules that block the connection.

**Important:** If you set Outbound connections to Block and then deploy the firewall policy by using a GPO, computers that receive the GPO settings cannot receive subsequent Group Policy updates unless you create and deploy an outbound rule that enables Group Policy to work. Predefined rules for Core Networking include outbound rules that enable Group Policy to work. Ensure that these outbound rules are active, and thoroughly test firewall profiles before deploying.

The recommended state for this setting is: `Allow (default)`.

#### Rationale

Some people believe that it is prudent to block all outbound connections except those specifically approved by the user or administrator. Microsoft disagrees with this opinion, blocking outbound connections by default will force users to deal with a large number of dialog boxes prompting them to authorize or block applications such as their web browser or instant messaging software. Additionally, blocking outbound traffic has little value because if an attacker has compromised the system they can reconfigure the firewall anyway.

#### Impact

None, this is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\DefaultOutboundAction
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Allow` `(default)`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Private Profile\Outbound connections
```

#### Default Value

Allow

#### References

1. CCE-38332-3

<a id="rec-9-2-4"></a>

### 9.2.4 (L1) Set 'Windows Firewall: Private: Settings: Display a notification' to 'Yes' (Scored)

*PDF pages 293-294*

> **Derived for automation** (not CIS text): Windows Firewall: Private: Settings: Display a notification = Yes; HKLM\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\DisableNotifications

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Select this option to have Windows Firewall with Advanced Security display notifications to the user when a program is blocked from receiving inbound connections.

**Note:** When the `Apply local firewall rules` setting is configured to `No`, it's recommended to also also configure the `Display a notification` setting to `No`. Otherwise, users will continue to receive messages that ask if they want to unblock a restricted inbound connection, but the user's response will be ignored.

The recommended state for this setting is: `Yes`.

#### Rationale

Some organizations may prefer to avoid alarming users when firewall rules block certain types of network activity. However, notifications can be helpful when troubleshooting network issues involving the firewall.

#### Impact

If you configure this policy setting to Yes, Windows Firewall will display these notifications.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\DisableNotifications
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Yes:`

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Private Profile\Settings Customize\Display a notification
```

#### Default Value

Yes

#### References

1. CCE-37621-0

<a id="rec-9-2-5"></a>

### 9.2.5 (L1) Set 'Windows Firewall: Private: Settings: Allow unicast response' to 'No' (Scored)

*PDF pages 295-296*

> **Derived for automation** (not CIS text): Windows Firewall: Private: Settings: Allow unicast response = No; HKLM\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\DisableUnicastResponsesToMulticastBroadcast

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This option is useful if you need to control whether this computer receives unicast responses to its outgoing multicast or broadcast messages.

The recommended state for this setting is: `No`.

#### Rationale

An attacker could respond to broadcast or multicast message with malicious payloads.

#### Impact

If you enable this setting and this computer sends multicast or broadcast messages to other computers, Windows Firewall with Advanced Security waits as long as three seconds for unicast responses from the other computers and then blocks all later responses. If you disable this setting and this computer sends a multicast or broadcast message to other computers, Windows Firewall with Advanced Security blocks the unicast responses sent by those other computers.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\DisableUnicastResponsesToMulticastBroadcast
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `No`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Private Profile\Settings Customize\Allow unicast response
```

#### Default Value

Yes

#### References

1. CCE-37134-4

<a id="rec-9-2-6"></a>

### 9.2.6 (L1) Set 'Windows Firewall: Private: Settings: Apply local firewall rules' to 'Yes (default)' (Scored)

*PDF pages 297-298*

> **Derived for automation** (not CIS text): Windows Firewall: Private: Settings: Apply local firewall rules = Yes (default); HKLM\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\AllowLocalPolicyMerge

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This setting controls whether local administrators are allowed to create local firewall rules that apply together with firewall rules configured by Group Policy.

The recommended state for this setting is: `Yes (default)`.

#### Rationale

Users with administrative privileges might create firewall rules that expose the system to remote attack.

#### Impact

If you configure this setting to No, administrators can still create firewall rules, but the rules will not be applied. This setting is available only when configuring the policy through Group Policy.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\AllowLocalPolicyMerge
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Yes` `(default)`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Private Profile\Settings Customize\Apply local firewall rules
```

#### Default Value

Yes

#### References

1. CCE-37438-9

<a id="rec-9-2-7"></a>

### 9.2.7 (L1) Set 'Windows Firewall: Private: Settings: Apply local connection security rules' to 'Yes (default)' (Scored)

*PDF pages 299-300*

> **Derived for automation** (not CIS text): Windows Firewall: Private: Settings: Apply local connection security rules = Yes (default); HKLM\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\AllowLocalIPsecPolicyMerge

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This setting controls whether local administrators are allowed to create connection security rules that apply together with connection security rules configured by Group Policy.

The recommended state for this setting is: `Yes (default)`.

#### Rationale

Users with administrative privileges might create firewall rules that expose the system to remote attack.

#### Impact

If you configure this setting to No, administrators can still create firewall rules, but the rules will not be applied. This setting is available only when configuring the policy through Group Policy.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\AllowLocalIPsecPolicyMerge
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Yes` `(default)`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Private Profile\Settings Customize\Apply local connection security rules
```

#### Default Value

Yes

#### References

1. CCE-36063-6

<a id="rec-9-2-8"></a>

### 9.2.8 (L1) Set 'Windows Firewall: Private: Logging: Name' to '%SYSTEMROOT%\System32\logfiles\firewall\privatefw.log' (Scored)

*PDF pages 301-302*

> **Derived for automation** (not CIS text): Windows Firewall: Private: Logging: Name = %SYSTEMROOT%\System32\logfiles\firewall\privatefw.log; HKLM\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\Logging\LogFilePath

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Use this option to specify the path and name of the file in which Windows Firewall will write its log information.

The recommended state for this setting is: `%SYSTEMROOT%\System32\logfiles\firewall\privatefw.log`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users.

#### Impact

The log file will be stored in the specified file.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\Logging\LogFilePath
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `%SYSTEMROOT%\System32\logfiles\firewall\privatefw.log`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Private Profile\Logging Customize\Name
```

#### Default Value

Not configured

#### References

1. CCE-37569-1

<a id="rec-9-2-9"></a>

### 9.2.9 (L1) Set 'Windows Firewall: Private: Logging: Size limit (KB)' to '16,384 KB or greater' (Scored)

*PDF pages 303-304*

> **Derived for automation** (not CIS text): Windows Firewall: Private: Logging: Size limit (KB) = 16,384 KB or greater; HKLM\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\Logging\LogFileSize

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
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\Logging\LogFileSize
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `16,384 KB` `or greater`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Private Profile\Logging Customize\Size limit (KB)
```

#### Default Value

Not configured

#### References

1. CCE-38178-0

<a id="rec-9-2-10"></a>

### 9.2.10 (L1) Set 'Windows Firewall: Private: Logging: Log dropped packets' to 'Yes' (Scored)

*PDF pages 305-306*

> **Derived for automation** (not CIS text): Windows Firewall: Private: Logging: Log dropped packets = Yes; HKLM\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\Logging\LogDroppedPackets

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Use this option to log when Windows Firewall with Advanced Security discards an inbound packet for any reason. The log records why and when the packet was dropped. Look for entries with the word DROP in the action column of the log.

The recommended state for this setting is: `Yes`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users.

#### Impact

Information about dropped packets will be recorded in the firewall log file.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\Logging\LogDroppedPackets
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Yes`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Private Profile\Logging Customize\Log dropped packets
```

#### Default Value

Not configured

#### References

1. CCE-35972-9

<a id="rec-9-2-11"></a>

### 9.2.11 (L1) Set 'Windows Firewall: Private: Logging: Log successful connections' to 'Yes' (Scored)

*PDF pages 307-308*

> **Derived for automation** (not CIS text): Windows Firewall: Private: Logging: Log successful connections = Yes; HKLM\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\Logging\LogSuccessfulConnections

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Use this option to log when Windows Firewall with Advanced Security allows an inbound connection. The log records why and when the connection was formed. Look for entries with the word ALLOW in the action column of the log.

The recommended state for this setting is: `Yes`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users.

#### Impact

Information about successful connections will be recorded in the firewall log file.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\Logging\LogSuccessfulConnections
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Yes`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Private Profile\Logging Customize\Log successful connections
```

#### Default Value

Not configured

#### References

1. CCE-37387-8

## 9.3 Public Profile

This section contains recommendations for the Public Profile of the Windows Firewall.

<a id="rec-9-3-1"></a>

### 9.3.1 (L1) Set 'Windows Firewall: Public: Firewall state' to 'On (recommended)' (Scored)

*PDF pages 309-310*

> **Derived for automation** (not CIS text): Windows Firewall: Public: Firewall state = On (recommended); HKLM\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\EnableFirewall

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Select On (recommended) to have Windows Firewall with Advanced Security use the settings for this profile to filter network traffic. If you select Off, Windows Firewall with Advanced Security will not use any of the firewall rules or connection security rules for this profile.

The recommended state for this setting is: `On (recommended)`.

#### Rationale

If the firewall is turned off all traffic will be able to access the system and an attacker may be more easily able to remotely exploit a weakness in a network service.

#### Impact

None, this is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\EnableFirewall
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

On

#### References

1. CCE-37862-0

<a id="rec-9-3-2"></a>

### 9.3.2 (L1) Set 'Windows Firewall: Public: Inbound connections' to 'Block (default)' (Scored)

*PDF pages 311-312*

> **Derived for automation** (not CIS text): Windows Firewall: Public: Inbound connections = Block (default); HKLM\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\DefaultInboundAction

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This setting determines the behavior for inbound connections that do not match an inbound firewall rule. The default behavior is to block connections unless there are firewall rules to allow the connection.

The recommended state for this setting is: `Block (default)`.

#### Rationale

If the firewall allows all traffic to access the system then an attacker may be more easily able to remotely exploit a weakness in a network service.

#### Impact

None, this is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\DefaultInboundAction
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Block` `(default)`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Public Profile\Inbound connections
```

#### Default Value

Block

#### References

1. CCE-36057-8

<a id="rec-9-3-3"></a>

### 9.3.3 (L1) Set 'Windows Firewall: Public: Outbound connections' to 'Allow (default)' (Scored)

*PDF pages 313-314*

> **Derived for automation** (not CIS text): Windows Firewall: Public: Outbound connections = Allow (default); HKLM\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\DefaultOutboundAction

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This setting determines the behavior for outbound connections that do not match an outbound firewall rule. The default behavior is to allow connections unless there are firewall rules that block the connection.

**Important:** If you set Outbound connections to Block and then deploy the firewall policy by using a GPO, computers that receive the GPO settings cannot receive subsequent Group Policy updates unless you create and deploy an outbound rule that enables Group Policy to work. Predefined rules for Core Networking include outbound rules that enable Group Policy to work. Ensure that these outbound rules are active, and thoroughly test firewall profiles before deploying.

The recommended state for this setting is: `Allow (default)`.

#### Rationale

Some people believe that it is prudent to block all outbound connections except those specifically approved by the user or administrator. Microsoft disagrees with this opinion, blocking outbound connections by default will force users to deal with a large number of dialog boxes prompting them to authorize or block applications such as their web browser or instant messaging software. Additionally, blocking outbound traffic has little value because if an attacker has compromised the system they can reconfigure the firewall anyway.

#### Impact

None, this is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\DefaultOutboundAction
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Allow` `(default)`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Public Profile\Outbound connections
```

#### Default Value

Allow

#### References

1. CCE-37434-8

<a id="rec-9-3-4"></a>

### 9.3.4 (L1) Set 'Windows Firewall: Public: Display a notification' to 'Yes' (Scored)

*PDF pages 315-316*

> **Derived for automation** (not CIS text): Windows Firewall: Public: Display a notification = Yes; HKLM\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\DisableNotifications

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Select this option to have Windows Firewall with Advanced Security display notifications to the user when a program is blocked from receiving inbound connections.

**Note:** When the `Apply local firewall rules` setting is configured to Yes, it is also recommended to also configure the `Display a notification` setting to `Yes`. Otherwise, users will not receive messages that ask if they want to unblock a restricted inbound connection.

The recommended state for this setting is: `Yes`.

#### Rationale

Some organizations may prefer to avoid alarming users when firewall rules block certain types of network activity. However, notifications can be helpful when troubleshooting network issues involving the firewall.

#### Impact

If you configure this policy setting to No, Windows Firewall will not display these notifications.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\DisableNotifications
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to Yes:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Public Profile\Settings Customize\Display a notification
```

#### Default Value

Yes

#### References

1. CCE-38043-6

<a id="rec-9-3-5"></a>

### 9.3.5 (L1) Set 'Windows Firewall: Public: Allow unicast response' to 'No' (Scored)

*PDF pages 317-318*

> **Derived for automation** (not CIS text): Windows Firewall: Public: Allow unicast response = No; HKLM\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\DisableUnicastResponsesToMulticastBroadcast

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This option is useful if you need to control whether this computer receives unicast responses to its outgoing multicast or broadcast messages.

The recommended state for this setting is: `No`.

#### Rationale

An attacker could respond to broadcast or multicast message with malicious payloads.

#### Impact

If you enable this setting and this computer sends multicast or broadcast messages to other computers, Windows Firewall with Advanced Security waits as long as three seconds for unicast responses from the other computers and then blocks all later responses. If you disable this setting and this computer sends a multicast or broadcast message to other computers, Windows Firewall with Advanced Security blocks the unicast responses sent by those other computers.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\DisableUnicastResponsesToMulticastBroadcast
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `No`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Public Profile\Settings Customize\Allow unicast response
```

#### Default Value

Yes

#### References

1. CCE-36324-2

<a id="rec-9-3-6"></a>

### 9.3.6 (L1) Set 'Windows Firewall: Public: Apply local firewall rules' to 'Yes (default)' (Scored)

*PDF pages 319-320*

> **Derived for automation** (not CIS text): Windows Firewall: Public: Apply local firewall rules = Yes (default); HKLM\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\AllowLocalPolicyMerge

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This setting controls whether local administrators are allowed to create local firewall rules that apply together with firewall rules configured by Group Policy.

The recommended state for this setting is: `Yes (default)`.

#### Rationale

Users with administrative privileges might create firewall rules that expose the system to remote attack.

#### Impact

If you configure this setting to No, administrators can still create firewall rules, but the rules will not be applied. This setting is available only when configuring the policy through Group Policy.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\AllowLocalPolicyMerge
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Yes` `(default)`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Public Profile\Settings Customize\Apply local firewall rules
```

#### Default Value

Yes

#### References

1. CCE-37861-2

<a id="rec-9-3-7"></a>

### 9.3.7 (L1) Set 'Windows Firewall: Public: Apply local connection security rules' to 'No' (Scored)

*PDF pages 321-322*

> **Derived for automation** (not CIS text): Windows Firewall: Public: Apply local connection security rules = No; HKLM\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\AllowLocalIPsecPolicyMerge

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This setting controls whether local administrators are allowed to create connection security rules that apply together with connection security rules configured by Group Policy.

The recommended state for this setting is: `No`.

#### Rationale

Users with administrative privileges might create firewall rules that expose the system to remote attack.

#### Impact

If you configure this setting to No, administrators can still create firewall rules, but the rules will not be applied. This setting is available only when configuring the policy through Group Policy.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\AllowLocalIPsecPolicyMerge
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `No`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Public Profile\Settings Customize\Apply local connection security rules
```

#### Default Value

Yes

#### References

1. CCE-36268-1

<a id="rec-9-3-8"></a>

### 9.3.8 (L1) Set 'Windows Firewall: Public: Logging: Name' to '%SYSTEMROOT%\System32\logfiles\firewall\publicfw.log' (Scored)

*PDF pages 323-324*

> **Derived for automation** (not CIS text): Windows Firewall: Public: Logging: Name = %SYSTEMROOT%\System32\logfiles\firewall\publicfw.log; HKLM\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\Logging\LogFilePath

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Use this option to specify the path and name of the file in which Windows Firewall will write its log information.

The recommended state for this setting is: `%SYSTEMROOT%\System32\logfiles\firewall\publicfw.log`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users.

#### Impact

The log file will be stored in the specified file.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\Logging\LogFilePath
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `%SYSTEMROOT%\System32\logfiles\firewall\publicfw.log`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Public Profile\Logging Customize\Name
```

#### Default Value

Not configured

#### References

1. CCE-37266-4

<a id="rec-9-3-9"></a>

### 9.3.9 (L1) Set 'Windows Firewall: Public: Logging: Size limit (KB)' to '16,384 KB or greater' (Scored)

*PDF pages 325-326*

> **Derived for automation** (not CIS text): Windows Firewall: Public: Logging: Size limit (KB) = 16,384 KB or greater; HKLM\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\Logging\LogFileSize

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
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\Logging\LogFileSize
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `16,384 KB` `or greater`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Public Profile\Logging Customize\Size limit (KB)
```

#### Default Value

Not configured

#### References

1. CCE-36395-2

<a id="rec-9-3-10"></a>

### 9.3.10 (L1) Set 'Windows Firewall: Public: Logging: Log dropped packets' to 'Yes' (Scored)

*PDF pages 327-328*

> **Derived for automation** (not CIS text): Windows Firewall: Public: Logging: Log dropped packets = Yes; HKLM\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\Logging\LogDroppedPackets

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Use this option to log when Windows Firewall with Advanced Security discards an inbound packet for any reason. The log records why and when the packet was dropped. Look for entries with the word DROP in the action column of the log.

The recommended state for this setting is: `Yes`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users.

#### Impact

Information about dropped packets will be recorded in the firewall log file.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\Logging\LogDroppedPackets
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Yes`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Public Profile\Logging Customize\Log dropped packets
```

#### Default Value

Not configured

#### References

1. CCE-37265-6

<a id="rec-9-3-11"></a>

### 9.3.11 (L1) Set 'Windows Firewall: Public: Logging: Log successful connections' to 'Yes' (Scored)

*PDF pages 329-330*

> **Derived for automation** (not CIS text): Windows Firewall: Public: Logging: Log successful connections = Yes; HKLM\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\Logging\LogSuccessfulConnections

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Use this option to log when Windows Firewall with Advanced Security allows an inbound connection. The log records why and when the connection was formed. Look for entries with the word ALLOW in the action column of the log.

The recommended state for this setting is: `Yes`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users.

#### Impact

Information about successful connections will be recorded in the firewall log file.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\Logging\LogSuccessfulConnections
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Yes`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Public Profile\Logging Customize\Log successful connections
```

#### Default Value

Not configured

#### References

1. CCE-36394-5
