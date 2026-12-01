# CIS Microsoft Windows Server 2012 R2 v1.1.0

[Back to index](../README.md)

## 18 Administrative Templates (Computer)

This section contains recommendations for administrative templates.

## 18.1 Control Panel

This section contains recommendation for the control panel.

## 18.1.1 Personalization

This section contains recommendations for personalization settings.

<a id="rec-18-1-1-1"></a>

### 18.1.1.1 Set 'Prevent enabling lock screen camera' to 'Enabled' (Scored)

*PDF pages 234-235*

> **Derived for automation** (not CIS text): Prevent enabling lock screen camera = Enabled; HKLM\Software\Policies\Microsoft\Windows\Personalization\NoLockScreenCamera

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
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\Personalization\NoLockScreenCamera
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

*PDF pages 235-236*

> **Derived for automation** (not CIS text): Prevent enabling lock screen slide show = Enabled; HKLM\Software\Policies\Microsoft\Windows\Personalization\NoLockScreenSlideshow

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
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\Personalization\NoLockScreenSlideshow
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

*PDF pages 236-237*

> **Derived for automation** (not CIS text): Apply UAC restrictions to local accounts on network logons = Enabled

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This setting controls whether local accounts can be used for remote administration via network logon (e.g., NET USE, connecting to C$, etc.). Local accounts are at high risk for credential theft when the same account and password is configured on multiple systems.  Enabling this policy significantly reduces that risk.

Enabled (recommended): Applies UAC token-filtering to local accounts on network logons. Membership in powerful group such as Administrators is disabled and powerful privileges are removed from the resulting access token. This configures the `LocalAccountTokenFilterPolicy` registry value to `0`. This is the default behavior for Windows.

Disabled: Allows local accounts to have full administrative rights when authenticating via network logon, by configuring the `LocalAccountTokenFilterPolicy` registry value to `1`.

For more information about local accounts and credential theft, see "Mitigating Pass-the-Hash (PtH) Attacks and Other Credential Theft Techniques"

For more information about `LocalAccountTokenFilterPolicy`, see http://support.microsoft.com/kb/951016.

#### Rationale

Local accounts are at high risk for credential theft when the same account and password is configured on multiple systems.

#### Impact

If you enable this setting, Windows applies UAC token-filtering to local accounts on network logons. Membership in powerful group such as Administrators is disabled and powerful privileges are removed from the resulting access token. This configures the `LocalAccountTokenFilterPolicy` registry value to `0`. This is the default behavior for Windows.

If you disable this setting, Windows allows local accounts to have full administrative rights when authenticating via network logon, by configuring the LocalAccountTokenFilterPolicy registry value to 1.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to

0.

```
Computer Configuration\Administrative Templates\SCM: Pass the Hash Mitigations\Apply UAC restrictions to local accounts on network logons
```

#### Default Value

0

#### References

1. CCE-37069-2

<a id="rec-18-4-2"></a>

### 18.4.2 Set 'WDigest Authentication' to 'Disabled' (Scored)

*PDF pages 238-238*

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

## 18.5 Start Menu and Taskbar

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.6 System

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.6.1 Access-Denied Assistance

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.6.2 Audit Process Creation

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.6.3 Credentials Delegation

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.6.4 Device Installation

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.6.5 Device Redirection

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.6.6 Disk NV Cache

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.6.7 Disk Quotas

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.6.8 Distributed COM

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.6.9 Driver Installation

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.6.10 Early Launch Antimalware

This section contains recommendations for configuring boot-start driver initialization settings.

<a id="rec-18-6-10-1"></a>

### 18.6.10.1 Set 'Boot-Start Driver Initialization Policy' to 'Enabled:Good, unknown and bad but critical' (Scored)

*PDF pages 240-241*

> **Derived for automation** (not CIS text): Boot-Start Driver Initialization Policy = Enabled:Good, unknown and bad but critical; HKLM\System\CurrentControlSet\Policies\EarlyLaunch\DriverLoadPolicy

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to specify which boot-start drivers are initialized based on a classification determined by an Early Launch Antimalware boot-start driver. The Early Launch Antimalware boot-start driver can return the following classifications for each boot-start driver:

 `Good`: The driver has been signed and has not been tampered with.  `Bad`: The driver has been identified as malware. It is recommended that you do not allow known bad drivers to be initialized.  `Bad, but required for boot`: The driver has been identified as malware, but the computer cannot successfully boot without loading this driver.  `Unknown`: This driver has not been attested to by your malware detection application and has not been classified by the Early Launch Antimalware boot-start driver.

If you enable this policy setting you will be able to choose which boot-start drivers to initialize the next time the computer is started. If you disable or do not configure this policy setting, the boot start drivers determined to be Good, Unknown or Bad but Boot Critical are initialized and the initialization of drivers determined to be Bad is skipped. If your malware detection application does not include an Early Launch Antimalware boot-start driver or if your Early Launch Antimalware boot-start driver has been disabled, this setting has no effect and all boot-start drivers are initialized. The recommended state for this setting is: `Enabled:Good, unknown and bad but critical`.

#### Rationale

This policy setting helps reduce the impact of malware that has already infected your system.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Policies\EarlyLaunch\DriverLoadPolicy
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
Computer Configuration\Administrative Templates\System\Early Launch Antimalware\Boot-Start Driver Initialization Policy
```

Then set the `Choose the boot-start drivers that can be initialized:` option to `Good,` `unknown and bad but critical`.

#### Default Value

Not configured

#### References

1. CCE-33231-2

## 18.6.11 Enhanced Storage Access

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.6.12 File Classification Infrastructure

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.6.13 File Share Shadow Copy Agent

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.6.14 File Share Shadow Copy Provider

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.6.15 Filesystem

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.6.16 Folder Redirection

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.6.17 Group Policy

## 18.6.17.1 Logging and tracing

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

<a id="rec-18-6-17-2"></a>

### 18.6.17.2 Set 'Configure registry policy processing: Do not apply during periodic background processing' to 'False' (Scored)

*PDF pages 242-243*

> **Derived for automation** (not CIS text): Configure registry policy processing: Do not apply during periodic background processing = False; HKLM\Software\Policies\Microsoft\Windows\Group Policy\{35378EAC-683F-11D2-A89A-00C04FBBCFA2}\NoBackgroundPolicy

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

The "Do not apply during periodic background processing" option prevents the system from updating affected policies in the background while the computer is in use. When background updates are disabled, policy changes will not take effect until the next user logon or system restart. The recommended state for this setting is: `Enabled:FALSE`.

#### Rationale

Setting this option to false (unchecked) will ensure that domain policy changes take effect more quickly, as compared to waiting until the next user logon or system restart.

#### Impact

Group Policies will be reapplied every time they are refreshed, which could have a slight impact on performance.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\Group Policy\{35378EAC-683F-11D2-A89A-00C04FBBCFA2}\NoBackgroundPolicy
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
Computer Configuration\Administrative Templates\System\Group Policy\Configure registry policy processing
```

Then set the `Do not apply during periodic background processing` option to `FALSE`, (unchecked).

#### Default Value

Not configured

#### References

1. CCE-35384-7

<a id="rec-18-6-17-3"></a>

### 18.6.17.3 Set 'Configure registry policy processing: Process even if the Group Policy objects have not changed' to 'True' (Scored)

*PDF pages 243-244*

> **Derived for automation** (not CIS text): Configure registry policy processing: Process even if the Group Policy objects have not changed = True; HKLM\Software\Policies\Microsoft\Windows\Group Policy\{35378EAC-683F-11D2-A89A-00C04FBBCFA2}\NoGPOListChanges

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

The "Process even if the Group Policy objects have not changed" option updates and reapplies policies even if the policies have not changed. The recommended state for this setting is: `Enabled:TRUE`.

#### Rationale

Setting this option to true (checked) will ensure unauthorized changes that might have been configured locally are forced to match the domain-based Group Policy settings again.

#### Impact

Group Policies will be reapplied every time they are refreshed, which could have a slight impact on performance.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\Group Policy\{35378EAC-683F-11D2-A89A-00C04FBBCFA2}\NoGPOListChanges
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
Computer Configuration\Administrative Templates\System\Group Policy\Configure registry policy processing
```

Then set the `Process even if the Group Policy objects have not changed` option to `TRUE`.

#### References

1. CCE-35384-7

## 18.6.18 Internet Communication Management

This section contains recommendations related to Internet Communication Management.

## 18.6.18.1 Internet Communication settings

This section contains recommendations related to Internet Communication Management.

<a id="rec-18-6-18-1-1"></a>

### 18.6.18.1.1 Set 'Turn off downloading of print drivers over HTTP' to 'Enabled' (Scored)

*PDF pages 245-246*

> **Derived for automation** (not CIS text): Turn off downloading of print drivers over HTTP = Enabled; HKLM\Software\Policies\Microsoft\Windows NT\Printers\DisableWebPnPDownload

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting controls whether the computer can download print driver packages over HTTP. To set up HTTP printing, printer drivers that are not available in the standard operating system installation might need to be downloaded over HTTP. The recommended state for this setting is: `Enabled`.

#### Rationale

Users might download drivers that include malicious code.

#### Impact

This policy setting does not prevent the client computer from printing to printers on the intranet or the Internet over HTTP. It only prohibits drivers that are not already installed locally from downloading.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows NT\Printers\DisableWebPnPDownload
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
Computer Configuration\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off downloading of print drivers over HTTP
```

#### Default Value

Not configured

#### References

1. CCE-35781-4

<a id="rec-18-6-18-1-2"></a>

### 18.6.18.1.2 Set 'Turn off Internet download for Web publishing and online ordering wizards' to 'Enabled' (Scored)

*PDF pages 246-247*

> **Derived for automation** (not CIS text): Turn off Internet download for Web publishing and online ordering wizards = Enabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer\NoWebServices

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting controls whether Windows will download a list of providers for the Web publishing and online ordering wizards. The recommended state for this setting is: `Enabled`.

#### Rationale

Although the risk is minimal, enabling this setting will reduce the possibility of a user unknowingly downloading malicious content through this feature.

#### Impact

If this policy setting is enabled, Windows is prevented from downloading providers; only the service providers cached in the local registry will display.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer\NoWebServices
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
Computer Configuration\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off Internet download for Web publishing and online ordering wizards
```

#### Default Value

Not configured

#### References

1. CCE-33143-9

<a id="rec-18-6-18-1-3"></a>

### 18.6.18.1.3 Set 'Turn off printing over HTTP' to 'Enabled' (Scored)

*PDF pages 247-248*

> **Derived for automation** (not CIS text): Turn off printing over HTTP = Enabled; HKLM\Software\Policies\Microsoft\Windows NT\Printers\DisableHTTPPrinting

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to disable the client computer's ability to print over HTTP, which allows the computer to print to printers on the intranet as well as the Internet. The recommended state for this setting is: `Enabled`.

#### Rationale

Information that is transmitted over HTTP through this capability is not protected and can be intercepted by malicious users. For this reason, it is not often used in enterprise environments.

#### Impact

If you enable this policy setting, the client computer will not be able to print to Internet printers over HTTP. This policy setting affects the client side of Internet printing only. Regardless of how it is configured, a computer could act as an Internet Printing server and make its shared printers available through HTTP.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows NT\Printers\DisableHTTPPrinting
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
Computer Configuration\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off printing over HTTP
```

#### Default Value

Not configured

#### References

1. CCE-33783-2

<a id="rec-18-6-18-1-4"></a>

### 18.6.18.1.4 Set 'Turn off Search Companion content file updates' to 'Enabled' (Scored)

*PDF pages 248-249*

> **Derived for automation** (not CIS text): Turn off Search Companion content file updates = Enabled; HKLM\Software\Policies\Microsoft\SearchCompanion\DisableContentFileUpdates

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting specifies whether Search Companion should automatically download content updates during local and Internet searches. The recommended state for this setting is: `Enabled`.

#### Rationale

There is a small risk that users will unknowingly reveal sensitive information because of the topics they are searching for. This risk is very low because even if this setting is enabled users still must submit search queries to the desired search engine in order to perform searches.

#### Impact

Internet searches will still send the search text and information about the search to Microsoft and the chosen search provider. If you select Classic Search, the Search Companion feature will be unavailable. You can select Classic Search by clicking Start, Search, Change Preferences, and then Change Internet Search Behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\SearchCompanion\DisableContentFileUpdates
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
Computer Configuration\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off Search Companion content file updates
```

#### Default Value

Not configured

#### References

1. CCE-33817-8

<a id="rec-18-6-18-1-5"></a>

### 18.6.18.1.5 Set 'Turn off the "Publish to Web" task for files and folders' to 'Enabled' (Scored)

*PDF pages 249-250*

> **Derived for automation** (not CIS text): Turn off the "Publish to Web" task for files and folders = Enabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer\NoPublishingWizard

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting specifies whether the tasks Publish this file to the Web, Publish this folder to the Web, and Publish the selected items to the Web are available from File and Folder Tasks in Windows folders. The recommended state for this setting is: `Enabled`.

#### Rationale

Users may publish confidential or sensitive information to a public service outside of the control of the organization.

#### Impact

The Web Publishing wizard is used to download a list of providers and allow users to publish content to the Web.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer\NoPublishingWizard
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
Computer Configuration\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off the "Publish to Web" task for files and folders
```

#### Default Value

Not configured

#### References

1. CCE-33246-0

<a id="rec-18-6-18-1-6"></a>

### 18.6.18.1.6 Set 'Turn off the Windows Messenger Customer Experience Improvement Program' to 'Enabled' (Scored)

*PDF pages 250-251*

> **Derived for automation** (not CIS text): Turn off the Windows Messenger Customer Experience Improvement Program = Enabled; HKLM\Software\Policies\Microsoft\Messenger\Client\CEIP

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting specifies whether Windows Messenger can collect anonymous information about how the Windows Messenger software and service is used. The recommended state for this setting is: `Enabled`.

#### Rationale

Large enterprise environments may not want to have information collected from managed client computers.

#### Impact

Microsoft uses information collected through the Customer Experience Improvement Program to detect software flaws so that they can be corrected more quickly, enabling this setting will reduce the amount of data Microsoft is able to gather for this purpose.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Messenger\Client\CEIP
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
Computer Configuration\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off the Windows Messenger Customer Experience Improvement Program
```

#### Default Value

Not configured

#### References

1. CCE-33957-2

## 18.6.19 iSCSI

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.6.20 KDC

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.6.21 Kerberos

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.6.22 Locale Services

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.6.23 Logon

This section contains recommendations related to the logon process and lock screen.

<a id="rec-18-6-23-1"></a>

### 18.6.23.1 Set 'Do not display network selection UI' to 'Enabled' (Scored)

*PDF pages 251-252*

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

## 18.6.24 Net Logon

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.6.25 Performance Control Panel

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.6.26 Power Managment

This section contains recommendations for Power Management settings.

## 18.6.27 Recovery

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.6.28 Remote Assistance

This section provides recommendation for configuring Remote Assistance settings.

<a id="rec-18-6-28-1"></a>

### 18.6.28.1 Set 'Configure Offer Remote Assistance' to 'Disabled' (Scored)

*PDF pages 253-255*

> **Derived for automation** (not CIS text): Configure Offer Remote Assistance = Disabled; HKLM\Software\policies\Microsoft\Windows NT\Terminal Services\fAllowUnsolicited

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to turn on or turn off Offer (Unsolicited) Remote Assistance on this computer.

If you enable this policy setting, users on this computer can get help from their corporate technical support staff using Offer (Unsolicited) Remote Assistance.

If you disable this policy setting, users on this computer cannot get help from their corporate technical support staff using Offer (Unsolicited) Remote Assistance.

If you do not configure this policy setting, users on this computer cannot get help from their corporate technical support staff using Offer (Unsolicited) Remote Assistance.

If you enable this policy setting, you have two ways to allow helpers to provide Remote Assistance: "Allow helpers to only view the computer" or "Allow helpers to remotely control the computer." When you configure this policy setting, you also specify the list of users or user groups that are allowed to offer remote assistance.

To configure the list of helpers, click "Show." In the window that opens, you can enter the names of the helpers. Add each user or group one by one. When you enter the name of the helper user or user groups, use the following format:

<Domain Name>\<User Name> or

<Domain Name>\<Group Name>

If you enable this policy setting, you should also enable firewall exceptions to allow Remote Assistance communications. The firewall exceptions required for Offer (Unsolicited) Remote Assistance depend on the version of Windows you are running.

Windows Vista and later

Enable the Remote Assistance exception for the domain profile. The exception must contain: Port 135:TCP %WINDIR%\System32\msra.exe %WINDIR%\System32\raserver.exe

Windows XP with Service Pack 2 (SP2) and Windows XP Professional x64 Edition with Service Pack 1 (SP1)

Port 135:TCP %WINDIR%\PCHealth\HelpCtr\Binaries\Helpsvc.exe %WINDIR%\PCHealth\HelpCtr\Binaries\Helpctr.exe %WINDIR%\System32\Sessmgr.exe

For computers running Windows Server 2003 with Service Pack 1 (SP1)

Port 135:TCP %WINDIR%\PCHealth\HelpCtr\Binaries\Helpsvc.exe %WINDIR%\PCHealth\HelpCtr\Binaries\Helpctr.exe Allow Remote Desktop Exception The recommended state for this setting is: `Disabled`.

#### Rationale

A user might be tricked and accept an unsolicited Remote Assistance offer from a malicious user.

#### Impact

Help desk and support personnel will not be able to proactively offer assistance, although they can still respond to user assistance requests.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\policies\Microsoft\Windows NT\Terminal Services\fAllowUnsolicited
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`.

```
Computer Configuration\Administrative Templates\System\Remote Assistance\Configure Offer Remote Assistance
```

#### Default Value

Not configured

<a id="rec-18-6-28-2"></a>

### 18.6.28.2 Set 'Configure Solicited Remote Assistance' to 'Disabled' (Scored)

*PDF pages 255-257*

> **Derived for automation** (not CIS text): Configure Solicited Remote Assistance = Disabled; HKLM\Software\policies\Microsoft\Windows NT\Terminal Services\fAllowToGetHelp

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to turn on or turn off Solicited (Ask for) Remote Assistance on this computer.

If you enable this policy setting, users on this computer can use email or file transfer to ask someone for help. Also, users can use instant messaging programs to allow connections to this computer, and you can configure additional Remote Assistance settings.

If you disable this policy setting, users on this computer cannot use email or file transfer to ask someone for help. Also, users cannot use instant messaging programs to allow connections to this computer.

If you do not configure this policy setting, users can turn on or turn off Solicited (Ask for) Remote Assistance themselves in System Properties in Control Panel. Users can also configure Remote Assistance settings.

If you enable this policy setting, you have two ways to allow helpers to provide Remote Assistance: "Allow helpers to only view the computer" or "Allow helpers to remotely control the computer."

The "Maximum ticket time" policy setting sets a limit on the amount of time that a Remote Assistance invitation created by using email or file transfer can remain open.

The "Select the method for sending email invitations" setting specifies which email standard to use to send Remote Assistance invitations. Depending on your email program, you can use either the Mailto standard (the invitation recipient connects through an Internet link) or the SMAPI (Simple MAPI) standard (the invitation is attached to your email message). This policy setting is not available in Windows Vista since SMAPI is the only method supported.

If you enable this policy setting you should also enable appropriate firewall exceptions to allow Remote Assistance communications. The recommended state for this setting is: `Disabled`.

#### Rationale

There is slight risk that a rogue administrator will gain access to another user's desktop session, however, they cannot connect to a user's computer unannounced or control it without permission from the user. When an expert tries to connect, the user can still choose to deny the connection or give the expert view-only privileges. The user must explicitly click the Yes button to allow the expert to remotely control the workstation.

#### Impact

If you enable this policy, users on this computer can use e-mail or file transfer to ask someone for help. Also, users can use instant messaging programs to allow connections to this computer, and you can configure additional Remote Assistance settings.

If you disable this policy, users on this computer cannot use e-mail or file transfer to ask someone for help. Also, users cannot use instant messaging programs to allow connections to this computer.

If you don't configure this policy, users can enable or disable Solicited (Ask for) Remote Assistance themselves in System Properties in Control Panel. Users can also configure Remote Assistance settings.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\policies\Microsoft\Windows NT\Terminal Services\fAllowToGetHelp
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`.

```
Computer Configuration\Administrative Templates\System\Remote Assistance\Configure Solicited Remote Assistance
```

#### Default Value

Not configured

## 18.6.29 Remote Procedure Call

This section provides recommendations for configuring Remote Procedure Call -related settings.

<a id="rec-18-6-29-1"></a>

### 18.6.29.1 Set 'Enable RPC Endpoint Mapper Client Authentication' to 'Enabled' (Scored)

*PDF pages 257-258*

> **Derived for automation** (not CIS text): Enable RPC Endpoint Mapper Client Authentication = Enabled; HKLM\Software\Policies\Microsoft\Windows NT\Rpc\EnableAuthEpResolution

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting controls whether RPC clients authenticate with the Endpoint Mapper Service when the call they are making contains authentication information. The Endpoint Mapper Service on computers running Windows NT4 (all service packs) cannot process authentication information supplied in this manner.

If you disable this policy setting, RPC clients will not authenticate to the Endpoint Mapper Service, but they will be able to communicate with the Endpoint Mapper Service on Windows NT4 Server.

If you enable this policy setting, RPC clients will authenticate to the Endpoint Mapper Service for calls that contain authentication information. Clients making such calls will not be able to communicate with the Windows NT4 Server Endpoint Mapper Service.

If you do not configure this policy setting, it remains disabled. RPC clients will not authenticate to the Endpoint Mapper Service, but they will be able to communicate with the Windows NT4 Server Endpoint Mapper Service.

Note: This policy will not be applied until the system is rebooted. The recommended state for this setting is: `Enabled`.

#### Rationale

Anonymous access to RPC services could result in accidental disclosure of information to unauthenticated users.

#### Impact

RPC clients will authenticate to the Endpoint Mapper Service for calls that contain authentication information.  Clients making such calls will not be able to communicate with the Windows NT4 Server Endpoint Mapper Service.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows NT\Rpc\EnableAuthEpResolution
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
Computer Configuration\Administrative Templates\System\Remote Procedure Call\Enable RPC Endpoint Mapper Client Authentication
```

#### Default Value

Not configured

## 18.7 Windows Components

## 18.7.1 Active Directory Federation Services

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.2 ActiveX Installer Service

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.3 Add features to Windows 8.1

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.4 App Package Deployment

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.5 App runtime

This section contains recommendations for App runtime settings.

<a id="rec-18-7-5-1"></a>

### 18.7.5.1 Set 'Allow Microsoft accounts to be optional' to 'Enabled' (Scored)

*PDF pages 259-260*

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

To implement the recommended configuration state, set the following Group Policy setting to

```
Enabled
```

```
Computer Configuration\Administrative Templates\Windows Components\App runtime\Allow Microsoft accounts to be optional
```

#### References

1. CCE-38354-7

## 18.7.6 Application Compatibility

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.7 AutoPlay Policies

This section contains recommendation for AutoPlay policies.

<a id="rec-18-7-7-1"></a>

### 18.7.7.1 Set 'Turn off Autoplay' to 'Enabled:All drives' (Scored)

*PDF pages 260-261*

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

## 18.7.8 Backup

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.9 Biometrics

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.10 BitLocker Drive Encryption

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.11 Credential User Interface

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.12 Desktop Gadgets

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.13 Desktop Window Manager

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.14 Device and Driver Compatibility

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.15 Digital Locker

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.16 Edge UI

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.17 EMET

This section contains recommendations for configuring the Enhanced Mitigation Experience Toolkit (EMET).

<a id="rec-18-7-17-1"></a>

### 18.7.17.1 Ensure EMET is installed (Scored)

*PDF pages 263-263*

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

The enhanced mitigation experience toolkit (EMET) is free, supported, software developed by Microsoft that allows an enterprise to apply exploit mitigations to to applications that run on Windows.

#### Rationale

EMET mitigations help reduce the reliability of exploits that target vulnerable software running on Windows

#### Audit

Navigate to `Control Panel\Program\Programs and Features` and confirm "EMET 5.0" or higher is listed in the `Name` column.

#### Remediation

Install EMET 5 or higher.

<a id="rec-18-7-17-2"></a>

### 18.7.17.2 Set 'Default Protections for Internet Explorer' to 'Enabled' (Scored)

*PDF pages 263-264*

> **Derived for automation** (not CIS text): Default Protections for Internet Explorer = Enabled; HKLM\Software\Policies\Microsoft\EMET\Defaults\IE

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This settings determine if EMET mitigations are applied to Internet Explorer.

#### Rationale

Applying EMET mitigations to Internet Explorer will help reduce the reliability of exploits that target it.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\EMET\Defaults\IE

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
Computer Configuration\Administrative Templates\Windows Components\EMET\Default Protections for Internet Explorer
```

#### References

1. CCE-38428-9

<a id="rec-18-7-17-3"></a>

### 18.7.17.3 Set 'Default Protections for Popular Software' to 'Enabled' (Scored)

*PDF pages 264-265*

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

<a id="rec-18-7-17-4"></a>

### 18.7.17.4 Set 'Default Protections for Recommended Software' to 'Enabled' (Scored)

*PDF pages 265-265*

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

<a id="rec-18-7-17-5"></a>

### 18.7.17.5 Set 'System ASLR' to 'Enabled:Application Opt-In' (Scored)

*PDF pages 265-266*

> **Derived for automation** (not CIS text): System ASLR = Enabled:Application Opt-In; HKLM\Software\Policies\Microsoft\EMET\SysSettings\ASLR

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This setting determines how applications become enrolled in address space layout randomization (ASLR).

#### Rationale

ASLR reduces the predictability of process memory, which in-turn helps reduce the reliability of exploits targeting memory corruption vulnerabilities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\EMET\SysSettings\ASLR
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:Application Opt-In`.

```
Computer Configuration\Administrative Templates\Windows Components\EMET\System ASLR
```

<a id="rec-18-7-17-6"></a>

### 18.7.17.6 Set 'System DEP' to 'Enabled:Application Opt-Out' (Scored)

*PDF pages 266-267*

> **Derived for automation** (not CIS text): System DEP = Enabled:Application Opt-Out; HKLM\Software\Policies\Microsoft\EMET\SysSettings\DEP

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This setting determines how applications become enrolled in data execution protection (DEP).

#### Rationale

DEP marks pages of application memory as non-executable, which reduces a given exploit's ability to run attacker-controlled code.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\EMET\SysSettings\DEP
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:Application Opt-Out`.

```
Computer Configuration\Administrative Templates\Windows Components\EMET\System DEP
```

<a id="rec-18-7-17-7"></a>

### 18.7.17.7 Set 'System SEHOP' to 'Enabled:Application Opt-Out' (Scored)

*PDF pages 267-267*

> **Derived for automation** (not CIS text): System SEHOP = Enabled:Application Opt-Out; HKLM\Software\Policies\Microsoft\EMET\SysSettings\SEHOP

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This setting determines how applications become enrolled in structured exception handler overwrite protection (SEHOP).

#### Rationale

When a software component suffers from a memory corruption vulnerability, an exploit may be able to overwrite memory that contains data structures that control how the software handles exceptions. By corrupting these structures in a controlled manner, an exploit may be able to execute arbitrary code. SEHOP verifies the integrity of those structures before they are use to handle exceptions, which reduces the reliability of exploits that leverage structured exception handler overwrites.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\EMET\SysSettings\SEHOP
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:Application Opt-Out`.

```
Computer Configuration\Administrative Templates\Windows Components\EMET\System SEHOP
```

## 18.7.18 Event Forwarding

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.19 Event Log Service

This section contains recommendation for configuring the event log service.

## 18.7.19.1 Application

<a id="rec-18-7-19-1-1"></a>

### 18.7.19.1.1 Set 'Application: Control Event Log behavior when the log file reaches its maximum size' to 'Disabled' (Scored)

*PDF pages 268-269*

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

<a id="rec-18-7-19-1-2"></a>

### 18.7.19.1.2 Set 'Application: Maximum Log Size (KB)' to 'Enabled:32,768 or greater' (Scored)

*PDF pages 269-270*

> **Derived for automation** (not CIS text): Application: Maximum Log Size (KB) = Enabled:32,768 or greater; HKLM\Software\Policies\Microsoft\Windows\EventLog\Application\MaxSize

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting specifies the maximum size of the log file in kilobytes. If you enable this policy setting, you can configure the maximum log file size to be between 1 megabyte (1024 kilobytes) and 2 terabytes (2147483647 kilobytes) in kilobyte increments. If you disable or do not configure this policy setting, the maximum size of the log file will be set to the locally configured value. This value can be changed by the local administrator using the Log Properties dialog and it defaults to 20 megabytes. The recommended state for this setting is: `Enabled:32,768 or greater`.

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

Then set the `Maximum Log Size (KB)` option to `32,768 or greater`.

#### Default Value

20,480 KB

#### References

1. CCE-37948-7

## 18.7.19.2 Security

<a id="rec-18-7-19-2-1"></a>

### 18.7.19.2.1 Set 'Security: Control Event Log behavior when the log file reaches its maximum size' to 'Disabled' (Scored)

*PDF pages 270-271*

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

<a id="rec-18-7-19-2-2"></a>

### 18.7.19.2.2 Set 'Security: Maximum Log Size (KB)' to 'Enabled:196,608 or greater' (Scored)

*PDF pages 272-273*

> **Derived for automation** (not CIS text): Security: Maximum Log Size (KB) = Enabled:196,608 or greater; HKLM\Software\Policies\Microsoft\Windows\EventLog\Security\MaxSize

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting specifies the maximum size of the log file in kilobytes. If you enable this policy setting, you can configure the maximum log file size to be between 1 megabyte (1024 kilobytes) and 2 terabytes (2147483647 kilobytes) in kilobyte increments. If you disable or do not configure this policy setting, the maximum size of the log file will be set to the locally configured value. This value can be changed by the local administrator using the Log Properties dialog and it defaults to 20 megabytes. The recommended state for this setting is: `Enabled:196,608 or greater`.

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

Then set the `Maximum Log Size (KB)` option to `196,608 or greater`.

#### Default Value

20,480 KB

#### References

1. CCE-37695-4

## 18.7.19.3 Setup

<a id="rec-18-7-19-3-1"></a>

### 18.7.19.3.1 Set 'Setup: Control Event Log behavior when the log file reaches its maximum size' to 'Disabled' (Scored)

*PDF pages 273-274*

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

<a id="rec-18-7-19-3-2"></a>

### 18.7.19.3.2 Set 'Setup: Maximum Log Size (KB)' to 'Enabled:32,768 or greater' (Scored)

*PDF pages 274-275*

> **Derived for automation** (not CIS text): Setup: Maximum Log Size (KB) = Enabled:32,768 or greater; HKLM\Software\Policies\Microsoft\Windows\EventLog\Setup\MaxSize

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting specifies the maximum size of the log file in kilobytes. If you enable this policy setting, you can configure the maximum log file size to be between 1 megabyte (1024 kilobytes) and 2 terabytes (2147483647 kilobytes) in kilobyte increments. If you disable or do not configure this policy setting, the maximum size of the log file will be set to the locally configured value. This value can be changed by the local administrator using the Log Properties dialog and it defaults to 20 megabytes. The recommended state for this setting is: `Enabled:32,768 or greater`.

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

Then set the `Maximum Log Size (KB)` option to `32,768 or greater`.

#### Default Value

20,480 KB

#### References

1. CCE-35091-8

## 18.7.19.4 System

<a id="rec-18-7-19-4-1"></a>

### 18.7.19.4.1 Set 'System: Control Event Log behavior when the log file reaches its maximum size' to 'Disabled' (Scored)

*PDF pages 276-277*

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

<a id="rec-18-7-19-4-2"></a>

### 18.7.19.4.2 Set 'System: Maximum Log Size (KB)' to 'Enabled:32,768 or greater' (Scored)

*PDF pages 277-278*

> **Derived for automation** (not CIS text): System: Maximum Log Size (KB) = Enabled:32,768 or greater; HKLM\Software\Policies\Microsoft\Windows\EventLog\System\MaxSize

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting specifies the maximum size of the log file in kilobytes. If you enable this policy setting, you can configure the maximum log file size to be between 1 megabyte (1024 kilobytes) and 2 terabytes (2147483647 kilobytes) in kilobyte increments. If you disable or do not configure this policy setting, the maximum size of the log file will be set to the locally configured value. This value can be changed by the local administrator using the Log Properties dialog and it defaults to 20 megabytes. The recommended state for this setting is: `Enabled:32,768 or greater`.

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

Then set the `Maximum Log Size (KB)` option to `32,768 or greater`.

#### Default Value

20,480 KB

#### References

1. CCE-36092-5

## 18.7.20 Event Viewer

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.21 Family Safety

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.22 File Explorer

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.23 File History

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.24 Game Explorer

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.25 HomeGroup

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.26 Import Video

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.27 Internet Explorer

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.28 Internet Information Services

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.29 Location and Sensors

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.30 Maintenance Scheduler

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.31 NetMeeting

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.32 Network Access Protection

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.33 Network Projector

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.34 OneDrive (formerly SkyDrive)

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.35 Online Assistance

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.36 Password Synchronization

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.37 Portable Operating System

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.38 Presentation Settings

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.39 Remote Desktop Services (formerly Terminal Services)

## 18.7.39.1 RD Licensing

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.39.2 Remote Desktop Connection Client

This section contains recommendations for the Remote Desktop Connection Client.

## 18.7.39.2.1 RemoteFX USB Device Redirection

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

<a id="rec-18-7-39-2-2"></a>

### 18.7.39.2.2 Set 'Do not allow passwords to be saved' to 'Enabled' (Scored)

*PDF pages 281-282*

> **Derived for automation** (not CIS text): Do not allow passwords to be saved = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services\DisablePasswordSaving

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting helps prevent Terminal Services clients from saving passwords on a computer. Note If this policy setting was previously configured as Disabled or Not configured, any previously saved passwords will be deleted the first time a Terminal Services client disconnects from any server. The recommended state for this setting is: `Enabled`.

#### Rationale

An attacker with physical access to the computer may be able to break the protection guarding saved passwords. An attacker who compromises a user's account and connects to their computer could use saved passwords to gain access to additional hosts.

#### Impact

If you enable this policy setting, the password saving checkbox is disabled for Terminal Services clients and users will not be able to save passwords.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services\DisablePasswordSaving
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
Computer Configuration\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Connection Client\Do not allow passwords to be saved
```

#### Default Value

Disabled

#### References

1. CCE-34506-6

## 18.7.39.3 Remote Desktop Session Host

## 18.7.39.3.1 Application Compatibility

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.39.3.2 Connections

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.39.3.3 Device and Resource Redirection

This section contains recommendations related to Device and Resource Redirection.

<a id="rec-18-7-39-3-3-1"></a>

### 18.7.39.3.3.1 Set 'Do not allow drive redirection' to 'Enabled' (Scored)

*PDF pages 282-283*

> **Derived for automation** (not CIS text): Do not allow drive redirection = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services\fDisableCdm

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting prevents users from sharing the local drives on their client computers to Terminal Servers that they access. Mapped drives appear in the session folder tree in Windows Explorer in the following format: \\TSClient\<driveletter>$ If local drives are shared they are left vulnerable to intruders who want to exploit the data that is stored on them. The recommended state for this setting is: `Enabled`.

#### Rationale

Data could be forwarded from the user's Terminal Server session to the user's local computer without any direct user interaction.

#### Impact

Drive redirection will not be possible.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services\fDisableCdm
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
Computer Configuration\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Session Host\Device and Resource Redirection\Do not allow drive redirection
```

#### Default Value

Disabled

#### References

1. CCE-34697-3

## 18.7.39.3.4 Licensing

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.39.3.5 Printer Redirection

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.39.3.6 Profiles

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.39.3.7 RD Connection Broker

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.39.3.8 Remote Session Environment

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.39.3.9 Security

<a id="rec-18-7-39-3-9-1"></a>

### 18.7.39.3.9.1 Set 'Always prompt for password upon connection' to 'Enabled' (Scored)

*PDF pages 284-285*

> **Derived for automation** (not CIS text): Always prompt for password upon connection = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services\fPromptForPassword

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting specifies whether Terminal Services always prompts the client computer for a password upon connection. You can use this policy setting to enforce a password prompt for users who log on to Terminal Services, even if they already provided the password in the Remote Desktop Connection client. By default, Terminal Services allows users to automatically log on if they enter a password in the Remote Desktop Connection client. Note If you do not configure this policy setting, the local computer administrator can use the Terminal Services Configuration tool to either allow or prevent passwords from being automatically sent. The recommended state for this setting is: `Enabled`.

#### Rationale

Users have the option to store both their username and password when they create a new Remote Desktop connection shortcut. If the server that runs Terminal Services allows users who have used this feature to log on to the server but not enter their password, then it is possible that an attacker who has gained physical access to the user's computer could connect to a Terminal Server through the Remote Desktop connection shortcut, even though they may not know the user's password.

#### Impact

Users will always have to enter their password when they establish new Terminal Server sessions.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services\fPromptForPassword
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
Computer Configuration\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Session Host\Security\Always prompt for password upon connection
```

#### Default Value

Not configured

#### References

1. CCE-33960-6

<a id="rec-18-7-39-3-9-2"></a>

### 18.7.39.3.9.2 Set 'Set client connection encryption level: Encryption Level' to 'Enabled: High Level' (Scored)

*PDF pages 285-286*

> **Derived for automation** (not CIS text): Set client connection encryption level: Encryption Level = Enabled: High Level; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services\MinEncryptionLevel

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting specifies whether the computer that is about to host the remote connection will enforce an encryption level for all data sent between it and the client computer for the remote session. The recommended state for this setting is `Enabled:High Level`.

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

To establish the recommended configuration via GP, set the following UI path to `Enabled:High Level`.

```
Computer Configuration\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Session Host\Security\Set client connection encryption level\Set client connection encryption level: Encryption Level
```

#### Default Value

Not configured

#### References

1. CCE-36627-8

## 18.7.40 RSS Feeds

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.41 Search

This section contains recommendations for Search settings.

## 18.7.41.1 OCR

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

<a id="rec-18-7-41-2"></a>

### 18.7.41.2 Set 'Allow indexing of encrypted files' to 'Disabled' (Scored)

*PDF pages 286-287*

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

## 18.7.42 Security Center

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.43 Server for NIS

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.44 Shutdown Options

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.45 Smart Card

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.46 Sound Recorder

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.47 Store

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.48 Sync your settings

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.49 Tablet PC

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.50 Task Scheduler

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.51 Windows Calendar

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.52 Windows Color System

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.53 Windows Customer Experience Improvement Program

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.54 Windows Defender

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.55 Windows Error Reporting

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.56 Windows Installer

<a id="rec-18-7-56-1"></a>

### 18.7.56.1 Set 'Always install with elevated privileges' to 'Disabled' (Scored)

*PDF pages 289-290*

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
User Configuration\Administrative Templates\Windows Components\Windows Installer\Always install with elevated privileges
```

#### Default Value

Not configured

#### References

1. CCE-36919-9

## 18.7.57 Windows Logon Options

<a id="rec-18-7-57-1"></a>

### 18.7.57.1 Set 'Sign-in last interactive user automatically after a system- initiated restart' to 'Disabled' (Scored)

*PDF pages 291-292*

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

To implement the recommended configuration state, set the following Group Policy setting to

```
Disabled
```

```
Computer Configuration\Administrative Templates\Windows Components\Windows Logon Options\Sign-in last interactive user automatically after a system-initiated restart
```

#### References

1. CCE-36977-7

## 18.7.58 Windows Mail

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.59 Windows Media Center

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.60 Windows Media Digital Rights Management

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.61 Windows Media Player

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.62 Windows Messenger

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.63 Windows Mobility Center

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.64 Windows Movie Maker

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.65 Windows PowerShell

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.66 Windows Reliability Analysis

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.67 Windows Remote Management (WinRM)

This section contains recommendations for Windows Remote Management (WinRM).

## 18.7.67.1 WinRM Client

This section contains recommendations for the WinRM client

<a id="rec-18-7-67-1-1"></a>

### 18.7.67.1.1 Set 'Allow Basic authentication' to 'Disabled' (Scored)

*PDF pages 293-294*

> **Derived for automation** (not CIS text): Allow Basic authentication = Disabled; HKLM\Software\Policies\Microsoft\Windows\WinRM\Client\AllowBasic

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to manage whether the Windows Remote Management (WinRM) client uses Basic authentication. If you enable this policy setting, the WinRM client will use Basic authentication. If WinRM is configured to use HTTP transport, then the user name and password are sent over the network as clear text. If you disable or do not configure this policy setting, then the WinRM client will not use Basic authentication. The recommended state for this setting is: `Disabled`.

#### Rationale

Basic authentication is less robust than other authentication methods available in WinRM becuase credentials including passwords are transmitted in plain text. An attacker who is able to capture packets on the network where WinRM is running may be able to determine the credentials used for accessing remote hosts via WinRM.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WinRM\Client\AllowBasic
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`.

```
Computer Configuration\Administrative Templates\Windows Components\Windows Remote Management (WinRM)\WinRM Client\Allow Basic authentication
```

#### Default Value

Not configured

#### References

1. CCE-35258-3

<a id="rec-18-7-67-1-2"></a>

### 18.7.67.1.2 Set 'Allow unencrypted traffic' to 'Disabled' (Scored)

*PDF pages 294-295*

> **Derived for automation** (not CIS text): Allow unencrypted traffic = Disabled; HKLM\Software\Policies\Microsoft\Windows\WinRM\Client\AllowUnencryptedTraffic

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to manage whether the Windows Remote Management (WinRM) client sends and receives unencrypted messages over the network. If you enable this policy setting, the WinRM client sends and receives unencrypted messages over the network. If you disable or do not configure this policy setting, the WinRM client sends or receives only encrypted messages over the network. The recommended state for this setting is: `Disabled`.

#### Rationale

Encrypting WinRM network traffic reduces the risk of an attacker viewing or modifying WinRM messages as they transit the network.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WinRM\Client\AllowUnencryptedTraffic
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`.

```
Computer Configuration\Administrative Templates\Windows Components\Windows Remote Management (WinRM)\WinRM Client\Allow unencrypted traffic
```

#### Default Value

Not configured

#### References

1. CCE-34458-0

<a id="rec-18-7-67-1-3"></a>

### 18.7.67.1.3 Set 'Disallow Digest authentication' to 'Enabled' (Scored)

*PDF pages 295-296*

> **Derived for automation** (not CIS text): Disallow Digest authentication = Enabled; HKLM\Software\Policies\Microsoft\Windows\WinRM\Client\AllowDigest

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to manage whether the Windows Remote Management (WinRM) client will not use Digest authentication. If you enable this policy setting, the WinRM client will not use Digest authentication. If you disable or do not configure this policy setting, the WinRM client will use Digest authentication. The recommended state for this setting is: `Enabled`.

#### Rationale

Digest authentication is less robust than other authentication methods available in WinRM, an attacker who is able to capture packets on the network where WinRM is running may be able to determine the credentials used for accessing remote hosts via WinRM.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WinRM\Client\AllowDigest
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
Computer Configuration\Administrative Templates\Windows Components\Windows Remote Management (WinRM)\WinRM Client\Disallow Digest authentication
```

#### Default Value

Not configured

#### References

1. CCE-34778-1

## 18.7.67.2 WinRM Service

This section contains recommendations for the WinRM service.

<a id="rec-18-7-67-2-1"></a>

### 18.7.67.2.1 Set 'Allow Basic authentication' to 'Disabled' (Scored)

*PDF pages 296-297*

> **Derived for automation** (not CIS text): Allow Basic authentication = Disabled; HKLM\Software\Policies\Microsoft\Windows\WinRM\Service\AllowBasic

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to manage whether the Windows Remote Management (WinRM) service accepts Basic authentication from a remote client. If you enable this policy setting, the WinRM service will accept Basic authentication from a remote client. If you disable or do not configure this policy setting, the WinRM service will not accept Basic authentication from a remote client. The recommended state for this setting is: `Disabled`.

#### Rationale

Basic authentication is less robust than other authentication methods available in WinRM becuase credentials including passwords are transmitted in plain text. An attacker who is able to capture packets on the network where WinRM is running may be able to determine the credentials used for accessing remote hosts via WinRM.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WinRM\Service\AllowBasic
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`.

```
Computer Configuration\Administrative Templates\Windows Components\Windows Remote Management (WinRM)\WinRM Service\Allow Basic authentication
```

#### Default Value

Not configured

#### References

1. CCE-34779-9

<a id="rec-18-7-67-2-2"></a>

### 18.7.67.2.2 Set 'Allow unencrypted traffic' to 'Disabled' (Scored)

*PDF pages 297-298*

> **Derived for automation** (not CIS text): Allow unencrypted traffic = Disabled; HKLM\Software\Policies\Microsoft\Windows\WinRM\Service\AllowUnencryptedTraffic

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to manage whether the Windows Remote Management (WinRM) service sends and receives unencrypted messages over the network. If you enable this policy setting, the WinRM client sends and receives unencrypted messages over the network. If you disable or do not configure this policy setting, the WinRM client sends or receives only encrypted messages over the network. The recommended state for this setting is: `Disabled`.

#### Rationale

Encrypting WinRM network traffic reduces the risk of an attacker viewing or modifying WinRM messages as they transit the network.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WinRM\Service\AllowUnencryptedTraffic
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`.

```
Computer Configuration\Administrative Templates\Windows Components\Windows Remote Management (WinRM)\WinRM Service\Allow unencrypted traffic
```

#### Default Value

Not configured

#### References

1. CCE-35054-6

<a id="rec-18-7-67-2-3"></a>

### 18.7.67.2.3 Set 'Disallow WinRM from storing RunAs credentials' to 'Enabled' (Scored)

*PDF pages 298-299*

> **Derived for automation** (not CIS text): Disallow WinRM from storing RunAs credentials = Enabled; HKLM\Software\Policies\Microsoft\Windows\WinRM\Service\DisableRunAs

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to manage whether the Windows Remote Management (WinRM) service will not allow RunAs credentials to be stored for any plug-ins. If you enable this policy setting, the WinRM service will not allow the RunAsUser or RunAsPassword configuration values to be set for any plug-ins. If a plug-in has already set the RunAsUser and RunAsPassword configuration values, the RunAsPassword configuration value will be erased from the credential store on this computer. If you disable or do not configure this policy setting, the WinRM service will allow the RunAsUser and RunAsPassword configuration values to be set for plug-ins and the RunAsPassword value will be stored securely. If you enable and then disable this policy setting,any values that were previously configured for RunAsPassword will need to be reset. The recommended state for this setting is: `Enabled`.

#### Rationale

Although the ability to store RunAs credentials is a convenient feature it increases the risk of account compromise slightly. For example, if you forget to lock your desktop before leaving it unattended for a few minutes another person could access not only the desktop of your computer but also any hosts you manage via WinRM with cached RunAs credentials.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WinRM\Service\DisableRunAs
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
Computer Configuration\Administrative Templates\Windows Components\Windows Remote Management (WinRM)\WinRM Service\Disallow WinRM from storing RunAs credentials
```

#### Default Value

Not configured

#### References

1. CCE-35416-7

## 18.7.68 Windows Remote Shell

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.69 Windows SideShow

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.70 Windows System Resource Manager

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.71 Windows Update

This section contains recommendations for Windows Update.

<a id="rec-18-7-71-1"></a>

### 18.7.71.1 Set 'Configure Automatic Updates' to 'Enabled' (Scored)

*PDF pages 299-301*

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

<a id="rec-18-7-71-2"></a>

### 18.7.71.2 Set 'Configure Automatic Updates: Scheduled install day' to '0 - Every day' (Scored)

*PDF pages 301-302*

> **Derived for automation** (not CIS text): Configure Automatic Updates: Scheduled install day = 0 - Every day; HKLM\Software\Policies\Microsoft\Windows\WindowsUpdate\AU\ScheduledInstallDay

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting specifies whether computers in your environment will receive security updates from Windows Update or WSUS. If you configure this policy setting to Enabled, the operating system will recognize when a network connection is available and then use the network connection to search Windows Update or your designated intranet site for updates that apply to them.

After you configure this policy setting to Enabled, select one of the following three options in the Configure Automatic Updates Properties dialog box to specify how the service will work:

- Notify before downloading any updates and notify again before installing them.

- Download the updates automatically and notify when they are ready to be installed. (Default setting)

- Automatically download updates and install them on the schedule specified below. If you disable this policy setting, you will need to download and manually install any available updates from Windows Update. The recommended state for this setting is: `0 - Every day`.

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

<a id="rec-18-7-71-3"></a>

### 18.7.71.3 Set 'Do not adjust default option to 'Install Updates and Shut Down' in Shut Down Windows dialog box' to 'Disabled' (Scored)

*PDF pages 302-303*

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

<a id="rec-18-7-71-4"></a>

### 18.7.71.4 Set 'Do not display 'Install Updates and Shut Down' option in Shut Down Windows dialog box' to 'Disabled' (Scored)

*PDF pages 303-304*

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

<a id="rec-18-7-71-5"></a>

### 18.7.71.5 Set 'No auto-restart with logged on users for scheduled automatic updates installations' to 'Disabled' (Scored)

*PDF pages 304-306*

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

<a id="rec-18-7-71-6"></a>

### 18.7.71.6 Set 'Reschedule Automatic Updates scheduled installations' to 'Enabled:1 minute' (Scored)

*PDF pages 306-307*

> **Derived for automation** (not CIS text): Reschedule Automatic Updates scheduled installations = Enabled:1 minute; HKLM\Software\Policies\Microsoft\Windows\WindowsUpdate\AU\RescheduleWaitTimeEnabled; HKLM\Software\Policies\Microsoft\Windows\WindowsUpdate\AU\RescheduleWaitTim

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines the amount of time before previously scheduled Automatic Update installations will proceed after system startup. If you configure this policy setting to Enabled, a previously scheduled installation will begin after a specified number of minutes when you next start the computer. If you configure this policy setting to Disabled or Not configured, previously scheduled installations will occur during the next regularly scheduled installation time.

Note: This policy setting only works when Automatic Updates is configured to perform scheduled update installations. If the Configure Automatic Updates setting is Disabled, the Reschedule Automatic Updates scheduled installations setting has no effect. You can enable the latter two settings to ensure that previously missed installations will be scheduled to install each time the computer restarts. The recommended state for this setting is: `Enabled:1` `minute`.

#### Rationale

Rescheduling automatic updates that were not installed on schedule will help ensure security patches get installed.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WindowsUpdate\AU\RescheduleWaitTimeEnabled

HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WindowsUpdate\AU\RescheduleWaitTim
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:1` `minute`.

```
Computer Configuration\Administrative Templates\Windows Components\Windows Update\Reschedule Automatic Updates scheduled installations
```

#### Default Value

Disabled

#### References

1. CCE-37390-2
