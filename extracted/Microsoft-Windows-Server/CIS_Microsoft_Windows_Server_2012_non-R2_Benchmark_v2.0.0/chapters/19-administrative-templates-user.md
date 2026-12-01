# CIS Microsoft Windows Server 2012 (non-R2) Benchmark v2.0.0

[Back to index](../README.md)

## 19 Administrative Templates (User)

This section contains recommendations for user-based administrative templates.

## 19.1 Control Panel

This section contains recommendations for Control Panel settings.

## 19.1.1 Add or Remove Programs

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.1.2 Display

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.1.3 Personalization

This section contains recommendations for personalization settings.

<a id="rec-19-1-3-1"></a>

### 19.1.3.1 (L1) Ensure 'Enable screen saver' is set to 'Enabled' (Scored)

*PDF pages 645-646*

> **Derived for automation** (not CIS text): Enable screen saver = Enabled; HKU\<SID>\Software\Policies\Microsoft\Windows\Control Panel\Desktop\ScreenSaveActive

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting allows you to manage whether or not screen savers run. If the Screen Saver setting is disabled screen savers do not run and the screen saver section of the Screen Saver tab in Display in Control Panel is disabled. If this setting is enabled a screen saver will run if the following two conditions are met: first, that a valid screen saver is specified on the client via the Screen Saver Executable Name group policy setting or Control Panel on the client. Second, the screensaver timeout is set to a value greater than zero via the Screen Saver Timeout group policy setting or Control Panel on the client.

The recommended state for this setting is: `Enabled`.

#### Rationale

If a user forgets to lock their computer when they walk away it's possible that a passerby will hijack it.

#### Impact

The screen saver will automatically activate when the computer has been unattended for the amount of time specified by the Screen Saver timeout setting. The impact should be minimal since the screen saver is enabled by default.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_USERS\<SID>\Software\Policies\Microsoft\Windows\Control Panel\Desktop\ScreenSaveActive
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
User Configuration\Policies\Administrative Templates\Control Panel\Personalization\Enable screen saver
```

#### Default Value

Not Configured

#### References

1. CCE-37970-1

<a id="rec-19-1-3-2"></a>

### 19.1.3.2 (L1) Ensure 'Force specific screen saver: Screen saver executable name' is set to 'Enabled: scrnsave.scr' (Scored)

*PDF pages 647-648*

> **Derived for automation** (not CIS text): Force specific screen saver: Screen saver executable name = Enabled: scrnsave.scr; HKU\<SID>\Software\Policies\Microsoft\Windows\Control Panel\Desktop\SCRNSAVE.EXE

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting allows you to manage whether or not screen savers run. If the Screen Saver setting is disabled screen savers do not run and the screen saver section of the Screen Saver tab in Display in Control Panel is disabled. If this setting is enabled a screen saver will run if the following two conditions are met: first, that a valid screen saver is specified on the client via the Screen Saver Executable Name group policy setting or Control Panel on the client. Second, the screensaver timeout is set to a value greater than zero via the Screen Saver Timeout group policy setting or Control Panel on the client.

The recommended state for this setting is: `Enabled: scrnsave.scr`.

#### Rationale

If a user forgets to lock their computer when they walk away it's possible that a passerby will hijack it.

#### Impact

The screen saver will automatically activate when the computer has been unattended for the amount of time specified by the Screen Saver timeout setting.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_USERS\<SID>\Software\Policies\Microsoft\Windows\Control Panel\Desktop\SCRNSAVE.EXE
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:` `scrnsave.scr`:

```
User Configuration\Policies\Administrative Templates\Control Panel\Personalization\Force specific screen saver
```

#### Default Value

Not Configured

#### References

1. CCE-37907-3

<a id="rec-19-1-3-3"></a>

### 19.1.3.3 (L1) Ensure 'Password protect the screen saver' is set to 'Enabled' (Scored)

*PDF pages 649-650*

> **Derived for automation** (not CIS text): Password protect the screen saver = Enabled; HKU\<SID>\Software\Policies\Microsoft\Windows\Control Panel\Desktop\ScreenSaverIsSecure

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

If the Password protect the screen saver setting is enabled, then all screen savers are password protected, if it is disabled then password protection cannot be set on any screen saver.

The recommended state for this setting is: `Enabled`.

#### Rationale

If a user forgets to lock their computer when they walk away it is possible that a passerby will hijack it.

#### Impact

Users will have to provide their logon credentials when they want to access their locked desktop session.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_USERS\<SID>\Software\Policies\Microsoft\Windows\Control Panel\Desktop\ScreenSaverIsSecure
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
User Configuration\Policies\Administrative Templates\Control Panel\Personalization\Password protect the screen saver
```

#### Default Value

Not Configured

#### References

1. CCE-37658-2

<a id="rec-19-1-3-4"></a>

### 19.1.3.4 (L1) Ensure 'Screen saver timeout' is set to 'Enabled: 900 seconds or fewer, but not 0' (Scored)

*PDF pages 651-652*

> **Derived for automation** (not CIS text): Screen saver timeout = Enabled: 900 seconds or fewer, but not 0; HKU\<SID>\Software\Policies\Microsoft\Windows\Control Panel\Desktop\ScreenSaveTimeOut

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

If the Screen Saver Timeout setting is enabled, then the screen saver will be launched when the specified amount of time has passed since the last user action. Valid values range from 1 to 89,400 seconds (24 hours). The setting has no effect if the wait time is set to zero or no screen saver has been specified.

The recommended state for this setting is: `Enabled: 900 seconds or fewer, but not 0`.

#### Rationale

If a user forgets to lock their computer when they walk away it is possible that a passerby will hijack it.

#### Impact

The screen saver will automatically activate when the computer has been unattended for the amount of time specified. The impact should be minimal since the screen saver is enabled by default.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_USERS\<SID>\Software\Policies\Microsoft\Windows\Control Panel\Desktop\ScreenSaveTimeOut
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`: `900 or fewer, but not 0`:

```
User Configuration\Policies\Administrative Templates\Control Panel\Personalization\Screen saver timeout
```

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

This section contains recommendations for Start Menu and Taskbar settings.

## 19.5.1 Notifications

This section contains recommendations for Notification settings.

<a id="rec-19-5-1-1"></a>

### 19.5.1.1 (L1) Ensure 'Turn off toast notifications on the lock screen' is set to 'Enabled' (Scored)

*PDF pages 653-654*

> **Derived for automation** (not CIS text): Turn off toast notifications on the lock screen = Enabled; HKU\<SID>\SOFTWARE\Policies\Microsoft\Windows\CurrentVersion\PushNotifications\NoToastApplicationNotificationOnLockScreen

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting turns off toast notifications on the lock screen. If you enable this policy setting, applications will not be able to raise toast notifications on the lock screen. If you disable or do not configure this policy setting, toast notifications on the lock screen are enabled and can be turned off by the administrator or user. No reboots or service restarts are required for this policy setting to take effect.

The recommended state for this setting is `Enabled`.

#### Rationale

While this feature can be handy for users applications that provide toast notifications might display sensitive personal or business data while the device is unattended.

#### Impact

By turning off this feature, applications will not be able to raise toast notifications on the lock screen, and user will not be able to access the information.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_USERS\<SID>\SOFTWARE\Policies\Microsoft\Windows\CurrentVersion\PushNotifications\NoToastApplicationNotificationOnLockScreen
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
User Configuration\Policies\Administrative Templates\Start Menu and Taskbar\Notifications\Turn off toast notifications on the lock screen
```

#### References

1. CCE-36332-5

## 19.6 System

This section contains recommendations for System settings.

## 19.6.1 Ctrl+Alt+Del Options

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.6.2 Driver Installation

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.6.3 Folder Redirection

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.6.4 Group Policy

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.6.5 Internet Communication Management

This section contains recommendations related to Internet Communication Management.

## 19.6.5.1 Internet Communication settings

This section contains recommendations related to Internet Communication settings.

<a id="rec-19-6-5-1-1"></a>

### 19.6.5.1.1 (L2) Ensure 'Turn off Help Experience Improvement Program' is set to 'Enabled' (Scored)

*PDF pages 656-657*

> **Derived for automation** (not CIS text): Turn off Help Experience Improvement Program = Enabled; HKU\[USER SID]\Software\Policies\Microsoft\Assistance\Client\1.0:NoImplicitFeedback

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This policy setting specifies whether users can participate in the Help Experience Improvement program. The Help Experience Improvement program collects information about how customers use Windows Help so that Microsoft can improve it.

The recommended state for this setting is: `Enabled`.

#### Rationale

Large enterprise environments may not want to have information collected from managed client computers.

#### Impact

If you enable this policy setting, users cannot participate in the Help Experience Improvement program.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_USERS\[USER SID]\Software\Policies\Microsoft\Assistance\Client\1.0:NoImplicitFeedback
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:`

```
User Configuration\Policies\Administrative Templates\System\Internet Communication Management\Internet Communication Settings\Turn off Help Experience Improvement Program
```

#### Default Value

Not Configured

#### References

1. CCE-37542-8

## 19.7 Windows Components

This section contains recommendations for Windows Component settings.

## 19.7.1 Add features to Windows 8 / 8.1 / 10

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`WindowsAnytimeUpgrade.admx/adml`" that is included with the Microsoft Windows 8/2012, 8.1/2012R2 and Windows 10 Administrative Templates.

## 19.7.2 App runtime

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.3 Application Compatibility

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.4 Attachment Manager

This section contains recommendations related to Attachment Manager.

<a id="rec-19-7-4-1"></a>

### 19.7.4.1 (L1) Ensure 'Do not preserve zone information in file attachments' is set to 'Disabled' (Scored)

*PDF pages 659-660*

> **Derived for automation** (not CIS text): Do not preserve zone information in file attachments = Disabled; HKU\<SID>\Software\Microsoft\Windows\CurrentVersion\Policies\Attachments\SaveZoneInformation

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting allows you to manage whether Windows marks file attachments from Internet Explorer or Microsoft Outlook' Express with information about their zone of origin (such as restricted, Internet, intranet, or local). This policy setting requires that files be downloaded to NTFS disk partitions to function correctly. If zone information is not preserved, Windows cannot make proper risk assessments based on the zone where the attachment came from.

If the `Do not preserve zone information in file attachments` setting is enabled, file attachments are not marked with their zone information. If this policy setting is disabled, Windows is forced to store file attachments with their zone information.

The recommended state for this setting is: `Disabled`.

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

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
User Configuration\Policies\Administrative Templates\Windows Components\Attachment Manager\Do not preserve zone information in file attachments
```

#### Default Value

Disabled

#### References

1. CCE-37424-9

<a id="rec-19-7-4-2"></a>

### 19.7.4.2 (L1) Ensure 'Notify antivirus programs when opening attachments' is set to 'Enabled' (Scored)

*PDF pages 661-662*

> **Derived for automation** (not CIS text): Notify antivirus programs when opening attachments = Enabled; HKU\<SID>\Software\Microsoft\Windows\CurrentVersion\Policies\Attachments\ScanWithAntiVirus

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Antivirus programs are mandatory in many environments and provide a strong defense against attack.

The Notify antivirus programs when opening attachments setting allows you to manage how registered antivirus programs are notified. When enabled, this policy setting configures Windows to call the registered antivirus program and have it scan file attachments when they are opened by users. If the antivirus scan fails, the attachments are blocked from being opened. If this policy setting is disabled, Windows does not call the registered antivirus program when file attachments are opened.

The recommended state for this setting is: `Enabled`.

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

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
User Configuration\Policies\Administrative Templates\Windows Components\Attachment Manager\Notify antivirus programs when opening attachments
```

#### Default Value

Disabled

#### References

1. CCE-36622-9

## 19.7.5 AutoPlay Policies

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.6 Backup

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`WindowsBackup.admx/adml`" that is included with the Microsoft Windows Vista, 2008, 7/2008R2, 8/2012 and 8.1/2012R2 Administrative Templates, or the Group Policy template "`UserDataBackup.admx/adml`" included with the Microsoft Windows 10 Administrative Templates.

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

The Group Policy settings contained within this section are provided by the Group Policy template "`EMET.admx/adml`" that is included with Microsoft Enhanced Mitigation Experience Toolkit (EMET).

## 19.7.13 File Explorer

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.14 File Revocation

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.15 IME

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.16 Import Video

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`CaptureWizard.admx/adml`" that is included with the Microsoft Windows Vista & 2008 Administrative Templates.

## 19.7.17 Instant Search

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.18 Internet Explorer

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.19 Location and Sensors

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.20 Microsoft Edge

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`microsoftedge.admx/adml`" that is included with the Microsoft Windows 10 Administrative Templates.

## 19.7.21 Microsoft Management Console

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.22 Microsoft Passport for Work

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`passport.admx/adml`" that is included with the Microsoft Windows 10 Administrative Templates.

## 19.7.23 NetMeeting

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.24 Network Projector

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.25 Network Sharing

This section contains recommendations related to Network Sharing.

<a id="rec-19-7-25-1"></a>

### 19.7.25.1 (L1) Ensure 'Prevent users from sharing files within their profile.' is set to 'Enabled' (Scored)

*PDF pages 666-667*

> **Derived for automation** (not CIS text): Prevent users from sharing files within their profile. = Enabled; HKU\[USER SID]\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer:NoInplaceSharing

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting specifies whether users can share files within their profile. By default users are allowed to share files within their profile to other users on their network after an administrator opts in the computer. An administrator can opt in the computer by using the sharing wizard to share a file within their profile.

The recommended state for this setting is: `Enabled`.

#### Rationale

If not properly controlled a user could accidentally share sensitive data with unauthorized users. In a corporate environment, the company should provide a managed location for file sharing, such as a file server or SharePoint.

#### Impact

If you enable this policy setting, users cannot share files within their profile using the sharing wizard. Also, the sharing wizard cannot create a share at %root%\users and can only be used to create SMB shares on folders.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_USERS\[USER SID]\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer:NoInplaceSharing
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:`

```
User Configuration\Policies\Administrative Templates\Windows Components\Network Sharing\Prevent users from sharing files within their profile.
```

#### Default Value

Not Configured. By default users are allowed to share files within their profile to other users on their network after an administrator opts in the computer.

#### References

1. CCE-38070-9

## 19.7.26 Presentation Settings

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.27 Remote Desktop Services

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.28 RSS Feeds

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.29 Search

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`Search.admx/adml`" that is included with the Microsoft Windows Vista, 2008, 7/2008R2, 8/2012, 8.1/2012R2 and Windows 10 Administrative Templates.

## 19.7.30 Sound Recorder

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.31 Store

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`WinStoreUI.admx/adml`" that is included with the Microsoft Windows 8/2012 & 8.1/2012R2 Administrative Templates.

## 19.7.32 Tablet PC

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.33 Task Scheduler

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.34 Windows Calendar

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.35 Windows Color System

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.36 Windows Error Reporting

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.37 Windows Installer

This section contains recommendations related to Windows Installer.

<a id="rec-19-7-37-1"></a>

### 19.7.37.1 (L1) Ensure 'Always install with elevated privileges' is set to 'Disabled' (Scored)

*PDF pages 669-670*

> **Derived for automation** (not CIS text): Always install with elevated privileges = Disabled; HKU\<SID>\Software\Policies\Microsoft\Windows\Installer\AlwaysInstallElevated

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Directs Windows Installer to use system permissions when it installs any program on the system.

This setting extends elevated privileges to all programs. These privileges are usually reserved for programs that have been assigned to the user (offered on the desktop), assigned to the computer (installed automatically), or made available in Add or Remove Programs in Control Panel. This setting lets users install programs that require access to directories that the user might not have permission to view or change, including directories on highly restricted computers.

If you disable this setting or do not configure it, the system applies the current user's permissions when it installs programs that a system administrator does not distribute or offer.

**Note:** This setting appears both in the Computer Configuration and User Configuration folders. To make this setting effective, you must enable the setting in both folders.

**Caution:** Skilled users can take advantage of the permissions this setting grants to change their privileges and gain permanent access to restricted files and folders. Note that the User Configuration version of this setting is not guaranteed to be secure.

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

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
User Configuration\Policies\Administrative Templates\Windows Components\Windows Installer\Always install with elevated privileges
```

#### Default Value

Not configured

#### References

1. CCE-37490-0

## 19.7.38 Windows Logon Options

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.39 Windows Mail

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.40 Windows Media Center

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.41 Windows Media Player

This section contains recommendations related to Windows Media Player.

## 19.7.41.1 Networking

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.41.2 Playback

This section contains recommendations related to Windows Media Player Playback.

<a id="rec-19-7-41-2-1"></a>

### 19.7.41.2.1 (L2) Ensure 'Prevent Codec Download' is set to 'Enabled' (Scored)

*PDF pages 672-673*

> **Derived for automation** (not CIS text): Prevent Codec Download = Enabled; HKU\[USER SID]\Software\Policies\Microsoft\WindowsMediaPlayer:PreventCodecDownload

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This setting controls whether Windows Media Player is allowed to download additional codecs for decoding media files it does not already understand.

The recommended state for this setting is: `Enabled`.

#### Rationale

This has some potential for risk if a malicious data file is opened in Media Player that requires an additional codec to be installed. If a special codec is required for a necessary job function, then that codec should be tested and supplied by the IT department in the organization.

#### Impact

If you enable this policy setting, the Player is prevented from automatically downloading codecs to your computer. In addition, the Download codecs automatically check box on the Player tab in the Player is not available.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_USERS\[USER SID]\Software\Policies\Microsoft\WindowsMediaPlayer:PreventCodecDownload
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:`

```
User Configuration\Policies\Administrative Templates\Windows Components\Windows Media Player\Playback\Prevent Codec Download
```

#### Default Value

Not Configured

#### References

1. CCE-37445-4
