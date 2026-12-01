# CIS Microsoft Windows Server 2012 v 1.0.0 0 1 - 3 1 - 2013

[Back to index](../README.md)

<a id="rec-1-1-3-11-2"></a>

### 1.1.3.11.2 Configure 'Network access: Named Pipes that can be accessed anonymously' (Not Scored)

*PDF pages 200-201*

> **Derived for automation** (not CIS text): Network access: Named Pipes that can be accessed anonymously =; HKLM\System\CurrentControlSet\Services\LanManServer\Parameters\NullSessi onPipes

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines which communication sessions, or pipes, will have attributes and permissions that allow anonymous access. Note: When you configure this setting you specify a list of one or more objects. The delimiter used when entering the list is a line feed or carriage return, that is, type the first object on the list, press the Enter button, type the next object, press Enter again, etc. The setting value is stored as a comma-delimited list in group policy security templates. It is also rendered as a comma-delimited list in Group Policy Editor's display pane and the Resultant Set of Policy console. It is recorded in the registry as a line-feed delimited list in a REG_MULTI_SZ value. Configure this setting in a manner that is consistent with the security and operational requirements of your organization.

#### Rationale

You can restrict access over named pipes such as COMNAP and LOCATOR to help prevent unauthorized access to the network. The default list of named pipes and their purpose is provided in the following list: COMNAP - SNABase named pipe. Systems Network Architecture (SNA) is a collection of network protocols that were originally developed for IBM mainframe computers. COMNODE - SNA Server named pipe. SQL\QUERY - Default named pipe for SQL Server. SPOOLSS - Named pipe for the Print Spooler service. EPMAPPER - End Point Mapper named pipe. LOCATOR - Remote Procedure Call Locator service named pipe. TrkWks - Distributed Link Tracking Client named pipe. TrkSvr - Distributed Link Tracking Server named pipe.

#### Impact

This configuration will disable null session access over named pipes, and applications that rely on this feature or on unauthenticated access to named pipes will no longer function. For example, with Microsoft Commercial Internet System 1.0, the Internet Mail Service runs under the Inetinfo process. Inetinfo starts in the context of the System account. When Internet Mail Service needs to query the Microsoft SQL Server database, it uses the System account, which uses null credentials to access a SQL pipe on the computer that runs SQL Server. To avoid this problem, refer to the Microsoft Knowledge Base article How to access network files from IIS applications, which is located at http://support.microsoft.com/default.aspx?scid=207671.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\LanManServer\Parameters\NullSessi onPipes
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

#### Default Value

None

#### References

1. CCE-25466-4

<a id="rec-1-1-3-11-3"></a>

### 1.1.3.11.3 Configure 'Network access: Shares that can be accessed anonymously' (Not Scored)

*PDF pages 201-202*

> **Derived for automation** (not CIS text): Network access: Shares that can be accessed anonymously =; HKLM\System\CurrentControlSet\Services\LanManServer\Parameters\NullSessi onShares

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines which network shares can be accessed by anonymous users. The default configuration for this policy setting has little effect because all users have to be authenticated before they can access shared resources on the server. Note: It can be very dangerous to add other shares to this Group Policy setting. Any network user can access any shares that are listed, which could exposure or corrupt sensitive data. Note: When you configure this setting you specify a list of one or more objects. The delimiter used when entering the list is a line feed or carriage return, that is, type the first object on the list, press the Enter button, type the next object, press Enter again, etc. The setting value is stored as a comma-delimited list in group policy security templates. It is also rendered as a comma-delimited list in Group Policy Editor's display pane and the Resultant Set of Policy console. It is recorded in the registry as a line-feed delimited list in a REG_MULTI_SZ value. Configure this setting in a manner that is consistent with the security and operational requirements of your organization.

#### Rationale

It is very dangerous to enable this setting. Any shares that are listed can be accessed by any network user, which could lead to the exposure or corruption of sensitive data.

#### Impact

There should be little impact because this is the default configuration. Only authenticated users will have access to shared resources on the server.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\LanManServer\Parameters\NullSessi onShares
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

#### Default Value

Not defined

#### References

1. CCE-25592-7

<a id="rec-1-1-3-11-4"></a>

### 1.1.3.11.4 Set 'Network access: Allow anonymous SID/Name translation' to 'Disabled' (Scored)

*PDF pages 202-204*

> **Derived for automation** (not CIS text): Network access: Allow anonymous SID/Name translation = Disabled

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines whether an anonymous user can request security identifier (SID) attributes for another user, or use a SID to obtain its corresponding user name. Disable this policy setting to prevent unauthenticated users from obtaining user names that are associated with their respective SIDs. The recommended state for this setting is: `Disabled`.

#### Rationale

If this policy setting is enabled, a user with local access could use the well-known Administrator's SID to learn the real name of the built-in Administrator account, even if it has been renamed. That person could then use the account name to initiate a password guessing attack.

#### Impact

Disabled is the default configuration for this policy setting on member computers; therefore it will have no impact on them. The default configuration for domain controllers is Enabled. If you disable this policy setting on domain controllers, legacy computers may be unable to communicate with Windows Server 2003based domains. For example, the following computers may not work: a €¢ Windows NT 4.0based Remote Access Service servers. a €¢ Microsoft SQL Serversa „¢ that run on Windows NT 3.xbased or Windows NT 4.0based computers. a €¢ Remote Access Service or Microsoft SQL servers that run on Windows 2000based computers and are located in Windows NT 3.x domains or Windows NT 4.0 domains.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Disabled`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Allow anonymous SID/Name translation
```

#### Default Value

Disabled

#### References

1. CCE-24597-7

<a id="rec-1-1-3-11-5"></a>

### 1.1.3.11.5 Set 'Network access: Do not allow anonymous enumeration of SAM accounts and shares' to 'Enabled' (Scored)

*PDF pages 204-205*

> **Derived for automation** (not CIS text): Network access: Do not allow anonymous enumeration of SAM accounts and shares = Enabled; HKLM\System\CurrentControlSet\Control\Lsa\RestrictAnonymous

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting controls the ability of anonymous users to enumerate SAM accounts as well as shares. If you enable this policy setting, anonymous users will not be able to enumerate domain account user names and network share names on the workstations in your environment. The Network access: Do not allow anonymous enumeration of SAM accounts and shares setting is configured to Enabled for the two environments that are discussed in this guide. The recommended state for this setting is: `Enabled`.

#### Rationale

An unauthorized user could anonymously list account names and shared resources and use the information to attempt to guess passwords or perform social engineering attacks.

#### Impact

It will be impossible to grant access to users of another domain across a one-way trust because administrators in the trusting domain will be unable to enumerate lists of accounts in the other domain. Users who access file and print servers anonymously will be unable to list the shared network resources on those servers; the users will have to authenticate before they can view the lists of shared folders and printers.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa\RestrictAnonymous
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Enabled`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Do not allow anonymous enumeration of SAM accounts and shares
```

#### Default Value

Disabled

#### References

1. CCE-24774-2

<a id="rec-1-1-3-11-6"></a>

### 1.1.3.11.6 Set 'Network access: Do not allow anonymous enumeration of SAM accounts' to 'Enabled' (Scored)

*PDF pages 205-206*

> **Derived for automation** (not CIS text): Network access: Do not allow anonymous enumeration of SAM accounts = Enabled; HKLM\System\CurrentControlSet\Control\Lsa\RestrictAnonymousSAM

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting controls the ability of anonymous users to enumerate the accounts in the Security Accounts Manager (SAM). If you enable this policy setting, users with anonymous connections cannot enumerate domain account user names on the workstations in your environment. This policy setting also allows additional restrictions on anonymous connections. The recommended state for this setting is: `Enabled`.

#### Rationale

An unauthorized user could anonymously list account names and use the information to perform social engineering attacks or attempt to guess passwords. (Social engineering attacks try to deceive users in some way to obtain passwords or some form of security information.)

#### Impact

It will be impossible to establish trusts with Windows NT 4.0based domains. Also, client computers that run older versions of the Windows operating system such as Windows NT 3.51 and Windows 95 will experience problems when they try to use resources on the server.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa\RestrictAnonymousSAM
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Enabled`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Do not allow anonymous enumeration of SAM accounts
```

#### Default Value

Enabled

#### References

1. CCE-23082-1

<a id="rec-1-1-3-11-7"></a>

### 1.1.3.11.7 Set 'Network access: Let Everyone permissions apply to anonymous users' to 'Disabled' (Scored)

*PDF pages 206-207*

> **Derived for automation** (not CIS text): Network access: Let Everyone permissions apply to anonymous users = Disabled; HKLM\System\CurrentControlSet\Control\Lsa\EveryoneIncludesAnonymous

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines what additional permissions are assigned for anonymous connections to the computer. If you enable this policy setting, anonymous Windows users are allowed to perform certain activities, such as enumerate the names of domain accounts and network shares. An unauthorized user could anonymously list account names and shared resources and use the information to guess passwords or perform social engineering attacks. The recommended state for this setting is: `Disabled`.

#### Rationale

An unauthorized user could anonymously list account names and shared resources and use the information to attempt to guess passwords, perform social engineering attacks, or launch DoS attacks.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa\EveryoneIncludesAnonymous
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Disabled`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Let Everyone permissions apply to anonymous users
```

#### Default Value

Disabled

#### References

1. CCE-23807-1

<a id="rec-1-1-3-11-8"></a>

### 1.1.3.11.8 Set 'Network access: Remotely accessible registry paths and sub-paths' to 'System\CurrentControlSet\Control\Print\Printers System\CurrentControlSet\Services\Eventlog Software\Microsoft\OLAP Server Software\Microsoft\Windows NT\CurrentVersion\Print Softwar (Scored)

*PDF pages 207-209*

> **Derived for automation** (not CIS text): Network access: Remotely accessible registry paths and sub-paths = System\CurrentControlSet\Control\Print\Printers System\CurrentControlSet\Services\Eventlog Software\Microsoft\OLAP Server Software\Microsoft\Windows NT\CurrentVersion\Print Softwar; HKLM\System\CurrentControlSet\Control\SecurePipeServers\Winreg\AllowedPa ths\Machine

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines which registry paths and sub-paths will be accessible when an application or process references the WinReg key to determine access permissions. Note: In Windows XP this setting is called "Network access: Remotely accessible registry paths," the setting with that same name in Windows Vista, Windows Server 2008, and Windows Server 2003 does not exist in Windows XP. Note: When you configure this setting you specify a list of one or more objects. The delimiter used when entering the list is a line feed or carriage return, that is, type the first object on the list, press the Enter button, type the next object, press Enter again, etc. The setting value is stored as a comma-delimited list in group policy security templates. It is also rendered as a comma-delimited list in Group Policy Editor's display pane and the Resultant Set of Policy console. It is recorded in the registry as a line-feed delimited list in a REG_MULTI_SZ value. The recommended state for this setting is:

```
System\CurrentControlSet\Control\Print\Printers System\CurrentControlSet\Services\Eventlog
Software\Microsoft\OLAP Server
Software\Microsoft\Windows NT\CurrentVersion\Print
Software\Microsoft\Windows NT\CurrentVersion\Windows System\CurrentControlSet\Control\ContentIndex System\CurrentControlSet\Control\Terminal Server System\CurrentControlSet\Control\Terminal Server\UserConfig System\CurrentControlSet\Control\Terminal Server\DefaultUserConfiguration Software\Microsoft\Windows NT\CurrentVersion\Perflib System\CurrentControlSet\Services\SysmonLog
```

#### Rationale

The registry contains sensitive computer configuration information that could be used by an attacker to facilitate unauthorized activities. The fact that the default ACLs assigned throughout the registry are fairly restrictive and help to protect the registry from access by unauthorized users reduces the risk of such an attack.

#### Impact

Remote management tools such as the Microsoft Baseline Security Analyzer and Microsoft Systems Management Server require remote access to the registry to properly monitor and manage those computers. If you remove the default registry paths from the list of accessible ones, such remote management tools could fail. Note: If you want to allow remote access, you must also enable the Remote Registry service.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\SecurePipeServers\Winreg\AllowedPa ths\Machine
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `System\CurrentControlSet\Control\Print\Printers`

```
System\CurrentControlSet\Services\Eventlog Software\Microsoft\OLAP Server Software\Microsoft\Windows NT\CurrentVersion\Print Software\Microsoft\Windows NT\CurrentVersion\Windows System\CurrentControlSet\Control\ContentIndex System\CurrentControlSet\Control\Terminal Server System\CurrentControlSet\Control\Terminal Server\UserConfig System\CurrentControlSet\Control\Terminal Server\DefaultUserConfiguration Software\Microsoft\Windows
                                                     NT\CurrentVersion\Perflib
```

`System\CurrentControlSet\Services\SysmonLog`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Remotely accessible registry paths and sub-paths
```

#### Default Value

System\CurrentControlSet\Control\Print\Printers,System\CurrentControlSet\Services\Ev entlog,Software\Microsoft\OLAP Server,Software\Microsoft\Windows NT\CurrentVersion\Print,Software\Microsoft\Windows NT\CurrentVersion\Windows,System\CurrentControlSet\Control\ContentIndex,System\C urrentControlSet\Control\Terminal Server,System\CurrentControlSet\Control\Terminal Server\UserConfig,System\CurrentControlSet\Control\Terminal Server\DefaultUserConfiguration,Software\Microsoft\Windows NT\CurrentVersion\Perflib,System\CurrentControlSet\Services\SysmonLog

#### References

1. CCE-25426-8

<a id="rec-1-1-3-11-9"></a>

### 1.1.3.11.9 Set 'Network access: Remotely accessible registry paths' to 'System\CurrentControlSet\Control\ProductOptions System\CurrentControlSet\Control\Server Applications Software\Microsoft\Windows NT\CurrentVersion' (Scored)

*PDF pages 209-211*

> **Derived for automation** (not CIS text): Network access: Remotely accessible registry paths = System\CurrentControlSet\Control\ProductOptions System\CurrentControlSet\Control\Server Applications Software\Microsoft\Windows NT\CurrentVersion; HKLM\System\CurrentControlSet\Control\SecurePipeServers\Winreg\AllowedEx actPaths\Machine

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines which registry paths will be accessible after referencing the WinReg key to determine access permissions to the paths. Note: This setting does not exist in Windows XP. There was a setting with that name in Windows XP, but it is called "Network access: Remotely accessible registry paths and subpaths" in Windows Server 2003, Windows Vista, and Windows Server 2008. Note: When you configure this setting you specify a list of one or more objects. The delimiter used when entering the list is a line feed or carriage return, that is, type the first object on the list, press the Enter button, type the next object, press Enter again, etc. The setting value is stored as a comma-delimited list in group policy security templates. It is also rendered as a comma-delimited list in Group Policy Editor's display pane and the Resultant Set of Policy console. It is recorded in the registry as a line-feed delimited list in a REG_MULTI_SZ value. The recommended state for this setting is:

```
System\CurrentControlSet\Control\ProductOptions System\CurrentControlSet\Control\Server Applications Software\Microsoft\Windows NT\CurrentVersion
```

#### Rationale

The registry is a database that contains computer configuration information, and much of the information is sensitive. An attacker could use this information to facilitate unauthorized activities. To reduce the risk of such an attack, suitable ACLs are assigned throughout the registry to help protect it from access by unauthorized users.

#### Impact

Remote management tools such as the Microsoft Baseline Security Analyzer and Microsoft Systems Management Server require remote access to the registry to properly monitor and manage those computers. If you remove the default registry paths from the list of accessible ones, such remote management tools could fail. Note: If you want to allow remote access, you must also enable the Remote Registry service.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\SecurePipeServers\Winreg\AllowedEx actPaths\Machine
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to

```
     System\CurrentControlSet\Control\ProductOptions System\CurrentControlSet\Control\Server Applications
```

`Software\Microsoft\Windows NT\CurrentVersion`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Remotely accessible registry paths
```

#### Default Value

System\CurrentControlSet\Control\ProductOptions,System\CurrentControlSet\Control\S erver Applications,Software\Microsoft\Windows NT\CurrentVersion

#### References

1. CCE-23899-8

<a id="rec-1-1-3-11-10"></a>

### 1.1.3.11.10 Set 'Network access: Restrict anonymous access to Named Pipes and Shares' to 'Enabled' (Scored)

*PDF pages 211-212*

> **Derived for automation** (not CIS text): Network access: Restrict anonymous access to Named Pipes and Shares = Enabled; HKLM\System\CurrentControlSet\Services\LanManServer\Parameters\restrictn ullsessaccess; HKLM\System \CurrentControlSet\Services\LanManServer\Parameters registry key. This registry value toggles null session shares on or off to control whether the server service restricts unauthenticated clients' access to named resources. Null sessions are a weakness that can be exploited through shares (including the default shares) on computers in your environment. The recommended state for this setting is:Enabled

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

When enabled, this policy setting restricts anonymous access to only those shares and pipes that are named in the Network access: Named pipes that can be accessed anonymously and Network access: Shares that can be accessed anonymously settings. This policy setting controls null session access to shares on your computers by adding RestrictNullSessAccess with the value 1 in the HKLM\System \CurrentControlSet\Services\LanManServer\Parameters registry key. This registry value toggles null session shares on or off to control whether the server service restricts unauthenticated clients' access to named resources. Null sessions are a weakness that can be exploited through shares (including the default shares) on computers in your environment. The recommended state for this setting is: `Enabled`.

#### Rationale

Null sessions are a weakness that can be exploited through shares (including the default shares) on computers in your environment.

#### Impact

You can enable this policy setting to restrict null session access for unauthenticated users to all server pipes and shared folders except those that are listed in the NullSessionPipes and NullSessionShares entries. If you choose to enable this setting and are supporting Windows NT 4.0 domains, you should check if any of the named pipes are required to maintain trust relationships between the domains, and then add the pipe to the Network access: Named pipes that can be accessed anonymously: - COMNAPSNA session access - COMNODESNA session access - SQL\QUERYSQL instance access - SPOOLSSSpooler service - LLSRPCLicense Logging service - NetlogonNet Logon service - LsarpcLSA access - SamrRemote access to SAM objects - browserComputer Browser service Previous to the release of Windows Server 2003 with Service Pack 1 (SP1) these named pipes were allowed anonymous access by default, but with the increased hardening in Windows Server 2003 with SP1 these pipes must be explicitly added if needed.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\LanManServer\Parameters\restrictn ullsessaccess
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Enabled`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Restrict anonymous access to Named Pipes and Shares
```

#### Default Value

Enabled

#### References

1. CCE-24564-7

<a id="rec-1-1-3-11-11"></a>

### 1.1.3.11.11 Set 'Network access: Sharing and security model for local accounts' to 'Classic - local users authenticate as themselves' (Scored)

*PDF pages 212-213*

> **Derived for automation** (not CIS text): Network access: Sharing and security model for local accounts = Classic - local users authenticate as themselves; HKLM\System\CurrentControlSet\Control\Lsa\ForceGuest

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines how network logons that use local accounts are authenticated. The Classic option allows precise control over access to resources, including the ability to assign different types of access to different users for the same resource. The Guest only option allows you to treat all users equally. In this context, all users authenticate as Guest only to receive the same access level to a given resource. The recommended state for this setting is: `Classic - local users authenticate as themselves`.

#### Rationale

With the Guest only model, any user who can authenticate to your computer over the network does so with guest privileges, which probably means that they will not have write access to shared resources on that computer. Although this restriction does increase security, it makes it more difficult for authorized users to access shared resources on those computers because ACLs on those resources must include access control entries (ACEs) for the Guest account. With the Classic model, local accounts should be password protected. Otherwise, if Guest access is enabled, anyone can use those user accounts to access shared system resources.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa\ForceGuest
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Classic - local users authenticate as themselves`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Sharing and security model for local accounts
```

#### Default Value

Classic - local users authenticate as themselves

#### References

1. CCE-22742-1

## 1.1.3.12 Network security

<a id="rec-1-1-3-12-1"></a>

### 1.1.3.12.1 Configure 'Network Security: Allow PKU2U authentication requests to this computer to use online identities' (Not Scored)

*PDF pages 213-214*

> **Derived for automation** (not CIS text): Network Security: Allow PKU2U authentication requests to this computer to use online identities =; HKLM\System\CurrentControlSet\Control\Lsa\pku2u\AllowOnlineID

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

Windows 7 and Windows Server 2008 R2 introduce an extension to the Negotiate authentication package, Spnego.dll. In previous versions of Windows, Negotiate decides whether to use Kerberos or NTLM for authentication. The extension SSP for Negotiate, Negoexts, which is treated as an authentication protocol by Windows, supports Microsoft SSPs including PKU2U. You can also develop or add other SSPs. When computers are configured to accept authentication requests by using online IDs, Negoexts.dll calls the PKU2U SSP on the computer that is used to log on. The PKU2U SSP obtains a local certificate and exchanges the policy between the peer computers. When validated on the peer computer, the certificate within the metadata is sent to the logon peer for validation and associates the user's certificate to a security token and the logon process completes. This policy will be turned off by default on domain joined machines. This would disallow the online identities to be able to authenticate to the domain joined machine in Windows 7. Configure this setting in a manner that is consistent with the security and operational requirements of your organization.

#### Rationale

The PKU2U protocol is a peer-to-peer authentication protocol, in most managed networks authentication should be managed centrally.

#### Impact

Disabling this setting will disallow the online identities to be able to authenticate to the domain joined machine in Windows 7.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa\pku2u\AllowOnlineID
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

#### Default Value

Not defined

#### References

1. CCE-25299-9

<a id="rec-1-1-3-12-2"></a>

### 1.1.3.12.2 Configure 'Network Security: Configure encryption types allowed for Kerberos' (Not Scored)

*PDF pages 215-217*

> **Derived for automation** (not CIS text): Network Security: Configure encryption types allowed for Kerberos =; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System\Kerberos\ Parameters\SupportedEncryptionTypes

#### Profile Applicability

Level 1 - Domain Controller Level 1 - Member Server

#### Description

This policy setting allows you to set the encryption types that Kerberos is allowed to use. This policy is supported on at least Windows 7 or Windows Server 2008 R2. Configure this setting in a manner that is consistent with the security and operational requirements of your organization.

#### Rationale

The strength of each encryption algorithm varies from one to the next, choosing stronger algorithms will reduce the risk of compromise however doing so may cause issues when the computer attempts to authenticate with systems that do not support them.

#### Impact

If not selected, the encryption type will not be allowed. This setting may affect compatibility with client computers or services and applications. Multiple selections are permitted.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System\Kerberos\ Parameters\SupportedEncryptionTypes
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

#### Default Value

Not defined

#### References

1. CCE-24147-1 Level 1 -

<a id="rec-1-1-3-12-3"></a>

### 1.1.3.12.3 Configure 'Network security: Force logoff when logon hours expire' (Not Scored)

*PDF pages 217-218*

> **Derived for automation** (not CIS text): Network security: Force logoff when logon hours expire =

#### Profile Applicability

Domain Controller

Level 1 - Member Server

#### Description

This policy setting, which determines whether to disconnect users who are connected to the local computer outside their user account's valid logon hours, affects the SMB component. If you enable this policy setting, client sessions with the SMB server will be disconnected when the client's logon hours expire. If you disable this policy setting, established client sessions will be maintained after the client's logon hours expire. Configure this setting in a manner that is consistent with the security and operational requirements of your organization.

#### Rationale

If you disable this policy setting, a user could remain connected to the computer outside of their allotted logon hours.

#### Impact

When a user's logon time expires, SMB sessions will terminate. The user will be unable to log on to the computer until their next scheduled access time commences.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

#### Default Value

Disabled

#### References

1. CCE-25367-4 Level 1 -

<a id="rec-1-1-3-12-4"></a>

### 1.1.3.12.4 Configure 'Network Security: Restrict NTLM: Add remote server exceptions for NTLM authentication' (Not Scored)

*PDF pages 218-220*

> **Derived for automation** (not CIS text): Network Security: Restrict NTLM: Add remote server exceptions for NTLM authentication =; HKLM\System\CurrentControlSet\Control\Lsa\MSV1_0\ClientAllowedNTLMServer s

#### Profile Applicability

Domain Controller

Level 1 - Member Server

#### Description

This policy setting allows you to create an exception list of remote servers to which clients are allowed to use NTLM authentication if the "Network Security: Restrict NTLM: Outgoing NTLM traffic to remote servers" policy setting is configured. The naming format for servers on this exception list is the fully qualified domain name (FQDN) or NetBIOS server name used by the application, listed one per line. To ensure exceptions the name used by all applications needs to be in the list, and to ensure an exception is accurate, the server name should be listed in both naming formats . A single asterisk (*) can be used anywhere in the string as a wildcard character. Configure this setting in a manner that is consistent with the security and operational requirements of your organization.

#### Rationale

NTLM is a Microsoft-developed authentication protocol that uses a challenge-response mechanism for authentication, in which client computers can prove their identities without sending a password to the server. The protocol employs three types of messages to negotiate the request, challenge the authenticity of the sender, and perform the authentication. Kerberos is a more robust protocol and is the preferred method of authentication when available.

#### Impact

Level 1 - If you configure this policy setting, you can define a list of remote servers to which clients are allowed to use NTLM authentication. If you do not configure this policy setting, no exceptions will be applied.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa\MSV1_0\ClientAllowedNTLMServer s
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

#### Default Value

Not defined

#### References

1. CCE-25046-4

<a id="rec-1-1-3-12-5"></a>

### 1.1.3.12.5 Configure 'Network Security: Restrict NTLM: Add server exceptions in this domain' (Not Scored)

*PDF pages 220-221*

> **Derived for automation** (not CIS text): Network Security: Restrict NTLM: Add server exceptions in this domain =; HKLM\System\CurrentControlSet\Services\Netlogon\Parameters\DCAllowedNTLM Servers

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows you to create an exception list of servers in this domain to which clients are allowed to use NTLM pass-through authentication if the "Network Security: Restrict NTLM: Deny NTLM authentication in this domain" is set. The naming format for servers on this exception list is the fully qualified domain name (FQDN) or NetBIOS server name used by the calling application listed one per line. A single asterisk (*) can be used at the beginning or end of the string as a wildcard character. Configure this setting in a manner that is consistent with the security and operational requirements of your organization.

#### Rationale

NTLM is a Microsoft-developed authentication protocol that uses a challenge-response mechanism for authentication, in which client computers can prove their identities without sending a password to the server. The protocol employs three types of messages to negotiate the request, challenge the authenticity of the sender, and perform the authentication. Kerberos is a more robust protocol and is the preferred method of authentication when available.

#### Impact

If you configure this policy setting, you can define a list of servers in this domain to which clients are allowed to use NTLM authentication. If you do not configure this policy setting, no exceptions will be applied.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Netlogon\Parameters\DCAllowedNTLM Servers
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

#### Default Value

Not defined

#### References

1. CCE-23483-1

<a id="rec-1-1-3-12-6"></a>

### 1.1.3.12.6 Configure 'Network Security: Restrict NTLM: Audit Incoming NTLM Traffic' (Not Scored)

*PDF pages 221-222*

> **Derived for automation** (not CIS text): Network Security: Restrict NTLM: Audit Incoming NTLM Traffic =; HKLM\System\CurrentControlSet\Control\Lsa\MSV1_0\AuditReceivingNTLMTraff ic

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows you to audit incoming NTLM traffic. This policy is supported on at least Windows 7 or Windows Server 2008 R2. Note: Audit events are recorded on this computer in the "Operational" Log located under the Applications and Services Log/Microsoft/Windows/NTLM. Configure this setting in a manner that is consistent with the security and operational requirements of your organization.

#### Rationale

NTLM is a Microsoft-developed authentication protocol that uses a challenge-response mechanism for authentication, in which client computers can prove their identities without sending a password to the server. The protocol employs three types of messages to negotiate the request, challenge the authenticity of the sender, and perform the authentication. Kerberos is a more robust protocol and is the preferred method of authentication when available.

#### Impact

If you select "Disable", or do not configure this policy setting, the server will not log events for incoming NTLM traffic. If you select "Enable auditing for domain accounts", the server will log events for NTLM pass-through authentication requests that would be blocked when the "Network Security: Restrict NTLM: Incoming NTLM traffic" policy setting is set to the "Deny all domain accounts" option. If you select "Enable auditing for all accounts", the server will log events for all NTLM authentication requests that would be blocked when the "Network Security: Restrict NTLM: Incoming NTLM traffic" policy setting is set to the "Deny all accounts" option.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa\MSV1_0\AuditReceivingNTLMTraff ic
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

#### Default Value

Not defined

#### References

1. CCE-23338-7

<a id="rec-1-1-3-12-7"></a>

### 1.1.3.12.7 Configure 'Network Security: Restrict NTLM: Audit NTLM authentication in this domain' (Not Scored)

*PDF pages 222-224*

> **Derived for automation** (not CIS text): Network Security: Restrict NTLM: Audit NTLM authentication in this domain =; HKLM\System\CurrentControlSet\Services\Netlogon\Parameters\AuditNTLMInDo main

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows you to audit NTLM authentication in a domain from this domain controller. This policy is supported on at least Windows Server 2008 R2. Note: Audit events are recorded on this computer in the "Operational" Log located under the Applications and Services Log/Microsoft/Windows/NTLM. Configure this setting in a manner that is consistent with the security and operational requirements of your organization.

#### Rationale

NTLM is a Microsoft-developed authentication protocol that uses a challenge-response mechanism for authentication, in which client computers can prove their identities without sending a password to the server. The protocol employs three types of messages to negotiate the request, challenge the authenticity of the sender, and perform the authentication. Kerberos is a more robust protocol and is the preferred method of authentication when available.

#### Impact

If you select "Disable" or do not configure this policy setting, the domain controller will not log events for NTLM authentication in this domain. If you select "Enable for domain accounts to domain servers," the domain controller will log events for NTLM authentication logon attempts for domain accounts to domain servers when NTLM authentication would be denied because "Deny for domain accounts to domain servers" is selected in the "Network security: Restrict NTLM: NTLM authentication in this domain" policy setting. If you select "Enable for domain accounts," the domain controller will log events for NTLM authentication logon attempts that use domain accounts when NTLM authentication would be denied because "Deny for domain accounts" is selected in the "Network security: Restrict NTLM: NTLM authentication in this domain" policy setting. If you select "Enable for domain servers" the domain controller will log events for NTLM authentication requests to all servers in the domain when NTLM authentication would be denied because "Deny for domain servers" is selected in the "Network security: Restrict NTLM: NTLM authentication in this domain" policy setting. If you select "Enable all" the domain controller will log events for NTLM pass-through authentication requests from its servers and for its accounts which would be denied because "Deny all" is selected in the "Network security: Restrict NTLM: NTLM authentication in this domain" policy setting.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Netlogon\Parameters\AuditNTLMInDo main
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

#### Default Value

Not defined

#### References

1. CCE-24238-8

<a id="rec-1-1-3-12-8"></a>

### 1.1.3.12.8 Configure 'Network Security: Restrict NTLM: Incoming NTLM traffic' (Not Scored)

*PDF pages 224-225*

> **Derived for automation** (not CIS text): Network Security: Restrict NTLM: Incoming NTLM traffic =; HKLM\System\CurrentControlSet\Control\Lsa\MSV1_0\RestrictReceivingNTLMTr affic

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows you to deny or allow incoming NTLM traffic. This policy is supported on at least Windows 7 or Windows Server 2008 R2. Note: Block events are recorded on this computer in the "Operational" Log located under the Applications and Services Log/Microsoft/Windows/NTLM. Configure this setting in a manner that is consistent with the security and operational requirements of your organization.

#### Rationale

NTLM is a Microsoft-developed authentication protocol that uses a challenge-response mechanism for authentication, in which client computers can prove their identities without sending a password to the server. The protocol employs three types of messages to negotiate the request, challenge the authenticity of the sender, and perform the authentication. Kerberos is a more robust protocol and is the preferred method of authentication when available.

#### Impact

If you select "Allow all" or do not configure this policy setting, the server will allow all NTLM authentication requests. If you select "Deny all domain accounts," the server will deny NTLM authentication requests for domain logon and display an NTLM blocked error, but allow local account logon. If you select "Deny all accounts," the server will deny NTLM authentication requests from incoming traffic and display an NTLM blocked error.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa\MSV1_0\RestrictReceivingNTLMTr affic
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

#### Default Value

Not defined

#### References

1. CCE-24393-1

<a id="rec-1-1-3-12-9"></a>

### 1.1.3.12.9 Configure 'Network Security: Restrict NTLM: NTLM authentication in this domain' (Not Scored)

*PDF pages 225-226*

> **Derived for automation** (not CIS text): Network Security: Restrict NTLM: NTLM authentication in this domain =; HKLM\System\CurrentControlSet\Services\Netlogon\Parameters\RestrictNTLMI nDomain

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows you to deny or allow NTLM authentication within a domain from this domain controller. This policy does not affect interactive logon to this domain controller. Configure this setting in a manner that is consistent with the security and operational requirements of your organization.

#### Rationale

NTLM is a Microsoft-developed authentication protocol that uses a challenge-response mechanism for authentication, in which client computers can prove their identities without sending a password to the server. The protocol employs three types of messages to negotiate the request, challenge the authenticity of the sender, and perform the authentication. Kerberos is a more robust protocol and is the preferred method of authentication when available.

#### Impact

If you select "Disabled" or do not configure this policy setting, the domain controller will allow all NTLM pass-through authentication requests within the domain. If you select "Deny for domain accounts to domain servers" the domain controller will deny all NTLM authentication logon attempts to all servers in the domain that are using domain accounts and return an NTLM blocked error unless the server name is on the exception list in the "Network security: Restrict NTLM: Add server exceptions for NTLM authentication in this domain" policy setting. If you select "Deny for domain account" the domain controller will deny all NTLM authentication logon attempts from domain accounts and return an NTLM blocked error unless the server name is on the exception list in the "Network security: Restrict NTLM: Add server exceptions for NTLM authentication in this domain" policy setting. If you select "Deny for domain servers" the domain controller will deny NTLM authentication requests to all servers in the domain and return an NTLM blocked error unless the server name is on the exception list in the "Network security: Restrict NTLM: Add server exceptions for NTLM authentication in this domain" policy setting. If you select "Deny all," the domain controller will deny all NTLM pass-through authentication requests from its servers and for its accounts and return an NTLM blocked error unless the server name is on the exception list in the "Network security: Restrict NTLM: Add server exceptions for NTLM authentication in this domain" policy setting.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Netlogon\Parameters\RestrictNTLMI nDomain
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

#### Default Value

Not defined

#### References

1. CCE-25645-3

<a id="rec-1-1-3-12-10"></a>

### 1.1.3.12.10 Configure 'Network Security: Restrict NTLM: Outgoing NTLM traffic to remote servers' (Not Scored)

*PDF pages 226-228*

> **Derived for automation** (not CIS text): Network Security: Restrict NTLM: Outgoing NTLM traffic to remote servers =; HKLM\System\CurrentControlSet\Control\Lsa\MSV1_0\RestrictSendingNTLMTraf fic

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows you to deny or audit outgoing NTLM traffic from this Windows 7 or this Windows Server 2008 R2 computer to any Windows remote server. This policy is supported on at least Windows 7 or Windows Server 2008 R2. Note: Audit and block events are recorded on this computer in the "Operational" Log located under the Applications and Services Log/Microsoft/Windows/NTLM. Configure this setting in a manner that is consistent with the security and operational requirements of your organization.

#### Rationale

NTLM is a Microsoft-developed authentication protocol that uses a challenge-response mechanism for authentication, in which client computers can prove their identities without sending a password to the server. The protocol employs three types of messages to negotiate the request, challenge the authenticity of the sender, and perform the authentication. Kerberos is a more robust protocol and is the preferred method of authentication when available.

#### Impact

If you select "Allow all" or do not configure this policy setting, the client computer can authenticate identities to a remote server by using NTLM authentication. If you select "Audit all," the client computer logs an event for each NTLM authentication request to a remote server. This allows you to identify those servers receiving NTLM authentication requests from the client computer. If you select "Deny all," the client computer cannot authenticate identities to a remote server by using NTLM authentication. You can use the "Network security: Restrict NTLM: Add remote server exceptions for NTLM authentication" policy setting to define a list of remote servers to which clients are allowed to use NTLM authentication.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa\MSV1_0\RestrictSendingNTLMTraf fic
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

#### Default Value

Not defined

#### References

1. CCE-25095-1

<a id="rec-1-1-3-12-11"></a>

### 1.1.3.12.11 Set 'Network security: Allow Local System to use computer identity for NTLM' to 'Enabled' (Scored)

*PDF pages 228-229*

> **Derived for automation** (not CIS text): Network security: Allow Local System to use computer identity for NTLM = Enabled; HKLM\System\CurrentControlSet\Control\Lsa\UseMachineId

#### Profile Applicability

Level 1 - Domain Controller

#### Description

When enabled, this policy setting causes Local System services that use Negotiate to use the computer identity when NTLM authentication is selected by the negotiation. This policy is supported on at least Windows 7 or Windows Server 2008 R2. The recommended state for this setting is: `Enabled`.

#### Rationale

When connecting to computers running versions of Windows earlier than Windows Vista or Windows Server 2008, services running as Local System and using SPNEGO (Negotiate) that revert to NTLM use the computer identity. In Windows 7, if you are connecting to a computer running Windows Server 2008 or Windows Vista, then a system service uses either the computer identity or a NULL session. When connecting with a NULL session, a system-generated session key is created, which provides no protection but allows applications to sign and encrypt data without errors. When connecting with the computer identity, both signing and encryption is supported in order to provide data protection.

#### Impact

If you enable this policy setting, services running as Local System that use Negotiate will use the computer identity. This might cause some authentication requests between Windows operating systems to fail and log an error. If you disable this policy setting, services running as Local System that use Negotiate when reverting to NTLM authentication will authenticate anonymously. This was the behavior in previous versions of Windows.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa\UseMachineId
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Enabled`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network security: Allow Local System to use computer identity for NTLM
```

#### Default Value

Not defined

#### References

1. CCE-25508-3

<a id="rec-1-1-3-12-12"></a>

### 1.1.3.12.12 Set 'Network security: Allow LocalSystem NULL session fallback' to 'Disabled' (Scored)

*PDF pages 229-230*

> **Derived for automation** (not CIS text): Network security: Allow LocalSystem NULL session fallback = Disabled; HKLM\System\CurrentControlSet\Control\Lsa\MSV1_0\allownullsessionfallbac k

#### Profile Applicability

Level 1 - Domain Controller

#### Description

Allow NTLM to fall back to NULL session when used with LocalSystem.

The default is TRUE up to Windows Vista and FALSE in Windows 7. The recommended state for this setting is: `Disabled`.

#### Rationale

NULL sessions are less secure because by definition they are unauthenticated.

#### Impact

Any applications that require NULL sessions for LocalSystem will not work as designed.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa\MSV1_0\allownullsessionfallbac k
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Disabled`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network security: Allow LocalSystem NULL session fallback
```

#### Default Value

Not defined

#### References

1. CCE-25531-5

<a id="rec-1-1-3-12-13"></a>

### 1.1.3.12.13 Set 'Network security: Do not store LAN Manager hash value on next password change' to 'Enabled' (Scored)

*PDF pages 230-231*

> **Derived for automation** (not CIS text): Network security: Do not store LAN Manager hash value on next password change = Enabled; HKLM\System\CurrentControlSet\Control\Lsa\NoLMHash

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines whether the LAN Manager (LM) hash value for the new password is stored when the password is changed. The LM hash is relatively weak and prone to attack compared to the cryptographically stronger Microsoft Windows NT' hash. Note Older operating systems and some third-party applications may fail when this policy setting is enabled. Also you will need to change the password on all accounts after you enable this setting. The recommended state for this setting is: `Enabled`.

#### Rationale

The SAM file can be targeted by attackers who seek access to username and password hashes. Such attacks use special tools to crack passwords, which can then be used to impersonate users and gain access to resources on your network. These types of attacks will not be prevented if you enable this policy setting, but it will be much more difficult for these types of attacks to succeed.

#### Impact

Earlier operating systems such as Windows 95, Windows 98, and Windows ME as well as some third-party applications will fail.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa\NoLMHash
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Enabled`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network security: Do not store LAN Manager hash value on next password change
```

#### Default Value

Enabled

#### References

1. CCE-24150-5

<a id="rec-1-1-3-12-14"></a>

### 1.1.3.12.14 Set 'Network security: LAN Manager authentication level' to 'Send NTLMv2 response only. Refuse LM & NTLM' (Scored)

*PDF pages 231-234*

> **Derived for automation** (not CIS text): Network security: LAN Manager authentication level = Send NTLMv2 response only. Refuse LM & NTLM; HKLM\System\CurrentControlSet\Control\Lsa\LmCompatibilityLevel

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

LAN Manager (LM) is a family of early Microsoft client/server software that allows users to link personal computers together on a single network. Network capabilities include transparent file and print sharing, user security features, and network administration tools. In Active Directory domains, the Kerberos protocol is the default authentication protocol. However, if the Kerberos protocol is not negotiated for some reason, Active Directory will use LM, NTLM, or NTLMv2. LAN Manager authentication includes the LM, NTLM, and NTLM version 2 (NTLMv2) variants, and is the protocol that is used to authenticate all Windows clients when they perform the following operations: - Join a domain - Authenticate between Active Directory forests - Authenticate to down-level domains - Authenticate to computers that do not run Windows 2000, Windows Server 2003, or Windows XP) - Authenticate to computers that are not in the domain The possible values for the Network security: LAN Manager authentication level setting are: - Send LM & NTLM responses - Send LM & NTLM a €” use NTLMv2 session security if negotiated - Send NTLM responses only - Send NTLMv2 responses only - Send NTLMv2 responses only\refuse LM - Send NTLMv2 responses only\refuse LM & NTLM - Not Defined The Network security: LAN Manager authentication level setting determines which challenge/response authentication protocol is used for network logons. This choice affects the authentication protocol level that clients use, the session security level that the computers negotiate, and the authentication level that servers accept as follows: - Send LM & NTLM responses. Clients use LM and NTLM authentication and never use NTLMv2 session security. Domain controllers accept LM, NTLM, and NTLMv2 authentication. - Send LM & NTLM use NTLMv2 session security if negotiated. Clients use LM and NTLM authentication and use NTLMv2 session security if the server supports it. Domain controllers accept LM, NTLM, and NTLMv2 authentication. - Send NTLM response only. Clients use NTLM authentication only and use NTLMv2 session security if the server supports it. Domain controllers accept LM, NTLM, and NTLMv2 authentication. - Send NTLMv2 response only. Clients use NTLMv2 authentication only and use NTLMv2 session security if the server supports it. Domain controllers accept LM, NTLM, and NTLMv2 authentication. - Send NTLMv2 response only\refuse LM. Clients use NTLMv2 authentication only and use NTLMv2 session security if the server supports it. Domain controllers refuse LM (accept only NTLM and NTLMv2 authentication). - Send NTLMv2 response only\refuse LM & NTLM. Clients use NTLMv2 authentication only and use NTLMv2 session security if the server supports it. Domain controllers refuse LM and NTLM (accept only NTLMv2 authentication). These settings correspond to the levels discussed in other Microsoft documents as follows: - Level 0 Send LM and NTLM response; never use NTLMv2 session security. Clients use LM and NTLM authentication, and never use NTLMv2 session security. Domain controllers accept LM, NTLM, and NTLMv2 authentication. - Level 1 Use NTLMv2 session security if negotiated. Clients use LM and NTLM authentication, and use NTLMv2 session security if the server supports it. Domain controllers accept LM, NTLM, and NTLMv2 authentication. - Level 2 Send NTLM response only. Clients use only NTLM authentication, and use NTLMv2 session security if the server supports it. Domain controllers accept LM, NTLM, and NTLMv2 authentication. - Level 3 Send NTLMv2 response only. Clients use NTLMv2 authentication, and use NTLMv2 session security if the server supports it. Domain controllers accept LM, NTLM, and NTLMv2 authentication. - Level 4 Domain controllers refuse LM responses. Clients use NTLM authentication, and use NTLMv2 session security if the server supports it. Domain controllers refuse LM authentication, that is, they accept NTLM and NTLMv2. - Level 5 Domain controllers refuse LM and NTLM responses (accept only NTLMv2). Clients use NTLMv2 authentication, use and NTLMv2 session security if the server supports it. Domain controllers refuse NTLM and LM authentication (they accept only NTLMv2). The recommended state for this setting is: `Send NTLMv2 response only. Refuse LM & NTLM`.

#### Rationale

In Windows Vista, this setting is undefined. However, in Windows 2000, Windows Server 2003, and Windows XP clients are configured by default to send LM and NTLM authentication responses (Windows 95-based and Windows 98-based clients only send LM). The default setting on servers allows all clients to authenticate with servers and use their resources. However, this means that LM responsesa €”the weakest form of authentication responsea €”are sent over the network, and it is potentially possible for attackers to sniff that traffic to more easily reproduce the user's password. The Windows 95, Windows 98, and Windows NT operating systems cannot use the Kerberos version 5 protocol for authentication. For this reason, in a Windows Server 2003 domain, these computers authenticate by default with both the LM and NTLM protocols for network authentication. You can enforce a more secure authentication protocol for Windows 95, Windows 98, and Windows NT by using NTLMv2. For the logon process, NTLMv2 uses a secure channel to protect the authentication process. Even if you use NTLMv2 for earlier clients and servers, Windows-based clients and servers that are members of the domain will use the Kerberos authentication protocol to authenticate with Windows Server 2003 domain controllers.

#### Impact

Clients that do not support NTLMv2 authentication will not be able to authenticate in the domain and access domain resources by using LM and NTLM. Note: For information about a hotfix to ensure that this setting works in networks that include Windows NT 4.0-based computers along with Windows 2000, Windows XP, and Windows Server 2003-based computers, see article 305379, Authentication Problems in Windows 2000 with NTLM 2 Levels Above 2 in a Windows NT 4.0 Domain, in the Microsoft Knowledge Base (http://go.microsoft.com/fwlink/?LinkId=100907).

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa\LmCompatibilityLevel
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Send NTLMv2 response only. Refuse LM & NTLM`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network security: LAN Manager authentication level
```

#### Default Value

Send NTLMv2 response only

#### References

1. CCE-24650-4

<a id="rec-1-1-3-12-15"></a>

### 1.1.3.12.15 Set 'Network security: LDAP client signing requirements' to 'Negotiate signing' (Scored)

*PDF pages 234-235*

> **Derived for automation** (not CIS text): Network security: LDAP client signing requirements = Negotiate signing; HKLM\System\CurrentControlSet\Services\LDAP\LDAPClientIntegrity

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines the level of data signing that is requested on behalf of clients that issue LDAP BIND requests, as follows: - None. The LDAP BIND request is issued with the caller-specified options. - Negotiate signing. If Transport Layer Security/Secure Sockets Layer (TLS/SSL) has not been started, the LDAP BIND request is initiated with the LDAP data signing option set in addition to the caller-specified options. If TLS/SSL has been started, the LDAP BIND request is initiated with the caller-specified options. - Require signature. This level is the same as Negotiate signing. However, if the LDAP server's intermediate saslBindInProgress response does not indicate that LDAP traffic signing is required, the caller is told that the LDAP BIND command request failed. Note: This policy setting does not have any impact on ldap_simple_bind or ldap_simple_bind_s. No Microsoft LDAP clients that are included with Windows XP Professional use ldap_simple_bind or ldap_simple_bind_s to communicate with a domain controller. The possible values for the Network security: LDAP client signing requirements setting are: - None - Negotiate signing - Require signature - Not Defined The recommended state for this setting is: `Negotiate` `signing`.

#### Rationale

Unsigned network traffic is susceptible to man-in-the-middle attacks in which an intruder captures the packets between the client and server, modifies them, and then forwards them to the server. For an LDAP server, this susceptibility means that an attacker could cause a server to make decisions that are based on false or altered data from the LDAP queries. To lower this risk in your network, you can implement strong physical security measures to protect the network infrastructure. Also, you can make all types of man-in-the-middle attacks extremely difficult if you require digital signatures on all network packets by means of IPsec authentication headers.

#### Impact

If you configure the server to require LDAP signatures you must also configure the client. If you do not configure the client it will not be able to communicate with the server, which could cause many features to fail, including user authentication, Group Policy, and logon scripts.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\LDAP\LDAPClientIntegrity
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Negotiate signing`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network security: LDAP client signing requirements
```

#### Default Value

Negotiate signing

#### References

1. CCE-25245-2

<a id="rec-1-1-3-12-16"></a>

### 1.1.3.12.16 Set 'Network security: Minimum session security for NTLM SSP based (including secure RPC) clients' to 'Require NTLMv2 session security,Require 128-bit encryption' (Scored)

*PDF pages 235-237*

> **Derived for automation** (not CIS text): Network security: Minimum session security for NTLM SSP based (including secure RPC) clients = Require NTLMv2 session security,Require 128-bit encryption; HKLM\System\CurrentControlSet\Control\Lsa\MSV1_0\NTLMMinClientSec

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines which behaviors are allowed for applications using the NTLM Security Support Provider (SSP). The SSP Interface (SSPI) is used by applications that need authentication services. The setting does not modify how the authentication sequence works but instead require certain behaviors in applications that use the SSPI. The possible values for the Network security: Minimum session security for NTLM SSP based (including secure RPC) clients setting are: - Require message confidentiality. This option is only available in Windows XP and Windows Server 2003, the connection will fail if encryption is not negotiated. Encryption converts data into a form that is not readable until decrypted. - Require message integrity. This option is only available in Windows XP and Windows Server 2003, the connection will fail if message integrity is not negotiated. The integrity of a message can be assessed through message signing. Message signing proves that the message has not been tampered with; it attaches a cryptographic signature that identifies the sender and is a numeric representation of the contents of the message. - Require 128-bit encryption. The connection will fail if strong encryption (128-bit) is not negotiated. - Require NTLMv2 session security. The connection will fail if the NTLMv2 protocol is not negotiated. - Not Defined. The recommended state for this setting is: `Require NTLMv2 session security,Require 128-bit encryption`.

#### Rationale

You can enable all of the options for this policy setting to help protect network traffic that uses the NTLM Security Support Provider (NTLM SSP) from being exposed or tampered with by an attacker who has gained access to the same network. In other words, these options help protect against man-in-the-middle attacks.

#### Impact

Client applications that are enforcing these settings will be unable to communicate with older servers that do not support them. This setting could impact Windows Clustering when applied to servers running Windows Server 2003, see "How to apply more restrictive security settings on a Windows Server 2003-based cluster server" at http://support.microsoft.com/default.aspx?scid=kb;en-us;891597 and "You receive an "Error 0x8007042b" error message when you add or join a node to a cluster if you use NTLM version 2 in Windows Server 2003" at http://support.microsoft.com/kb/890761/ for more information on possible issues and how to resolve them.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa\MSV1_0\NTLMMinClientSec
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Require NTLMv2 session security,Require 128-bit encryption`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network security: Minimum session security for NTLM SSP based (including
secure RPC) clients
```

#### Default Value

No minimum

#### References

1. CCE-24783-3

<a id="rec-1-1-3-12-17"></a>

### 1.1.3.12.17 Set 'Network security: Minimum session security for NTLM SSP based (including secure RPC) servers' to 'Require NTLMv2 session security,Require 128-bit encryption' (Scored)

*PDF pages 237-238*

> **Derived for automation** (not CIS text): Network security: Minimum session security for NTLM SSP based (including secure RPC) servers = Require NTLMv2 session security,Require 128-bit encryption; HKLM\System\CurrentControlSet\Control\Lsa\MSV1_0\NTLMMinServerSec

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines which behaviors are allowed for applications using the NTLM Security Support Provider (SSP). The SSP Interface (SSPI) is used by applications that need authentication services. The setting does not modify how the authentication sequence works but instead require certain behaviors in applications that use the SSPI. The possible values for the Network security: Minimum session security for NTLM SSP based (including secure RPC) servers setting are: - Require message confidentiality. This option is only available in Windows XP and Windows Server 2003, the connection will fail if encryption is not negotiated. Encryption converts data into a form that is not readable until decrypted. - Require message integrity. This option is only available in Windows XP and Windows Server 2003, the connection will fail if message integrity is not negotiated. The integrity of a message can be assessed through message signing. Message signing proves that the message has not been tampered with; it attaches a cryptographic signature that identifies the sender and is a numeric representation of the contents of the message. - Require 128-bit encryption. The connection will fail if strong encryption (128-bit) is not negotiated. - Require NTLMv2 session security. The connection will fail if the NTLMv2 protocol is not negotiated. - Not Defined. The recommended state for this setting is:

`Require NTLMv2 session security,Require 128-bit encryption`.

#### Rationale

You can enable all of the options for this policy setting to help protect network traffic that uses the NTLM Security Support Provider (NTLM SSP) from being exposed or tampered with by an attacker who has gained access to the same network. That is, these options help protect against man-in-the-middle attacks.

#### Impact

Server applications that are enforcing these settings will be unable to communicate with older servers that do not support them. This setting could impact Windows Clustering when applied to servers running Windows Server 2003, see "How to apply more restrictive security settings on a Windows Server 2003-based cluster server" at http://support.microsoft.com/default.aspx?scid=kb;en-us;891597 and "You receive an "Error 0x8007042b" error message when you add or join a node to a cluster if you use NTLM version 2 in Windows Server 2003" at http://support.microsoft.com/kb/890761/ for more information on possible issues and how to resolve them.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa\MSV1_0\NTLMMinServerSec
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Require NTLMv2 session security,Require 128-bit encryption`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network security: Minimum session security for NTLM SSP based (including
secure RPC) servers
```

#### Default Value

No minimum

#### References

1. CCE-25264-3

## 1.1.3.13 Recovery console

<a id="rec-1-1-3-13-1"></a>

### 1.1.3.13.1 Set 'Recovery console: Allow automatic administrative logon' to 'Disabled' (Scored)

*PDF pages 239-240*

> **Derived for automation** (not CIS text): Recovery console: Allow automatic administrative logon = Disabled; HKLM\Software\Microsoft\Windows NT\CurrentVersion\Setup\RecoveryConsole\securitylevel

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

The recovery console is a command-line environment that is used to recover from system problems. If you enable this policy setting, the administrator account is automatically logged on to the recovery console when it is invoked during startup. The recommended state for this setting is: `Disabled`.

#### Rationale

The Recovery Console can be very useful when you need to troubleshoot and repair computers that do not start. However, it is dangerous to allow automatic logon to the console. Anyone could walk up to the server, disconnect the power to shut it down, restart it, select Recover Console from the Restart menu, and then assume full control of the server.

#### Impact

Users will have to enter a user name and password to access the Recovery Console.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows NT\CurrentVersion\Setup\RecoveryConsole\securitylevel
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Disabled`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Recovery console: Allow automatic administrative logon
```

#### Default Value

Disabled

#### References

1. CCE-24470-7

<a id="rec-1-1-3-13-2"></a>

### 1.1.3.13.2 Set 'Recovery console: Allow floppy copy and access to all drives and all folders' to 'Disabled' (Scored)

*PDF pages 240-241*

> **Derived for automation** (not CIS text): Recovery console: Allow floppy copy and access to all drives and all folders = Disabled; HKLM\Software\Microsoft\Windows NT\CurrentVersion\Setup\RecoveryConsole\setcommand

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting makes the Recovery Console SET command available, which allows you to set the following recovery console environment variables: - AllowWildCards. Enables wildcard support for some commands (such as the DEL command). - AllowAllPaths. Allows access to all files and folders on the computer. - AllowRemovableMedia. Allows files to be copied to removable media, such as a floppy disk. - NoCopyPrompt. Does not prompt when overwriting an existing file. The recommended state for this setting is: `Disabled`.

#### Rationale

An attacker who can cause the system to restart into the Recovery Console could steal sensitive data and leave no audit or access trail.

#### Impact

Users who have started a server through the Recovery Console and logged in with the builtin Administrator account will not be able to copy files and folders to a floppy disk.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows NT\CurrentVersion\Setup\RecoveryConsole\setcommand
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Disabled`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Recovery console: Allow floppy copy and access to all drives and all folders
```

#### Default Value

Disabled

#### References

1. CCE-25274-2

## 1.1.3.14 Shutdown

<a id="rec-1-1-3-14-1"></a>

### 1.1.3.14.1 Set 'Shutdown: Allow system to be shut down without having to log on' to 'Disabled' (Scored)

*PDF pages 241-242*

> **Derived for automation** (not CIS text): Shutdown: Allow system to be shut down without having to log on = Disabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System\ShutdownW ithoutLogon

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines whether a computer can be shut down when a user is not logged on. If this policy setting is enabled, the shutdown command is available on the Windows logon screen. It is recommended to disable this policy setting to restrict the ability to shut down the computer to users with credentials on the system. The recommended state for this setting is: `Disabled`.

#### Rationale

Users who can access the console locally could shut down the computer. Attackers could also walk to the local console and restart the server, which would cause a temporary DoS condition. Attackers could also shut down the server and leave all of its applications and services unavailable.

#### Impact

Operators will have to log on to servers to shut them down or restart them.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System\ShutdownW ithoutLogon
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Disabled`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Shutdown: Allow system to be shut down without having to log on
```

#### Default Value

Disabled

#### References

1. CCE-25100-9

<a id="rec-1-1-3-14-2"></a>

### 1.1.3.14.2 Set 'Shutdown: Clear virtual memory pagefile' to 'Disabled' (Scored)

*PDF pages 242-243*

> **Derived for automation** (not CIS text): Shutdown: Clear virtual memory pagefile = Disabled; HKLM\System\CurrentControlSet\Control\Session Manager\Memory Management\ClearPageFileAtShutdown

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines whether the virtual memory pagefile is cleared when the system is shut down. When this policy setting is enabled, the system pagefile is cleared each time that the system shuts down properly. If you enable this security setting, the hibernation file (Hiberfil.sys) is zeroed out when hibernation is disabled on a portable computer system. It will take longer to shut down and restart the computer, and will be especially noticeable on computers with large paging files. The recommended state for this setting is: `Disabled`.

#### Rationale

Important information that is kept in real memory may be written periodically to the page file to help Windows Server 2003 handle multitasking functions. An attacker who has physical access to a server that has been shut down could view the contents of the paging file. The attacker could move the system volume into a different computer and then analyze the contents of the paging file. Although this process is time consuming, it could expose data that is cached from random access memory (RAM) to the paging file. Caution An attacker who has physical access to the server could bypass this countermeasure by simply unplugging the server from its power source.

#### Impact

It will take longer to shut down and restart the server, especially on servers with large paging files. For a server with 2 gigabytes (GB) of RAM and a 2-GB paging file, this policy setting could increase the shutdown process by 20 to 30 minutes, or more. For some organizations, this downtime violates their internal service level agreements. Therefore, use caution before you implement this countermeasure in your environment.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Session Manager\Memory Management\ClearPageFileAtShutdown
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Disabled`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Shutdown: Clear virtual memory pagefile
```

#### Default Value

Disabled

#### References

1. CCE-25120-7

## 1.1.3.15 System cryptography

<a id="rec-1-1-3-15-1"></a>

### 1.1.3.15.1 Configure 'System cryptography: Force strong key protection for user keys stored on the computer' (Not Scored)

*PDF pages 243-245*

> **Derived for automation** (not CIS text): System cryptography: Force strong key protection for user keys stored on the computer =; HKLM\Software\Policies\Microsoft\Cryptography\ForceKeyProtection

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines whether users' private keys (such as their S-MIME keys) require a password to be used. If you configure this policy setting so that users must provide a passworda €”distinct from their domain passworda €”every time that they use a key, then it will be more difficult for an attacker to access locally stored keys, even an attacker who discovers logon passwords. Configure this setting in a manner that is consistent with the security and operational requirements of your organization.

#### Rationale

If a users account is compromised or their computer is inadvertently left unsecured the malicious user can use the keys stored for the user to access protected resources. You can configure this policy setting so that users must provide a password that is distinct from their domain password every time they use a key. This configuration makes it more difficult for an attacker to access locally stored user keys, even if the attacker takes control of the user's computer and determines their logon password.

#### Impact

Users will have to enter their password every time they access a key that is stored on their computer. For example, if users use an S-MIME certificate to digitally sign their e-mail they will be forced to enter the password for that certificate every time they send a signed email message. For some organizations the overhead that is involved using this configuration may be too high. For end user computers that are used to access sensitive data this setting could be set to "User is prompted when the key is first used," but Microsoft does not recommend enforcing this setting on servers due to the significant impact on manageability. For example, if this setting is configured to "User is prompted when the key is first used" you may not be able to configure Remote Desktop Services to use SSL certificates. More information is available in the Windows PKI blog: http://blogs.technet.com/b/pki/archive/2009/06/17/what-is-a-strong-key-protection-inwindows.aspx.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Cryptography\ForceKeyProtection
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

#### Default Value

Disabled

#### References

1. CCE-23711-5

<a id="rec-1-1-3-15-2"></a>

### 1.1.3.15.2 Set 'System cryptography: Use FIPS compliant algorithms for encryption, hashing, and signing' to 'Enabled' (Scored)

*PDF pages 245-247*

> **Derived for automation** (not CIS text): System cryptography: Use FIPS compliant algorithms for encryption, hashing, and signing = Enabled; HKLM\System\CurrentControlSet\Control\Lsa\FIPSAlgorithmPolicy\Enabled; HKLM\System\CurrentControlSet\Control\Lsa\FIPSAlgorithmPolicy, with Windows Vista and later versions of Windows it is stored at HKLM\System\CurrentControlSet\Control\Lsa\FIPSAlgorithmPolicy\Enabled. This means that you must use Windows XP or Windows Server 2003 to edit group policies and security templates which will be applied to computers running Windows XP or Windows Server 2003. However, when editing group policies or security templates which will be applied to computers running Windows Vista or Windows Server 2008 you must use Windows Vista or Windows Server 2008. The recommended state for this setting is:Enabled

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines whether the Transport Layer Security/Secure Sockets Layer (TLS/SSL) Security Provider supports only the TLS_RSA_WITH_3DES_EDE_CBC_SHA cipher suite. Although this policy setting increases security, most public Web sites that are secured with TLS or SSL do not support these algorithms. Client computers that have this policy setting enabled will also be unable to connect to Terminal Services on servers that are not configured to use the FIPS compliant algorithms. Note If you enable this policy setting, computer performance will be slower because the 3DES process is performed on each block of data in the file three times. This policy setting should only be enabled if your organization is required to be FIPS compliant. Important: This setting is recorded in different registry locations depending upon the version of Windows being used. For Windows XP and Windows Server 2003 it is stored at HKLM\System\CurrentControlSet\Control\Lsa\FIPSAlgorithmPolicy, with Windows Vista and later versions of Windows it is stored at HKLM\System\CurrentControlSet\Control\Lsa\FIPSAlgorithmPolicy\Enabled. This means that you must use Windows XP or Windows Server 2003 to edit group policies and security templates which will be applied to computers running Windows XP or Windows Server 2003. However, when editing group policies or security templates which will be applied to computers running Windows Vista or Windows Server 2008 you must use Windows Vista or Windows Server 2008. The recommended state for this setting is: `Enabled`.

#### Rationale

You can enable this policy setting to ensure that the computer will use the most powerful algorithms that are available for digital encryption, hashing and signing. Use of these algorithms will minimize the risk of compromise of digitally encrypted or signed data by an unauthorized user.

#### Impact

Client computers that have this policy setting enabled will be unable to communicate by means of digitally encrypted or signed protocols with servers that do not support these algorithms. Network clients that do not support these algorithms will not be able to use servers that require them for network communications. For example, many Apache-based Web servers are not configured to support TLS. If you enable this setting, you also need to configure Internet Explorer to use TLS. This policy setting also affects the encryption level that is used for the Remote Desktop Protocol (RDP). The Remote Desktop Connection tool uses the RDP protocol to communicate with servers that run Terminal Services and client computers that are configured for remote control; RDP connections will fail if both computers are not configured to use the same encryption algorithms. To enable Internet Explore to use TLS 1. On the Internet Explorer Tools menu, click Internet Options. 2. Click the Advanced tab. 3. Select the Use TLS 1.0 check box. It is also possible to configure this policy setting through Group Policy or by using the Internet Explorer Administrators Kit. Client computers running Windows XP, Windows XP SP1 and Windows XP SP2 that try to connect to a Terminal Services server that has this setting enabled will be unable to communicate with the server until an updated version of the Terminal Services client is installed. This issue could allo affect Remote Assistance and Remote Desktop connections. For more information about the issue and how to resolve it see "Remote Assistance connection to Windows Server 2003 with FIPS encryption does not work" at http://support.microsoft.com/default.aspx?scid=kb;en-us;811770. Microsoft .NET Framework applications such as Microsoft ASP.NET that use use cryptographic algorithms which are not validated by NIST to be FIPS 140 compliant may fail. Use of cryptographic algorithm classes that are not FIPS validated will cause an InvalidOperationException exception to occur. See ""System cryptography: Use FIPS compliant algorithms for encryption, hashing, and signing" security setting effects in Windows XP and in later versions of Windows" for more information: http://support.microsoft.com/kb/811833. For more information about the impact of this setting see "FIPS 140 Evaluation" available at: http://technet.microsoft.com/en-us/library/cc750357.aspx.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa\FIPSAlgorithmPolicy\Enabled
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Enabled`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\System cryptography: Use FIPS compliant algorithms for encryption, hashing,
and signing
```

#### Default Value

Disabled

#### References

1. CCE-23921-0

## 1.1.3.16 System objects

<a id="rec-1-1-3-16-1"></a>

### 1.1.3.16.1 Set 'System objects: Require case insensitivity for nonWindows subsystems' to 'Enabled' (Scored)

*PDF pages 247-248*

> **Derived for automation** (not CIS text): System objects: Require case insensitivity for nonWindows subsystems = Enabled; HKLM\System\CurrentControlSet\Control\Session Manager\Kernel\ObCaseInsensitive

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines whether case insensitivity is enforced for all subsystems. The Microsoft Win32' subsystem is case insensitive. However, the kernel supports case sensitivity for other subsystems, such as the Portable Operating System Interface for UNIX (POSIX). Because Windows is case insensitive (but the POSIX subsystem will support case sensitivity), failure to enforce this policy setting makes it possible for a user of the POSIX subsystem to create a file with the same name as another file by using mixed case to label it. Such a situation can block access to these files by another user who uses typical Win32 tools, because only one of the files will be available. The recommended state for this setting is: `Enabled`.

#### Rationale

Because Windows is case-insensitive but the POSIX subsystem will support case sensitivity, failure to enable this policy setting would make it possible for a user of that subsystem to create a file with the same name as another file but with a different mix of upper and lower case letters. Such a situation could potentially confuse users when they try to access such files from normal Win32 tools because only one of the files will be available.

#### Impact

All subsystems will be forced to observe case insensitivity. This configuration may confuse users who are familiar with any UNIX-based operating systems that is case-sensitive.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Session Manager\Kernel\ObCaseInsensitive
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Enabled`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\System objects: Require case insensitivity for non-Windows subsystems
```

#### Default Value

Enabled

#### References

1. CCE-24870-8

<a id="rec-1-1-3-16-2"></a>

### 1.1.3.16.2 Set 'System objects: Strengthen default permissions of internal system objects (e.g. Symbolic Links)' to 'Enabled' (Scored)

*PDF pages 248-249*

> **Derived for automation** (not CIS text): System objects: Strengthen default permissions of internal system objects (e.g. Symbolic Links) = Enabled; HKLM\System\CurrentControlSet\Control\Session Manager\ProtectionMode

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines the strength of the default discretionary access control list (DACL) for objects. The setting helps secure objects that can be located and shared among processes and its default configuration strengthens the DACL, because it allows users who are not administrators to read shared objects but does not allow them to modify any that they did not create. The recommended state for this setting is: `Enabled`.

#### Rationale

This setting determines the strength of the default DACL for objects. Windows Server 2003 maintains a global list of shared computer resources so that objects can be located and shared among processes. Each type of object is created with a default DACL that specifies who can access the objects and with what permissions. If you enable this setting, the default DACL is strengthened because non-administrator users are allowed to read shared objects but not modify shared objects that they did not create.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Session Manager\ProtectionMode
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Enabled`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\System objects: Strengthen default permissions of internal system objects (e.g. Symbolic Links)
```

#### Default Value

Enabled

#### References

1. CCE-24633-0

## 1.1.3.17 System settings

<a id="rec-1-1-3-17-1"></a>

### 1.1.3.17.1 Configure 'System settings: Optional subsystems' (Not Scored)

*PDF pages 249-251*

> **Derived for automation** (not CIS text): System settings: Optional subsystems =; HKLM\System\CurrentControlSet\Control\Session

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines which subsystems are used to support applications in your environment. Note: When you configure this setting you specify a list of one or more objects. The delimiter used when entering the list is a line feed or carriage return, that is, type the first object on the list, press the Enter button, type the next object, press Enter again, etc. The setting value is stored as a comma-delimited list in group policy security templates. It is also rendered as a comma-delimited list in Group Policy Editor's display pane and the Resultant Set of Policy console. It is recorded in the registry as a line-feed delimited list in a REG_MULTI_SZ value. Configure this setting in a manner that is consistent with the security and operational requirements of your organization.

#### Rationale

The POSIX subsystem is an Institute of Electrical and Electronic Engineers (IEEE) standard that defines a set of operating system services. The POSIX subsystem is required if the server supports applications that use that subsystem. The POSIX subsystem introduces a security risk that relates to processes that can potentially persist across logons. If a user starts a process and then logs out, there is a potential that the next user who logs on to the computer could access the previous user's process. This potential is dangerous, because anything the second user does with that process will be performed with the privileges of the first user.

#### Impact

Applications that rely on the POSIX subsystem will no longer operate. For example, Microsoft Services for Unix (SFU) installs an updated version of the POSIX subsystem that is required, so you would need to reconfigure this setting in a Group Policy for any servers that use SFU.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Session
Manager\SubSystems\optional
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

#### Default Value

Posix

#### References

1. CCE-24878-1

<a id="rec-1-1-3-17-2"></a>

### 1.1.3.17.2 Set 'System settings: Use Certificate Rules on Windows Executables for Software Restriction Policies' to 'Enabled' (Scored)

*PDF pages 251-252*

> **Derived for automation** (not CIS text): System settings: Use Certificate Rules on Windows Executables for Software Restriction Policies = Enabled; HKLM\Software\Policies\Microsoft\Windows\Safer\CodeIdentifiers\Authentic odeEnabled

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines whether digital certificates are processed when software restriction policies are enabled and a user or process attempts to run software with an .exe file name extension. It enables or disables certificate rules (a type of software restriction policies rule). With software restriction policies, you can create a certificate rule that will allow or disallow the execution of Authenticode'-signed software, based on the digital certificate that is associated with the software. For certificate rules to take effect in software restriction policies, you must enable this policy setting. The recommended state for this setting is: `Enabled`.

#### Rationale

Software restriction policies help to protect users and computers because they can prevent the execution of unauthorized code, such as viruses and Trojans horses.

#### Impact

If you enable certificate rules, software restriction policies check a certificate revocation list (CRL) to ensure that the software's certificate and signature are valid. This checking process may negatively affect performance when signed programs start. To disable this feature you can edit the software restriction policies in the desired GPO. On the Trusted Publishers Properties dialog box, clear the Publisher and Timestamp check boxes.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\Safer\CodeIdentifiers\Authentic odeEnabled
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Enabled`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\System settings: Use Certificate Rules on Windows Executables for Software Restriction Policies
```

#### Default Value

Disabled

#### References

1. CCE-24939-1

## 1.1.3.18 User Account Control

<a id="rec-1-1-3-18-1"></a>

### 1.1.3.18.1 Set 'User Account Control: Admin Approval Mode for the Built-in Administrator account' to 'Enabled' (Scored)

*PDF pages 252-253*

> **Derived for automation** (not CIS text): User Account Control: Admin Approval Mode for the Built-in Administrator account = Enabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System\FilterAdm inistratorToken

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting controls the behavior of Admin Approval Mode for the built-in Administrator account. The options are: - Enabled: The built-in Administrator account uses Admin Approval Mode. By default, any operation that requires elevation of privilege will prompt the user to approve the operation. - Disabled: (Default) The built-in Administrator account runs all applications with full administrative privilege. The recommended state for this setting is: `Enabled`.

#### Rationale

One of the risks that the User Account Control feature introduced with Windows Vista is trying to mitigate is that of malicious software running under elevated credentials without the user or administrator being aware of its activity. An attack vector for these programs was to discover the password of the account named "Administrator" because that user account was created for all installations of Windows. To address this risk, in Windows Vista the built-in Administrator account is disabled. In a default installation of a new computer, accounts with administrative control over the computer are initially set up in one of two ways: - If the computer is not joined to a domain, the first user account you create has the equivalent permissions as a local administrator. - If the computer is joined to a domain, no local administrator accounts are created. The Enterprise or Domain Administrator must log on to the computer and create one if a local administrator account is warranted. Once Windows Vista is installed, the built-in Administrator account may be enabled, but we strongly recommend that this account remain disabled.

#### Impact

Users that log on using the local Administrator account will be prompted for consent whenever a program requests an elevation in privilege.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System\FilterAdm inistratorToken
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Enabled`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\User Account Control: Admin Approval Mode for the Built-in Administrator account
```

#### Default Value

Disabled

#### References

1. CCE-24134-9

<a id="rec-1-1-3-18-2"></a>

### 1.1.3.18.2 Set 'User Account Control: Allow UIAccess applications to prompt for elevation without using the secure desktop' to 'Disabled' (Scored)

*PDF pages 253-255*

> **Derived for automation** (not CIS text): User Account Control: Allow UIAccess applications to prompt for elevation without using the secure desktop = Disabled; HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System\EnableUIA DesktopToggle

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting controls whether User Interface Accessibility (UIAccess or UIA) programs can automatically disable the secure desktop for elevation prompts used by a standard user. - Enabled: UIA programs, including Windows Remote Assistance, automatically disable the secure desktop for elevation prompts. If you do not disable the "User Account Control: Switch to the secure desktop when prompting for elevation" policy setting, the prompts appear on the interactive user's desktop instead of the secure desktop.

- Disabled: (Default) The secure desktop can be disabled only by the user of the interactive desktop or by disabling the "User Account Control: Switch to the secure desktop when prompting for elevation" policy setting. The recommended state for this setting is: `Disabled`.

#### Rationale

One of the risks that the UAC feature introduced with Windows Vista is trying to mitigate is that of malicious software running under elevated credentials without the user or administrator being aware of its activity. This setting allows the administrator to perform operations that require elevated privileges while connected via Remote Assistance. This increases security in that organizations can use UAC even when end user support is provided remotely. However, it also reduces security by adding the risk that an administrator might allow an unprivileged user to share elevated privileges for an application that the adminstrator needs to use during the Remote Desktop session.

#### Impact

If you enable this setting, ("User Account Control: Allow UIAccess applications to prompt for elevation without using the secure desktop), requests for elevation are automatically sent to the interactive desktop (not the secure desktop) and also appear on the remote administrator's view of the desktop during a Windows Remote Assistance session, and the remote administrator is able to provide the appropriate credentials for elevation. This setting does not change the behavior of the UAC elevation prompt for administrators.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System\EnableUIA DesktopToggle
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Disabled`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\User Account Control: Allow UIAccess applications to prompt for elevation without using the secure desktop
```

#### Default Value

Disabled

#### References

1. CCE-23295-9

<a id="rec-1-1-3-18-3"></a>

### 1.1.3.18.3 Set 'User Account Control: Behavior of the elevation prompt for administrators in Admin Approval Mode' to 'Prompt for consent for non-Windows binaries' (Scored)

*PDF pages 255-256*

> **Derived for automation** (not CIS text): User Account Control: Behavior of the elevation prompt for administrators in Admin Approval Mode = Prompt for consent for non-Windows binaries; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System\ConsentPr omptBehaviorAdmin

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting controls the behavior of the elevation prompt for administrators. The options are: - Elevate without prompting: Allows privileged accounts to perform an operation that requires elevation without requiring consent or credentials. Note: Use this option only in the most constrained environments. - Prompt for credentials on the secure desktop: When an operation requires elevation of privilege, the user is prompted on the secure desktop to enter a privileged user name and password. If the user enters valid credentials, the operation continues with the user's highest available privilege. - Prompt for consent on the secure desktop: When an operation requires elevation of privilege, the user is prompted on the secure desktop to select either Permit or Deny. If the user selects Permit, the operation continues with the user's highest available privilege. - Prompt for credentials: When an operation requires elevation of privilege, the user is prompted to enter an administrative user name and password. If the user enters valid credentials, the operation continues with the applicable privilege. - Prompt for consent: When an operation requires elevation of privilege, the user is prompted to select either Permit or Deny. If the user selects Permit, the operation continues with the user's highest available privilege. - Prompt for consent for non-Windows binaries: (Default) When an operation for a nonMicrosoft application requires elevation of privilege, the user is prompted on the secure desktop to select either Permit or Deny. If the user selects Permit, the operation continues with the user's highest available privilege. The recommended state for this setting is:

`Prompt for consent for non-Windows binaries`.

#### Rationale

One of the risks that the UAC feature introduced with Windows Vista is trying to mitigate is that of malicious software running under elevated credentials without the user or administrator being aware of its activity. This setting raises awareness to the administrator of elevated privilege operations and permits the administrator to prevent a malicious program from elevating its privilege when the program attempts to do so.

#### Impact

This policy setting controls the behavior of the elevation prompt for administrators.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System\ConsentPr omptBehaviorAdmin
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Prompt for consent for non-Windows binaries`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\User Account Control: Behavior of the elevation prompt for administrators in Admin Approval Mode
```

#### Default Value

Prompt for consent for non-Windows binaries

#### References

1. CCE-23877-4

<a id="rec-1-1-3-18-4"></a>

### 1.1.3.18.4 Set 'User Account Control: Behavior of the elevation prompt for standard users' to 'Prompt for credentials' (Scored)

*PDF pages 256-258*

> **Derived for automation** (not CIS text): User Account Control: Behavior of the elevation prompt for standard users = Prompt for credentials; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System\ConsentPr omptBehaviorUser

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting controls the behavior of the elevation prompt for standard users. The options are: - Prompt for credentials: When an operation requires elevation of privilege, the user is prompted to enter an administrative user name and password. If the user enters valid credentials, the operation continues with the applicable privilege. - Automatically deny elevation requests: When an operation requires elevation of privilege, a configurable access denied error message is displayed. An enterprise that is running desktops as standard user may choose this setting to reduce help desk calls. - Prompt for credentials on the secure desktop: (Default) When an operation requires elevation of privilege, the user is prompted on the secure desktop to enter a different user name and password. If the user enters valid credentials, the operation continues with the applicable privilege. Note that this option was introduced in Windows 7 and it is not applicable to computers running Windows Vista or Windows Server 2008. The recommended state for this setting is: `Prompt for credentials`.

#### Rationale

One of the risks that the User Account Control feature introduced with Windows Vista is trying to mitigate is that of malicious programs running under elevated credentials without the user or administrator being aware of their activity. This setting raises awareness to the user that a program requires the use of elevated privilege operations and requires that the user be able to supply administrative credentials in order for the program to run.

#### Impact

Users will need to provide administrative passwords to be able to run programs with elevated privileges. This could cause an increased load on IT staff while the programs that are impacted are identified and standard operating procedures are modified to support least privilege operations.

**Default Value:** Prompt

for credentials

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System\ConsentPr omptBehaviorUser
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Prompt for credentials`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\User Account Control: Behavior of the elevation prompt for standard users
```

#### References

1. CCE-24519-1

<a id="rec-1-1-3-18-5"></a>

### 1.1.3.18.5 Set 'User Account Control: Detect application installations and prompt for elevation' to 'Enabled' (Scored)

*PDF pages 258-259*

> **Derived for automation** (not CIS text): User Account Control: Detect application installations and prompt for elevation = Enabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System\EnableIns tallerDetection

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting controls the behavior of application installation detection for the computer. The options are: - Enabled: (Default for home) When an application installation package is detected that requires elevation of privilege, the user is prompted to enter an administrative user name and password. If the user enters valid credentials, the operation continues with the applicable privilege. - Disabled: (Default for enterprise) Application installation packages are not detected and prompted for elevation. Enterprises that are running standard user desktops and use delegated installation technologies such as Group Policy Software Installation or Systems Management Server (SMS) should disable this policy setting. In this case, installer detection is unnecessary. The recommended state for this setting is: `Enabled`.

#### Rationale

Some malicious software will attempt to install itself after being given permission to run. For example, malicious software with a trusted application shell. The user may have given permission for the program to run because the program is trusted, but if they are then prompted for installation of an unknown component this provides another way of trapping the software before it can do damage

#### Impact

Users will need to provide administrative passwords to be able to install programs.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System\EnableIns tallerDetection
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Enabled`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\User Account Control: Detect application installations and prompt for
elevation
```

#### Default Value

Enabled

#### References

1. CCE-24498-8

<a id="rec-1-1-3-18-6"></a>

### 1.1.3.18.6 Set 'User Account Control: Only elevate executables that are signed and validated' to 'Disabled' (Scored)

*PDF pages 259-260*

> **Derived for automation** (not CIS text): User Account Control: Only elevate executables that are signed and validated = Disabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System\ValidateA dminCodeSignatures

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting enforces public key infrastructure (PKI) signature checks for any interactive applications that request elevation of privilege. Enterprise administrators can control which applications are allowed to run by adding certificates to the Trusted Publishers certificate store on local computers. The options are: - Enabled: Enforces the PKI certification path validation for a given executable file before it is permitted to run. - Disabled: (Default) Does not enforce PKI certification path validation before a given executable file is permitted to run. The recommended state for this setting is: `Disabled`.

#### Rationale

Intellectual property, personally identifiable information, and other confidential data are normally manipulated by applications on the computer and require elevated credentials to get access to the information. Users and administrators inherently trust applications used with these information sources and provide their credentials. If one of these applications is replaced by a rogue application that appears identical to the trusted application the confidential data could be compromised and the user's administrative credentials would also be compromised.

#### Impact

Enabling this setting requires that you have a PKI infrastructure and that your Enterprise administrators have populated the Trusted Root Store with the certificates for the allowed applications. Some older applications are not signed and will not be able to be used in an environment that is hardened with this setting. You should carefully test your applications in a pre-production environment before implementing this setting. For information about the steps required to test application compatibility, make application compatibility fixes, and sign installer packages to prepare your organization for deployment of Windows Vista User Account Control, see Understanding and Configuring User Account Control in Windows Vista (http://go.microsoft.com/fwlink/?LinkID=79026). Control over the applications that are installed on the desktops and the hardware that is able to join your domain should provide similar protection from the vulnerability addressed by this setting. Additionally, the level of protection provided by this setting is not an assurance that all rogue applications will be found

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System\ValidateA dminCodeSignatures
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Disabled`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\User Account Control: Only elevate executables that are signed and validated
```

#### Default Value

Disabled

#### References

1. CCE-23880-8

<a id="rec-1-1-3-18-7"></a>

### 1.1.3.18.7 Set 'User Account Control: Only elevate UIAccess applications that are installed in secure locations' to 'Enabled' (Scored)

*PDF pages 261-262*

> **Derived for automation** (not CIS text): User Account Control: Only elevate UIAccess applications that are installed in secure locations = Enabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System\EnableSec ureUIAPaths

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting controls whether applications that request to run with a User Interface Accessibility (UIAccess) integrity level must reside in a secure location in the file system. Secure locations are limited to the following: - a €¦\Program Files\, including subfolders - a €¦\Windows\system32\ - a €¦\Program Files (x86)\, including subfolders for 64-bit versions of Windows Note: Windows enforces a public key infrastructure (PKI) signature check on any interactive application that requests to run with a UIAccess integrity level regardless of the state of this security setting. The options are: - Enabled: (Default) If an application resides in a secure location in the file system, it runs only with UIAccess integrity. - Disabled: An application runs with UIAccess integrity even if it does not reside in a secure location in the file system. The recommended state for this setting is: `Enabled`.

#### Rationale

UIAccess Integrity allows an application to bypass User Interface Privilege Isolation (UIPI) restrictions when an application is elevated in privilege from a standard user to an administrator. This is required to support accessibility features such as screen readers that are transmitting user interfaces to alternative forms. A process that is started with UIAccess rights has the following abilities: - To set the foreground window. - To drive any application window using SendInput function. - To use read input for all integrity levels using low-level hooks, raw input, GetKeyState, GetAsyncKeyState, and GetKeyboardInput. - To set journal hooks. - To uses AttachThreadInput to attach a thread to a higher integrity input queue.

#### Impact

If the application that requests UIAccess meets the UIAccess setting requirements, Windows Vista starts the application with the ability to bypass most of the UIPI restrictions. If the application does not meet the security restrictions, the application will be started without UIAccess rights and can interact only with applications at the same or lower privilege level.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System\EnableSec ureUIAPaths
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Enabled`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\User Account Control: Only elevate UIAccess applications that are installed in secure locations
```

#### Default Value

Enabled

#### References

1. CCE-25471-4

<a id="rec-1-1-3-18-8"></a>

### 1.1.3.18.8 Set 'User Account Control: Run all administrators in Admin Approval Mode' to 'Enabled' (Scored)

*PDF pages 262-263*

> **Derived for automation** (not CIS text): User Account Control: Run all administrators in Admin Approval Mode = Enabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System\EnableLUA

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting controls the behavior of all User Account Control (UAC) policy settings for the computer. If you change this policy setting, you must restart your computer. The options are: - Enabled: (Default) Admin Approval Mode is enabled. This policy must be enabled and related UAC policy settings must also be set appropriately to allow the built-in Administrator account and all other users who are members of the Administrators group to run in Admin Approval Mode. - Disabled: Admin Approval Mode and all related UAC policy settings are disabled. Note: If this policy setting is disabled, the Security Center notifies you that the overall security of the operating system has been reduced. The recommended state for this setting is: `Enabled`.

#### Rationale

This is the setting that turns on or off UAC. If this setting is disabled, UAC will not be used and any security benefits and risk mitigations that are dependent on UAC will not be present on the system.

#### Impact

Users and administrators will need to learn to work with UAC prompts and adjust their work habits to use least privilege operations.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System\EnableLUA
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Enabled`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\User Account Control: Run all administrators in Admin Approval Mode
```

#### Default Value

Enabled

#### References

1. CCE-23653-9

<a id="rec-1-1-3-18-9"></a>

### 1.1.3.18.9 Set 'User Account Control: Switch to the secure desktop when prompting for elevation' to 'Enabled' (Scored)

*PDF pages 263-264*

> **Derived for automation** (not CIS text): User Account Control: Switch to the secure desktop when prompting for elevation = Enabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System\PromptOnS ecureDesktop

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting controls whether the elevation request prompt is displayed on the interactive user's desktop or the secure desktop. The options are: - Enabled: (Default) All elevation requests go to the secure desktop regardless of prompt behavior policy settings for administrators and standard users. - Disabled: All elevation requests go to the interactive user's desktop. Prompt behavior policy settings for administrators and standard users are used. The recommended state for this setting is: `Enabled`.

#### Rationale

Elevation prompt dialog boxes can be spoofed, causing users to disclose their passwords to malicious software.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System\PromptOnS ecureDesktop
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Enabled`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\User Account Control: Switch to the secure desktop when prompting for
elevation
```

#### Default Value

Enabled

#### References

1. CCE-23656-2

<a id="rec-1-1-3-18-10"></a>

### 1.1.3.18.10 Set 'User Account Control: Virtualize file and registry write failures to per-user locations' to 'Enabled' (Scored)

*PDF pages 264-265*

> **Derived for automation** (not CIS text): User Account Control: Virtualize file and registry write failures to per-user locations = Enabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System\EnableVir tualization; HKLM\Software. The options are: - Enabled: (Default) Application write failures are redirected at run time to defined user locations for both the file system and registry. - Disabled: Applications that write data to protected locations fail. The recommended state for this setting is:Enabled

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting controls whether application write failures are redirected to defined registry and file system locations. This policy setting mitigates applications that run as administrator and write run-time application data to %ProgramFiles%, %Windir%, %Windir%\system32, or HKLM\Software. The options are: - Enabled: (Default) Application write failures are redirected at run time to defined user locations for both the file system and registry. - Disabled: Applications that write data to protected locations fail. The recommended state for this setting is: `Enabled`.

#### Rationale

This setting reduces vulnerabilities by ensuring that legacy applications only write data to permitted locations.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System\EnableVir tualization
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Enabled`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\User Account Control: Virtualize file and registry write failures to per-user locations
```

#### Default Value

Enabled

#### References

1. CCE-24231-3

## 1.1.4 User Rights Assignments

<a id="rec-1-1-4-1"></a>

### 1.1.4.1 Configure 'Deny log on through Remote Desktop Services' (Not Scored)

*PDF pages 266-267*

> **Derived for automation** (not CIS text): Deny log on through Remote Desktop Services =

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines whether users can log on as Terminal Services clients. After the baseline member server is joined to a domain environment, there is no need to use local accounts to access the server from the network. Domain accounts can access the server for administration and end-user processing. Configure this setting in a manner that is consistent with the security and operational requirements of your organization.

#### Rationale

Any account with the right to log on through Terminal Services could be used to log on to the remote console of the computer. If this user right is not restricted to legitimate users who need to log on to the console of the computer, unauthorized users might download and run malicious software that elevates their privileges.

#### Impact

If you assign the Deny log on through Terminal Services user right to other groups, you could limit the abilities of users who are assigned to specific administrative roles in your environment. Accounts that have this user right will be unable to connect to the computer through either Terminal Services or Remote Assistance. You should confirm that delegated tasks will not be negatively impacted.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

#### Default Value

No one

#### References

1. CCE-23273-6

<a id="rec-1-1-4-2"></a>

### 1.1.4.2 Configure 'Log on as a service' (Not Scored)

*PDF pages 267-268*

> **Derived for automation** (not CIS text): Log on as a service =

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows accounts to launch network services or to register a process as a service running on the system. This user right should be restricted on any computer in a high security environment, but because many applications may require this privilege, it should be carefully evaluated and tested before configuring it in an enterprise environment. On Windows Vistabased computers, no users or groups have this privilege by default. Configure this setting in a manner that is consistent with the security and operational requirements of your organization.

#### Rationale

Log on as a service is a powerful user right because it allows accounts to launch network services or services that run continuously on a computer, even when no one is logged on to the console. The risk is reduced by the fact that only users with administrative privileges can install and configure services. An attacker who has already attained that level of access could configure the service to run with the Local System account.

#### Impact

On most computers, this is the default configuration and there will be no negative impact. However, if you have installed optional components such as ASP.NET or IIS, you may need to assign the Log on as a service user right to additional accounts that are required by those components. IIS requires that this user right be explicitly granted to the ASPNET user account.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

#### Default Value

No one

#### References

1. CCE-25619-8

<a id="rec-1-1-4-3"></a>

### 1.1.4.3 Set 'Access Credential Manager as a trusted caller' to 'No One' (Scored)

*PDF pages 268-269*

> **Derived for automation** (not CIS text): Access Credential Manager as a trusted caller = No One

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This security setting is used by Credential Manager during Backup and Restore. No accounts should have this user right, as it is only assigned to Winlogon. Users' saved credentials might be compromised if this user right is assigned to other entities. The recommended state for this setting is: `No One`.

#### Rationale

If an account is given this right the user of the account may create an application that calls into Credential Manager and is returned the credentials for another user.

#### Impact

None, this is the default configuration

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `No One`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Access Credential Manager as a trusted caller
```

#### Default Value

No one

#### References

1. CCE-25683-4

<a id="rec-1-1-4-4"></a>

### 1.1.4.4 Configure 'Access this computer from the network' (Scored)

*PDF pages 269-270*

> **Derived for automation** (not CIS text): Access this computer from the network = Administrators, Authenticated Users, ENTERPRISE DOMAIN CONTROLLERS

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows other users on the network to connect to the computer and is required by various network protocols that include Server Message Block (SMB)based protocols, NetBIOS, Common Internet File System (CIFS), and Component Object Model Plus (COM+).

- Level 1 - Domain Controller. The recommended state for this setting is: `Administrators, Authenticated Users, ENTERPRISE DOMAIN CONTROLLERS`. Level 1 - Member Server. The recommended state for this setting is:

```
Administrators, Authenticated Users.
```

#### Rationale

Users who can connect from their computer to the network can access resources on target computers for which they have permission. For example, the Access this computer from the network user right is required for users to connect to shared printers and folders. If this user right is assigned to the Everyone group, then anyone in the group will be able to read the files in those shared folders. However, this situation is unlikely for new installations of Windows Server 2003 with Service Pack 1 (SP1), because the default share and NTFS permissions in Windows Server 2003 do not include the Everyone group. This vulnerability may have a higher level of risk for computers that you upgrade from Windows NT 4.0 or Windows 2000, because the default permissions for these operating systems are not as restrictive as the default permissions in Windows Server 2003.

#### Impact

If you remove the Access this computer from the network user right on domain controllers for all users, no one will be able to log on to the domain or use network resources. If you remove this user right on member servers, users will not be able to connect to those servers through the network. Successful negotiation of IPsec connections requires that the initiating machine has this right, therefor it is recommended that it is assigned to the Users group.If you have installed optional components such as ASP.NET or Internet Information Services (IIS), you may need to assign this user right to additional accounts that are required by those components. It is important to verify that authorized users are assigned this user right for the computers they need to access the network.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Access this computer from the network
```

#### Default Value

Everyone, Administrators, Users, Backup Operators

#### References

1. CCE-24938-3

<a id="rec-1-1-4-5"></a>

### 1.1.4.5 Set 'Act as part of the operating system' to 'No One' (Scored)

*PDF pages 270-271*

> **Derived for automation** (not CIS text): Act as part of the operating system = No One

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows a process to assume the identity of any user and thus gain access to the resources that the user is authorized to access. The recommended state for this setting is: `No One`.

#### Rationale

The Act as part of the operating system user right is extremely powerful. Anyone with this user right can take complete control of the computer and erase evidence of their activities.

#### Impact

There should be little or no impact because the Act as part of the operating system user right is rarely needed by any accounts other than the Local System account.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `No One`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Act as part of the operating system
```

#### Default Value

No one

#### References

1. CCE-25043-1

<a id="rec-1-1-4-6"></a>

### 1.1.4.6 Set 'Add workstations to domain' to 'Administrators' (Scored)

*PDF pages 271-273*

> **Derived for automation** (not CIS text): Add workstations to domain = Administrators

#### Profile Applicability

Level 1 - Domain Controller

#### Description

This policy setting specifies which users can add computer workstations to a specific domain. For this policy setting to take effect, it must be assigned to the user as part of the Default Domain Controller Policy for the domain. A user who has been assigned this right can add up to 10 workstations to the domain. Users who have been assigned the Create Computer Objects permission for an OU or the Computers container in Active Directory can add an unlimited number of computers to the domain, regardless of whether they have been assigned the Add workstations to a domain user right.

By default, all users in the Authenticated Users group have the ability to add up to 10 computer accounts to an Active Directory domain. These new computer accounts are created in the Computers container. In Windowsbased networks, the term security principal is defined as a user, group, or computer that is automatically assigned a security identifier to control access to resources. In an Active Directory domain, each computer account is a full security principal with the ability to authenticate and access domain resources. However, some organizations may want to limit the number of computers in an Active Directory environment so that they can consistently track, build, and manage the computers. If users are allowed to add computers to the domain, tracking and management efforts would be hampered. Also, users could perform activities that are more difficult to trace because of their ability to create additional unauthorized domain computers.

The recommended state for this setting is: `Administrators`.

#### Rationale

The Add workstations to domain user right presents a moderate vulnerability. Users with this right could add a computer to the domain that is configured in a way that violates organizational security policies. For example, if your organization does not want its users to have administrative privileges on their computers, a user could install Windows on his or her computer and then add the computer to the domain. The user would know the password for the local administrator account, and could log on with that account and then add his or her domain account to the local Administrators group.

#### Impact

For organizations that have never allowed users to set up their own computers and add them to the domain, this countermeasure will have no impact. For those that have allowed some or all users to configure their own computers, this countermeasure will force the organization to establish a formal process for these procedures going forward. It will not affect existing computers unless they are removed from and re-added to the domain.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Add workstations to domain
```

#### Default Value

Not defined (Authenticated Users for domain controllers)

#### References

1. CCE-23271-0

<a id="rec-1-1-4-7"></a>

### 1.1.4.7 Set 'Adjust memory quotas for a process' to 'Administrators, Local Service, Network Service' (Scored)

*PDF pages 273-274*

> **Derived for automation** (not CIS text): Adjust memory quotas for a process = Administrators, Local Service, Network Service

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows a user to adjust the maximum amount of memory that is available to a process. The ability to adjust memory quotas is useful for system tuning, but it can be abused. In the wrong hands, it could be used to launch a denial of service (DoS) attack. The recommended state for this setting is: `Administrators, Local Service, Network` `Service`.

#### Rationale

A user with the Adjust memory quotas for a process privilege can reduce the amount of memory that is available to any process, which could cause business-critical network applications to become slow or to fail. In the wrong hands, this privilege could be used to start a denial of service (DoS) attack.

#### Impact

Organizations that have not restricted users to roles with limited privileges will find it difficult to impose this countermeasure. Also, if you have installed optional components such as ASP.NET or IIS, you may need to assign the Adjust memory quotas for a process user right to additional accounts that are required by those components. IIS requires that this privilege be explicitly assigned to the IWAM_<ComputerName>, Network Service, and Service accounts. Otherwise, this countermeasure should have no impact on most computers. If this user right is necessary for a user account, it can be assigned to a local computer account instead of a domain account.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators, Local Service, Network Service`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Adjust memory quotas for a process
```

#### Default Value

LOCAL SERVICE, NETWORK SERVICE, Administrators

#### References

1. CCE-25112-4

<a id="rec-1-1-4-8"></a>

### 1.1.4.8 Set 'Allow log on locally' to 'Administrators' (Scored)

*PDF pages 274-275*

> **Derived for automation** (not CIS text): Allow log on locally = Administrators

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines which users can interactively log on to computers in your environment. Logons that are initiated by pressing the CTRL+ALT+DEL key sequence on the client computer keyboard require this user right. Users who attempt to log on through Terminal Services or IIS also require this user right. The Guest account is assigned this user right by default. Although this account is disabled by default, it is recommended that you enable this setting through Group Policy. However, this user right should generally be restricted to the Administrators and Users groups. Assign this user right to the Backup Operators group if your organization requires that they have this capability. The recommended state for this setting is: `Administrators`.

#### Rationale

Any account with the Allow log on locally user right can log on at the console of the computer. If you do not restrict this user right to legitimate users who need to be able to log on to the console of the computer, unauthorized users could download and run malicious software to elevate their privileges.

#### Impact

If you remove these default groups, you could limit the abilities of users who are assigned to specific administrative roles in your environment. If you have installed optional components such as ASP.NET or Internet Information Services, you may need to assign Allow log on locally user right to additional accounts that are required by those components. For example, IIS 6 requires that this user right be assigned to the IUSR_<ComputerName> account for certain features; see "Default permissions and user rights for IIS 6.0" for more information: http://support.microsoft.com/?id=812614. You should confirm that delegated activities will not be adversely affected by any changes that you make to the Allow log on locally user rights assignments.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Allow log on locally
```

#### Default Value

Administrators, Users, Backup Operators

#### References

1. CCE-25228-8

<a id="rec-1-1-4-9"></a>

### 1.1.4.9 Set 'Allow log on through Remote Desktop Services' to 'Administrators' (Scored)

*PDF pages 275-276*

> **Derived for automation** (not CIS text): Allow log on through Remote Desktop Services = Administrators

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines which users or groups have the right to log on as a Terminal Services client. Remote desktop users require this user right. If your organization uses Remote Assistance as part of its help desk strategy, create a group and assign it this user right through Group Policy. If the help desk in your organization does not use Remote Assistance, assign this user right only to the Administrators group or use the restricted groups feature to ensure that no user accounts are part of the Remote Desktop Users group. Restrict this user right to the Administrators group, and possibly the Remote Desktop Users group, to prevent unwanted users from gaining access to computers on your network by means of the Remote Assistance feature. The recommended state for this setting is: `Administrators`.

#### Rationale

Any account with the Allow log on through Terminal Services user right can log on to the remote console of the computer. If you do not restrict this user right to legitimate users who need to log on to the console of the computer, unauthorized users could download and run malicious software to elevate their privileges.

#### Impact

Removal of the Allow log on through Terminal Services user right from other groups or membership changes in these default groups could limit the abilities of users who perform specific administrative roles in your environment. You should confirm that delegated activities will not be adversely affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Allow log on through Remote Desktop Services
```

#### Default Value

Administrators, Remote Desktop Users

#### References

1. CCE-24406-1

<a id="rec-1-1-4-10"></a>

### 1.1.4.10 Set 'Back up files and directories' to 'Administrators' (Scored)

*PDF pages 277-278*

> **Derived for automation** (not CIS text): Back up files and directories = Administrators

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows users to circumvent file and directory permissions to back up the system. This user right is enabled only when an application (such as NTBACKUP) attempts to access a file or directory through the NTFS file system backup application programming interface (API). Otherwise, the assigned file and directory permissions apply. The recommended state for this setting is: `Administrators`.

#### Rationale

Users who are able to back up data from a computer could take the backup media to a nondomain computer on which they have administrative privileges and restore the data. They could take ownership of the files and view any unencrypted data that is contained within the backup set.

#### Impact

Changes in the membership of the groups that have the Back up files and directories user right could limit the abilities of users who are assigned to specific administrative roles in your environment. You should confirm that authorized backup administrators are still able to perform backup operations.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Back up files and directories
```

#### Default Value

Administrators, Backup Operators

#### References

1. CCE-25380-7

<a id="rec-1-1-4-11"></a>

### 1.1.4.11 Configure 'Bypass traverse checking' (Scored)

*PDF pages 278-279*

> **Derived for automation** (not CIS text): Bypass traverse checking = Administrators, Authenticated Users, Local Service, Network Service

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows users who do not have the Traverse Folder access permission to pass through folders when they browse an object path in the NTFS file system or the registry. This user right does not allow users to list the contents of a folder.

- Level - Domain Controller. The recommended state for this setting is: `Administrators, Authenticated Users, Local Service, Network Service`.

- Level - Member Server. The recommended state for this setting is: `Administrators,` `Authenticated Users, Backup Operators, Local Service, Network Service`.

#### Rationale

The default configuration for the Bypass traverse checking setting is to allow all users, including the Everyone group, to bypass traverse checking. Permissions to files and folders are controlled though appropriate configuration of file system access control lists (ACLs), as the ability to traverse the folder does not provide any read or write permissions to the user. The only scenario in which the default configuration could lead to a mishap would be if the administrator who configures permissions does not understand how this policy setting works. For example, the administrator might expect that users who are unable to access a folder will be unable to access the contents of any child folders. Such a situation is unlikely, and therefore this vulnerability presents little risk.

#### Impact

The Windows operating systems, as well as many applications, were designed with the expectation that anyone who can legitimately access the computer will have this user right. Therefore, we recommend that you thoroughly test any changes to assignments of the Bypass traverse checking user right before you make such changes to production systems. In particular, IIS requires this user right to be assigned to the Network Service, Local Service, IIS_WPG, IUSR_<ComputerName>, and IWAM_<ComputerName> accounts. (It must also be assigned to the ASPNET account through its membership in the Users group.) We recommend that you leave this policy setting at its default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Bypass traverse checking
```

#### Default Value

Everyone, Administrators, Users, Backup Operators, Local Service, Network Service

#### References

1. CCE-25271-8

<a id="rec-1-1-4-12"></a>

### 1.1.4.12 Set 'Change the system time' to 'LOCAL SERVICE, Administrators' (Scored)

*PDF pages 279-281*

> **Derived for automation** (not CIS text): Change the system time = LOCAL SERVICE, Administrators

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines which users and groups can change the time and date on the internal clock of the computers in your environment. Users who are assigned this user right can affect the appearance of event logs. When a computer's time setting is changed, logged events reflect the new time, not the actual time that the events occurred. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers. Note: Discrepancies between the time on the local computer and on the domain controllers in your environment may cause problems for the Kerberos authentication protocol, which could make it impossible for users to log on to the domain or obtain authorization to access domain resources after they are logged on. Also, problems will occur when Group Policy is applied to client computers if the system time is not synchronized with the domain controllers. The recommended state for this setting is: `LOCAL SERVICE, Administrators`.

#### Rationale

Users who can change the time on a computer could cause several problems. For example, time stamps on event log entries could be made inaccurate, time stamps on files and folders that are created or modified could be incorrect, and computers that belong to a domain may not be able to authenticate themselves or users who try to log on to the domain from them. Also, because the Kerberos authentication protocol requires that the requestor and authenticator have their clocks synchronized within an administrator-defined skew period, an attacker who changes a computer's time may cause that computer to be unable to obtain or grant Kerberos tickets. The risk from these types of events is mitigated on most domain controllers, member servers, and end-user computers because the Windows Time service automatically synchronizes time with domain controllers in the following ways: a €¢ All client desktop computers and member servers use the authenticating domain controller as their inbound time partner. a €¢ All domain controllers in a domain nominate the primary domain controller (PDC) emulator operations master as their inbound time partner. a €¢ All PDC emulator operations masters follow the hierarchy of domains in the selection of their inbound time partner. a €¢ The PDC emulator operations master at the root of the domain is authoritative for the organization. Therefore it is recommended that you configure this computer to synchronize with a reliable external time server. This vulnerability becomes much more serious if an attacker is able to change the system time and then stop the Windows Time service or reconfigure it to synchronize with a time server that is not accurate.

#### Impact

There should be no impact, because time synchronization for most organizations should be fully automated for all computers that belong to the domain. Computers that do not belong to the domain should be configured to synchronize with an external source.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `LOCAL SERVICE, Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Change the system time
```

#### Default Value

LOCAL SERVICE, Administrators

#### References

1. CCE-24185-1

<a id="rec-1-1-4-13"></a>

### 1.1.4.13 Set 'Change the time zone' to 'LOCAL SERVICE, Administrators' (Scored)

*PDF pages 281-282*

> **Derived for automation** (not CIS text): Change the time zone = LOCAL SERVICE, Administrators

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This setting determines which users can change the time zone of the computer. This ability holds no great danger for the computer and may be useful for mobile workers. The recommended state for this setting is: `LOCAL SERVICE, Administrators`.

#### Rationale

Changing the time zone represents little vulnerability because the system time is not affected. This setting merely enables users to display their preferred time zone while being synchronized with domain controllers in different time zones.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `LOCAL SERVICE, Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Change the time zone
```

#### Default Value

LOCAL SERVICE, Administrators

#### References

1. CCE-24632-2

<a id="rec-1-1-4-14"></a>

### 1.1.4.14 Set 'Create a pagefile' to 'Administrators' (Scored)

*PDF pages 282-282*

> **Derived for automation** (not CIS text): Create a pagefile = Administrators

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows users to change the size of the pagefile. By making the pagefile extremely large or extremely small, an attacker could easily affect the performance of a compromised computer. The recommended state for this setting is: `Administrators`.

#### Rationale

Users who can change the page file size could make it extremely small or move the file to a highly fragmented storage volume, which could cause reduced computer performance.

#### Impact

None. This is the default configuration.

**Default Value:** Administrators

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Create a pagefile
```

#### References

1. CCE-23972-3

<a id="rec-1-1-4-15"></a>

### 1.1.4.15 Set 'Create a token object' to 'No One' (Scored)

*PDF pages 283-284*

> **Derived for automation** (not CIS text): Create a token object = No One

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows a process to create an access token, which may provide elevated rights to access sensitive data. The recommended state for this setting is: `No One`.

#### Rationale

A user account that is given this user right has complete control over the system and can lead to the system being compromised. It is highly recommended that you do not assign any user accounts this right. The operating system examines a user's access token to determine the level of the user's privileges. Access tokens are built when users log on to the local computer or connect to a remote computer over a network. When you revoke a privilege, the change is immediately recorded, but the change is not reflected in the user's access token until the next time the user logs on or connects. Users with the ability to create or modify tokens can change the level of access for any currently logged on account. They could escalate their own privileges or create a DoS condition.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `No One`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Create a token object
```

#### Default Value

No one

#### References

1. CCE-23939-2

<a id="rec-1-1-4-16"></a>

### 1.1.4.16 Set 'Create global objects' to 'Administrators, SERVICE, LOCAL SERVICE, NETWORK SERVICE' (Scored)

*PDF pages 284-285*

> **Derived for automation** (not CIS text): Create global objects = Administrators, SERVICE, LOCAL SERVICE, NETWORK SERVICE

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines whether users can create global objects that are available to all sessions. Users can still create objects that are specific to their own session if they do not have this user right. Users who can create global objects could affect processes that run under other users' sessions. This capability could lead to a variety of problems, such as application failure or data corruption. The recommended state for this setting is: `Administrators, SERVICE, LOCAL SERVICE, NETWORK SERVICE`.

#### Rationale

Users who can create global objects could affect Windows services and processes that run under other user or system accounts. This capability could lead to a variety of problems, such as application failure, data corruption and elevation of privilege.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators, SERVICE, LOCAL SERVICE, NETWORK SERVICE`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Create global objects
```

#### Default Value

Administrators, SERVICE, Local Service, Network Service

#### References

1. CCE-23850-1

<a id="rec-1-1-4-17"></a>

### 1.1.4.17 Set 'Create permanent shared objects' to 'No One' (Scored)

*PDF pages 285-286*

> **Derived for automation** (not CIS text): Create permanent shared objects = No One

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This user right is useful to kernel-mode components that extend the object namespace. However, components that run in kernel mode have this user right inherently. Therefore, it is typically not necessary to specifically assign this user right. The recommended state for this setting is: `No One`.

#### Rationale

Users who have the Create permanent shared objects user right could create new shared objects and expose sensitive data to the network.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `No One`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Create permanent shared objects
```

#### Default Value

No one

#### References

1. CCE-23723-0

<a id="rec-1-1-4-18"></a>

### 1.1.4.18 Set 'Create symbolic links' to 'Administrators' (Scored)

*PDF pages 286-287*

> **Derived for automation** (not CIS text): Create symbolic links = Administrators

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines which users can create symbolic links. In Windows Vista, existing NTFS file system objects, such as files and folders, can be accessed by referring to a new kind of file system object called a symbolic link. A symbolic link is a pointer (much like a shortcut or .lnk file) to another file system object, which can be a file, folder, shortcut or another symbolic link. The difference between a shortcut and a symbolic link is that a shortcut only works from within the Windows shell. To other programs and applications, shortcuts are just another file, whereas with symbolic links, the concept of a shortcut is implemented as a feature of the NTFS file system. Symbolic links can potentially expose security vulnerabilities in applications that are not designed to use them. For this reason, the privilege for creating symbolic links should only be assigned to trusted users. By default, only Administrators can create symbolic links. The recommended state for this setting is: `Administrators`.

#### Rationale

Users who have the Create Symbolic Links user right could inadvertently or maliciously expose your system to symbolic link attacks. Symbolic link attacks can be used to change the permissions on a file, to corrupt data, to destroy data, or as a Denial of Service attack.

#### Impact

In most cases there will be no impact because this is the default configuration, however, on Windows Servers with the Hyper-V server role installed this user right should also be granted to the special group "Virtual Machines" otherwise you will not be able to create new virtual machines.

**Default Value:** Administrators

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Create symbolic links
```

#### References

1. CCE-24549-8

<a id="rec-1-1-4-19"></a>

### 1.1.4.19 Set 'Debug programs' to 'Administrators' (Scored)

*PDF pages 287-288*

> **Derived for automation** (not CIS text): Debug programs = Administrators

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines which user accounts will have the right to attach a debugger to any process or to the kernel, which provides complete access to sensitive and critical operating system components. Developers who are debugging their own applications do not need to be assigned this user right; however, developers who are debugging new system components will need it. Note Microsoft released several security updates in October 2003 that used a version of Update.exe that required the administrator to have the Debug programs user right. Administrators who did not have this user right were unable to install these security updates until they reconfigured their user rights. This is not typical behavior for operating system updates. For more information, see Knowledge Base article 830846: "Windows Product Updates may stop responding or may use most or all the CPU resources." The recommended state for this setting is: `Administrators`.

#### Rationale

The Debug programs user right can be exploited to capture sensitive computer information from system memory, or to access and modify kernel or application structures. Some attack tools exploit this user right to extract hashed passwords and other private security information, or to insert rootkit code. By default, the Debug programs user right is assigned only to administrators, which helps to mitigate the risk from this vulnerability.

#### Impact

If you revoke this user right, no one will be able to debug programs. However, typical circumstances rarely require this capability on production computers. If a problem arises that requires an application to be debugged on a production server, you can move the server to a different OU temporarily and assign the Debug programs user right to a separate Group Policy for that OU. The service account that is used for the cluster service needs the Debug programs privilege; if it does not have it, Windows Clustering will fail. For additional information about how to configure Windows Clustering in conjunction with computer hardening, see article 891597, How to apply more restrictive security settings on a Windows Server 2003based cluster server, in the Microsoft Knowledge Base (http://go.microsoft.com/fwlink/?LinkId=100746). Tools that are used to manage processes will be unable to affect processes that are not owned by the person who runs the tools. For example, the Windows Server 2003 Resource Kit tool Kill.exe requires this user right for administrators to terminate processes that they did not start. Also, some older versions of Update.exe (which is used to install Windows product updates) require the account that applies the update to have this user right. If you install one of the patches that uses this version of Update.exe, the computer could become unresponsive. For more information, see article 830846, Windows Product Updates may stop responding or may use most or all the CPU resources, in the Microsoft Knowledge Base (http://go.microsoft.com/fwlink/?LinkId=100747).

**Default Value:** Administrators

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Debug programs
```

#### References

1. CCE-23648-9

<a id="rec-1-1-4-20"></a>

### 1.1.4.20 Set 'Deny access to this computer from the network' to 'Guests' (Scored)

*PDF pages 288-289*

> **Derived for automation** (not CIS text): Deny access to this computer from the network = Guests

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting prohibits users from connecting to a computer from across the network, which would allow users to access and potentially modify data remotely. In high security environments, there should be no need for remote users to access data on a computer. Instead, file sharing should be accomplished through the use of network servers. The recommended state for this setting is: `Guests`.

#### Rationale

Users who can log on to the computer over the network can enumerate lists of account names, group names, and shared resources. Users with permission to access shared folders and files can connect over the network and possibly view or modify data.

#### Impact

If you configure the Deny access to this computer from the network user right for other groups, you could limit the abilities of users who are assigned to specific administrative roles in your environment. You should verify that delegated tasks will not be negatively affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Guests`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Deny access to this computer from the network
```

#### Default Value

Guests

#### References

1. CCE-24188-5

<a id="rec-1-1-4-21"></a>

### 1.1.4.21 Set 'Deny log on as a batch job' to 'Guests' (Scored)

*PDF pages 289-291*

> **Derived for automation** (not CIS text): Deny log on as a batch job = Guests

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines which accounts will not be able to log on to the computer as a batch job. A batch job is not a batch (.bat) file, but rather a batch-queue facility. Accounts that use the Task Scheduler to schedule jobs need this user right. The Deny log on as a batch job user right overrides the Log on as a batch job user right, which could be used to allow accounts to schedule jobs that consume excessive system resources. Such an occurrence could cause a DoS condition. Failure to assign this user right to the recommended accounts can be a security risk. The recommended state for this setting is: `Guests`.

#### Rationale

Accounts that have the Deny log on as a batch job user right could be used to schedule jobs that could consume excessive computer resources and cause a DoS condition.

#### Impact

If you assign the Deny log on as a batch job user right to other accounts, you could deny users who are assigned to specific administrative roles the ability to perform their required job activities. You should confirm that delegated tasks will not be affected adversely. For example, if you assign this user right to the IWAM_<ComputerName> account, the MSM Management Point will fail. On a newly installed computer that runs Windows Server 2003 this account does not belong to the Guests group, but on a computer that was upgraded from Windows 2000 this account is a member of the Guests group. Therefore, it is important that you understand which accounts belong to any groups that you assign the Deny log on as a batch job user right.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Guests`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Deny log on as a batch job
```

#### Default Value

No one

#### References

1. CCE-25215-5

<a id="rec-1-1-4-22"></a>

### 1.1.4.22 Set 'Deny log on as a service' to 'No One' (Scored)

*PDF pages 291-292*

> **Derived for automation** (not CIS text): Deny log on as a service = No One

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This security setting determines which service accounts are prevented from registering a process as a service. This policy setting supersedes the Log on as a service policy setting if an account is subject to both policies.Note: This security setting does not apply to the System, Local Service, or Network Service accounts. The recommended state for this setting is: `No` `One`.

#### Rationale

Accounts that can log on as a service could be used to configure and start new unauthorized services, such as a keylogger or other malicious software. The benefit of the specified countermeasure is somewhat reduced by the fact that only users with administrative privileges can install and configure services, and an attacker who has already attained that level of access could configure the service to run with the System account.

#### Impact

If you assign the Deny log on as a service user right to specific accounts, services may not be able to start and a DoS condition could result.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `No One`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Deny log on as a service
```

#### Default Value

No one

#### References

1. CCE-23117-5

<a id="rec-1-1-4-23"></a>

### 1.1.4.23 Set 'Deny log on locally' to 'Guests' (Scored)

*PDF pages 292-293*

> **Derived for automation** (not CIS text): Deny log on locally = Guests

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This security setting determines which users are prevented from logging on at the computer. This policy setting supersedes the Allow log on locally policy setting if an account is subject to both policies.Important:If you apply this security policy to the Everyone group, no one will be able to log on locally. The recommended state for this setting is: `Guests`.

#### Rationale

Any account with the ability to log on locally could be used to log on at the console of the computer. If this user right is not restricted to legitimate users who need to log on to the console of the computer, unauthorized users might download and run malicious software that elevates their privileges.

#### Impact

If you assign the Deny log on locally user right to additional accounts, you could limit the abilities of users who are assigned to specific roles in your environment. However, this user right should explicitly be assigned to the ASPNET account on computers that run IIS 6.0. You should confirm that delegated activities will not be adversely affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Guests`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Deny log on locally
```

#### Default Value

Guests

#### References

1. CCE-24460-8

<a id="rec-1-1-4-24"></a>

### 1.1.4.24 Configure 'Enable computer and user accounts to be trusted for delegation' (Scored)

*PDF pages 293-294*

> **Derived for automation** (not CIS text): Enable computer and user accounts to be trusted for delegation = Administrators

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows users to change the Trusted for Delegation setting on a computer object in Active Directory. Abuse of this privilege could allow unauthorized users to impersonate other users on the network.

- Level 1 - Domain Controller. The recommended state for this setting is: `Administrators`.

- Level 1 - Member Server. The recommended state for this setting is: `No One`.

#### Rationale

Misuse of the Enable computer and user accounts to be trusted for delegation user right could allow unauthorized users to impersonate other users on the network. An attacker could exploit this privilege to gain access to network resources and make it difficult to determine what has happened after a security incident.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Enable computer and user accounts to be trusted for delegation
```

#### Default Value

No one

#### References

1. CCE-25270-0

<a id="rec-1-1-4-25"></a>

### 1.1.4.25 Set 'Force shutdown from a remote system' to 'Administrators' (Scored)

*PDF pages 294-295*

> **Derived for automation** (not CIS text): Force shutdown from a remote system = Administrators

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows users to shut down Windows Vistabased computers from remote locations on the network. Anyone who has been assigned this user right can cause a denial of service (DoS) condition, which would make the computer unavailable to service user requests. Therefore, it is recommended that only highly trusted administrators be assigned this user right. The recommended state for this setting is: `Administrators`.

#### Rationale

Any user who can shut down a computer could cause a DoS condition to occur. Therefore, this user right should be tightly restricted.

#### Impact

If you remove the Force shutdown from a remote system user right from the Server Operator group you could limit the abilities of users who are assigned to specific administrative roles in your environment. You should confirm that delegated activities will not be adversely affected.

**Default Value:** Administrators

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Force shutdown from a remote system
```

#### References

1. CCE-24734-6

<a id="rec-1-1-4-26"></a>

### 1.1.4.26 Set 'Generate security audits' to 'Local Service, Network Service' (Scored)

*PDF pages 295-296*

> **Derived for automation** (not CIS text): Generate security audits = Local Service, Network Service

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines which users or processes can generate audit records in the Security log. The recommended state for this setting is: `Local Service, Network Service`.

#### Rationale

An attacker could use this capability to create a large number of audited events, which would make it more difficult for a system administrator to locate any illicit activity. Also, if the event log is configured to overwrite events as needed, any evidence of unauthorized activities could be overwritten by a large number of unrelated events.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Local Service, Network Service`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Generate security audits
```

#### Default Value

Local Service, Network Service

#### References

1. CCE-24048-1

<a id="rec-1-1-4-27"></a>

### 1.1.4.27 Set 'Impersonate a client after authentication' to 'Administrators, SERVICE, Local Service, Network Service' (Scored)

*PDF pages 296-297*

> **Derived for automation** (not CIS text): Impersonate a client after authentication = Administrators, SERVICE, Local Service, Network Service

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

The policy setting allows programs that run on behalf of a user to impersonate that user (or another specified account) so that they can act on behalf of the user. If this user right is required for this kind of impersonation, an unauthorized user will not be able to convince a client to connecta €”for example, by remote procedure call (RPC) or named pipesa €”to a service that they have created to impersonate that client, which could elevate the unauthorized user's permissions to administrative or system levels. Services that are started by the Service Control Manager have the built-in Service group added by default to their access tokens. COM servers that are started by the COM infrastructure and configured to run under a specific account also have the Service group added to their access tokens. As a result, these processes are assigned this user right when they are started. Also, a user can impersonate an access token if any of the following conditions exist: - The access token that is being impersonated is for this user. - The user, in this logon session, logged on to the network with explicit credentials to create the access token. - The requested level is less than Impersonate, such as Anonymous or Identify. An attacker with the Impersonate a client after authentication user right could create a service, trick a client to make them connect to the service, and then impersonate that client to elevate the attacker's level of access to that of the client. The recommended state for this setting is: `Administrators, SERVICE, Local` `Service, Network Service`.

#### Rationale

An attacker with the Impersonate a client after authentication user right could create a service, trick a client to make them connect to the service, and then impersonate that client to elevate the attacker's level of access to that of the client.

#### Impact

In most cases this configuration will have no impact. If you have installed optional components such as ASP.NET or IIS, you may need to assign the Impersonate a client after authentication user right to additional accounts that are required by those components, such as IUSR_<ComputerName>, IIS_WPG, ASP.NET or IWAM_<ComputerName>.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators, SERVICE, Local Service, Network Service`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Impersonate a client after authentication
```

#### Default Value

Administrators, SERVICE, Local Service, Network Service

#### References

1. CCE-24477-2

<a id="rec-1-1-4-28"></a>

### 1.1.4.28 Set 'Increase a process working set' to 'Administrators, Local Service' (Scored)

*PDF pages 297-299*

> **Derived for automation** (not CIS text): Increase a process working set = Administrators, Local Service

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This privilege determines which user accounts can increase or decrease the size of a process's working set. The working set of a process is the set of memory pages currently visible to the process in physical RAM memory. These pages are resident and available for an application to use without triggering a page fault. The minimum and maximum working set sizes affect the virtual memory paging behavior of a process. The recommended state for this setting is: `Administrators, Local Service`.

#### Rationale

This right is granted to all users by default. However, increasing the working set size for a process decreases the amount of physical memory available to the rest of the system. It would be possible for malicious code to increase the process working set to a level that could severely degrade system performance and potentially cause a denial of service.

#### Impact

Users will be unable to increase the working set for their processes, which could degrade performance.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators, Local Service`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Increase a process working set
```

#### Default Value

Users

#### References

1. CCE-24162-0

<a id="rec-1-1-4-29"></a>

### 1.1.4.29 Set 'Increase scheduling priority' to 'Administrators' (Scored)

*PDF pages 299-300*

> **Derived for automation** (not CIS text): Increase scheduling priority = Administrators

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines whether users can increase the base priority class of a process. (It is not a privileged operation to increase relative priority within a priority class.) This user right is not required by administrative tools that are supplied with the operating system but might be required by software development tools. The recommended state for this setting is: `Administrators`.

#### Rationale



#### Impact

None. This is the default configuration.

**Default Value:** Administrators

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting A user who is assigned this user right could increase the scheduling priority of a process to Real-Time, which would leave little processing time for all other processes and could lead to a DoS condition.

to `Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Increase scheduling priority
```

#### References

1. CCE-24911-0

<a id="rec-1-1-4-30"></a>

### 1.1.4.30 Set 'Load and unload device drivers' to 'Administrators' (Scored)

*PDF pages 300-301*

> **Derived for automation** (not CIS text): Load and unload device drivers = Administrators

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows users to dynamically load a new device driver on a system. An attacker could potentially use this capability to install malicious code that appears to be a device driver. This user right is required for users to add local printers or printer drivers in Windows Vista. The recommended state for this setting is: `Administrators`.

#### Rationale

Device drivers run as highly privileged code. A user who has the Load and unload device drivers user right could unintentionally install malicious code that masquerades as a device

#### Impact

If you remove the Load and unload device drivers user right from the Print Operators group or other accounts you could limit the abilities of users who are assigned to specific administrative roles in your environment. You should ensure that delegated tasks will not be negatively affected.

**Default Value:** Administrators

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting driver. Administrators should exercise greater care and install only drivers with verified digital signatures.

to `Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Load and unload device drivers
```

#### References

1. CCE-24779-1

<a id="rec-1-1-4-31"></a>

### 1.1.4.31 Set 'Lock pages in memory' to 'No One' (Scored)

*PDF pages 301-302*

> **Derived for automation** (not CIS text): Lock pages in memory = No One

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows a process to keep data in physical memory, which prevents the system from paging the data to virtual memory on disk. If this user right is assigned, significant degradation of system performance can occur. The recommended state for this setting is: `No One`.

#### Rationale

Users with the Lock pages in memory user right could assign physical memory to several processes, which could leave little or no RAM for other processes and result in a DoS condition.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `No One`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Lock pages in memory
```

#### Default Value

No one

#### References

1. CCE-23829-5

<a id="rec-1-1-4-32"></a>

### 1.1.4.32 Set 'Log on as a batch job' to 'Administrators' (Scored)

*PDF pages 302-303*

> **Derived for automation** (not CIS text): Log on as a batch job = Administrators

#### Profile Applicability

Level 1 - Domain Controller

#### Description

This policy setting allows accounts to log on using the task scheduler service. Because the task scheduler is often used for administrative purposes, it may be needed in enterprise environments. However, its use should be restricted in high security environments to prevent misuse of system resources or to prevent attackers from using the right to launch malicious code after gaining user level access to a computer.

The recommended state for this setting is: `Administrators`.

#### Rationale

The Log on as a batch job user right presents a low-risk vulnerability. For most organizations, the default settings are sufficient.

#### Impact

If you configure the Log on as a batch job setting through domainbased Group Policies, the computer will not be able to assign the user right to accounts that are used for scheduled jobs in the Task Scheduler. If you install optional components such as ASP.NET or IIS, you might need to assign this user right to additional accounts that are required by those components. For example, IIS requires assignment of this user right to the IIS_WPG group and the IUSR_<ComputerName>, ASPNET, and IWAM_<ComputerName> accounts. If this user right is not assigned o this group and these accounts, IIS will be unable to run some COM objects that are necessary for proper functionality.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Log on as a batch job
```

#### Default Value

Administrators, Backup Operators, Performance Log Users

#### References

1. CCE-23386-6

<a id="rec-1-1-4-33"></a>

### 1.1.4.33 Set 'Manage auditing and security log' to 'Administrators' (Scored)

*PDF pages 303-304*

> **Derived for automation** (not CIS text): Manage auditing and security log = Administrators

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines which users can change the auditing options for files and directories and clear the Security log. The recommended state for this setting is: `Administrators`.

#### Rationale

The ability to manage the Security event log is a powerful user right and it should be closely guarded. Anyone with this user right can clear the Security log to erase important evidence of unauthorized activity.

#### Impact

None. This is the default configuration.

**Default Value:** Administrators

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Manage auditing and security log
```

#### References

1. CCE-23456-7

<a id="rec-1-1-4-34"></a>

### 1.1.4.34 Set 'Modify an object label' to 'No One' (Scored)

*PDF pages 304-305*

> **Derived for automation** (not CIS text): Modify an object label = No One

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This privilege determines which user accounts can modify the integrity label of objects, such as files, registry keys, or processes owned by other users. Processes running under a user account can modify the label of an object owned by that user to a lower level without this privilege. The recommended state for this setting is: `No One`.

#### Rationale

By modifying the integrity label of an object owned by an other user a malicious user may cause them to execute code at a higher level of privilege than intended.

#### Impact

None, by default the Administrators group has this user right.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `No One`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Modify an object label
```

#### Default Value

None

#### References

1. CCE-24682-7

<a id="rec-1-1-4-35"></a>

### 1.1.4.35 Set 'Modify firmware environment values' to 'Administrators' (Scored)

*PDF pages 305-306*

> **Derived for automation** (not CIS text): Modify firmware environment values = Administrators

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows users to configure the system-wide environment variables that affect hardware configuration. This information is typically stored in the Last Known Good Configuration. Modification of these values and could lead to a hardware failure that would result in a denial of service condition. The recommended state for this setting is: `Administrators`.

#### Rationale

Anyone who is assigned the Modify firmware environment values user right could configure the settings of a hardware component to cause it to fail, which could lead to data corruption or a DoS condition.

#### Impact

None. This is the default configuration.

**Default Value:** Administrators

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Modify firmware environment values
```

#### References

1. CCE-25533-1

<a id="rec-1-1-4-36"></a>

### 1.1.4.36 Set 'Perform volume maintenance tasks' to 'Administrators' (Scored)

*PDF pages 306-307*

> **Derived for automation** (not CIS text): Perform volume maintenance tasks = Administrators

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows users to manage the system's volume or disk configuration, which could allow a user to delete a volume and cause data loss as well as a denial-ofservice condition. The recommended state for this setting is: `Administrators`.

#### Rationale

A user who is assigned the Perform volume maintenance tasks user right could delete a volume, which could result in the loss of data or a DoS condition.

#### Impact

None. This is the default configuration.

**Default Value:** Administrators

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Perform volume maintenance tasks
```

#### References

1. CCE-25070-4

<a id="rec-1-1-4-37"></a>

### 1.1.4.37 Set 'Profile single process' to 'Administrators' (Scored)

*PDF pages 307-308*

> **Derived for automation** (not CIS text): Profile single process = Administrators

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines which users can use tools to monitor the performance of non-system processes. Typically, you do not need to configure this user right to use the Microsoft Management Console (MMC) Performance snap-in. However, you do need this user right if System Monitor is configured to collect data using Windows Management Instrumentation (WMI). Restricting the Profile single process user right prevents intruders from gaining additional information that could be used to mount an attack on the system. The recommended state for this setting is: `Administrators`.

#### Rationale

The Profile single process user right presents a moderate vulnerability. An attacker with this user right could monitor a computer's performance to help identify critical processes that they might wish to attack directly. The attacker may also be able to determine what processes run on the computer so that they could identify countermeasures that they may need to avoid, such as antivirus software, an intrusion-detection system, or which other users are logged on to a computer.

#### Impact

If you remove the Profile single process user right from the Power Users group or other accounts, you could limit the abilities of users who are assigned to specific administrative roles in your environment. You should ensure that delegated tasks will not be negatively affected.

**Default Value:** Administrators

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Profile single process
```

#### References

1. CCE-23844-4

<a id="rec-1-1-4-38"></a>

### 1.1.4.38 Set 'Profile system performance' to 'Administrators,NT SERVICE\WdiServiceHost' (Scored)

*PDF pages 308-309*

> **Derived for automation** (not CIS text): Profile system performance = Administrators,NT SERVICE\WdiServiceHost

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows users to use tools to view the performance of different system processes, which could be abused to allow attackers to determine a system's active processes and provide insight into the potential attack surface of the computer. The recommended state for this setting is: `Administrators,NT SERVICE\WdiServiceHost`.

#### Rationale

The Profile system performance user right poses a moderate vulnerability. Attackers with this user right could monitor a computer's performance to help identify critical processes that they might wish to attack directly. Attackers may also be able to determine what processes are active on the computer so that they could identify countermeasures that they may need to avoid, such as antivirus software or an intrusion detection system.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators,NT SERVICE\WdiServiceHost`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Profile system performance
```

#### Default Value

Administrators,NT SERVICE\WdiServiceHost

#### References

1. CCE-23802-2

<a id="rec-1-1-4-39"></a>

### 1.1.4.39 Set 'Remove computer from docking station' to 'Administrators' (Scored)

*PDF pages 310-311*

> **Derived for automation** (not CIS text): Remove computer from docking station = Administrators

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows the user of a portable computer to click Eject PC on the Start

menu to undock the computer. The recommended state for this setting is: `Administrators`.

#### Rationale

Anyone who has the Remove computer from docking station user right can log on and then remove a portable computer from its docking station. If this setting is not defined, it has the same effect as if everyone was granted this right. However, the value of implementing this countermeasure is reduced by the following factors: a €¢ If attackers can restart the computer, they could remove it from the docking station after the BIOS starts but before the operating system starts. a €¢ This setting does not affect servers, because they typically are not installed in docking stations. a €¢ An attacker could steal the computer and the docking station together.

#### Impact

By default, only members of the local Administrator group are granted this right. Other user accounts must be explicitly granted the right as necessary. If your organization's users are not members of the local Administrators groups on their portable computers, they will be unable to remove their own portable computers from their docking stations without shutting them down first. Therefore, you may want to assign the Remove computer from docking station privilege to the local Users group for portable computers.

**Default Value:** Administrators

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Remove computer from docking station
```

#### References

1. CCE-24550-6

<a id="rec-1-1-4-40"></a>

### 1.1.4.40 Set 'Replace a process level token' to 'Local Service, Network Service' (Scored)

*PDF pages 311-312*

> **Derived for automation** (not CIS text): Replace a process level token = Local Service, Network Service

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows one process or service to start another service or process with a different security access token, which can be used to modify the security access token of that sub-process and result in the escalation of privileges. The recommended state for this setting is: `Local Service, Network Service`.

#### Rationale

User with the Replace a process level token privilege are able to start processes as other users whose credentials they know. They could use this method to hide their unauthorized actions on the computer. (On Windows 2000-based computers, use of the Replace a process level token user right also requires the user to have the Adjust memory quotas for a process user right that is discussed earlier in this section.)

#### Impact

On most computers, this is the default configuration and there will be no negative impact. However, if you have installed optional components such as ASP.NET or IIS, you may need to assign the Replace a process level token privilege to additional accounts. For example, IIS requires that the Service, Network Service, and IWAM_<ComputerName> accounts be explicitly granted this user right.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Local Service, Network Service`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Replace a process level token
```

#### Default Value

LOCAL SERVICE, NETWORK SERVICE

#### References

1. CCE-24555-5

<a id="rec-1-1-4-41"></a>

### 1.1.4.41 Set 'Restore files and directories' to 'Administrators' (Scored)

*PDF pages 312-313*

> **Derived for automation** (not CIS text): Restore files and directories = Administrators

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines which users can bypass file, directory, registry, and other persistent object permissions when restoring backed up files and directories on computers that run Windows Vista in your environment. This user right also determines which users can set valid security principals as object owners; it is similar to the Back up files and directories user right. The recommended state for this setting is: `Administrators`.

#### Rationale

An attacker with the Restore files and directories user right could restore sensitive data to a computer and overwrite data that is more recent, which could lead to loss of important data, data corruption, or a denial of service. Attackers could overwrite executable files that are used by legitimate administrators or system services with versions that include malicious software to grant themselves elevated privileges, compromise data, or install backdoors for continued access to the computer. Note Even if the following countermeasure is configured, an attacker could still restore data to a computer in a domain that is controlled by the attacker. Therefore, it is critical that organizations carefully protect the media that are used to back up data.

#### Impact

If you remove the Restore files and directories user right from the Backup Operators group and other accounts you could make it impossible for users who have been delegated specific tasks to perform those tasks. You should verify that this change won't negatively affect the ability of your organization's personnel to do their jobs.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Restore files and directories
```

#### Default Value

Administrators, Backup Operators

#### References

1. CCE-25518-2

<a id="rec-1-1-4-42"></a>

### 1.1.4.42 Set 'Shut down the system' to 'Administrators' (Scored)

*PDF pages 313-314*

> **Derived for automation** (not CIS text): Shut down the system = Administrators

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines which users who are logged on locally to the computers in your environment can shut down the operating system with the Shut Down command. Misuse of this user right can result in a denial of service condition. The recommended state for this setting is: `Administrators`.

#### Rationale

The ability to shut down domain controllers should be limited to a very small number of trusted administrators. Although the Shut down the system user right requires the ability to log on to the server, you should be very careful about which accounts and groups you allow to shut down a domain controller. When a domain controller is shut down, it is no longer available to process logons, serve Group Policy, and answer Lightweight Directory Access Protocol (LDAP) queries. If you shut down domain controllers that possess Flexible SingleMaster Operations (FSMO) roles, you can disable key domain functionality, such as processing logons for new passwordsa €”the Primary Domain Controller (PDC) Emulator role.

#### Impact

The impact of removing these default groups from the Shut down the system user right could limit the delegated abilities of assigned roles in your environment. You should confirm that delegated activities will not be adversely affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Shut down the system
```

#### Default Value

Administrators, Backup Operators

#### References

1. CCE-23500-2

<a id="rec-1-1-4-43"></a>

### 1.1.4.43 Set 'Synchronize directory service data' to 'No One' (Scored)

*PDF pages 314-315*

> **Derived for automation** (not CIS text): Synchronize directory service data = No One

#### Profile Applicability

Level 1 - Domain Controller

#### Description

This security setting determines which users and groups have the authority to synchronize all directory service data. The recommended state for this setting is: `No One`.

#### Rationale

The Synchronize directory service data user right affects domain controllers; only domain controllers should be able to synchronize directory service data. Domain controllers have this user right inherently, because the synchronization process runs in the context of the System account on domain controllers. Attackers who have this user right can view all information stored within the directory. They could then use some of that information to facilitate additional attacks or expose sensitive data, such as direct telephone numbers or physical addresses.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `No One`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Synchronize directory service data
```

#### Default Value

Not defined

#### References

1. CCE-25408-6

<a id="rec-1-1-4-44"></a>

### 1.1.4.44 Set 'Take ownership of files or other objects' to 'Administrators' (Scored)

*PDF pages 315-316*

> **Derived for automation** (not CIS text): Take ownership of files or other objects = Administrators

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows users to take ownership of files, folders, registry keys, processes, or threads. This user right bypasses any permissions that are in place to protect objects to give ownership to the specified user. The recommended state for this setting is: `Administrators`.

#### Rationale

Any users with the Take ownership of files or other objects user right can take control of any object, regardless of the permissions on that object, and then make any changes they wish to that object. Such changes could result in exposure of data, corruption of data, or a DoS condition.

#### Impact

None. This is the default configuration.

**Default Value:** Administrators

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Take ownership of files or other objects
```

#### References

1. CCE-25585-1

## 1.1.5 Windows Firewall With Advanced Security

## 1.1.5.1 Public Profile

<a id="rec-1-1-5-1-1"></a>

### 1.1.5.1.1 Set 'Inbound connections' to 'Enabled:Block (default)' (Scored)

*PDF pages 316-317*

> **Derived for automation** (not CIS text): Inbound connections = Enabled:Block (default); HKLM\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\DefaultIn boundAction

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This setting determines the behavior for inbound connections that do not match an inbound firewall rule. The default behavior is to block connections unless there are firewall rules to allow the connection. The recommended state for this setting is: `Enabled:Block` `(default)`.

#### Rationale

If the firewall allows all traffic to access the system then an attacker may be more easily able to remotely exploit a weakness in a network service.

#### Impact

None, this is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\DefaultIn boundAction
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Enabled`.

```
Computer Configuration\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Public Profile\Windows Firewall: Public: Inbound connections\Windows Firewall: Public: Inbound connections
```

Then set the `Inbound connections` option to `Block (default)`.

#### Default Value

Block

#### References

1. CCE-24839-3

<a id="rec-1-1-5-1-2"></a>

### 1.1.5.1.2 Set 'Windows Firewall: Public: Allow unicast response' to 'No' (Scored)

*PDF pages 317-318*

> **Derived for automation** (not CIS text): Windows Firewall: Public: Allow unicast response = No; HKLM\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\DisableUn icastResponsesToMulticastBroadcast

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This option is useful if you need to control whether this computer receives unicast responses to its outgoing multicast or broadcast messages. The recommended state for this setting is: `No`.

#### Rationale

An attacker could respond to broadcast or multicast message with malicious payloads.

#### Impact

If you enable this setting and this computer sends multicast or broadcast messages to other computers, Windows Firewall with Advanced Security waits as long as three seconds for unicast responses from the other computers and then blocks all later responses. If you disable this setting and this computer sends a multicast or broadcast message to other computers, Windows Firewall with Advanced Security blocks the unicast responses sent by those other computers.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\DisableUn icastResponsesToMulticastBroadcast
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `No`.

```
Computer Configuration\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Public Profile\Windows Firewall: Public: Allow unicast response
```

#### Default Value

Yes

#### References

1. CCE-25111-6

<a id="rec-1-1-5-1-3"></a>

### 1.1.5.1.3 Set 'Windows Firewall: Public: Apply local connection security rules' to 'Yes' (Scored)

*PDF pages 319-320*

> **Derived for automation** (not CIS text): Windows Firewall: Public: Apply local connection security rules = Yes; HKLM\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\AllowLoca lIPsecPolicyMerge

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This setting controls whether local administrators are allowed to create connection security rules that apply together with connection security rules configured by Group Policy. The recommended state for this setting is: `Yes`.

#### Rationale

Users with administrative privileges might create firewall rules that expose the system to remote attack.

#### Impact

If you configure this setting to No, administrators can still create firewall rules, but the rules will not be applied. This setting is available only when configuring the policy through Group Policy.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\AllowLoca lIPsecPolicyMerge
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Yes`.

```
Computer Configuration\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Public Profile\Windows Firewall: Public: Apply local connection security rules
```

#### Default Value

Yes

#### References

1. CCE-22773-6

<a id="rec-1-1-5-1-4"></a>

### 1.1.5.1.4 Set 'Windows Firewall: Public: Apply local firewall rules' to 'Yes (default)' (Scored)

*PDF pages 320-321*

> **Derived for automation** (not CIS text): Windows Firewall: Public: Apply local firewall rules = Yes (default); HKLM\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\AllowLoca lPolicyMerge

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This setting controls whether local administrators are allowed to create local firewall rules that apply together with firewall rules configured by Group Policy. The recommended state for this setting is: `Yes (default)`.

#### Rationale

Users with administrative privileges might create firewall rules that expose the system to remote attack.

#### Impact

If you configure this setting to No, administrators can still create firewall rules, but the rules will not be applied. This setting is available only when configuring the policy through Group Policy.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\AllowLoca lPolicyMerge
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Yes (default)`.

```
Computer Configuration\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Public Profile\Windows Firewall: Public: Apply local firewall rules
```

#### Default Value

Yes

#### References

1. CCE-24810-4

<a id="rec-1-1-5-1-5"></a>

### 1.1.5.1.5 Set 'Windows Firewall: Public: Display a notification' to 'Yes' (Scored)

*PDF pages 321-322*

> **Derived for automation** (not CIS text): Windows Firewall: Public: Display a notification = Yes; HKLM\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\DisableNo tifications

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

Select this option to have Windows Firewall with Advanced Security display notifications to the user when a program is blocked from receiving inbound connections. Note When the Apply local firewall rules setting is configured to No. It is recommended to also configuring the Display a notification setting to No. Otherwise, users will continue to receive messages that ask if they want to unblock a restricted inbound connection, but the user's response will be ignored. The recommended state for this setting is: `Yes`.

#### Rationale

Some organizations may prefer to avoid alarming users when firewall rules block certain types of network activity. However, notifications can be helpful when troubleshooting network issues involving the firewall.

#### Impact

If you configure this policy setting to Yes, Windows Firewall will display these notifications.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\DisableNo tifications
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Yes`.

```
Computer Configuration\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Public Profile\Windows Firewall: Public: Display a notification
```

#### Default Value

Yes

#### References

1. CCE-23900-4

<a id="rec-1-1-5-1-6"></a>

### 1.1.5.1.6 Set 'Windows Firewall: Public: Firewall state' to 'On (recommended)' (Scored)

*PDF pages 322-323*

> **Derived for automation** (not CIS text): Windows Firewall: Public: Firewall state = On (recommended); HKLM\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\EnableFir ewall

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

Select On (recommended) to have Windows Firewall with Advanced Security use the settings for this profile to filter network traffic. If you select Off, Windows Firewall with Advanced Security will not use any of the firewall rules or connection security rules for this profile. The recommended state for this setting is: `On (recommended)`.

#### Rationale

If the firewall is turned off all traffic will be able to access the system and an attacker may be more easily able to remotely exploit a weakness in a network service.

#### Impact

None, this is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\EnableFir ewall
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `On (recommended)`.

```
Computer Configuration\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Public Profile\Windows Firewall: Public: Firewall state
```

#### Default Value

On

#### References

1. CCE-23894-9

<a id="rec-1-1-5-1-7"></a>

### 1.1.5.1.7 Set 'Windows Firewall: Public: Outbound connections' to 'Allow (default)' (Scored)

*PDF pages 323-324*

> **Derived for automation** (not CIS text): Windows Firewall: Public: Outbound connections = Allow (default); HKLM\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\DefaultOu tboundAction

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This setting determines the behavior for outbound connections that do not match an outbound firewall rule. The default behavior is to allow connections unless there are firewall rules that block the connection. Important If you set Outbound connections to Block and then deploy the firewall policy by using a GPO, computers that receive the GPO settings cannot receive subsequent Group Policy updates unless you create and deploy an outbound rule that enables Group Policy to work. Predefined rules for Core Networking include outbound rules that enable Group Policy to work. Ensure that these outbound rules are active, and thoroughly test firewall profiles before deploying. The recommended state for this setting is: `Allow (default)`.

#### Rationale

Some people believe that it is prudent to block all outbound connections except those specifically approved by the user or administrator. Microsoft disagrees with this opinion, blocking outbound connections by default will force users to deal with a large number of dialog boxes prompting them to authorize or block applications such as their web browser or instant messaging software. Additionally, blocking outbound traffic has little value because if an attacker has compromised the system they can reconfigure the firewall anyway.

#### Impact

None, this is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PublicProfile\DefaultOu tboundAction
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Allow (default)`.

```
Computer Configuration\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Public Profile\Windows Firewall: Public: Outbound connections
```

#### Default Value

Allow

#### References

1. CCE-23892-3

## 1.1.5.2 Private Profile

<a id="rec-1-1-5-2-1"></a>

### 1.1.5.2.1 Set 'Inbound connections' to 'Enabled:Block (default)' (Scored)

*PDF pages 324-325*

> **Derived for automation** (not CIS text): Inbound connections = Enabled:Block (default)

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This setting determines the behavior for inbound connections that do not match an inbound firewall rule. The default behavior is to block connections unless there are firewall rules to allow the connection. The recommended state for this setting is: `Enabled:Block` `(default)`.

#### Rationale

If the firewall allows all traffic to access the system then an attacker may be more easily able to remotely exploit a weakness in a network service.

#### Impact

None, this is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Enabled`.

```
Computer Configuration\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Private Profile\Windows Firewall: Private: Inbound connections\Windows Firewall: Private: Inbound connections
```

Then set the `Inbound connections` option to `Block (default)`.

#### Default Value

Block

#### References

1. CCE-23486-4

<a id="rec-1-1-5-2-2"></a>

### 1.1.5.2.2 Set 'Windows Firewall: Private: Allow unicast response' to 'No' (Scored)

*PDF pages 325-326*

> **Derived for automation** (not CIS text): Windows Firewall: Private: Allow unicast response = No; HKLM\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\DisableU nicastResponsesToMulticastBroadcast

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This option is useful if you need to control whether this computer receives unicast responses to its outgoing multicast or broadcast messages. The recommended state for this setting is: `No`.

#### Rationale

An attacker could respond to broadcast or multicast message with malicious payloads.

#### Impact

If you enable this setting and this computer sends multicast or broadcast messages to other computers, Windows Firewall with Advanced Security waits as long as three seconds for unicast responses from the other computers and then blocks all later responses. If you disable this setting and this computer sends a multicast or broadcast message to other computers, Windows Firewall with Advanced Security blocks the unicast responses sent by those other computers.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\DisableU nicastResponsesToMulticastBroadcast
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `No`.

```
Computer Configuration\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Private Profile\Windows Firewall: Private: Allow unicast response
```

#### Default Value

Yes

#### References

1. CCE-24624-9

<a id="rec-1-1-5-2-3"></a>

### 1.1.5.2.3 Set 'Windows Firewall: Private: Apply local connection security rules' to 'Yes (default)' (Scored)

*PDF pages 326-327*

> **Derived for automation** (not CIS text): Windows Firewall: Private: Apply local connection security rules = Yes (default); HKLM\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\AllowLoc alIPsecPolicyMerge

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This setting controls whether local administrators are allowed to create connection security rules that apply together with connection security rules configured by Group Policy. The recommended state for this setting is: `Yes (default)`.

#### Rationale

Users with administrative privileges might create firewall rules that expose the system to remote attack.

#### Impact

If you configure this setting to No, administrators can still create firewall rules, but the rules will not be applied. This setting is available only when configuring the policy through Group Policy.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\AllowLoc alIPsecPolicyMerge
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Yes (default)`.

```
Computer Configuration\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Private Profile\Windows Firewall: Private: Apply local connection security rules
```

#### Default Value

Yes

#### References

1. CCE-24738-7

<a id="rec-1-1-5-2-4"></a>

### 1.1.5.2.4 Set 'Windows Firewall: Private: Apply local firewall rules' to 'Yes (default)' (Scored)

*PDF pages 328-329*

> **Derived for automation** (not CIS text): Windows Firewall: Private: Apply local firewall rules = Yes (default); HKLM\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\AllowLoc alPolicyMerge

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This setting controls whether local administrators are allowed to create local firewall rules that apply together with firewall rules configured by Group Policy. The recommended state for this setting is: `Yes (default)`.

#### Rationale

Users with administrative privileges might create firewall rules that expose the system to remote attack.

#### Impact

If you configure this setting to No, administrators can still create firewall rules, but the rules will not be applied. This setting is available only when configuring the policy through Group Policy.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\AllowLoc alPolicyMerge
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Yes (default)`.

```
Computer Configuration\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Private Profile\Windows Firewall: Private: Apply local firewall rules
```

#### Default Value

Yes

#### References

1. CCE-24663-7

<a id="rec-1-1-5-2-5"></a>

### 1.1.5.2.5 Set 'Windows Firewall: Private: Display a notification' to 'Yes (default)' (Scored)

*PDF pages 329-330*

> **Derived for automation** (not CIS text): Windows Firewall: Private: Display a notification = Yes (default); HKLM\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\DisableN otifications

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

Select this option to have Windows Firewall with Advanced Security display notifications to the user when a program is blocked from receiving inbound connections. Note When the Apply local firewall rules setting is configured to No. It is recommended to also configuring the Display a notification setting to No. Otherwise, users will continue to receive messages that ask if they want to unblock a restricted inbound connection, but the user's response will be ignored. The recommended state for this setting is: `Yes (default)`.

#### Rationale

Some organizations may prefer to avoid alarming users when firewall rules block certain types of network activity. However, notifications can be helpful when troubleshooting network issues involving the firewall.

#### Impact

If you configure this policy setting to Yes, Windows Firewall will display these notifications.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\DisableN otifications
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Yes (default)`.

```
Computer Configuration\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Private Profile\Windows Firewall: Private: Display a notification
```

#### Default Value

Yes

#### References

1. CCE-24907-8

<a id="rec-1-1-5-2-6"></a>

### 1.1.5.2.6 Set 'Windows Firewall: Private: Firewall state' to 'On (recommended)' (Scored)

*PDF pages 330-331*

> **Derived for automation** (not CIS text): Windows Firewall: Private: Firewall state = On (recommended); HKLM\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\EnableFi rewall

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

Select On (recommended) to have Windows Firewall with Advanced Security use the settings for this profile to filter network traffic. If you select Off, Windows Firewall with Advanced Security will not use any of the firewall rules or connection security rules for this profile. The recommended state for this setting is: `On (recommended)`.

#### Rationale

If the firewall is turned off all traffic will be able to access the system and an attacker may be more easily able to remotely exploit a weakness in a network service.

#### Impact

None, this is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\EnableFi rewall
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `On (recommended)`.

```
Computer Configuration\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Private Profile\Windows Firewall: Private: Firewall state
```

#### Default Value

On

#### References

1. CCE-23615-8

<a id="rec-1-1-5-2-7"></a>

### 1.1.5.2.7 Set 'Windows Firewall: Private: Outbound connections' to 'Allow (default)' (Scored)

*PDF pages 331-332*

> **Derived for automation** (not CIS text): Windows Firewall: Private: Outbound connections = Allow (default); HKLM\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\DefaultO utboundAction

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This setting determines the behavior for outbound connections that do not match an outbound firewall rule. The default behavior is to allow connections unless there are firewall rules that block the connection. Important If you set Outbound connections to Block and then deploy the firewall policy by using a GPO, computers that receive the GPO settings cannot receive subsequent Group Policy updates unless you create and deploy an outbound rule that enables Group Policy to work. Predefined rules for Core Networking include outbound rules that enable Group Policy to work. Ensure that these outbound rules are active, and thoroughly test firewall profiles before deploying. The recommended state for this setting is: `Allow (default)`.

#### Rationale

Some people believe that it is prudent to block all outbound connections except those specifically approved by the user or administrator. Microsoft disagrees with this opinion, blocking outbound connections by default will force users to deal with a large number of dialog boxes prompting them to authorize or block applications such as their web browser or instant messaging software. Additionally, blocking outbound traffic has little value because if an attacker has compromised the system they can reconfigure the firewall anyway.

#### Impact

None, this is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\PrivateProfile\DefaultO utboundAction
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Allow (default)`.

```
Computer Configuration\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Private Profile\Windows Firewall: Private: Outbound connections
```

#### Default Value

Allow

#### References

1. CCE-25607-3

## 1.1.5.3 Domain Profile

<a id="rec-1-1-5-3-1"></a>

### 1.1.5.3.1 Set 'Inbound connections' to 'Enabled:Block (default)' (Scored)

*PDF pages 332-333*

> **Derived for automation** (not CIS text): Inbound connections = Enabled:Block (default)

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This setting determines the behavior for inbound connections that do not match an inbound firewall rule. The default behavior is to block connections unless there are firewall rules to allow the connection. The recommended state for this setting is: `Enabled:Block` `(default)`.

#### Rationale

If the firewall allows all traffic to access the system then an attacker may be more easily able to remotely exploit a weakness in a network service.

#### Impact

None, this is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Enabled`.

```
Computer Configuration\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Domain Profile\Windows Firewall: Domain: Inbound connections\Windows Firewall: Domain: Inbound connections
```

Then set the `Inbound connections` option to `Block (default)`.

#### Default Value

Block

#### References

1. CCE-24808-8

<a id="rec-1-1-5-3-2"></a>

### 1.1.5.3.2 Set 'Windows Firewall: Domain: Allow unicast response' to 'No' (Scored)

*PDF pages 333-334*

> **Derived for automation** (not CIS text): Windows Firewall: Domain: Allow unicast response = No; HKLM\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\DisableUn icastResponsesToMulticastBroadcast

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This option is useful if you need to control whether this computer receives unicast responses to its outgoing multicast or broadcast messages. The recommended state for this setting is: `No`.

#### Rationale

An attacker could respond to broadcast or multicast message with malicious payloads.

#### Impact

If you enable this setting and this computer sends multicast or broadcast messages to other computers, Windows Firewall with Advanced Security waits as long as three seconds for unicast responses from the other computers and then blocks all later responses. If you disable this setting and this computer sends a multicast or broadcast message to other computers, Windows Firewall with Advanced Security blocks the unicast responses sent by those other computers.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\DisableUn icastResponsesToMulticastBroadcast
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `No`.

```
Computer Configuration\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Domain Profile\Windows Firewall: Domain: Allow unicast response
```

#### Default Value

Yes

#### References

1. CCE-25359-1

<a id="rec-1-1-5-3-3"></a>

### 1.1.5.3.3 Set 'Windows Firewall: Domain: Apply local connection security rules' to 'Yes (default)' (Scored)

*PDF pages 334-335*

> **Derived for automation** (not CIS text): Windows Firewall: Domain: Apply local connection security rules = Yes (default); HKLM\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\AllowLoca lIPsecPolicyMerge

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This setting controls whether local administrators are allowed to create connection security rules that apply together with connection security rules configured by Group Policy. The recommended state for this setting is: `Yes (default)`.

#### Rationale

Users with administrative privileges might create firewall rules that expose the system to remote attack.

#### Impact

If you configure this setting to No, administrators can still create firewall rules, but the rules will not be applied. This setting is available only when configuring the policy through Group Policy.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\AllowLoca lIPsecPolicyMerge
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Yes (default)`.

```
Computer Configuration\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Domain Profile\Windows Firewall: Domain: Apply local connection security rules
```

#### Default Value

Yes

#### References

1. CCE-25534-9

<a id="rec-1-1-5-3-4"></a>

### 1.1.5.3.4 Set 'Windows Firewall: Domain: Apply local firewall rules' to 'Yes (default)' (Scored)

*PDF pages 335-336*

> **Derived for automation** (not CIS text): Windows Firewall: Domain: Apply local firewall rules = Yes (default); HKLM\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\AllowLoca lPolicyMerge

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This setting controls whether local administrators are allowed to create local firewall rules that apply together with firewall rules configured by Group Policy. The recommended state for this setting is: `Yes (default)`.

#### Rationale

Users with administrative privileges might create firewall rules that expose the system to remote attack.

#### Impact

If you configure this setting to No, administrators can still create firewall rules, but the rules will not be applied. This setting is available only when configuring the policy through Group Policy.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\AllowLoca lPolicyMerge
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Yes (default)`.

```
Computer Configuration\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Domain Profile\Windows Firewall: Domain: Apply local firewall rules
```

#### Default Value

Yes

#### References

1. CCE-24639-7

<a id="rec-1-1-5-3-5"></a>

### 1.1.5.3.5 Set 'Windows Firewall: Domain: Display a notification' to 'Yes (default)' (Scored)

*PDF pages 336-338*

> **Derived for automation** (not CIS text): Windows Firewall: Domain: Display a notification = Yes (default); HKLM\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\DisableNo tifications

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

Select this option to have Windows Firewall with Advanced Security display notifications to the user when a program is blocked from receiving inbound connections. Note When the Apply local firewall rules setting is configured to No. It is recommended to also configuring the Display a notification setting to No. Otherwise, users will continue to receive messages that ask if they want to unblock a restricted inbound connection, but the user's response will be ignored. The recommended state for this setting is: `Yes (default)`.

#### Rationale

Some organizations may prefer to avoid alarming users when firewall rules block certain types of network activity. However, notifications can be helpful when troubleshooting network issues involving the firewall.

#### Impact

If you configure this policy setting to Yes, Windows Firewall will display these notifications.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\DisableNo tifications
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Yes (default)`.

```
Computer Configuration\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Domain Profile\Windows Firewall: Domain: Display a notification
```

#### Default Value

Yes

#### References

1. CCE-25213-0

<a id="rec-1-1-5-3-6"></a>

### 1.1.5.3.6 Set 'Windows Firewall: Domain: Firewall state' to 'On (recommended)' (Scored)

*PDF pages 338-339*

> **Derived for automation** (not CIS text): Windows Firewall: Domain: Firewall state = On (recommended); HKLM\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\EnableFir ewall

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

Select On (recommended) to have Windows Firewall with Advanced Security use the settings for this profile to filter network traffic. If you select Off, Windows Firewall with Advanced Security will not use any of the firewall rules or connection security rules for this profile. The recommended state for this setting is: `On (recommended)`.

#### Rationale

If the firewall is turned off all traffic will be able to access the system and an attacker may be more easily able to remotely exploit a weakness in a network service.

#### Impact

None, this is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\EnableFir ewall
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `On (recommended)`.

```
Computer Configuration\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Domain Profile\Windows Firewall: Domain: Firewall state
```

#### Default Value

On

#### References

1. CCE-25350-0

<a id="rec-1-1-5-3-7"></a>

### 1.1.5.3.7 Set 'Windows Firewall: Domain: Outbound connections' to 'Allow (default)' (Scored)

*PDF pages 339-340*

> **Derived for automation** (not CIS text): Windows Firewall: Domain: Outbound connections = Allow (default); HKLM\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\DefaultOu tboundAction

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This setting determines the behavior for outbound connections that do not match an outbound firewall rule. In Windows Vista, the default behavior is to allow connections unless there are firewall rules that block the connection. The recommended state for this setting is: `Allow (default)`.

#### Rationale

Some people believe that it is prudent to block all outbound connections except those specifically approved by the user or administrator. Microsoft disagrees with this opinion, blocking outbound connections by default will force users to deal with a large number of dialog boxes prompting them to authorize or block applications such as their web browser or instant messaging software. Additionally, blocking outbound traffic has little value because if an attacker has compromised the system they can reconfigure the firewall anyway.

#### Impact

None, this is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\WindowsFirewall\DomainProfile\DefaultOu tboundAction
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Allow (default)`.

```
Computer Configuration\Windows Settings\Security Settings\Windows Firewall with Advanced Security\Windows Firewall with Advanced Security\Windows Firewall Properties\Domain Profile\Windows Firewall: Domain: Outbound connections
```

#### Default Value

Allow

#### References

1. CCE-24936-7

## 1.2 Administrative Templates

## 1.2.1 Windows Components

## 1.2.1.1 AutoPlay Policies

<a id="rec-1-2-1-1-1"></a>

### 1.2.1.1.1 Set 'Turn off Autoplay on:' to 'Enabled:All drives' (Scored)

*PDF pages 340-341*

> **Derived for automation** (not CIS text): Turn off Autoplay on: = Enabled:All drives; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer\NoDrive TypeAutoRun

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

Autoplay starts to read from a drive as soon as you insert media in the drive, which causes the setup file for programs or audio media to start immediately. An attacker could use this feature to launch a program to damage the computer or data on the computer. You can enable the Turn off Autoplay setting to disable the Autoplay feature. Autoplay is disabled by default on some removable drive types, such as floppy disk and network drives, but not on CD-ROM drives.

Note You cannot use this policy setting to enable Autoplay on computer drives in which it is disabled by default, such as floppy disk and network drives. The recommended state for this setting is: `Enabled:All drives`.

#### Rationale

An attacker could use this feature to launch a program to damage a client computer or data on the computer.

#### Impact

Users will have to manually launch setup or installation programs that are provided on removable media.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer\NoDrive TypeAutoRun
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

1. CCE-23878-2

## 1.2.1.2 Event Log

<a id="rec-1-2-1-2-1"></a>

### 1.2.1.2.1 Set 'Security: Maximum Log Size (KB)' to 'Enabled:196608 or greater' (Scored)

*PDF pages 341-343*

> **Derived for automation** (not CIS text): Security: Maximum Log Size (KB) = Enabled:196608 or greater; HKLM\Software\Policies\Microsoft\Windows\EventLog\Security\MaxSize

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting specifies the maximum size of the log file in kilobytes. If you enable this policy setting, you can configure the maximum log file size to be between 1 megabyte (1024 kilobytes) and 2 terabytes (2147483647 kilobytes) in kilobyte increments. If you disable or do not configure this policy setting, the maximum size of the log file will be set to the locally configured value. This value can be changed by the local administrator using the Log Properties dialog and it defaults to 20 megabytes. The recommended state for this setting is: `Enabled:196608 or greater`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users

#### Impact

When event logs fill to capacity, they will stop recording information unless the retention method for each is set so that the computer will overwrite the oldest entries with the most recent ones. To mitigate the risk of loss of recent data, you can configure the retention method so that older events are overwritten as needed. The consequence of this configuration is that older events will be removed from the logs. Attackers can take advantage of such a configuration, because they can generate a large number of extraneous events to overwrite any evidence of their attack. These risks can be somewhat reduced if you automate the archival and backup of event log data.  Ideally, all specifically monitored events should be sent to a server that uses Microsoft Operations Manager (MOM) or some other automated monitoring tool. Such a configuration is particularly important because an attacker who successfully compromises a server could clear the Security log. If all events are sent to a monitoring server, then you will be able to gather forensic information about the attacker's activities.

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

1. CCE-24572-0

<a id="rec-1-2-1-2-2"></a>

### 1.2.1.2.2 Set 'System: Maximum Log Size (KB)' to 'Enabled:32768 or greater' (Scored)

*PDF pages 343-344*

> **Derived for automation** (not CIS text): System: Maximum Log Size (KB) = Enabled:32768 or greater; HKLM\Software\Policies\Microsoft\Windows\EventLog\System\MaxSize

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting specifies the maximum size of the log file in kilobytes.

If you enable this policy setting, you can configure the maximum log file size to be between 1 megabyte (1024 kilobytes) and 2 terabytes (2147483647 kilobytes) in kilobyte increments.

If you disable or do not configure this policy setting, the maximum size of the log file will be set to the locally configured value. This value can be changed by the local administrator using the Log Properties dialog and it defaults to 20 megabytes. The recommended state for this setting is: `Enabled:32768 or greater`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users

#### Impact

When event logs fill to capacity, they will stop recording information unless the retention method for each is set so that the computer will overwrite the oldest entries with the most recent ones. To mitigate the risk of loss of recent data, you can configure the retention method so that older events are overwritten as needed. The consequence of this configuration is that older events will be removed from the logs. Attackers can take advantage of such a configuration, because they can generate a large number of extraneous events to overwrite any evidence of their attack. These risks can be somewhat reduced if you automate the archival and backup of event log data.  Ideally, all specifically monitored events should be sent to a server that uses Microsoft Operations Manager (MOM) or some other automated monitoring tool. Such a configuration is particularly important because an attacker who successfully compromises a server could clear the Security log. If all events are sent to a monitoring server, then you will be able to gather forensic information about the attacker's activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\EventLog\System\MaxSize
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Enabled`.

```
Computer Configuration\Administrative Templates\Windows Components\Event Log Service\System\Specify the maximum log file size (KB)\Specify the maximum log file
size (KB)
```

Then set the `Maximum Log Size (KB)` option to `32768 or greater`.

#### Default Value

20480 KB

#### References

1. CCE-24411-1

<a id="rec-1-2-1-2-3"></a>

### 1.2.1.2.3 Set 'Application: Maximum Log Size (KB)' to 'Enabled:32768 or greater' (Scored)

*PDF pages 344-346*

> **Derived for automation** (not CIS text): Application: Maximum Log Size (KB) = Enabled:32768 or greater; HKLM\Software\Policies\Microsoft\Windows\EventLog\Application\MaxSize

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting specifies the maximum size of the log file in kilobytes.

If you enable this policy setting, you can configure the maximum log file size to be between 1 megabyte (1024 kilobytes) and 2 terabytes (2147483647 kilobytes) in kilobyte increments.

If you disable or do not configure this policy setting, the maximum size of the log file will be set to the locally configured value. This value can be changed by the local administrator using the Log Properties dialog and it defaults to 20 megabytes. The recommended state for this setting is: `Enabled:32768 or greater`.

#### Rationale

If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users

#### Impact

When event logs fill to capacity, they will stop recording information unless the retention method for each is set so that the computer will overwrite the oldest entries with the most recent ones. To mitigate the risk of loss of recent data, you can configure the retention method so that older events are overwritten as needed. The consequence of this configuration is that older events will be removed from the logs. Attackers can take advantage of such a configuration, because they can generate a large number of extraneous events to overwrite any evidence of their attack. These risks can be somewhat reduced if you automate the archival and backup of event log data.  Ideally, all specifically monitored events should be sent to a server that uses Microsoft Operations Manager (MOM) or some other automated monitoring tool. Such a configuration is particularly important because an attacker who successfully compromises a server could clear the Security log. If all events are sent to a monitoring server, then you will be able to gather forensic information about the attacker's activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\EventLog\Application\MaxSize
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Enabled`.

```
Computer Configuration\Administrative Templates\Windows Components\Event Log Service\Application\Specify the maximum log file size (KB)\Specify the maximum log
file size (KB)
```

Then set the `Maximum Log Size (KB)` option to `32768 or greater`.

#### Default Value

20480 KB

#### References

1. CCE-24277-6

<a id="rec-1-2-1-2-4"></a>

### 1.2.1.2.4 Set 'Security: Control Event Log behavior when the log file reaches its maximum size' to 'Disabled' (Scored)

*PDF pages 346-347*

> **Derived for automation** (not CIS text): Security: Control Event Log behavior when the log file reaches its maximum size = Disabled; HKLM\Software\Policies\Microsoft\Windows\EventLog\Security\Retention

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting controls Event Log behavior when the log file reaches its maximum size. If you enable this policy setting and a log file reaches its maximum size, new events are not written to the log and are lost. If you disable or do not configure this policy setting and a log file reaches its maximum size, new events overwrite old events.

**Note:** Old events may or may not be retained according to the "Backup log automatically when full"A • policy setting. The recommended state for this setting is: `Disabled`.

#### Rationale

If new events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users

#### Impact

If you enable this policy setting and a log file reaches its maximum size, new events are not written to the log and are lost.

If you disable or do not configure this policy setting and a log file reaches its maximum size, new events overwrite old events.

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

1. CCE-24583-7

<a id="rec-1-2-1-2-5"></a>

### 1.2.1.2.5 Set 'System: Control Event Log behavior when the log file reaches its maximum size' to 'Disabled' (Scored)

*PDF pages 347-348*

> **Derived for automation** (not CIS text): System: Control Event Log behavior when the log file reaches its maximum size = Disabled; HKLM\Software\Policies\Microsoft\Windows\EventLog\System\Retention

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting controls Event Log behavior when the log file reaches its maximum size. If you enable this policy setting and a log file reaches its maximum size, new events are not written to the log and are lost. If you disable or do not configure this policy setting and a log file reaches its maximum size, new events overwrite old events. **Note:** Old events may or may not be retained according to the "Backup log automatically when full"A • policy setting. The recommended state for this setting is: `Disabled`.

#### Rationale

If new events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users

#### Impact

If you enable this policy setting and a log file reaches its maximum size, new events are not written to the log and are lost.

If you disable or do not configure this policy setting and a log file reaches its maximum size, new events overwrite old events.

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

1. CCE-23782-6

<a id="rec-1-2-1-2-6"></a>

### 1.2.1.2.6 Set 'Application: Control Event Log behavior when the log file reaches its maximum size' to 'Disabled' (Scored)

*PDF pages 349-350*

> **Derived for automation** (not CIS text): Application: Control Event Log behavior when the log file reaches its maximum size = Disabled; HKLM\Software\Policies\Microsoft\Windows\EventLog\Application\Retention

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting controls Event Log behavior when the log file reaches its maximum size. If you enable this policy setting and a log file reaches its maximum size, new events are not written to the log and are lost. If you disable or do not configure this policy setting and a log file reaches its maximum size, new events overwrite old events.

**Note:** Old events may or may not be retained according to the "Backup log automatically when full"A • policy setting. The recommended state for this setting is: `Disabled`.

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

To implement the recommended configuration state, set the following Group Policy setting to `Disabled`.

```
Computer Configuration\Administrative Templates\Windows Components\Event Log Service\Application\Control Event Log behavior when the log file reaches its maximum size
```

#### Default Value

Disabled

#### References

1. CCE-23646-3

## 1.2.1.3 Terminal Services

<a id="rec-1-2-1-3-1"></a>

### 1.2.1.3.1 Configure 'Encryption Level' (Not Scored)

*PDF pages 350-351*

> **Derived for automation** (not CIS text): Encryption Level =; HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services\MinEncryptionLevel

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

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

#### Default Value

Not configured

#### References

1. CCE-24932-6

## 1.2.1.4 Windows Installer

<a id="rec-1-2-1-4-1"></a>

### 1.2.1.4.1 Set 'Always install with elevated privileges' to 'Disabled' (Scored)

*PDF pages 351-352*

> **Derived for automation** (not CIS text): Always install with elevated privileges = Disabled; HKLM\Software\Policies\Microsoft\Windows\Installer\AlwaysInstallElevated

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

Directs Windows Installer to use system permissions when it installs any program on the system.

This setting extends elevated privileges to all programs. These privileges are usually reserved for programs that have been assigned to the user (offered on the desktop), assigned to the computer (installed automatically), or made available in Add or Remove Programs in Control Panel. This setting lets users install programs that require access to directories that the user might not have permission to view or change, including directories on highly restricted computers.

If you disable this setting or do not configure it, the system applies the current user's permissions when it installs programs that a system administrator does not distribute or offer.

Note: This setting appears both in the Computer Configuration and User Configuration folders. To make this setting effective, you must enable the setting in both folders.

Caution: Skilled users can take advantage of the permissions this setting grants to change their privileges and gain permanent access to restricted files and folders. Note that the User Configuration version of this setting is not guaranteed to be secure. The recommended state for this setting is: `Disabled`.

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

1. CCE-23919-4
