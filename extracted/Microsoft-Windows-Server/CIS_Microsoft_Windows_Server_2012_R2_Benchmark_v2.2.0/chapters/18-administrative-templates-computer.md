# CIS Microsoft Windows Server 2012 R2 Benchmark v2.2.0

[Back to index](../README.md)

## 18 Administrative Templates (Computer)

This section contains recommendations for computer-based administrative templates.

## 18.1 Control Panel

This section contains recommendations for Control Panel settings.

## 18.1.1 Personalization

This section contains recommendations for Control Panel personalization settings.

<a id="rec-18-1-1-1"></a>

### 18.1.1.1 (L1) Ensure 'Prevent enabling lock screen camera' is set to 'Enabled' (Scored)

*PDF pages 378-379*

> **Derived for automation** (not CIS text): Prevent enabling lock screen camera = Enabled; HKLM\Software\Policies\Microsoft\Windows\Personalization\NoLockScreenCamera

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Disables the lock screen camera toggle switch in PC Settings and prevents a camera from being invoked on the lock screen.

The recommended state for this setting is: `Enabled`.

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

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Control Panel\Personalization\Prevent enabling lock screen camera
```

#### Default Value

By default, users can enable invocation of an available camera on the lock screen.

#### References

1. CCE-38347-1

<a id="rec-18-1-1-2"></a>

### 18.1.1.2 (L1) Ensure 'Prevent enabling lock screen slide show' is set to 'Enabled' (Scored)

*PDF pages 380-381*

> **Derived for automation** (not CIS text): Prevent enabling lock screen slide show = Enabled; HKLM\Software\Policies\Microsoft\Windows\Personalization\NoLockScreenSlideshow

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Disables the lock screen slide show settings in PC Settings and prevents a slide show from playing on the lock screen.

The recommended state for this setting is: `Enabled`.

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

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Control Panel\Personalization\Prevent enabling lock screen slide show
```

#### Default Value

By default, users can enable a slide show that will run after they lock the machine.

#### References

1. CCE-38348-9

## 18.2 LAPS

This section contains recommendations for configuring Microsoft Local Administrator Password Solution (LAPS).

The Group Policy settings contained within this section are provided by the Group Policy template "`AdmPwd.admx/adml`" that is included with LAPS.

<a id="rec-18-2-1"></a>

### 18.2.1 (L1) Ensure LAPS AdmPwd GPO Extension / CSE is installed (MS only) (Scored)

*PDF pages 382-383*

> **Derived for automation** (not CIS text): HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon\GPExtensions\{D76B9641-3288-4f75-942D-087DE603E3EA}:DllName

#### Profile Applicability

  Level 1 - Member Server

#### Description

In May 2015, Microsoft released the Local Administrator Password Solution (LAPS) tool, which is free and supported software that allows an organization to automatically set randomized and unique local Administrator account passwords on domain-attached workstations and member servers. The passwords are stored in a confidential attribute of the domain computer account and can be retrieved from Active Directory by approved Sysadmins when needed.

The LAPS tool requires a small Active Directory Schema update in order to implement, as well as installation of a Group Policy Client Side Extension (CSE) on targeted computers. Please see the LAPS documentation for details.

LAPS supports Windows Vista or newer workstation OSes, and Server 2003 or newer server OSes. LAPS does not support standalone computers - they must be joined to a domain.

**Note:** Organizations that utilize 3rd-party commercial software to manage unique & complex local Administrator passwords on domain members may opt to disregard these LAPS recommendations.

#### Rationale

Due to the difficulty in managing local Administrator passwords, many organizations choose to use the same password on all workstations and/or member servers when deploying them. This poses a serious attack surface security risk because if an attacker manages to compromise one system and learn the password to its local Administrator account, then they can leverage that account to instantly gain access to all other computers that also use that password for their local Administrator account.

#### Impact

No impact. When installed and registered properly, `AdmPwd.dll` takes no action unless given appropriate GPO commands during Group Policy refresh. It is not a memory-resident agent or service.

In a disaster recovery scenario where Active Directory is not available, the local Administrator password will not be retrievable and a local password reset using a tool (such as Microsoft's Disaster and Recovery Toolset (DaRT) Recovery Image) may be necessary.

#### Audit

The LAPS AdmPwd GPO Extension / CSE can be verified to be installed by the presence of the following registry value:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon\GPExtensions\{D76B9641-3288-4f75-942D-087DE603E3EA}:DllName
```

#### Remediation

In order to utilize LAPS, a minor Active Directory Schema update is required, and a Group Policy Client Side Extension (CSE) must be installed on each managed computer. When LAPS is installed, the file  `AdmPwd.dll` must be present in the following location and registered in Windows (the LAPS AdmPwd GPO Extension / CSE installation does this for you):

```
C:\Program Files\LAPS\CSE\AdmPwd.dll
```

#### Default Value

Not Configured

<a id="rec-18-2-2"></a>

### 18.2.2 (L1) Ensure 'Do not allow password expiration time longer than required by policy' is set to 'Enabled' (MS only) (Scored)

*PDF pages 384-385*

> **Derived for automation** (not CIS text): Do not allow password expiration time longer than required by policy = Enabled; HKLM\SOFTWARE\Policies\Microsoft Services\AdmPwd:PwdExpirationProtectionEnabled

#### Profile Applicability

  Level 1 - Member Server

#### Description

In May 2015, Microsoft released the Local Administrator Password Solution (LAPS) tool, which is free and supported software that allows an organization to automatically set randomized and unique local Administrator account passwords on domain-attached workstations and member servers. The passwords are stored in a confidential attribute of the domain computer account and can be retrieved from Active Directory by approved Sysadmins when needed.

The LAPS tool requires a small Active Directory Schema update in order to implement, as well as installation of a Group Policy Client Side Extension (CSE) on targeted computers. Please see the LAPS documentation for details.

LAPS supports Windows Vista or newer workstation OSes, and Server 2003 or newer server OSes. LAPS does not support standalone computers - they must be joined to a domain.

The recommended state for this setting is: `Enabled.`

**Note:** Organizations that utilize 3rd-party commercial software to manage unique & complex local Administrator passwords on domain members may opt to disregard these LAPS recommendations.

#### Rationale

Due to the difficulty in managing local Administrator passwords, many organizations choose to use the same password on all workstations and/or member servers when deploying them. This poses a serious attack surface security risk because if an attacker manages to compromise one system and learn the password to its local Administrator account, then they can leverage that account to instantly gain access to all other computers that also use that password for their local Administrator account.

#### Impact

When you enable this setting, planned password expiration longer than password age dictated by "Password Settings" policy is NOT allowed.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft Services\AdmPwd:PwdExpirationProtectionEnabled
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\LAPS\Enable Local Admin Password Management
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`AdmPwd.admx/adml`) is required - it is included with Microsoft Local Administrator Password Solution (LAPS).

#### Default Value

Not Configured

<a id="rec-18-2-3"></a>

### 18.2.3 (L1) Ensure 'Enable Local Admin Password Management' is set to 'Enabled' (MS only) (Scored)

*PDF pages 386-387*

> **Derived for automation** (not CIS text): Enable Local Admin Password Management = Enabled; HKLM\SOFTWARE\Policies\Microsoft Services\AdmPwd:AdmPwdEnabled

#### Profile Applicability

  Level 1 - Member Server

#### Description

In May 2015, Microsoft released the Local Administrator Password Solution (LAPS) tool, which is free and supported software that allows an organization to automatically set randomized and unique local Administrator account passwords on domain-attached workstations and member servers. The passwords are stored in a confidential attribute of the domain computer account and can be retrieved from Active Directory by approved Sysadmins when needed.

The LAPS tool requires a small Active Directory Schema update in order to implement, as well as installation of a Group Policy Client Side Extension (CSE) on targeted computers. Please see the LAPS documentation for details.

LAPS supports Windows Vista or newer workstation OSes, and Server 2003 or newer server OSes. LAPS does not support standalone computers - they must be joined to a domain.

The recommended state for this setting is: `Enabled.`

**Note:** Organizations that utilize 3rd-party commercial software to manage unique & complex local Administrator passwords on domain members may opt to disregard these LAPS recommendations.

#### Rationale

Due to the difficulty in managing local Administrator passwords, many organizations choose to use the same password on all workstations and/or member servers when deploying them. This poses a serious attack surface security risk because if an attacker manages to compromise one system and learn the password to its local Administrator account, then they can leverage that account to instantly gain access to all other computers that also use that password for their local Administrator account.

#### Impact

If you enable this setting, local administrator password is managed. If you disable or not configure this setting, local administrator password is NOT managed.

In a disaster recovery scenario where Active Directory is not available, the local Administrator password will not be retrievable and a local password reset using a tool (such as Microsoft's Disaster and Recovery Toolset (DaRT) Recovery Image) may be necessary.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft Services\AdmPwd:AdmPwdEnabled
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\LAPS\Enable Local Admin Password Management
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`AdmPwd.admx/adml`) is required - it is included with Microsoft Local Administrator Password Solution (LAPS).

#### Default Value

Not Configured

<a id="rec-18-2-4"></a>

### 18.2.4 (L1) Ensure 'Password Settings: Password Complexity' is set to 'Enabled: Large letters + small letters + numbers + special characters' (MS only) (Scored)

*PDF pages 388-389*

> **Derived for automation** (not CIS text): Password Settings: Password Complexity = Enabled: Large letters + small letters + numbers + special characters; HKLM\SOFTWARE\Policies\Microsoft Services\AdmPwd:PasswordComplexity

#### Profile Applicability

  Level 1 - Member Server

#### Description

In May 2015, Microsoft released the Local Administrator Password Solution (LAPS) tool, which is free and supported software that allows an organization to automatically set randomized and unique local Administrator account passwords on domain-attached workstations and member servers. The passwords are stored in a confidential attribute of the domain computer account and can be retrieved from Active Directory by approved Sysadmins when needed.

The LAPS tool requires a small Active Directory Schema update in order to implement, as well as installation of a Group Policy Client Side Extension (CSE) on targeted computers. Please see the LAPS documentation for details.

LAPS supports Windows Vista or newer workstation OSes, and Server 2003 or newer server OSes. LAPS does not support standalone computers - they must be joined to a domain.

The recommended state for this setting is: `Enabled: Large letters + small letters +`

```
numbers + special characters.
```

**Note:** Organizations that utilize 3rd-party commercial software to manage unique & complex local Administrator passwords on domain members may opt to disregard these LAPS recommendations.

#### Rationale

Due to the difficulty in managing local Administrator passwords, many organizations choose to use the same password on all workstations and/or member servers when deploying them. This poses a serious attack surface security risk because if an attacker manages to compromise one system and learn the password to its local Administrator account, then they can leverage that account to instantly gain access to all other computers that also use that password for their local Administrator account.

#### Impact

Requires password to contain large letters + small letters + numbers + special characters

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft Services\AdmPwd:PasswordComplexity
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`, and configure the `Password Complexity` option to `Large letters + small letters +` `numbers + special characters`:

```
Computer Configuration\Policies\Administrative Templates\LAPS\Password Settings
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`AdmPwd.admx/adml`) is required - it is included with Microsoft Local Administrator Password Solution (LAPS).

#### Default Value

Not Configured

<a id="rec-18-2-5"></a>

### 18.2.5 (L1) Ensure 'Password Settings: Password Length' is set to 'Enabled: 15 or more' (MS only) (Scored)

*PDF pages 390-391*

> **Derived for automation** (not CIS text): Password Settings: Password Length = Enabled: 15 or more; HKLM\SOFTWARE\Policies\Microsoft Services\AdmPwd:PasswordLength

#### Profile Applicability

  Level 1 - Member Server

#### Description

In May 2015, Microsoft released the Local Administrator Password Solution (LAPS) tool, which is free and supported software that allows an organization to automatically set randomized and unique local Administrator account passwords on domain-attached workstations and member servers. The passwords are stored in a confidential attribute of the domain computer account and can be retrieved from Active Directory by approved Sysadmins when needed.

The LAPS tool requires a small Active Directory Schema update in order to implement, as well as installation of a Group Policy Client Side Extension (CSE) on targeted computers. Please see the LAPS documentation for details.

LAPS supports Windows Vista or newer workstation OSes, and Server 2003 or newer server OSes. LAPS does not support standalone computers - they must be joined to a domain.

The recommended state for this setting is: `Enabled: 15 or more.`

**Note:** Organizations that utilize 3rd-party commercial software to manage unique & complex local Administrator passwords on domain members may opt to disregard these LAPS recommendations.

#### Rationale

Due to the difficulty in managing local Administrator passwords, many organizations choose to use the same password on all workstations and/or member servers when deploying them. This poses a serious attack surface security risk because if an attacker manages to compromise one system and learn the password to its local Administrator account, then they can leverage that account to instantly gain access to all other computers that also use that password for their local Administrator account.

#### Impact

Requires the password to have a length of a minimum of 15 characters .

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft Services\AdmPwd:PasswordLength
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`, and configure the `Password Length` option to `15 or more`:

```
Computer Configuration\Policies\Administrative Templates\LAPS\Password Settings
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`AdmPwd.admx/adml`) is required - it is included with Microsoft Local Administrator Password Solution (LAPS).

#### Default Value

Not Configured

<a id="rec-18-2-6"></a>

### 18.2.6 (L1) Ensure 'Password Settings: Password Age (Days)' is set to 'Enabled: 30 or fewer' (MS only) (Scored)

*PDF pages 392-393*

> **Derived for automation** (not CIS text): Password Settings: Password Age (Days) = Enabled: 30 or fewer; HKLM\SOFTWARE\Policies\Microsoft Services\AdmPwd:PasswordAgeDays

#### Profile Applicability

  Level 1 - Member Server

#### Description

In May 2015, Microsoft released the Local Administrator Password Solution (LAPS) tool, which is free and supported software that allows an organization to automatically set randomized and unique local Administrator account passwords on domain-attached workstations and member servers. The passwords are stored in a confidential attribute of the domain computer account and can be retrieved from Active Directory by approved Sysadmins when needed.

The LAPS tool requires a small Active Directory Schema update in order to implement, as well as installation of a Group Policy Client Side Extension (CSE) on targeted computers. Please see the LAPS documentation for details.

LAPS supports Windows Vista or newer workstation OSes, and Server 2003 or newer server OSes. LAPS does not support standalone computers - they must be joined to a domain.

The recommended state for this setting is: `Enabled: 30 or fewer.`

**Note:** Organizations that utilize 3rd-party commercial software to manage unique & complex local Administrator passwords on domain members may opt to disregard these LAPS recommendations.

#### Rationale

Due to the difficulty in managing local Administrator passwords, many organizations choose to use the same password on all workstations and/or member servers when deploying them. This poses a serious attack surface security risk because if an attacker manages to compromise one system and learn the password to its local Administrator account, then they can leverage that account to instantly gain access to all other computers that also use that password for their local Administrator account.

#### Impact

Requires a maximum password age of 30 days or less.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft Services\AdmPwd:PasswordAgeDays
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`, and configure the `Password Age (Days)` option to `30 or fewer`:

```
Computer Configuration\Policies\Administrative Templates\LAPS\Password Settings
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`AdmPwd.admx/adml`) is required - it is included with Microsoft Local Administrator Password Solution (LAPS).

#### Default Value

Not Configured

## 18.3 MSS (Legacy)

This section contains recommendations for the Microsoft Solutions for Security (MSS) settings.

The Group Policy settings contained within this section are provided by the Group Policy template "`MSS-legacy.admx/adml`" that is included with Microsoft Security Compliance Manager (SCM).

<a id="rec-18-3-1"></a>

### 18.3.1 (L1) Ensure 'MSS: (AutoAdminLogon) Enable Automatic Logon (not recommended)' is set to 'Disabled' (Scored)

*PDF pages 394-395*

> **Derived for automation** (not CIS text): MSS: (AutoAdminLogon) Enable Automatic Logon (not recommended) = Disabled; HKLM\Software\Microsoft\Windows NT\CurrentVersion\Winlogon\AutoAdminLogon

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This setting is separate from the Welcome screen feature in Windows XP and Windows Vista; if that feature is disabled, this setting is not disabled. If you configure a computer for automatic logon, anyone who can physically gain access to the computer can also gain access to everything that is on the computer, including any network or networks to which the computer is connected. Also, if you enable automatic logon, the password is stored in the registry in plaintext, and the specific registry key that stores this value is remotely readable by the Authenticated Users group.

For additional information, see Microsoft Knowledge Base article 324737: How to turn on automatic logon in Windows.

The recommended state for this setting is: `Disabled`.

#### Rationale

If you configure a computer for automatic logon, anyone who can physically gain access to the computer can also gain access to everything that is on the computer, including any network or networks that the computer is connected to. Also, if you enable automatic logon, the password is stored in the registry in plaintext. The specific registry key that stores this setting is remotely readable by the Authenticated Users group. As a result, this entry is appropriate only if the computer is physically secured and if you ensure that untrusted users cannot remotely see the registry.

#### Impact

None. By default this entry is not enabled.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows NT\CurrentVersion\Winlogon\AutoAdminLogon
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\MSS (Legacy)\MSS: (AutoAdminLogon) Enable Automatic Logon (not recommended)
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`MSS-legacy.admx/adml`) is required - it is included with Microsoft Security Compliance Manager (SCM).

#### Default Value

Not defined

#### References

1. CCE-37067-6

<a id="rec-18-3-2"></a>

### 18.3.2 (L1) Ensure 'MSS: (DisableIPSourceRouting IPv6) IP source routing protection level (protects against packet spoofing)' is set to 'Enabled: Highest protection, source routing is completely disabled' (Scored)

*PDF pages 396-397*

> **Derived for automation** (not CIS text): MSS: (DisableIPSourceRouting IPv6) IP source routing protection level (protects against packet spoofing) = Enabled: Highest protection, source routing is completely disabled; HKLM\System\CurrentControlSet\Services\Tcpip6\Parameters\DisableIPSourceRouting

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

IP source routing is a mechanism that allows the sender to determine the IP route that a datagram should follow through the network.

The recommended state for this setting is: `Enabled: Highest protection, source` `routing is completely disabled`.

#### Rationale

An attacker could use source routed packets to obscure their identity and location. Source routing allows a computer that sends a packet to specify the route that the packet takes.

#### Impact

All incoming source routed packets will be dropped.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Tcpip6\Parameters\DisableIPSourceRouting
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:` `Highest protection, source routing is completely disabled`:

```
Computer Configuration\Policies\Administrative Templates\MSS (Legacy)\MSS: (DisableIPSourceRouting IPv6) IP source routing protection level (protects against packet spoofing)
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`MSS-legacy.admx/adml`) is required - it is included with Microsoft Security Compliance Manager (SCM).

#### Default Value

Not defined

#### References

1. CCE-36871-2

<a id="rec-18-3-3"></a>

### 18.3.3 (L1) Ensure 'MSS: (DisableIPSourceRouting) IP source routing protection level (protects against packet spoofing)' is set to 'Enabled: Highest protection, source routing is completely disabled' (Scored)

*PDF pages 398-399*

> **Derived for automation** (not CIS text): MSS: (DisableIPSourceRouting) IP source routing protection level (protects against packet spoofing) = Enabled: Highest protection, source routing is completely disabled; HKLM\System\CurrentControlSet\Services\Tcpip\Parameters\DisableIPSourceRouting

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

IP source routing is a mechanism that allows the sender to determine the IP route that a datagram should take through the network. It is recommended to configure this setting to Not Defined for enterprise environments and to Highest Protection for high security environments to completely disable source routing.

The recommended state for this setting is: `Enabled: Highest protection, source` `routing is completely disabled`.

#### Rationale

An attacker could use source routed packets to obscure their identity and location. Source routing allows a computer that sends a packet to specify the route that the packet takes.

#### Impact

All incoming source routed packets will be dropped.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Tcpip\Parameters\DisableIPSourceRouting
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:` `Highest protection, source routing is completely disabled`:

```
Computer Configuration\Policies\Administrative Templates\MSS (Legacy)\MSS: (DisableIPSourceRouting) IP source routing protection level (protects against packet spoofing)
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`MSS-legacy.admx/adml`) is required - it is included with Microsoft Security Compliance Manager (SCM).

#### Default Value

Not defined

#### References

1. CCE-36535-3

<a id="rec-18-3-4"></a>

### 18.3.4 (L1) Ensure 'MSS: (EnableICMPRedirect) Allow ICMP redirects to override OSPF generated routes' is set to 'Disabled' (Scored)

*PDF pages 400-401*

> **Derived for automation** (not CIS text): MSS: (EnableICMPRedirect) Allow ICMP redirects to override OSPF generated routes = Disabled; HKLM\System\CurrentControlSet\Services\Tcpip\Parameters:EnableICMPRedirect

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Internet Control Message Protocol (ICMP) redirects cause the IPv4 stack to plumb host routes. These routes override the Open Shortest Path First (OSPF) generated routes.

The recommended state for this setting is: `Disabled`.

#### Rationale

This behavior is expected. The problem is that the 10 minute time-out period for the ICMP redirect-plumbed routes temporarily creates a network situation in which traffic will no longer be routed properly for the affected host. Ignoring such ICMP redirects will limit the system's exposure to attacks that will impact its ability to participate on the network.

#### Impact

When Routing and Remote Access Service (RRAS) is configured as an autonomous system boundary router (ASBR), it does not correctly import connected interface subnet routes. Instead, this router injects host routes into the OSPF routes. However, the OSPF router cannot be used as an ASBR router, and when connected interface subnet routes are imported into OSPF the result is confusing routing tables with strange routing paths.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Tcpip\Parameters:EnableICMPRedirect
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\MSS (Legacy)\MSS: (EnableICMPRedirect) Allow ICMP redirects to override OSPF generated routes
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`MSS-legacy.admx/adml`) is required - it is included with Microsoft Security Compliance Manager (SCM).

#### Default Value

Enabled

#### References

1. CCE-37988-3

<a id="rec-18-3-5"></a>

### 18.3.5 (L2) Ensure 'MSS: (KeepAliveTime) How often keep-alive packets are sent in milliseconds' is set to 'Enabled: 300,000 or 5 minutes (recommended)' (Scored)

*PDF pages 402-403*

> **Derived for automation** (not CIS text): MSS: (KeepAliveTime) How often keep-alive packets are sent in milliseconds = Enabled: 300,000 or 5 minutes (recommended); HKLM\System\CurrentControlSet\Services\Tcpip\Parameters:KeepAliveTime

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This value controls how often TCP attempts to verify that an idle connection is still intact by sending a keep-alive packet. If the remote computer is still reachable, it acknowledges the keep-alive packet.

The recommended state for this setting is: `Enabled: 300,000 or 5 minutes` `(recommended)`.

#### Rationale

An attacker who is able to connect to network applications could establish numerous connections to cause a DoS condition.

#### Impact

Keep-alive packets are not sent by default by Windows. However, some applications may configure the TCP stack flag that requests keep-alive packets. For such configurations, you can lower this value from the default setting of two hours to five minutes to disconnect inactive sessions more quickly.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Tcpip\Parameters:KeepAliveTime
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:` `300,000 or 5 minutes (recommended)`:

```
Computer Configuration\Policies\Administrative Templates\MSS (Legacy)\MSS: (KeepAliveTime) How often keep-alive packets are sent in milliseconds
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`MSS-legacy.admx/adml`) is required - it is included with Microsoft Security Compliance Manager (SCM).

#### Default Value

Not Configured

#### References

1. CCE-36868-8

<a id="rec-18-3-6"></a>

### 18.3.6 (L1) Ensure 'MSS: (NoNameReleaseOnDemand) Allow the computer to ignore NetBIOS name release requests except from WINS servers' is set to 'Enabled' (Scored)

*PDF pages 404-405*

> **Derived for automation** (not CIS text): MSS: (NoNameReleaseOnDemand) Allow the computer to ignore NetBIOS name release requests except from WINS servers = Enabled; HKLM\System\CurrentControlSet\Services\NetBT\Parameters:nonamereleaseondemand

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

NetBIOS over TCP/IP is a network protocol that among other things provides a way to easily resolve NetBIOS names that are registered on Windows-based systems to the IP addresses that are configured on those systems. This setting determines whether the computer releases its NetBIOS name when it receives a name-release request.

The recommended state for this setting is: `Enabled`.

#### Rationale

The NetBT protocol is designed not to use authentication, and is therefore vulnerable to spoofing. Spoofing makes a transmission appear to come from a user other than the user who performed the action. A malicious user could exploit the unauthenticated nature of the protocol to send a name-conflict datagram to a target computer, which would cause the computer to relinquish its name and not respond to queries.

The result of such an attack could be to cause intermittent connectivity issues on the target computer, or even to prevent the use of Network Neighborhood, domain logons, the NET SEND command, or additional NetBIOS name resolution.

#### Impact

An attacker could send a request over the network and query a computer to release its NetBIOS name. As with any change that could affect applications, it is recommended that you test this change in a non-production environment before you change the production environment.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\NetBT\Parameters:nonamereleaseondemand
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\MSS (Legacy)\MSS: (NoNameReleaseOnDemand) Allow the computer to ignore NetBIOS name release requests except from WINS servers
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`MSS-legacy.admx/adml`) is required - it is included with Microsoft Security Compliance Manager (SCM).

#### Default Value

Not Configured

#### References

1. CCE-36879-5

<a id="rec-18-3-7"></a>

### 18.3.7 (L2) Ensure 'MSS: (PerformRouterDiscovery) Allow IRDP to detect and configure Default Gateway addresses (could lead to DoS)' is set to 'Disabled' (Scored)

*PDF pages 406-407*

> **Derived for automation** (not CIS text): MSS: (PerformRouterDiscovery) Allow IRDP to detect and configure Default Gateway addresses (could lead to DoS) = Disabled; HKLM\System\CurrentControlSet\Services\Tcpip\Parameters:PerformRouterDiscovery

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This setting is used to enable or disable the Internet Router Discovery Protocol (IRDP), which allows the system to detect and configure default gateway addresses automatically as described in RFC 1256 on a per-interface basis.

The recommended state for this setting is: `Disabled`.

#### Rationale

An attacker who has gained control of a computer on the same network segment could configure a computer on the network to impersonate a router. Other computers with IRDP enabled would then attempt to route their traffic through the already compromised computer.

#### Impact

If you disable this entry, Windows Server 2003 (which supports the IRDP) cannot automatically detect and configure default gateway addresses on the computer.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Tcpip\Parameters:PerformRouterDiscovery
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\MSS (Legacy)\MSS: (PerformRouterDiscovery) Allow IRDP to detect and configure Default Gateway addresses (could lead to DoS)
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`MSS-legacy.admx/adml`) is required - it is included with Microsoft Security Compliance Manager (SCM).

#### Default Value

Not Configured

#### References

1. CCE-38065-9

<a id="rec-18-3-8"></a>

### 18.3.8 (L1) Ensure 'MSS: (SafeDllSearchMode) Enable Safe DLL search mode (recommended)' is set to 'Enabled' (Scored)

*PDF pages 408-409*

> **Derived for automation** (not CIS text): MSS: (SafeDllSearchMode) Enable Safe DLL search mode (recommended) = Enabled; HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\SafeDllSearchMode

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

The DLL search order can be configured to search for DLLs that are requested by running processes in one of two ways:

 Search folders specified in the system path first, and then search the current working folder.  Search current working folder first, and then search the folders specified in the system path.

When enabled, the registry value is set to 1. With a setting of 1, the system first searches the folders that are specified in the system path and then searches the current working folder. When disabled the registry value is set to 0 and the system first searches the current working folder and then searches the folders that are specified in the system path.

The recommended state for this setting is: `Enabled`.

#### Rationale

If a user unknowingly executes hostile code that was packaged with additional files that include modified versions of system DLLs, the hostile code could load its own versions of those DLLs and potentially increase the type and degree of damage the code can render.

#### Impact

Applications will be forced to search for DLLs in the system path first. For applications that require unique versions of these DLLs that are included with the application, this entry could cause performance or stability problems.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Session Manager\SafeDllSearchMode
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\MSS (Legacy)\MSS: (SafeDllSearchMode) Enable Safe DLL search mode (recommended)
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`MSS-legacy.admx/adml`) is required - it is included with Microsoft Security Compliance Manager (SCM).

#### Default Value

Not defined

#### References

1. CCE-36351-5

<a id="rec-18-3-9"></a>

### 18.3.9 (L1) Ensure 'MSS: (ScreenSaverGracePeriod) The time in seconds before the screen saver grace period expires (0 recommended)' is set to 'Enabled: 5 or fewer seconds' (Scored)

*PDF pages 410-411*

> **Derived for automation** (not CIS text): MSS: (ScreenSaverGracePeriod) The time in seconds before the screen saver grace period expires (0 recommended) = Enabled: 5 or fewer seconds; HKLM\Software\Microsoft\Windows NT\CurrentVersion\Winlogon\ScreenSaverGracePeriod

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Windows includes a grace period between when the screen saver is launched and when the console is actually locked automatically when screen saver locking is enabled.

The recommended state for this setting is: `Enabled: 5 or fewer seconds`.

#### Rationale

The default grace period that is allowed for user movement before the screen saver lock takes effect is five seconds. If you leave the default grace period configuration, your computer is vulnerable to a potential attack from someone who could approach the console and attempt to log on to the computer before the lock takes effect. An entry to the registry can be made to adjust the length of the grace period.

#### Impact

Users will have to enter their passwords to resume their console sessions as soon as the screen saver activates.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows NT\CurrentVersion\Winlogon\ScreenSaverGracePeriod
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:` `5 or fewer seconds`:

```
Computer Configuration\Policies\Administrative Templates\MSS (Legacy)\MSS: (ScreenSaverGracePeriod) The time in seconds before the screen saver grace period expires (0 recommended)
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`MSS-legacy.admx/adml`) is required - it is included with Microsoft Security Compliance Manager (SCM).

#### Default Value

5 seconds

#### References

1. CCE-37993-3

<a id="rec-18-3-10"></a>

### 18.3.10 (L2) Ensure 'MSS: (TcpMaxDataRetransmissions IPv6) How many times unacknowledged data is retransmitted' is set to 'Enabled: 3' (Scored)

*PDF pages 412-413*

> **Derived for automation** (not CIS text): MSS: (TcpMaxDataRetransmissions IPv6) How many times unacknowledged data is retransmitted = Enabled: 3; HKLM\System\CurrentControlSet\Services\TCPIP6\Parameters:tcpmaxdataretransmissions

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This setting controls the number of times that TCP retransmits an individual data segment (non-connect segment) before the connection is aborted. The retransmission time-out is doubled with each successive retransmission on a connection. It is reset when responses resume. The base time-out value is dynamically determined by the measured round-trip time on the connection.

The recommended state for this setting is: `Enabled: 3`.

#### Rationale

A malicious user could exhaust a target computer's resources if it never sent any acknowledgment messages for data that was transmitted by the target computer.

#### Impact

TCP starts a retransmission timer when each outbound segment is passed to the IP. If no acknowledgment is received for the data in a given segment before the timer expires, then the segment is retransmitted up to three times.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\TCPIP6\Parameters:tcpmaxdataretransmissions
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:` `3`:

```
Computer Configuration\Policies\Administrative Templates\MSS (Legacy)\MSS:(TcpMaxDataRetransmissions IPv6) How many times unacknowledged data is retransmitted
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`MSS-legacy.admx/adml`) is required - it is included with Microsoft Security Compliance Manager (SCM).

#### Default Value

Not Configured

#### References

1. CCE-37846-3

<a id="rec-18-3-11"></a>

### 18.3.11 (L2) Ensure 'MSS: (TcpMaxDataRetransmissions) How many times unacknowledged data is retransmitted' is set to 'Enabled: 3' (Scored)

*PDF pages 414-415*

> **Derived for automation** (not CIS text): MSS: (TcpMaxDataRetransmissions) How many times unacknowledged data is retransmitted = Enabled: 3; HKLM\System\CurrentControlSet\Services\Tcpip\Parameters:tcpmaxdataretransmissions

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This setting controls the number of times that TCP retransmits an individual data segment (non-connect segment) before the connection is aborted. The retransmission time-out is doubled with each successive retransmission on a connection. It is reset when responses resume. The base time-out value is dynamically determined by the measured round-trip time on the connection.

The recommended state for this setting is: `Enabled: 3`.

#### Rationale

A malicious user could exhaust a target computer's resources if it never sent any acknowledgment messages for data that was transmitted by the target computer.

#### Impact

TCP starts a retransmission timer when each outbound segment is passed to the IP. If no acknowledgment is received for the data in a given segment before the timer expires, then the segment is retransmitted up to three times.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Tcpip\Parameters:tcpmaxdataretransmissions
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:` `3`:

```
Computer Configuration\Policies\Administrative Templates\MSS (Legacy)\MSS:(TcpMaxDataRetransmissions) How many times unacknowledged data is retransmitted
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`MSS-legacy.admx/adml`) is required - it is included with Microsoft Security Compliance Manager (SCM).

#### Default Value

Not Configured

#### References

1. CCE-36051-1

<a id="rec-18-3-12"></a>

### 18.3.12 (L1) Ensure 'MSS: (WarningLevel) Percentage threshold for the security event log at which the system will generate a warning' is set to 'Enabled: 90% or less' (Scored)

*PDF pages 416-417*

> **Derived for automation** (not CIS text): MSS: (WarningLevel) Percentage threshold for the security event log at which the system will generate a warning = Enabled: 90% or less; HKLM\SYSTEM\CurrentControlSet\Services\Eventlog\Security\WarningLevel

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This setting can generate a security audit in the Security event log when the log reaches a user-defined threshold.

**Note:** If log settings are configured to Overwrite events as needed or Overwrite events older than x days, this event will not be generated.

The recommended state for this setting is: `Enabled: 90% or less`.

#### Rationale

If the Security log reaches 90 percent of its capacity and the computer has not been configured to overwrite events as needed, more recent events will not be written to the log. If the log reaches its capacity and the computer has been configured to shut down when it can no longer record events to the Security log, the computer will shut down and will no longer be available to provide network services.

#### Impact

This setting will generate an audit event when the Security log reaches the 90 percent-full threshold unless the log is configured to overwrite events as needed.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Eventlog\Security\WarningLevel
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:` `90% or less`:

```
Computer Configuration\Policies\Administrative Templates\MSS (Legacy)\MSS: (WarningLevel) Percentage threshold for the security event log at which the system will generate a warning
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`MSS-legacy.admx/adml`) is required - it is included with Microsoft Security Compliance Manager (SCM).

#### Default Value

Not defined

#### References

1. CCE-36880-3

## 18.4 Network

This section contains recommendations for network settings.

## 18.4.1 Background Intelligent Transfer Service (BITS)

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.4.2 BranchCache

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.4.3 DirectAccess Client Experience Settings

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.4.4 DNS Client

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.4.5 Hotspot Authentication

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.4.6 Lanman Server

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.4.7 Lanman Workstation

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.4.8 Link-Layer Topology Discovery

This section contains recommendations for Link-Layer Topology Discovery settings.

<a id="rec-18-4-8-1"></a>

### 18.4.8.1 (L2) Ensure 'Turn on Mapper I/O (LLTDIO) driver' is set to 'Disabled' (Scored)

*PDF pages 419-420*

> **Derived for automation** (not CIS text): Turn on Mapper I/O (LLTDIO) driver = Disabled; HKLM\Software\Policies\Microsoft\Windows\LLTD:AllowLLTDIOOnDomain HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\LLTD:AllowLLTDIOOnPublicNet HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\LLTD:EnableLLTDIO HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\LLTD:ProhibitLLTDIOOnPrivateNet

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This policy setting changes the operational behavior of the Mapper I/O network protocol driver.

LLTDIO allows a computer to discover the topology of a network it's connected to. It also allows a computer to initiate Quality-of-Service requests such as bandwidth estimation and network health analysis.

The recommended state for this setting is: `Disabled`.

#### Rationale

To help protect from potentially discovering and connecting to unauthorized devices, We are recommending that this setting be disabled to guarantee the prevention of responding to network traffic for network topology discovery.

#### Impact

If you disable or do not configure this policy setting, the default behavior of LLTDIO will apply.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\LLTD:AllowLLTDIOOnDomain HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\LLTD:AllowLLTDIOOnPublicNet HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\LLTD:EnableLLTDIO HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\LLTD:ProhibitLLTDIOOnPrivateNet
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Network\Link-Layer Topology Discovery\Turn on Mapper I/O (LLTDIO) driver
```

#### Default Value

Not Configured.

#### References

1. CCE-38170-7

<a id="rec-18-4-8-2"></a>

### 18.4.8.2 (L2) Ensure 'Turn on Responder (RSPNDR) driver' is set to 'Disabled' (Scored)

*PDF pages 421-422*

> **Derived for automation** (not CIS text): Turn on Responder (RSPNDR) driver = Disabled; HKLM\Software\Policies\Microsoft\Windows\LLTD:AllowRspndrOnDomain HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\LLTD:AllowRspndrOnPublicNet HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\LLTD:EnableRspndr HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\LLTD:ProhibitRspndrOnPrivateNet

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This policy setting changes the operational behavior of the Responder network protocol driver.

The Responder allows a computer to participate in Link Layer Topology Discovery requests so that it can be discovered and located on the network. It also allows a computer to participate in Quality-of-Service activities such as bandwidth estimation and network health analysis.

The recommended state for this setting is: `Disabled`.

#### Rationale

To help protect from potentially discovering and connecting to unauthorized devices, We are recommending that this setting be disabled to guarantee the prevention of responding to network traffic for network topology discovery.

#### Impact

If you disable or do not configure this policy setting, the default behavior of RSPNDR will apply.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\LLTD:AllowRspndrOnDomain HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\LLTD:AllowRspndrOnPublicNet HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\LLTD:EnableRspndr HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\LLTD:ProhibitRspndrOnPrivateNet
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Network\Link-Layer Topology Discovery\Turn on Responder (RSPNDR) driver
```

#### Default Value

Not Configured.

#### References

1. CCE-37959-4

## 18.4.9 Microsoft Peer-to-Peer Networking Services

This section contains recommendations for Microsoft Peer-to-Peer Networking Services settings.

## 18.4.9.1 Peer Name Resolution Protocol

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

<a id="rec-18-4-9-2"></a>

### 18.4.9.2 (L2) Ensure 'Turn off Microsoft Peer-to-Peer Networking Services' is set to 'Enabled' (Scored)

*PDF pages 423-424*

> **Derived for automation** (not CIS text): Turn off Microsoft Peer-to-Peer Networking Services = Enabled; HKLM\Software\Policies\Microsoft\Peernet:Disabled

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

The Peer Name Resolution Protocol (PNRP) allows for distributed resolution of a name to an IPV6 address and port number. The protocol operates in the context of clouds. A cloud is a set of peer computers that can communicate with each other by using the same IPv6 scope.

Peer-to-Peer protocols allow for applications in the areas of RTC, collaboration, content distribution and distributed processing.

The recommended state for this setting is: `Enabled`.

#### Rationale

This setting enhances the security of the environment and reduces the overall risk exposure related to peer-to-peer networking.

#### Impact

If you enable this setting, peer-to-peer protocols will be turned off.

If you disable this setting or do not configure it, the peer-to-peer protocols will be turned on.

This setting turns off Microsoft Peer-to-Peer Networking Services in its entirety, and will cause all dependent applications to stop working.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Peernet:Disabled
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Network\Microsoft Peer-to-Peer Networking Services\Turn off Microsoft Peer-to-Peer Networking Services
```

#### Default Value

The default setting is do not configure which is the same as disabled.

#### References

1. CCE-37699-6

## 18.4.10 Network Connections

This section contains recommendations for Network Connections settings.

## 18.4.10.1 Windows Firewall

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

<a id="rec-18-4-10-2"></a>

### 18.4.10.2 (L1) Ensure 'Prohibit installation and configuration of Network Bridge on your DNS domain network' is set to 'Enabled' (Scored)

*PDF pages 425-426*

> **Derived for automation** (not CIS text): Prohibit installation and configuration of Network Bridge on your DNS domain network = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\Network Connections:NC_AllowNetBridge_NLA

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

You can use this procedure to enable or disable the user's ability to install and configure a network bridge.

The recommended state for this setting is: `Enabled`.

#### Rationale

Allowing users to create a network bridge increases the risk and attack surface from the bridged network.

#### Impact

The Network Bridge setting, if enabled, allows users to create a Layer 2 Media Access Control (MAC) bridge, enabling them to connect two or more physical network segments together. A network bridge thus allows a computer that has connections to two different networks to share data between those networks.

In an enterprise environment, where there is a need to control network traffic to only authorized paths, you can disable the Network Bridge setting on a computer. If you disable Network Bridge on a computer, users cannot create or configure a network bridge. Membership in the local Administrators group, or equivalent, is the minimum required to complete this procedure.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\Network Connections:NC_AllowNetBridge_NLA
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Network\Network Connections\Prohibit installation and configuration of Network Bridge on your DNS domain network
```

#### Default Value

By default, this setting is not configured.

#### References

1. CCE-38002-2

<a id="rec-18-4-10-3"></a>

### 18.4.10.3 (L1) Ensure 'Require domain users to elevate when setting a network's location' is set to 'Enabled' (Scored)

*PDF pages 427-428*

> **Derived for automation** (not CIS text): Require domain users to elevate when setting a network's location = Enabled; HKLM\Software\Policies\Microsoft\Windows\Network Connections:NC_StdDomainUserSetLocation

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting determines whether to require domain users to elevate when setting a network's location.

The recommended state for this setting is: `Enabled`.

#### Rationale

Allowing regular users to set a network location increases the risk and attack surface.

#### Impact

If you enable this policy setting domain users must elevate when setting a network's location. If you disable or do not configure this policy setting domain users can set a network's location without elevating.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\Network Connections:NC_StdDomainUserSetLocation
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Network\Network Connections\Require domain users to elevate when setting a network's location
```

#### Default Value

By default, this setting is not configured.

#### References

1. CCE-38188-9

## 18.4.11 Network Connectivity Status Indicator

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.4.12 Network Isolation

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.4.13 Network Provider

This section contains recommendations for Network Provider settings.

The Group Policy settings contained within this section are provided by the Group Policy template "`NetworkProvider.admx/adml`" that is included with MS15-011 / KB3000483 and the Microsoft Windows 10 Administrative Templates.

<a id="rec-18-4-13-1"></a>

### 18.4.13.1 (L1) Ensure 'Hardened UNC Paths' is set to 'Enabled, with "Require Mutual Authentication" and "Require Integrity" set for all NETLOGON and SYSVOL shares' (Scored)

*PDF pages 429-431*

> **Derived for automation** (not CIS text): Hardened UNC Paths = Enabled, with "Require Mutual Authentication" and "Require Integrity" set for all NETLOGON and SYSVOL shares; HKLM\SOFTWARE\Policies\Microsoft\Windows\NetworkProvider\HardenedPaths:\\*\NETLOGON HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\NetworkProvider\HardenedPaths:\\*\SYSVOL

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting configures secure access to UNC paths.

The recommended state for this setting is: `Enabled, with "Require Mutual`

```
Authentication" and "Require Integrity" set for all NETLOGON and SYSVOL
```

`shares`.

**Note:** If the environment exclusively contains Windows 8.0 / Server 2012 or higher systems, then the "`Privacy`" setting may (optionally) also be set to enable SMB encryption. However, using SMB encryption will render the targeted share paths completely inaccessible by older OSes, so only use this additional option with caution and thorough testing.

#### Rationale

In February 2015, Microsoft released a new control mechanism to mitigate a security risk in Group Policy as part of MS15-011 / MSKB 3000483. This mechanism requires both the installation of the new security update and also the deployment of specific group policy settings to all computers on the domain from Vista/Server 2008 or higher (the associated security patch to enable this feature was not released for Server 2003). A new group policy template (`NetworkProvider.admx/adml`) was also provided with the security update.

Once the new GPO template is in place, the following are the minimum requirements to remediate the Group Policy security risk:

```
\\*\NETLOGON RequireMutualAuthentication=1, RequireIntegrity=1
\\*\SYSVOL RequireMutualAuthentication=1, RequireIntegrity=1
```

**Note:** A reboot may be required after the setting is applied to a client machine to access the above paths.

Additional guidance on the deployment of this security setting is available from the Microsoft Premier Field Engineering (PFE) Platforms TechNet Blog here: Guidance on Deployment of MS15-011 and MS15-014.

#### Impact

If you enable this policy, Windows only allows access to the specified UNC paths after fulfilling additional security requirements.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry locations:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\NetworkProvider\HardenedPaths:\\*\NETLOGON HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\NetworkProvider\HardenedPaths:\\*\SYSVOL
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled` with the following paths configured, at a minimum:

```
\\*\NETLOGON RequireMutualAuthentication=1, RequireIntegrity=1
```

```
\\*\SYSVOL RequireMutualAuthentication=1, RequireIntegrity=1
```

```
Computer Configuration\Policies\Administrative Templates\Network\Network Provider\Hardened UNC Paths
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`NetworkProvider.admx/adml`) is required - it is included with KB3000483 or with the Microsoft Windows 10 Administrative Templates.

#### Default Value

Not Configured

## 18.4.14 Offline Files

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.4.15 QoS Packet Scheduler

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.4.16 SNMP

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.4.17 SSL Configuration Settings

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.4.18 TCPIP Settings

This section contains TCP/IP configuration settings.

## 18.4.18.1 IPv6 Transition Technologies

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.4.18.2 Parameters

This section contains TCP/IP parameter configuration settings.

<a id="rec-18-4-18-2-1"></a>

### 18.4.18.2.1 (L2) Disable IPv6 (Ensure TCPIP6 Parameter 'DisabledComponents' is set to '0xff (255)') (Scored)

*PDF pages 432-433*

> **Derived for automation** (not CIS text): DisabledComponents = 0xff (255); HKLM\SYSTEM\CurrentControlSet\Services\TCPIP6\Parameters:DisabledComponents

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

Internet Protocol version 6 (IPv6) is a set of protocols that computers use to exchange information over the Internet and over home and business networks. IPv6 allows for many more IP addresses to be assigned than IPv4 did. Older networking, hosts and operating systems may not support IPv6 natively.

The recommended state for this setting is: `DisabledComponents - 0xff (255)`

#### Rationale

Since the vast majority of private corporate networks have no need to utilize IPv6 (because they have access to private IPv4 addressing), disabling IPv6 components reduces a possible attack surface that is also harder to monitor the traffic on. As a result, we recommend configuring IPv6 to a Disabled state when it is not needed.

#### Impact

Connectivity to other systems using IPv6 will no longer operate, and software that depends on IPv6 will cease to function. Examples of Microsoft applications that may use IPv6 include: Remote Assistance, HomeGroup, DirectAccess, Windows Mail.

This registry change is documented in Microsoft Knowledge Base article 929852: How to disable IPv6 or its components in Windows.

**Note:** This registry change does not take effect until the next reboot.

#### Audit

Navigate to the Registry path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration, set the following Registry value to `0xff` `(255) (DWORD)`:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\TCPIP6\Parameters:DisabledComponents
```

**Note:** Although Microsoft does not provide an ADMX template to configure this registry value, a custom .ADM template (`Disable-IPv6-Components-KB929852.adm`) is provided in the CIS Benchmark Remediation Kit to facilitate its configuration. Be aware though that simply turning off the group policy setting in the .ADM template will not "undo" the change once applied. Instead, the opposite setting must be applied to change the registry value to the opposite state.

#### Default Value

Not Configured

## 18.4.19 Windows Connect Now

This section contains recommendations for Windows Connect Now settings.

<a id="rec-18-4-19-1"></a>

### 18.4.19.1 (L2) Ensure 'Configuration of wireless settings using Windows Connect Now' is set to 'Disabled' (Scored)

*PDF pages 434-435*

> **Derived for automation** (not CIS text): Configuration of wireless settings using Windows Connect Now = Disabled; HKLM\Software\Policies\Microsoft\Windows\WCN\Registrars:EnableRegistrars HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WCN\Registrars:DisableUPnPRegistrar HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WCN\Registrars:DisableInBand802DOT11Registrar HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WCN\Registrars:DisableFlashConfigRegistrar HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WCN\Registrars:DisableWPDRegistrar

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This policy setting allows the configuration of wireless settings using Windows Connect Now (WCN). The WCN Registrar enables the discovery and configuration of devices over Ethernet (UPnP) over In-band 802.11 Wi-Fi through the Windows Portable Device API (WPD) and via USB Flash drives. Additional options are available to allow discovery and configuration over a specific medium.

The recommended state for this setting is: `Disabled`.

#### Rationale

This setting enhances the security of the environment and reduces the overall risk exposure related to user configuration of wireless settings.

#### Impact

If you enable this policy setting additional choices are available to turn off the operations over a specific medium. If you disable this policy setting operations are disabled over all media. If you do not configure this policy setting operations are enabled over all media.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WCN\Registrars:EnableRegistrars HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WCN\Registrars:DisableUPnPRegistrar HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WCN\Registrars:DisableInBand802DOT11Registrar HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WCN\Registrars:DisableFlashConfigRegistrar HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WCN\Registrars:DisableWPDRegistrar
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled:`

```
Computer Configuration\Policies\Administrative Templates\Network\Windows Connect Now\Configuration of wireless settings using Windows Connect Now
```

#### Default Value

The default for this policy setting allows operations over all media.

#### References

1. CCE-37481-9

<a id="rec-18-4-19-2"></a>

### 18.4.19.2 (L2) Ensure 'Prohibit access of the Windows Connect Now wizards' is set to 'Enabled' (Scored)

*PDF pages 436-437*

> **Derived for automation** (not CIS text): Prohibit access of the Windows Connect Now wizards = Enabled; HKLM\Software\Policies\Microsoft\Windows\WCN\UI:DisableWcnUi

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This policy setting prohibits access to Windows Connect Now (WCN) wizards.

The recommended state for this setting is: `Enabled`.

#### Rationale

Allowing standard users to access the Windows Connect Now wizard increases the risk and attack surface.

#### Impact

If you enable this policy setting the wizards are turned off and users have no access to any of the wizard tasks. All the configuration related tasks including "Set up a wireless router or access point" and "Add a wireless device" are disabled. If you disable or do not configure this policy setting users can access the wizard tasks including "Set up a wireless router or access point" and "Add a wireless device."

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WCN\UI:DisableWcnUi
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Network\Network\Windows Connect Now\Prohibit access of the Windows Connect Now wizards
```

#### Default Value

The default for this policy setting allows users to access all WCN wizards.

#### References

1. CCE-36109-7

## 18.4.20 Windows Connection Manager

This section contains recommendations for Windows Connection Manager settings.

<a id="rec-18-4-20-1"></a>

### 18.4.20.1 (L1) Ensure 'Minimize the number of simultaneous connections to the Internet or a Windows Domain' is set to 'Enabled' (Scored)

*PDF pages 438-439*

> **Derived for automation** (not CIS text): Minimize the number of simultaneous connections to the Internet or a Windows Domain = Enabled; HKLM\Software\Policies\Microsoft\Windows\WcmSvc\GroupPolicy:fMinimizeConnections

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting prevents computers from establishing multiple simultaneous connections to either the Internet or to a Windows domain.

The recommended state for this setting is: `Enabled`.

#### Rationale

Blocking simultaneous connections can help prevent a user unknowingly allowing network traffic to flow between the Internet and the corporate network.

#### Impact

If this policy setting is enabled, when the computer has at least one active connection to the Internet, a new automatic connection attempt to the Internet is blocked. When the computer has at least one active connection to a Windows domain, a new automatic connection to the same Windows domain is also blocked. Additional manual connection attempts by users to the Internet or to a Windows domain are not blocked by this policy setting.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WcmSvc\GroupPolicy:fMinimizeConnections
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Network\Windows Connection Manager\Minimize the number of simultaneous connections to the Internet or a Windows Domain
```

#### Default Value

Not Configured

#### References

1. CCE-38338-0

<a id="rec-18-4-20-2"></a>

### 18.4.20.2 (L2) Ensure 'Prohibit connection to non-domain networks when connected to domain authenticated network' is set to 'Enabled' (MS only) (Scored)

*PDF pages 440-441*

> **Derived for automation** (not CIS text): Prohibit connection to non-domain networks when connected to domain authenticated network = Enabled; HKLM\Software\Policies\Microsoft\Windows\WcmSvc\GroupPolicy:fBlockNonDomain

#### Profile Applicability

  Level 2 - Member Server

#### Description

This policy setting prevents computers from connecting to both a domain based network and a non-domain based network at the same time.

The recommended state for this setting is: `Enabled`.

#### Rationale

The potential concern is that a user would unknowingly allow network traffic to flow between the insecure public network and the managed corporate network.

#### Impact

If this policy setting is enabled, the computer responds to automatic and manual network connection attempts based on the following circumstances:

- Automatic connection attempts

- When the computer is already connected to a domain based network, all automatic connection attempts to non-domain networks are blocked.

- When the computer is already connected to a non-domain based network, automatic connection attempts to domain based networks are blocked.

- Manual connection attempts

- When the computer is already connected to either a non-domain based network or a domain based network over media other than Ethernet, and a user attempts to create a manual connection to an additional network in violation of this policy setting, the existing network connection is disconnected and the manual connection is allowed.

- When the computer is already connected to either a non-domain based network or a domain based network over Ethernet, and a user attempts to create a manual connection to an additional network in violation of this policy setting, the existing Ethernet connection is maintained and the manual connection attempt is blocked.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WcmSvc\GroupPolicy:fBlockNonDomain
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Network\Windows Connection Manager\Prohibit connection to non-domain networks when connected to domain authenticated network
```

#### Default Value

Not Configured. If this policy setting is not configured or is disabled, computers are allowed to connect simultaneously to both domain and non-domain networks.

#### References

1. CCE-37627-7

## 18.5 Printers

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.6 SCM: Pass the Hash Mitigations

This section contains recommendations for mitigating Pass-the-Hash attacks.

The Group Policy settings contained within this section are provided by the Group Policy template "`PtH.admx/adml`" that is included with Microsoft Security Compliance Manager (SCM).

<a id="rec-18-6-1"></a>

### 18.6.1 (L1) Ensure 'Apply UAC restrictions to local accounts on network logons' is set to 'Enabled' (MS only) (Scored)

*PDF pages 442-443*

> **Derived for automation** (not CIS text): Apply UAC restrictions to local accounts on network logons = Enabled; HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System\LocalAccountTokenFilterPolicy

#### Profile Applicability

  Level 1 - Member Server

#### Description

This setting controls whether local accounts can be used for remote administration via network logon (e.g., NET USE, connecting to C$, etc.). Local accounts are at high risk for credential theft when the same account and password is configured on multiple systems. Enabling this policy significantly reduces that risk.

**Enabled:** Applies UAC token-filtering to local accounts on network logons. Membership in powerful group such as Administrators is disabled and powerful privileges are removed from the resulting access token. This configures the `LocalAccountTokenFilterPolicy` registry value to `0`. This is the default behavior for Windows.

**Disabled:** Allows local accounts to have full administrative rights when authenticating via network logon, by configuring the `LocalAccountTokenFilterPolicy` registry value to `1`.

For more information about local accounts and credential theft, review the "Mitigating Pass-the-Hash (PtH) Attacks and Other Credential Theft Techniques" documents.

For more information about `LocalAccountTokenFilterPolicy`, see Microsoft Knowledge Base article 951016: Description of User Account Control and remote restrictions in Windows Vista.

The recommended state for this setting is: `Enabled`.

#### Rationale

Local accounts are at high risk for credential theft when the same account and password is configured on multiple systems. Ensuring this policy is Enabled significantly reduces that risk.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System\LocalAccountTokenFilterPolicy
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\SCM: Pass the Hash Mitigations\Apply UAC restrictions to local accounts on network logons
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`PtH.admx/adml`) is required - it is included with Microsoft Security Compliance Manager (SCM).

#### Default Value

Enabled

#### References

1. CCE-37069-2

<a id="rec-18-6-2"></a>

### 18.6.2 (L1) Ensure 'WDigest Authentication' is set to 'Disabled' (Scored)

*PDF pages 444-445*

> **Derived for automation** (not CIS text): WDigest Authentication = Disabled; HKLM\SYSTEM\CurrentControlSet\Control\SecurityProviders\WDigest\UseLogonCredential

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

When WDigest authentication is enabled, Lsass.exe retains a copy of the user's plaintext password in memory, where it can be at risk of theft. If this setting is not configured, WDigest authentication is disabled in Windows 8.1 and in Windows Server 2012 R2; it is enabled by default in earlier versions of Windows and Windows Server.

For more information about local accounts and credential theft, review the "Mitigating Pass-the-Hash (PtH) Attacks and Other Credential Theft Techniques" documents.

For more information about `UseLogonCredential`, see Microsoft Knowledge Base article 2871997: Microsoft Security Advisory Update to improve credentials protection and management May 13, 2014.

The recommended state for this setting is: `Disabled`.

#### Rationale

Preventing the plaintext storage of credentials in memory may reduce opportunity for credential theft.

#### Impact

None - this is the default behavior for Windows 8.1 and Server 2012 R2.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\SecurityProviders\WDigest\UseLogonCredential
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\SCM: Pass the Hash Mitigations\WDigest Authentication (disabling may require KB2871997)
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`PtH.admx/adml`) is required - it is included with Microsoft Security Compliance Manager (SCM).

#### References

1. CCE-38444-6

## 18.7 Start Menu and Taskbar

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8 System

This section contains recommendations for System settings.

## 18.8.1 Access-Denied Assistance

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.2 Audit Process Creation

This section contains settings related to auditing of process creation events.

<a id="rec-18-8-2-1"></a>

### 18.8.2.1 (L1) Ensure 'Include command line in process creation events' is set to 'Disabled' (Scored)

*PDF pages 446-447*

> **Derived for automation** (not CIS text): Include command line in process creation events = Disabled; HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System\Audit:ProcessCreationIncludeCmdLine_Enabled

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting determines what information is logged in security audit events when a new process has been created.

The recommended state for this setting is: `Disabled`.

#### Rationale

When this policy setting is enabled, any user who has read access to the security events can read the command-line arguments for any successfully created process. Command-line arguments may contain sensitive or private information such as passwords or user data.

#### Impact

If you disable or do not configure this policy setting, the process's command line information will not be included in Audit Process Creation events.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System\Audit:ProcessCreationIncludeCmdLine_Enabled
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\System\Audit Process Creation\Include command line in process creation events
```

#### Default Value

Not Configured.

#### References

1. CCE-36925-6

## 18.8.3 Credentials Delegation

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.4 Device Guard

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`deviceguard.admx/adml`" that is included with the Microsoft Windows 10 Administrative Templates.

## 18.8.5 Device Installation

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.6 Device Redirection

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`DeviceRedirection.admx/adml`" that is included with the Microsoft Windows 7/2008R2, 8/2012, 8.1/2012R2 and Windows 10 Administrative Templates.

## 18.8.7 Disk NV Cache

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.8 Disk Quotas

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.9 Distributed COM

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.10 Driver Installation

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.11 Early Launch Antimalware

This section contains recommendations for configuring boot-start driver initialization settings.

<a id="rec-18-8-11-1"></a>

### 18.8.11.1 (L1) Ensure 'Boot-Start Driver Initialization Policy' is set to 'Enabled: Good, unknown and bad but critical' (Scored)

*PDF pages 449-450*

> **Derived for automation** (not CIS text): Boot-Start Driver Initialization Policy = Enabled: Good, unknown and bad but critical; HKLM\System\CurrentControlSet\Policies\EarlyLaunch\DriverLoadPolicy

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting allows you to specify which boot-start drivers are initialized based on a classification determined by an Early Launch Antimalware boot-start driver. The Early Launch Antimalware boot-start driver can return the following classifications for each boot-start driver:

 `Good`: The driver has been signed and has not been tampered with.  `Bad`: The driver has been identified as malware. It is recommended that you do not allow known bad drivers to be initialized.  `Bad, but required for boot`: The driver has been identified as malware, but the computer cannot successfully boot without loading this driver.  `Unknown`: This driver has not been attested to by your malware detection application and has not been classified by the Early Launch Antimalware boot-start driver.

If you enable this policy setting you will be able to choose which boot-start drivers to initialize the next time the computer is started.

If you disable or do not configure this policy setting, the boot start drivers determined to be Good, Unknown or Bad but Boot Critical are initialized and the initialization of drivers determined to be Bad is skipped.

If your malware detection application does not include an Early Launch Antimalware boot-start driver or if your Early Launch Antimalware boot-start driver has been disabled, this setting has no effect and all boot-start drivers are initialized.

The recommended state for this setting is: `Enabled: Good, unknown and bad but` `critical`.

#### Rationale

This policy setting helps reduce the impact of malware that has already infected your system.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Policies\EarlyLaunch\DriverLoadPolicy
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:`

```
Good, unknown and bad but critical:
```

```
Computer Configuration\Policies\Administrative Templates\System\Early Launch Antimalware\Boot-Start Driver Initialization Policy
```

#### Default Value

Not configured

#### References

1. CCE-37912-3

## 18.8.12 Enhanced Storage Access

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`EnhancedStorage.admx/adml`" that is included with the Microsoft Windows 7/2008R2, 8/2012, 8.1/2012R2 and Windows 10 Administrative Templates.

## 18.8.13 File Classification Infrastructure

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.14 File Share Shadow Copy Agent

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`FileServerVSSAgent.admx/adml`" that is included with the Microsoft Windows 8/2012, 8.1/2012R2 and Windows 10 Administrative Templates.

## 18.8.15 File Share Shadow Copy Provider

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.16 Filesystem

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.17 Folder Redirection

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.18 Group Policy

This section contains recommendations for configuring group policy-related settings.

## 18.8.18.1 Logging and tracing

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

<a id="rec-18-8-18-2"></a>

### 18.8.18.2 (L1) Ensure 'Configure registry policy processing: Do not apply during periodic background processing' is set to 'Enabled: FALSE' (Scored)

*PDF pages 452-453*

> **Derived for automation** (not CIS text): Configure registry policy processing: Do not apply during periodic background processing = Enabled: FALSE; HKLM\Software\Policies\Microsoft\Windows\Group Policy\{35378EAC-683F-11D2-A89A-00C04FBBCFA2}\NoBackgroundPolicy

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

The "Do not apply during periodic background processing" option prevents the system from updating affected policies in the background while the computer is in use. When background updates are disabled, policy changes will not take effect until the next user logon or system restart.

The recommended state for this setting is: `Enabled: FALSE` (unchecked).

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

To establish the recommended configuration via GP, set the following UI path to `Enabled`, then set the `Do not apply during periodic background processing` option to `FALSE` (unchecked):

```
Computer Configuration\Policies\Administrative Templates\System\Group Policy\Configure registry policy processing
```

#### Default Value

Not configured

#### References

1. CCE-36169-1

<a id="rec-18-8-18-3"></a>

### 18.8.18.3 (L1) Ensure 'Configure registry policy processing: Process even if the Group Policy objects have not changed' is set to 'Enabled: TRUE' (Scored)

*PDF pages 454-455*

> **Derived for automation** (not CIS text): Configure registry policy processing: Process even if the Group Policy objects have not changed = Enabled: TRUE; HKLM\Software\Policies\Microsoft\Windows\Group Policy\{35378EAC-683F-11D2-A89A-00C04FBBCFA2}\NoGPOListChanges

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

The "Process even if the Group Policy objects have not changed" option updates and reapplies policies even if the policies have not changed.

The recommended state for this setting is: `Enabled: TRUE` (checked).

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

To establish the recommended configuration via GP, set the following UI path to `Enabled`, then set the `Process even if the Group Policy objects have not changed` option to `TRUE` (checked):

```
Computer Configuration\Policies\Administrative Templates\System\Group Policy\Configure registry policy processing
```

#### References

1. CCE-36169-1

<a id="rec-18-8-18-4"></a>

### 18.8.18.4 (L1) Ensure 'Turn off background refresh of Group Policy' is set to 'Disabled' (Scored)

*PDF pages 456-457*

> **Derived for automation** (not CIS text): Turn off background refresh of Group Policy = Disabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System:DisableBkGndGroupPolicy

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting prevents Group Policy from being updated while the computer is in use. This policy setting applies to Group Policy for computers, users and domain controllers.

The recommended state for this setting is: `Disabled`.

#### Rationale

Setting this option to false (unchecked) will ensure that group policy changes take effect more quickly, as compared to waiting until the next user logon or system restart.

#### Impact

None - this is the default behavior.

If you enable this policy setting the system waits until the current user logs off the system before updating the computer and user settings. If you disable or do not configure this policy setting updates can be applied while users are working.

The frequency of updates is determined by the "Set Group Policy refresh interval for computers" and "Set Group Policy refresh interval for users" policy settings.

**Note:** If you make changes to this policy setting you must restart your computer for it to take effect.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is in effect when the following registry location does not exist:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System:DisableBkGndGroupPolicy
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled:`

```
Computer Configuration\Policies\Administrative Templates\System\Group Policy\Turn off background refresh of Group Policy
```

#### Default Value

The default value is Not Configured which is equivalent to Disabled.

#### References

1. CCE-37712-7

## 18.8.19 Internet Communication Management

This section contains recommendations related to Internet Communication Management.

## 18.8.19.1 Internet Communication settings

This section contains recommendations related to Internet Communication settings.

<a id="rec-18-8-19-1-1"></a>

### 18.8.19.1.1 (L2) Ensure 'Turn off access to the Store' is set to 'Enabled' (Scored)

*PDF pages 458-459*

> **Derived for automation** (not CIS text): Turn off access to the Store = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\Explorer:NoUseStoreOpenWith

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This policy setting specifies whether to use the Store service for finding an application to open a file with an unhandled file type or protocol association. When a user opens a file type or protocol that is not associated with any applications on the computer, the user is given the choice to select a local application or use the Store service to find an application.

The recommended state for this setting is: `Enabled.`

#### Rationale

The Store service is a retail outlet built into Windows, primarily for consumer use. In an enterprise environment the IT department should be managing the installation of all applications to reduce the risk of the installation of vulnerable software.

#### Impact

If you enable this policy setting, the "Look for an app in the Store" item in the Open With dialog is removed.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\Explorer:NoUseStoreOpenWith
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:`

```
Computer Configuration\Policies\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off access to the Store
```

#### Default Value

Not Configured.

#### References

1. CCE-37904-0

<a id="rec-18-8-19-1-2"></a>

### 18.8.19.1.2 (L2) Ensure 'Turn off downloading of print drivers over HTTP' is set to 'Enabled' (Scored)

*PDF pages 460-461*

> **Derived for automation** (not CIS text): Turn off downloading of print drivers over HTTP = Enabled; HKLM\Software\Policies\Microsoft\Windows NT\Printers\DisableWebPnPDownload

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This policy setting controls whether the computer can download print driver packages over HTTP. To set up HTTP printing, printer drivers that are not available in the standard operating system installation might need to be downloaded over HTTP.

The recommended state for this setting is: `Enabled`.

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

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off downloading of print drivers over HTTP
```

#### Default Value

Not configured

#### References

1. CCE-36625-2

<a id="rec-18-8-19-1-3"></a>

### 18.8.19.1.3 (L2) Ensure 'Turn off handwriting personalization data sharing' is set to 'Enabled' (Scored)

*PDF pages 462-463*

> **Derived for automation** (not CIS text): Turn off handwriting personalization data sharing = Enabled; HKLM\Software\Policies\Microsoft\Windows\TabletPC:PreventHandwritingDataSharing

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This setting turns off data sharing from the handwriting recognition personalization tool.

The handwriting recognition personalization tool enables Tablet PC users to adapt handwriting recognition to their own writing style by providing writing samples. The tool can optionally share user writing samples with Microsoft to improve handwriting recognition in future versions of Windows. The tool generates reports and transmits them to Microsoft over a secure connection.

The recommended state for this setting is: `Enabled`.

#### Rationale

A person's handwriting is Personally Identifiable Information (PII), especially when it comes to your signature. As such, it is unacceptable in many environments to automatically upload PII to a website without explicit approval by the user.

#### Impact

If you enable this policy, Tablet PC users cannot choose to share writing samples from the handwriting recognition personalization tool with Microsoft.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\TabletPC:PreventHandwritingDataSharing
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:`

```
Computer Configuration\Policies\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off handwriting personalization data sharing
```

**Note:** This Group Policy setting is provided by the Group Policy template "`ShapeCollector.admx/adml`" that is included with the Microsoft Windows 7/2008R2, 8/2012, 8.1/2012R2 and Windows 10 Administrative Templates.

#### Default Value

Not Configured. If you do not configure this policy, Tablet PC users can choose whether or not they want to share their writing samples from the handwriting recognition personalization tool with Microsoft.

#### References

1. CCE-37911-5

<a id="rec-18-8-19-1-4"></a>

### 18.8.19.1.4 (L2) Ensure 'Turn off handwriting recognition error reporting' is set to 'Enabled' (Scored)

*PDF pages 464-465*

> **Derived for automation** (not CIS text): Turn off handwriting recognition error reporting = Enabled; HKLM\Software\Policies\Microsoft\Windows\HandwritingErrorReports:PreventHandwritingErrorReports

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

Turns off the handwriting recognition error reporting tool.

The handwriting recognition error reporting tool enables users to report errors encountered in Tablet PC Input Panel. The tool generates error reports and transmits them to Microsoft over a secure connection. Microsoft uses these error reports to improve handwriting recognition in future versions of Windows.

The recommended state for this setting is: `Enabled`.

#### Rationale

A person's handwriting is Personally Identifiable Information (PII), especially when it comes to your signature. As such, it is unacceptable in many environments to automatically upload PII to a website without explicit approval by the user.

#### Impact

If you enable this policy, users cannot start the handwriting recognition error reporting tool or send error reports to Microsoft.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\HandwritingErrorReports:PreventHandwritingErrorReports
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off handwriting recognition error reporting
```

#### Default Value

Not Configured. If you do not configure this policy Tablet PC users can report handwriting recognition errors to Microsoft.

#### References

1. CCE-36203-8

<a id="rec-18-8-19-1-5"></a>

### 18.8.19.1.5 (L2) Ensure 'Turn off Internet Connection Wizard if URL connection is referring to Microsoft.com' is set to 'Enabled' (Scored)

*PDF pages 466-467*

> **Derived for automation** (not CIS text): Turn off Internet Connection Wizard if URL connection is referring to Microsoft.com = Enabled; HKLM\Software\Policies\Microsoft\Windows\Internet Connection Wizard:ExitOnMSICW

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This policy setting specifies whether the Internet Connection Wizard can connect to Microsoft to download a list of Internet Service Providers (ISPs).

The recommended state for this setting is: `Enabled`.

#### Rationale

In an Enterprise environment we want to lower the risk of a user unknowingly exposing sensitive data.

#### Impact

If you enable this policy setting, the "Choose a list of Internet Service Providers" path in the Internet Connection Wizard causes the wizard to exit. This prevents users from retrieving the list of ISPs, which resides on Microsoft servers.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\Internet Connection Wizard:ExitOnMSICW
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off Internet Connection Wizard if URL connection is referring to Microsoft.com
```

#### Default Value

Not Configured. If you disable or do not configure this policy setting, users can connect to Microsoft to download a list of ISPs for their area.

#### References

1. CCE-37163-3

<a id="rec-18-8-19-1-6"></a>

### 18.8.19.1.6 (L2) Ensure 'Turn off Internet download for Web publishing and online ordering wizards' is set to 'Enabled' (Scored)

*PDF pages 468-469*

> **Derived for automation** (not CIS text): Turn off Internet download for Web publishing and online ordering wizards = Enabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer\NoWebServices

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This policy setting controls whether Windows will download a list of providers for the Web publishing and online ordering wizards.

The recommended state for this setting is: `Enabled`.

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

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off Internet download for Web publishing and online ordering wizards
```

#### Default Value

Not configured

#### References

1. CCE-36096-6

<a id="rec-18-8-19-1-7"></a>

### 18.8.19.1.7 (L2) Ensure 'Turn off printing over HTTP' is set to 'Enabled' (Scored)

*PDF pages 470-471*

> **Derived for automation** (not CIS text): Turn off printing over HTTP = Enabled; HKLM\Software\Policies\Microsoft\Windows NT\Printers\DisableHTTPPrinting

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This policy setting allows you to disable the client computer's ability to print over HTTP, which allows the computer to print to printers on the intranet as well as the Internet.

The recommended state for this setting is: `Enabled`.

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

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off printing over HTTP
```

#### Default Value

Not configured

#### References

1. CCE-36920-7

<a id="rec-18-8-19-1-8"></a>

### 18.8.19.1.8 (L2) Ensure 'Turn off Registration if URL connection is referring to Microsoft.com' is set to 'Enabled' (Scored)

*PDF pages 472-473*

> **Derived for automation** (not CIS text): Turn off Registration if URL connection is referring to Microsoft.com = Enabled; HKLM\Software\Policies\Microsoft\Windows\Registration Wizard Control:NoRegistration

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This policy setting specifies whether the Windows Registration Wizard connects to Microsoft.com for online registration.

The recommended state for this setting is: `Enabled`.

#### Rationale

Users in a corporate environment should not be registering their own copies of Windows, providing their own PII in the process.

#### Impact

If you enable this policy setting, it blocks users from connecting to Microsoft.com for online registration and users cannot register their copy of Windows online.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\Registration Wizard Control:NoRegistration
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off Registration if URL connection is referring to Microsoft.com
```

#### Default Value

Not Configured. If you disable or do not configure this policy setting, users can connect to Microsoft.com to complete the online Windows Registration.

#### References

1. CCE-36352-3

<a id="rec-18-8-19-1-9"></a>

### 18.8.19.1.9 (L2) Ensure 'Turn off Search Companion content file updates' is set to 'Enabled' (Scored)

*PDF pages 474-475*

> **Derived for automation** (not CIS text): Turn off Search Companion content file updates = Enabled; HKLM\Software\Policies\Microsoft\SearchCompanion\DisableContentFileUpdates

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This policy setting specifies whether Search Companion should automatically download content updates during local and Internet searches.

The recommended state for this setting is: `Enabled`.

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

To establish the recommended configuration via GP, set the following UI path to `Enabled:`

```
Computer Configuration\Policies\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off Search Companion content file updates
```

#### Default Value

Not configured

#### References

1. CCE-36884-5

<a id="rec-18-8-19-1-10"></a>

### 18.8.19.1.10 (L2) Ensure 'Turn off the "Order Prints" picture task' is set to 'Enabled' (Scored)

*PDF pages 476-477*

> **Derived for automation** (not CIS text): Turn off the "Order Prints" picture task = Enabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer:NoOnlinePrintsWizard

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This policy setting specifies whether the "Order Prints Online" task is available from Picture Tasks in Windows folders.

The Order Prints Online Wizard is used to download a list of providers and allow users to order prints online.

The recommended state for this setting is: `Enabled`.

#### Rationale

In an Enterprise environment we want to lower the risk of a user unknowingly exposing sensitive data.

#### Impact

If you enable this policy setting, the task "Order Prints Online" is removed from Picture Tasks in File Explorer folders.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer:NoOnlinePrintsWizard
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off the "Order Prints" picture task
```

#### Default Value

Not Configured. If you disable or do not configure this policy setting, the task is displayed.

#### References

1. CCE-38275-4

<a id="rec-18-8-19-1-11"></a>

### 18.8.19.1.11 (L2) Ensure 'Turn off the "Publish to Web" task for files and folders' is set to 'Enabled' (Scored)

*PDF pages 478-479*

> **Derived for automation** (not CIS text): Turn off the "Publish to Web" task for files and folders = Enabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer\NoPublishingWizard

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This policy setting specifies whether the tasks Publish this file to the Web, Publish this folder to the Web, and Publish the selected items to the Web are available from File and Folder Tasks in Windows folders.

The recommended state for this setting is: `Enabled`.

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

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off the "Publish to Web" task for files and folders
```

#### Default Value

Not configured

#### References

1. CCE-37090-8

<a id="rec-18-8-19-1-12"></a>

### 18.8.19.1.12 (L2) Ensure 'Turn off the Windows Messenger Customer Experience Improvement Program' is set to 'Enabled' (Scored)

*PDF pages 480-481*

> **Derived for automation** (not CIS text): Turn off the Windows Messenger Customer Experience Improvement Program = Enabled; HKLM\Software\Policies\Microsoft\Messenger\Client\CEIP

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This policy setting specifies whether Windows Messenger can collect anonymous information about how the Windows Messenger software and service is used.

The recommended state for this setting is: `Enabled`.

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

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off the Windows Messenger Customer Experience Improvement Program
```

#### Default Value

Not configured

#### References

1. CCE-36628-6

<a id="rec-18-8-19-1-13"></a>

### 18.8.19.1.13 (L2) Ensure 'Turn off Windows Customer Experience Improvement Program' is set to 'Enabled' (Scored)

*PDF pages 482-483*

> **Derived for automation** (not CIS text): Turn off Windows Customer Experience Improvement Program = Enabled; HKLM\Software\Policies\Microsoft\SQMClient\Windows:CEIPEnable

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This policy setting specifies whether Windows Messenger can collect anonymous information about how the Windows Messenger software and service is used.

The recommended state for this setting is: `Enabled`.

#### Rationale

Large enterprise environments may not want to have information collected from managed client computers.

#### Impact

Microsoft uses information collected through the Customer Experience Improvement Program to detect software flaws so that they can be corrected more quickly, enabling this setting will reduce the amount of data Microsoft is able to gather for this purpose.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\SQMClient\Windows:CEIPEnable
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off Windows Customer Experience Improvement Program
```

#### Default Value

Not Configured If you do not configure this policy setting, users have the choice to opt in and allow information to be collected.

#### References

1. CCE-36174-1

<a id="rec-18-8-19-1-14"></a>

### 18.8.19.1.14 (L2) Ensure 'Turn off Windows Error Reporting' is set to 'Enabled' (Scored)

*PDF pages 484-485*

> **Derived for automation** (not CIS text): Turn off Windows Error Reporting = Enabled; HKLM\Software\Policies\Microsoft\Windows\Windows Error Reporting:Disabled

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This policy setting controls whether or not errors are reported to Microsoft.

Error Reporting is used to report information about a system or application that has failed or has stopped responding and is used to improve the quality of the product.

The recommended state for this setting is: `Enabled`.

#### Rationale

If a Windows Error occurs in a secure, managed corporate environment, the error should be reported directly to IT staff for troubleshooting and remediation. There is no benefit to the corporation to report these errors directly to Microsoft, and there is some risk of unknowingly exposing sensitive data as part of the error.

#### Impact

If you enable this policy setting, users are not given the option to report errors.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\Windows Error Reporting:Disabled
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off Windows Error Reporting
```

#### Default Value

Not Configured. If you disable or do not configure this policy setting, the errors may be reported to Microsoft via the Internet or to a corporate file share.

#### References

1. CCE-35964-6

## 18.8.20 iSCSI

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.21 KDC

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.22 Kerberos

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.23 Locale Services

This section contains recommendations for Locale Services settings.

<a id="rec-18-8-23-1"></a>

### 18.8.23.1 (L2) Ensure 'Disallow copying of user input methods to the system account for sign-in' is set to 'Enabled' (Scored)

*PDF pages 486-487*

> **Derived for automation** (not CIS text): Disallow copying of user input methods to the system account for sign-in = Enabled; HKLM\Software\Policies\Microsoft\Control Panel\International:BlockUserInputMethodsForSignIn

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This policy prevents automatic copying of user input methods to the system account for use on the sign-in screen. The user is restricted to the set of input methods that are enabled in the system account.

The recommended state for this setting is: `Enabled`.

#### Rationale

This is a way to increase the security of the system account.

#### Impact

If the policy is Enabled, then the user will get input methods enabled for the system account on the sign-in page.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Control Panel\International:BlockUserInputMethodsForSignIn
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\System\Locale Services\Disallow copying of user input methods to the system account for sign-in
```

#### Default Value

Not Configured. If the policy is Disabled or Not Configured, then the user will be able to use input methods enabled for their user account on the sign-in page.

#### References

1. CCE-36343-2

## 18.8.24 Logon

This section contains recommendations related to the logon process and lock screen.

<a id="rec-18-8-24-1"></a>

### 18.8.24.1 (L1) Ensure 'Do not display network selection UI' is set to 'Enabled' (Scored)

*PDF pages 488-489*

> **Derived for automation** (not CIS text): Do not display network selection UI = Enabled; HKLM\Software\Policies\Microsoft\Windows\System\DontDisplayNetworkSelectionUI

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting allows you to control whether anyone can interact with available networks UI on the logon screen.

The recommended state for this setting is: `Enabled`.

#### Rationale

An unauthorized user could disconnect the PC from the network or can connect the PC to other available networks without signing into Windows.

#### Impact

If you enable this policy setting, the PC's network connectivity state cannot be changed without signing into Windows.

If you disable or don't configure this policy setting, any user can disconnect the PC from the network or can connect the PC to other available networks without signing into Windows.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\System\DontDisplayNetworkSelectionUI
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\System\Logon\Do not display network selection UI
```

#### References

1. CCE-38353-9

<a id="rec-18-8-24-2"></a>

### 18.8.24.2 (L1) Ensure 'Do not enumerate connected users on domain- joined computers' is set to 'Enabled' (Scored)

*PDF pages 490-491*

> **Derived for automation** (not CIS text): Do not enumerate connected users on domain- joined computers = Enabled; HKLM\Software\Policies\Microsoft\Windows\System\DontEnumerateConnectedUsers

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting prevents connected users from being enumerated on domain-joined computers.

If you enable this policy setting, the Logon UI will not enumerate any connected users on domain-joined computers.

If you disable or do not configure this policy setting, connected users will be enumerated on domain-joined computers.

The recommended state for this setting is: `Enabled`.

#### Rationale

A malicious user could use this feature to gather account names of other users, that information could then be used in conjunction with other types of attacks such as guessing passwords or social engineering. The value of this countermeasure is small because a user with domain credentials could gather the same account information using other methods.

#### Impact

The Logon UI will not enumerate any connected users on domain-joined computers.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\System\DontEnumerateConnectedUsers
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\System\Logon\Do not enumerate connected users on domain-joined computers
```

#### Default Value

Not configured

#### References

1. CCE-37838-0

<a id="rec-18-8-24-3"></a>

### 18.8.24.3 (L1) Ensure 'Enumerate local users on domain-joined computers' is set to 'Disabled' (Scored)

*PDF pages 492-493*

> **Derived for automation** (not CIS text): Enumerate local users on domain-joined computers = Disabled; HKLM\Software\Policies\Microsoft\Windows\System\EnumerateLocalUsers

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting allows local users to be enumerated on domain-joined computers.

If you enable this policy setting, Logon UI will enumerate all local users on domain-joined computers.

If you disable or do not configure this policy setting, the Logon UI will not enumerate local users on domain-joined computers.

The recommended state for this setting is: `Disabled`.

#### Rationale

A malicious user could use this feature to gather account names of other users, that information could then be used in conjunction with other types of attacks such as guessing passwords or social engineering. The value of this countermeasure is small because a user with domain credentials could gather the same account information using other methods.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\System\EnumerateLocalUsers
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\System\Logon\Enumerate local users on domain-joined computers
```

#### Default Value

Not configured

#### References

1. CCE-35894-5

<a id="rec-18-8-24-4"></a>

### 18.8.24.4 (L1) Ensure 'Turn off app notifications on the lock screen' is set to 'Enabled' (Scored)

*PDF pages 494-495*

> **Derived for automation** (not CIS text): Turn off app notifications on the lock screen = Enabled; HKLM\Software\Policies\Microsoft\Windows\System:DisableLockScreenAppNotifications

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting allows you to prevent app notifications from appearing on the lock screen.

If you enable this policy setting, no app notifications are displayed on the lock screen.

If you disable or do not configure this policy setting, users can choose which apps display notifications on the lock screen.

The recommended state for this setting is: `Enabled`.

#### Rationale

App notifications might display sensitive business or personal data.

#### Impact

If you enable this policy setting, no app notifications are displayed on the lock screen.

If you disable or do not configure this policy setting, users can choose which apps display notifications on the lock screen.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\System:DisableLockScreenAppNotifications
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\System\Logon\Turn off app notifications on the lock screen
```

#### Default Value

Not configured

#### References

1. CCE-35893-7

<a id="rec-18-8-24-5"></a>

### 18.8.24.5 (L1) Ensure 'Turn on convenience PIN sign-in' is set to 'Disabled' (Scored)

*PDF pages 496-497*

> **Derived for automation** (not CIS text): Turn on convenience PIN sign-in = Disabled; HKLM\Software\Policies\Microsoft\Windows\System\AllowDomainPINLogon

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting allows you to control whether a domain user can sign in using a convenience PIN. In Windows 10, convenience PIN was replaced with Passport, which has stronger security properties. To configure Passport for domain users, use the policies under Computer configuration\Administrative Templates\Windows Components\Microsoft Passport for Work.

If you enable this policy setting, a domain user can set up and sign in with a convenience PIN.

If you disable or don't configure this policy setting, a domain user can't set up and use a convenience PIN.

Note that the user's domain password will be cached in the system vault when using this feature.

The recommended state for this setting is: `Disabled`.

#### Rationale

A PIN is created from a much smaller selection of characters than a password, so in most cases a PIN will be much less robust than a password.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\System\AllowDomainPINLogon
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\System\Logon\Turn on convenience PIN sign-in
```

**Note:** In older Microsoft Windows Administrative Templates, this setting was simply named "Turn on PIN sign-in", but it was renamed as of the Windows 10 Release 1511 Administrative Templates.

#### Default Value

Not configured

#### References

1. CCE-37528-7

## 18.8.25 Mitigation Options

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.26 Net Logon

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.27 Performance Control Panel

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`PerfCenterCPL.admx/adml`" that is included with the Microsoft Windows Vista, 2008, 7/2008R2 & 2012 Administrative Templates.

## 18.8.28 Power Management

This section contains recommendations for Power Management settings.

## 18.8.28.1 Button Settings

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.28.2 Hard Disk Settings

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.28.3 Notification Settings

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.28.4 Sleep Settings

This section contains recommendations related to Power Management Sleep mode.

<a id="rec-18-8-28-4-1"></a>

### 18.8.28.4.1 (L2) Ensure 'Require a password when a computer wakes (on battery)' is set to 'Enabled' (Scored)

*PDF pages 498-499*

> **Derived for automation** (not CIS text): Require a password when a computer wakes (on battery) = Enabled; HKLM\Software\Policies\Microsoft\Power\PowerSettings\0e796bdb-100d-47d6-a2d5-f7d2daa51f51\DCSettingIndex

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

Specifies whether or not the user is prompted for a password when the system resumes from sleep.

The recommended state for this setting is: `Enabled`.

#### Rationale

Enabling this setting ensures that anyone who wakes an unattended computer from sleep state will have to provide logon credentials before they can access the system.

#### Impact

If you enable this policy, or if it is not configured, the user is prompted for a password when the system resumes from sleep.

If you disable this policy, the user is not prompted for a password when the system resumes from sleep.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Power\PowerSettings\0e796bdb-100d-47d6-a2d5-f7d2daa51f51\DCSettingIndex
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\System\Power Management\Sleep Settings\Require a password when a computer wakes (on battery)
```

#### Default Value

Not configured

#### References

1. CCE-36881-1

<a id="rec-18-8-28-4-2"></a>

### 18.8.28.4.2 (L2) Ensure 'Require a password when a computer wakes (plugged in)' is set to 'Enabled' (Scored)

*PDF pages 500-501*

> **Derived for automation** (not CIS text): Require a password when a computer wakes (plugged in) = Enabled; HKLM\Software\Policies\Microsoft\Power\PowerSettings\0e796bdb-100d-47d6-a2d5-f7d2daa51f51\ACSettingIndex

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

Specifies whether or not the user is prompted for a password when the system resumes from sleep.

The recommended state for this setting is: `Enabled`.

#### Rationale

Enabling this setting ensures that anyone who wakes an unattended computer from sleep state will have to provide logon credentials before they can access the system.

#### Impact

If you enable this policy, or if it is not configured, the user is prompted for a password when the system resumes from sleep.

If you disable this policy, the user is not prompted for a password when the system resumes from sleep.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Power\PowerSettings\0e796bdb-100d-47d6-a2d5-f7d2daa51f51\ACSettingIndex
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\System\Power Management\Sleep Settings\Require a password when a computer wakes (plugged in)
```

#### Default Value

Not configured

#### References

1. CCE-37066-8

## 18.8.29 Recovery

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.30 Remote Assistance

This section contains recommendations related to Remote Assistance.

<a id="rec-18-8-30-1"></a>

### 18.8.30.1 (L1) Ensure 'Configure Offer Remote Assistance' is set to 'Disabled' (Scored)

*PDF pages 502-504*

> **Derived for automation** (not CIS text): Configure Offer Remote Assistance = Disabled; HKLM\Software\policies\Microsoft\Windows NT\Terminal Services\fAllowUnsolicited

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting allows you to turn on or turn off Offer (Unsolicited) Remote Assistance on this computer.

If you enable this policy setting, users on this computer can get help from their corporate technical support staff using Offer (Unsolicited) Remote Assistance.

If you disable this policy setting, users on this computer cannot get help from their corporate technical support staff using Offer (Unsolicited) Remote Assistance.

If you do not configure this policy setting, users on this computer cannot get help from their corporate technical support staff using Offer (Unsolicited) Remote Assistance.

If you enable this policy setting, you have two ways to allow helpers to provide Remote Assistance: "Allow helpers to only view the computer" or "Allow helpers to remotely control the computer." When you configure this policy setting, you also specify the list of users or user groups that are allowed to offer remote assistance.

To configure the list of helpers, click "Show." In the window that opens, you can enter the names of the helpers. Add each user or group one by one. When you enter the name of the helper user or user groups, use the following format: <Domain Name>\<User Name> or <Domain Name>\<Group Name>

If you enable this policy setting, you should also enable firewall exceptions to allow Remote Assistance communications. The firewall exceptions required for Offer (Unsolicited) Remote Assistance depend on the version of Windows you are running:

Windows Vista and later: Enable the Remote Assistance exception for the domain profile. The exception must contain: Port 135:TCP %WINDIR%\System32\msra.exe %WINDIR%\System32\raserver.exe

Windows XP with Service Pack 2 (SP2) and Windows XP Professional x64 Edition with Service Pack 1 (SP1): Port 135:TCP %WINDIR%\PCHealth\HelpCtr\Binaries\Helpsvc.exe %WINDIR%\PCHealth\HelpCtr\Binaries\Helpctr.exe %WINDIR%\System32\Sessmgr.exe

For computers running Windows Server 2003 with Service Pack 1 (SP1) Port 135:TCP %WINDIR%\PCHealth\HelpCtr\Binaries\Helpsvc.exe %WINDIR%\PCHealth\HelpCtr\Binaries\Helpctr.exe Allow Remote Desktop Exception

The recommended state for this setting is: `Disabled`.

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

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\System\Remote Assistance\Configure Offer Remote Assistance
```

#### Default Value

Not configured

#### References

1. CCE-36388-7

<a id="rec-18-8-30-2"></a>

### 18.8.30.2 (L1) Ensure 'Configure Solicited Remote Assistance' is set to 'Disabled' (Scored)

*PDF pages 505-506*

> **Derived for automation** (not CIS text): Configure Solicited Remote Assistance = Disabled; HKLM\Software\policies\Microsoft\Windows NT\Terminal Services\fAllowToGetHelp

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting allows you to turn on or turn off Solicited (Ask for) Remote Assistance on this computer.

If you enable this policy setting, users on this computer can use email or file transfer to ask someone for help. Also, users can use instant messaging programs to allow connections to this computer, and you can configure additional Remote Assistance settings.

If you disable this policy setting, users on this computer cannot use email or file transfer to ask someone for help. Also, users cannot use instant messaging programs to allow connections to this computer.

If you do not configure this policy setting, users can turn on or turn off Solicited (Ask for) Remote Assistance themselves in System Properties in Control Panel. Users can also configure Remote Assistance settings.

If you enable this policy setting, you have two ways to allow helpers to provide Remote Assistance: "Allow helpers to only view the computer" or "Allow helpers to remotely control the computer."

The "Maximum ticket time" policy setting sets a limit on the amount of time that a Remote Assistance invitation created by using email or file transfer can remain open.

The "Select the method for sending email invitations" setting specifies which email standard to use to send Remote Assistance invitations. Depending on your email program, you can use either the Mailto standard (the invitation recipient connects through an Internet link) or the SMAPI (Simple MAPI) standard (the invitation is attached to your email message). This policy setting is not available in Windows Vista since SMAPI is the only method supported.

If you enable this policy setting you should also enable appropriate firewall exceptions to allow Remote Assistance communications.

The recommended state for this setting is: `Disabled`.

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

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\System\Remote Assistance\Configure Solicited Remote Assistance
```

#### Default Value

Not configured

#### References

1. CCE-37281-3

## 18.8.31 Remote Procedure Call

This section contains recommendations related to Remote Procedure Call.

<a id="rec-18-8-31-1"></a>

### 18.8.31.1 (L1) Ensure 'Enable RPC Endpoint Mapper Client Authentication' is set to 'Enabled' (MS only) (Scored)

*PDF pages 507-508*

> **Derived for automation** (not CIS text): Enable RPC Endpoint Mapper Client Authentication = Enabled; HKLM\Software\Policies\Microsoft\Windows NT\Rpc\EnableAuthEpResolution

#### Profile Applicability

  Level 1 - Member Server

#### Description

This policy setting controls whether RPC clients authenticate with the Endpoint Mapper Service when the call they are making contains authentication information. The Endpoint Mapper Service on computers running Windows NT4 (all service packs) cannot process authentication information supplied in this manner. This policy setting can cause a specific issue with 1-way forest trusts if it is applied to the trusting domain DCs (see Microsoft KB3073942), so we do not recommend applying it to domain controllers.

If you disable this policy setting, RPC clients will not authenticate to the Endpoint Mapper Service, but they will be able to communicate with the Endpoint Mapper Service on Windows NT4 Server.

If you enable this policy setting, RPC clients will authenticate to the Endpoint Mapper Service for calls that contain authentication information. Clients making such calls will not be able to communicate with the Windows NT4 Server Endpoint Mapper Service.

If you do not configure this policy setting, it remains disabled. RPC clients will not authenticate to the Endpoint Mapper Service, but they will be able to communicate with the Windows NT4 Server Endpoint Mapper Service.

**Note:** This policy will not be applied until the system is rebooted.

The recommended state for this setting is: `Enabled`.

#### Rationale

Anonymous access to RPC services could result in accidental disclosure of information to unauthenticated users.

#### Impact

RPC clients will authenticate to the Endpoint Mapper Service for calls that contain authentication information. Clients making such calls will not be able to communicate with the Windows NT4 Server Endpoint Mapper Service.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows NT\Rpc\EnableAuthEpResolution
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\System\Remote Procedure Call\Enable RPC Endpoint Mapper Client Authentication
```

#### Default Value

Not configured

#### References

1. CCE-37346-4

<a id="rec-18-8-31-2"></a>

### 18.8.31.2 (L2) Ensure 'Restrict Unauthenticated RPC clients' is set to 'Enabled: Authenticated' (MS only) (Scored)

*PDF pages 509-510*

> **Derived for automation** (not CIS text): Restrict Unauthenticated RPC clients = Enabled: Authenticated; HKLM\Software\Policies\Microsoft\Windows NT\Rpc\RestrictRemoteClients

#### Profile Applicability

  Level 2 - Member Server

#### Description

This policy setting controls how the RPC server runtime handles unauthenticated RPC clients connecting to RPC servers.

This policy setting impacts all RPC applications. In a domain environment this policy setting should be used with caution as it can impact a wide range of functionality including group policy processing itself. Reverting a change to this policy setting can require manual intervention on each affected machine. **This policy setting should never be applied to a** **domain controller.**

If you disable this policy setting, the RPC server runtime uses the value of "Authenticated" on Windows Client, and the value of "None" on Windows Server versions that support this policy setting.

If you do not configure this policy setting, it remains disabled. The RPC server runtime will behave as though it was enabled with the value of "Authenticated" used for Windows Client and the value of "None" used for Server SKUs that support this policy setting.

If you enable this policy setting, it directs the RPC server runtime to restrict unauthenticated RPC clients connecting to RPC servers running on a machine. A client will be considered an authenticated client if it uses a named pipe to communicate with the server or if it uses RPC Security. RPC Interfaces that have specifically requested to be accessible by unauthenticated clients may be exempt from this restriction, depending on the selected value for this policy setting.

-- "**None**" allows all RPC clients to connect to RPC Servers running on the machine on which the policy setting is applied. -- "**Authenticated**" allows only authenticated RPC Clients (per the definition above) to connect to RPC Servers running on the machine on which the policy setting is applied. Exemptions are granted to interfaces that have requested them. -- "**Authenticated without exceptions**" allows only authenticated RPC Clients (per the definition above) to connect to RPC Servers running on the machine on which the policy setting is applied. No exceptions are allowed. **This value has the potential to cause** **serious problems and is not recommended.**

**Note:** This policy setting will not be applied until the system is rebooted.

The recommended state for this setting is: `Enabled: Authenticated`.

#### Rationale

Unauthenticated RPC communication can create a security vulnerability.

#### Impact

Only authenticated RPC Clients will be allowed to connect to RPC Servers running on the machine on which the policy setting is applied. Exemptions are granted to interfaces that have requested them.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows NT\Rpc\RestrictRemoteClients
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:` `Authenticated`:

```
Computer Configuration\Policies\Administrative Templates\System\Remote Procedure Call\Restrict Unauthenticated RPC clients
```

#### Default Value

Not configured

#### References

1. CCE-36559-3

## 18.8.32 Removable Storage Access

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.33 Scripts

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.34 Server Manager

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.35 Shutdown

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.36 Shutdown Options

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.37 System Restore

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.38 Troubleshooting and Diagnostics

This section contains recommendations related to Troubleshooting and Diagnostics.

## 18.8.38.1 Application Compatibility Diagnostics

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.38.2 Corrupted File Recovery

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.38.3 Disk Diagnostic

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.38.4 Fault Tolerant Heap

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.38.5 Microsoft Support Diagnostic Tool

This section contains recommendations related to the Microsoft Support Diagnostic Tool.

<a id="rec-18-8-38-5-1"></a>

### 18.8.38.5.1 (L2) Ensure 'Microsoft Support Diagnostic Tool: Turn on MSDT interactive communication with support provider' is set to 'Disabled' (Scored)

*PDF pages 513-514*

> **Derived for automation** (not CIS text): Microsoft Support Diagnostic Tool: Turn on MSDT interactive communication with support provider = Disabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\ScriptedDiagnosticsProvider\Policy:DisableQueryRemoteServer

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This policy setting configures Microsoft Support Diagnostic Tool (MSDT) interactive communication with the support provider. MSDT gathers diagnostic data for analysis by support professionals.

The recommended state for this setting is: `Disabled`.

#### Rationale

Due to privacy concerns, data should never be sent to any 3rd party since this data could contain sensitive information.

#### Impact

If you disable this policy setting, MSDT cannot run in support mode, and no data can be collected or sent to the support provider.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\ScriptedDiagnosticsProvider\Policy:DisableQueryRemoteServer
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\System\Troubleshooting and Diagnostics\Microsoft Support Diagnostic Tool\Microsoft Support Diagnostic Tool: Turn on MSDT interactive communication with support provider
```

#### Default Value

Not Configured

#### References

1. CCE-38161-6

## 18.8.38.6 MSI Corrupted File Recovery

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.38.7 Scheduled Maintenance

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`sdiagschd.admx/adml`" that is included with the Microsoft Windows 7/2008R2, 8/2012, 8.1/2012R2 and Windows 10 Administrative Templates.

## 18.8.38.8 Scripted Diagnostics

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.38.9 Windows Boot Performance Diagnostics

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.38.10 Windows Memory Leak Diagnosis

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.38.11 Windows Performance PerfTrack

This section contains recommendations related to Windows Performance PerfTrack.

<a id="rec-18-8-38-11-1"></a>

### 18.8.38.11.1 (L2) Ensure 'Enable/Disable PerfTrack' is set to 'Disabled' (Scored)

*PDF pages 515-516*

> **Derived for automation** (not CIS text): Enable/Disable PerfTrack = Disabled; HKLM\Software\Policies\Microsoft\Windows\WDI\{9c5a40da-b965-4fc3-8781-88dd50a6299d}:ScenarioExecutionEnabled

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This policy setting specifies whether to enable or disable tracking of responsiveness events.

The recommended state for this setting is: `Disabled`.

#### Rationale

When enabled the aggregated data of a given event will be transmitted to Microsoft. The option exists to restrict this feature for a specific user, set the consent level, and designate specific programs for which error reports could be sent. However, centrally restricting the ability to execute PerfTrack to limit the potential for unauthorized or undesired usage, data leakage, or unintentional communications is highly recommended.

#### Impact

If you disable this policy setting, responsiveness events are not processed.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WDI\{9c5a40da-b965-4fc3-8781-88dd50a6299d}:ScenarioExecutionEnabled
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled:`

```
Computer Configuration\Policies\Administrative Templates\System\Troubleshooting and Diagnostics\Windows Performance PerfTrack\Enable/Disable PerfTrack
```

#### Default Value

If you do not configure this policy setting, the DPS will enable Windows Performance PerfTrack by default.

#### References

1. CCE-36648-4

## 18.8.39 Trusted Platform Module Services

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.40 User Profiles

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.41 Windows File Protection

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.42 Windows HotStart

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`HotStart.admx/adml`" that is included with the Microsoft Windows Vista, 2008, 7/2008R2 & 8/2012 Administrative Templates.

## 18.8.43 Windows Time Service

This section contains recommendations related to the Windows Time Service.

## 18.8.43.1 Time Providers

This section contains recommendations related to Time Providers.

<a id="rec-18-8-43-1-1"></a>

### 18.8.43.1.1 (L2) Ensure 'Enable Windows NTP Client' is set to 'Enabled' (Scored)

*PDF pages 517-518*

> **Derived for automation** (not CIS text): Enable Windows NTP Client = Enabled; HKLM\SOFTWARE\Policies\Microsoft\W32Time\TimeProviders\NtpClient:Enabled

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This policy setting specifies whether the Windows NTP Client is enabled. Enabling the Windows NTP Client allows your computer to synchronize its computer clock with other NTP servers. You might want to disable this service if you decide to use a third-party time provider.

The recommended state for this setting is: `Enabled`.

#### Rationale

A reliable and accurate account of time is important for a number of services and security requirements, including but not limited to distributed applications, authentication services, multi-user databases and logging services. The use of an NTP client (with secure operation) establishes functional accuracy and is a focal point when reviewing security relevant events

#### Impact

If you enable this policy setting, you can set the local computer clock to synchronize time with NTP servers.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\W32Time\TimeProviders\NtpClient:Enabled
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:`

```
Computer Configuration\Policies\Administrative Templates\System\Windows Time Service\Time Providers\Enable Windows NTP Client
```

#### Default Value

Not Configured. The local computer clock does not synchronize time with NTP servers.

#### References

1. CCE-37843-0

<a id="rec-18-8-43-1-2"></a>

### 18.8.43.1.2 (L2) Ensure 'Enable Windows NTP Server' is set to 'Disabled' (MS only) (Scored)

*PDF pages 519-519*

> **Derived for automation** (not CIS text): Enable Windows NTP Server = Disabled; HKLM\SOFTWARE\Policies\Microsoft\W32Time\TimeProviders\NtpServer:Enabled

#### Profile Applicability

  Level 2 - Member Server

#### Description

This policy setting allows you to specify whether the Windows NTP Server is enabled.

The recommended state for this setting is: `Disabled`.

#### Rationale

The configuration of proper time synchronization is critically important in a corporate environment both due to the sensitivity of Kerberos authentication timestamps and also to ensure accurate security logging.

#### Impact

If you disable or do not configure this policy setting, your computer cannot service NTP requests from other computers.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\W32Time\TimeProviders\NtpServer:Enabled
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\System\Windows Time Service\Time Providers\Enable Windows NTP Server
```

#### Default Value

Not Configured

#### References

1. CCE-37319-1

## 18.9 Windows Components

This section contains recommendations for Windows Component settings.

## 18.9.1 Active Directory Federation Services

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`adfs.admx/adml`" that is included with the Microsoft Windows Vista, 2008, 7/2008R2 & 8/2012 Administrative Templates.

## 18.9.2 ActiveX Installer Service

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.3 Add features to Windows 8 / 8.1 / 10

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`WindowsAnytimeUpgrade.admx/adml`" that is included with the Microsoft Windows 8/2012, 8.1/2012R2 and Windows 10 Administrative Templates.

## 18.9.4 App Package Deployment

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.5 App Privacy

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.6 App runtime

This section contains recommendations for App runtime settings.

<a id="rec-18-9-6-1"></a>

### 18.9.6.1 (L1) Ensure 'Allow Microsoft accounts to be optional' is set to 'Enabled' (Scored)

*PDF pages 521-522*

> **Derived for automation** (not CIS text): Allow Microsoft accounts to be optional = Enabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System:MSAOptional

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting lets you control whether Microsoft accounts are optional for Windows Store apps that require an account to sign in. This policy only affects Windows Store apps that support it. If you enable this policy setting, Windows Store apps that typically require a Microsoft account to sign in will allow users to sign in with an enterprise account instead. If you disable or do not configure this policy setting, users will need to sign in with a Microsoft account.

The recommended state for this setting is: `Enabled`.

#### Rationale

Enabling this setting allows an organization to use their enterprise user accounts instead of using their Microsoft accounts when accessing Windows store apps. This provides the organization with greater control over relevant credentials. Microsoft accounts cannot be centrally managed and as such enterprise credential security policies cannot be applied to them, which could put any information accessed by using Microsoft accounts at risk.

#### Impact

Windows Store apps that typically require a Microsoft account to sign in will allow users to sign in with an enterprise account instead.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System:MSAOptional
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\App runtime\Allow Microsoft accounts to be optional
```

#### References

1. CCE-38354-7

## 18.9.7 Application Compatibility

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.8 AutoPlay Policies

This section contains recommendations for AutoPlay policies.

<a id="rec-18-9-8-1"></a>

### 18.9.8.1 (L1) Ensure 'Disallow Autoplay for non-volume devices' is set to 'Enabled' (Scored)

*PDF pages 523-524*

> **Derived for automation** (not CIS text): Disallow Autoplay for non-volume devices = Enabled; HKLM\Software\Policies\Microsoft\Windows\Explorer:NoAutoplayfornonVolume

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting disallows AutoPlay for MTP devices like cameras or phones.

The recommended state for this setting is: `Enabled`.

#### Rationale

An attacker could use this feature to launch a program to damage a client computer or data on the computer.

#### Impact

If you enable this policy setting, AutoPlay is not allowed for MTP devices like cameras or phones.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\Explorer:NoAutoplayfornonVolume
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\AutoPlay Policies\Disallow Autoplay for non-volume devices
```

#### Default Value

Not Configured. If you disable or do not configure this policy setting, AutoPlay is enabled for non-volume devices.

#### References

1. CCE-37636-8

<a id="rec-18-9-8-2"></a>

### 18.9.8.2 (L1) Ensure 'Set the default behavior for AutoRun' is set to 'Enabled: Do not execute any autorun commands' (Scored)

*PDF pages 525-526*

> **Derived for automation** (not CIS text): Set the default behavior for AutoRun = Enabled: Do not execute any autorun commands; HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\Explorer:NoAutorun

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting sets the default behavior for Autorun commands. Autorun commands are generally stored in autorun.inf files. They often launch the installation program or other routines.

The recommended state for this setting is: `Enabled: Do not execute any autorun` `commands`.

#### Rationale

Prior to Windows Vista, when media containing an autorun command is inserted, the system will automatically execute the program without user intervention. This creates a major security concern as code may be executed without user's knowledge. The default behavior starting with Windows Vista is to prompt the user whether autorun command is to be run. The autorun command is represented as a handler in the Autoplay dialog.

#### Impact

If you enable this policy setting, an Administrator can change the default Windows Vista or later behavior for autorun to:

a) Completely disable autorun commands, or

b) Revert back to pre-Windows Vista behavior of automatically executing the autorun command.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\Explorer:NoAutorun
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:` `Do not execute any autorun commands`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\AutoPlay Policies\Set the default behavior for AutoRun
```

#### Default Value

Not Configured

#### References

1. CCE-38217-6

<a id="rec-18-9-8-3"></a>

### 18.9.8.3 (L1) Ensure 'Turn off Autoplay' is set to 'Enabled: All drives' (Scored)

*PDF pages 527-528*

> **Derived for automation** (not CIS text): Turn off Autoplay = Enabled: All drives; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer\NoDriveTypeAutoRun

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Autoplay starts to read from a drive as soon as you insert media in the drive, which causes the setup file for programs or audio media to start immediately. An attacker could use this feature to launch a program to damage the computer or data on the computer. You can enable the Turn off Autoplay setting to disable the Autoplay feature. Autoplay is disabled by default on some removable drive types, such as floppy disk and network drives, but not on CD-ROM drives.

**Note:** You cannot use this policy setting to enable Autoplay on computer drives in which it is disabled by default, such as floppy disk and network drives.

The recommended state for this setting is: `Enabled: All drives`.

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

To establish the recommended configuration via GP, set the following UI path to `Enabled:` `All drives`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\AutoPlay Policies\Turn off Autoplay
```

#### Default Value

Not configured

#### References

1. CCE-36875-3

## 18.9.9 Backup

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`WindowsBackup.admx/adml`" that is included with the Microsoft Windows Vista, 2008, 7/2008R2, 8/2012 and 8.1/2012R2 Administrative Templates, or the Group Policy template "`UserDataBackup.admx/adml`" included with the Microsoft Windows 10 Administrative Templates.

## 18.9.10 Biometrics

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.11 BitLocker Drive Encryption

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.12 Cloud Content

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.13 Credential User Interface

This section contains recommendations related to the Credential User Interface.

<a id="rec-18-9-13-1"></a>

### 18.9.13.1 (L1) Ensure 'Do not display the password reveal button' is set to 'Enabled' (Scored)

*PDF pages 529-530*

> **Derived for automation** (not CIS text): Do not display the password reveal button = Enabled; HKLM\Software\Policies\Microsoft\Windows\CredUI:DisablePasswordReveal

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting allows you to configure the display of the password reveal button in password entry user experiences.

The recommended state for this setting is: `Enabled`.

#### Rationale

This is a useful feature when entering a long and complex password, especially when using a touchscreen. The potential risk is that someone else may see your password while surreptitiously observing your screen.

#### Impact

If you enable this policy setting the password reveal button will not be displayed after a user types a password in the password entry text box. If you disable or do not configure this policy setting the password reveal button will be displayed after a user types a password in the password entry text box. The policy applies to all Windows components and applications that use the Windows system controls including Internet Explorer.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\CredUI:DisablePasswordReveal
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Credential User Interface\Do not display the password reveal button
```

#### Default Value

By default the password reveal button is displayed after a user types a password in the password entry text box. To display the password click the password reveal button.

#### References

1. CCE-37534-5

<a id="rec-18-9-13-2"></a>

### 18.9.13.2 (L1) Ensure 'Enumerate administrator accounts on elevation' is set to 'Disabled' (Scored)

*PDF pages 531-532*

> **Derived for automation** (not CIS text): Enumerate administrator accounts on elevation = Disabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\CredUI\EnumerateAdministrators

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

By default, all administrator accounts are displayed when you attempt to elevate a running application.

The recommended state for this setting is: `Disabled`.

#### Rationale

Users could see the list of administrator accounts, making it slightly easier for a malicious user who has logged onto a console session to try to crack the passwords of those accounts.

#### Impact

If you enable this policy setting, all local administrator accounts on the machine will be displayed so the user can choose one and enter the correct password. If you disable this policy setting, users will be required to always type in a username and password to elevate.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\CredUI\EnumerateAdministrators
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Credential User Interface\Enumerate administrator accounts on elevation
```

#### Default Value

Disabled

#### References

1. CCE-36512-2

## 18.9.14 Data Collection and Preview Builds

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.15 Delivery Optimization

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`DeliveryOptimization.admx/adml`" that is included with the Microsoft Windows 10 Administrative Templates.

## 18.9.16 Desktop Gadgets

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.17 Desktop Window Manager

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.18 Device and Driver Compatibility

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.19 Device Registration (formerly Workplace Join)

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`WorkplaceJoin.admx/adml`" that is included with the Microsoft Windows 10 Administrative Templates.

## 18.9.20 Digital Locker

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.21 Edge UI

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.22 EMET

This section contains recommendations for configuring Microsoft Enhanced Mitigation Experience Toolkit (EMET).

The Group Policy settings contained within this section are provided by the Group Policy template "`EMET.admx/adml`" that is included with Microsoft EMET.

<a id="rec-18-9-22-1"></a>

### 18.9.22.1 (L1) Ensure 'EMET 5.5' or higher is installed (Scored)

*PDF pages 534-534*

> **Derived for automation** (not CIS text): EMET 5.5 = or higher is installed

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

The Enhanced Mitigation Experience Toolkit (EMET) is free, supported, software developed by Microsoft that allows an enterprise to apply exploit mitigations to applications that run on Windows.

#### Rationale

EMET mitigations help reduce the reliability of exploits that target vulnerable software running on Windows

#### Audit

Navigate to `Control Panel\Program\Programs and Features` and confirm "EMET 5.5" or higher is listed in the `Name` column.

#### Remediation

Install EMET 5.5 or higher.

<a id="rec-18-9-22-2"></a>

### 18.9.22.2 (L1) Ensure 'Default Action and Mitigation Settings' is set to 'Enabled' (plus subsettings) (Scored)

*PDF pages 535-536*

> **Derived for automation** (not CIS text): Default Action and Mitigation Settings = Enabled; HKLM\Software\Policies\Microsoft\EMET\SysSettings:AntiDetours HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\EMET\SysSettings:BannedFunctions HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\EMET\SysSettings:DeepHooks HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\EMET\SysSettings:ExploitAction

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This setting configures the default action after detection and advanced ROP mitigation.

The recommended state for this setting is:

Default Action and Mitigation Settings - `Enabled` Deep Hooks - `Enabled` Anti Detours - `Enabled` Banned Functions - `Enabled` Exploit Action - `User Configured`

#### Rationale

These advanced mitigations for ROP mitigations apply to all configured software in EMET. **Deep Hooks** protects critical APIs and the subsequent lower level APIs used by the top level critical API. **Anti Detours** renders ineffective exploits that evade hooks by executing a copy of the hooked function prologue and then jump to the function past the prologue. **Banned Functions** will block calls to ntdll!LdrHotPatchRoutine to mitigate potential exploits abusing the API.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\EMET\SysSettings:AntiDetours HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\EMET\SysSettings:BannedFunctions HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\EMET\SysSettings:DeepHooks HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\EMET\SysSettings:ExploitAction
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:`

```
Computer Configuration\Policies\Administrative Templates\Windows Components\EMET\Default Action and Mitigation Settings
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`EMET.admx/adml`) is required - it is included with Microsoft Enhanced Mitigation Experience Toolkit (EMET).

#### Default Value

Not Configured

#### References

1. CCE-38427-1

<a id="rec-18-9-22-3"></a>

### 18.9.22.3 (L1) Ensure 'Default Protections for Internet Explorer' is set to 'Enabled' (Scored)

*PDF pages 537-537*

> **Derived for automation** (not CIS text): Default Protections for Internet Explorer = Enabled; HKLM\Software\Policies\Microsoft\EMET\Defaults\IE

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This settings determine if EMET mitigations are applied to Internet Explorer.

The recommended state for this setting is: `Enabled`.

#### Rationale

Applying EMET mitigations to Internet Explorer will help reduce the reliability of exploits that target it.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\EMET\Defaults\IE
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\EMET\Default Protections for Internet Explorer
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`EMET.admx/adml`) is required - it is included with Microsoft Enhanced Mitigation Experience Toolkit (EMET).

#### References

1. CCE-36570-0

<a id="rec-18-9-22-4"></a>

### 18.9.22.4 (L1) Ensure 'Default Protections for Popular Software' is set to 'Enabled' (Scored)

*PDF pages 538-538*

> **Derived for automation** (not CIS text): Default Protections for Popular Software = Enabled; HKLM\Software\Policies\Microsoft\EMET\Defaults

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This settings determine if EMET mitigations are applied to other popular software.

The recommended state for this setting is: `Enabled`.

#### Rationale

Applying EMET mitigations to popular software packages will help reduce the reliability of exploits that target them.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by many registry keys (for the various popular software that EMET supports) under the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\EMET\Defaults
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\EMET\Default Protections for Popular Explorer
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`EMET.admx/adml`) is required - it is included with Microsoft Enhanced Mitigation Experience Toolkit (EMET).

<a id="rec-18-9-22-5"></a>

### 18.9.22.5 (L1) Ensure 'Default Protections for Recommended Software' is set to 'Enabled' (Scored)

*PDF pages 539-539*

> **Derived for automation** (not CIS text): Default Protections for Recommended Software = Enabled; HKLM\Software\Policies\Microsoft\EMET\Defaults

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This settings determine if recommended EMET mitigations are applied to WordPad, applications that are part of the Microsoft Office suite, Adobe Acrobat, Adobe Reader, and Oracle Java.

The recommended state for this setting is: `Enabled`.

#### Rationale

Applying EMET mitigations to Internet Explorer will help reduce the reliability of exploits that target it.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by many registry keys (for the various recommended software that EMET supports) under the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\EMET\Defaults
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:`

```
Computer Configuration\Policies\Administrative Templates\Windows Components\EMET\Default Protections for Recommended Software
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`EMET.admx/adml`) is required - it is included with Microsoft Enhanced Mitigation Experience Toolkit (EMET).

<a id="rec-18-9-22-6"></a>

### 18.9.22.6 (L1) Ensure 'System ASLR' is set to 'Enabled: Application Opt- In' (Scored)

*PDF pages 540-540*

> **Derived for automation** (not CIS text): System ASLR = Enabled: Application Opt- In; HKLM\Software\Policies\Microsoft\EMET\SysSettings\ASLR

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This setting determines how applications become enrolled in address space layout randomization (ASLR).

The recommended state for this setting is: `Enabled: Application Opt-In`.

#### Rationale

ASLR reduces the predictability of process memory, which in-turn helps reduce the reliability of exploits targeting memory corruption vulnerabilities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\EMET\SysSettings\ASLR
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:` `Application Opt-In`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\EMET\System ASLR
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`EMET.admx/adml`) is required - it is included with Microsoft Enhanced Mitigation Experience Toolkit (EMET).

#### References

1. CCE-38437-0

<a id="rec-18-9-22-7"></a>

### 18.9.22.7 (L1) Ensure 'System DEP' is set to 'Enabled: Application Opt- Out' (Scored)

*PDF pages 541-541*

> **Derived for automation** (not CIS text): System DEP = Enabled: Application Opt- Out; HKLM\Software\Policies\Microsoft\EMET\SysSettings\DEP

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This setting determines how applications become enrolled in data execution protection (DEP).

The recommended state for this setting is: `Enabled: Application Opt-Out`.

#### Rationale

DEP marks pages of application memory as non-executable, which reduces a given exploit's ability to run attacker-controlled code.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\EMET\SysSettings\DEP
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:` `Application Opt-Out`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\EMET\System DEP
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`EMET.admx/adml`) is required - it is included with Microsoft Enhanced Mitigation Experience Toolkit (EMET).

#### References

1. CCE-38438-8

<a id="rec-18-9-22-8"></a>

### 18.9.22.8 (L1) Ensure 'System SEHOP' is set to 'Enabled: Application Opt- Out' (Scored)

*PDF pages 542-543*

> **Derived for automation** (not CIS text): System SEHOP = Enabled: Application Opt- Out; HKLM\Software\Policies\Microsoft\EMET\SysSettings\SEHOP

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This setting determines how applications become enrolled in structured exception handler overwrite protection (SEHOP).

The recommended state for this setting is: `Enabled: Application Opt-Out`.

#### Rationale

When a software component suffers from a memory corruption vulnerability, an exploit may be able to overwrite memory that contains data structures that control how the software handles exceptions. By corrupting these structures in a controlled manner, an exploit may be able to execute arbitrary code. SEHOP verifies the integrity of those structures before they are used to handle exceptions, which reduces the reliability of exploits that leverage structured exception handler overwrites.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\EMET\SysSettings\SEHOP
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:` `Application Opt-Out`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\EMET\System SEHOP
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`EMET.admx/adml`) is required - it is included with Microsoft Enhanced Mitigation Experience Toolkit (EMET).

#### References

1. CCE-38439-6

## 18.9.23 Event Forwarding

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.24 Event Log Service

This section contains recommendations for configuring the Event Log Service.

## 18.9.24.1 Application

This section contains recommendations for configuring the Application Event Log.

<a id="rec-18-9-24-1-1"></a>

### 18.9.24.1.1 (L1) Ensure 'Application: Control Event Log behavior when the log file reaches its maximum size' is set to 'Disabled' (Scored)

*PDF pages 544-545*

> **Derived for automation** (not CIS text): Application: Control Event Log behavior when the log file reaches its maximum size = Disabled; HKLM\Software\Policies\Microsoft\Windows\EventLog\Application\Retention

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting controls Event Log behavior when the log file reaches its maximum size. If you enable this policy setting and a log file reaches its maximum size, new events are not written to the log and are lost. If you disable or do not configure this policy setting and a log file reaches its maximum size, new events overwrite old events.

The recommended state for this setting is: `Disabled`.

**Note:** Old events may or may not be retained according to the "Backup log automatically when full"• policy setting.

#### Rationale

If new events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users.

#### Impact

If you enable this policy setting and a log file reaches its maximum size, new events are not written to the log and are lost.

If you disable or do not configure this policy setting and a log file reaches its maximum size, new events overwrite old events.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\EventLog\Application\Retention
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Event Log Service\Application\Control Event Log behavior when the log file reaches its maximum size
```

#### Default Value

Disabled

#### References

1. CCE-37775-4

<a id="rec-18-9-24-1-2"></a>

### 18.9.24.1.2 (L1) Ensure 'Application: Specify the maximum log file size (KB)' is set to 'Enabled: 32,768 or greater' (Scored)

*PDF pages 546-547*

> **Derived for automation** (not CIS text): Application: Specify the maximum log file size (KB) = Enabled: 32,768 or greater; HKLM\Software\Policies\Microsoft\Windows\EventLog\Application\MaxSize

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting specifies the maximum size of the log file in kilobytes. If you enable this policy setting, you can configure the maximum log file size to be between 1 megabyte (1,024 kilobytes) and 2 terabytes (2,147,483,647 kilobytes) in kilobyte increments. If you disable or do not configure this policy setting, the maximum size of the log file will be set to the locally configured value. This value can be changed by the local administrator using the Log Properties dialog and it defaults to 20 megabytes.

The recommended state for this setting is: `Enabled: 32,768 or greater`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users.

#### Impact

When event logs fill to capacity, they will stop recording information unless the retention method for each is set so that the computer will overwrite the oldest entries with the most recent ones. To mitigate the risk of loss of recent data, you can configure the retention method so that older events are overwritten as needed.

The consequence of this configuration is that older events will be removed from the logs. Attackers can take advantage of such a configuration, because they can generate a large number of extraneous events to overwrite any evidence of their attack. These risks can be somewhat reduced if you automate the archival and backup of event log data.

Ideally, all specifically monitored events should be sent to a server that uses Microsoft System Center Operations Manager (SCOM) or some other automated monitoring tool. Such a configuration is particularly important because an attacker who successfully compromises a server could clear the Security log. If all events are sent to a monitoring server, then you will be able to gather forensic information about the attacker's activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\EventLog\Application\MaxSize
```

#### Remediation

To establish the recommended configuration via GP, set the following Group Policy setting to `Enabled: 32,768 or greater`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Event Log Service\Application\Specify the maximum log file size (KB)
```

#### Default Value

20,480 KB

#### References

1. CCE-37948-7

## 18.9.24.2 Security

This section contains recommendations for configuring the Security Event Log.

<a id="rec-18-9-24-2-1"></a>

### 18.9.24.2.1 (L1) Ensure 'Security: Control Event Log behavior when the log file reaches its maximum size' is set to 'Disabled' (Scored)

*PDF pages 548-549*

> **Derived for automation** (not CIS text): Security: Control Event Log behavior when the log file reaches its maximum size = Disabled; HKLM\Software\Policies\Microsoft\Windows\EventLog\Security\Retention

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting controls Event Log behavior when the log file reaches its maximum size.

If you enable this policy setting and a log file reaches its maximum size, new events are not written to the log and are lost.

If you disable or do not configure this policy setting and a log file reaches its maximum size, new events overwrite old events. The recommended state for this setting is: `Disabled`.

**Note:** Old events may or may not be retained according to the "Backup log automatically when full"• policy setting.

#### Rationale

If new events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users.

#### Impact

If you enable this policy setting and a log file reaches its maximum size, new events are not written to the log and are lost.

If you disable or do not configure this policy setting and a log file reaches its maximum size, new events overwrite old events.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\EventLog\Security\Retention
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Event Log Service\Security\Control Event Log behavior when the log file reaches its maximum size
```

#### Default Value

Disabled

#### References

1. CCE-37145-0

<a id="rec-18-9-24-2-2"></a>

### 18.9.24.2.2 (L1) Ensure 'Security: Specify the maximum log file size (KB)' is set to 'Enabled: 196,608 or greater' (Scored)

*PDF pages 550-551*

> **Derived for automation** (not CIS text): Security: Specify the maximum log file size (KB) = Enabled: 196,608 or greater; HKLM\Software\Policies\Microsoft\Windows\EventLog\Security\MaxSize

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting specifies the maximum size of the log file in kilobytes. If you enable this policy setting, you can configure the maximum log file size to be between 1 megabyte (1,024 kilobytes) and 2 terabytes (2,147,483,647 kilobytes) in kilobyte increments. If you disable or do not configure this policy setting, the maximum size of the log file will be set to the locally configured value. This value can be changed by the local administrator using the Log Properties dialog and it defaults to 20 megabytes.

The recommended state for this setting is: `Enabled: 196,608 or greater`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users.

#### Impact

When event logs fill to capacity, they will stop recording information unless the retention method for each is set so that the computer will overwrite the oldest entries with the most recent ones. To mitigate the risk of loss of recent data, you can configure the retention method so that older events are overwritten as needed.

The consequence of this configuration is that older events will be removed from the logs. Attackers can take advantage of such a configuration, because they can generate a large number of extraneous events to overwrite any evidence of their attack. These risks can be somewhat reduced if you automate the archival and backup of event log data.

Ideally, all specifically monitored events should be sent to a server that uses Microsoft System Center Operations Manager (SCOM) or some other automated monitoring tool. Such a configuration is particularly important because an attacker who successfully compromises a server could clear the Security log. If all events are sent to a monitoring server, then you will be able to gather forensic information about the attacker's activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\EventLog\Security\MaxSize
```

#### Remediation

To establish the recommended configuration via GP, set the following Group Policy setting to `Enabled: 196,608 or greater`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Event Log Service\Security\Specify the maximum log file size (KB)
```

#### Default Value

20,480 KB

#### References

1. CCE-37695-4

## 18.9.24.3 Setup

This section contains recommendations for configuring the Setup Event Log.

<a id="rec-18-9-24-3-1"></a>

### 18.9.24.3.1 (L1) Ensure 'Setup: Control Event Log behavior when the log file reaches its maximum size' is set to 'Disabled' (Scored)

*PDF pages 552-553*

> **Derived for automation** (not CIS text): Setup: Control Event Log behavior when the log file reaches its maximum size = Disabled; HKLM\Software\Policies\Microsoft\Windows\EventLog\Setup\Retention

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting controls Event Log behavior when the log file reaches its maximum size.

If you enable this policy setting and a log file reaches its maximum size, new events are not written to the log and are lost.

If you disable or do not configure this policy setting and a log file reaches its maximum size, new events overwrite old events.

The recommended state for this setting is: `Disabled`.

**Note:** Old events may or may not be retained according to the "Backup log automatically when full"• policy setting.

#### Rationale

If new events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users.

#### Impact

If you enable this policy setting and a log file reaches its maximum size, new events are not written to the log and are lost.

If you disable or do not configure this policy setting and a log file reaches its maximum size, new events overwrite old events.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\EventLog\Setup\Retention
```

#### Remediation

To establish the recommended configuration via GP, set the following Group Policy setting to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Event Log Service\Setup\Control Event Log behavior when the log file reaches its maximum size
```

#### Default Value

Disabled

#### References

1. CCE-38276-2

<a id="rec-18-9-24-3-2"></a>

### 18.9.24.3.2 (L1) Ensure 'Setup: Specify the maximum log file size (KB)' is set to 'Enabled: 32,768 or greater' (Scored)

*PDF pages 554-555*

> **Derived for automation** (not CIS text): Setup: Specify the maximum log file size (KB) = Enabled: 32,768 or greater; HKLM\Software\Policies\Microsoft\Windows\EventLog\Setup\MaxSize

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting specifies the maximum size of the log file in kilobytes. If you enable this policy setting, you can configure the maximum log file size to be between 1 megabyte (1,024 kilobytes) and 2 terabytes (2,147,483,647 kilobytes) in kilobyte increments. If you disable or do not configure this policy setting, the maximum size of the log file will be set to the locally configured value. This value can be changed by the local administrator using the Log Properties dialog and it defaults to 20 megabytes.

The recommended state for this setting is: `Enabled: 32,768 or greater`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users

#### Impact

When event logs fill to capacity, they will stop recording information unless the retention method for each is set so that the computer will overwrite the oldest entries with the most recent ones. To mitigate the risk of loss of recent data, you can configure the retention method so that older events are overwritten as needed.

The consequence of this configuration is that older events will be removed from the logs. Attackers can take advantage of such a configuration, because they can generate a large number of extraneous events to overwrite any evidence of their attack. These risks can be somewhat reduced if you automate the archival and backup of event log data.

Ideally, all specifically monitored events should be sent to a server that uses Microsoft System Center Operations Manager (SCOM) or some other automated monitoring tool. Such a configuration is particularly important because an attacker who successfully compromises a server could clear the Security log. If all events are sent to a monitoring server, then you will be able to gather forensic information about the attacker's activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\EventLog\Setup\MaxSize
```

#### Remediation

To establish the recommended configuration via GP, set the following Group Policy setting to `Enabled: 32,768 or greater`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Event Log Service\Setup\Specify the maximum log file size (KB)
```

#### Default Value

20,480 KB

#### References

1. CCE-37526-1

## 18.9.24.4 System

This section contains recommendations for configuring the System Event Log.

<a id="rec-18-9-24-4-1"></a>

### 18.9.24.4.1 (L1) Ensure 'System: Control Event Log behavior when the log file reaches its maximum size' is set to 'Disabled' (Scored)

*PDF pages 556-557*

> **Derived for automation** (not CIS text): System: Control Event Log behavior when the log file reaches its maximum size = Disabled; HKLM\Software\Policies\Microsoft\Windows\EventLog\System\Retention

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting controls Event Log behavior when the log file reaches its maximum size.

If you enable this policy setting and a log file reaches its maximum size, new events are not written to the log and are lost.

If you disable or do not configure this policy setting and a log file reaches its maximum size, new events overwrite old events.

The recommended state for this setting is: `Disabled`.

**Note:** Old events may or may not be retained according to the "Backup log automatically when full"• policy setting.

#### Rationale

If new events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users.

#### Impact

If you enable this policy setting and a log file reaches its maximum size, new events are not written to the log and are lost.

If you disable or do not configure this policy setting and a log file reaches its maximum size, new events overwrite old events.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\EventLog\System\Retention
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Event Log Service\System\Control Event Log behavior when the log file reaches its maximum size
```

#### Default Value

Disabled

#### References

1. CCE-36160-0

<a id="rec-18-9-24-4-2"></a>

### 18.9.24.4.2 (L1) Ensure 'System: Specify the maximum log file size (KB)' is set to 'Enabled: 32,768 or greater' (Scored)

*PDF pages 558-559*

> **Derived for automation** (not CIS text): System: Specify the maximum log file size (KB) = Enabled: 32,768 or greater; HKLM\Software\Policies\Microsoft\Windows\EventLog\System\MaxSize

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting specifies the maximum size of the log file in kilobytes. If you enable this policy setting, you can configure the maximum log file size to be between 1 megabyte (1,024 kilobytes) and 2 terabytes (2,147,483,647 kilobytes) in kilobyte increments. If you disable or do not configure this policy setting, the maximum size of the log file will be set to the locally configured value. This value can be changed by the local administrator using the Log Properties dialog and it defaults to 20 megabytes.

The recommended state for this setting is: `Enabled: 32,768 or greater`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users

#### Impact

When event logs fill to capacity, they will stop recording information unless the retention method for each is set so that the computer will overwrite the oldest entries with the most recent ones. To mitigate the risk of loss of recent data, you can configure the retention method so that older events are overwritten as needed.

The consequence of this configuration is that older events will be removed from the logs. Attackers can take advantage of such a configuration, because they can generate a large number of extraneous events to overwrite any evidence of their attack. These risks can be somewhat reduced if you automate the archival and backup of event log data.

Ideally, all specifically monitored events should be sent to a server that uses Microsoft System Center Operations Manager (SCOM) or some other automated monitoring tool. Such a configuration is particularly important because an attacker who successfully compromises a server could clear the Security log. If all events are sent to a monitoring server, then you will be able to gather forensic information about the attacker's activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\EventLog\System\MaxSize
```

#### Remediation

To establish the recommended configuration via GP, set the following Group Policy setting to `Enabled: 32,768 or greater`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Event Log Service\System\Specify the maximum log file size (KB)
```

#### Default Value

20,480 KB

#### References

1. CCE-36092-5

## 18.9.25 Event Logging

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`eventlogging.admx/adml`" that is included with the Microsoft Windows 10 Administrative Templates.

## 18.9.26 Event Viewer

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.27 Family Safety

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.28 File Explorer

This section contains recommendations to control the availability of options such as menu items and tabs in dialog boxes.

## 18.9.28.1 Previous Versions

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

<a id="rec-18-9-28-2"></a>

### 18.9.28.2 (L1) Ensure 'Configure Windows SmartScreen' is set to 'Enabled: Require approval from an administrator before running downloaded unknown software' (Scored)

*PDF pages 561-562*

> **Derived for automation** (not CIS text): Configure Windows SmartScreen = Enabled: Require approval from an administrator before running downloaded unknown software; HKLM\Software\Policies\Microsoft\Windows\System\EnableSmartScreen

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting allows you to manage the behavior of Windows SmartScreen. Windows SmartScreen helps keep PCs safer by warning users before running unrecognized programs downloaded from the Internet. Some information is sent to Microsoft about files and programs run on PCs with this feature enabled.

If you enable this policy setting, Windows SmartScreen behavior may be controlled by setting one of the following options:

 Require approval from an administrator before running downloaded unknown software  Give user a warning before running downloaded unknown software  Turn off SmartScreen

If you disable or do not configure this policy setting, Windows SmartScreen behavior is managed by administrators on the PC by using Windows SmartScreen Settings in Action Center.

The recommended state for this setting is: `Enabled: Require approval from an` `administrator before running downloaded unknown software`.

#### Rationale

Windows SmartScreen helps keep PCs safer by warning users before running unrecognized programs downloaded from the Internet. However, due to the fact that some information is sent to Microsoft about files and programs run on PCs some organizations may prefer to disable it.

#### Impact

Only administrators will be able to run unrecognized programs downloaded from the Internet. If users with a standard account try, they won't be able to unless they get an administrator to authorize it.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\System\EnableSmartScreen
```

#### Remediation

To establish the recommended configuration via GP, set the following Group Policy setting to `Enabled: Require approval from an administrator before running downloaded` `unknown software`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\File Explorer\Configure Windows SmartScreen
```

#### Default Value

Not configured

#### References

1. CCE-35859-8

<a id="rec-18-9-28-3"></a>

### 18.9.28.3 (L1) Ensure 'Turn off Data Execution Prevention for Explorer' is set to 'Disabled' (Scored)

*PDF pages 563-564*

> **Derived for automation** (not CIS text): Turn off Data Execution Prevention for Explorer = Disabled; HKLM\Software\Policies\Microsoft\Windows\Explorer\NoDataExecutionPrevention

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Disabling data execution prevention can allow certain legacy plug-in applications to function without terminating Explorer.

The recommended state for this setting is: `Disabled`.

#### Rationale

Data Execution Prevention is an important security feature supported by Explorer that helps to limit the impact of certain types of malware.

#### Impact

Enabling this policy setting may allow certain legacy plug-in applications to function. Disabling this policy setting will ensure that Data Execution Prevention blocks certain types of malware from exploiting Explorer.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\Explorer\NoDataExecutionPrevention
```

#### Remediation

To establish the recommended configuration via GP, set the following Group Policy setting to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\File Explorer\Turn off Data Execution Prevention for Explorer
```

#### Default Value

Not configured

#### References

1. CCE-37809-1

<a id="rec-18-9-28-4"></a>

### 18.9.28.4 (L1) Ensure 'Turn off heap termination on corruption' is set to 'Disabled' (Scored)

*PDF pages 565-566*

> **Derived for automation** (not CIS text): Turn off heap termination on corruption = Disabled; HKLM\Software\Policies\Microsoft\Windows\Explorer:NoHeapTerminationOnCorruption

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Legacy plug-in applications may continue to function when a File Explorer session has become corrupt. Disabling this feature will prevent this.

The recommended state for this setting is: `Disabled`.

#### Rationale

Allowing an application to function after its session has become corrupt increases the risk posture to the system.

#### Impact

Disabling heap termination on corruption can allow certain legacy plug-in applications to function without terminating Explorer immediately although Explorer may still terminate unexpectedly later.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\Explorer:NoHeapTerminationOnCorruption
```

#### Remediation

To establish the recommended configuration via GP, set the following Group Policy setting to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\File Explorer\Turn off heap termination on corruption
```

#### Default Value

Default value is not configured.

#### References

1. CCE-36660-9

<a id="rec-18-9-28-5"></a>

### 18.9.28.5 (L1) Ensure 'Turn off shell protocol protected mode' is set to 'Disabled' (Scored)

*PDF pages 567-568*

> **Derived for automation** (not CIS text): Turn off shell protocol protected mode = Disabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer:PreXPSP2ShellProtocolBehavior

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting allows you to configure the amount of functionality that the shell protocol can have. When using the full functionality of this protocol applications can open folders and launch files. The protected mode reduces the functionality of this protocol allowing applications to only open a limited set of folders. Applications are not able to open files with this protocol when it is in the protected mode. It is recommended to leave this protocol in the protected mode to increase the security of Windows.

The recommended state for this setting is: `Disabled`.

#### Rationale

Limiting the opening of files and folders to a limited set reduces the attack surface of the system.

#### Impact

If you enable this policy setting the protocol is fully enabled allowing the opening of folders and files. If you disable this policy setting the protocol is in the protected mode allowing applications to only open a limited set of folders.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer:PreXPSP2ShellProtocolBehavior
```

#### Remediation

To establish the recommended configuration via GP, set the following Group Policy setting to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\File Explorer\Turn off shell protocol protected mode
```

#### Default Value

If you do not configure this policy setting the protocol is in the protected mode allowing applications to only open a limited set of folders.

#### References

1. CCE-36809-2

## 18.9.29 File History

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.30 Game Explorer

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.31 HomeGroup

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.32 Import Video

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`CaptureWizard.admx/adml`" that is included with the Microsoft Windows Vista & 2008 Administrative Templates.

## 18.9.33 Internet Explorer

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.34 Internet Information Services

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.35 Location and Sensors

This section contains settings for Locations and Sensors.

<a id="rec-18-9-35-1"></a>

### 18.9.35.1 (L2) Ensure 'Turn off location' is set to 'Enabled' (Scored)

*PDF pages 570-571*

> **Derived for automation** (not CIS text): Turn off location = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\LocationAndSensors:DisableLocation

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This policy setting turns off the location feature for this computer.

The recommended state for this setting is: `Enabled`.

#### Rationale

This setting affects the location feature (e.g. GPS or other location tracking). From a security perspective, it’s not a good idea to reveal your location to software in most cases, but there are legitimate uses, such as mapping software.

#### Impact

If you enable this policy setting, the location feature is turned off, and all programs on this computer are prevented from using location information from the location feature.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\LocationAndSensors:DisableLocation
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Location and Sensors\Turn off location
```

#### Default Value

Not Configured

#### References

1. CCE-36886-0

## 18.9.36 Maintenance Scheduler

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.37 Maps

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`WinMaps.admx/adml`" that is included with the Microsoft Windows 10 Release 1511 Administrative Templates.

## 18.9.38 Microsoft Edge

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.39 Microsoft Passport for Work

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`passport.admx/adml`" that is included with the Microsoft Windows 10 Administrative Templates.

## 18.9.40 NetMeeting

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.41 Network Access Protection

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`NAPXPQec.admx/adml`" that is included with the Microsoft Windows 2008, 7/2008R2, 8/2012 & 8.1/2012R2 Administrative Templates.

## 18.9.42 Network Projector

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.43 OneDrive

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.44 Online Assistance

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.45 Password Synchronization

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`PswdSync.admx/adml`" that is included with the Microsoft Windows Vista, 2008, 7/2008R2, 8/2012 & 8.1/2012R2 Administrative Templates.

## 18.9.46 Portable Operating System

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.47 Presentation Settings

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.48 Remote Desktop Services (formerly Terminal Services)

This section contains recommendations related to Remote Desktop Services (formerly Terminal Services).

## 18.9.48.1 RD Licensing

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.48.2 Remote Desktop Connection Client

This section contains recommendations for the Remote Desktop Connection Client.

## 18.9.48.2.1 RemoteFX USB Device Redirection

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

<a id="rec-18-9-48-2-2"></a>

### 18.9.48.2.2 (L1) Ensure 'Do not allow passwords to be saved' is set to 'Enabled' (Scored)

*PDF pages 574-575*

> **Derived for automation** (not CIS text): Do not allow passwords to be saved = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services\DisablePasswordSaving

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting helps prevent Remote Desktop Services / Terminal Services clients from saving passwords on a computer. Note If this policy setting was previously configured as Disabled or Not configured, any previously saved passwords will be deleted the first time a Terminal Services client disconnects from any server.

The recommended state for this setting is: `Enabled`.

#### Rationale

An attacker with physical access to the computer may be able to break the protection guarding saved passwords. An attacker who compromises a user's account and connects to their computer could use saved passwords to gain access to additional hosts.

#### Impact

If you enable this policy setting, the password saving checkbox is disabled for Remote Desktop Services / Terminal Services clients and users will not be able to save passwords.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services\DisablePasswordSaving
```

#### Remediation

To establish the recommended configuration via GP, set the following Group Policy setting to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Connection Client\Do not allow passwords to be saved
```

#### Default Value

Disabled

#### References

1. CCE-36223-6

## 18.9.48.3 Remote Desktop Session Host

This section contains recommendations for the Remote Desktop Session Host.

## 18.9.48.3.1 Application Compatibility

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.48.3.2 Connections

This section contains recommendations for Connections to the Remote Desktop Session Host.

<a id="rec-18-9-48-3-2-1"></a>

### 18.9.48.3.2.1 (L2) Ensure 'Restrict Remote Desktop Services users to a single Remote Desktop Services session' is set to 'Enabled' (Scored)

*PDF pages 576-577*

> **Derived for automation** (not CIS text): Restrict Remote Desktop Services users to a single Remote Desktop Services session = Enabled; HKLM\Software\Policies\Microsoft\Windows NT\Terminal Services:fSingleSessionPerUser

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This policy setting allows you to restrict users to a single Remote Desktop Services session.

The recommended state for this setting is: `Enabled`.

#### Rationale

This setting ensures that users & administrators who Remote Desktop to a server will continue to use the same session - if they disconnect and reconnect, they will go back to the same session they were using before, preventing the creation of a second simultaneous session. This both prevents unnecessary resource usage by having the server host unnecessary additional sessions (which would put extra load on the server) and also ensures a consistency of experience for the user.

#### Impact

If you enable this policy setting, users who log on remotely by using Remote Desktop Services will be restricted to a single session (either active or disconnected) on that server. If the user leaves the session in a disconnected state, the user automatically reconnects to that session at the next logon.

If you disable this policy setting, users are allowed to make unlimited simultaneous remote connections by using Remote Desktop Services.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows NT\Terminal Services: fSingleSessionPerUser
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Session Host\Connections\Restrict Remote Desktop Services users to a single Remote Desktop Services session
```

#### Default Value

If you do not configure this policy setting, this policy setting is not specified at the Group Policy level.

#### References

1. CCE-37708-5

## 18.9.48.3.3 Device and Resource Redirection

This section contains recommendations related to Remote Desktop Session Host Device and Resource Redirection.

<a id="rec-18-9-48-3-3-1"></a>

### 18.9.48.3.3.1 (L2) Ensure 'Do not allow COM port redirection' is set to 'Enabled' (Scored)

*PDF pages 578-579*

> **Derived for automation** (not CIS text): Do not allow COM port redirection = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services:fDisableCcm

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This policy setting specifies whether to prevent the redirection of data to client COM ports from the remote computer in a Remote Desktop Services session.

The recommended state for this setting is: `Enabled`.

#### Rationale

In a more security-sensitive environment, it is desirable to reduce the possible attack surface. The need for COM port redirection within a Remote Desktop session is very rare, so makes sense to reduce the number of unexpected avenues for data exfiltration and/or malicious code transfer.

#### Impact

If you enable this policy setting, users cannot redirect server data to the local COM port.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services:fDisableCcm
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Session Host\Device and Resource Redirection\Do not allow COM port redirection
```

#### Default Value

If you do not configure this policy setting, COM port redirection is not specified at the Group Policy level.

#### References

1. CCE-37696-2

<a id="rec-18-9-48-3-3-2"></a>

### 18.9.48.3.3.2 (L1) Ensure 'Do not allow drive redirection' is set to 'Enabled' (Scored)

*PDF pages 580-581*

> **Derived for automation** (not CIS text): Do not allow drive redirection = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services\fDisableCdm

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting prevents users from sharing the local drives on their client computers to Terminal Servers that they access. Mapped drives appear in the session folder tree in Windows Explorer in the following format:

**\\TSClient\**<driveletter>**$**

If local drives are shared they are left vulnerable to intruders who want to exploit the data that is stored on them.

The recommended state for this setting is: `Enabled`.

#### Rationale

Data could be forwarded from the user's Terminal Server session to the user's local computer without any direct user interaction.

#### Impact

Drive redirection will not be possible. In most cases, traditional network drive mapping to file shares (including administrative shares) will serve as a capable substitute to still allow file transfers when needed.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services\fDisableCdm
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Session Host\Device and Resource Redirection\Do not allow drive redirection
```

#### Default Value

Disabled

#### References

1. CCE-36509-8

<a id="rec-18-9-48-3-3-3"></a>

### 18.9.48.3.3.3 (L2) Ensure 'Do not allow LPT port redirection' is set to 'Enabled' (Scored)

*PDF pages 582-583*

> **Derived for automation** (not CIS text): Do not allow LPT port redirection = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services:fDisableLPT

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This policy setting specifies whether to prevent the redirection of data to client LPT ports during a Remote Desktop Services session.

The recommended state for this setting is: `Enabled`.

#### Rationale

In a more security-sensitive environment, it is desirable to reduce the possible attack surface. The need for LPT port redirection within a Remote Desktop session is very rare, so makes sense to reduce the number of unexpected avenues for data exfiltration and/or malicious code transfer.

#### Impact

If you enable this policy setting, users in a Remote Desktop Services session cannot redirect server data to the local LPT port.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services:fDisableLPT
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Session Host\Device and Resource Redirection\Do not allow LPT port redirection
```

#### Default Value

By default, Remote Desktop Services allows LPT port redirection.

#### References

1. CCE-37778-8

<a id="rec-18-9-48-3-3-4"></a>

### 18.9.48.3.3.4 (L2) Ensure 'Do not allow supported Plug and Play device redirection' is set to 'Enabled' (Scored)

*PDF pages 584-585*

> **Derived for automation** (not CIS text): Do not allow supported Plug and Play device redirection = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services:fDisablePNPRedir

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This policy setting allows you to control the redirection of supported Plug and Play devices, such as Windows Portable Devices, to the remote computer in a Remote Desktop Services session.

The recommended state for this setting is: `Enabled`.

#### Rationale

In a more security-sensitive environment, it is desirable to reduce the possible attack surface. The need for Plug and Play device redirection within a Remote Desktop session is very rare, so makes sense to reduce the number of unexpected avenues for data exfiltration and/or malicious code transfer.

#### Impact

If you enable this policy setting, users cannot redirect their supported Plug and Play devices to the remote computer

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services:fDisablePNPRedir
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Session Host\Device and Resource Redirection\Do not allow supported Plug and Play device redirection
```

#### Default Value

By default, Remote Desktop Services allows redirection of supported Plug and Play devices

#### References

1. CCE-37477-7

## 18.9.48.3.4 Licensing

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.48.3.5 Printer Redirection

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.48.3.6 Profiles

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.48.3.7 RD Connection Broker

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.48.3.8 Remote Session Environment

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.48.3.9 Security

This section contains recommendations related to Remote Desktop Session Host Security.

<a id="rec-18-9-48-3-9-1"></a>

### 18.9.48.3.9.1 (L1) Ensure 'Always prompt for password upon connection' is set to 'Enabled' (Scored)

*PDF pages 586-587*

> **Derived for automation** (not CIS text): Always prompt for password upon connection = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services\fPromptForPassword

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting specifies whether Terminal Services always prompts the client computer for a password upon connection. You can use this policy setting to enforce a password prompt for users who log on to Terminal Services, even if they already provided the password in the Remote Desktop Connection client. By default, Terminal Services allows users to automatically log on if they enter a password in the Remote Desktop Connection client.

**Note:** If you do not configure this policy setting, the local computer administrator can use the Terminal Services Configuration tool to either allow or prevent passwords from being automatically sent.

The recommended state for this setting is: `Enabled`.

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

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Session Host\Security\Always prompt for password upon connection
```

#### Default Value

Not configured

#### References

1. CCE-37929-7

<a id="rec-18-9-48-3-9-2"></a>

### 18.9.48.3.9.2 (L1) Ensure 'Require secure RPC communication' is set to 'Enabled' (Scored)

*PDF pages 588-589*

> **Derived for automation** (not CIS text): Require secure RPC communication = Enabled; HKLM\Software\Policies\Microsoft\Windows NT\Terminal Services:fEncryptRPCTraffic

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting allows you to specify whether a terminal server requires secure remote procedure call (RPC) communication with all clients or allows unsecured communication.

You can use this policy setting to strengthen the security of RPC communication with clients by allowing only authenticated and encrypted requests.

The recommended state for this setting is: `Enabled`.

#### Rationale

Allowing unsecure RPC communication can exposes the server to man in the middle attacks and data disclosure attacks.

#### Impact

If you enable this policy setting, the terminal server accepts requests from RPC clients that support secure requests, and does not allow unsecured communication with untrusted clients.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows NT\Terminal Services:fEncryptRPCTraffic
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Session Host\Security\Require secure RPC communication
```

#### Default Value

Not Configured. If you do not configure this policy setting, unsecured communication is allowed.

#### References

1. CCE-37567-5

<a id="rec-18-9-48-3-9-3"></a>

### 18.9.48.3.9.3 (L1) Ensure 'Set client connection encryption level' is set to 'Enabled: High Level' (Scored)

*PDF pages 590-591*

> **Derived for automation** (not CIS text): Set client connection encryption level = Enabled: High Level; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services\MinEncryptionLevel

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting specifies whether the computer that is about to host the remote connection will enforce an encryption level for all data sent between it and the client computer for the remote session.

The recommended state for this setting is `Enabled: High Level`.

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

To establish the recommended configuration via GP, set the following UI path to `Enabled:` `High Level`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Session Host\Security\Set client connection encryption level
```

#### Default Value

Not configured

#### References

1. CCE-36627-8

## 18.9.48.3.10 Session Time Limits

This section contains recommendations related to Remote Desktop Session Host Session Time Limits.

<a id="rec-18-9-48-3-10-1"></a>

### 18.9.48.3.10.1 (L2) Ensure 'Set time limit for active but idle Remote Desktop Services sessions' is set to 'Enabled: 15 minutes or less' (Scored)

*PDF pages 592-593*

> **Derived for automation** (not CIS text): Set time limit for active but idle Remote Desktop Services sessions = Enabled: 15 minutes or less; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services:MaxIdleTime

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This policy setting allows you to specify the maximum amount of time that an active Remote Desktop Services session can be idle (without user input) before it is automatically disconnected.

The recommended state for this setting is: `Enabled: 15 minutes or less`.

#### Rationale

This setting helps to prevent active Remote Desktop sessions from tying up the computer for long periods of time while not in use, preventing computing resources from being consumed by large numbers of inactive sessions. In addition, old, forgotten Remote Desktops session that are still active can cause password lockouts if the user's password has changed but the old session is still running. For systems that limit the number of connected users (e.g. servers in the default Administrative mode - 2 sessions only), other users' old but still active sessions can prevent another user from connecting, resulting in an effective denial of service.

#### Impact

If you enable this policy setting, you must select the desired time limit in the Idle session limit list. Remote Desktop Services will automatically disconnect active but idle sessions after the specified amount of time. The user receives a warning two minutes before the session disconnects, which allows the user to press a key or move the mouse to keep the session active. If you have a console session, idle session time limits do not apply.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services:MaxIdleTime
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:` `15 minutes or less`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Session Host\Session Time Limits\Set time limit for active but idle Remote Desktop Services sessions
```

#### Default Value

By default, Remote Desktop Services allows sessions to remain active but idle for an unlimited amount of time.

#### References

1. CCE-37562-6

<a id="rec-18-9-48-3-10-2"></a>

### 18.9.48.3.10.2 (L2) Ensure 'Set time limit for disconnected sessions' is set to 'Enabled: 1 minute' (Scored)

*PDF pages 594-595*

> **Derived for automation** (not CIS text): Set time limit for disconnected sessions = Enabled: 1 minute; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services:MaxDisconnectionTime

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This policy setting allows you to configure a time limit for disconnected Remote Desktop Services sessions.

The recommended state for this setting is: `Enabled: 1 minute`.

#### Rationale

This setting helps to prevent active Remote Desktop sessions from tying up the computer for long periods of time while not in use, preventing computing resources from being consumed by large numbers of disconnected but still active sessions. In addition, old, forgotten Remote Desktops session that are still active can cause password lockouts if the user's password has changed but the old session is still running. For systems that limit the number of connected users (e.g. servers in the default Administrative mode - 2 sessions only), other users' old but still active sessions can prevent another user from connecting, resulting in an effective denial of service. This setting is important to ensure a disconnected session is properly terminated.

#### Impact

If you enable this policy setting, disconnected sessions are deleted from the server after the specified amount of time. To enforce the default behavior that disconnected sessions are maintained for an unlimited time, select Never. If you have a console session, disconnected session time limits do not apply.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services:MaxDisconnectionTime
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:` `1 minute`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Session Host\Session Time Limits\Set time limit for disconnected sessions
```

#### Default Value

By default, Remote Desktop Services allows users to disconnect from a Remote Desktop Services session without logging off and ending the session.

#### References

1. CCE-37949-5

## 18.9.48.3.11 Temporary folders

This section contains recommendations related to Remote Desktop Session Host Session Temporary folders.

<a id="rec-18-9-48-3-11-1"></a>

### 18.9.48.3.11.1 (L1) Ensure 'Do not delete temp folders upon exit' is set to 'Disabled' (Scored)

*PDF pages 596-597*

> **Derived for automation** (not CIS text): Do not delete temp folders upon exit = Disabled; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services:DeleteTempDirsOnExit

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting specifies whether Remote Desktop Services retains a user's per-session temporary folders at logoff.

The recommended state for this setting is: `Disabled`.

#### Rationale

Sensitive information could be contained inside the temporary folders and shared with other administrators that log into the system.

#### Impact

If you disable this policy setting, temporary folders are deleted when a user logs off, even if the server administrator specifies otherwise.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services:DeleteTempDirsOnExit
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Session Host\Temporary Folders\Do not delete temp folders upon exit
```

#### Default Value

Not Configured

#### References

1. CCE-37946-1

<a id="rec-18-9-48-3-11-2"></a>

### 18.9.48.3.11.2 (L1) Ensure 'Do not use temporary folders per session' is set to 'Disabled' (Scored)

*PDF pages 598-599*

> **Derived for automation** (not CIS text): Do not use temporary folders per session = Disabled; HKLM\Software\Policies\Microsoft\Windows NT\Terminal Services:PerSessionTempDir

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

By default, Remote Desktop Services creates a separate temporary folder on the RD Session Host server for each active session that a user maintains on the RD Session Host server. The temporary folder is created on the RD Session Host server in a Temp folder under the user's profile folder and is named with the "sessionid." This temporary folder is used to store individual temporary files.

To reclaim disk space, the temporary folder is deleted when the user logs off from a session.

The recommended state for this setting is: `Disabled`.

#### Rationale

By Disabling this setting you are keeping the cached data independent for each session, both reducing the chance of problems from shared cached data between sessions, and keeping possibly sensitive data separate to each user session.

#### Impact

If this setting is enabled, only one temporary folder is used for all remote sessions. If a communal temporary folder is used, it might be possible for users to access other users temporary folders.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows NT\Terminal Services:PerSessionTempDir
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Session Host\Temporary Folders\Do not use temporary folders per session
```

#### Default Value

Default value is not configured which is the same as Disabled that allows the use of temporary folders.

#### References

1. CCE-38180-6

## 18.9.49 RSS Feeds

This section contains recommendations related to RSS feeds.

<a id="rec-18-9-49-1"></a>

### 18.9.49.1 (L1) Ensure 'Prevent downloading of enclosures' is set to 'Enabled' (Scored)

*PDF pages 600-601*

> **Derived for automation** (not CIS text): Prevent downloading of enclosures = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Internet Explorer\Feeds:DisableEnclosureDownload

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting prevents the user from having enclosures (file attachments) downloaded from a feed to the user's computer.

The recommended state for this setting is: `Enabled`.

#### Rationale

Allowing attachments to be downloaded through the RSS feed can introduce files that could have malicious intent.

#### Impact

If you disable or do not configure this policy setting, the user can set the Feed Sync Engine to download an enclosure through the Feed property page. A developer can change the download setting through the Feed APIs.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Internet Explorer\Feeds:DisableEnclosureDownload
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\RSS Feeds\Prevent downloading of enclosures
```

#### Default Value

Not Configured

#### References

1. CCE-37126-0

## 18.9.50 Search

This section contains recommendations for Search settings.

The Group Policy settings contained within this section are provided by the Group Policy template "`Search.admx/adml`" that is included with the Microsoft Windows Vista, 2008, 7/2008R2, 8/2012, 8.1/2012R2 and Windows 10 Administrative Templates.

## 18.9.50.1 OCR

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`SearchOCR.admx/adml`" that is included with the Microsoft Windows 7/2008R2, 8/2012, 8.1/2012R2 and Windows 10 Administrative Templates.

<a id="rec-18-9-50-2"></a>

### 18.9.50.2 (L1) Ensure 'Allow indexing of encrypted files' is set to 'Disabled' (Scored)

*PDF pages 602-603*

> **Derived for automation** (not CIS text): Allow indexing of encrypted files = Disabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\Windows Search\AllowIndexingEncryptedStoresOrItems

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting allows encrypted items to be indexed. If you enable this policy setting, indexing will attempt to decrypt and index the content (access restrictions will still apply). If you disable this policy setting, the search service components (including non-Microsoft components) are expected not to index encrypted items or encrypted stores. This policy setting is not configured by default. If you do not configure this policy setting, the local setting, configured through Control Panel, will be used. By default, the Control Panel setting is set to not index encrypted content. When this setting is enabled or disabled, the index is rebuilt completely. Full volume encryption (such as BitLocker Drive Encryption or a non-Microsoft solution) must be used for the location of the index to maintain security for encrypted files.

The recommended state for this setting is: `Disabled`.

#### Rationale

Indexing and allowing users to search encrypted files could potentially reveal confidential data stored within the encrypted files.

#### Impact

The search service components (including non-Microsoft components) will not encrypted items or encrypted stores.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\Windows Search\AllowIndexingEncryptedStoresOrItems
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Search\Allow indexing of encrypted files
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`Search.admx/adml`) is required - it is included with the Microsoft Windows Vista, 2008, 7/2008R2, 8/2012, 8.1/2012R2 and Windows 10 Administrative Templates.

#### References

1. CCE-38277-0

<a id="rec-18-9-50-3"></a>

### 18.9.50.3 (L2) Ensure 'Set what information is shared in Search' is set to 'Enabled: Anonymous info' (Scored)

*PDF pages 604-605*

> **Derived for automation** (not CIS text): Set what information is shared in Search = Enabled: Anonymous info; HKLM\SOFTWARE\Policies\Microsoft\Windows\Windows Search:ConnectedSearchPrivacy

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

Various levels of information can be shared with Bing in Search, to include user information and location. Configuring this setting prevents users from selecting the level of information shared and enables the most restrictive selection.

The recommended state for this setting is: `Enabled: Anonymous info`.

#### Rationale

Limiting the search information shared with Bing enhances the privacy and security.

#### Impact

This setting may impact the end user search experience and results when using Bing search.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\Windows Search:ConnectedSearchPrivacy
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:` `Anonymous info`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Search\Set what information is shared in Search
```

**Note:** This Group Policy path does not exist by default. An additional Group Policy template (`Search.admx/adml`) is required - it is included with the Microsoft Windows Vista, 2008, 7/2008R2, 8/2012, 8.1/2012R2 and Windows 10 Administrative Templates.

#### Default Value

Default value is not configured which is the same as Disabled.

#### References

1. CCE-36937-1

## 18.9.51 Security Center

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.52 Server for NIS

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`Snis.admx/adml`" that is included with the Microsoft Windows Vista, 2008, 7/2008R2, 8/2012 & 8.1/2012R2 Administrative Templates.

## 18.9.53 Shutdown Options

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.54 SkyDrive

This section contains recommendations related to SkyDrive.

The Group Policy settings contained within this section are provided by the Group Policy template "`SkyDrive.admx/adml`" that is included with the Microsoft Windows 8.1/2012R2 Administrative Templates. Since this template contains different settings than the newer Windows 10 version, we recommend renaming the Windows 10 version to "`OneDrive.admx/adml`" before adding it to your ADMX repository or Central Store, so both versions can coexist. Likewise, ensure that any Windows 8.1/2012 R2 versioned template is named "`SkyDrive.admx/adml`" before placing it in your ADMX repository or Central Store.

<a id="rec-18-9-54-1"></a>

### 18.9.54.1 (L1) Ensure 'Prevent the usage of SkyDrive for file storage' is set to 'Enabled' (Scored)

*PDF pages 606-607*

> **Derived for automation** (not CIS text): Prevent the usage of SkyDrive for file storage = Enabled; HKLM\Software\Policies\Microsoft\Windows\Skydrive:DisableFileSync

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting lets you prevent apps and features from working with files on SkyDrive.

The recommended state for this setting is: `Enabled`.

#### Rationale

Enabling this setting prevents users from accidentally uploading confidential or sensitive corporate information to SkyDrive cloud service.

#### Impact

If you enable this policy setting: Users can't access SkyDrive from the SkyDrive app and file picker. Windows Store apps can't access SkyDrive using the WinRT API. SkyDrive doesn't appear in the navigation pane in File Explorer. SkyDrive files aren't kept in sync with the cloud. Users can't automatically upload photos and videos from the camera roll folder. If you disable or do not configure this policy setting apps and features can work with SkyDrive file storage.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\Skydrive:DisableFileSync
```

#### Remediation

To establish the recommended configuration via GP, set the following Group Policy setting to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\SkyDrive\Prevent the usage of SkyDrive for file storage
```

**Note:** This Group Policy path may not exist by default. An additional Group Policy template (`SkyDrive.admx/adml`) may be required - it is included with the Microsoft Windows 8.1/2012R2 Administrative Templates. Due to conflicting settings with the newer Windows 10 template of the same name, we recommend renaming the Windows 10 template to "`OneDrive.admx/adml`" before adding it to your ADMX repository or Central Store, so both versions can coexist. Likewise, ensure that any Windows 8.1/2012R2 versioned template is named "`SkyDrive.admx/adml`" before placing it in your ADMX repository or Central Store.

#### Default Value

The default value is not configured which the same as disable.

#### References

1. CCE-33826-9

## 18.9.55 Smart Card

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.56 Software Protection Platform

This section contains recommendations related to the Software Protection Platform.

The Group Policy settings contained within this section are provided by the Group Policy template "`avsvalidationgp.admx/adml`" that is included with the Microsoft Windows 10 Administrative Templates.

<a id="rec-18-9-56-1"></a>

### 18.9.56.1 (L2) Ensure 'Turn off KMS Client Online AVS Validation' is set to 'Enabled' (Scored)

*PDF pages 608-609*

> **Derived for automation** (not CIS text): Turn off KMS Client Online AVS Validation = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\CurrentVersion\Software Protection Platform:NoGenTicket

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

The Key Management Service (KMS) is a Microsoft license activation method that entails setting up a local server that stores the licenses. The server itself needs to connect to Microsoft to activate the KMS service, but subsequent on-network clients can activate Microsoft Windows OS and/or their Microsoft Office via the KMS server instead of connecting directly to Microsoft. This policy setting lets you opt-out of sending KMS client activation data to Microsoft automatically.

The recommended state for this setting is: `Enabled.`

#### Rationale

Even though the KMS licensing method does not require a connection to Microsoft, the clients using KMS licensing still send KMS client activation state data to Microsoft automatically. Preventing this information from being sent can help reduce privacy concerns.

#### Impact

Enabling this setting prevents this computer from sending data to Microsoft regarding its activation state.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows NT\CurrentVersion\Software Protection Platform:NoGenTicket
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Software Protection Platform\Turn off KMS Client Online AVS Validation
```

**Note:** This Group Policy setting is provided by the Group Policy template "`avsvalidationgp.admx/adml`" that is included with the Microsoft Windows 10 Administrative Templates.

#### Default Value

Not Configured

## 18.9.57 Sound Recorder

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.58 Store

This section contains recommendations related to the Windows Store.

The Group Policy settings contained within this section are provided by the Group Policy template "`WinStoreUI.admx/adml`" that is included with the Microsoft Windows 8/2012 & 8.1/2012R2 Administrative Templates and the Group Policy template "`WindowsStore.admx/adml`" that is included with Windows 10 Release 1511 Administrative Templates.

<a id="rec-18-9-58-1"></a>

### 18.9.58.1 (L1) Ensure 'Turn off Automatic Download and Install of updates' is set to 'Disabled' (Scored)

*PDF pages 610-611*

> **Derived for automation** (not CIS text): Turn off Automatic Download and Install of updates = Disabled; HKLM\SOFTWARE\Policies\Microsoft\WindowsStore:AutoDownload

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This setting enables or disables the automatic download and installation of app updates.

The recommended state for this setting is: `Disabled.`

#### Rationale

Keeping your system properly patched can help protect against 0 day vulnerabilities.

#### Impact

If you disable this setting, the automatic download and installation of app updates is turned on.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsStore:AutoDownload
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled:`

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Microsoft Edge\Turn off Automatic Download and Install of updates
```

#### Default Value

Not Configured

#### References

1. CCE-38360-4

<a id="rec-18-9-58-2"></a>

### 18.9.58.2 (L1) Ensure 'Turn off the offer to update to the latest version of Windows' is set to 'Enabled' (Scored)

*PDF pages 612-613*

> **Derived for automation** (not CIS text): Turn off the offer to update to the latest version of Windows = Enabled; HKLM\SOFTWARE\Policies\Microsoft\WindowsStore:DisableOSUpgrade

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Enables or disables the Store offer to update to the latest version of Windows.

The recommended state for this setting is: `Enabled`.

#### Rationale

Unplanned OS upgrades can lead to more preventable support calls. IT should be pushing only approved updates to the machine.

#### Impact

If you enable this setting, the Store application will not offer updates to the latest version of Windows.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsStore:DisableOSUpgrade
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:`

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Store\Turn off the offer to update to the latest version of Windows
```

#### Default Value

Not Configured

#### References

1. CCE-38362-0

<a id="rec-18-9-58-3"></a>

### 18.9.58.3 (L2) Ensure 'Turn off the Store application' is set to 'Enabled' (Scored)

*PDF pages 614-615*

> **Derived for automation** (not CIS text): Turn off the Store application = Enabled; HKLM\SOFTWARE\Policies\Microsoft\WindowsStore:RemoveWindowsStore

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This setting denies or allows access to the Store application.

The recommended state for this setting is: `Enabled`.

#### Rationale

Only applications approved by an IT department should be installed. Allowing users to install 3rd party applications can lead to missed patches and potential zero day vulnerabilities.

#### Impact

If you enable this setting, access to the Store application is denied.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\WindowsStore:RemoveWindowsStore
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:`

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Store\Turn off the Store application
```

#### Default Value

Not Configured

#### References

1. CCE-38363-8

## 18.9.59 Sync your settings

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.60 Tablet PC

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.61 Task Scheduler

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.62 Text Input

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`textinput.admx/adml`" that is included with the Microsoft Windows 10 Administrative Templates.

## 18.9.63 Windows Calendar

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.64 Windows Color System

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.65 Windows Customer Experience Improvement Program

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.66 Windows Defender

This section contains recommendations related to Windows Defender.

## 18.9.66.1 Client Interface

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.66.2 Exclusions

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.66.3 MAPS

This section contains recommendations related to Microsoft MAPS.

<a id="rec-18-9-66-3-1"></a>

### 18.9.66.3.1 (L2) Ensure 'Join Microsoft MAPS' is set to 'Disabled' (Scored)

*PDF pages 616-617*

> **Derived for automation** (not CIS text): Join Microsoft MAPS = Disabled; HKLM\SOFTWARE\Policies\Microsoft\Windows Defender\Spynet:SpynetReporting

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This policy setting allows you to join Microsoft MAPS. Microsoft MAPS is the online community that helps you choose how to respond to potential threats. The community also helps stop the spread of new malicious software infections. You can choose to send basic or additional information about detected software. Additional information helps Microsoft create new definitions and help it to protect your computer.

Possible options are:(0x0) Disabled (default)(0x1) Basic membership(0x2) Advanced membership Basic membership will send basic information to Microsoft about software that has been detected including where the software came from the actions that you apply or that are applied automatically and whether the actions were successful. Advanced membership in addition to basic information will send more information to Microsoft about malicious software spyware and potentially unwanted software including the location of the software file names how the software operates and how it has impacted your computer.

The recommended state for this setting is: `Disabled`.

#### Rationale

This information can include things like location of detected items on your computer if harmful software was removed. The information will be automatically collected and sent. In some instances personal information might unintentionally be sent to Microsoft. However Microsoft will not use this information to identify you or contact you.

#### Impact

If you enable this setting you will join Microsoft MAPS with the membership specified. If you disable or do not configure this setting you will not join Microsoft MAPS.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is in effect when the following registry value does not exist, or when it exists with a value of `0`:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows Defender\Spynet:SpynetReporting
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Windows Defender\MAPS\Join Microsoft MAPS
```

#### Default Value

Default value is not configured which is the same as disabled.

## 18.9.67 Windows Error Reporting

This section contains recommendations related to Windows Error Reporting.

## 18.9.67.1 Advanced Error Reporting Settings

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.67.2 Consent

This section contains recommendations related to Windows Error Reporting consent.

<a id="rec-18-9-67-2-1"></a>

### 18.9.67.2.1 (L1) Ensure 'Configure Default consent' is set to 'Enabled: Always ask before sending data' (Scored)

*PDF pages 618-619*

> **Derived for automation** (not CIS text): Configure Default consent = Enabled: Always ask before sending data; HKLM\SOFTWARE\Policies\Microsoft\Windows\Windows Error Reporting\Consent:DefaultConsent

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This setting allows you to set the default consent handling for error reports.

The recommended state for this setting is: `Enabled: Always ask before sending data`

#### Rationale

Error reports may contain sensitive information and should not be sent to anyone automatically.

#### Impact

By setting to always ask before sending data: Windows prompts users for consent to send reports.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\Windows Error Reporting\Consent:DefaultConsent
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:`

```
Always ask before sending data:
```

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Windows Error Reporting\Consent\Configure Default consent
```

#### Default Value

Not Configured

#### References

1. CCE-37112-0

<a id="rec-18-9-67-3"></a>

### 18.9.67.3 (L1) Ensure 'Automatically send memory dumps for OS- generated error reports' is set to 'Disabled' (Scored)

*PDF pages 620-621*

> **Derived for automation** (not CIS text): Automatically send memory dumps for OS- generated error reports = Disabled; HKLM\SOFTWARE\Wow6432Node\Policies\Microsoft\Windows\Windows Error Reporting:AutoApproveOSDumps

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting controls whether memory dumps in support of OS-generated error reports can be sent to Microsoft automatically. This policy does not apply to error reports generated by 3rd-party products, or additional data other than memory dumps.

The recommended state for this setting is: `Disabled`.

#### Rationale

Memory dumps may contain sensitive information and should not be automatically sent to anyone.

#### Impact

If you disable this policy setting, then all memory dumps are uploaded according to the default consent and notification settings.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Wow6432Node\Policies\Microsoft\Windows\Windows Error Reporting:AutoApproveOSDumps
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled:`

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Windows Error Reporting\Automatically send memory dumps for OS-generated error reports
```

#### Default Value

Not Configured

#### References

1. CCE-36978-5

## 18.9.68 Windows Game Recording and Broadcasting

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`gamedvr.admx/adml`" that is included with the Microsoft Windows 10 Administrative Templates.

## 18.9.69 Windows Installer

This section contains recommendations related to Windows Installer.

<a id="rec-18-9-69-1"></a>

### 18.9.69.1 (L1) Ensure 'Allow user control over installs' is set to 'Disabled' (Scored)

*PDF pages 622-623*

> **Derived for automation** (not CIS text): Allow user control over installs = Disabled; HKLM\Software\Policies\Microsoft\Windows\Installer:EnableUserControl

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

Permits users to change installation options that typically are available only to system administrators. The security features of Windows Installer prevent users from changing installation options typically reserved for system administrators, such as specifying the directory to which files are installed. If Windows Installer detects that an installation package has permitted the user to change a protected option, it stops the installation and displays a message. These security features operate only when the installation program is running in a privileged security context in which it has access to directories denied to the user.

The recommended state for this setting is: `Disabled`.

#### Rationale

In an Enterprise environment, only IT staff with administrative rights should be installing or changing software on a system. Allowing users the ability can risk unapproved software from being installed our removed from a system which could cause the system to become vulnerable.

#### Impact

If you disable or do not configure this policy setting, the security features of Windows Installer prevent users from changing installation options typically reserved for system administrators, such as specifying the directory to which files are installed.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\Installer:EnableUserControl
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Windows Installer\Allow user control over installs
```

#### Default Value

Not Configured

#### References

1. CCE-36400-0

<a id="rec-18-9-69-2"></a>

### 18.9.69.2 (L1) Ensure 'Always install with elevated privileges' is set to 'Disabled' (Scored)

*PDF pages 624-625*

> **Derived for automation** (not CIS text): Always install with elevated privileges = Disabled; HKLM\Software\Policies\Microsoft\Windows\Installer\AlwaysInstallElevated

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
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\Installer\AlwaysInstallElevated
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Windows Installer\Always install with elevated privileges
```

#### Default Value

Not configured

#### References

1. CCE-36919-9

<a id="rec-18-9-69-3"></a>

### 18.9.69.3 (L2) Ensure 'Prevent Internet Explorer security prompt for Windows Installer scripts' is set to 'Disabled' (Scored)

*PDF pages 626-627*

> **Derived for automation** (not CIS text): Prevent Internet Explorer security prompt for Windows Installer scripts = Disabled; HKLM\Software\Policies\Microsoft\Windows\Installer:SafeForScripting

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This policy setting allows Web-based programs to install software on the computer without notifying the user.

The recommended state for this setting is: `Disabled`.

#### Rationale

Suppressing the system warning can pose a security risk and increase the attack surface on the system.

#### Impact

If you disable or do not configure this policy setting by default when a script hosted by an Internet browser tries to install a program on the system the system warns users and allows them to select or refuse the installation. If you enable this policy setting the warning is suppressed and allows the installation to proceed. This policy setting is designed for enterprises that use Web-based tools to distribute programs to their employees. However because this policy setting can pose a security risk it should be applied cautiously.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\Installer:SafeForScripting
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Windows Installer\Prevent Internet Explorer security prompt for Windows Installer scripts
```

#### Default Value

Default value is not configured which is the same as Disable.

#### References

1. CCE-37524-6

## 18.9.70 Windows Logon Options

This section contains recommendations related to Windows Logon Options.

<a id="rec-18-9-70-1"></a>

### 18.9.70.1 (L1) Ensure 'Sign-in last interactive user automatically after a system-initiated restart' is set to 'Disabled' (Scored)

*PDF pages 628-629*

> **Derived for automation** (not CIS text): Sign-in last interactive user automatically after a system-initiated restart = Disabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System:DisableAutomaticRestartSignOn

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting controls whether a device will automatically sign-in the last interactive user after Windows Update restarts the system. If you enable or do not configure this policy setting the device securely saves the user's credentials (including the user name domain and encrypted password) to configure automatic sign-in after a Windows Update restart. After the Windows Update restart the user is automatically signed-in and the session is automatically locked with all the lock screen apps configured for that user. If you disable this policy setting the device does not store the user's credentials for automatic sign-in after a Windows Update restart. The users' lock screen apps are not restarted after the system restarts.

The recommended state for this setting is: `Disabled`.

#### Rationale

Disabling this feature will prevent the caching of user's credentials and unauthorized use of the device, and also ensure the user is aware of the restart.

#### Impact

The user is required to present the logon credentials in order to proceed after restart.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System:DisableAutomaticRestartSignOn
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled:`

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Windows Logon Options\Sign-in last interactive user automatically after a system-initiated restart
```

#### Default Value

Not configured

#### References

1. CCE-36977-7

## 18.9.71 Windows Mail

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.72 Windows Media Center

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.73 Windows Media Digital Rights Management

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.74 Windows Media Player

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.75 Windows Meeting Space

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`WindowsCollaboration.admx/adml`" that is included with the Microsoft Windows Vista & 2008 Administrative Templates.

## 18.9.76 Windows Messenger

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.77 Windows Mobility Center

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.78 Windows Movie Maker

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`MovieMaker.admx/adml`" that is included with the Microsoft Windows Vista & 2008 Administrative Templates.

## 18.9.79 Windows PowerShell

This section contains recommendations related to Windows PowerShell.

<a id="rec-18-9-79-1"></a>

### 18.9.79.1 (L1) Ensure 'Turn on PowerShell Script Block Logging' is set to 'Disabled' (Scored)

*PDF pages 631-632*

> **Derived for automation** (not CIS text): Turn on PowerShell Script Block Logging = Disabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\PowerShell\ScriptBlockLogging:EnableScriptBlockLogging

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting enables logging of all PowerShell script input to the Microsoft-Windows-PowerShell/Operational event log.

The recommended state for this setting is: `Disabled.`

#### Rationale

Due to the potential risks of capturing passwords in the logs. This setting should only be needed for debugging purposes, and not in normal operation, it is important to ensure this is set to `Disabled`.

#### Impact

If you disable this policy setting, logging of PowerShell script input is disabled.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\PowerShell\ScriptBlockLogging:EnableScriptBlockLogging
```

#### Remediation

To establish the recommended configuration via GP, set the following Group Policy setting to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Windows PowerShell\Turn on PowerShell Script Block Logging
```

**Note:** This Group Policy path does not exist by default. A newer version of the "`powershellexecutionpolicy.admx/adml`" Administrative Template is required - it is included with the Microsoft Windows 10 Administrative Templates.

#### Default Value

Not Configured

<a id="rec-18-9-79-2"></a>

### 18.9.79.2 (L1) Ensure 'Turn on PowerShell Transcription' is set to 'Disabled' (Scored)

*PDF pages 633-634*

> **Derived for automation** (not CIS text): Turn on PowerShell Transcription = Disabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\PowerShell\Transcription:EnableTranscripting

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This Policy setting lets you capture the input and output of Windows PowerShell commands into text-based transcripts.

The recommended state for this setting is: `Disabled.`

#### Rationale

If this setting is enabled there is a risk that passwords could get stored in plain text in the PowerShell_transcript output file.

#### Impact

If you disable this policy setting, transcription of PowerShell-based applications is disabled by default, although transcription can still be enabled through the Start-Transcript cmdlet.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\PowerShell\Transcription:EnableTranscripting
```

#### Remediation

To establish the recommended configuration via GP, set the following Group Policy setting to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Windows PowerShell\Turn on PowerShell Transcription
```

**Note:** This Group Policy path does not exist by default. A newer version of the "`powershellexecutionpolicy.admx/adml`" Administrative Template is required - it is included with the Microsoft Windows 10 Administrative Templates.

#### Default Value

Not Configured

## 18.9.80 Windows Reliability Analysis

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.9.81 Windows Remote Management (WinRM)

This section contains recommendations related to Windows Remote Management (WinRM).

## 18.9.81.1 WinRM Client

This section contains recommendations related to the WinRM client.

<a id="rec-18-9-81-1-1"></a>

### 18.9.81.1.1 (L1) Ensure 'Allow Basic authentication' is set to 'Disabled' (Scored)

*PDF pages 635-636*

> **Derived for automation** (not CIS text): Allow Basic authentication = Disabled; HKLM\Software\Policies\Microsoft\Windows\WinRM\Client\AllowBasic

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting allows you to manage whether the Windows Remote Management (WinRM) client uses Basic authentication.

If you enable this policy setting, the WinRM client will use Basic authentication. If WinRM is configured to use HTTP transport, then the user name and password are sent over the network as clear text.

If you disable or do not configure this policy setting, then the WinRM client will not use Basic authentication.

The recommended state for this setting is: `Disabled`.

#### Rationale

Basic authentication is less robust than other authentication methods available in WinRM because credentials including passwords are transmitted in plain text. An attacker who is able to capture packets on the network where WinRM is running may be able to determine the credentials used for accessing remote hosts via WinRM.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WinRM\Client\AllowBasic
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Windows Remote Management (WinRM)\WinRM Client\Allow Basic authentication
```

#### Default Value

Not configured

#### References

1. CCE-36310-1

<a id="rec-18-9-81-1-2"></a>

### 18.9.81.1.2 (L1) Ensure 'Allow unencrypted traffic' is set to 'Disabled' (Scored)

*PDF pages 637-638*

> **Derived for automation** (not CIS text): Allow unencrypted traffic = Disabled; HKLM\Software\Policies\Microsoft\Windows\WinRM\Client\AllowUnencryptedTraffic

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting allows you to manage whether the Windows Remote Management (WinRM) client sends and receives unencrypted messages over the network.

If you enable this policy setting, the WinRM client sends and receives unencrypted messages over the network.

If you disable or do not configure this policy setting, the WinRM client sends or receives only encrypted messages over the network.

The recommended state for this setting is: `Disabled`.

#### Rationale

Encrypting WinRM network traffic reduces the risk of an attacker viewing or modifying WinRM messages as they transit the network.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WinRM\Client\AllowUnencryptedTraffic
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Windows Remote Management (WinRM)\WinRM Client\Allow unencrypted traffic
```

#### Default Value

Not configured

#### References

1. CCE-37726-7

<a id="rec-18-9-81-1-3"></a>

### 18.9.81.1.3 (L1) Ensure 'Disallow Digest authentication' is set to 'Enabled' (Scored)

*PDF pages 639-640*

> **Derived for automation** (not CIS text): Disallow Digest authentication = Enabled; HKLM\Software\Policies\Microsoft\Windows\WinRM\Client\AllowDigest

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting allows you to manage whether the Windows Remote Management (WinRM) client will not use Digest authentication.

If you enable this policy setting, the WinRM client will not use Digest authentication.

If you disable or do not configure this policy setting, the WinRM client will use Digest authentication.

The recommended state for this setting is: `Enabled`.

#### Rationale

Digest authentication is less robust than other authentication methods available in WinRM, an attacker who is able to capture packets on the network where WinRM is running may be able to determine the credentials used for accessing remote hosts via WinRM.

#### Impact

The WinRM client will not use Digest authentication.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WinRM\Client\AllowDigest
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Windows Remote Management (WinRM)\WinRM Client\Disallow Digest authentication
```

#### Default Value

Not configured

#### References

1. CCE-38318-2

## 18.9.81.2 WinRM Service

This section contains recommendations related to the WinRM service.

<a id="rec-18-9-81-2-1"></a>

### 18.9.81.2.1 (L1) Ensure 'Allow Basic authentication' is set to 'Disabled' (Scored)

*PDF pages 641-642*

> **Derived for automation** (not CIS text): Allow Basic authentication = Disabled; HKLM\Software\Policies\Microsoft\Windows\WinRM\Service\AllowBasic

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting allows you to manage whether the Windows Remote Management (WinRM) service accepts Basic authentication from a remote client.

If you enable this policy setting, the WinRM service will accept Basic authentication from a remote client.

If you disable or do not configure this policy setting, the WinRM service will not accept Basic authentication from a remote client.

The recommended state for this setting is: `Disabled`.

#### Rationale

Basic authentication is less robust than other authentication methods available in WinRM because credentials including passwords are transmitted in plain text. An attacker who is able to capture packets on the network where WinRM is running may be able to determine the credentials used for accessing remote hosts via WinRM.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WinRM\Service\AllowBasic
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Windows Remote Management (WinRM)\WinRM Service\Allow Basic authentication
```

#### Default Value

Not configured

#### References

1. CCE-36254-1

<a id="rec-18-9-81-2-2"></a>

### 18.9.81.2.2 (L1) Ensure 'Allow unencrypted traffic' is set to 'Disabled' (Scored)

*PDF pages 643-644*

> **Derived for automation** (not CIS text): Allow unencrypted traffic = Disabled; HKLM\Software\Policies\Microsoft\Windows\WinRM\Service\AllowUnencryptedTraffic

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting allows you to manage whether the Windows Remote Management (WinRM) service sends and receives unencrypted messages over the network.

If you enable this policy setting, the WinRM client sends and receives unencrypted messages over the network.

If you disable or do not configure this policy setting, the WinRM client sends or receives only encrypted messages over the network.

The recommended state for this setting is: `Disabled`.

#### Rationale

Encrypting WinRM network traffic reduces the risk of an attacker viewing or modifying WinRM messages as they transit the network.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WinRM\Service\AllowUnencryptedTraffic
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Windows Remote Management (WinRM)\WinRM Service\Allow unencrypted traffic
```

#### Default Value

Not configured

#### References

1. CCE-38223-4

<a id="rec-18-9-81-2-3"></a>

### 18.9.81.2.3 (L1) Ensure 'Disallow WinRM from storing RunAs credentials' is set to 'Enabled' (Scored)

*PDF pages 645-646*

> **Derived for automation** (not CIS text): Disallow WinRM from storing RunAs credentials = Enabled; HKLM\Software\Policies\Microsoft\Windows\WinRM\Service\DisableRunAs

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting allows you to manage whether the Windows Remote Management (WinRM) service will not allow RunAs credentials to be stored for any plug-ins.

If you enable this policy setting, the WinRM service will not allow the RunAsUser or RunAsPassword configuration values to be set for any plug-ins. If a plug-in has already set the RunAsUser and RunAsPassword configuration values, the RunAsPassword configuration value will be erased from the credential store on this computer.

If you disable or do not configure this policy setting, the WinRM service will allow the RunAsUser and RunAsPassword configuration values to be set for plug-ins and the RunAsPassword value will be stored securely.

If you enable and then disable this policy setting, any values that were previously configured for RunAsPassword will need to be reset.

The recommended state for this setting is: `Enabled`.

#### Rationale

Although the ability to store RunAs credentials is a convenient feature it increases the risk of account compromise slightly. For example, if you forget to lock your desktop before leaving it unattended for a few minutes another person could access not only the desktop of your computer but also any hosts you manage via WinRM with cached RunAs credentials.

#### Impact

The WinRM service will not allow the RunAsUser or RunAsPassword configuration values to be set for any plug-ins. If a plug-in has already set the RunAsUser and RunAsPassword configuration values, the RunAsPassword configuration value will be erased from the credential store on this computer.

If this setting is later Disabled again, any values that were previously configured for RunAsPassword will need to be reset.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WinRM\Service\DisableRunAs
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Windows Remote Management (WinRM)\WinRM Service\Disallow WinRM from storing RunAs credentials
```

#### Default Value

Not configured

#### References

1. CCE-36000-8

## 18.9.82 Windows Remote Shell

This section contains settings related to Windows Remote Shell.

<a id="rec-18-9-82-1"></a>

### 18.9.82.1 (L2) Ensure 'Allow Remote Shell Access' is set to 'Disabled' (Scored)

*PDF pages 647-648*

> **Derived for automation** (not CIS text): Allow Remote Shell Access = Disabled; HKLM\Software\Policies\Microsoft\Windows\WinRM\Service\WinRS:AllowRemoteShellAccess

#### Profile Applicability

  Level 2 - Domain Controller

  Level 2 - Member Server

#### Description

This policy setting allows you to manage configuration of remote access to all supported shells to execute scripts and commands.

The recommended state for this setting is: `Disabled`.

#### Rationale

Any feature is a potential avenue of attack, those that enable inbound network connections are particularly risky. Only enable the use of the Windows Remote Shell on trusted networks and when feasible employ additional controls such as IPsec.

#### Impact

If you disable or do not configure this policy setting, remote access is not allowed to all supported shells to execute scripts and commands.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WinRM\Service\WinRS:AllowRemoteShellAccess
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Disabled`.

```
Computer Configuration\Administrative Templates\Windows Components\Windows Remote Shell\Allow Remote Shell Access
```

#### Default Value

Not Configured

#### References

1. CCE-36499-2

## 18.9.83 Windows SideShow

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`Sideshow.admx/adml`" that is included with the Microsoft Windows Vista, 2008, 7/2008R2 & 8/2012 Administrative Templates.

## 18.9.84 Windows System Resource Manager

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the Group Policy template "`SystemResourceManager.admx/adml`" that is included with the Microsoft Windows Vista, 2008, 7/2008R2 & 8/2012 Administrative Templates.

## 18.9.85 Windows Update

This section contains recommendations related to Windows Update.

<a id="rec-18-9-85-1"></a>

### 18.9.85.1 (L1) Ensure 'Configure Automatic Updates' is set to 'Enabled' (Scored)

*PDF pages 649-650*

> **Derived for automation** (not CIS text): Configure Automatic Updates = Enabled; HKLM\Software\Policies\Microsoft\Windows\WindowsUpdate\AU\NoAutoUpdate

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting specifies whether computers in your environment will receive security updates from Windows Update or WSUS. If you configure this policy setting to Enabled, the operating system will recognize when a network connection is available and then use the network connection to search Windows Update or your designated intranet site for updates that apply to them.

After you configure this policy setting to Enabled, select one of the following three options in the Configure Automatic Updates Properties dialog box to specify how the service will work:

- Notify before downloading any updates and notify again before installing them.

- Download the updates automatically and notify when they are ready to be installed. (Default setting)

- Automatically download updates and install them on the schedule specified below.

If you disable this policy setting, you will need to download and manually install any available updates from Windows Update.

The recommended state for this setting is: `Enabled`.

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

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Windows Update\Configure Automatic Updates
```

#### Default Value

Download the updates automatically and notify when they are ready to be installed

#### References

1. CCE-36172-5

<a id="rec-18-9-85-2"></a>

### 18.9.85.2 (L1) Ensure 'Configure Automatic Updates: Scheduled install day' is set to '0 - Every day' (Scored)

*PDF pages 651-652*

> **Derived for automation** (not CIS text): Configure Automatic Updates: Scheduled install day = 0 - Every day; HKLM\Software\Policies\Microsoft\Windows\WindowsUpdate\AU\ScheduledInstallDay

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting specifies whether computers in your environment will receive security updates from Windows Update or WSUS. If you configure this policy setting to Enabled, the operating system will recognize when a network connection is available and then use the network connection to search Windows Update or your designated intranet site for updates that apply to them.

After you configure this policy setting to Enabled, select one of the following three options in the Configure Automatic Updates Properties dialog box to specify how the service will work:

- Notify before downloading any updates and notify again before installing them.

- Download the updates automatically and notify when they are ready to be installed. (Default setting)

- Automatically download updates and install them on the schedule specified below.

If you disable this policy setting, you will need to download and manually install any available updates from Windows Update.

The recommended state for this setting is: `0 - Every day`.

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

To establish the recommended configuration via GP, set the following UI path to `0 - Every` `day`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Windows Update\Configure Automatic Updates: Scheduled install day
```

#### Default Value

Not Defined

#### References

1. CCE-36172-5

<a id="rec-18-9-85-3"></a>

### 18.9.85.3 (L1) Ensure 'No auto-restart with logged on users for scheduled automatic updates installations' is set to 'Disabled' (Scored)

*PDF pages 653-654*

> **Derived for automation** (not CIS text): No auto-restart with logged on users for scheduled automatic updates installations = Disabled; HKLM\Software\Policies\Microsoft\Windows\WindowsUpdate\AU\NoAutoRebootWithLoggedOnUsers

#### Profile Applicability

  Level 1 - Domain Controller

  Level 1 - Member Server

#### Description

This policy setting specifies that Automatic Updates will wait for computers to be restarted by the users who are logged on to them to complete a scheduled installation.

If you enable the No auto-restart for scheduled Automatic Updates installations setting, Automatic Updates does not restart computers automatically during scheduled installations. Instead, Automatic Updates notifies users to restart their computers to complete the installations. You should note that Automatic Updates will not be able to detect future updates until restarts occur on the affected computers. If you disable or do not configure this setting, Automatic Updates will notify users that their computers will automatically restart in 5 minutes to complete the installations.

The possible values for the No auto-restart for scheduled Automatic Updates installations setting are:

- Enabled

- Disabled

- Not Configured

**Note:** This setting applies only when you configure Automatic Updates to perform scheduled update installations. If you configure the Configure Automatic Updates setting to Disabled, this setting has no effect.

The recommended state for this setting is: `Disabled`.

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

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Administrative Templates\Windows Components\Windows Update\No auto-restart with logged on users for scheduled automatic updates installations
```

#### Default Value

Enabled

#### References

1. CCE-37027-0
