# CIS Microsoft Windows Server 2012 R2 v1.0.0

[Back to index](../README.md)

## 18 Administrative Templates (Computer)

This section contains recommendations for administrative templates.

## 18.1 Control Panel

This section contains recommendation for the control panel.

## 18.1.1 Personalization

This section contains recommendations for personalization settings.

<a id="rec-18-1-1-1"></a>

### 18.1.1.1 Set 'Prevent enabling lock screen camera' to 'Enabled' (Scored)

*PDF pages 254-255*

> **Derived for automation** (not CIS text): Prevent enabling lock screen camera = Enabled; HKLM\Software\Policies\Microsoft\Windows\Personalization:NoLockScreenCamera

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

Disables the lock screen camera toggle switch in PC Settings and prevents a camera from being invoked on the lock screen.

#### Rationale

Disabling the lock screen camera extends the protection afforded by the lock screen to camera features.

#### Impact

If you enable this setting, users will no longer be able to enable or disable lock screen camera access in PC Settings, and the camera cannot be invoked on the lock screen.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\Personalization:NoLockScreenCamera
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
Computer Configuration\Administrative Templates\Control Panel\Personalization\Prevent enabling lock screen camera
```

#### Default Value

By default, users can enable invocation of an available camera on the lock screen.

#### References

1. CCE-38347-1

<a id="rec-18-1-1-2"></a>

### 18.1.1.2 Set 'Prevent enabling lock screen slide show' to 'Enabled' (Scored)

*PDF pages 255-256*

> **Derived for automation** (not CIS text): Prevent enabling lock screen slide show = Enabled; HKLM\Software\Policies\Microsoft\Windows\Personalization:NoLockScreenSlideshow

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

Disables the lock screen slide show settings in PC Settings and prevents a slide show from playing on the lock screen.

#### Rationale

Disabling the lock screen slide show extends the protection afforded by the lock screen to slide show contents.

#### Impact

If you enable this setting, users will no longer be able to modify slide show settings in PC Settings, and no slide show will ever start.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\Personalization:NoLockScreenSlideshow
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
Computer Configuration\Administrative Templates\Control Panel\Personalization\Prevent enabling lock screen slide show
```

#### Default Value

By default, users can enable a slide show that will run after they lock the machine.

#### References

1. CCE-38348-9

## 18.2 Network

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.3 Printers

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.4 SCM: Pass the Hash Mitigations

This section contains recommendations for mitigating pass the hash attacks.

<a id="rec-18-4-1"></a>

### 18.4.1 Set 'Apply UAC restrictions to local accounts on network logons' to 'Enabled' (Scored)

*PDF pages 256-257*

> **Derived for automation** (not CIS text): Apply UAC restrictions to local accounts on network logons = Enabled

#### Profile Applicability

  Level 1 - Member Server

#### Description

This setting controls whether local accounts can be used for remote administration via network logon (e.g., NET USE, connecting to C$, etc.). Local accounts are at high risk for credential theft when the same account and password is configured on multiple systems.  Enabling this policy significantly reduces that risk.

Enabled (recommended): Applies UAC token-filtering to local accounts on network logons. Membership in powerful group such as Administrators is disabled and powerful privileges are removed from the resulting access token. This configures the `LocalAccountTokenFilterPolicy` registry value to `0`. This is the default behavior for Windows.

Disabled: Allows local accounts to have full administrative rights when authenticating via network logon, by configuring the `LocalAccountTokenFilterPolicy` registry value to `1`.

For more information about local accounts and credential theft, see "Mitigating Pass-the-Hash (PtH) Attacks and Other Credential Theft Techniques" For more information about `LocalAccountTokenFilterPolicy`, see http://support.microsoft.com/kb/951016.

#### Rationale

Local accounts are at high risk for credential theft when the same account and password is configured on multiple systems.

#### Impact

If you enable this setting, Windows applies UAC token-filtering to local accounts on network logons. Membership in powerful group such as Administrators is disabled and powerful privileges are removed from the resulting access token. This configures the `LocalAccountTokenFilterPolicy` registry value to `0`. This is the default behavior for Windows.

If you disable this setting, Windows allows local accounts to have full administrative rights when authenticating via network logon, by configuring the LocalAccountTokenFilterPolicy registry value to 1.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to 0.

```
Computer Configuration\Administrative Templates\SCM: Pass the Hash Mitigations\Apply UAC restrictions to local accounts on network logons
```

#### Default Value

0

#### References

1. CCE-37069-2

<a id="rec-18-4-2"></a>

### 18.4.2 Set 'WDigest Authentication' to 'Disabled' (Scored)

*PDF pages 257-258*

> **Derived for automation** (not CIS text): WDigest Authentication = Disabled; HKLM\SYSTEM\CurrentControlSet\Control\SecurityProviders\WDigest\UseLogonCredential

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

When WDigest authentication is enabled, Lsass.exe retains a copy of the user's plaintext password in memory, where it can be at risk of theft. If this setting is not configured, WDigest authentication is disabled in Windows 8.1 and in Windows Server 2012 R2; it is enabled by default in earlier versions of Windows and Windows Server.

#### Rationale

Preventing the plaintext storage of credentials may reduce opportunity for credential theft.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\SecurityProviders\WDigest\UseLogonCredential
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`.

```
Computer Configuration\Administrative Templates\SCM: Pass the Hash Mitigations\WDigest Authentication (disabling may require KB2871997)
```

#### References

1. CCE-38444-6

## 18.5 Server

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.6 Start Menu and Taskbar

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7 System

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.1 Access-Denied Assistance

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.2 Audit Process Creation

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.3 Credentials Delegation

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.4 Device Installation

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.5 Device Redirection

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.6 Disk NV Cache

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.7 Disk Quotas

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.8 Distributed COM

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.9 Driver Installation

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.10 Early Launch Antimalware

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.11 Enhanced Storage Access

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.12 File Classification Infrastructure

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.13 File Share Shadow Copy Agent

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.14 File Share Shadow Copy Provider

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.15 Filesystem

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.16 Folder Redirection

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.17 Group Policy

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.18 Internet Communication Management

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.19 iSCSI

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.20 KDC

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.21 Kerberos

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.22 Locale Services

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.23 Logon

This section contains recommendations related to the logon process and lock screen.

<a id="rec-18-7-23-1"></a>

### 18.7.23.1 Set 'Do not display network selection UI' to 'Enabled' (Scored)

*PDF pages 261-262*

> **Derived for automation** (not CIS text): Do not display network selection UI = Enabled; HKLM\Software\Policies\Microsoft\Windows\System\DontDisplayNetworkSelectionUI

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to control whether anyone can interact with available networks UI on the logon screen.

#### Rationale

An unauthorized user could disconnect the PC from the network or can connect the PC to other available networks without signing into Windows.

#### Impact

If you enable this policy setting, the PC's network connectivity state cannot be changed without signing into Windows.

If you disable or don't configure this policy setting, any user can disconnect the PC from the network or can connect the PC to other available networks without signing into Windows.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.  This group policy setting is backed by the following registry location:

```
HKLM\Software\Policies\Microsoft\Windows\System\DontDisplayNetworkSelectionUI
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Enabled`.

```
Computer Configuration\Administrative Templates\System\Logon\Do not display network selection UI
```

#### References

1. CCE-38353-9

## 18.8 Windows Components

## 18.8.1 Active Directory Federation Services

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.2 ActiveX Installer Service

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.3 Add features to Windows 8.1

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.4 App Package Deployment

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.5 App runtime

This section contains recommendations for App runtime settings.

<a id="rec-18-8-5-1"></a>

### 18.8.5.1 Set 'Allow Microsoft accounts to be optional' to 'Enabled' (Scored)

*PDF pages 263-264*

> **Derived for automation** (not CIS text): Allow Microsoft accounts to be optional = Enabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System\MSAOptional

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting lets you control whether Microsoft accounts are optional for Windows Store apps that require an account to sign in. This policy only affects Windows Store apps that support it.

#### Rationale

Microsoft accounts cannot be centrally managed and as such enterprise credential security policies cannot be applied to them, which could put any information accessed by using Microsoft accounts at risk.

#### Impact

If you enable this policy setting, Windows Store apps that typically require a Microsoft account to sign in will allow users to sign in with an enterprise account instead.

If you disable or do not configure this policy setting, users will need to sign in with a Microsoft account.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

This group policy setting is backed by the following registry location:

```
HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System\MSAOptional
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Enabled`

```
Computer Configuration\Administrative Templates\Windows Components\App runtime\Allow Microsoft accounts to be optional
```

#### References

1. CCE-38354-7

## 18.8.6 Application Compatibility

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.7 AutoPlay Policies

This section contains recommendation for AutoPlay policies.

<a id="rec-18-8-7-1"></a>

### 18.8.7.1 Set 'Turn off Autoplay' to 'Enabled:All drives' (Scored)

*PDF pages 264-266*

> **Derived for automation** (not CIS text): Turn off Autoplay = Enabled:All drives; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer\NoDriveTypeAutoRun

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

Autoplay starts to read from a drive as soon as you insert media in the drive, which causes the setup file for programs or audio media to start immediately. An attacker could use this feature to launch a program to damage the computer or data on the computer. You can enable the Turn off Autoplay setting to disable the Autoplay feature. Autoplay is disabled by default on some removable drive types, such as floppy disk and network drives, but not on CD-ROM drives. Note You cannot use this policy setting to enable Autoplay on computer drives in which it is disabled by default, such as floppy disk and network drives. The recommended state for this setting is: `Enabled:All drives`.

#### Rationale

An attacker could use this feature to launch a program to damage a client computer or data on the computer.

#### Impact

Users will have to manually launch setup or installation programs that are provided on removable media.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer\NoDriveTypeAutoRun
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Enabled`.

```
Computer Configuration\Administrative Templates\Windows Components\AutoPlay Policies\Turn off Autoplay\Turn off Autoplay
```

Then set the `Turn off Autoplay on:` option to `All drives`.

#### Default Value

Not configured

#### References

1. CCE-36875-3

## 18.8.8 Backup

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.9 Biometrics

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.10 BitLocker Drive Encryption

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.11 Credential User Interface

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.12 Desktop Gadgets

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.13 Desktop Window Manager

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.14 Device and Driver Compatibility

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.15 Digital Locker

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.16 Edge UI

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.17 EMET

This section contains recommendations for configuring the Enhanced Mitigation Experience Toolkit (EMET).

<a id="rec-18-8-17-1"></a>

### 18.8.17.1 Ensure EMET is installed (Scored)

*PDF pages 267-267*

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

The enhanced mitigation experience toolkit (EMET) is free, supported, software developed by Microsoft that allows an enterprise to apply exploit mitigations to to applications that run on Windows.

#### Rationale

EMET mitigations help reduce the reliability of exploits that target vulnerable software running on Windows

#### Audit

Navigate to `Control Panel\Program\Programs and Features` and confirm "EMET 5.0" is listed in the `Name` column

#### Remediation

Install EMET 5.

<a id="rec-18-8-17-2"></a>

### 18.8.17.2 Set 'Default Protections for Internet Explorer' to 'Enabled' (Scored)

*PDF pages 267-268*

> **Derived for automation** (not CIS text): Default Protections for Internet Explorer = Enabled

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This settings determine if EMET mitigations are applied to Internet Explorer.

#### Rationale

Applying EMET mitigations to Internet Explorer will help reduce the reliability of exploits that target it.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

HEY_LOCAL_MACHINE\Software\Policies\Microsoft\EMET\Defaults:IE

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
Computer Configuration\Administrative Templates\Windows Components\EMET\Default Protections for Internet Explorer
```

#### References

1. CCE-38428-9

<a id="rec-18-8-17-3"></a>

### 18.8.17.3 Set 'Default Protections for Popular Software' to 'Enabled' (Scored)

*PDF pages 268-269*

> **Derived for automation** (not CIS text): Default Protections for Popular Software = Enabled

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This settings determine if EMET mitigations are applied to other popular software.

#### Rationale

Applying EMET mitigations to popular software packages will help reduce the reliability of exploits that target them.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
Computer Configuration\Administrative Templates\Windows Components\EMET\Default Protections for Popular Explorer
```

<a id="rec-18-8-17-4"></a>

### 18.8.17.4 Set 'Default Protections for Recommended Software' to 'Enabled' (Scored)

*PDF pages 269-269*

> **Derived for automation** (not CIS text): Default Protections for Recommended Software = Enabled

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This settings determine if recommended EMET mitigations are applied to WordPad, applications that are part of the Microsoft Office suite, Adobe Acrobat, Adobe Reader, and Oracle Java.

#### Rationale

Applying EMET mitigations to Internet Explorer will help reduce the reliability of exploits that target it.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
Computer Configuration\Administrative Templates\Windows Components\EMET\Default Protections for Recommended Software
```

#### References

1. CCE-38433-9

<a id="rec-18-8-17-5"></a>

### 18.8.17.5 Set 'System ASLR' to 'Enabled:Application Opt-In' (Scored)

*PDF pages 270-270*

> **Derived for automation** (not CIS text): System ASLR = Enabled:Application Opt-In; HKLM\Software\Policies\Microsoft\EMET\SysSettings:ASLR

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This setting determines how applications become enrolled in address space layout randomization (ASLR).

#### Rationale

ASLR reduces the predictability of process memory, which in-turn helps reduce the reliability of exploits targeting memory corruption vulnerabilities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\EMET\SysSettings:ASLR
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:Application Opt-In`.

```
Computer Configuration\Administrative Templates\Windows Components\EMET\ASLR Setting
```

<a id="rec-18-8-17-6"></a>

### 18.8.17.6 Set 'System DEP' to 'Enabled:Application Opt-Out' (Scored)

*PDF pages 270-271*

> **Derived for automation** (not CIS text): System DEP = Enabled:Application Opt-Out; HKLM\Software\Policies\Microsoft\EMET\SysSettings:DEP

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This setting determines how applications become enrolled in data execution protection (DEP).

#### Rationale

DEP marks pages of application memory as non-executable, which reduces a given exploit's ability to run attacker-controlled code.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\EMET\SysSettings:DEP
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:Application Opt-Out`.

```
Computer Configuration\Administrative Templates\Windows Components\EMET\DEP Setting
```

<a id="rec-18-8-17-7"></a>

### 18.8.17.7 Set 'System SEHOP' to 'Enabled:Application Opt-Out' (Scored)

*PDF pages 271-272*

> **Derived for automation** (not CIS text): System SEHOP = Enabled:Application Opt-Out; HKLM\Software\Policies\Microsoft\EMET\SysSettings:SEHOP

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This setting determines how applications become enrolled in structured exception handler overwrite protection (SEHOP).

#### Rationale

When a software component suffers from a memory corruption vulnerability, an exploit may be able to overwrite memory that contains data structures that control how the software handles exceptions. By corrupting these structures in a controlled manner, an exploit may be able to execute arbitrary code. SEHOP verifies the integrity of those structures before they are use to handle exceptions, which reduces the reliability of exploits that leverage structured exception handler overwrites.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\EMET\SysSettings:SEHOP
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:Application Opt-Out`.

```
Computer Configuration\Administrative Templates\Windows Components\EMET\SEHOP Setting
```

## 18.8.18 Event Forwarding

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.19 Event Log Service

This section contains recommendation for configuring the event log service.

## 18.8.19.1 Application

<a id="rec-18-8-19-1-1"></a>

### 18.8.19.1.1 Set 'Application: Control Event Log behavior when the log file reaches its maximum size' to 'Disabled' (Scored)

*PDF pages 272-273*

> **Derived for automation** (not CIS text): Application: Control Event Log behavior when the log file reaches its maximum size = Disabled; HKLM\Software\Policies\Microsoft\Windows\EventLog\Application\Retention

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting controls Event Log behavior when the log file reaches its maximum size. If you enable this policy setting and a log file reaches its maximum size, new events are not written to the log and are lost. If you disable or do not configure this policy setting and a log file reaches its maximum size, new events overwrite old events. **Note:** Old events may or may not be retained according to the "Backup log automatically when full"• policy setting. The recommended state for this setting is: `Disabled`.

#### Rationale

If new events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users

#### Impact

If you enable this policy setting and a log file reaches its maximum size, new events are not written to the log and are lost. If you disable or do not configure this policy setting and a log file reaches its maximum size, new events overwrite old events.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\EventLog\Application\Retention
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Disabled`.

```
Computer Configuration\Administrative Templates\Windows Components\Event Log Service\Application\Control Event Log behavior when the log file reaches its maximum size
```

#### Default Value

Disabled

#### References

1. CCE-37775-4

<a id="rec-18-8-19-1-2"></a>

### 18.8.19.1.2 Set 'Application: Maximum Log Size (KB)' to 'Enabled:32768 or greater' (Scored)

*PDF pages 273-275*

> **Derived for automation** (not CIS text): Application: Maximum Log Size (KB) = Enabled:32768 or greater; HKLM\Software\Policies\Microsoft\Windows\EventLog\Application\MaxSize

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting specifies the maximum size of the log file in kilobytes. If you enable this policy setting, you can configure the maximum log file size to be between 1 megabyte (1024 kilobytes) and 2 terabytes (2147483647 kilobytes) in kilobyte increments. If you disable or do not configure this policy setting, the maximum size of the log file will be set to the locally configured value. This value can be changed by the local administrator using the Log Properties dialog and it defaults to 20 megabytes. The recommended state for this setting is: `Enabled:32768 or greater`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users

#### Impact

When event logs fill to capacity, they will stop recording information unless the retention method for each is set so that the computer will overwrite the oldest entries with the most recent ones. To mitigate the risk of loss of recent data, you can configure the retention method so that older events are overwritten as needed. The consequence of this configuration is that older events will be removed from the logs. Attackers can take advantage of such a configuration, because they can generate a large number of extraneous events to overwrite any evidence of their attack. These risks can be somewhat reduced if you automate the archival and backup of event log data. Ideally, all specifically monitored events should be sent to a server that uses Microsoft Operations Manager (MOM) or some other automated monitoring tool. Such a configuration is particularly important because an attacker who successfully compromises a server could clear the Security log. If all events are sent to a monitoring server, then you will be able to gather forensic information about the attacker's activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\EventLog\Application\MaxSize
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Enabled`.

```
Computer Configuration\Administrative Templates\Windows Components\Event Log Service\Application\Specify the maximum log file size (KB)\Specify the maximum log file size (KB)
```

Then set the `Maximum Log Size (KB)` option to `32768 or greater`.

#### Default Value

20480 KB

#### References

1. CCE-37948-7

## 18.8.19.2 Security

<a id="rec-18-8-19-2-1"></a>

### 18.8.19.2.1 Set 'Security: Control Event Log behavior when the log file reaches its maximum size' to 'Disabled' (Scored)

*PDF pages 275-276*

> **Derived for automation** (not CIS text): Security: Control Event Log behavior when the log file reaches its maximum size = Disabled; HKLM\Software\Policies\Microsoft\Windows\EventLog\Security\Retention

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting controls Event Log behavior when the log file reaches its maximum size. If you enable this policy setting and a log file reaches its maximum size, new events are not written to the log and are lost. If you disable or do not configure this policy setting and a log file reaches its maximum size, new events overwrite old events. **Note:** Old events may or may not be retained according to the "Backup log automatically when full"• policy setting. The recommended state for this setting is: `Disabled`.

#### Rationale

If new events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users

#### Impact

If you enable this policy setting and a log file reaches its maximum size, new events are not written to the log and are lost. If you disable or do not configure this policy setting and a log file reaches its maximum size, new events overwrite old events.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\EventLog\Security\Retention
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Disabled`.

```
Computer Configuration\Administrative Templates\Windows Components\Event Log Service\Security\Control Event Log behavior when the log file reaches its maximum size
```

#### Default Value

Disabled

#### References

1. CCE-37145-0

<a id="rec-18-8-19-2-2"></a>

### 18.8.19.2.2 Set 'Security: Maximum Log Size (KB)' to 'Enabled:196608 or greater' (Scored)

*PDF pages 276-277*

> **Derived for automation** (not CIS text): Security: Maximum Log Size (KB) = Enabled:196608 or greater; HKLM\Software\Policies\Microsoft\Windows\EventLog\Security\MaxSize

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting specifies the maximum size of the log file in kilobytes. If you enable this policy setting, you can configure the maximum log file size to be between 1 megabyte (1024 kilobytes) and 2 terabytes (2147483647 kilobytes) in kilobyte increments. If you disable or do not configure this policy setting, the maximum size of the log file will be set to the locally configured value. This value can be changed by the local administrator using the Log Properties dialog and it defaults to 20 megabytes. The recommended state for this setting is: `Enabled:196608 or greater`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users

#### Impact

When event logs fill to capacity, they will stop recording information unless the retention method for each is set so that the computer will overwrite the oldest entries with the most recent ones. To mitigate the risk of loss of recent data, you can configure the retention method so that older events are overwritten as needed. The consequence of this configuration is that older events will be removed from the logs. Attackers can take advantage of such a configuration, because they can generate a large number of extraneous events to overwrite any evidence of their attack. These risks can be somewhat reduced if you automate the archival and backup of event log data. Ideally, all specifically monitored events should be sent to a server that uses Microsoft Operations Manager (MOM) or some other automated monitoring tool. Such a configuration is particularly important because an attacker who successfully compromises a server could clear the Security log. If all events are sent to a monitoring server, then you will be able to gather forensic information about the attacker's activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\EventLog\Security\MaxSize
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Enabled`.

```
Computer Configuration\Administrative Templates\Windows Components\Event Log Service\Security\Specify the maximum log file size (KB)\Specify the maximum log file size (KB)
```

Then set the `Maximum Log Size (KB)` option to `196608 or greater`.

#### Default Value

20480 KB

#### References

1. CCE-37695-4

## 18.8.19.3 Setup

<a id="rec-18-8-19-3-1"></a>

### 18.8.19.3.1 Set 'Setup: Control Event Log behavior when the log file reaches its maximum size' to 'Disabled' (Scored)

*PDF pages 277-278*

> **Derived for automation** (not CIS text): Setup: Control Event Log behavior when the log file reaches its maximum size = Disabled; HKLM\Software\Policies\Microsoft\Windows\EventLog\Setup\Retention

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting controls Event Log behavior when the log file reaches its maximum size. If you enable this policy setting and a log file reaches its maximum size, new events are not written to the log and are lost. If you disable or do not configure this policy setting and a log file reaches its maximum size, new events overwrite old events. Note: Old events may or may not be retained according to the "Backup log automatically when full"• policy setting. The recommended state for this setting is: `Disabled`.

#### Rationale

If new events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\EventLog\Setup\Retention
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`.

```
Computer Configuration\Administrative Templates\Windows Components\Event Log Service\Setup\Control Event Log behavior when the log file reaches its maximum size
```

#### Default Value

Disabled

#### References

1. CCE-34170-1

<a id="rec-18-8-19-3-2"></a>

### 18.8.19.3.2 Set 'Setup: Maximum Log Size (KB)' to 'Enabled:32768 or greater' (Scored)

*PDF pages 278-280*

> **Derived for automation** (not CIS text): Setup: Maximum Log Size (KB) = Enabled:32768 or greater; HKLM\Software\Policies\Microsoft\Windows\EventLog\Setup\MaxSize

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting specifies the maximum size of the log file in kilobytes. If you enable this policy setting, you can configure the maximum log file size to be between 1 megabyte (1024 kilobytes) and 2 terabytes (2147483647 kilobytes) in kilobyte increments. If you disable or do not configure this policy setting, the maximum size of the log file will be set to the locally configured value. This value can be changed by the local administrator using the Log Properties dialog and it defaults to 20 megabytes. The recommended state for this setting is: `Enabled:32768 or greater`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users

#### Impact

When event logs fill to capacity, they will stop recording information unless the retention method for each is set so that the computer will overwrite the oldest entries with the most recent ones. To mitigate the risk of loss of recent data, you can configure the retention method so that older events are overwritten as needed. The consequence of this configuration is that older events will be removed from the logs. Attackers can take advantage of such a configuration, because they can generate a large number of extraneous events to overwrite any evidence of their attack. These risks can be somewhat reduced if you automate the archival and backup of event log data. Ideally, all specifically monitored events should be sent to a server that uses Microsoft Operations Manager (MOM) or some other automated monitoring tool. Such a configuration is particularly important because an attacker who successfully compromises a server could clear the Security log. If all events are sent to a monitoring server, then you will be able to gather forensic information about the attacker's activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\EventLog\Setup\MaxSize
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
Computer Configuration\Administrative Templates\Windows Components\Event Log Service\Setup\Specify the maximum log file size (KB)
```

Then set the `Maximum Log Size (KB)` option to `32768 or greater`.

#### Default Value

20480 KB

#### References

1. CCE-35091-8

## 18.8.19.4 System

<a id="rec-18-8-19-4-1"></a>

### 18.8.19.4.1 Set 'System: Control Event Log behavior when the log file reaches its maximum size' to 'Disabled' (Scored)

*PDF pages 280-281*

> **Derived for automation** (not CIS text): System: Control Event Log behavior when the log file reaches its maximum size = Disabled; HKLM\Software\Policies\Microsoft\Windows\EventLog\System\Retention

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting controls Event Log behavior when the log file reaches its maximum size. If you enable this policy setting and a log file reaches its maximum size, new events are not written to the log and are lost. If you disable or do not configure this policy setting and a log file reaches its maximum size, new events overwrite old events. **Note:** Old events may or may not be retained according to the "Backup log automatically when full"• policy setting. The recommended state for this setting is: `Disabled`.

#### Rationale

If new events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users

#### Impact

If you enable this policy setting and a log file reaches its maximum size, new events are not written to the log and are lost. If you disable or do not configure this policy setting and a log file reaches its maximum size, new events overwrite old events.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\EventLog\System\Retention
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Disabled`.

```
Computer Configuration\Administrative Templates\Windows Components\Event Log Service\System\Control Event Log behavior when the log file reaches its maximum size
```

#### Default Value

Disabled

#### References

1. CCE-36160-0

<a id="rec-18-8-19-4-2"></a>

### 18.8.19.4.2 Set 'System: Maximum Log Size (KB)' to 'Enabled:32768 or greater' (Scored)

*PDF pages 281-282*

> **Derived for automation** (not CIS text): System: Maximum Log Size (KB) = Enabled:32768 or greater; HKLM\Software\Policies\Microsoft\Windows\EventLog\System\MaxSize

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting specifies the maximum size of the log file in kilobytes. If you enable this policy setting, you can configure the maximum log file size to be between 1 megabyte (1024 kilobytes) and 2 terabytes (2147483647 kilobytes) in kilobyte increments. If you disable or do not configure this policy setting, the maximum size of the log file will be set to the locally configured value. This value can be changed by the local administrator using the Log Properties dialog and it defaults to 20 megabytes. The recommended state for this setting is: `Enabled:32768 or greater`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users

#### Impact

When event logs fill to capacity, they will stop recording information unless the retention method for each is set so that the computer will overwrite the oldest entries with the most recent ones. To mitigate the risk of loss of recent data, you can configure the retention method so that older events are overwritten as needed. The consequence of this configuration is that older events will be removed from the logs. Attackers can take advantage of such a configuration, because they can generate a large number of extraneous events to overwrite any evidence of their attack. These risks can be somewhat reduced if you automate the archival and backup of event log data. Ideally, all specifically monitored events should be sent to a server that uses Microsoft Operations Manager (MOM) or some other automated monitoring tool. Such a configuration is particularly important because an attacker who successfully compromises a server could clear the Security log. If all events are sent to a monitoring server, then you will be able to gather forensic information about the attacker's activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\EventLog\System\MaxSize
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Enabled`.

```
Computer Configuration\Administrative Templates\Windows Components\Event Log Service\System\Specify the maximum log file size (KB)\Specify the maximum log file size (KB)
```

Then set the `Maximum Log Size (KB)` option to `32768 or greater`.

#### Default Value

20480 KB

#### References

1. CCE-36092-5

## 18.8.20 Event Viewer

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.21 Family Safety

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.22 File Explorer

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.23 File History

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.24 Game Explorer

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.25 HomeGroup

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.26 Import Video

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.27 Internet Explorer

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.28 Internet Information Services

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.29 Location and Sensors

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.30 Maintenance Scheduler

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.31 NetMeeting

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.32 Network Access Protection

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.33 Network Projector

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.34 OneDrive (formerly SkyDrive)

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.35 Online Assistance

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.36 Password Synchronization

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.37 Portable Operating System

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.38 Presentation Settings

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.39 Remote Desktop Services (formerly Terminal Services)

## 18.8.39.1 RD Licensing

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.39.2 Remote Desktop Connection Client

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.39.3 Remote Desktop Session Host

## 18.8.39.3.1 Application Compatibility

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.39.3.2 Connections

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.39.3.3 Device and Resource Redirection

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.39.3.4 Licensing

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.39.3.5 Printer Redirection

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.39.3.6 Profiles

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.39.3.7 RD Connection Broker

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.39.3.8 Remote Session Environment

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.39.3.9 Security

<a id="rec-18-8-39-3-9-1"></a>

### 18.8.39.3.9.1 Set 'Set client connection encryption level: Encryption Level' to 'Enabled: High Level' (Scored)

*PDF pages 286-287*

> **Derived for automation** (not CIS text): Set client connection encryption level: Encryption Level = Enabled: High Level; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services\MinEncryptionLevel

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting specifies whether the computer that is about to host the remote connection will enforce an encryption level for all data sent between it and the client computer for the remote session. Configure this setting in a manner that is consistent with the security and operational requirements of your organization.

#### Rationale

If Terminal Server client connections are allowed that use low level encryption, it is more likely that an attacker will be able to decrypt any captured Terminal Services network traffic.

#### Impact

Clients that do not support 128-bit encryption will be unable to establish Terminal Server sessions.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services\MinEncryptionLevel
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Session Host\Security\Set client connection encryption level\Set client connection encryption level: Encryption Level
```

#### Default Value

Not configured

#### References

1. CCE-36627-8

## 18.8.40 RSS Feeds

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.41 Search

This section contains recommendations for Search settings.

<a id="rec-18-8-41-1"></a>

### 18.8.41.1 Set 'Allow indexing of encrypted files' to 'Disabled' (Scored)

*PDF pages 287-288*

> **Derived for automation** (not CIS text): Allow indexing of encrypted files = Disabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\Windows Search\AllowIndexingEncryptedStoresOrItems

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows encrypted items to be indexed. If you enable this policy setting, indexing will attempt to decrypt and index the content (access restrictions will still apply). If you disable this policy setting, the search service components (including non-Microsoft components) are expected not to index encrypted items or encrypted stores. This policy setting is not configured by default. If you do not configure this policy setting, the local setting, configured through Control Panel, will be used. By default, the Control Panel setting is set to not index encrypted content.  When this setting is enabled or disabled, the index is rebuilt completely. Full volume encryption (such as BitLocker Drive Encryption or a non-Microsoft solution) must be used for the location of the index to maintain security for encrypted files.

#### Rationale

Indexing and allowing users to search encrypted files could potentially reveal confidential data stored within the encrypted files.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\Windows Search\AllowIndexingEncryptedStoresOrItems
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Administrative Templates\Windows Components\Search\Allow indexing of encrypted files
```

#### References

1. CCE-38277-0

## 18.8.42 Security Center

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.43 Server for NIS

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.44 Shutdown Options

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.45 Smart Card

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.46 Sound Recorder

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.47 Store

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.48 Sync your settings

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.49 Tablet PC

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.50 Task Scheduler

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.51 Windows Calendar

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.52 Windows Color System

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.53 Windows Customer Experience Improvement Program

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.54 Windows Defender

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.55 Windows Error Reporting

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.56 Windows Installer

<a id="rec-18-8-56-1"></a>

### 18.8.56.1 Set 'Always install with elevated privileges' to 'Disabled' (Scored)

*PDF pages 290-292*

> **Derived for automation** (not CIS text): Always install with elevated privileges = Disabled; HKLM\Software\Policies\Microsoft\Windows\Installer\AlwaysInstallElevated

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

Directs Windows Installer to use system permissions when it installs any program on the system. This setting extends elevated privileges to all programs. These privileges are usually reserved for programs that have been assigned to the user (offered on the desktop), assigned to the computer (installed automatically), or made available in Add or Remove Programs in Control Panel. This setting lets users install programs that require access to directories that the user might not have permission to view or change, including directories on highly restricted computers. If you disable this setting or do not configure it, the system applies the current user's permissions when it installs programs that a system administrator does not distribute or offer. Note: This setting appears both in the Computer Configuration and User Configuration folders. To make this setting effective, you must enable the setting in both folders. Caution: Skilled users can take advantage of the permissions this setting grants to change their privileges and gain permanent access to restricted files and folders. Note that the User Configuration version of this setting is not guaranteed to be secure. The recommended state for this setting is: `Disabled`.

#### Rationale

Users with limited privileges can exploit this feature by creating a Windows Installer installation package that creates a new local account that belongs to the local built-in Administrators group, adds their current account to the local built-in Administrators group, installs malicious software, or performs other unauthorized activities.

#### Impact

Windows Installer will apply the current user's permissions when it installs programs, this will prevent standard users from installing applications that affect system-wide configuration items.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\Installer\AlwaysInstallElevated
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Disabled`.

```
Computer Configuration\Administrative Templates\Windows Components\Windows Installer\Always install with elevated privileges
```

#### Default Value

Not configured

#### References

1. CCE-36919-9

## 18.8.57 Windows Logon Options

<a id="rec-18-8-57-1"></a>

### 18.8.57.1 Set 'Sign-in last interactive user automatically after a system- initiated restart' to 'Disabled' (Scored)

*PDF pages 292-293*

> **Derived for automation** (not CIS text): Sign-in last interactive user automatically after a system- initiated restart = Disabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System\DisableAutomaticRestartSignOn

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting controls whether a device will automatically sign-in the last interactive user after Windows Update restarts the system.

#### Rationale

The device could be restarted and information disclosure could occur through the lock screen apps configured for the user.

#### Impact

If you enable or do not configure this policy setting, the device securely saves the user's credentials (including the user name, domain and encrypted password) to configure automatic sign-in after a Windows Update restart. After the Windows Update restart, the user is automatically signed-in and the session is automatically locked with all the lock screen apps configured for that user.

If you disable this policy setting, the device does not store the user's credentials for automatic sign-in after a Windows Update restart. The users' lock screen apps are not restarted after the system restarts.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

This group policy setting is backed by the following registry location:

```
HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System\DisableAutomaticRestartSignOn
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Disabled`

```
Computer Configuration\Administrative Templates\Windows Components\Windows Logon Options\Sign-in last interactive user automatically after a system-initiated restart
```

#### References

1. CCE-36977-7

## 18.8.58 Windows Mail

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.59 Windows Media Center

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.60 Windows Media Digital Rights Management

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.61 Windows Media Player

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.62 Windows Messenger

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.63 Windows Mobility Center

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.64 Windows Movie Maker

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.65 Windows PowerShell

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.66 Windows Reliability Analysis

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.67 Windows Remote Management (WinRM)

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.68 Windows Remote Shell

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.69 Windows SideShow

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.70 Windows System Resource Manager

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.71 Windows Update

This section contains recommendations for Windows Update.

<a id="rec-18-8-71-1"></a>

### 18.8.71.1 Set 'Configure Automatic Updates' to 'Enabled' (Scored)

*PDF pages 295-296*

> **Derived for automation** (not CIS text): Configure Automatic Updates = Enabled; HKLM\Software\Policies\Microsoft\Windows\WindowsUpdate\AU\NoAutoUpdate

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting specifies whether computers in your environment will receive security updates from Windows Update or WSUS. If you configure this policy setting to Enabled, the operating system will recognize when a network connection is available and then use the network connection to search Windows Update or your designated intranet site for updates that apply to them. After you configure this policy setting to Enabled, select one of the following three options in the Configure Automatic Updates Properties dialog box to specify how the service will work: - Notify before downloading any updates and notify again before installing them. - Download the updates automatically and notify when they are ready to be installed. (Default setting) - Automatically download updates and install them on the schedule specified below. If you disable this policy setting, you will need to download and manually install any available updates from Windows Update. The recommended state for this setting is: `Enabled`.

#### Rationale

Although each version of Windows is thoroughly tested before release, it is possible that problems will be discovered after the products are shipped. The Configure Automatic Updates setting can help you ensure that the computers in your environment will always have the most recent critical operating system updates and service packs installed.

#### Impact

Critical operating system updates and service packs will automatically download and install at 3:00 A.M. daily.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WindowsUpdate\AU\NoAutoUpdate
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
Computer Configuration\Administrative Templates\Windows Components\Windows Update\Configure Automatic Updates
```

#### Default Value

Download the updates automatically and notify when they are ready to be installed

#### References

1. CCE-36172-5

<a id="rec-18-8-71-2"></a>

### 18.8.71.2 Set 'Configure Automatic Updates: Scheduled install day' to '0 - Every day' (Scored)

*PDF pages 296-297*

> **Derived for automation** (not CIS text): Configure Automatic Updates: Scheduled install day = 0 - Every day; HKLM\Software\Policies\Microsoft\Windows\WindowsUpdate\AU\ScheduledInstallDay

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting specifies whether computers in your environment will receive security updates from Windows Update or WSUS. If you configure this policy setting to Enabled, the operating system will recognize when a network connection is available and then use the network connection to search Windows Update or your designated intranet site for updates that apply to them.

After you configure this policy setting to Enabled, select one of the following three options in the Configure Automatic Updates Properties dialog box to specify how the service will work:

- Notify before downloading any updates and notify again before installing them.

- Download the updates automatically and notify when they are ready to be installed. (Default setting)

- Automatically download updates and install them on the schedule specified below. If you disable this policy setting, you will need to download and manually install any available updates from Windows Update. The recommended state for this setting is: `0 -` `Every day`.

#### Rationale

Although each version of Windows is thoroughly tested before release, it is possible that problems will be discovered after the products are shipped. The Configure Automatic Updates setting can help you ensure that the computers in your environment will always have the most recent critical operating system updates and service packs installed.

#### Impact

Critical operating system updates and service packs will automatically download and install at 3:00 A.M. daily.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WindowsUpdate\AU\ScheduledInstallDay
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `0 - Every` `day`.

```
Computer Configuration\Administrative Templates\Windows Components\Windows Update\Configure Automatic Updates: Scheduled install day
```

#### Default Value

Not Defined

#### References

1. CCE-36172-5

<a id="rec-18-8-71-3"></a>

### 18.8.71.3 Set 'Do not adjust default option to 'Install Updates and Shut Down' in Shut Down Windows dialog box' to 'Disabled' (Scored)

*PDF pages 297-298*

> **Derived for automation** (not CIS text): Do not adjust default option to 'Install Updates and Shut Down' in Shut Down Windows dialog box = Disabled; HKLM\Software\Policies\Microsoft\Windows\WindowsUpdate\AU\NoAUAsDefaultShutdownOption

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to manage whether the 'Install Updates and Shut Down' option is allowed to be the default choice in the Shut Down Windows dialog. Note that this policy setting has no impact if the Computer Configuration\Administrative Templates\Windows Components\Windows Update\Do not display 'Install Updates and Shut Down' option in Shut Down Windows dialog box policy setting is enabled. The recommended state for this setting is: `Disabled`.

#### Rationale

Updates are important for maintaining the ongoing security of a computer, therefore this setting should not be enabled.

#### Impact

If you enable this policy setting, the user's last shut down choice (Hibernate, Restart, etc.) is the default option in the Shut Down Windows dialog box, regardless of whether the 'Install Updates and Shut Down' option is available in the 'What do you want the computer to do?' list. If you disable or do not configure this policy setting, the 'Install Updates and Shut Down' option will be the default option in the Shut Down Windows dialog box if updates are available for installation at the time the user selects the Shut Down option in the Start menu.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WindowsUpdate\AU\NoAUAsDefaultShutdownOption
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`.

```
Computer Configuration\Administrative Templates\Windows Components\Windows Update\Do not adjust default option to 'Install Updates and Shut Down' in Shut Down Windows dialog box
```

#### Default Value

Disabled

#### References

1. CCE-36508-0

<a id="rec-18-8-71-4"></a>

### 18.8.71.4 Set 'Do not display 'Install Updates and Shut Down' option in Shut Down Windows dialog box' to 'Disabled' (Scored)

*PDF pages 299-300*

> **Derived for automation** (not CIS text): Do not display 'Install Updates and Shut Down' option in Shut Down Windows dialog box = Disabled; HKLM\Software\Policies\Microsoft\Windows\WindowsUpdate\AU\NoAUShutdownOption

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to manage whether the Install Updates and Shut Down option is displayed in the Shut Down Windows dialog box. This policy setting works in conjunction with the following Do not adjust default option to ‘Install Updates and Shut Down' in Shut Down Windows Dialog box setting. The recommended state for this setting is: `Disabled`.

#### Rationale

Updates are important for maintaining the ongoing security of a computer, therefore this setting should not be enabled.

#### Impact

If you disable this policy setting, the Install Updates and Shut Down option will display in the Shut Down Windows dialog box if updates are available when the user selects the Shut Down option in the Start menu.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WindowsUpdate\AU\NoAUShutdownOption
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`.

```
Computer Configuration\Administrative Templates\Windows Components\Windows Update\Do not display 'Install Updates and Shut Down' option in Shut Down Windows dialog box
```

#### Default Value

Disabled

#### References

1. CCE-37385-2

<a id="rec-18-8-71-5"></a>

### 18.8.71.5 Set 'No auto-restart with logged on users for scheduled automatic updates installations' to 'Disabled' (Scored)

*PDF pages 300-301*

> **Derived for automation** (not CIS text): No auto-restart with logged on users for scheduled automatic updates installations = Disabled; HKLM\Software\Policies\Microsoft\Windows\WindowsUpdate\AU\NoAutoRebootWithLoggedOnUsers

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting specifies that Automatic Updates will wait for computers to be restarted by the users who are logged on to them to complete a scheduled installation. If you enable the No auto-restart for scheduled Automatic Updates installations setting, Automatic Updates does not restart computers automatically during scheduled installations. Instead, Automatic Updates notifies users to restart their computers to complete the installations. You should note that Automatic Updates will not be able to detect future updates until restarts occur on the affected computers. If you disable or do not configure this setting, Automatic Updates will notify users that their computers will automatically restart in 5 minutes to complete the installations. The possible values for the No auto-restart for scheduled Automatic Updates installations setting are: - Enabled - Disabled - Not Configured Note: This setting applies only when you configure Automatic Updates to perform scheduled update installations. If you configure the Configure Automatic Updates setting to Disabled, this setting has no effect. The recommended state for this setting is: `Disabled`.

#### Rationale

Sometimes updates require updated computers to be restarted to complete an installation. If the computer cannot restart automatically, then the most recent update will not completely install and no new updates will download to the computer until it is restarted.

#### Impact

If you enable this policy setting, the operating systems on the servers in your environment will restart themselves automatically. For critical servers this could lead to a temporary denial of service (DoS) condition.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WindowsUpdate\AU\NoAutoRebootWithLoggedOnUsers
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`.

```
Computer Configuration\Administrative Templates\Windows Components\Windows Update\No auto-restart with logged on users for scheduled automatic updates installations
```

#### Default Value

Enabled

#### References

1. CCE-37027-0

<a id="rec-18-8-71-6"></a>

### 18.8.71.6 Set 'Reschedule Automatic Updates scheduled installations' to 'Enabled' (Scored)

*PDF pages 301-302*

> **Derived for automation** (not CIS text): Reschedule Automatic Updates scheduled installations = Enabled; HKLM\Software\Policies\Microsoft\Windows\WindowsUpdate\AU\RescheduleWaitTimeEnabled

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines the amount of time before previously scheduled Automatic Update installations will proceed after system startup. If you configure this policy setting to Enabled, a previously scheduled installation will begin after a specified number of minutes when you next start the computer. If you configure this policy setting to Disabled or Not configured, previously scheduled installations will occur during the next regularly scheduled installation time. Note: This policy setting only works when Automatic Updates is configured to perform scheduled update installations. If the Configure Automatic Updates setting is Disabled, the Reschedule Automatic Updates scheduled installations setting has no effect. You can enable the latter two settings to ensure that previously missed installations will be scheduled to install each time the computer restarts. The recommended state for this setting is: `Enabled`.

#### Rationale

If Automatic Updates is not forced to wait a few minutes after a restart, computers in your environment might not have enough time to completely start all of their applications and services. If you specify enough time after a restart, new update installations should not conflict with the computer's startup procedures.

#### Impact

Automatic Updates will not start until 10 minutes after the computer restarts.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WindowsUpdate\AU\RescheduleWaitTimeEnabled
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
Computer Configuration\Administrative Templates\Windows Components\Windows Update\Reschedule Automatic Updates scheduled installations
```

#### Default Value

Disabled

#### References

1. CCE-37390-2
