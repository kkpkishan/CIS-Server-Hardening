# CIS Microsoft Windows Server 2012 R2 v1.0.0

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

*PDF pages 303-304*

> **Derived for automation** (not CIS text): Enable screen saver = Enabled; HKU\<SID>\Software\Policies\Microsoft\Windows\Control Panel\Desktop\ScreenSaveActive

#### Profile Applicability

  Level 1 - Member Server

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

*PDF pages 304-305*

> **Derived for automation** (not CIS text): Force specific screen saver: Screen saver executable name = Enabled:scrnsave.scr; HKU\<SID>\Software\Policies\Microsoft\Windows\Control Panel\Desktop\SCRNSAVE.EXE

#### Profile Applicability

  Level 1 - Member Server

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

*PDF pages 305-306*

> **Derived for automation** (not CIS text): Password protect the screen saver = Enabled; HKU\<SID>\Software\Policies\Microsoft\Windows\Control Panel\Desktop\ScreenSaverIsSecure

#### Profile Applicability

  Level 1 - Member Server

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

### 19.1.3.4 Set 'Screen saver timeout:Seconds' to 'Enabled:900 or fewer seconds' (Scored)

*PDF pages 306-307*

> **Derived for automation** (not CIS text): Screen saver timeout:Seconds = Enabled:900 or fewer seconds; HKU\<SID>\Software\Policies\Microsoft\Windows\Control Panel\Desktop\ScreenSaveTimeOut

#### Profile Applicability

  Level 1 - Member Server

#### Description

If the Screen Saver Timeout setting is enabled, then the screen saver will be launched when the specified amount of time has passed since the last user action. Valid values range from 1 to 89,400 seconds (24 hours). The setting has no effect if the wait time is set to zero or no screen saver has been specified. The recommended state for this setting is: `Enabled:900 or` `fewer seconds`.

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

Then set the `Seconds` option to `Enabled:900 or fewer seconds`.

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

## 19.5.1 Notifications

<a id="rec-19-5-1-1"></a>

### 19.5.1.1 Set 'Turn off toast notifications on the lock screen' to 'Enabled' (Scored)

*PDF pages 308-309*

> **Derived for automation** (not CIS text): Turn off toast notifications on the lock screen = Enabled; HKU\<SID>\SOFTWARE\Policies\Microsoft\Windows\CurrentVersion\PushNotifications\NoToastApplicationNotificationOnLockScreen

#### Profile Applicability

  Level 1 - Member Server

#### Description

This policy setting turns off toast notifications on the lock screen. If you enable this policy setting, applications will not be able to raise toast notifications on the lock screen. If you disable or do not configure this policy setting, toast notifications on the lock screen are enabled and can be turned off by the administrator or user. No reboots or service restarts are required for this policy setting to take effect. The recommended state for this setting is `Enabled`.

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

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
User Configuration\Administrative Templates\Start Menu and Taskbar\Notifications\Turn off toast notifications on the lock screen
```

#### References

1. CCE-36332-5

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

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.
