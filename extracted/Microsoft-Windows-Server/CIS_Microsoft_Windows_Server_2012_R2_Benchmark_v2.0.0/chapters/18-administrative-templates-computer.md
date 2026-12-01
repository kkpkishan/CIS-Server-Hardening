# CIS Microsoft Windows Server 2012 R2 v2.0.0

[Back to index](../README.md)

## 18 Administrative Templates (Computer)

This section contains recommendations for computer-based administrative templates.

## 18.1 Control Panel

This section contains recommendations for Control Panel settings.

## 18.1.1 Personalization

This section contains recommendations for control panel personalization settings.

<a id="rec-18-1-1-1"></a>

### 18.1.1.1 (L1) Set 'Prevent enabling lock screen camera' to 'Enabled' (Scored)

*PDF pages 397-397*

> **Derived for automation** (not CIS text): Prevent enabling lock screen camera = Enabled; HKLM\Software\Policies\Microsoft\Windows\Personalization\NoLockScreenCamera

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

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
Computer Configuration\Administrative Templates\Control Panel\Personalization\Prevent enabling lock screen camera
```

#### Default Value

By default, users can enable invocation of an available camera on the lock screen.

#### References

1. CCE-38347-1

<a id="rec-18-1-1-2"></a>

### 18.1.1.2 (L1) Set 'Prevent enabling lock screen slide show' to 'Enabled' (Scored)

*PDF pages 398-398*

> **Derived for automation** (not CIS text): Prevent enabling lock screen slide show = Enabled; HKLM\Software\Policies\Microsoft\Windows\Personalization\NoLockScreenSlideshow

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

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
Computer Configuration\Administrative Templates\Control Panel\Personalization\Prevent enabling lock screen slide show
```

#### Default Value

By default, users can enable a slide show that will run after they lock the machine.

#### References

1. CCE-38348-9

## 18.2 LAPS

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the group policy template "AdmPwd.admx/adml" that is included with Microsoft's Local Administrator Password Solution (LAPS).

## 18.3 Network

This section contains recommendations for network settings.

## 18.3.1 Background Intelligent Transfer Service (BITS)

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.3.2 BranchCache

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.3.3 DirectAccess Client Experience Settings

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.3.4 DNS Client

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.3.5 Hotspot Authentication

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.3.6 Lanman Server

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.3.7 Lanman Workstation

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the group policy template "lanmanworkstation.admx/adml" that is included with Microsoft's Windows 10 Administrative Templates.

## 18.3.8 Link-Layer Topology Discovery

This section contains recommendations for Link-Layer Topology Discovery settings.

<a id="rec-18-3-8-1"></a>

### 18.3.8.1 (L2) Set 'Turn on Mapper I/O (LLTDIO) Driver' to 'Disabled' (Scored)

*PDF pages 401-402*

> **Derived for automation** (not CIS text): Turn on Mapper I/O (LLTDIO) Driver = Disabled; HKLM\Software\Policies\Microsoft\Windows\LLTD:AllowLLTDIOOnDomain HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\LLTD:AllowLLTDIOOnPublicNet HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\LLTD:EnableLLTDIO HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\LLTD:ProhibitLLTDIOOnPrivateNet

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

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
Computer Configuration\Administrative Templates\Network\Link-Layer Topology Discovery\Turn on Mapper I/O (LLDITO) Driver
```

#### Default Value

Not Configured.

<a id="rec-18-3-8-2"></a>

### 18.3.8.2 (L2) Set 'Turn on Responder (RSPNDR) Driver' to 'Disabled' (Scored)

*PDF pages 403-404*

> **Derived for automation** (not CIS text): Turn on Responder (RSPNDR) Driver = Disabled; HKLM\Software\Policies\Microsoft\Windows\LLTD:AllowRspndrOnDomain HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\LLTD:AllowRspndrOnPublicNet HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\LLTD:EnableRspndr HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\LLTD:ProhibitRspndrOnPrivateNet

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

#### Description

This policy setting changes the operational behavior of the Responder network protocol driver.

The Responder allows a computer to participate in Link Layer Topology Discovery requests so that it can be discovered and located on the network. It also allows a computer to participate in Quality-of-Service activities such as bandwidth estimation and network health analysis.

The recommended state for this setting is: `Disabled`.

#### Rationale

To help protect from potentially discovering and connecting to unauthorized devices, We are recommending that this setting be disabled to guarantee the prevention of responding to network traffic for network topology discovery.

#### Impact

If you disable or do not configure this policy setting, the default behavior of LLTDIO will apply.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\LLTD:AllowRspndrOnDomain HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\LLTD:AllowRspndrOnPublicNet HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\LLTD:EnableRspndr HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\LLTD:ProhibitRspndrOnPrivateNet
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Disabled`:

```
Computer Configuration\Administrative Templates\Network\Link-Layer Topology Discovery\Turn on Responder (RSPNDR) Driver
```

#### Default Value

Not Configured.

## 18.3.9 Microsoft Peer-to-Peer Networking Services

This section contains recommendations for Microsoft Peer-to-Peer Networking Services settings.

## 18.3.9.1 Peer Name Resolution Protocol

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

<a id="rec-18-3-9-2"></a>

### 18.3.9.2 (L2) Set 'Turn off Microsoft Peer-to-Peer Networking Services' to 'Enabled' (Scored)

*PDF pages 405-406*

> **Derived for automation** (not CIS text): Turn off Microsoft Peer-to-Peer Networking Services = Enabled; HKLM\Software\Policies\Microsoft\Peernet:Disabled

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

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
Computer Configuration\Administrative Templates\Network\Microsoft Peer-to-Peer Networking Services\Turn Off Microsoft Peer-to-Peer Networking Services
```

#### Default Value

The default setting is do not configure which is the same as disabled.

## 18.3.10 Network Connections

This section contains recommendations for Network Connections settings.

## 18.3.10.1 Windows Firewall

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

<a id="rec-18-3-10-2"></a>

### 18.3.10.2 (L1) Set 'Prohibit installation and configuration of Network Bridge on your DNS domain network' to 'Enabled' (Scored)

*PDF pages 407-408*

> **Derived for automation** (not CIS text): Prohibit installation and configuration of Network Bridge on your DNS domain network = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\Network Connections:NC_AllowNetBridge_NLA

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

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
Computer Configuration\Administrative Templates\Network\Network Connections\Prohibit installation and configuration of Network Bridge on your DNS domain network
```

#### Default Value

By default, this setting is not configured.

<a id="rec-18-3-10-3"></a>

### 18.3.10.3 (L1) Set 'Require domain users to elevate when setting a network's location' to 'Enabled' (Scored)

*PDF pages 409-409*

> **Derived for automation** (not CIS text): Require domain users to elevate when setting a network's location = Enabled; HKLM\Software\Policies\Microsoft\Windows\Network Connections:NC_StdDomainUserSetLocation

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines whether to require domain users to elevate when setting a network's location.

The recommended state for this setting is: `Enabled`.

#### Rationale

Allowing regular users to set a network location increases the risk and attack surface.

#### Impact

If you enable this policy setting domain users must elevate when setting a network's location.If you disable or do not configure this policy setting domain users can set a network's location without elevating.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\Network Connections:NC_StdDomainUserSetLocation
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Administrative Templates\Network\Network Connections\Require domain users to elevate when setting a network's location
```

#### Default Value

By default, this setting is not configured.

## 18.3.11 Network Connectivity Status Indicator

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.3.12 Network Isolation

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.3.13 Network Provider

This section contains recommendations for Network Provider settings.

The Group Policy settings contained within this section are provided by the group policy template "NetworkProvider.admx/adml" that is included with MS15-011 / KB3000483 and the Windows 10 Administrative Templates.

<a id="rec-18-3-13-1"></a>

### 18.3.13.1 (L1) Set 'Hardened UNC Paths' to 'Enabled' (Scored)

*PDF pages 411-412*

> **Derived for automation** (not CIS text): Hardened UNC Paths = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\NetworkProvider\HardenedPaths

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting configures secure access to UNC paths.

The recommended state for this setting is: `Enabled, with "Mutual Authentication" and` `"Integrity" UNC hardening set for all NETLOGON and SYSVOL shares`.

#### Rationale

In February 2015, Microsoft released a new control mechanism to mitigate a security risk in Group Policy as part of MS15-011 / MSKB 3000483. This mechanism requires both the installation of the new security update and also the deployment of specific group policy settings to all computers on the domain from Vista/Server 2008 or higher (the associated security patch to enable this feature was not released for Server 2003). A new group policy template (NetworkProvider.admx/.adml) was also provided with the security update. Once the new GPO template is in place, the following are the minimum requirements to remediate the Group Policy security risk:

```
\\*\NETLOGON RequireMutualAuthentication=1, RequireIntegrity=1
\\*\SYSVOL RequireMutualAuthentication=1, RequireIntegrity=1
```

**Note:** A reboot may be required after the setting is applied to a client machine to access the above paths.

Additional guidance on the deployment of this security setting is available from the Microsoft Premier Field Engineering (PFE) TechNet Blog here: http://blogs.technet.com/b/askpfeplat/archive/2015/02/23/guidance-on-deployment-of-ms15-011-and-ms15-014.aspx

#### Impact

If you enable this policy, Windows only allows access to the specified UNC paths after fulfilling additional security requirements.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\NetworkProvider\HardenedPaths
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled` with the following paths configured:

```
\\*\NETLOGON  RequireMutualAuthentication=1, RequireIntegrity=1
```

```
\\*\SYSVOL    RequireMutualAuthentication=1, RequireIntegrity=1
```

```
Computer Configuration\Administrative Templates\Network\Network Provider\Hardened UNC Paths
```

#### Default Value

Not Configured

## 18.3.14 Offline Files

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.3.15 QoS Packet Scheduler

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.3.16 SNMP

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.3.17 SSL Configuration Settings

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.3.18 TCPIP Settings

This section contains TCP/IP configuration settings.

## 18.3.18.1 IPv6 Transition Technologies

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.3.18.2 Parameters

This section contains TCP/IP Parameter settings.

<a id="rec-18-3-18-2-1"></a>

### 18.3.18.2.1 (L2) Disable IPv6 (Set TCPIP6 Parameter 'DisabledComponents' to '0xff (255)') (Scored)

*PDF pages 414-415*

> **Derived for automation** (not CIS text): DisabledComponents = 0xff (255); HKLM\SYSTEM\CurrentControlSet\Services\TCPIP6\Parameters:DisabledComponents

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

#### Description

Internet Protocol version 6 (IPv6) is a set of protocols that computers use to exchange information over the Internet and over home and business networks. IPv6 allows for many more IP addresses to be assigned than IPv4 did. Older networking, hosts and operating systems may not support IPv6 natively.

The recommended state for this setting is: `DisabledComponents - 0xff (255)`

#### Rationale

Since the vast majority of private corporate networks have no need to utilize IPv6 (because they have access to private IPv4 addressing), disabling IPv6 components reduces a possible attack surface that is also harder to monitor the traffic on. We recommend configuring this to a Disabled state as per the recommendation.

#### Impact

Connectivity to other systems using IPv6 will no longer operate, and software that depends on IPv6 will cease to function. Examples of Microsoft applications that may use IPv6 include: Remote Assistance, HomeGroup, DirectAccess, Windows Mail.

This registry change is documented in MS KB 929852.

**Note:** This registry change does not take effect until the next reboot.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\TCPIP6\Parameters:DisabledComponents
```

#### Remediation

To establish the recommended configuration, set the following Registry value to `0xff` `(255) (DWORD)`:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\TCPIP6\Parameters:DisabledComponents
```

#### Default Value

Not Configured

## 18.3.19 Windows Connect Now

This section contains recommendations for Windows Connect Now settings.

<a id="rec-18-3-19-1"></a>

### 18.3.19.1 (L2) Set 'Configuration of wireless settings using Windows Connect Now' to 'Disabled' (Scored)

*PDF pages 416-417*

> **Derived for automation** (not CIS text): Configuration of wireless settings using Windows Connect Now = Disabled; HKLM\Software\Policies\Microsoft\Windows\WCN\Registrars:EnableRegistrars HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WCN\Registrars:DisableUPnPRegistrar HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WCN\Registrars:DisableInBand802DOT11Registrar HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WCN\Registrars:DisableFlashConfigRegistrar HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WCN\Registrars:DisableWPDRegistrar

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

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
Computer Configuration\Administrative Templates\Network\Windows Connect Now\Configuration of wireless settings using Windows Connect Now
```

#### Default Value

The default for this policy setting allows operations over all media.

<a id="rec-18-3-19-2"></a>

### 18.3.19.2 (L2) Set 'Prohibit Access of the Windows Connect Now wizards' to 'Enabled' (Scored)

*PDF pages 418-418*

> **Derived for automation** (not CIS text): Prohibit Access of the Windows Connect Now wizards = Enabled; HKLM\Software\Policies\Microsoft\Windows\WCN\UI:DisableWcnUi

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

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
Computer Configuration\Administrative Templates\Network\Network\Windows Connect Now\Prohibit access of the Windows Connect Now wizards
```

#### Default Value

The default for this policy setting allows users to access all WCN wizards.

## 18.3.20 Windows Connection Manager

This section contains recommendations for Windows Connection Manager settings.

<a id="rec-18-3-20-1"></a>

### 18.3.20.1 (L2) Set 'Prohibit connection to non-domain networks when connected to domain authenticated network' to 'Enabled' (Scored)

*PDF pages 420-421*

> **Derived for automation** (not CIS text): Prohibit connection to non-domain networks when connected to domain authenticated network = Enabled; HKLM\Software\Policies\Microsoft\Windows\WcmSvc\GroupPolicy:fBlockNonDomain

#### Profile Applicability

  Level 2 - Member Server

#### Description

This policy setting prevents computers from connecting to both a domain based network and a non-domain based network at the same time.

The recommended state for this setting is: `Enabled`.

#### Rationale

The potential concern is that a user would unknowingly allow network traffic to flow between the insecure public network and the managed corporate network.

#### Impact

If this policy setting is enabled, the computer responds to automatic and manual network connection attempts based on the following circumstances.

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
Computer Configuration\Administrative Templates\Network\Windows Connection Manager\Prohibit connection to non-domain networks when connected to domain authenticated network
```

#### Default Value

Not Configured. If this policy setting is not configured or is disabled, computers are allowed to connect simultaneously to both domain and non-domain networks.

## 18.4 Printers

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.5 SCM: Pass the Hash Mitigations

This section contains recommendations for mitigating pass the hash attacks.

The Group Policy settings contained within this section are provided by the group policy template "PtH.admx/adml" that is included with Microsoft's Security Compliance Manager (SCM).

<a id="rec-18-5-1"></a>

### 18.5.1 (L1) Set 'Apply UAC restrictions to local accounts on network logons' to 'Enabled' (Scored)

*PDF pages 422-423*

> **Derived for automation** (not CIS text): Apply UAC restrictions to local accounts on network logons = Enabled; HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System\LocalAccountTokenFilterPolicy

#### Profile Applicability

  Level 1 - Member Server

#### Description

This setting controls whether local accounts can be used for remote administration via network logon (e.g., NET USE, connecting to C$, etc.). Local accounts are at high risk for credential theft when the same account and password is configured on multiple systems.  Enabling this policy significantly reduces that risk.

**Enabled:** Applies UAC token-filtering to local accounts on network logons. Membership in powerful group such as Administrators is disabled and powerful privileges are removed from the resulting access token. This configures the `LocalAccountTokenFilterPolicy` registry value to `0`. This is the default behavior for Windows.

**Disabled:** Allows local accounts to have full administrative rights when authenticating via network logon, by configuring the `LocalAccountTokenFilterPolicy` registry value to `1`.

For more information about local accounts and credential theft, see "Mitigating Pass-the-Hash (PtH) Attacks and Other Credential Theft Techniques"

For more information about `LocalAccountTokenFilterPolicy`, see http://support.microsoft.com/kb/951016.

The recommended state for this setting is: `Enabled`.

#### Rationale

Local accounts are at high risk for credential theft when the same account and password is configured on multiple systems. Ensuring this policy is Enabled significantly reduces that risk.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System\LocalAccountTokenFilterPolicy
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Administrative Templates\SCM: Pass the Hash Mitigations\Apply UAC restrictions to local accounts on network logons
```

**Note:** This GPME/LGPE path does not exist by default. An additional ADMX template (PtH.admx/.adml) is required.

#### Default Value

Enabled

#### References

1. CCE-37069-2

<a id="rec-18-5-2"></a>

### 18.5.2 (L1) Set 'WDigest Authentication' to 'Disabled' (Scored)

*PDF pages 424-425*

> **Derived for automation** (not CIS text): WDigest Authentication = Disabled; HKLM\SYSTEM\CurrentControlSet\Control\SecurityProviders\WDigest\UseLogonCredential

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

When WDigest authentication is enabled, Lsass.exe retains a copy of the user's plaintext password in memory, where it can be at risk of theft. If this setting is not configured, WDigest authentication is disabled in Windows 8.1 and in Windows Server 2012 R2; it is enabled by default in earlier versions of Windows and Windows Server.

For more information about local accounts and credential theft, see "Mitigating Pass-the-Hash (PtH) Attacks and Other Credential Theft Techniques"

For more information about `UseLogonCredential`, see https://support.microsoft.com/en-us/kb/2871997.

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
Computer Configuration\Administrative Templates\SCM: Pass the Hash Mitigations\WDigest Authentication (disabling may require KB2871997)
```

**Note:** This GPME/LGPE path does not exist by default. An additional ADMX template (PtH.admx/.adml) is required.

#### References

1. CCE-38444-6

## 18.6 Start Menu and Taskbar

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7 System

This section contains recommendations for System settings.

## 18.7.1 Access-Denied Assistance

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.2 Audit Process Creation

This section contains settings related to auditing of process creation events.

<a id="rec-18-7-2-1"></a>

### 18.7.2.1 (L1) Set 'Include command line in process creation events' to 'Disabled' (Scored)

*PDF pages 426-426*

> **Derived for automation** (not CIS text): Include command line in process creation events = Disabled; HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System\Audit:ProcessCreationIncludeCmdLine_Enabled

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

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
Computer Configuration\Administrative Templates\System\Audit Process Creation\Include command line in process creation events
```

#### Default Value

Not Configured.

## 18.7.3 Credentials Delegation

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.4 Device Guard

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the group policy template "deviceguard.admx/adml" that is included with Microsoft's Windows 10 Administrative Templates.

## 18.7.5 Device Installation

This section contains recommendations related to device installation.

## 18.7.6 Device Redirection

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the group policy template "DeviceRedirection.admx/adml" that is included with Microsoft's Windows 7/2008R2, 8/2012, 8.1/2012R2 and Windows 10 Administrative Templates.

## 18.7.7 Disk NV Cache

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.8 Disk Quotas

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.9 Distributed COM

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.10 Driver Installation

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.11 Early Launch Antimalware

This section contains recommendations for configuring boot-start driver initialization settings.

<a id="rec-18-7-11-1"></a>

### 18.7.11.1 (L1) Set 'Boot-Start Driver Initialization Policy' to 'Enabled:Good, unknown and bad but critical' (Scored)

*PDF pages 429-430*

> **Derived for automation** (not CIS text): Boot-Start Driver Initialization Policy = Enabled:Good, unknown and bad but critical; HKLM\System\CurrentControlSet\Policies\EarlyLaunch\DriverLoadPolicy

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to specify which boot-start drivers are initialized based on a classification determined by an Early Launch Antimalware boot-start driver. The Early Launch Antimalware boot-start driver can return the following classifications for each boot-start driver:

 `Good`: The driver has been signed and has not been tampered with.  `Bad`: The driver has been identified as malware. It is recommended that you do not allow known bad drivers to be initialized.  `Bad, but required for boot`: The driver has been identified as malware, but the computer cannot successfully boot without loading this driver.  `Unknown`: This driver has not been attested to by your malware detection application and has not been classified by the Early Launch Antimalware boot-start driver.

If you enable this policy setting you will be able to choose which boot-start drivers to initialize the next time the computer is started. If you disable or do not configure this policy setting, the boot start drivers determined to be Good, Unknown or Bad but Boot Critical are initialized and the initialization of drivers determined to be Bad is skipped. If your malware detection application does not include an Early Launch Antimalware boot-start driver or if your Early Launch Antimalware boot-start driver has been disabled, this setting has no effect and all boot-start drivers are initialized.

The recommended state for this setting is: `Enabled:Good, unknown and bad but` `critical`.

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

To establish the recommended configuration via GP, set the following UI path to `Enabled`, then set the `Choose the boot-start drivers that can be initialized:` option to

```
Good, unknown and bad but critical:
```

```
Computer Configuration\Administrative Templates\System\Early Launch Antimalware\Boot-Start Driver Initialization Policy
```

#### Default Value

Not configured

#### References

1. CCE-33231-2

## 18.7.12 Enhanced Storage Access

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the group policy template "EnhancedStorage.admx/adml" that is included with Microsoft's Windows 7/2008R2, 8/2012, 8.1/2012R2 and Windows 10 Administrative Templates.

## 18.7.13 File Classification Infrastructure

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.14 File Share Shadow Copy Agent

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the group policy template "FileServerVSSAgent.admx/adml" that is included with Microsoft's Windows 8/2012, 8.1/2012R2 and Windows 10 Administrative Templates.

## 18.7.15 File Share Shadow Copy Provider

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.16 Filesystem

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.17 Folder Redirection

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.18 Group Policy

This section contains recommendations for configuring group policy-related settings.

## 18.7.18.1 Logging and tracing

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

<a id="rec-18-7-18-2"></a>

### 18.7.18.2 (L1) Set 'Configure registry policy processing: Do not apply during periodic background processing' to 'False' (Scored)

*PDF pages 432-433*

> **Derived for automation** (not CIS text): Configure registry policy processing: Do not apply during periodic background processing = False; HKLM\Software\Policies\Microsoft\Windows\Group Policy\{35378EAC-683F-11D2-A89A-00C04FBBCFA2}\NoBackgroundPolicy

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

The "Do not apply during periodic background processing" option prevents the system from updating affected policies in the background while the computer is in use. When background updates are disabled, policy changes will not take effect until the next user logon or system restart.

The recommended state for this setting is: `Enabled:FALSE`.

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
Computer Configuration\Administrative Templates\System\Group Policy\Configure registry policy processing
```

#### Default Value

Not configured

#### References

1. CCE-35384-7

<a id="rec-18-7-18-3"></a>

### 18.7.18.3 (L1) Set 'Configure registry policy processing: Process even if the Group Policy objects have not changed' to 'True' (Scored)

*PDF pages 434-434*

> **Derived for automation** (not CIS text): Configure registry policy processing: Process even if the Group Policy objects have not changed = True; HKLM\Software\Policies\Microsoft\Windows\Group Policy\{35378EAC-683F-11D2-A89A-00C04FBBCFA2}\NoGPOListChanges

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

The "Process even if the Group Policy objects have not changed" option updates and reapplies policies even if the policies have not changed.

The recommended state for this setting is: `Enabled:TRUE`.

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
Computer Configuration\Administrative Templates\System\Group Policy\Configure registry policy processing
```

#### References

1. CCE-35384-7

<a id="rec-18-7-18-4"></a>

### 18.7.18.4 (L1) Set 'Turn off background refresh of Group Policy' to 'Disabled' (Scored)

*PDF pages 435-436*

> **Derived for automation** (not CIS text): Turn off background refresh of Group Policy = Disabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System:DisableBkGndGroupPolicy

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting prevents Group Policy from being updated while the computer is in use. This policy setting applies to Group Policy for computers users and domain controllers.

The recommended state for this setting is: `Disabled`.

#### Rationale

Setting this option to false (unchecked) will ensure that group policy changes take effect more quickly, as compared to waiting until the next user logon or system restart.

#### Impact

None - this is the default behavior.

If you enable this policy setting the system waits until the current user logs off the system before updating the computer and user settings. If you disable or do not configure this policy setting updates can be applied while users are working.

The frequency of updates is determined by the "Set Group Policy refresh interval for computers" and "Set Group Policy refresh interval for users" policy settings.

**Note:** If you make changes to this policy setting you must restart your computer for it to take effect.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is in effect when the following registry value does not exist:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System:DisableBkGndGroupPolicy
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled:`

```
Computer Configuration\Administrative Templates\System\Group Policy\Turn off background refresh of Group Policy
```

#### Default Value

The default value is Not Configured which is equivalent to Disabled.

## 18.7.19 Internet Communication Management

This section contains recommendations related to Internet Communication Management.

## 18.7.19.1 Internet Communication settings

This section contains recommendations related to Internet Communication settings.

<a id="rec-18-7-19-1-1"></a>

### 18.7.19.1.1 (L2) Set 'Turn off downloading of print drivers over HTTP' to 'Enabled' (Scored)

*PDF pages 437-438*

> **Derived for automation** (not CIS text): Turn off downloading of print drivers over HTTP = Enabled; HKLM\Software\Policies\Microsoft\Windows NT\Printers\DisableWebPnPDownload

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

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
Computer Configuration\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off downloading of print drivers over HTTP
```

#### Default Value

Not configured

#### References

1. CCE-35781-4

<a id="rec-18-7-19-1-2"></a>

### 18.7.19.1.2 (L2) Set 'Turn off handwriting personalization data sharing' to 'Enabled' (Scored)

*PDF pages 439-440*

> **Derived for automation** (not CIS text): Turn off handwriting personalization data sharing = Enabled; HKLM\Software\Policies\Microsoft\Windows\TabletPC:PreventHandwritingDataSharing

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

#### Description

This setting turns off data sharing from the handwriting recognition personalization tool.

The handwriting recognition personalization tool tool enables Tablet PC users to adapt handwriting recognition to their own writing style by providing writing samples. The tool can optionally share user writing samples with Microsoft to improve handwriting recognition in future versions of Windows. The tool generates reports and transmits them to Microsoft over a secure connection.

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

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off handwriting personalization data sharing
```

**Note:** This Group Policy setting is provided by the group policy template "ShapeCollector.admx/adml" that is included with Microsoft's Windows 7/2008R2, 8/2012, 8.1/2012R2 and Windows 10 Administrative Templates.

#### Default Value

Not Configured. If you do not configure this policy, Tablet PC users can choose whether or not they want to share their writing samples from the handwriting recognition personalization tool with Microsoft.

<a id="rec-18-7-19-1-3"></a>

### 18.7.19.1.3 (L2) Set 'Turn off handwriting recognition error reporting' to 'Enabled' (Scored)

*PDF pages 441-442*

> **Derived for automation** (not CIS text): Turn off handwriting recognition error reporting = Enabled; HKLM\Software\Policies\Microsoft\Windows\HandwritingErrorReports:PreventHandwritingErrorReports

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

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
Computer Configuration\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off handwriting recognition error reporting
```

#### Default Value

Not Configured. If you do not configure this policy Tablet PC users can report handwriting recognition errors to Microsoft.

<a id="rec-18-7-19-1-4"></a>

### 18.7.19.1.4 (L2) Set 'Turn off Internet Connection Wizard if URL connection is referring to Microsoft.com' to 'Enabled' (Scored)

*PDF pages 443-443*

> **Derived for automation** (not CIS text): Turn off Internet Connection Wizard if URL connection is referring to Microsoft.com = Enabled; HKLM\Software\Policies\Microsoft\Windows\Internet Connection Wizard:ExitOnMSICW

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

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
Computer Configuration\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off Internet Connection Wizard if URL connection is referring to Microsoft.com
```

#### Default Value

Not Configured.  If you disable or do not configure this policy setting, users can connect to Microsoft to download a list of ISPs for their area.

<a id="rec-18-7-19-1-5"></a>

### 18.7.19.1.5 (L2) Set 'Turn off Internet download for Web publishing and online ordering wizards' to 'Enabled' (Scored)

*PDF pages 444-445*

> **Derived for automation** (not CIS text): Turn off Internet download for Web publishing and online ordering wizards = Enabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer\NoWebServices

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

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
Computer Configuration\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off Internet download for Web publishing and online ordering wizards
```

#### Default Value

Not configured

#### References

1. CCE-33143-9

<a id="rec-18-7-19-1-6"></a>

### 18.7.19.1.6 (L2) Set 'Turn off Internet File Association service' to 'Enabled' (Scored)

*PDF pages 446-447*

> **Derived for automation** (not CIS text): Turn off Internet File Association service = Enabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer:NoInternetOpenWith

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

#### Description

This policy setting specifies whether to use the Microsoft Web service for finding an application to open a file with an unhandled file association.

When a user opens a file that has an extension that is not associated with any applications on the computer, the user is given the choice to select a local application or use the Web service to find an application.

The recommended state for this setting is: `Enabled`.

#### Rationale

This service's purpose is to help find an appropriate application for a file whose type is unrecognized by the computer. That could pose a security risk if the unrecognized file is malicious code, even if the application to be discovered is itself innocent.

#### Impact

When a user opens a file that has an extension that is not associated with any applications on the computer, the user is given the choice to select a local application or use the Web service to find an application.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer:NoInternetOpenWith
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off Internet File Association service
```

#### Default Value

Not Configured. If you disable or do not configure this policy setting, the user is allowed to use the Web service.

<a id="rec-18-7-19-1-7"></a>

### 18.7.19.1.7 (L2) Set 'Turn off printing over HTTP' to 'Enabled' (Scored)

*PDF pages 448-449*

> **Derived for automation** (not CIS text): Turn off printing over HTTP = Enabled; HKLM\Software\Policies\Microsoft\Windows NT\Printers\DisableHTTPPrinting

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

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
Computer Configuration\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off printing over HTTP
```

#### Default Value

Not configured

#### References

1. CCE-33783-2

<a id="rec-18-7-19-1-8"></a>

### 18.7.19.1.8 (L2) Set 'Turn off Registration if URL connection is referring to Microsoft.com' to 'Enabled' (Scored)

*PDF pages 450-450*

> **Derived for automation** (not CIS text): Turn off Registration if URL connection is referring to Microsoft.com = Enabled; HKLM\Software\Policies\Microsoft\Windows\Registration Wizard Control:NoRegistration

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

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
Computer Configuration\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off Registration if URL connection is referring to Microsoft.com
```

#### Default Value

Note Configured. If you disable or do not configure this policy setting, users can connect to Microsoft.com to complete the online Windows Registration.

<a id="rec-18-7-19-1-9"></a>

### 18.7.19.1.9 (L2) Set 'Turn off Search Companion content file updates' to 'Enabled' (Scored)

*PDF pages 451-452*

> **Derived for automation** (not CIS text): Turn off Search Companion content file updates = Enabled; HKLM\Software\Policies\Microsoft\SearchCompanion\DisableContentFileUpdates

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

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
Computer Configuration\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off Search Companion content file updates
```

#### Default Value

Not configured

#### References

1. CCE-33817-8

<a id="rec-18-7-19-1-10"></a>

### 18.7.19.1.10 (L2) Set 'Turn off the "Order Prints" picture task' to 'Enabled' (Scored)

*PDF pages 453-453*

> **Derived for automation** (not CIS text): Turn off the "Order Prints" picture task = Enabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer:NoOnlinePrintsWizard

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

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
Computer Configuration\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off the "Order Prints" picture task
```

#### Default Value

Not Configured.  If you disable or do not configure this policy setting, the task is displayed.

<a id="rec-18-7-19-1-11"></a>

### 18.7.19.1.11 (L2) Set 'Turn off the "Publish to Web" task for files and folders' to 'Enabled' (Scored)

*PDF pages 454-455*

> **Derived for automation** (not CIS text): Turn off the "Publish to Web" task for files and folders = Enabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer\NoPublishingWizard

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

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
Computer Configuration\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off the "Publish to Web" task for files and folders
```

#### Default Value

Not configured

#### References

1. CCE-33246-0

<a id="rec-18-7-19-1-12"></a>

### 18.7.19.1.12 (L2) Set 'Turn off the Windows Messenger Customer Experience Improvement Program' to 'Enabled' (Scored)

*PDF pages 456-457*

> **Derived for automation** (not CIS text): Turn off the Windows Messenger Customer Experience Improvement Program = Enabled; HKLM\Software\Policies\Microsoft\Messenger\Client\CEIP

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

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
Computer Configuration\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off the Windows Messenger Customer Experience Improvement Program
```

#### Default Value

Not configured

#### References

1. CCE-33957-2

<a id="rec-18-7-19-1-13"></a>

### 18.7.19.1.13 (L2) Set 'Turn off Windows Customer Experience Improvement Program' to 'Enabled' (Scored)

*PDF pages 458-458*

> **Derived for automation** (not CIS text): Turn off Windows Customer Experience Improvement Program = Enabled; HKLM\Software\Policies\Microsoft\SQMClient\Windows:CEIPEnable

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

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
Computer Configuration\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off Windows Customer Experience Improvement Program
```

#### Default Value

Not Configured If you do not configure this policy setting, users have the choice to opt in and allow information to be collected.

<a id="rec-18-7-19-1-14"></a>

### 18.7.19.1.14 (L2) Set 'Turn off Windows Error Reporting' to 'Enabled' (Scored)

*PDF pages 459-459*

> **Derived for automation** (not CIS text): Turn off Windows Error Reporting = Enabled; HKLM\Software\Policies\Microsoft\Windows\Windows Error Reporting:Disabled

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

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
Computer Configuration\Administrative Templates\System\Internet Communication Management\Internet Communication settings\Turn off Windows Error Reporting
```

#### Default Value

Not Configured. If you disable or do not configure this policy setting, the errors may be reported to Microsoft via the Internet or to a corporate file share.

## 18.7.20 iSCSI

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.21 KDC

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.22 Kerberos

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.23 Locale Services

This section contains recommendations for Locale Services settings.

<a id="rec-18-7-23-1"></a>

### 18.7.23.1 (L2) Set 'Disallow copying of user input methods to the system account for sign-in' to 'Enabled' (Scored)

*PDF pages 461-461*

> **Derived for automation** (not CIS text): Disallow copying of user input methods to the system account for sign-in = Enabled; HKLM\Software\Policies\Microsoft\Control Panel\International:BlockUserInputMethodsForSignIn

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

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
Computer Configuration\Administrative Templates\System\Locale Services\Disallow copying of user input methods to the system account for sign-in
```

#### Default Value

Not Configured. If the policy is Disabled or Not Configured, then the user will be able to use input methods enabled for their user account on the sign-in page.

## 18.7.24 Logon

This section contains recommendations related to the logon process and lock screen.

<a id="rec-18-7-24-1"></a>

### 18.7.24.1 (L1) Set 'Do not display network selection UI' to 'Enabled' (Scored)

*PDF pages 463-464*

> **Derived for automation** (not CIS text): Do not display network selection UI = Enabled; HKLM\Software\Policies\Microsoft\Windows\System\DontDisplayNetworkSelectionUI

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to control whether anyone can interact with available networks UI on the logon screen.

The recommended state for this setting is: `Enabled`.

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

To implement the recommended configuration state, set the following Group Policy setting to `Enabled`:

```
Computer Configuration\Administrative Templates\System\Logon\Do not display network selection UI
```

#### References

1. CCE-38353-9

<a id="rec-18-7-24-2"></a>

### 18.7.24.2 (L1) Set 'Do not enumerate connected users on domain-joined computers' to 'Enabled' (Scored)

*PDF pages 465-466*

> **Derived for automation** (not CIS text): Do not enumerate connected users on domain-joined computers = Enabled; HKLM\Software\Policies\Microsoft\Windows\System\DontEnumerateConnectedUsers

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting prevents connected users from being enumerated on domain-joined computers. If you enable this policy setting, the Logon UI will not enumerate any connected users on domain-joined computers. If you disable or do not configure this policy setting, connected users will be enumerated on domain-joined computers.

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
Computer Configuration\Administrative Templates\System\Logon\Do not enumerate connected users on domain-joined computers
```

#### Default Value

Not configured

<a id="rec-18-7-24-3"></a>

### 18.7.24.3 (L1) Set 'Enumerate local users on domain-joined computers' to 'Disabled' (Scored)

*PDF pages 467-467*

> **Derived for automation** (not CIS text): Enumerate local users on domain-joined computers = Disabled; HKLM\Software\Policies\Microsoft\Windows\System\EnumerateLocalUsers

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows local users to be enumerated on domain-joined computers. If you enable this policy setting, Logon UI will enumerate all local users on domain-joined computers. If you disable or do not configure this policy setting, the Logon UI will not enumerate local users on domain-joined computers.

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
Computer Configuration\Administrative Templates\System\Logon\Enumerate local users on domain-joined computers
```

#### Default Value

Not configured

<a id="rec-18-7-24-4"></a>

### 18.7.24.4 (L1) Set 'Turn off app notifications on the lock screen' to 'Enabled' (Scored)

*PDF pages 468-469*

> **Derived for automation** (not CIS text): Turn off app notifications on the lock screen = Enabled; HKLM\Software\Policies\Microsoft\Windows\System:DisableLockScreenAppNotifications

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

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
Computer Configuration\Administrative Templates\System\Logon\Turn off app notifications on the lock screen
```

#### Default Value

Not configured

<a id="rec-18-7-24-5"></a>

### 18.7.24.5 (L1) Set 'Turn on PIN sign-in' to 'Disabled' (Scored)

*PDF pages 470-470*

> **Derived for automation** (not CIS text): Turn on PIN sign-in = Disabled; HKLM\Software\Policies\Microsoft\Windows\System\AllowDomainPINLogon

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to control whether a domain user can sign in using a PIN. If you enable this policy setting, a domain user can set up and sign in with a PIN. If you disable or don't configure this policy setting, a domain user can't set up and use a PIN. Note that the user's domain password will be cached in the system vault when using this feature.

The recommended state for this setting is: `Disabled`.

#### Rationale

A PIN are created from a much smaller selection of characters than a password, so in most cases a PIN will be much less robust than a password.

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
Computer Configuration\Administrative Templates\System\Logon\Turn on PIN sign-in
```

#### Default Value

Not configured

## 18.7.25 Mitigation Options

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the group policy template "GroupPolicy.admx/adml" that is included with Microsoft's Windows 10 Administrative Templates.

## 18.7.26 Net Logon

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.27 Performance Control Panel

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the group policy template "PerfCenterCPL.admx/adml" that is included with Microsoft's Windows Vista, 2008, 7/2008R2 & 2012 Administrative Templates.

## 18.7.28 Power Management

This section contains recommendations for Power Management settings.

## 18.7.28.1 Button Settings

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.28.2 Hard Disk Settings

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.28.3 Notification Settings

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.28.4 Sleep Settings

This section contains recommendations related to Power Management Sleep mode.

<a id="rec-18-7-28-4-1"></a>

### 18.7.28.4.1 (L2) Set 'Require a password when a computer wakes (on battery)' to 'Enabled' (Scored)

*PDF pages 473-474*

> **Derived for automation** (not CIS text): Require a password when a computer wakes (on battery) = Enabled; HKLM\Software\Policies\Microsoft\Power\PowerSettings\0e796bdb-100d-47d6-a2d5-f7d2daa51f51\DCSettingIndex

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

#### Description

Specifies whether or not the user is prompted for a password when the system resumes from sleep.

The recommended state for this setting is: `Enabled`.

#### Rationale

Enabling this setting ensures that anyone who wakes an unattended computer from sleep state will have to provide logon credentials before they can access the system.

#### Impact

If you enable this policy, or if it is not configured, the user is prompted for a password when the system resumes from sleep. If you disable this policy, the user is not prompted for a password when the system resumes from sleep.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Power\PowerSettings\0e796bdb-100d-47d6-a2d5-f7d2daa51f51\DCSettingIndex
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Administrative Templates\System\Power Management\Sleep Settings\Require a password when a computer wakes (on battery)
```

#### Default Value

Not configured

#### References

1. CCE-33782-4

<a id="rec-18-7-28-4-2"></a>

### 18.7.28.4.2 (L2) Set 'Require a password when a computer wakes (plugged in)' to 'Enabled' (Scored)

*PDF pages 475-475*

> **Derived for automation** (not CIS text): Require a password when a computer wakes (plugged in) = Enabled; HKLM\Software\Policies\Microsoft\Power\PowerSettings\0e796bdb-100d-47d6-a2d5-f7d2daa51f51\ACSettingIndex

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

#### Description

Specifies whether or not the user is prompted for a password when the system resumes from sleep.

The recommended state for this setting is: `Enabled`.

#### Rationale

Enabling this setting ensures that anyone who wakes an unattended computer from sleep state will have to provide logon credentials before they can access the system.

#### Impact

If you enable this policy, or if it is not configured, the user is prompted for a password when the system resumes from sleep. If you disable this policy, the user is not prompted for a password when the system resumes from sleep.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Power\PowerSettings\0e796bdb-100d-47d6-a2d5-f7d2daa51f51\ACSettingIndex
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Administrative Templates\System\Power Management\Sleep Settings\Require a password when a computer wakes (plugged in)
```

#### Default Value

Not configured

## 18.7.29 Recovery

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.30 Remote Assistance

This section provides recommendation for configuring Remote Assistance settings.

<a id="rec-18-7-30-1"></a>

### 18.7.30.1 (L1) Set 'Configure Offer Remote Assistance' to 'Disabled' (Scored)

*PDF pages 477-478*

> **Derived for automation** (not CIS text): Configure Offer Remote Assistance = Disabled; HKLM\Software\policies\Microsoft\Windows NT\Terminal Services\fAllowUnsolicited

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to turn on or turn off Offer (Unsolicited) Remote Assistance on this computer. If you enable this policy setting, users on this computer can get help from their corporate technical support staff using Offer (Unsolicited) Remote Assistance. If you disable this policy setting, users on this computer cannot get help from their corporate technical support staff using Offer (Unsolicited) Remote Assistance. If you do not configure this policy setting, users on this computer cannot get help from their corporate technical support staff using Offer (Unsolicited) Remote Assistance. If you enable this policy setting, you have two ways to allow helpers to provide Remote Assistance: "Allow helpers to only view the computer" or "Allow helpers to remotely control the computer." When you configure this policy setting, you also specify the list of users or user groups that are allowed to offer remote assistance. To configure the list of helpers, click "Show." In the window that opens, you can enter the names of the helpers. Add each user or group one by one. When you enter the name of the helper user or user groups, use the following format: <Domain Name>\<User Name> or <Domain Name>\<Group Name> If you enable this policy setting, you should also enable firewall exceptions to allow Remote Assistance communications. The firewall exceptions required for Offer (Unsolicited) Remote Assistance depend on the version of Windows you are running. Windows Vista and later Enable the Remote Assistance exception for the domain profile. The exception must contain: Port 135:TCP %WINDIR%\System32\msra.exe %WINDIR%\System32\raserver.exe Windows XP with Service Pack 2 (SP2) and Windows XP Professional x64 Edition with Service Pack 1 (SP1) Port 135:TCP %WINDIR%\PCHealth\HelpCtr\Binaries\Helpsvc.exe %WINDIR%\PCHealth\HelpCtr\Binaries\Helpctr.exe %WINDIR%\System32\Sessmgr.exe For computers running Windows Server 2003 with Service Pack 1 (SP1) Port 135:TCP %WINDIR%\PCHealth\HelpCtr\Binaries\Helpsvc.exe %WINDIR%\PCHealth\HelpCtr\Binaries\Helpctr.exe Allow Remote Desktop Exception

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
Computer Configuration\Administrative Templates\System\Remote Assistance\Configure Offer Remote Assistance
```

#### Default Value

Not configured

<a id="rec-18-7-30-2"></a>

### 18.7.30.2 (L1) Set 'Configure Solicited Remote Assistance' to 'Disabled' (Scored)

*PDF pages 479-480*

> **Derived for automation** (not CIS text): Configure Solicited Remote Assistance = Disabled; HKLM\Software\policies\Microsoft\Windows NT\Terminal Services\fAllowToGetHelp

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to turn on or turn off Solicited (Ask for) Remote Assistance on this computer. If you enable this policy setting, users on this computer can use email or file transfer to ask someone for help. Also, users can use instant messaging programs to allow connections to this computer, and you can configure additional Remote Assistance settings. If you disable this policy setting, users on this computer cannot use email or file transfer to ask someone for help. Also, users cannot use instant messaging programs to allow connections to this computer. If you do not configure this policy setting, users can turn on or turn off Solicited (Ask for) Remote Assistance themselves in System Properties in Control Panel. Users can also configure Remote Assistance settings. If you enable this policy setting, you have two ways to allow helpers to provide Remote Assistance: "Allow helpers to only view the computer" or "Allow helpers to remotely control the computer." The "Maximum ticket time" policy setting sets a limit on the amount of time that a Remote Assistance invitation created by using email or file transfer can remain open. The "Select the method for sending email invitations" setting specifies which email standard to use to send Remote Assistance invitations. Depending on your email program, you can use either the Mailto standard (the invitation recipient connects through an Internet link) or the SMAPI (Simple MAPI) standard (the invitation is attached to your email message). This policy setting is not available in Windows Vista since SMAPI is the only method supported. If you enable this policy setting you should also enable appropriate firewall exceptions to allow Remote Assistance communications.

The recommended state for this setting is: `Disabled`.

#### Rationale

There is slight risk that a rogue administrator will gain access to another user's desktop session, however, they cannot connect to a user's computer unannounced or control it without permission from the user. When an expert tries to connect, the user can still choose to deny the connection or give the expert view-only privileges. The user must explicitly click the Yes button to allow the expert to remotely control the workstation.

#### Impact

If you enable this policy, users on this computer can use e-mail or file transfer to ask someone for help. Also, users can use instant messaging programs to allow connections to this computer, and you can configure additional Remote Assistance settings. If you disable this policy, users on this computer cannot use e-mail or file transfer to ask someone for help. Also, users cannot use instant messaging programs to allow connections to this computer. If you don't configure this policy, users can enable or disable Solicited (Ask for) Remote Assistance themselves in System Properties in Control Panel. Users can also configure Remote Assistance settings.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\policies\Microsoft\Windows NT\Terminal Services\fAllowToGetHelp
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Administrative Templates\System\Remote Assistance\Configure Solicited Remote Assistance
```

#### Default Value

Not configured

## 18.7.31 Remote Procedure Call

This section contains recommendations related to Remote Procedure Call.

<a id="rec-18-7-31-1"></a>

### 18.7.31.1 (L1) Set 'Enable RPC Endpoint Mapper Client Authentication' to 'Enabled' (Scored)

*PDF pages 481-482*

> **Derived for automation** (not CIS text): Enable RPC Endpoint Mapper Client Authentication = Enabled; HKLM\Software\Policies\Microsoft\Windows NT\Rpc\EnableAuthEpResolution

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting controls whether RPC clients authenticate with the Endpoint Mapper Service when the call they are making contains authentication information. The Endpoint Mapper Service on computers running Windows NT4 (all service packs) cannot process authentication information supplied in this manner.

If you disable this policy setting, RPC clients will not authenticate to the Endpoint Mapper Service, but they will be able to communicate with the Endpoint Mapper Service on Windows NT4 Server.

If you enable this policy setting, RPC clients will authenticate to the Endpoint Mapper Service for calls that contain authentication information. Clients making such calls will not be able to communicate with the Windows NT4 Server Endpoint Mapper Service.

If you do not configure this policy setting, it remains disabled. RPC clients will not authenticate to the Endpoint Mapper Service, but they will be able to communicate with the Windows NT4 Server Endpoint Mapper Service.

**Note:** This policy will not be applied until the system is rebooted.

The recommended state for this setting is: `Enabled`.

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

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Administrative Templates\System\Remote Procedure Call\Enable RPC Endpoint Mapper Client Authentication
```

#### Default Value

Not configured

<a id="rec-18-7-31-2"></a>

### 18.7.31.2 (L2) Set 'Restrict Unauthenticated RPC clients' to 'Enabled:Authenticated' (Scored)

*PDF pages 483-484*

> **Derived for automation** (not CIS text): Restrict Unauthenticated RPC clients = Enabled:Authenticated; HKLM\Software\Policies\Microsoft\Windows NT\Rpc\RestrictRemoteClients

#### Profile Applicability

  Level 2 - Member Server

#### Description

This policy setting controls how the RPC server runtime handles unauthenticated RPC clients connecting to RPC servers.

This policy setting impacts all RPC applications. In a domain environment this policy setting should be used with caution as it can impact a wide range of functionality including group policy processing itself. Reverting a change to this policy setting can require manual intervention on each affected machine. **This policy setting should never be applied to a** **domain controller.**

If you disable this policy setting, the RPC server runtime uses the value of "Authenticated" on Windows Client, and the value of "None" on Windows Server versions that support this policy setting.

If you do not configure this policy setting, it remains disabled. The RPC server runtime will behave as though it was enabled with the value of "Authenticated" used for Windows Client and the value of "None" used for Server SKUs that support this policy setting.

If you enable this policy setting, it directs the RPC server runtime to restrict unauthenticated RPC clients connecting to RPC servers running on a machine. A client will be considered an authenticated client if it uses a named pipe to communicate with the server or if it uses RPC Security. RPC Interfaces that have specifically requested to be accessible by unauthenticated clients may be exempt from this restriction, depending on the selected value for this policy setting.

-- "**None**" allows all RPC clients to connect to RPC Servers running on the machine on which the policy setting is applied. -- "**Authenticated**" allows only authenticated RPC Clients (per the definition above) to connect to RPC Servers running on the machine on which the policy setting is applied.

Exemptions are granted to interfaces that have requested them. -- "**Authenticated without exceptions**" allows only authenticated RPC Clients (per the definition above) to connect to RPC Servers running on the machine on which the policy setting is applied. No exceptions are allowed. **This value has the potential to cause** **serious problems and is not recommended.**

**Note:** This policy setting will not be applied until the system is rebooted.

The recommended state for this setting is: `Enabled:Authenticated`.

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

To establish the recommended configuration via GP, set the following UI path to `Enabled`, then set the `RPC Runtime Unauthenticated Client Restriction to Apply:` option to `Authenticated`:

```
Computer Configuration\Administrative Templates\System\Remote Procedure Call\Restrict Unauthenticated RPC clients
```

#### Default Value

Not configured

## 18.7.32 Removable Storage Access

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.33 Scripts

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.34 Server Manager

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.35 Shutdown

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.36 Shutdown Options

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.37 System Restore

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.38 Troubleshooting and Diagnostics

This section contains recommendations related to Troubleshooting and Diagnostics.

## 18.7.38.1 Application Compatibility Diagnostics

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.38.2 Corrupted File Recovery

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.38.3 Disk Diagnostic

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.38.4 Fault Tolerant Heap

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.38.5 Microsoft Support Diagnostic Tool

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.38.6 MSI Corrupted File Recovery

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.38.7 Scheduled Maintenance

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the group policy template "sdiagschd.admx/adml" that is included with Microsoft's Windows 7/2008R2, 8/2012, 8.1/2012R2 and Windows 10 Administrative Templates.

## 18.7.38.8 Scripted Diagnostics

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.38.9 Windows Boot Performance Diagnostics

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.38.10 Windows Memory Leak Diagnosis

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.38.11 Windows Performance PerfTrack

This section contains recommendations related to Windows Performance PerfTrack.

<a id="rec-18-7-38-11-1"></a>

### 18.7.38.11.1 (L2) Set 'Enable/Disable PerfTrack' to 'Disabled' (Scored)

*PDF pages 488-488*

> **Derived for automation** (not CIS text): Enable/Disable PerfTrack = Disabled; HKLM\Software\Policies\Microsoft\Windows\WDI\{9c5a40da-b965-4fc3-8781-88dd50a6299d}:ScenarioExecutionEnabled

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

#### Description

This policy setting specifies whether to enable or disable tracking of responsiveness events.

The recommended state for this setting is: `Disabled`.

#### Rationale

When enabled the aggregated data of a given event will be transmitted to Microsoft.  The option exists to restrict this feature for a specific user, set the consent level, and designate specific programs for which error reports could be sent.  However, centrally restricting the ability to execute PerfTrack to limit the potential for unauthorized or undesired usage, data leakage, or unintentional communications is highly recommended.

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
Computer Configuration\Administrative Templates\System\Troubleshooting and Diagnostics\Windows Performance PerfTrack\Enable/Disable PerfTrack
```

#### Default Value

If you do not configure this policy setting, the DPS will enable Windows Performance PerfTrack by default.

## 18.7.39 Trusted Platform Module Services

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.40 User Profiles

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.41 Windows File Protection

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.7.42 Windows HotStart

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the group policy template "HotStart.admx/adml" that is included with Microsoft's Windows Vista, 2008, 7/2008R2 & 8/2012 Administrative Templates.

## 18.7.43 Windows Time Service

This section contains recommendations related to the Windows Time Service.

## 18.7.43.1 Time Providers

This section contains recommendations related to Time Providers.

<a id="rec-18-7-43-1-1"></a>

### 18.7.43.1.1 (L2) Set 'Enable Windows NTP Client' to 'Enabled' (Scored)

*PDF pages 490-490*

> **Derived for automation** (not CIS text): Enable Windows NTP Client = Enabled; HKLM\SOFTWARE\Policies\Microsoft\W32Time\TimeProviders\NtpClient:Enabled

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

#### Description

This policy setting specifies whether the Windows NTP Client is enabled.  Enabling the Windows NTP Client allows your computer to synchronize its computer clock with other NTP servers. You might want to disable this service if you decide to use a third-party time provider.

The recommended state for this setting is: `Enabled`.

#### Rationale

A reliable and accurate account of time is important for a number of services and security requirements, including but not limited to distributed applications, authentication services, multi-user databases and logging services. The use of an NTP client (with secure operation) establishes  functional accuracy and is a focal point when reviewing security relevant events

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
Computer Configuration\Administrative Templates\System\Windows Time Service\Time Providers\Enable Windows NTP Client
```

#### Default Value

Not Configured,  the local computer clock does not synchronize time with NTP servers.

<a id="rec-18-7-43-1-2"></a>

### 18.7.43.1.2 (L2) Set 'Enable Windows NTP Server' to 'Disabled' (Scored)

*PDF pages 491-491*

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
Computer Configuration\Administrative Templates\System\Windows Time Service\Time Providers\Enable Windows NTP Server
```

#### Default Value

Not Configured

## 18.8 Windows Components

This section contains recommendations for Windows Component settings.

## 18.8.1 Active Directory Federation Services

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the group policy template "adfs.admx/adml" that is included with Microsoft's Windows Vista, 2008, 7/2008R2 & 8/2012 Administrative Templates.

## 18.8.2 ActiveX Installer Service

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.3 Add features to Windows 8 / 8.1 / 10

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the group policy template "WindowsAnytimeUpgrade.admx/adml" that is included with Microsoft's Windows 8/2012, 8.1/2012R2 and Windows 10 Administrative Templates.

## 18.8.4 App Package Deployment

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.5 App runtime

This section contains recommendations for App runtime settings.

<a id="rec-18-8-5-1"></a>

### 18.8.5.1 (L1) Set 'Allow Microsoft accounts to be optional' to 'Enabled' (Scored)

*PDF pages 493-494*

> **Derived for automation** (not CIS text): Allow Microsoft accounts to be optional = Enabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System:MSAOptional

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting lets you control whether Microsoft accounts are optional for Windows Store apps that require an account to sign in. This policy only affects Windows Store apps that support it. If you enable this policy setting, Windows Store apps that typically require a Microsoft account to sign in will allow users to sign in with an enterprise account instead. If you disable or do not configure this policy setting, users will need to sign in with a Microsoft account.

The recommended state for this setting is: `Enabled`.

#### Rationale

Enabling this setting allows an organization to their enterprise user accounts vice Microsoft accounts when accessing Windows store apps. This provides the organization with greater control over relevant credentials. Microsoft accounts cannot be centrally managed and as such enterprise credential security policies cannot be applied to them, which could put any information accessed by using Microsoft accounts at risk.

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
Computer Configuration\Administrative Templates\Windows Components\App runtime\Allow Microsoft accounts to be optional
```

#### References

1. CCE-38354-7

## 18.8.6 Application Compatibility

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.7 AutoPlay Policies

This section contains recommendations for AutoPlay policies.

<a id="rec-18-8-7-1"></a>

### 18.8.7.1 (L2) Set 'Disallow Autoplay for non-volume devices' to 'Enabled' (Scored)

*PDF pages 495-495*

> **Derived for automation** (not CIS text): Disallow Autoplay for non-volume devices = Enabled; HKLM\Software\Policies\Microsoft\Windows\Explorer:NoAutoplayfornonVolume

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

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
Computer Configuration\Administrative Templates\Windows Components\AutoPlay Policies\Disallow Autoplay for non-volume devices
```

#### Default Value

Not Configured.  If you disable or do not configure this policy setting, AutoPlay is enabled for non-volume devices.

<a id="rec-18-8-7-2"></a>

### 18.8.7.2 (L1) Set 'Turn off Autoplay' to 'Enabled:All drives' (Scored)

*PDF pages 496-497*

> **Derived for automation** (not CIS text): Turn off Autoplay = Enabled:All drives; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer\NoDriveTypeAutoRun

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

Autoplay starts to read from a drive as soon as you insert media in the drive, which causes the setup file for programs or audio media to start immediately. An attacker could use this feature to launch a program to damage the computer or data on the computer. You can enable the Turn off Autoplay setting to disable the Autoplay feature. Autoplay is disabled by default on some removable drive types, such as floppy disk and network drives, but not on CD-ROM drives. Note You cannot use this policy setting to enable Autoplay on computer drives in which it is disabled by default, such as floppy disk and network drives.

The recommended state for this setting is: `Enabled:All drives`.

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

To establish the recommended configuration via GP, set the following UI path to `Enabled`, then set the `Turn off Autoplay on` option to `All drives`:

```
Computer Configuration\Administrative Templates\Windows Components\AutoPlay Policies\Turn off Autoplay
```

#### Default Value

Not configured

#### References

1. CCE-36875-3

## 18.8.8 Backup

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the group policy template "WindowsBackup.admx/adml" that is included with Microsoft's Windows Vista, 2008, 7/2008R2, 8/2012 and 8.1/2012R2 Administrative Templates, or the group policy template "UserDataBackup.admx/adml" included with Microsoft's Windows 10 Administrative Templates.

## 18.8.9 Biometrics

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.10 BitLocker Drive Encryption

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.11 Credential User Interface

This section contains recommendations related to the Credential User Interface.

<a id="rec-18-8-11-1"></a>

### 18.8.11.1 (L1) Set 'Do not display the password reveal button' to 'Enabled' (Scored)

*PDF pages 498-499*

> **Derived for automation** (not CIS text): Do not display the password reveal button = Enabled; HKLM\Software\Policies\Microsoft\Windows\CredUI:DisablePasswordReveal

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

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
Computer Configuration\Administrative Templates\Windows Components\Credential User Interface\Do not display the password reveal button
```

#### Default Value

By default the password reveal button is displayed after a user types a password in the password entry text box. To display the password click the password reveal button.

<a id="rec-18-8-11-2"></a>

### 18.8.11.2 (L1) Set 'Enumerate administrator accounts on elevation' to 'Disabled' (Scored)

*PDF pages 500-501*

> **Derived for automation** (not CIS text): Enumerate administrator accounts on elevation = Disabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\CredUI\EnumerateAdministrators

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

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
Computer Configuration\Administrative Templates\Windows Components\Credential User Interface\Enumerate administrator accounts on elevation
```

#### Default Value

Disabled

#### References

1. CCE-35194-0

<a id="rec-18-8-11-3"></a>

### 18.8.11.3 (L2) Set 'Require trusted path for credential entry' to 'Enabled' (Scored)

*PDF pages 502-503*

> **Derived for automation** (not CIS text): Require trusted path for credential entry = Enabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\CredUi:EnableSecureCredentialPrompting

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

#### Description

If you enable this policy setting, users are required to enter Windows credentials on the Secure Desktop by means of the trusted path mechanism. This means that before entering account and password information to authorize an elevation request, a user first need to press CTRL+ALT+DEL.

The recommended state for this setting is: `Enabled`.

#### Rationale

Requiring the use of a trusted path helps prevent a Trojan horse or other types of malicious code from stealing the user's Windows credentials.

#### Impact

If you disable or do not configure this policy setting, users can enter Windows credentials within the user's desktop session, potentially allowing malicious code access to the user's Windows credentials.

NOTE: Enabling this setting prevents users on Windows Vista / Windows Server 2008 or newer OSes from making a Remote Desktop Protocol (RDP) connection to a Windows XP or Windows Server 2003 computer, as the older OSes do not support Credential Security Service Provider (CredSSP). More information is available at MSKB 947224.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\CredUi:EnableSecureCredentialPrompting
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Administrative Templates\Windows Components\Credential User Interface\Require trusted path for credential entry
```

#### Default Value

Not Configured.  If you disable or do not configure this policy setting, users will enter Windows credentials within the user's desktop session, potentially allowing malicious code access to the user's Windows credentials.

## 18.8.12 Data Collection and Preview Builds

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the group policy templates "allowbuildpreview.admx/adml" and "datacollection.admx/adml" that are included with Microsoft's Windows 10 Administrative Templates.

## 18.8.13 Delivery Optimization

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the group policy template "DeliveryOptimization.admx/adml" that is included with Microsoft's Windows 10 Administrative Templates.

## 18.8.14 Desktop Gadgets

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.15 Desktop Window Manager

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.16 Device and Driver Compatibility

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.17 Device Registration

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the group policy template "WorkplaceJoin.admx/adml" that is included with Microsoft's Windows 10 Administrative Templates.

## 18.8.18 Digital Locker

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.19 Edge UI

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.20 EMET

This section contains recommendations for configuring the Enhanced Mitigation Experience Toolkit (EMET).

The Group Policy settings contained within this section are provided by the group policy template "EMET.admx/adml" that is included with Microsoft EMET.

<a id="rec-18-8-20-1"></a>

### 18.8.20.1 (L1) Ensure EMET is installed (Scored)

*PDF pages 505-505*

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

The Enhanced Mitigation Experience Toolkit (EMET) is free, supported, software developed by Microsoft that allows an enterprise to apply exploit mitigations to applications that run on Windows.

#### Rationale

EMET mitigations help reduce the reliability of exploits that target vulnerable software running on Windows

#### Audit

Navigate to `Control Panel\Program\Programs and Features` and confirm "EMET 5.2" or higher is listed in the `Name` column.

#### Remediation

Install EMET 5.2 or higher.

<a id="rec-18-8-20-2"></a>

### 18.8.20.2 (L1) Set 'Default Protections for Internet Explorer' to 'Enabled' (Scored)

*PDF pages 506-506*

> **Derived for automation** (not CIS text): Default Protections for Internet Explorer = Enabled; HKLM\Software\Policies\Microsoft\EMET\Defaults\IE

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This settings determine if EMET mitigations are applied to Internet Explorer.

The recommended state for this setting is: `Enabled`.

#### Rationale

Applying EMET mitigations to Internet Explorer will help reduce the reliability of exploits that target it.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\EMET\Defaults\IE

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Administrative Templates\Windows Components\EMET\Default Protections for Internet Explorer
```

**Note:** This GPME/LGPE path does not exist by default. An additional ADMX template (EMET.admx/.adml) is required (included with Microsoft EMET).

#### References

1. CCE-38428-9

<a id="rec-18-8-20-3"></a>

### 18.8.20.3 (L1) Set 'Default Protections for Popular Software' to 'Enabled' (Scored)

*PDF pages 507-507*

> **Derived for automation** (not CIS text): Default Protections for Popular Software = Enabled

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This settings determine if EMET mitigations are applied to other popular software.

The recommended state for this setting is: `Enabled`.

#### Rationale

Applying EMET mitigations to popular software packages will help reduce the reliability of exploits that target them.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Administrative Templates\Windows Components\EMET\Default Protections for Popular Explorer
```

**Note:** This GPME/LGPE path does not exist by default. An additional ADMX template (EMET.admx/.adml) is required (included with Microsoft EMET).

<a id="rec-18-8-20-4"></a>

### 18.8.20.4 (L1) Set 'Default Protections for Recommended Software' to 'Enabled' (Scored)

*PDF pages 508-508*

> **Derived for automation** (not CIS text): Default Protections for Recommended Software = Enabled

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This settings determine if recommended EMET mitigations are applied to WordPad, applications that are part of the Microsoft Office suite, Adobe Acrobat, Adobe Reader, and Oracle Java.

The recommended state for this setting is: `Enabled`.

#### Rationale

Applying EMET mitigations to Internet Explorer will help reduce the reliability of exploits that target it.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:`

```
Computer Configuration\Administrative Templates\Windows Components\EMET\Default Protections for Recommended Software
```

**Note:** This GPME/LGPE path does not exist by default. An additional ADMX template (EMET.admx/.adml) is required (included with Microsoft EMET).

#### References

1. CCE-38433-9

<a id="rec-18-8-20-5"></a>

### 18.8.20.5 (L1) Set 'System ASLR' to 'Enabled:Application Opt-In' (Scored)

*PDF pages 509-509*

> **Derived for automation** (not CIS text): System ASLR = Enabled:Application Opt-In; HKLM\Software\Policies\Microsoft\EMET\SysSettings\ASLR

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This setting determines how applications become enrolled in address space layout randomization (ASLR).

The recommended state for this setting is: `Enabled:Application Opt-In`.

#### Rationale

ASLR reduces the predictability of process memory, which in-turn helps reduce the reliability of exploits targeting memory corruption vulnerabilities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\EMET\SysSettings\ASLR
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:Application Opt-In`:

```
Computer Configuration\Administrative Templates\Windows Components\EMET\System ASLR
```

**Note:** This GPME/LGPE path does not exist by default. An additional ADMX template (EMET.admx/.adml) is required (included with Microsoft EMET).

<a id="rec-18-8-20-6"></a>

### 18.8.20.6 (L1) Set 'System DEP' to 'Enabled:Application Opt-Out' (Scored)

*PDF pages 510-510*

> **Derived for automation** (not CIS text): System DEP = Enabled:Application Opt-Out; HKLM\Software\Policies\Microsoft\EMET\SysSettings\DEP

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This setting determines how applications become enrolled in data execution protection (DEP).

The recommended state for this setting is: `Enabled:Application Opt-Out`.

#### Rationale

DEP marks pages of application memory as non-executable, which reduces a given exploit's ability to run attacker-controlled code.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\EMET\SysSettings\DEP
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:Application Opt-Out`:

```
Computer Configuration\Administrative Templates\Windows Components\EMET\System DEP
```

**Note:** This GPME/LGPE path does not exist by default. An additional ADMX template (EMET.admx/.adml) is required (included with Microsoft EMET).

<a id="rec-18-8-20-7"></a>

### 18.8.20.7 (L1) Set 'System SEHOP' to 'Enabled:Application Opt-Out' (Scored)

*PDF pages 511-511*

> **Derived for automation** (not CIS text): System SEHOP = Enabled:Application Opt-Out; HKLM\Software\Policies\Microsoft\EMET\SysSettings\SEHOP

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This setting determines how applications become enrolled in structured exception handler overwrite protection (SEHOP).

The recommended state for this setting is: `Enabled:Application Opt-Out`.

#### Rationale

When a software component suffers from a memory corruption vulnerability, an exploit may be able to overwrite memory that contains data structures that control how the software handles exceptions. By corrupting these structures in a controlled manner, an exploit may be able to execute arbitrary code. SEHOP verifies the integrity of those structures before they are use to handle exceptions, which reduces the reliability of exploits that leverage structured exception handler overwrites.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\EMET\SysSettings\SEHOP
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:Application Opt-Out`:

```
Computer Configuration\Administrative Templates\Windows Components\EMET\System SEHOP
```

**Note:** This GPME/LGPE path does not exist by default. An additional ADMX template (EMET.admx/.adml) is required (included with Microsoft EMET).

## 18.8.21 Event Forwarding

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.22 Event Log Service

This section contains recommendations for configuring the Event Log Service.

## 18.8.22.1 Application

This section contains recommendations for configuring the Application Event Log.

<a id="rec-18-8-22-1-1"></a>

### 18.8.22.1.1 (L1) Set 'Application: Control Event Log behavior when the log file reaches its maximum size' to 'Disabled' (Scored)

*PDF pages 513-514*

> **Derived for automation** (not CIS text): Application: Control Event Log behavior when the log file reaches its maximum size = Disabled; HKLM\Software\Policies\Microsoft\Windows\EventLog\Application\Retention

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting controls Event Log behavior when the log file reaches its maximum size. If you enable this policy setting and a log file reaches its maximum size, new events are not written to the log and are lost. If you disable or do not configure this policy setting and a log file reaches its maximum size, new events overwrite old events. **Note:** Old events may or may not be retained according to the "Backup log automatically when full"� policy setting.

The recommended state for this setting is: `Disabled`.

#### Rationale

If new events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users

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
Computer Configuration\Administrative Templates\Windows Components\Event Log Service\Application\Control Event Log behavior when the log file reaches its maximum size
```

#### Default Value

Disabled

#### References

1. CCE-37775-4

<a id="rec-18-8-22-1-2"></a>

### 18.8.22.1.2 (L1) Set 'Application: Maximum Log Size (KB)' to 'Enabled:32,768 or greater' (Scored)

*PDF pages 515-516*

> **Derived for automation** (not CIS text): Application: Maximum Log Size (KB) = Enabled:32,768 or greater; HKLM\Software\Policies\Microsoft\Windows\EventLog\Application\MaxSize

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting specifies the maximum size of the log file in kilobytes. If you enable this policy setting, you can configure the maximum log file size to be between 1 megabyte (1,024 kilobytes) and 2 terabytes (2,147,483,647 kilobytes) in kilobyte increments. If you disable or do not configure this policy setting, the maximum size of the log file will be set to the locally configured value. This value can be changed by the local administrator using the Log Properties dialog and it defaults to 20 megabytes.

The recommended state for this setting is: `Enabled:32,768 or greater`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users

#### Impact

When event logs fill to capacity, they will stop recording information unless the retention method for each is set so that the computer will overwrite the oldest entries with the most recent ones. To mitigate the risk of loss of recent data, you can configure the retention method so that older events are overwritten as needed.

The consequence of this configuration is that older events will be removed from the logs. Attackers can take advantage of such a configuration, because they can generate a large number of extraneous events to overwrite any evidence of their attack. These risks can be somewhat reduced if you automate the archival and backup of event log data. Ideally, all specifically monitored events should be sent to a server that uses Microsoft System Center Operations Manager (SCOM) or some other automated monitoring tool. Such a configuration is particularly important because an attacker who successfully compromises a server could clear the Security log. If all events are sent to a monitoring server, then you will be able to gather forensic information about the attacker's activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\EventLog\Application\MaxSize
```

#### Remediation

To establish the recommended configuration via GP, set the following Group Policy setting to `Enabled`, then set the `Maximum Log Size (KB)` option to `32,768 or greater`:

```
Computer Configuration\Administrative Templates\Windows Components\Event Log Service\Application\Specify the maximum log file size (KB)
```

#### Default Value

20,480 KB

#### References

1. CCE-37948-7

## 18.8.22.2 Security

This section contains recommendations for configuring the Security Event Log.

<a id="rec-18-8-22-2-1"></a>

### 18.8.22.2.1 (L1) Set 'Security: Control Event Log behavior when the log file reaches its maximum size' to 'Disabled' (Scored)

*PDF pages 517-518*

> **Derived for automation** (not CIS text): Security: Control Event Log behavior when the log file reaches its maximum size = Disabled; HKLM\Software\Policies\Microsoft\Windows\EventLog\Security\Retention

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting controls Event Log behavior when the log file reaches its maximum size. If you enable this policy setting and a log file reaches its maximum size, new events are not written to the log and are lost. If you disable or do not configure this policy setting and a log file reaches its maximum size, new events overwrite old events. **Note:** Old events may or may not be retained according to the "Backup log automatically when full"� policy setting.

The recommended state for this setting is: `Disabled`.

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

To implement the recommended configuration state, set the following Group Policy setting to `Disabled`:

```
Computer Configuration\Administrative Templates\Windows Components\Event Log Service\Security\Control Event Log behavior when the log file reaches its maximum size
```

#### Default Value

Disabled

#### References

1. CCE-37145-0

<a id="rec-18-8-22-2-2"></a>

### 18.8.22.2.2 (L1) Set 'Security: Maximum Log Size (KB)' to 'Enabled:196,608 or greater' (Scored)

*PDF pages 519-520*

> **Derived for automation** (not CIS text): Security: Maximum Log Size (KB) = Enabled:196,608 or greater; HKLM\Software\Policies\Microsoft\Windows\EventLog\Security\MaxSize

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting specifies the maximum size of the log file in kilobytes. If you enable this policy setting, you can configure the maximum log file size to be between 1 megabyte (1,024 kilobytes) and 2 terabytes (2,147,483,647 kilobytes) in kilobyte increments. If you disable or do not configure this policy setting, the maximum size of the log file will be set to the locally configured value. This value can be changed by the local administrator using the Log Properties dialog and it defaults to 20 megabytes.

The recommended state for this setting is: `Enabled:196,608 or greater`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users

#### Impact

When event logs fill to capacity, they will stop recording information unless the retention method for each is set so that the computer will overwrite the oldest entries with the most recent ones. To mitigate the risk of loss of recent data, you can configure the retention method so that older events are overwritten as needed.

The consequence of this configuration is that older events will be removed from the logs. Attackers can take advantage of such a configuration, because they can generate a large number of extraneous events to overwrite any evidence of their attack. These risks can be somewhat reduced if you automate the archival and backup of event log data. Ideally, all specifically monitored events should be sent to a server that uses Microsoft System Center Operations Manager (SCOM) or some other automated monitoring tool. Such a configuration is particularly important because an attacker who successfully compromises a server could clear the Security log. If all events are sent to a monitoring server, then you will be able to gather forensic information about the attacker's activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\EventLog\Security\MaxSize
```

#### Remediation

To establish the recommended configuration via GP, set the following Group Policy setting to `Enabled`, then set the `Maximum Log Size (KB)` option to `196,608 or greater`:

```
Computer Configuration\Administrative Templates\Windows Components\Event Log Service\Security\Specify the maximum log file size (KB)
```

#### Default Value

20,480 KB

#### References

1. CCE-37695-4

## 18.8.22.3 Setup

This section contains recommendations for configuring the Setup Event Log.

<a id="rec-18-8-22-3-1"></a>

### 18.8.22.3.1 (L1) Set 'Setup: Control Event Log behavior when the log file reaches its maximum size' to 'Disabled' (Scored)

*PDF pages 521-522*

> **Derived for automation** (not CIS text): Setup: Control Event Log behavior when the log file reaches its maximum size = Disabled; HKLM\Software\Policies\Microsoft\Windows\EventLog\Setup\Retention

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting controls Event Log behavior when the log file reaches its maximum size. If you enable this policy setting and a log file reaches its maximum size, new events are not written to the log and are lost. If you disable or do not configure this policy setting and a log file reaches its maximum size, new events overwrite old events. Note: Old events may or may not be retained according to the "Backup log automatically when full"� policy setting.

The recommended state for this setting is: `Disabled`.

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
Computer Configuration\Administrative Templates\Windows Components\Event Log Service\Setup\Control Event Log behavior when the log file reaches its maximum size
```

#### Default Value

Disabled

#### References

1. CCE-34170-1

<a id="rec-18-8-22-3-2"></a>

### 18.8.22.3.2 (L1) Set 'Setup: Maximum Log Size (KB)' to 'Enabled:32,768 or greater' (Scored)

*PDF pages 523-524*

> **Derived for automation** (not CIS text): Setup: Maximum Log Size (KB) = Enabled:32,768 or greater; HKLM\Software\Policies\Microsoft\Windows\EventLog\Setup\MaxSize

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting specifies the maximum size of the log file in kilobytes. If you enable this policy setting, you can configure the maximum log file size to be between 1 megabyte (1,024 kilobytes) and 2 terabytes (2,147,483,647 kilobytes) in kilobyte increments. If you disable or do not configure this policy setting, the maximum size of the log file will be set to the locally configured value. This value can be changed by the local administrator using the Log Properties dialog and it defaults to 20 megabytes.

The recommended state for this setting is: `Enabled:32,768 or greater`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users

#### Impact

When event logs fill to capacity, they will stop recording information unless the retention method for each is set so that the computer will overwrite the oldest entries with the most recent ones. To mitigate the risk of loss of recent data, you can configure the retention method so that older events are overwritten as needed.

The consequence of this configuration is that older events will be removed from the logs. Attackers can take advantage of such a configuration, because they can generate a large number of extraneous events to overwrite any evidence of their attack. These risks can be somewhat reduced if you automate the archival and backup of event log data. Ideally, all specifically monitored events should be sent to a server that uses Microsoft System Center Operations Manager (SCOM) or some other automated monitoring tool. Such a configuration is particularly important because an attacker who successfully compromises a server could clear the Security log. If all events are sent to a monitoring server, then you will be able to gather forensic information about the attacker's activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\EventLog\Setup\MaxSize
```

#### Remediation

To establish the recommended configuration via GP, set the following Group Policy setting to `Enabled`, then set the `Maximum Log Size (KB)` option to `32,768 or greater`:

```
Computer Configuration\Administrative Templates\Windows Components\Event Log Service\Setup\Specify the maximum log file size (KB)
```

#### Default Value

20,480 KB

#### References

1. CCE-35091-8

## 18.8.22.4 System

This section contains recommendations for configuring the System Event Log.

<a id="rec-18-8-22-4-1"></a>

### 18.8.22.4.1 (L1) Set 'System: Control Event Log behavior when the log file reaches its maximum size' to 'Disabled' (Scored)

*PDF pages 525-526*

> **Derived for automation** (not CIS text): System: Control Event Log behavior when the log file reaches its maximum size = Disabled; HKLM\Software\Policies\Microsoft\Windows\EventLog\System\Retention

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting controls Event Log behavior when the log file reaches its maximum size. If you enable this policy setting and a log file reaches its maximum size, new events are not written to the log and are lost. If you disable or do not configure this policy setting and a log file reaches its maximum size, new events overwrite old events. **Note:** Old events may or may not be retained according to the "Backup log automatically when full"� policy setting.

The recommended state for this setting is: `Disabled`.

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

To implement the recommended configuration state, set the following Group Policy setting to `Disabled`:

```
Computer Configuration\Administrative Templates\Windows Components\Event Log Service\System\Control Event Log behavior when the log file reaches its maximum size
```

#### Default Value

Disabled

#### References

1. CCE-36160-0

<a id="rec-18-8-22-4-2"></a>

### 18.8.22.4.2 (L1) Set 'System: Maximum Log Size (KB)' to 'Enabled:32,768 or greater' (Scored)

*PDF pages 527-528*

> **Derived for automation** (not CIS text): System: Maximum Log Size (KB) = Enabled:32,768 or greater; HKLM\Software\Policies\Microsoft\Windows\EventLog\System\MaxSize

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting specifies the maximum size of the log file in kilobytes.If you enable this policy setting, you can configure the maximum log file size to be between 1 megabyte (1,024 kilobytes) and 2 terabytes (2,147,483,647 kilobytes) in kilobyte increments. If you disable or do not configure this policy setting, the maximum size of the log file will be set to the locally configured value. This value can be changed by the local administrator using the Log Properties dialog and it defaults to 20 megabytes.

The recommended state for this setting is: `Enabled:32,768 or greater`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users

#### Impact

When event logs fill to capacity, they will stop recording information unless the retention method for each is set so that the computer will overwrite the oldest entries with the most recent ones. To mitigate the risk of loss of recent data, you can configure the retention method so that older events are overwritten as needed.

The consequence of this configuration is that older events will be removed from the logs. Attackers can take advantage of such a configuration, because they can generate a large number of extraneous events to overwrite any evidence of their attack. These risks can be somewhat reduced if you automate the archival and backup of event log data. Ideally, all specifically monitored events should be sent to a server that uses Microsoft System Center Operations Manager (SCOM) or some other automated monitoring tool. Such a configuration is particularly important because an attacker who successfully compromises a server could clear the Security log. If all events are sent to a monitoring server, then you will be able to gather forensic information about the attacker's activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\EventLog\System\MaxSize
```

#### Remediation

To establish the recommended configuration via GP, set the following Group Policy setting to `Enabled`, then set the `Maximum Log Size (KB)` option to `32,768 or greater`:

```
Computer Configuration\Administrative Templates\Windows Components\Event Log Service\System\Specify the maximum log file size (KB)
```

#### Default Value

20,480 KB

#### References

1. CCE-36092-5

## 18.8.23 Event Logging

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the group policy template "eventlogging.admx/adml" that is included with Microsoft's Windows 10 Administrative Templates.

## 18.8.24 Event Viewer

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.25 Family Safety

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.26 File Explorer

This section contains recommendations to control the availability of options such as menu items and tabs in dialog boxes.

## 18.8.26.1 Previous Versions

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

<a id="rec-18-8-26-2"></a>

### 18.8.26.2 (L1) Set 'Configure Windows SmartScreen' to 'Enabled: Require approval from an administrator before running downloaded unknown software' (Scored)

*PDF pages 530-531*

> **Derived for automation** (not CIS text): Configure Windows SmartScreen = Enabled: Require approval from an administrator before running downloaded unknown software; HKLM\Software\Policies\Microsoft\Windows\System\EnableSmartScreen

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to manage the behavior of Windows SmartScreen. Windows SmartScreen helps keep PCs safer by warning users before running unrecognized programs downloaded from the Internet. Some information is sent to Microsoft about files and programs run on PCs with this feature enabled. If you enable this policy setting, Windows SmartScreen behavior may be controlled by setting one of the following options:

 Require approval from an administrator before running downloaded unknown software  Give user a warning before running downloaded unknown software  Turn off SmartScreen

If you disable or do not configure this policy setting, Windows SmartScreen behavior is managed by administrators on the PC by using Windows SmartScreen Settings in Action Center.

The recommended state for this setting is: `Enabled: Require approval from an` `administrator before running downloaded unknown software`.

#### Rationale

Windows SmartScreen helps keep PCs safer by warning users before running unrecognized programs downloaded from the Internet. However, due to the fact that some information is sent to Microsoft about files and programs run on PCs some organizations may prefer to disable it.

#### Impact

Only administrators will be able to run unrecognized programs downloaded from the Internet. If users with a standard account try, they won't be able to unless they get an administrator to authorise it.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\System\EnableSmartScreen
```

#### Remediation

To establish the recommended configuration via GP, set the following Group Policy setting to `Enabled`, then set the `Pick one of the following settings` option to `Require` `approval from an administrator before running downloaded unknown software`:

```
Computer Configuration\Administrative Templates\Windows Components\File Explorer\Configure Windows SmartScreen
```

#### Default Value

Not configured

<a id="rec-18-8-26-3"></a>

### 18.8.26.3 (L1) Set 'Turn off Data Execution Prevention for Explorer' to 'Disabled' (Scored)

*PDF pages 532-532*

> **Derived for automation** (not CIS text): Turn off Data Execution Prevention for Explorer = Disabled; HKLM\Software\Policies\Microsoft\Windows\Explorer\NoDataExecutionPrevention

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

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
Computer Configuration\Administrative Templates\Windows Components\File Explorer\Turn off Data Execution Prevention for Explorer
```

#### Default Value

Not configured

<a id="rec-18-8-26-4"></a>

### 18.8.26.4 (L2) Set 'Turn off heap termination on corruption' to 'Disabled' (Scored)

*PDF pages 533-533*

> **Derived for automation** (not CIS text): Turn off heap termination on corruption = Disabled; HKLM\Software\Policies\Microsoft\Windows\Explorer!NoHeapTerminationOnCorruption

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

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
HKLM\Software\Policies\Microsoft\Windows\Explorer!NoHeapTerminationOnCorruption
```

#### Remediation

To establish the recommended configuration via GP, set the following Group Policy setting to `Disabled`:

```
Computer Configuration\Administrative Templates\Windows Components\File Explorer\Turn off heap termination on corruption
```

#### Default Value

Default value is not configured.

<a id="rec-18-8-26-5"></a>

### 18.8.26.5 (L1) Set 'Turn off shell protocol protected mode' to 'Disabled' (Scored)

*PDF pages 534-535*

> **Derived for automation** (not CIS text): Turn off shell protocol protected mode = Disabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer:PreXPSP2ShellProtocolBehavior

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to configure the amount of functionality that the shell protocol can have. When using the full functionality of this protocol applications can open folders and launch files. The protected mode reduces the functionality of this protocol allowing applications to only open a limited set of folders. Applications are not able to open files with this protocol when it is in the protected mode. It is recommended to leave this protocol in the protected mode to increase the security of Windows.

The recommended state for this setting is: `Disabled`.

#### Rationale

Limiting the opening of of files and folders to a limited set reduces the attack surface of the system.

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
Computer Configuration\Administrative Templates\Windows Components\File Explorer\Turn off shell protocol protected mode
```

#### Default Value

If you do not configure this policy setting the protocol is in the protected mode allowing applications to only open a limited set of folders.

## 18.8.27 File History

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.28 Game Explorer

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.29 HomeGroup

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.30 Import Video

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the group policy template "CaptureWizard.admx/adml" that is included with Microsoft's Windows Vista & 2008 Administrative Templates.

## 18.8.31 Internet Explorer

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.32 Internet Information Services

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.33 Location and Sensors

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.34 Maintenance Scheduler

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.35 Microsoft Edge

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the group policy template "microsoftedge.admx/adml" that is included with Microsoft's Windows 10 Administrative Templates.

## 18.8.36 Microsoft Passport for Work

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the group policy template "passport.admx/adml" that is included with Microsoft's Windows 10 Administrative Templates.

## 18.8.37 NetMeeting

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.38 Network Access Protection

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the group policy template "NAPXPQec.admx/adml" that is included with Microsoft's Windows 2008, 7/2008R2, 8/2012 & 8.1/2012R2 Administrative Templates.

## 18.8.39 Network Projector

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.40 OneDrive (formerly SkyDrive)

This section contains recommendations related to OneDrive (formerly SkyDrive).

The Group Policy settings contained within this section are provided by the group policy template "SkyDrive.admx/adml" that is included with Microsoft's Windows 8.1/2012R2 and Windows 10 Administrative Templates.

<a id="rec-18-8-40-1"></a>

### 18.8.40.1 (L1) Set 'Prevent the usage of OneDrive for file storage' to 'Enabled' (Scored)

*PDF pages 538-538*

> **Derived for automation** (not CIS text): Prevent the usage of OneDrive for file storage = Enabled; HKLM\Software\Policies\Microsoft\Windows\Skydrive:DisableFileSync

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting lets you prevent apps and features from working with files on OneDrive.

The recommended state for this setting is: `Enabled`.

#### Rationale

Enabling this setting prevents users from accidentally uploading confidential or sensitive corporate information to OneDrive cloud service.

#### Impact

If you enable this policy setting: Users can't access OneDrive from the OneDrive app and file picker. Windows Store apps can't access OneDrive using the WinRT API. OneDrive doesn't appear in the navigation pane in File Explorer. OneDrive files aren't kept in sync with the cloud. Users can't automatically upload photos and videos from the camera roll folder. If you disable or do not configure this policy setting apps and features can work with OneDrive file storage.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\Skydrive:DisableFileSync
```

#### Remediation

To establish the recommended configuration via GP, set the following Group Policy setting to `Enabled`:

```
Computer Configuration\Administrative Templates\Windows Components\OneDrive
```

#### Default Value

The default value is not configured which the same as disable.

## 18.8.41 Online Assistance

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.42 Password Synchronization

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the group policy template "PswdSync.admx/adml" that is included with Microsoft's Windows Vista, 2008, 7/2008R2, 8/2012 & 8.1/2012R2 Administrative Templates.

## 18.8.43 Portable Operating System

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.44 Presentation Settings

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.45 Remote Desktop Services (formerly Terminal Services)

This section contains recommendations related to Remote Desktop Services (formerly Terminal Services).

## 18.8.45.1 RD Licensing

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.45.2 Remote Desktop Connection Client

This section contains recommendations for the Remote Desktop Connection Client.

## 18.8.45.2.1 RemoteFX USB Device Redirection

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

<a id="rec-18-8-45-2-2"></a>

### 18.8.45.2.2 (L1) Set 'Do not allow passwords to be saved' to 'Enabled' (Scored)

*PDF pages 540-541*

> **Derived for automation** (not CIS text): Do not allow passwords to be saved = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services\DisablePasswordSaving

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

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
Computer Configuration\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Connection Client\Do not allow passwords to be saved
```

#### Default Value

Disabled

#### References

1. CCE-34506-6

## 18.8.45.3 Remote Desktop Session Host

This section contains recommendations for the Remote Desktop Session Host.

## 18.8.45.3.1 Application Compatibility

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.45.3.2 Connections

This section contains recommendations for Connections to the Remote Desktop Session Host.

<a id="rec-18-8-45-3-2-1"></a>

### 18.8.45.3.2.1 (L2) Set 'Restrict Remote Desktop Services users to a single Remote Desktop Services session' to 'Enabled' (Scored)

*PDF pages 542-543*

> **Derived for automation** (not CIS text): Restrict Remote Desktop Services users to a single Remote Desktop Services session = Enabled; HKLM\Software\Policies\Microsoft\Windows NT\Terminal Services:fSingleSessionPerUser

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

#### Description

This policy setting allows you to restrict users to a single Remote Desktop Services session.

The recommended state for this setting is: `Enabled`.

#### Rationale

This setting ensures that users & administrators who Remote Desktop to a server will continue to use the same session - if they disconnect and reconnect, they will go back to the same session they were using before, preventing the creation of a second simultaneous session.  This both prevents unnecessary resource usage by having the server host unnecessary additional sessions (which would put extra load on the server) and also ensures a consistency of experience for the user.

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
Computer Configuration\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Session Host\Connections\Restrict Remote Desktop Services users to a single Remote Desktop Services session
```

#### Default Value

If you do not configure this policy setting,  this policy setting is not specified at the Group Policy level.

## 18.8.45.3.3 Device and Resource Redirection

This section contains recommendations related to Remote Desktop Session Host Device and Resource Redirection.

<a id="rec-18-8-45-3-3-1"></a>

### 18.8.45.3.3.1 (L2) Set 'Do not allow COM port redirection' to 'Enabled' (Scored)

*PDF pages 544-544*

> **Derived for automation** (not CIS text): Do not allow COM port redirection = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services:fDisableCcm

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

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
Computer Configuration\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Session Host\Device and Resource Redirection\Do not allow COM port redirection
```

#### Default Value

If you do not configure this policy setting, COM port redirection is not specified at the Group Policy level.

<a id="rec-18-8-45-3-3-2"></a>

### 18.8.45.3.3.2 (L1) Set 'Do not allow drive redirection' to 'Enabled' (Scored)

*PDF pages 545-546*

> **Derived for automation** (not CIS text): Do not allow drive redirection = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services\fDisableCdm

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting prevents users from sharing the local drives on their client computers to Terminal Servers that they access. Mapped drives appear in the session folder tree in Windows Explorer in the following format: \\TSClient\<driveletter>$ If local drives are shared they are left vulnerable to intruders who want to exploit the data that is stored on them.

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
Computer Configuration\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Session Host\Device and Resource Redirection\Do not allow drive redirection
```

#### Default Value

Disabled

#### References

1. CCE-34697-3

<a id="rec-18-8-45-3-3-3"></a>

### 18.8.45.3.3.3 (L2) Set 'Do not allow LPT port redirection' to 'Enabled' (Scored)

*PDF pages 547-547*

> **Derived for automation** (not CIS text): Do not allow LPT port redirection = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services:fDisableLPT

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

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
Computer Configuration\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Session Host\Device and Resource Redirection\Do not allow LPT port redirection
```

#### Default Value

By default, Remote Desktop Services allows LPT port redirection.

<a id="rec-18-8-45-3-3-4"></a>

### 18.8.45.3.3.4 (L2) Set 'Do not allow supported Plug and Play device redirection' to 'Enabled' (Scored)

*PDF pages 548-548*

> **Derived for automation** (not CIS text): Do not allow supported Plug and Play device redirection = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services:fDisablePNPRedir

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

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
Computer Configuration\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Session Host\Device and Resource Redirection\Do not allow supported Plug and Play device redirection
```

#### Default Value

By default, Remote Desktop Services allows redirection of supported Plug and Play devices

## 18.8.45.3.4 Licensing

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.45.3.5 Printer Redirection

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.45.3.6 Profiles

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.45.3.7 RD Connection Broker

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.45.3.8 Remote Session Environment

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.45.3.9 Security

This section contains recommendations related to Remote Desktop Session Host Security.

<a id="rec-18-8-45-3-9-1"></a>

### 18.8.45.3.9.1 (L1) Set 'Always prompt for password upon connection' to 'Enabled' (Scored)

*PDF pages 550-551*

> **Derived for automation** (not CIS text): Always prompt for password upon connection = Enabled; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services\fPromptForPassword

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting specifies whether Terminal Services always prompts the client computer for a password upon connection. You can use this policy setting to enforce a password prompt for users who log on to Terminal Services, even if they already provided the password in the Remote Desktop Connection client. By default, Terminal Services allows users to automatically log on if they enter a password in the Remote Desktop Connection client. Note If you do not configure this policy setting, the local computer administrator can use the Terminal Services Configuration tool to either allow or prevent passwords from being automatically sent.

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
Computer Configuration\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Session Host\Security\Always prompt for password upon connection
```

#### Default Value

Not configured

#### References

1. CCE-33960-6

<a id="rec-18-8-45-3-9-2"></a>

### 18.8.45.3.9.2 (L1) Set 'Require secure RPC communication' to 'Enabled' (Scored)

*PDF pages 552-553*

> **Derived for automation** (not CIS text): Require secure RPC communication = Enabled; HKLM\Software\Policies\Microsoft\Windows NT\Terminal Services:fEncryptRPCTraffic

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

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

<a id="rec-18-8-45-3-9-3"></a>

### 18.8.45.3.9.3 (L1) Set 'Set client connection encryption level: Encryption Level' to 'Enabled: High Level' (Scored)

*PDF pages 554-555*

> **Derived for automation** (not CIS text): Set client connection encryption level: Encryption Level = Enabled: High Level; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services\MinEncryptionLevel

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting specifies whether the computer that is about to host the remote connection will enforce an encryption level for all data sent between it and the client computer for the remote session.

The recommended state for this setting is `Enabled:High Level`.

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

To establish the recommended configuration via GP, set the following UI path to `Enabled:High Level`:

```
Computer Configuration\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Session Host\Security\Set client connection encryption level
```

#### Default Value

Not configured

#### References

1. CCE-36627-8

## 18.8.45.3.10 Session Time Limits

This section contains recommendations related to Remote Desktop Session Host Session Time Limits.

<a id="rec-18-8-45-3-10-1"></a>

### 18.8.45.3.10.1 (L2) Set 'Set time limit for active but idle Remote Desktop Services sessions' to 'Enabled (15 minutes or less)' (Scored)

*PDF pages 556-557*

> **Derived for automation** (not CIS text): Set time limit for active but idle Remote Desktop Services sessions = Enabled (15 minutes or less); HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services:MaxIdleTime

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

#### Description

This policy setting allows you to specify the maximum amount of time that an active Remote Desktop Services session can be idle (without user input) before it is automatically disconnected.

The recommended state for this setting is: `Enabled:15 minutes` or less.

#### Rationale

This setting helps to prevent active Remote Desktop sessions from tying up the computer for long periods of time while not in use, preventing computing resources from being consumed by large numbers of inactive sessions.  In addition, old, forgotten Remote Desktops session that are still active can cause password lockouts if the user's password has changed but the old session is still running. For systems that limit the number of connected users (e.g. servers in the default Administrative mode - 2 sessions only), other users' old but still active sessions can prevent another user from connecting, resulting in an effective denial of service.

#### Impact

If you enable this policy setting, you must select the desired time limit in the Idle session limit list. Remote Desktop Services will automatically disconnect active but idle sessions after the specified amount of time. The user receives a warning two minutes before the session disconnects, which allows the user to press a key or move the mouse to keep the session active. If you have a console session, idle session time limits do not apply.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services:MaxIdleTime
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`, and choose a value of `15 minutes` or less:

```
Computer Configuration\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Session Host\Session Time Limits\Set time limit for active but idle Remote Desktop Services sessions
```

#### Default Value

By default,  Remote Desktop Services allows sessions to remain active but idle for an unlimited amount of time.

<a id="rec-18-8-45-3-10-2"></a>

### 18.8.45.3.10.2 (L2) Set 'Set time limit for disconnected sessions' to 'Enabled (1 minute)' (Scored)

*PDF pages 558-559*

> **Derived for automation** (not CIS text): Set time limit for disconnected sessions = Enabled (1 minute); HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services:MaxDisconnectionTime

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

#### Description

This policy setting allows you to configure a time limit for disconnected Remote Desktop Services sessions.

The recommended state for this setting is: `Enabled:1 minute`.

#### Rationale

This setting helps to prevent active Remote Desktop sessions from tying up the computer for long periods of time while not in use, preventing computing resources from being consumed by large numbers of disconnected but still active sessions.  In addition, old, forgotten Remote Desktops session that are still active can cause password lockouts if the user's password has changed but the old session is still running. For systems that limit the number of connected users (e.g. servers in the default Administrative mode - 2 sessions only), other users' old but still active sessions can prevent another user from connecting, resulting in an effective denial of service. This setting is important to ensure a disconnected session is properly terminated.

#### Impact

If you enable this policy setting, disconnected sessions are deleted from the server after the specified amount of time. To enforce the default behavior that disconnected sessions are maintained for an unlimited time, select Never. If you have a console session, disconnected session time limits do not apply.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services:MaxDisconnectionTime
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Session Host\Session Time Limits\Set time limit for disconnected sessions
```

#### Default Value

By default, Remote Desktop Services allows users to disconnect from a Remote Desktop Services session without logging off and ending the session.

## 18.8.45.3.11 Temporary folders

This section contains recommendations related to Remote Desktop Session Host Session Temporary folders.

<a id="rec-18-8-45-3-11-1"></a>

### 18.8.45.3.11.1 (L1) Set 'Do not use temporary folders per session' to 'Disabled' (Scored)

*PDF pages 560-561*

> **Derived for automation** (not CIS text): Do not use temporary folders per session = Disabled; HKLM\Software\Policies\Microsoft\Windows NT\Terminal Services:PerSessionTempDir

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

By default, Remote Desktop Services creates a separate temporary folder on the RD Session Host server for each active session that a user maintains on the RD Session Host server. The temporary folder is created on the RD Session Host server in a Temp folder under the user's profile folder and is named with the "sessionid." This temporary folder is used to store individual temporary files.

To reclaim disk space, the temporary folder is deleted when the user logs off from a session.

The recommended state for this setting is: `Disabled`.

#### Rationale

By Disabling this setting you are keeping the cached data independent for each session, both reducing the chance of problems from shared cached data between sessions, and keeping possibly sensitive data separate to each user session.

#### Impact

If this setting is enabled, only one temporary folder is used for all remote sessions. If a communal temporary folder is used, it might be possible for users to access other users temporary folders.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.  This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows NT\Terminal Services : PerSessionTempDir
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Administrative Templates\Windows Components\Remote Desktop Services\Remote Desktop Session Host\Temporary Folders\Do not use temporary folders per session
```

#### Default Value

Default value is not configured which is the same as Disabled that allows the use of temporary folders.

## 18.8.46 RSS Feeds

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.47 Search

This section contains recommendations for Search settings.

The Group Policy settings contained within this section are provided by the group policy template "Search.admx/adml" that is included with Microsoft's Windows Vista, 2008, 7/2008R2, 8/2012, 8.1/2012R2 and Windows 10 Administrative Templates.

## 18.8.47.1 OCR

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the group policy template "SearchOCR.admx/adml" that is included with Microsoft's Windows 7/2008R2, 8/2012, 8.1/2012R2 and Windows 10 Administrative Templates.

<a id="rec-18-8-47-2"></a>

### 18.8.47.2 (L1) Set 'Allow indexing of encrypted files' to 'Disabled' (Scored)

*PDF pages 562-563*

> **Derived for automation** (not CIS text): Allow indexing of encrypted files = Disabled; HKLM\SOFTWARE\Policies\Microsoft\Windows\Windows Search\AllowIndexingEncryptedStoresOrItems

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows encrypted items to be indexed. If you enable this policy setting, indexing will attempt to decrypt and index the content (access restrictions will still apply). If you disable this policy setting, the search service components (including non-Microsoft components) are expected not to index encrypted items or encrypted stores. This policy setting is not configured by default. If you do not configure this policy setting, the local setting, configured through Control Panel, will be used. By default, the Control Panel setting is set to not index encrypted content.  When this setting is enabled or disabled, the index is rebuilt completely. Full volume encryption (such as BitLocker Drive Encryption or a non-Microsoft solution) must be used for the location of the index to maintain security for encrypted files.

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
Computer Configuration\Administrative Templates\Windows Components\Search\Allow indexing of encrypted files
```

#### References

1. CCE-38277-0

<a id="rec-18-8-47-3"></a>

### 18.8.47.3 (L2) Set 'Set what information is shared in Search' to 'Enabled' and 'Type of information' to 'Anonymous info' (Scored)

*PDF pages 564-564*

> **Derived for automation** (not CIS text): Set what information is shared in Search = Enabled' and 'Type of information' to 'Anonymous info; HKLM\SOFTWARE\Policies\Microsoft\Windows\Windows Search:ConnectedSearchPrivacy

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

#### Description

Various levels of information can be shared with Bing in Search, to include user information and location. Configuring this setting prevents users from selecting the level of information shared and enables the most restrictive selection.

The recommended state for this setting is: `Enabled:Anonymous info`.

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

To establish the recommended configuration via GP, set the following UI path to `Enabled` and `Type of information` to `Anonymous info`:

```
Computer Configuration\Administrative Templates\Windows Components\Search\Set what information is shared in Search
```

#### Default Value

Default value is not configured which is the same as Disabled.

## 18.8.48 Security Center

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.49 Server for NIS

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the group policy template "Snis.admx/adml" that is included with Microsoft's Windows Vista, 2008, 7/2008R2, 8/2012 & 8.1/2012R2 Administrative Templates.

## 18.8.50 Shutdown Options

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.51 Smart Card

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.52 Software Protection Platform

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the group policy template "avsvalidationgp.admx/adml" that is included with Microsoft's Windows 10 Administrative Templates.

## 18.8.53 Sound Recorder

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.54 Store

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the group policy template "WinStoreUI.admx/adml" that is included with Microsoft's Windows 8/2012 & 8.1/2012R2 Administrative Templates.

## 18.8.55 Sync your settings

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.56 Tablet PC

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.57 Task Scheduler

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.58 Text Input

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the group policy template "textinput.admx/adml" that is included with Microsoft's Windows 10 Administrative Templates.

## 18.8.59 Windows Calendar

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.60 Windows Color System

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.61 Windows Customer Experience Improvement Program

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.62 Windows Defender

This section contains recommendations related to Windows Defender.

## 18.8.62.1 Client Interface

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.62.2 Exclusions

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.62.3 MAPS

This section contains recommendations related to Microsoft MAPS.

<a id="rec-18-8-62-3-1"></a>

### 18.8.62.3.1 (L2) Set 'Join Microsoft MAPS' to 'Disabled' (Scored)

*PDF pages 568-569*

> **Derived for automation** (not CIS text): Join Microsoft MAPS = Disabled; HKLM\SOFTWARE\Policies\Microsoft\Windows Defender\Spynet:SpynetReporting

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

#### Description

This policy setting allows you to join Microsoft MAPS. Microsoft MAPS is the online community that helps you choose how to respond to potential threats. The community also helps stop the spread of new malicious software infections. You can choose to send basic or additional information about detected software. Additional information helps Microsoft create new definitions and help it to protect your computer.

Possible options are:(0x0) Disabled (default)(0x1) Basic membership(0x2) Advanced membership Basic membership will send basic information to Microsoft about software that has been detected including where the software came from the actions that you apply or that are applied automatically and whether the actions were successful. Advanced membership in addition to basic information will send more information to Microsoft about malicious software spyware and potentially unwanted software including the location of the software file names how the software operates and how it has impacted your computer.

The recommended state for this setting is: `Disabled`.

#### Rationale

This information can include things like location of detected items on your computer if harmful software was removed. The information will be automatically collected and sent. In some instances personal information might unintentionally be sent to Microsoft. However Microsoft will not use this information to identify you or contact you.

#### Impact

If you enable this setting you will join Microsoft MAPS with the membership specified. If you disable or do not configure this setting you will not join Microsoft MAPS.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows Defender\Spynet:SpynetReporting
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Administrative Templates\Windows Components\Windows Defender\MAPS
```

#### Default Value

Default value is not configured which is the same as disabled.

## 18.8.63 Windows Error Reporting

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.64 Windows Game Recording and Broadcasting

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the group policy template "gamedvr.admx/adml" that is included with Microsoft's Windows 10 Administrative Templates.

## 18.8.65 Windows Installer

This section contains recommendations related to Windows Installer.

<a id="rec-18-8-65-1"></a>

### 18.8.65.1 (L1) Set 'Always install with elevated privileges' to 'Disabled' (Scored)

*PDF pages 570-571*

> **Derived for automation** (not CIS text): Always install with elevated privileges = Disabled; HKLM\Software\Policies\Microsoft\Windows\Installer\AlwaysInstallElevated

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

Directs Windows Installer to use system permissions when it installs any program on the system. This setting extends elevated privileges to all programs. These privileges are usually reserved for programs that have been assigned to the user (offered on the desktop), assigned to the computer (installed automatically), or made available in Add or Remove Programs in Control Panel. This setting lets users install programs that require access to directories that the user might not have permission to view or change, including directories on highly restricted computers.

If you disable this setting or do not configure it, the system applies the current user's permissions when it installs programs that a system administrator does not distribute or offer.

Note: This setting appears both in the Computer Configuration (this recommendation) and User Configuration (see recommendation 19.7.35.1) folders. To make this setting effective, you must enable the setting in both folders.

Caution: Skilled users can take advantage of the permissions this setting grants to change their privileges and gain permanent access to restricted files and folders. Note that the User Configuration version of this setting is not guaranteed to be secure.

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
Computer Configuration\Administrative Templates\Windows Components\Windows Installer\Always install with elevated privileges
```

#### Default Value

Not configured

#### References

1. CCE-36919-9

<a id="rec-18-8-65-2"></a>

### 18.8.65.2 (L2) Set 'Prevent Internet Explorer security prompt for Windows Installer scripts' to 'Disabled' (Scored)

*PDF pages 572-572*

> **Derived for automation** (not CIS text): Prevent Internet Explorer security prompt for Windows Installer scripts = Disabled; HKLM\Software\Policies\Microsoft\Windows\Installer:SafeForScripting

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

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
HKLM\Software\Policies\Microsoft\Windows\Installer:SafeForScripting
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Administrative Templates\Windows Components\Windows Installer\Prevent Internet Explorer security prompt for Windows Installer scripts
```

#### Default Value

Default value is not configured which is the same as Disable.

## 18.8.66 Windows Logon Options

This section contains recommendations related to Windows Logon Options.

<a id="rec-18-8-66-1"></a>

### 18.8.66.1 (L1) Set 'Sign-in last interactive user automatically after a system-initiated restart' to 'Disabled' (Scored)

*PDF pages 574-575*

> **Derived for automation** (not CIS text): Sign-in last interactive user automatically after a system-initiated restart = Disabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System:DisableAutomaticRestartSignOn

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting controls whether a device will automatically sign-in the last interactive user after Windows Update restarts the system. If you enable or do not configure this policy setting the device securely saves the user's credentials (including the user name domain and encrypted password) to configure automatic sign-in after a Windows Update restart. After the Windows Update restart the user is automatically signed-in and the session is automatically locked with all the lock screen apps configured for that user.If you disable this policy setting the device does not store the user's credentials for automatic sign-in after a Windows Update restart. The users' lock screen apps are not restarted after the system restarts.

The recommended state for this setting is: `Disabled`.

#### Rationale

Disabling this feature will prevent the caching of user's credentials and unauthorized use of the device, and also ensure the user is aware of the restart.

#### Impact

The user is required to present the logon credentials in order to proceed after restart.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

This group policy setting is backed by the following registry location:

```
HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System:DisableAutomaticRestartSignOn
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled:`

```
Computer Configuration\Administrative Templates\Windows Components\Windows Logon Options\Sign-in last interactive user automatically after a system-initiated restart
```

#### Default Value

Not configured

#### References

1. CCE-36977-7

## 18.8.67 Windows Mail

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.68 Windows Media Center

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.69 Windows Media Digital Rights Management

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.70 Windows Media Player

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.71 Windows Meeting Space

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the group policy template "WindowsCollaboration.admx/adml" that is included with Microsoft's Windows Vista & 2008 Administrative Templates.

## 18.8.72 Windows Messenger

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.73 Windows Mobility Center

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.74 Windows Movie Maker

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the group policy template "MovieMaker.admx/adml" that is included with Microsoft's Windows Vista & 2008 Administrative Templates.

## 18.8.75 Windows PowerShell

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.76 Windows Reliability Analysis

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.77 Windows Remote Management (WinRM)

This section contains recommendations related to Windows Remote Management (WinRM).

## 18.8.77.1 WinRM Client

This section contains recommendations related to the WinRM client.

<a id="rec-18-8-77-1-1"></a>

### 18.8.77.1.1 (L1) Set 'Allow Basic authentication' to 'Disabled' (Scored)

*PDF pages 577-578*

> **Derived for automation** (not CIS text): Allow Basic authentication = Disabled; HKLM\Software\Policies\Microsoft\Windows\WinRM\Client\AllowBasic

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to manage whether the Windows Remote Management (WinRM) client uses Basic authentication. If you enable this policy setting, the WinRM client will use Basic authentication. If WinRM is configured to use HTTP transport, then the user name and password are sent over the network as clear text. If you disable or do not configure this policy setting, then the WinRM client will not use Basic authentication.

The recommended state for this setting is: `Disabled`.

#### Rationale

Basic authentication is less robust than other authentication methods available in WinRM becuase credentials including passwords are transmitted in plain text. An attacker who is able to capture packets on the network where WinRM is running may be able to determine the credentials used for accessing remote hosts via WinRM.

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
Computer Configuration\Administrative Templates\Windows Components\Windows Remote Management (WinRM)\WinRM Client\Allow Basic authentication
```

#### Default Value

Not configured

#### References

1. CCE-35258-3

<a id="rec-18-8-77-1-2"></a>

### 18.8.77.1.2 (L1) Set 'Allow unencrypted traffic' to 'Disabled' (Scored)

*PDF pages 579-580*

> **Derived for automation** (not CIS text): Allow unencrypted traffic = Disabled; HKLM\Software\Policies\Microsoft\Windows\WinRM\Client\AllowUnencryptedTraffic

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to manage whether the Windows Remote Management (WinRM) client sends and receives unencrypted messages over the network. If you enable this policy setting, the WinRM client sends and receives unencrypted messages over the network. If you disable or do not configure this policy setting, the WinRM client sends or receives only encrypted messages over the network.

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
Computer Configuration\Administrative Templates\Windows Components\Windows Remote Management (WinRM)\WinRM Client\Allow unencrypted traffic
```

#### Default Value

Not configured

#### References

1. CCE-34458-0

<a id="rec-18-8-77-1-3"></a>

### 18.8.77.1.3 (L1) Set 'Disallow Digest authentication' to 'Enabled' (Scored)

*PDF pages 581-582*

> **Derived for automation** (not CIS text): Disallow Digest authentication = Enabled; HKLM\Software\Policies\Microsoft\Windows\WinRM\Client\AllowDigest

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to manage whether the Windows Remote Management (WinRM) client will not use Digest authentication. If you enable this policy setting, the WinRM client will not use Digest authentication. If you disable or do not configure this policy setting, the WinRM client will use Digest authentication.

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
Computer Configuration\Administrative Templates\Windows Components\Windows Remote Management (WinRM)\WinRM Client\Disallow Digest authentication
```

#### Default Value

Not configured

#### References

1. CCE-34778-1

## 18.8.77.2 WinRM Service

This section contains recommendations related to the WinRM service.

<a id="rec-18-8-77-2-1"></a>

### 18.8.77.2.1 (L1) Set 'Allow Basic authentication' to 'Disabled' (Scored)

*PDF pages 583-584*

> **Derived for automation** (not CIS text): Allow Basic authentication = Disabled; HKLM\Software\Policies\Microsoft\Windows\WinRM\Service\AllowBasic

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to manage whether the Windows Remote Management (WinRM) service accepts Basic authentication from a remote client. If you enable this policy setting, the WinRM service will accept Basic authentication from a remote client. If you disable or do not configure this policy setting, the WinRM service will not accept Basic authentication from a remote client.

The recommended state for this setting is: `Disabled`.

#### Rationale

Basic authentication is less robust than other authentication methods available in WinRM becuase credentials including passwords are transmitted in plain text. An attacker who is able to capture packets on the network where WinRM is running may be able to determine the credentials used for accessing remote hosts via WinRM.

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
Computer Configuration\Administrative Templates\Windows Components\Windows Remote Management (WinRM)\WinRM Service\Allow Basic authentication
```

#### Default Value

Not configured

#### References

1. CCE-34779-9

<a id="rec-18-8-77-2-2"></a>

### 18.8.77.2.2 (L1) Set 'Allow unencrypted traffic' to 'Disabled' (Scored)

*PDF pages 585-586*

> **Derived for automation** (not CIS text): Allow unencrypted traffic = Disabled; HKLM\Software\Policies\Microsoft\Windows\WinRM\Service\AllowUnencryptedTraffic

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to manage whether the Windows Remote Management (WinRM) service sends and receives unencrypted messages over the network. If you enable this policy setting, the WinRM client sends and receives unencrypted messages over the network. If you disable or do not configure this policy setting, the WinRM client sends or receives only encrypted messages over the network.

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
Computer Configuration\Administrative Templates\Windows Components\Windows Remote Management (WinRM)\WinRM Service\Allow unencrypted traffic
```

#### Default Value

Not configured

#### References

1. CCE-35054-6

<a id="rec-18-8-77-2-3"></a>

### 18.8.77.2.3 (L1) Set 'Disallow WinRM from storing RunAs credentials' to 'Enabled' (Scored)

*PDF pages 587-588*

> **Derived for automation** (not CIS text): Disallow WinRM from storing RunAs credentials = Enabled; HKLM\Software\Policies\Microsoft\Windows\WinRM\Service\DisableRunAs

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to manage whether the Windows Remote Management (WinRM) service will not allow RunAs credentials to be stored for any plug-ins. If you enable this policy setting, the WinRM service will not allow the RunAsUser or RunAsPassword configuration values to be set for any plug-ins. If a plug-in has already set the RunAsUser and RunAsPassword configuration values, the RunAsPassword configuration value will be erased from the credential store on this computer. If you disable or do not configure this policy setting, the WinRM service will allow the RunAsUser and RunAsPassword configuration values to be set for plug-ins and the RunAsPassword value will be stored securely. If you enable and then disable this policy setting,any values that were previously configured for RunAsPassword will need to be reset.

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
Computer Configuration\Administrative Templates\Windows Components\Windows Remote Management (WinRM)\WinRM Service\Disallow WinRM from storing RunAs credentials
```

#### Default Value

Not configured

#### References

1. CCE-35416-7

## 18.8.78 Windows Remote Shell

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 18.8.79 Windows SideShow

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the group policy template "Sideshow.admx/adml" that is included with Microsoft's Windows Vista, 2008, 7/2008R2 & 8/2012 Administrative Templates.

## 18.8.80 Windows System Resource Manager

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

The Group Policy settings contained within this section are provided by the group policy template "SystemResourceManager.admx/adml" that is included with Microsoft's Windows Vista, 2008, 7/2008R2 & 8/2012 Administrative Templates.

## 18.8.81 Windows Update

This section contains recommendations related to Windows Update.

<a id="rec-18-8-81-1"></a>

### 18.8.81.1 (L1) Set 'Configure Automatic Updates' to 'Enabled' (Scored)

*PDF pages 590-591*

> **Derived for automation** (not CIS text): Configure Automatic Updates = Enabled; HKLM\Software\Policies\Microsoft\Windows\WindowsUpdate\AU\NoAutoUpdate

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting specifies whether computers in your environment will receive security updates from Windows Update or WSUS. If you configure this policy setting to Enabled, the operating system will recognize when a network connection is available and then use the network connection to search Windows Update or your designated intranet site for updates that apply to them.

After you configure this policy setting to Enabled, select one of the following three options in the Configure Automatic Updates Properties dialog box to specify how the service will work:

- Notify before downloading any updates and notify again before installing them.

- Download the updates automatically and notify when they are ready to be installed. (Default setting)

- Automatically download updates and install them on the schedule specified below. If you disable this policy setting, you will need to download and manually install any available updates from Windows Update.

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
Computer Configuration\Administrative Templates\Windows Components\Windows Update\Configure Automatic Updates
```

#### Default Value

Download the updates automatically and notify when they are ready to be installed

#### References

1. CCE-36172-5

<a id="rec-18-8-81-2"></a>

### 18.8.81.2 (L1) Set 'Configure Automatic Updates: Scheduled install day' to '0 - Every day' (Scored)

*PDF pages 592-593*

> **Derived for automation** (not CIS text): Configure Automatic Updates: Scheduled install day = 0 - Every day; HKLM\Software\Policies\Microsoft\Windows\WindowsUpdate\AU\ScheduledInstallDay

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting specifies whether computers in your environment will receive security updates from Windows Update or WSUS. If you configure this policy setting to Enabled, the operating system will recognize when a network connection is available and then use the network connection to search Windows Update or your designated intranet site for updates that apply to them.

After you configure this policy setting to Enabled, select one of the following three options in the Configure Automatic Updates Properties dialog box to specify how the service will work:

- Notify before downloading any updates and notify again before installing them.

- Download the updates automatically and notify when they are ready to be installed. (Default setting)

- Automatically download updates and install them on the schedule specified below. If you disable this policy setting, you will need to download and manually install any available updates from Windows Update.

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
Computer Configuration\Administrative Templates\Windows Components\Windows Update\Configure Automatic Updates: Scheduled install day
```

#### Default Value

Not Defined

#### References

1. CCE-36172-5

<a id="rec-18-8-81-3"></a>

### 18.8.81.3 (L1) Set 'Do not adjust default option to 'Install Updates and Shut Down' in Shut Down Windows dialog box' to 'Disabled' (Scored)

*PDF pages 594-595*

> **Derived for automation** (not CIS text): Do not adjust default option to 'Install Updates and Shut Down' in Shut Down Windows dialog box = Disabled; HKLM\Software\Policies\Microsoft\Windows\WindowsUpdate\AU\NoAUAsDefaultShutdownOption

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to manage whether the 'Install Updates and Shut Down' option is allowed to be the default choice in the Shut Down Windows dialog. Note that this policy setting has no impact if the Computer Configuration\Administrative Templates\Windows Components\Windows Update\Do not display 'Install Updates and Shut Down' option in Shut Down Windows dialog box policy setting is enabled.

The recommended state for this setting is: `Disabled`.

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

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Administrative Templates\Windows Components\Windows Update\Do not adjust default option to 'Install Updates and Shut Down' in Shut Down Windows dialog box
```

#### Default Value

Disabled

#### References

1. CCE-36508-0

<a id="rec-18-8-81-4"></a>

### 18.8.81.4 (L1) Set 'Do not display 'Install Updates and Shut Down' option in Shut Down Windows dialog box' to 'Disabled' (Scored)

*PDF pages 596-597*

> **Derived for automation** (not CIS text): Do not display 'Install Updates and Shut Down' option in Shut Down Windows dialog box = Disabled; HKLM\Software\Policies\Microsoft\Windows\WindowsUpdate\AU\NoAUShutdownOption

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to manage whether the Install Updates and Shut Down option is displayed in the Shut Down Windows dialog box. This policy setting works in conjunction with the following Do not adjust default option to 'Install Updates and Shut Down' in Shut Down Windows Dialog box setting.

The recommended state for this setting is: `Disabled`.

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

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Administrative Templates\Windows Components\Windows Update\Do not display 'Install Updates and Shut Down' option in Shut Down Windows dialog box
```

#### Default Value

Disabled

#### References

1. CCE-37385-2

<a id="rec-18-8-81-5"></a>

### 18.8.81.5 (L1) Set 'No auto-restart with logged on users for scheduled automatic updates installations' to 'Disabled' (Scored)

*PDF pages 598-599*

> **Derived for automation** (not CIS text): No auto-restart with logged on users for scheduled automatic updates installations = Disabled; HKLM\Software\Policies\Microsoft\Windows\WindowsUpdate\AU\NoAutoRebootWithLoggedOnUsers

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting specifies that Automatic Updates will wait for computers to be restarted by the users who are logged on to them to complete a scheduled installation. If you enable the No auto-restart for scheduled Automatic Updates installations setting, Automatic Updates does not restart computers automatically during scheduled installations. Instead, Automatic Updates notifies users to restart their computers to complete the installations. You should note that Automatic Updates will not be able to detect future updates until restarts occur on the affected computers. If you disable or do not configure this setting, Automatic Updates will notify users that their computers will automatically restart in 5 minutes to complete the installations. The possible values for the No auto-restart for scheduled Automatic Updates installations setting are:

- Enabled

- Disabled

- Not Configured Note: This setting applies only when you configure Automatic Updates to perform scheduled update installations. If you configure the Configure Automatic Updates setting to Disabled, this setting has no effect.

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
Computer Configuration\Administrative Templates\Windows Components\Windows Update\No auto-restart with logged on users for scheduled automatic updates installations
```

#### Default Value

Enabled

#### References

1. CCE-37027-0

<a id="rec-18-8-81-6"></a>

### 18.8.81.6 (L1) Set 'Reschedule Automatic Updates scheduled installations' to 'Enabled:1 minute' (Scored)

*PDF pages 600-601*

> **Derived for automation** (not CIS text): Reschedule Automatic Updates scheduled installations = Enabled:1 minute; HKLM\Software\Policies\Microsoft\Windows\WindowsUpdate\AU\RescheduleWaitTimeEnabled HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WindowsUpdate\AU\RescheduleWaitTim

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines the amount of time before previously scheduled Automatic Update installations will proceed after system startup. If you configure this policy setting to Enabled, a previously scheduled installation will begin after a specified number of minutes when you next start the computer. If you configure this policy setting to Disabled or Not configured, previously scheduled installations will occur during the next regularly scheduled installation time. Note: This policy setting only works when Automatic Updates is configured to perform scheduled update installations. If the Configure Automatic Updates setting is Disabled, the Reschedule Automatic Updates scheduled installations setting has no effect. You can enable the latter two settings to ensure that previously missed installations will be scheduled to install each time the computer restarts.

The recommended state for this setting is: `Enabled:1 minute`.

#### Rationale

Rescheduling automatic updates that were not installed on schedule will help ensure security patches get installed.

#### Impact

Remaining Automatic Updates will start 1 minute after the computer restarts.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WindowsUpdate\AU\RescheduleWaitTimeEnabled HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\WindowsUpdate\AU\RescheduleWaitTim
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:1` `minute`:

```
Computer Configuration\Administrative Templates\Windows Components\Windows Update\Reschedule Automatic Updates scheduled installations
```

#### Default Value

Disabled

#### References

1. CCE-37390-2
