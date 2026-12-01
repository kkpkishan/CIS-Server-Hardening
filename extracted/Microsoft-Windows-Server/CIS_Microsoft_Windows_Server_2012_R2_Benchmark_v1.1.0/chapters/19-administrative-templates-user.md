# CIS Microsoft Windows Server 2012 R2 v1.1.0

[Back to index](../README.md)

## 19 Administrative Templates (User)

## 19.1 Control Panel

## 19.1.1 Add or Remove Programs

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.1.2 Display

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.1.3 Personalization

<a id="rec-19-1-3-1"></a>

### 19.1.3.1 Set 'Enable screen saver' to 'Enabled' (Scored)

*PDF pages 308-309*

> **Derived for automation** (not CIS text): Enable screen saver = Enabled; HKU\<SID>\Software\Policies\Microsoft\Windows\Control Panel\Desktop\ScreenSaveActive

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to manage whether or not screen savers run. If the Screen Saver setting is disabled screen savers do not run and the screen saver section of the Screen Saver tab in Display in Control Panel is disabled. If this setting is enabled a screen saver will run if the following two conditions are met: first, that a valid screen saver is specified on the client via the Screen Saver Executable Name group policy setting or Control Panel on the client. Second, the screensaver timeout is set to a value greater than zero via the Screen Saver Timeout group policy setting or Control Panel on the client. The recommended state for this setting is: `Enabled`.

#### Rationale

If a user forgets to lock their computer when they walk away its possible that a passerby will hijack it.

#### Impact

The screen saver will automatically activate when the computer has been unattended for the amount of time specified by the Screen Saver timeout setting. The impact should be minimal since the screen saver is enabled by default.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_USERS\<SID>\Software\Policies\Microsoft\Windows\Control Panel\Desktop\ScreenSaveActive
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
User Configuration\Administrative Templates\Control Panel\Personalization\Enable screen saver
```

#### Default Value

Not Configured

#### References

1. CCE-37970-1

<a id="rec-19-1-3-2"></a>

### 19.1.3.2 Set 'Force specific screen saver: Screen saver executable name' to 'Enabled:scrnsave.scr' (Scored)

*PDF pages 309-310*

> **Derived for automation** (not CIS text): Force specific screen saver: Screen saver executable name = Enabled:scrnsave.scr; HKU\<SID>\Software\Policies\Microsoft\Windows\Control Panel\Desktop\SCRNSAVE.EXE

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to manage whether or not screen savers run. If the Screen Saver setting is disabled screen savers do not run and the screen saver section of the Screen Saver tab in Display in Control Panel is disabled. If this setting is enabled a screen saver will run if the following two conditions are met: first, that a valid screen saver is specified on the client via the Screen Saver Executable Name group policy setting or Control Panel on the client. Second, the screensaver timeout is set to a value greater than zero via the Screen Saver Timeout group policy setting or Control Panel on the client. The recommended state for this setting is: `Enabled:scrnsave.scr`.

#### Rationale

If a user forgets to lock their computer when they walk away its possible that a passerby will hijack it.

#### Impact

The screen saver will automatically activate when the computer has been unattended for the amount of time specified by the Screen Saver timeout setting.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_USERS\<SID>\Software\Policies\Microsoft\Windows\Control Panel\Desktop\SCRNSAVE.EXE
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
User Configuration\Administrative Templates\Control Panel\Personalization\Force specific screen saver
```

Then set the `Screen saver executable name` option to `scrnsave.scr`.

#### Default Value

Not Configured

#### References

1. CCE-37907-3

<a id="rec-19-1-3-3"></a>

### 19.1.3.3 Set 'Password protect the screen saver' to 'Enabled' (Scored)

*PDF pages 310-311*

> **Derived for automation** (not CIS text): Password protect the screen saver = Enabled; HKU\<SID>\Software\Policies\Microsoft\Windows\Control Panel\Desktop\ScreenSaverIsSecure

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

If the Password protect the screen saver setting is enabled, then all screen savers are password protected, if it is disabled then password protection cannot be set on any screen saver. The recommended state for this setting is: `Enabled`.

#### Rationale

If a user forgets to lock their computer when they walk away its possible that a passerby will hijack it.

#### Impact

Users will have to provide their logon credentials when they want to access their locked desktop session.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_USERS\<SID>\Software\Policies\Microsoft\Windows\Control Panel\Desktop\ScreenSaverIsSecure
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
User Configuration\Administrative Templates\Control Panel\Personalization\Password protect the screen saver
```

#### Default Value

Not Configured

#### References

1. CCE-37658-2

<a id="rec-19-1-3-4"></a>

### 19.1.3.4 Set 'Screen saver timeout' to 'Enabled:900 seconds or fewer ', but not 0 (Scored)

*PDF pages 311-312*

> **Derived for automation** (not CIS text): Screen saver timeout = Enabled:900 seconds or fewer; HKU\<SID>\Software\Policies\Microsoft\Windows\Control Panel\Desktop\ScreenSaveTimeOut

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

If the Screen Saver Timeout setting is enabled, then the screen saver will be launched when the specified amount of time has passed since the last user action. Valid values range from 1 to 89,400 seconds (24 hours). The setting has no effect if the wait time is set to zero or no screen saver has been specified. The recommended state for this setting is: `Enabled:900 or fewer`. A value of `0` does not conform to this benchmark.

#### Rationale

If a user forgets to lock their computer when they walk away its possible that a passerby will hijack it.

#### Impact

The screen saver will automatically activate when the computer has been unattended for the amount of time specified. The impact should be minimal since the screen saver is enabled by default.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_USERS\<SID>\Software\Policies\Microsoft\Windows\Control Panel\Desktop\ScreenSaveTimeOut
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
User Configuration\Administrative Templates\Control Panel\Personalization\Screen saver timeout
```

Then set the `Seconds` option to `Enabled:900 or fewer`. A value of `0` does not conform to this benchmark.

#### Default Value

Not Configured

#### References

1. CCE-37908-1

## 19.2 Desktop

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.3 Network

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.4 Shared Folders

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.5 Start Menu and Taskbar

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.6 System

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7 Windows Components

## 19.7.1 Add features to Windows 8.1

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.2 App runtime

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.3 Application Compatibility

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.4 Attachment Manager

This section contains recommendations related to the Attachment Manager.

<a id="rec-19-7-4-1"></a>

### 19.7.4.1 Set 'Do not preserve zone information in file attachments' to 'Disabled' (Scored)

*PDF pages 313-315*

> **Derived for automation** (not CIS text): Do not preserve zone information in file attachments = Disabled; HKU\<SID>\Software\Microsoft\Windows\CurrentVersion\Policies\Attachments\SaveZoneInformation

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to manage whether Windows marks file attachments from Internet Explorer or Microsoft Outlook' Express with information about their zone of origin (such as restricted, Internet, intranet, or local). This policy setting requires that files be downloaded to NTFS disk partitions to function correctly. If zone information is not preserved, Windows cannot make proper risk assessments based on the zone where the attachment came from.

If the `Do not preserve zone information in file attachments` setting is enabled, file attachments are not marked with their zone information. If this policy setting is disabled, Windows is forced to store file attachments with their zone information. The recommended state for this setting is: `Disabled`.

#### Rationale

A file that is downloaded from a computer in the Internet or Restricted Sites zone may be moved to a location that makes it appear safe, like an intranet file share, and executed by an unsuspecting user.

#### Impact

None, this is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_USERS\<SID>\Software\Microsoft\Windows\CurrentVersion\Policies\Attachments\SaveZoneInformation
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`.

```
User Configuration\Administrative Templates\Windows Components\Attachment Manager\Do not preserve zone information in file attachments
```

#### Default Value

Disabled

#### References

1. CCE-34810-2

<a id="rec-19-7-4-2"></a>

### 19.7.4.2 Set 'Notify antivirus programs when opening attachments' to 'Enabled' (Scored)

*PDF pages 315-316*

> **Derived for automation** (not CIS text): Notify antivirus programs when opening attachments = Enabled; HKU\<SID>\Software\Microsoft\Windows\CurrentVersion\Policies\Attachments\ScanWithAntiVirus

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

Antivirus programs are mandatory in many environments and provide a strong defense against attack. The Notify antivirus programs when opening attachments setting allows you to manage how registered antivirus programs are notified. When enabled, this policy setting configures Windows to call the registered antivirus program and have it scan file attachments when they are opened by users. If the antivirus scan fails, the attachments are blocked from being opened. If this policy setting is disabled, Windows does not call the registered antivirus program when file attachments are opened. The recommended state for this setting is: `Enabled`.

**Note:** An updated antivirus program must be installed for this policy setting to function properly.

#### Rationale

Antivirus programs that do not perform on-access checks may not be able to scan downloaded files.

#### Impact

When the Notify antivirus programs when opening attachments setting is Enabled, every downloaded file or e-mail attachment that the user opens will be scanned.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_USERS\<SID>\Software\Microsoft\Windows\CurrentVersion\Policies\Attachments\ScanWithAntiVirus
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
User Configuration\Administrative Templates\Windows Components\Attachment Manager\Notify antivirus programs when opening attachments
```

#### Default Value

Disabled

#### References

1. CCE-33799-8

## 19.7.5 AutoPlay Policies

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.6 Backup

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.7 Credential User Interface

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.8 Desktop Gadgets

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.9 Desktop Windows Manager

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.10 Digital Locker

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.11 Edge UI

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.12 EMET

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.13 File Explorer

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.14 File Revocation

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.15 IME

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.16 Import Video

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.17 Instant Search

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.18 Internet Explorer

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.19 Location and Sensors

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.20 Microsoft Management Console

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.21 NetMeeting

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.22 Network Projector

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.23 Network Sharing

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.24 Presentation Settings

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.25 Remote Desktop Services

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.26 RSS Feeds

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.27 Search

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.28 Sound Recorder

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.29 Store

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.30 Tablet PC

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.31 Task Scheduler

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.32 Windows Calendar

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.33 Windows Color System

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.34 Windows Error Reporting

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.35 Windows Installer

This section contains recommendations for the Windows Installer.

<a id="rec-19-7-35-1"></a>

### 19.7.35.1 Set 'Always install with elevated privileges' to 'Disabled' (Scored)

*PDF pages 319-321*

> **Derived for automation** (not CIS text): Always install with elevated privileges = Disabled; HKU\<SID>\Software\Policies\Microsoft\Windows\Installer\AlwaysInstallElevated

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

Directs Windows Installer to use system permissions when it installs any program on the system. This setting extends elevated privileges to all programs. These privileges are usually reserved for programs that have been assigned to the user (offered on the desktop), assigned to the computer (installed automatically), or made available in Add or Remove Programs in Control Panel. This setting lets users install programs that require access to directories that the user might not have permission to view or change, including directories on highly restricted computers.

If you disable this setting or do not configure it, the system applies the current user's permissions when it installs programs that a system administrator does not distribute or offer.

Note: This setting appears both in the Computer Configuration and User Configuration folders. To make this setting effective, you must enable the setting in both folders.

Caution: Skilled users can take advantage of the permissions this setting grants to change their privileges and gain permanent access to restricted files and folders. Note that the User Configuration version of this setting is not guaranteed to be secure.

The recommended state for this setting is: `Disabled`.

#### Rationale

Users with limited privileges can exploit this feature by creating a Windows Installer installation package that creates a new local account that belongs to the local built-in Administrators group, adds their current account to the local built-in Administrators group, installs malicious software, or performs other unauthorized activities.

#### Impact

Windows Installer will apply the current user's permissions when it installs programs, this will prevent standard users from installing applications that affect system-wide configuration items.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_USERS\<SID>\Software\Policies\Microsoft\Windows\Installer\AlwaysInstallElevated
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Disabled`.

```
User Configuration\Administrative Templates\Windows Components\Windows Installer\Always install with elevated privileges
```

#### Default Value

Not configured

#### References

1. CCE-36919-9
