# CIS Microsoft Windows Server 2012 R2 Benchmark v2.2.1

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

*PDF pages 682-683*

> **Derived for automation** (not CIS text): Enable screen saver = Enabled; HKU\[USER SID]\SOFTWARE\Policies\Microsoft\Windows\Control Panel\Desktop:ScreenSaveActive

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting enables/disables the use of desktop screen savers.

The recommended state for this setting is: `Enabled`.

#### Rationale

If a user forgets to lock their computer when they walk away it's possible that a passerby will hijack it.

#### Impact

A screen saver runs, provided that the following two conditions hold: First, a valid screen saver on the client is specified through the "Force specific screen saver" setting (19.1.3.2) or through Control Panel on the client computer. Second, the "Screen saver timeout" is set to a nonzero value through the setting (19.1.3.4) or the Control Panel.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_USERS\[USER SID]\SOFTWARE\Policies\Microsoft\Windows\Control Panel\Desktop:ScreenSaveActive
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
User Configuration\Policies\Administrative Templates\Control Panel\Personalization\Enable screen saver
```

#### Default Value

Enabling/disabling the screen saver is managed locally by the user.

#### References

1. CCE-37970-1

**Critical Controls:**

16.5 Ensure Workstation Screen Locks Are Configured Configure screen locks on systems to limit access to unattended workstations.

<a id="rec-19-1-3-2"></a>

### 19.1.3.2 (L1) Ensure 'Force specific screen saver: Screen saver executable name' is set to 'Enabled: scrnsave.scr' (Scored)

*PDF pages 684-685*

> **Derived for automation** (not CIS text): Force specific screen saver: Screen saver executable name = Enabled: scrnsave.scr; HKU\[USER SID]\SOFTWARE\Policies\Microsoft\Windows\Control Panel\Desktop:SCRNSAVE.EXE

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting specifies the screen saver for the user's desktop.

The recommended state for this setting is: `Enabled: scrnsave.scr`.

**Note:** If the specified screen saver is not installed on a computer to which this setting applies, the setting is ignored.

#### Rationale

If a user forgets to lock their computer when they walk away it's possible that a passerby will hijack it.

#### Impact

The system displays the specified screen saver on the user's desktop. The drop-down list of screen savers in the Screen Saver dialog in the Personalization or Display Control Panel will be disabled, preventing users from changing the screen saver.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_USERS\[USER SID]\SOFTWARE\Policies\Microsoft\Windows\Control Panel\Desktop:SCRNSAVE.EXE
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:` `scrnsave.scr`:

```
User Configuration\Policies\Administrative Templates\Control Panel\Personalization\Force specific screen saver
```

#### Default Value

Disabled. (Users can select any screen saver.)

#### References

1. CCE-37907-3

**Critical Controls:**

16.5 Ensure Workstation Screen Locks Are Configured Configure screen locks on systems to limit access to unattended workstations.

<a id="rec-19-1-3-3"></a>

### 19.1.3.3 (L1) Ensure 'Password protect the screen saver' is set to 'Enabled' (Scored)

*PDF pages 686-687*

> **Derived for automation** (not CIS text): Password protect the screen saver = Enabled; HKU\[USER SID]\SOFTWARE\Policies\Microsoft\Windows\Control Panel\Desktop:ScreenSaverIsSecure

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This setting determines whether screen savers used on the computer are password protected.

The recommended state for this setting is: `Enabled`.

#### Rationale

If a user forgets to lock their computer when they walk away it is possible that a passerby will hijack it.

#### Impact

All screen savers are password protected. The "Password protected" checkbox on the Screen Saver dialog in the Personalization or Display Control Panel will be disabled, preventing users from changing the password protection setting.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_USERS\[USER SID]\SOFTWARE\Policies\Microsoft\Windows\Control Panel\Desktop:ScreenSaverIsSecure
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
User Configuration\Policies\Administrative Templates\Control Panel\Personalization\Password protect the screen saver
```

#### Default Value

Whether or not to password protect each screen saver is managed locally by the user.

#### References

1. CCE-37658-2

**Critical Controls:**

16.5 Ensure Workstation Screen Locks Are Configured Configure screen locks on systems to limit access to unattended workstations.

<a id="rec-19-1-3-4"></a>

### 19.1.3.4 (L1) Ensure 'Screen saver timeout' is set to 'Enabled: 900 seconds or fewer, but not 0' (Scored)

*PDF pages 688-689*

> **Derived for automation** (not CIS text): Screen saver timeout = Enabled: 900 seconds or fewer, but not 0; HKU\[USER SID]\SOFTWARE\Policies\Microsoft\Windows\Control Panel\Desktop:ScreenSaveTimeOut

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This setting specifies how much user idle time must elapse before the screen saver is launched.

The recommended state for this setting is: `Enabled: 900 seconds or fewer, but not 0`.

**Note:** This setting has no effect under the following circumstances: - The wait time is set to zero - The "Enable Screen Saver" setting is disabled - A valid screen saver is not selected manually or via the "Screen saver executable name" setting

#### Rationale

If a user forgets to lock their computer when they walk away it is possible that a passerby will hijack it.

#### Impact

The screen saver will automatically activate when the computer has been unattended for the amount of time specified.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_USERS\[USER SID]\SOFTWARE\Policies\Microsoft\Windows\Control Panel\Desktop:ScreenSaveTimeOut
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:` `900 or fewer, but not 0`:

```
User Configuration\Policies\Administrative Templates\Control Panel\Personalization\Screen saver timeout
```

#### Default Value

The screen saver timeout is managed locally by the user.

#### References

1. CCE-37908-1

**Critical Controls:**

16.5 Ensure Workstation Screen Locks Are Configured Configure screen locks on systems to limit access to unattended workstations.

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

*PDF pages 690-691*

> **Derived for automation** (not CIS text): Turn off toast notifications on the lock screen = Enabled; HKU\[USER SID]\SOFTWARE\Policies\Microsoft\Windows\CurrentVersion\PushNotifications:NoToastApplicationNotificationOnLockScreen

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting turns off toast notifications on the lock screen.

The recommended state for this setting is `Enabled`.

#### Rationale

While this feature can be handy for users applications that provide toast notifications might display sensitive personal or business data while the device is unattended.

#### Impact

Applications will not be able to raise toast notifications on the lock screen.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_USERS\[USER SID]\SOFTWARE\Policies\Microsoft\Windows\CurrentVersion\PushNotifications:NoToastApplicationNotificationOnLockScreen
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
User Configuration\Policies\Administrative Templates\Start Menu and Taskbar\Notifications\Turn off toast notifications on the lock screen
```

#### Default Value

Disabled. (Toast notifications on the lock screen are enabled and can be turned off by the administrator or user.)

#### References

1. CCE-36332-5

**Critical Controls:**

16.5 Ensure Workstation Screen Locks Are Configured Configure screen locks on systems to limit access to unattended workstations.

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

*PDF pages 693-694*

> **Derived for automation** (not CIS text): Turn off Help Experience Improvement Program = Enabled; HKU\[USER SID]\SOFTWARE\Policies\Microsoft\Assistance\Client\1.0:NoImplicitFeedback

#### Profile Applicability

- Level 2 - Domain Controller

- Level 2 - Member Server

#### Description

This policy setting specifies whether users can participate in the Help Experience Improvement program. The Help Experience Improvement program collects information about how customers use Windows Help so that Microsoft can improve it.

The recommended state for this setting is: `Enabled`.

#### Rationale

Large enterprise environments may not want to have information collected from managed client computers.

#### Impact

Users cannot participate in the Help Experience Improvement program.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_USERS\[USER SID]\SOFTWARE\Policies\Microsoft\Assistance\Client\1.0:NoImplicitFeedback
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:`

```
User Configuration\Policies\Administrative Templates\System\Internet Communication Management\Internet Communication Settings\Turn off Help Experience Improvement Program
```

#### Default Value

Disabled. (Users can turn on the Help Experience Improvement program feature from the Help and Support settings page.)

#### References

1. CCE-37542-8

**Critical Controls:**

13 Data Protection Data Protection

## 19.7 Windows Components

This section contains recommendations for Windows Component settings.

## 19.7.1 Add features to Windows 8 / 8.1 / 10

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template `WindowsAnytimeUpgrade.admx/adml` that is included with the Microsoft Windows 8/2012, 8.1/2012R2 and Windows 10 Administrative Templates.

## 19.7.2 App runtime

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.3 Application Compatibility

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.4 Attachment Manager

This section contains recommendations related to Attachment Manager.

<a id="rec-19-7-4-1"></a>

### 19.7.4.1 (L1) Ensure 'Do not preserve zone information in file attachments' is set to 'Disabled' (Scored)

*PDF pages 696-697*

> **Derived for automation** (not CIS text): Do not preserve zone information in file attachments = Disabled; HKU\[USER SID]\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\Attachments:SaveZoneInformation

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows you to manage whether Windows marks file attachments with information about their zone of origin (such as restricted, Internet, intranet, local). This requires NTFS in order to function correctly, and will fail without notice on FAT32. By not preserving the zone information, Windows cannot make proper risk assessments.

The recommended state for this setting is: `Disabled`.

#### Rationale

A file that is downloaded from a computer in the Internet or Restricted Sites zone may be moved to a location that makes it appear safe, like an intranet file share, and executed by an unsuspecting user.

#### Impact

None - this is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_USERS\[USER SID]\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\Attachments:SaveZoneInformation
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
User Configuration\Policies\Administrative Templates\Windows Components\Attachment Manager\Do not preserve zone information in file attachments
```

#### Default Value

Disabled. (Windows marks file attachments with their zone information.)

#### References

1. CCE-37424-9

**Critical Controls:**

7 Email and Web Browser Protections Email and Web Browser Protections

<a id="rec-19-7-4-2"></a>

### 19.7.4.2 (L1) Ensure 'Notify antivirus programs when opening attachments' is set to 'Enabled' (Scored)

*PDF pages 698-699*

> **Derived for automation** (not CIS text): Notify antivirus programs when opening attachments = Enabled; HKU\[USER SID]\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\Attachments:ScanWithAntiVirus

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows you to manage the behavior for notifying registered antivirus programs. If multiple programs are registered, they will all be notified.

The recommended state for this setting is: `Enabled`.

**Note:** An updated antivirus program must be installed for this policy setting to function properly.

#### Rationale

Antivirus programs that do not perform on-access checks may not be able to scan downloaded files.

#### Impact

Windows tells the registered antivirus program(s) to scan the file when a user opens a file attachment. If the antivirus program files, the attachment is blocked from being opened.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_USERS\[USER SID]\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\Attachments:ScanWithAntiVirus
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
User Configuration\Policies\Administrative Templates\Windows Components\Attachment Manager\Notify antivirus programs when opening attachments
```

#### Default Value

Disabled. (Windows does not call the registered antivirus program(s) when file attachments are opened.)

#### References

1. CCE-36622-9

**Critical Controls:**

7.8 Scan All Inbound E-mail Attachments For Malicious Code Scan and block all e-mail attachments entering the organization's e-mail gateway if they contain malicious code or file types that are unnecessary for the organization's business. This scanning should be done before the e-mail is placed in the user's inbox. This includes e-mail content filtering and web content filtering.

## 19.7.5 AutoPlay Policies

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.6 Backup

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template `WindowsBackup.admx/adml` that is included with the Microsoft Windows Vista, 2008, 7/2008R2, 8/2012 and 8.1/2012R2 Administrative Templates, or the Group Policy template `UserDataBackup.admx/adml` included with the Microsoft Windows 10 Administrative Templates.

## 19.7.7 Cloud Content

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template `CloudContent.admx/adml` that is included with the Microsoft Windows 10 Release 1607 & Server 2016 Administrative Templates.

## 19.7.8 Credential User Interface

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.9 Data Collection and Preview Builds

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template `DataCollection.admx/adml` that is included with the Microsoft Windows 10 Release 1607 & Server 2016 Administrative Templates.

## 19.7.10 Desktop Gadgets

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.11 Desktop Windows Manager

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.12 Digital Locker

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.13 Edge UI

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.14 File Explorer

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.15 File Revocation

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.16 IME

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.17 Import Video

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template `CaptureWizard.admx/adml` that is included with the Microsoft Windows Vista & 2008 Administrative Templates.

## 19.7.18 Instant Search

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.19 Internet Explorer

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.20 Location and Sensors

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.21 Microsoft Edge

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template `microsoftedge.admx/adml` that is included with the Microsoft Windows 10 Administrative Templates.

## 19.7.22 Microsoft Management Console

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.23 Microsoft User Experience Virtualization

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template `UserExperienceVirtualization.admx/adml` that is included with the Microsoft Windows 10 Release 1607 & Server 2016 Administrative Templates.

## 19.7.24 NetMeeting

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.25 Network Projector

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.26 Network Sharing

This section contains recommendations related to Network Sharing.

<a id="rec-19-7-26-1"></a>

### 19.7.26.1 (L1) Ensure 'Prevent users from sharing files within their profile.' is set to 'Enabled' (Scored)

*PDF pages 703-704*

> **Derived for automation** (not CIS text): Prevent users from sharing files within their profile. = Enabled; HKU\[USER SID]\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\Explorer:NoInplaceSharing

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting specifies whether users can share files within their profile. By default users are allowed to share files within their profile to other users on their network after an administrator opts in the computer. An administrator can opt in the computer by using the sharing wizard to share a file within their profile.

The recommended state for this setting is: `Enabled`.

#### Rationale

If not properly controlled a user could accidentally share sensitive data with unauthorized users. In a corporate environment, the company should provide a managed location for file sharing, such as a file server or SharePoint.

#### Impact

Users cannot share files within their profile using the sharing wizard. Also, the sharing wizard cannot create a share at `%root%\Users` and can only be used to create SMB shares on folders.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_USERS\[USER SID]\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\Explorer:NoInplaceSharing
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:`

```
User Configuration\Policies\Administrative Templates\Windows Components\Network Sharing\Prevent users from sharing files within their profile.
```

#### Default Value

Disabled. (Users can share files out of their user profile after an administrator has opted in the computer.

#### References

1. CCE-38070-9

**Critical Controls:**

14.4 Protect Information With Access Control Lists All information stored on systems shall be protected with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principal that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities.

## 19.7.27 Presentation Settings

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.28 Remote Desktop Services

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.29 RSS Feeds

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.30 Search

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template `Search.admx/adml` that is included with the Microsoft Windows Vista, 2008, 7/2008R2, 8/2012, 8.1/2012R2 and Windows 10 Administrative Templates.

## 19.7.31 Sound Recorder

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.32 Store

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template `WinStoreUI.admx/adml` that is included with the Microsoft Windows 8/2012 & 8.1/2012R2 Administrative Templates.

## 19.7.33 Tablet PC

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.34 Task Scheduler

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.35 Windows Calendar

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.36 Windows Color System

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.37 Windows Error Reporting

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.38 Windows Hello for Business (formerly Microsoft Passport for Work)

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template `passport.admx/adml` that is included with the Microsoft Windows 10 Release 1607 & Server 2016 Administrative Templates.

## 19.7.39 Windows Installer

This section contains recommendations related to Windows Installer.

<a id="rec-19-7-39-1"></a>

### 19.7.39.1 (L1) Ensure 'Always install with elevated privileges' is set to 'Disabled' (Scored)

*PDF pages 707-708*

> **Derived for automation** (not CIS text): Always install with elevated privileges = Disabled; HKU\[USER SID]\SOFTWARE\Policies\Microsoft\Windows\Installer:AlwaysInstallElevated

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This setting controls whether or not Windows Installer should use system permissions when it installs any program on the system.

**Note:** This setting appears both in the Computer Configuration and User Configuration folders. To make this setting effective, you must enable the setting in both folders.

**Caution:** If enabled, skilled users can take advantage of the permissions this setting grants to change their privileges and gain permanent access to restricted files and folders. Note that the User Configuration version of this setting is not guaranteed to be secure.

The recommended state for this setting is: `Disabled`.

#### Rationale

Users with limited privileges can exploit this feature by creating a Windows Installer installation package that creates a new local account that belongs to the local built-in Administrators group, adds their current account to the local built-in Administrators group, installs malicious software, or performs other unauthorized activities.

#### Impact

None - this is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_USERS\[USER SID]\SOFTWARE\Policies\Microsoft\Windows\Installer:AlwaysInstallElevated
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
User Configuration\Policies\Administrative Templates\Windows Components\Windows Installer\Always install with elevated privileges
```

#### Default Value

Disabled. (Windows Installer will apply the current user's permissions when it installs programs that a system administrator does not distribute or offer. This will prevent standard users from installing applications that affect system-wide configuration items.)

#### References

1. CCE-37490-0

**Critical Controls:**

5.1 Minimize And Sparingly Use Administrative Privileges Minimize administrative privileges and only use administrative accounts when they are required. Implement focused auditing on the use of administrative privileged functions and monitor for anomalous behavior.

## 19.7.40 Windows Logon Options

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.41 Windows Mail

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.42 Windows Media Center

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.43 Windows Media Player

This section contains recommendations related to Windows Media Player.

## 19.7.43.1 Networking

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 19.7.43.2 Playback

This section contains recommendations related to Windows Media Player Playback.

<a id="rec-19-7-43-2-1"></a>

### 19.7.43.2.1 (L2) Ensure 'Prevent Codec Download' is set to 'Enabled' (Scored)

*PDF pages 709-710*

> **Derived for automation** (not CIS text): Prevent Codec Download = Enabled; HKU\[USER SID]\SOFTWARE\Policies\Microsoft\WindowsMediaPlayer:PreventCodecDownload

#### Profile Applicability

- Level 2 - Domain Controller

- Level 2 - Member Server

#### Description

This setting controls whether Windows Media Player is allowed to download additional codecs for decoding media files it does not already understand.

The recommended state for this setting is: `Enabled`.

#### Rationale

This has some potential for risk if a malicious data file is opened in Media Player that requires an additional codec to be installed. If a special codec is required for a necessary job function, then that codec should be tested and supplied by the IT department in the organization.

#### Impact

The Player is prevented from automatically downloading codecs to your computer. In addition, the Download codecs automatically check box on the Player tab in the Player is not available.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_USERS\[USER SID]\SOFTWARE\Policies\Microsoft\WindowsMediaPlayer:PreventCodecDownload
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:`

```
User Configuration\Policies\Administrative Templates\Windows Components\Windows Media Player\Playback\Prevent Codec Download
```

#### Default Value

Users can change the setting for the Download codecs automatically check box.

#### References

1. CCE-37445-4

**Critical Controls:**

2 Inventory of Authorized and Unauthorized Software Inventory of Authorized and Unauthorized Software
