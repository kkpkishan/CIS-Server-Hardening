# CIS Microsoft Windows Server 2012 R2 v2.0.0

[Back to index](../README.md)

## 2 Local Policies

This section contains recommendations for local policies.

## 2.1 Audit Policy

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 2.2 User Rights Assignment

This setting contains recommendations for user rights assignments.

<a id="rec-2-2-1"></a>

### 2.2.1 (L1) Set 'Access Credential Manager as a trusted caller' to 'No One' (Scored)

*PDF pages 48-48*

> **Derived for automation** (not CIS text): Access Credential Manager as a trusted caller = No One

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This security setting is used by Credential Manager during Backup and Restore. No accounts should have this user right, as it is only assigned to Winlogon. Users' saved credentials might be compromised if this user right is assigned to other entities.

The recommended state for this setting is: `No One`.

#### Rationale

If an account is given this right the user of the account may create an application that calls into Credential Manager and is returned the credentials for another user.

#### Impact

None, this is the default configuration

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `No One`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Access Credential Manager as a trusted caller
```

#### Default Value

No one

#### References

1. CCE-37056-9

<a id="rec-2-2-2"></a>

### 2.2.2 (L1) Configure 'Access this computer from the network' (Scored)

*PDF pages 49-50*

> **Derived for automation** (not CIS text): Access this computer from the network = Administrators, Authenticated Users, ENTERPRISE DOMAIN CONTROLLERS

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows other users on the network to connect to the computer and is required by various network protocols that include Server Message Block (SMB)based protocols, NetBIOS, Common Internet File System (CIFS), and Component Object Model Plus (COM+).

 **Level 1 - Domain Controller.** The recommended state for this setting is: `Administrators,` `Authenticated Users, ENTERPRISE DOMAIN CONTROLLERS`.  **Level 1 - Member Server.** The recommended state for this setting is: `Administrators,`

```
Authenticated Users.
```

#### Rationale

Users who can connect from their computer to the network can access resources on target computers for which they have permission. For example, the Access this computer from the network user right is required for users to connect to shared printers and folders. If this user right is assigned to the Everyone group, then anyone in the group will be able to read the files in those shared folders. However, this situation is unlikely for new installations of Windows Server 2003 with Service Pack 1 (SP1), because the default share and NTFS permissions in Windows Server 2003 do not include the Everyone group. This vulnerability may have a higher level of risk for computers that you upgrade from Windows NT 4.0 or Windows 2000, because the default permissions for these operating systems are not as restrictive as the default permissions in Windows Server 2003.

#### Impact

If you remove the Access this computer from the network user right on domain controllers for all users, no one will be able to log on to the domain or use network resources. If you remove this user right on member servers, users will not be able to connect to those servers through the network. Successful negotiation of IPsec connections requires that the initiating machine has this right, therefor it is recommended that it is assigned to the Users group.If you have installed optional components such as ASP.NET or Internet Information Services (IIS), you may need to assign this user right to additional accounts that are required by those components. It is important to verify that authorized users are assigned this user right for the computers they need to access the network.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, configure the following UI path:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Access this computer from the network
```

#### Default Value

Everyone, Administrators, Users, Backup Operators

#### References

1. CCE-35818-4

<a id="rec-2-2-3"></a>

### 2.2.3 (L1) Set 'Act as part of the operating system' to 'No One' (Scored)

*PDF pages 51-51*

> **Derived for automation** (not CIS text): Act as part of the operating system = No One

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows a process to assume the identity of any user and thus gain access to the resources that the user is authorized to access.

The recommended state for this setting is: `No One`.

#### Rationale

The Act as part of the operating system user right is extremely powerful. Anyone with this user right can take complete control of the computer and erase evidence of their activities.

#### Impact

There should be little or no impact because the Act as part of the operating system user right is rarely needed by any accounts other than the Local System account.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `No One`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Act as part of the operating system
```

#### Default Value

No one

#### References

1. CCE-36876-1

<a id="rec-2-2-4"></a>

### 2.2.4 (L1) Set 'Add workstations to domain' to 'Administrators' (Scored)

*PDF pages 52-53*

> **Derived for automation** (not CIS text): Add workstations to domain = Administrators

#### Profile Applicability

  Level 1 - Domain Controller

#### Description

This policy setting specifies which users can add computer workstations to a specific domain. For this policy setting to take effect, it must be assigned to the user as part of the Default Domain Controller Policy for the domain. A user who has been assigned this right can add up to 10 workstations to the domain. Users who have been assigned the Create Computer Objects permission for an OU or the Computers container in Active Directory can add an unlimited number of computers to the domain, regardless of whether they have been assigned the Add workstations to a domain user right. By default, all users in the Authenticated Users group have the ability to add up to 10 computer accounts to an Active Directory domain. These new computer accounts are created in the Computers container. In Windowsbased networks, the term security principal is defined as a user, group, or computer that is automatically assigned a security identifier to control access to resources. In an Active Directory domain, each computer account is a full security principal with the ability to authenticate and access domain resources. However, some organizations may want to limit the number of computers in an Active Directory environment so that they can consistently track, build, and manage the computers. If users are allowed to add computers to the domain, tracking and management efforts would be hampered. Also, users could perform activities that are more difficult to trace because of their ability to create additional unauthorized domain computers. The recommended state for this setting is: `Administrators`.

#### Rationale

The Add workstations to domain user right presents a moderate vulnerability. Users with this right could add a computer to the domain that is configured in a way that violates organizational security policies. For example, if your organization does not want its users to have administrative privileges on their computers, a user could install Windows on his or her computer and then add the computer to the domain. The user would know the password for the local administrator account, and could log on with that account and then add his or her domain account to the local Administrators group.

#### Impact

For organizations that have never allowed users to set up their own computers and add them to the domain, this countermeasure will have no impact. For those that have allowed some or all users to configure their own computers, this countermeasure will force the organization to establish a formal process for these procedures going forward. It will not affect existing computers unless they are removed from and re-added to the domain.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Add workstations to domain
```

#### Default Value

Not defined (Authenticated Users for domain controllers)

#### References

1. CCE-36282-2

<a id="rec-2-2-5"></a>

### 2.2.5 (L1) Set 'Adjust memory quotas for a process' to 'Administrators, LOCAL SERVICE, NETWORK SERVICE' (Scored)

*PDF pages 54-55*

> **Derived for automation** (not CIS text): Adjust memory quotas for a process = Administrators, LOCAL SERVICE, NETWORK SERVICE

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows a user to adjust the maximum amount of memory that is available to a process. The ability to adjust memory quotas is useful for system tuning, but it can be abused. In the wrong hands, it could be used to launch a denial of service (DoS) attack.

The recommended state for this setting is: `Administrators, LOCAL SERVICE, NETWORK` `SERVICE`.

**Note:** A server that holds the Web Server (IIS) Role with Web Server Role Service will require a special exception to this recommendation, to allow IIS application pool(s) to be granted this user right.

#### Rationale

A user with the Adjust memory quotas for a process privilege can reduce the amount of memory that is available to any process, which could cause business-critical network applications to become slow or to fail. In the wrong hands, this privilege could be used to start a denial of service (DoS) attack.

#### Impact

Organizations that have not restricted users to roles with limited privileges will find it difficult to impose this countermeasure. Also, if you have installed optional components such as ASP.NET or IIS, you may need to assign the Adjust memory quotas for a process user right to additional accounts that are required by those components. Otherwise, this countermeasure should have no impact on most computers. If this user right is necessary for a user account, it can be assigned to a local computer account instead of a domain account.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to

```
Administrators, LOCAL SERVICE, NETWORK SERVICE:
```

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Adjust memory quotas for a process
```

#### Default Value

Administrators, LOCAL SERVICE, NETWORK SERVICE

#### References

1. CCE-37071-8

<a id="rec-2-2-6"></a>

### 2.2.6 (L1) Configure 'Allow log on locally' (Scored)

*PDF pages 56-57*

> **Derived for automation** (not CIS text): Allow log on locally = Administrators, ENTERPRISE DOMAIN CONTROLLERS

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines which users can interactively log on to computers in your environment. Logons that are initiated by pressing the CTRL+ALT+DEL key sequence on the client computer keyboard require this user right. Users who attempt to log on through Terminal Services or IIS also require this user right. The Guest account is assigned this user right by default. Although this account is disabled by default, it is recommended that you enable this setting through Group Policy. However, this user right should generally be restricted to the Administrators and Users groups. Assign this user right to the Backup Operators group if your organization requires that they have this capability.

 **Level 1 - Domain Controller.** The recommended state for this setting is: `Administrators,` `ENTERPRISE DOMAIN CONTROLLERS`.  **Level 1 - Member Server.** The recommended state for this setting is: `Administrators.`

#### Rationale

Any account with the Allow log on locally user right can log on at the console of the computer. If you do not restrict this user right to legitimate users who need to be able to log on to the console of the computer, unauthorized users could download and run malicious software to elevate their privileges.

#### Impact

If you remove these default groups, you could limit the abilities of users who are assigned to specific administrative roles in your environment. You should confirm that delegated activities will not be adversely affected by any changes that you make to the Allow log on locally user rights assignments.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, configure the following UI path:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Allow log on locally
```

#### Default Value

Administrators, Users, Backup Operators

#### References

1. CCE-37659-0

<a id="rec-2-2-7"></a>

### 2.2.7 (L1) Configure 'Allow log on through Remote Desktop Services' (Scored)

*PDF pages 58-59*

> **Derived for automation** (not CIS text): Allow log on through Remote Desktop Services = Administrators

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines which users or groups have the right to log on as a Terminal Services client. Remote desktop users require this user right. If your organization uses Remote Assistance as part of its help desk strategy, create a group and assign it this user right through Group Policy. If the help desk in your organization does not use Remote Assistance, assign this user right only to the Administrators group or use the restricted groups feature to ensure that no user accounts are part of the Remote Desktop Users group. Restrict this user right to the Administrators group, and possibly the Remote Desktop Users group, to prevent unwanted users from gaining access to computers on your network by means of the Remote Assistance feature.

 **Level 1 - Domain Controller.** The recommended state for this setting is: `Administrators.`  **Level 1 - Member Server.** The recommended state for this setting is: `Administrators, Remote` `Desktop Users`.

**Note:** A server that holds the Web Server (IIS) Role with Web Server Role Service will require a special exception to this recommendation, to allow IIS application pool(s) to be granted this user right.

**Note #2:** A server that holds the Remote Desktop Services Role with Remote Desktop Connection Broker Role Service will require a special exception to this recommendation, to allow the `Authenticated Users` group to be granted this user right.

#### Rationale

Any account with the Allow log on through Terminal Services user right can log on to the remote console of the computer. If you do not restrict this user right to legitimate users who need to log on to the console of the computer, unauthorized users could download and run malicious software to elevate their privileges.

#### Impact

Removal of the Allow log on through Terminal Services user right from other groups or membership changes in these default groups could limit the abilities of users who perform specific administrative roles in your environment. You should confirm that delegated activities will not be adversely affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, configure the following UI path:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Allow log on through Remote Desktop Services
```

#### Default Value

Administrators, Remote Desktop Users

#### References

1. CCE-37072-6

<a id="rec-2-2-8"></a>

### 2.2.8 (L1) Set 'Back up files and directories' to 'Administrators' (Scored)

*PDF pages 60-61*

> **Derived for automation** (not CIS text): Back up files and directories = Administrators

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows users to circumvent file and directory permissions to back up the system. This user right is enabled only when an application (such as NTBACKUP) attempts to access a file or directory through the NTFS file system backup application programming interface (API). Otherwise, the assigned file and directory permissions apply.

The recommended state for this setting is: `Administrators`.

#### Rationale

Users who are able to back up data from a computer could take the backup media to a non-domain computer on which they have administrative privileges and restore the data. They could take ownership of the files and view any unencrypted data that is contained within the backup set.

#### Impact

Changes in the membership of the groups that have the Back up files and directories user right could limit the abilities of users who are assigned to specific administrative roles in your environment. You should confirm that authorized backup administrators are still able to perform backup operations.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Back up files and directories
```

#### Default Value

Administrators, Backup Operators

#### References

1. CCE-35912-5

<a id="rec-2-2-9"></a>

### 2.2.9 (L1) Set 'Change the system time' to 'Administrators, LOCAL SERVICE' (Scored)

*PDF pages 62-63*

> **Derived for automation** (not CIS text): Change the system time = Administrators, LOCAL SERVICE

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines which users and groups can change the time and date on the internal clock of the computers in your environment. Users who are assigned this user right can affect the appearance of event logs. When a computer's time setting is changed, logged events reflect the new time, not the actual time that the events occurred. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers. Note: Discrepancies between the time on the local computer and on the domain controllers in your environment may cause problems for the Kerberos authentication protocol, which could make it impossible for users to log on to the domain or obtain authorization to access domain resources after they are logged on. Also, problems will occur when Group Policy is applied to client computers if the system time is not synchronized with the domain controllers.

The recommended state for this setting is: `Administrators, LOCAL SERVICE`.

#### Rationale

Users who can change the time on a computer could cause several problems. For example, time stamps on event log entries could be made inaccurate, time stamps on files and folders that are created or modified could be incorrect, and computers that belong to a domain may not be able to authenticate themselves or users who try to log on to the domain from them. Also, because the Kerberos authentication protocol requires that the requestor and authenticator have their clocks synchronized within an administrator-defined skew period, an attacker who changes a computer's time may cause that computer to be unable to obtain or grant Kerberos tickets. The risk from these types of events is mitigated on most domain controllers, member servers, and end-user computers because the Windows Time service automatically synchronizes time with domain controllers in the following ways:

- All client desktop computers and member servers use the authenticating domain controller as their inbound time partner.

- All domain controllers in a domain nominate the primary domain controller (PDC) emulator operations master as their inbound time partner.

- All PDC emulator operations masters follow the hierarchy of domains in the selection of their inbound time partner.

- The PDC emulator operations master at the root of the domain is authoritative for the organization. Therefore it is recommended that you configure this computer to synchronize with a reliable external time server. This vulnerability becomes much more serious if an attacker is able to change the system time and then stop the Windows Time service or reconfigure it to synchronize with a time server that is not accurate.

#### Impact

There should be no impact, because time synchronization for most organizations should be fully automated for all computers that belong to the domain. Computers that do not belong to the domain should be configured to synchronize with an external source.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators, LOCAL SERVICE`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Change the system time
```

#### Default Value

Administrators, LOCAL SERVICE

#### References

1. CCE-37452-0

<a id="rec-2-2-10"></a>

### 2.2.10 (L1) Set 'Change the time zone' to 'Administrators, LOCAL SERVICE' (Scored)

*PDF pages 64-64*

> **Derived for automation** (not CIS text): Change the time zone = Administrators, LOCAL SERVICE

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This setting determines which users can change the time zone of the computer. This ability holds no great danger for the computer and may be useful for mobile workers.

The recommended state for this setting is: `Administrators, LOCAL SERVICE`.

#### Rationale

Changing the time zone represents little vulnerability because the system time is not affected. This setting merely enables users to display their preferred time zone while being synchronized with domain controllers in different time zones.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators, LOCAL SERVICE`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Change the time zone
```

#### Default Value

Administrators, LOCAL SERVICE

#### References

1. CCE-37700-2

<a id="rec-2-2-11"></a>

### 2.2.11 (L1) Set 'Create a pagefile' to 'Administrators' (Scored)

*PDF pages 65-65*

> **Derived for automation** (not CIS text): Create a pagefile = Administrators

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows users to change the size of the pagefile. By making the pagefile extremely large or extremely small, an attacker could easily affect the performance of a compromised computer.

The recommended state for this setting is: `Administrators`.

#### Rationale

Users who can change the page file size could make it extremely small or move the file to a highly fragmented storage volume, which could cause reduced computer performance.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to

```
Administrators:
```

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Create a pagefile
```

#### Default Value

Administrators

#### References

1. CCE-35821-8

<a id="rec-2-2-12"></a>

### 2.2.12 (L1) Set 'Create a token object' to 'No One' (Scored)

*PDF pages 66-67*

> **Derived for automation** (not CIS text): Create a token object = No One

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows a process to create an access token, which may provide elevated rights to access sensitive data.

The recommended state for this setting is: `No One`.

#### Rationale

A user account that is given this user right has complete control over the system and can lead to the system being compromised. It is highly recommended that you do not assign any user accounts this right. The operating system examines a user's access token to determine the level of the user's privileges. Access tokens are built when users log on to the local computer or connect to a remote computer over a network. When you revoke a privilege, the change is immediately recorded, but the change is not reflected in the user's access token until the next time the user logs on or connects. Users with the ability to create or modify tokens can change the level of access for any currently logged on account. They could escalate their own privileges or create a DoS condition.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `No One`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Create a token object
```

#### Default Value

No one

#### References

1. CCE-36861-3

<a id="rec-2-2-13"></a>

### 2.2.13 (L1) Set 'Create global objects' to 'Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE' (Scored)

*PDF pages 68-69*

> **Derived for automation** (not CIS text): Create global objects = Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines whether users can create global objects that are available to all sessions. Users can still create objects that are specific to their own session if they do not have this user right. Users who can create global objects could affect processes that run under other users' sessions. This capability could lead to a variety of problems, such as application failure or data corruption.

The recommended state for this setting is: `Administrators, LOCAL SERVICE, NETWORK` `SERVICE, SERVICE`.

#### Rationale

Users who can create global objects could affect Windows services and processes that run under other user or system accounts. This capability could lead to a variety of problems, such as application failure, data corruption and elevation of privilege.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Create global objects
```

#### Default Value

Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE

#### References

1. CCE-37453-8

<a id="rec-2-2-14"></a>

### 2.2.14 (L1) Set 'Create permanent shared objects' to 'No One' (Scored)

*PDF pages 70-70*

> **Derived for automation** (not CIS text): Create permanent shared objects = No One

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This user right is useful to kernel-mode components that extend the object namespace. However, components that run in kernel mode have this user right inherently. Therefore, it is typically not necessary to specifically assign this user right.

The recommended state for this setting is: `No One`.

#### Rationale

Users who have the Create permanent shared objects user right could create new shared objects and expose sensitive data to the network.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `No One`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Create permanent shared objects
```

#### Default Value

No one

#### References

1. CCE-36532-0

<a id="rec-2-2-15"></a>

### 2.2.15 (L1) Configure 'Create symbolic links' (Scored)

*PDF pages 71-72*

> **Derived for automation** (not CIS text): Create symbolic links = Administrators

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines which users can create symbolic links. In Windows Vista, existing NTFS file system objects, such as files and folders, can be accessed by referring to a new kind of file system object called a symbolic link. A symbolic link is a pointer (much like a shortcut or .lnk file) to another file system object, which can be a file, folder, shortcut or another symbolic link. The difference between a shortcut and a symbolic link is that a shortcut only works from within the Windows shell. To other programs and applications, shortcuts are just another file, whereas with symbolic links, the concept of a shortcut is implemented as a feature of the NTFS file system. Symbolic links can potentially expose security vulnerabilities in applications that are not designed to use them. For this reason, the privilege for creating symbolic links should only be assigned to trusted users. By default, only Administrators can create symbolic links.

 **Level 1 - Domain Controller.** The recommended state for this setting is: `Administrators.`  **Level 1 - Member Server.** The recommended state for this setting is: `Administrators` and (when the Hyper-V Role is installed) `NT VIRTUAL MACHINE\Virtual Machines`.

#### Rationale

Users who have the Create Symbolic Links user right could inadvertently or maliciously expose your system to symbolic link attacks. Symbolic link attacks can be used to change the permissions on a file, to corrupt data, to destroy data, or as a Denial of Service attack.

#### Impact

In most cases there will be no impact because this is the default configuration, however, on Windows Servers with the Hyper-V server role installed this user right should also be granted to the special group "Virtual Machines" otherwise you will not be able to create new virtual machines.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, configure the following UI path:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Create symbolic links
```

#### Default Value

Administrators

#### References

1. CCE-35823-4

<a id="rec-2-2-16"></a>

### 2.2.16 (L1) Set 'Debug programs' to 'Administrators' (Scored)

*PDF pages 73-74*

> **Derived for automation** (not CIS text): Debug programs = Administrators

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines which user accounts will have the right to attach a debugger to any process or to the kernel, which provides complete access to sensitive and critical operating system components. Developers who are debugging their own applications do not need to be assigned this user right; however, developers who are debugging new system components will need it.

The recommended state for this setting is: `Administrators`.

#### Rationale

The Debug programs user right can be exploited to capture sensitive computer information from system memory, or to access and modify kernel or application structures. Some attack tools exploit this user right to extract hashed passwords and other private security information, or to insert rootkit code. By default, the Debug programs user right is assigned only to administrators, which helps to mitigate the risk from this vulnerability.

#### Impact

If you revoke this user right, no one will be able to debug programs. However, typical circumstances rarely require this capability on production computers. If a problem arises that requires an application to be debugged on a production server, you can move the server to a different OU temporarily and assign the Debug programs user right to a separate Group Policy for that OU.

The service account that is used for the cluster service needs the Debug programs privilege; if it does not have it, Windows Clustering will fail. For additional information about how to configure Windows Clustering in conjunction with computer hardening, see article 891597, How to apply more restrictive security settings on a Windows Server 2003based cluster server, in the Microsoft Knowledge Base (http://go.microsoft.com/fwlink/?LinkId=100746). Tools that are used to manage processes will be unable to affect processes that are not owned by the person who runs the tools. For example, the Windows Server 2003 Resource Kit tool Kill.exe requires this user right for administrators to terminate processes that they did not start. Also, some older versions of Update.exe (which is used to install Windows product updates) require the account that applies the update to have this user right. If you install one of the patches that uses this version of Update.exe, the computer could become unresponsive. For more information, see article 830846, Windows Product Updates may stop responding or may use most or all the CPU resources, in the Microsoft Knowledge Base (http://go.microsoft.com/fwlink/?LinkId=100747).

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Debug programs
```

#### Default Value

Administrators

#### References

1. CCE-37075-9

<a id="rec-2-2-17"></a>

### 2.2.17 (L1) Configure 'Deny access to this computer from the network' (Scored)

*PDF pages 75-76*

> **Derived for automation** (not CIS text): Deny access to this computer from the network = to include: Guests, Local account

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting prohibits users from connecting to a computer from across the network, which would allow users to access and potentially modify data remotely. In high security environments, there should be no need for remote users to access data on a computer. Instead, file sharing should be accomplished through the use of network servers.

 **Level 1 - Domain Controller.** The recommended state for this setting is to include: `Guests, Local` `account`.  **Level 1 - Member Server.** The recommended state for this setting is to include: `Guests, Local`

```
account and member of Administrators group.
```

**Note:** Configuring a standalone server as described above may result in an inability to remotely administer the server. **Note #2:** Configuring a member server as described above may adversely affect applications that create a local service account and place it in the Administrators group - in which case you must either convert the application to use a domain-hosted service account, or remove `Local account and member of Administrators` group from this User Right Assignment. Using a domain-hosted service account is strongly preferred over making an exception to this rule, where possible.

#### Rationale

Users who can log on to the computer over the network can enumerate lists of account names, group names, and shared resources. Users with permission to access shared folders and files can connect over the network and possibly view or modify data.

#### Impact

If you configure the Deny access to this computer from the network user right for other groups, you could limit the abilities of users who are assigned to specific administrative roles in your environment. You should verify that delegated tasks will not be negatively affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, configure the following UI path:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Deny access to this computer from the network
```

#### Default Value

Guest

#### References

1. CCE-37954-5

<a id="rec-2-2-18"></a>

### 2.2.18 (L1) Set 'Deny log on as a batch job' to include 'Guests' (Scored)

*PDF pages 77-78*

> **Derived for automation** (not CIS text): Deny log on as a batch job' to include 'Guests = to include: Guests

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines which accounts will not be able to log on to the computer as a batch job. A batch job is not a batch (.bat) file, but rather a batch-queue facility. Accounts that use the Task Scheduler to schedule jobs need this user right. The Deny log on as a batch job user right overrides the Log on as a batch job user right, which could be used to allow accounts to schedule jobs that consume excessive system resources. Such an occurrence could cause a DoS condition. Failure to assign this user right to the recommended accounts can be a security risk.

The recommended state for this setting is to include: `Guests`.

#### Rationale

Accounts that have the Deny log on as a batch job user right could be used to schedule jobs that could consume excessive computer resources and cause a DoS condition.

#### Impact

If you assign the Deny log on as a batch job user right to other accounts, you could deny users who are assigned to specific administrative roles the ability to perform their required job activities. You should confirm that delegated tasks will not be affected adversely. For example, if you assign this user right to the IWAM_<ComputerName> account, the MSM Management Point will fail. On a newly installed computer that runs Windows Server 2003 this account does not belong to the Guests group, but on a computer that was upgraded from Windows 2000 this account is a member of the Guests group. Therefore, it is important that you understand which accounts belong to any groups that you assign the Deny log on as a batch job user right.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Guests`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Deny log on as a batch job
```

#### Default Value

No one

#### References

1. CCE-36923-1

<a id="rec-2-2-19"></a>

### 2.2.19 (L1) Set 'Deny log on as a service' to include 'Guests' (Scored)

*PDF pages 79-80*

> **Derived for automation** (not CIS text): Deny log on as a service' to include 'Guests = to include: Guests

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This security setting determines which service accounts are prevented from registering a process as a service. This policy setting supersedes the Log on as a service policy setting if an account is subject to both policies. Note: This security setting does not apply to the System, Local Service, or Network Service accounts.

The recommended state for this setting is to include: `Guests`.

#### Rationale

Accounts that can log on as a service could be used to configure and start new unauthorized services, such as a keylogger or other malicious software. The benefit of the specified countermeasure is somewhat reduced by the fact that only users with administrative privileges can install and configure services, and an attacker who has already attained that level of access could configure the service to run with the System account.

#### Impact

If you assign the Deny log on as a service user right to specific accounts, services may not be able to start and a DoS condition could result.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Guests`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Deny log on as a service
```

#### Default Value

No one

#### References

1. CCE-36165-9

<a id="rec-2-2-20"></a>

### 2.2.20 (L1) Set 'Deny log on locally' to include 'Guests' (Scored)

*PDF pages 81-82*

> **Derived for automation** (not CIS text): Deny log on locally' to include 'Guests = to include: Guests

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This security setting determines which users are prevented from logging on at the computer. This policy setting supersedes the Allow log on locally policy setting if an account is subject to both policies.Important:If you apply this security policy to the Everyone group, no one will be able to log on locally.

The recommended state for this setting is to include: `Guests`.

#### Rationale

Any account with the ability to log on locally could be used to log on at the console of the computer. If this user right is not restricted to legitimate users who need to log on to the console of the computer, unauthorized users might download and run malicious software that elevates their privileges.

#### Impact

If you assign the Deny log on locally user right to additional accounts, you could limit the abilities of users who are assigned to specific roles in your environment. However, this user right should explicitly be assigned to the ASPNET account on computers that run IIS 6.0. You should confirm that delegated activities will not be adversely affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Guests`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Deny log on locally
```

#### Default Value

Guests

#### References

1. CCE-37146-8

<a id="rec-2-2-21"></a>

### 2.2.21 (L1) Set 'Deny log on through Remote Desktop Services' to include 'Guests, Local account' (Scored)

*PDF pages 83-84*

> **Derived for automation** (not CIS text): Deny log on through Remote Desktop Services' to include 'Guests, Local account = to include: Guests, Local account

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines whether users can log on as Terminal Services clients. After the baseline member server is joined to a domain environment, there is no need to use local accounts to access the server from the network. Domain accounts can access the server for administration and end-user processing.

The recommended state for this setting is to include: `Guests, Local account`.

**Caution:** Configuring a standalone server as described above may result in an inability to remotely administer the server.

#### Rationale

Any account with the right to log on through Terminal Services could be used to log on to the remote console of the computer. If this user right is not restricted to legitimate users who need to log on to the console of the computer, unauthorized users might download and run malicious software that elevates their privileges.

#### Impact

If you assign the Deny log on through Terminal Services user right to other groups, you could limit the abilities of users who are assigned to specific administrative roles in your environment. Accounts that have this user right will be unable to connect to the computer through either Terminal Services or Remote Assistance. You should confirm that delegated tasks will not be negatively impacted.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Guests, Local account`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Deny log on through Remote Desktop Services
```

#### Default Value

No one

#### References

1. CCE-36867-0

<a id="rec-2-2-22"></a>

### 2.2.22 (L1) Configure 'Enable computer and user accounts to be trusted for delegation' (Scored)

*PDF pages 85-86*

> **Derived for automation** (not CIS text): Enable computer and user accounts to be trusted for delegation = Administrators

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows users to change the Trusted for Delegation setting on a computer object in Active Directory. Abuse of this privilege could allow unauthorized users to impersonate other users on the network.

 **Level 1 - Domain Controller.** The recommended state for this setting is: `Administrators`.

 **Level 1 - Member Server.** The recommended state for this setting is: `No One.`

#### Rationale

Misuse of the Enable computer and user accounts to be trusted for delegation user right could allow unauthorized users to impersonate other users on the network. An attacker could exploit this privilege to gain access to network resources and make it difficult to determine what has happened after a security incident.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, configure the following UI path:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Enable computer and user accounts to be trusted for delegation
```

#### Default Value

No one

#### References

1. CCE-36860-5

<a id="rec-2-2-23"></a>

### 2.2.23 (L1) Set 'Force shutdown from a remote system' to 'Administrators' (Scored)

*PDF pages 87-88*

> **Derived for automation** (not CIS text): Force shutdown from a remote system = Administrators

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows users to shut down Windows Vista-based computers from remote locations on the network. Anyone who has been assigned this user right can cause a denial of service (DoS) condition, which would make the computer unavailable to service user requests. Therefore, it is recommended that only highly trusted administrators be assigned this user right.

The recommended state for this setting is: `Administrators`.

#### Rationale

Any user who can shut down a computer could cause a DoS condition to occur. Therefore, this user right should be tightly restricted.

#### Impact

If you remove the Force shutdown from a remote system user right from the Server Operator group you could limit the abilities of users who are assigned to specific administrative roles in your environment. You should confirm that delegated activities will not be adversely affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Force shutdown from a remote system
```

#### Default Value

Administrators

#### References

1. CCE-37877-8

<a id="rec-2-2-24"></a>

### 2.2.24 (L1) Set 'Generate security audits' to 'LOCAL SERVICE, NETWORK SERVICE' (Scored)

*PDF pages 89-90*

> **Derived for automation** (not CIS text): Generate security audits = LOCAL SERVICE, NETWORK SERVICE

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines which users or processes can generate audit records in the Security log.

The recommended state for this setting is: `LOCAL SERVICE, NETWORK SERVICE`.

**Note:** A server that holds the Web Server (IIS) Role with Web Server Role Service will require a special exception to this recommendation, to allow IIS application pool(s) to be granted this user right.

**Note #2:** A server that holds the Active Directory Federation Services Role will require a special exception to this recommendation, to allow the `NT SERVICE\ADFSSrv` and `NT` `SERVICE\DRS` accounts, as well as the associated Active Directory Federation Services service account, to be granted this user right.

#### Rationale

An attacker could use this capability to create a large number of audited events, which would make it more difficult for a system administrator to locate any illicit activity. Also, if the event log is configured to overwrite events as needed, any evidence of unauthorized activities could be overwritten by a large number of unrelated events.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `LOCAL` `SERVICE, NETWORK SERVICE`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Generate security audits
```

#### Default Value

LOCAL SERVICE, NETWORK SERVICE

#### References

1. CCE-37639-2

<a id="rec-2-2-25"></a>

### 2.2.25 (L1) Configure 'Impersonate a client after authentication' (Scored)

*PDF pages 91-92*

> **Derived for automation** (not CIS text): Impersonate a client after authentication = Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

The policy setting allows programs that run on behalf of a user to impersonate that user (or another specified account) so that they can act on behalf of the user. If this user right is required for this kind of impersonation, an unauthorized user will not be able to convince a client to connect—for example, by remote procedure call (RPC) or named pipes—to a service that they have created to impersonate that client, which could elevate the unauthorized user's permissions to administrative or system levels. Services that are started by the Service Control Manager have the built-in Service group added by default to their access tokens. COM servers that are started by the COM infrastructure and configured to run under a specific account also have the Service group added to their access tokens. As a result, these processes are assigned this user right when they are started. Also, a user can impersonate an access token if any of the following conditions exist:

- The access token that is being impersonated is for this user.

- The user, in this logon session, logged on to the network with explicit credentials to create the access token.

- The requested level is less than Impersonate, such as Anonymous or Identify. An attacker with the Impersonate a client after authentication user right could create a service, trick a client to make them connect to the service, and then impersonate that client to elevate the attacker's level of access to that of the client.

 **Level 1 - Domain Controller.** The recommended state for this setting is: `Administrators, LOCAL` `SERVICE, NETWORK SERVICE, SERVICE`.  **Level 1 - Member Server.** The recommended state for this setting is: `Administrators, LOCAL` `SERVICE, NETWORK SERVICE, SERVICE` and (when the Web Server (IIS) Role with Web Services Role Service is installed) `IIS_IUSRS`.

#### Rationale

An attacker with the Impersonate a client after authentication user right could create a service, trick a client to make them connect to the service, and then impersonate that client to elevate the attacker's level of access to that of the client.

#### Impact

In most cases this configuration will have no impact. If you have installed the Web Server (IIS) Role with Web Services Role Service, you will need to also assign the user right to `IIS_IUSRS`.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, configure the following UI path:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Impersonate a client after authentication
```

#### Default Value

Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE

#### References

1. CCE-37106-2

<a id="rec-2-2-26"></a>

### 2.2.26 (L1) Set 'Increase scheduling priority' to 'Administrators' (Scored)

*PDF pages 93-94*

> **Derived for automation** (not CIS text): Increase scheduling priority = Administrators

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines whether users can increase the base priority class of a process. (It is not a privileged operation to increase relative priority within a priority class.) This user right is not required by administrative tools that are supplied with the operating system but might be required by software development tools.

The recommended state for this setting is: `Administrators`.

#### Rationale

A user who is assigned this user right could increase the scheduling priority of a process to Real-Time, which would leave little processing time for all other processes and could lead to a DoS condition.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Increase scheduling priority
```

#### Default Value

Administrators

#### References

1. CCE-38326-5

<a id="rec-2-2-27"></a>

### 2.2.27 (L1) Set 'Load and unload device drivers' to 'Administrators' (Scored)

*PDF pages 95-96*

> **Derived for automation** (not CIS text): Load and unload device drivers = Administrators

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows users to dynamically load a new device driver on a system. An attacker could potentially use this capability to install malicious code that appears to be a device driver. This user right is required for users to add local printers or printer drivers in Windows Vista.

The recommended state for this setting is: `Administrators`.

#### Rationale

Device drivers run as highly privileged code. A user who has the Load and unload device drivers user right could unintentionally install malicious code that masquerades as a device driver. Administrators should exercise greater care and install only drivers with verified digital signatures.

#### Impact

If you remove the Load and unload device drivers user right from the Print Operators group or other accounts you could limit the abilities of users who are assigned to specific administrative roles in your environment. You should ensure that delegated tasks will not be negatively affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Load and unload device drivers
```

#### Default Value

Administrators

#### References

1. CCE-36318-4

<a id="rec-2-2-28"></a>

### 2.2.28 (L1) Set 'Lock pages in memory' to 'No One' (Scored)

*PDF pages 97-97*

> **Derived for automation** (not CIS text): Lock pages in memory = No One

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows a process to keep data in physical memory, which prevents the system from paging the data to virtual memory on disk. If this user right is assigned, significant degradation of system performance can occur.

The recommended state for this setting is: `No One`.

#### Rationale

Users with the Lock pages in memory user right could assign physical memory to several processes, which could leave little or no RAM for other processes and result in a DoS condition.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `No One`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Lock pages in memory
```

#### Default Value

No one

#### References

1. CCE-36495-0

<a id="rec-2-2-29"></a>

### 2.2.29 (L1) Configure 'Manage auditing and security log' (Scored)

*PDF pages 98-99*

> **Derived for automation** (not CIS text): Manage auditing and security log = Administrators and (when Exchange is running in the environment) Exchange Servers

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines which users can change the auditing options for files and directories and clear the Security log.

For environments running Microsoft Exchange Server, the `Exchange Servers` group must possess this privilege on Domain Controllers to properly function. Given this, DCs granting the `Exchange Servers` group this privilege do conform with this benchmark. If the environment does not use Microsoft Exchange Server, then this privilege should be limited to only `Administrators` on DCs.

 **Level 1 - Domain Controller.** The recommended state for this setting is: `Administrators` and (when Exchange is running in the environment) `Exchange Servers.`  **Level 1 - Member Server.** The recommended state for this setting is: `Administrators`.

#### Rationale

The ability to manage the Security event log is a powerful user right and it should be closely guarded. Anyone with this user right can clear the Security log to erase important evidence of unauthorized activity.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, configure the following UI path:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Manage auditing and security log
```

#### Default Value

Administrators

#### References

1. CCE-35906-7

<a id="rec-2-2-30"></a>

### 2.2.30 (L1) Set 'Modify an object label' to 'No One' (Scored)

*PDF pages 100-100*

> **Derived for automation** (not CIS text): Modify an object label = No One

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This privilege determines which user accounts can modify the integrity label of objects, such as files, registry keys, or processes owned by other users. Processes running under a user account can modify the label of an object owned by that user to a lower level without this privilege.

The recommended state for this setting is: `No One`.

#### Rationale

By modifying the integrity label of an object owned by an other user a malicious user may cause them to execute code at a higher level of privilege than intended.

#### Impact

None, by default the Administrators group has this user right.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `No One`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Modify an object label
```

#### Default Value

None

#### References

1. CCE-36054-5

<a id="rec-2-2-31"></a>

### 2.2.31 (L1) Set 'Modify firmware environment values' to 'Administrators' (Scored)

*PDF pages 101-102*

> **Derived for automation** (not CIS text): Modify firmware environment values = Administrators

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows users to configure the system-wide environment variables that affect hardware configuration. This information is typically stored in the Last Known Good Configuration. Modification of these values and could lead to a hardware failure that would result in a denial of service condition.

The recommended state for this setting is: `Administrators`.

#### Rationale

Anyone who is assigned the Modify firmware environment values user right could configure the settings of a hardware component to cause it to fail, which could lead to data corruption or a DoS condition.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Modify firmware environment values
```

#### Default Value

Administrators

#### References

1. CCE-38113-7

<a id="rec-2-2-32"></a>

### 2.2.32 (L1) Set 'Perform volume maintenance tasks' to 'Administrators' (Scored)

*PDF pages 103-103*

> **Derived for automation** (not CIS text): Perform volume maintenance tasks = Administrators

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows users to manage the system's volume or disk configuration, which could allow a user to delete a volume and cause data loss as well as a denial-of-service condition.

The recommended state for this setting is: `Administrators`.

#### Rationale

A user who is assigned the Perform volume maintenance tasks user right could delete a volume, which could result in the loss of data or a DoS condition.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Perform volume maintenance tasks
```

#### Default Value

Administrators

#### References

1. CCE-36143-6

<a id="rec-2-2-33"></a>

### 2.2.33 (L1) Set 'Profile single process' to 'Administrators' (Scored)

*PDF pages 104-105*

> **Derived for automation** (not CIS text): Profile single process = Administrators

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines which users can use tools to monitor the performance of non-system processes. Typically, you do not need to configure this user right to use the Microsoft Management Console (MMC) Performance snap-in. However, you do need this user right if System Monitor is configured to collect data using Windows Management Instrumentation (WMI). Restricting the Profile single process user right prevents intruders from gaining additional information that could be used to mount an attack on the system.

The recommended state for this setting is: `Administrators`.

#### Rationale

The Profile single process user right presents a moderate vulnerability. An attacker with this user right could monitor a computer's performance to help identify critical processes that they might wish to attack directly. The attacker may also be able to determine what processes run on the computer so that they could identify countermeasures that they may need to avoid, such as antivirus software, an intrusion-detection system, or which other users are logged on to a computer.

#### Impact

If you remove the Profile single process user right from the Power Users group or other accounts, you could limit the abilities of users who are assigned to specific administrative roles in your environment. You should ensure that delegated tasks will not be negatively affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Profile single process
```

#### Default Value

Administrators

#### References

1. CCE-37131-0

<a id="rec-2-2-34"></a>

### 2.2.34 (L1) Set 'Profile system performance' to 'Administrators, NT SERVICE\WdiServiceHost' (Scored)

*PDF pages 106-107*

> **Derived for automation** (not CIS text): Profile system performance = Administrators, NT SERVICE\WdiServiceHost

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows users to use tools to view the performance of different system processes, which could be abused to allow attackers to determine a system's active processes and provide insight into the potential attack surface of the computer.

The recommended state for this setting is: `Administrators, NT SERVICE\WdiServiceHost`.

#### Rationale

The Profile system performance user right poses a moderate vulnerability. Attackers with this user right could monitor a computer's performance to help identify critical processes that they might wish to attack directly. Attackers may also be able to determine what processes are active on the computer so that they could identify countermeasures that they may need to avoid, such as antivirus software or an intrusion detection system.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators, NT SERVICE\WdiServiceHost`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Profile system performance
```

#### Default Value

Administrators, NT SERVICE\WdiServiceHost

#### References

1. CCE-36052-9

<a id="rec-2-2-35"></a>

### 2.2.35 (L1) Set 'Replace a process level token' to 'LOCAL SERVICE, NETWORK SERVICE' (Scored)

*PDF pages 108-109*

> **Derived for automation** (not CIS text): Replace a process level token = LOCAL SERVICE, NETWORK SERVICE

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows one process or service to start another service or process with a different security access token, which can be used to modify the security access token of that sub-process and result in the escalation of privileges.

The recommended state for this setting is: `LOCAL SERVICE, NETWORK SERVICE`.

**Note:** A server that holds the Web Server (IIS) Role with Web Server Role Service will require a special exception to this recommendation, to allow IIS application pool(s) to be granted this user right.

#### Rationale

User with the Replace a process level token privilege are able to start processes as other users whose credentials they know. They could use this method to hide their unauthorized actions on the computer. (On Windows 2000-based computers, use of the Replace a process level token user right also requires the user to have the Adjust memory quotas for a process user right that is discussed earlier in this section.)

#### Impact

On most computers, this is the default configuration and there will be no negative impact. However, if you have installed the Web Server (IIS) Role with Web Services Role Service, you will need to allow the IIS application pool(s) to be granted this User Right Assignment.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `LOCAL` `SERVICE, NETWORK SERVICE`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Replace a process level token
```

#### Default Value

LOCAL SERVICE, NETWORK SERVICE

#### References

1. CCE-37430-6

<a id="rec-2-2-36"></a>

### 2.2.36 (L1) Set 'Restore files and directories' to 'Administrators' (Scored)

*PDF pages 110-111*

> **Derived for automation** (not CIS text): Restore files and directories = Administrators

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines which users can bypass file, directory, registry, and other persistent object permissions when restoring backed up files and directories on computers that run Windows Vista in your environment. This user right also determines which users can set valid security principals as object owners; it is similar to the Back up files and directories user right.

The recommended state for this setting is: `Administrators`.

#### Rationale

An attacker with the Restore files and directories user right could restore sensitive data to a computer and overwrite data that is more recent, which could lead to loss of important data, data corruption, or a denial of service. Attackers could overwrite executable files that are used by legitimate administrators or system services with versions that include malicious software to grant themselves elevated privileges, compromise data, or install backdoors for continued access to the computer. Note Even if the following countermeasure is configured, an attacker could still restore data to a computer in a domain that is controlled by the attacker. Therefore, it is critical that organizations carefully protect the media that are used to back up data.

#### Impact

If you remove the Restore files and directories user right from the Backup Operators group and other accounts you could make it impossible for users who have been delegated specific tasks to perform those tasks. You should verify that this change won't negatively affect the ability of your organization's personnel to do their jobs.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Restore files and directories
```

#### Default Value

Administrators, Backup Operators

#### References

1. CCE-37613-7

<a id="rec-2-2-37"></a>

### 2.2.37 (L1) Set 'Shut down the system' to 'Administrators' (Scored)

*PDF pages 112-113*

> **Derived for automation** (not CIS text): Shut down the system = Administrators

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines which users who are logged on locally to the computers in your environment can shut down the operating system with the Shut Down command. Misuse of this user right can result in a denial of service condition.

The recommended state for this setting is: `Administrators`.

#### Rationale

The ability to shut down domain controllers should be limited to a very small number of trusted administrators. Although the Shut down the system user right requires the ability to log on to the server, you should be very careful about which accounts and groups you allow to shut down a domain controller. When a domain controller is shut down, it is no longer available to process logons, serve Group Policy, and answer Lightweight Directory Access Protocol (LDAP) queries. If you shut down domain controllers that possess Flexible SingleMaster Operations (FSMO) roles, you can disable key domain functionality, such as processing logons for new passwords—the Primary Domain Controller (PDC) Emulator role.

#### Impact

The impact of removing these default groups from the Shut down the system user right could limit the delegated abilities of assigned roles in your environment. You should confirm that delegated activities will not be adversely affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Shut down the system
```

#### Default Value

Administrators, Backup Operators

#### References

1. CCE-38328-1

<a id="rec-2-2-38"></a>

### 2.2.38 (L1) Set 'Synchronize directory service data' to 'No One' (Scored)

*PDF pages 114-114*

> **Derived for automation** (not CIS text): Synchronize directory service data = No One

#### Profile Applicability

  Level 1 - Domain Controller

#### Description

This security setting determines which users and groups have the authority to synchronize all directory service data.

The recommended state for this setting is: `No One`.

#### Rationale

The Synchronize directory service data user right affects domain controllers; only domain controllers should be able to synchronize directory service data. Domain controllers have this user right inherently, because the synchronization process runs in the context of the System account on domain controllers. Attackers who have this user right can view all information stored within the directory. They could then use some of that information to facilitate additional attacks or expose sensitive data, such as direct telephone numbers or physical addresses.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `No One`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Synchronize directory service data
```

#### Default Value

Not defined

#### References

1. CCE-36099-0

<a id="rec-2-2-39"></a>

### 2.2.39 (L1) Set 'Take ownership of files or other objects' to 'Administrators' (Scored)

*PDF pages 115-116*

> **Derived for automation** (not CIS text): Take ownership of files or other objects = Administrators

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows users to take ownership of files, folders, registry keys, processes, or threads. This user right bypasses any permissions that are in place to protect objects to give ownership to the specified user.

The recommended state for this setting is: `Administrators`.

#### Rationale

Any users with the Take ownership of files or other objects user right can take control of any object, regardless of the permissions on that object, and then make any changes they wish to that object. Such changes could result in exposure of data, corruption of data, or a DoS condition.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Take ownership of files or other objects
```

#### Default Value

Administrators

#### References

1. CCE-38325-7

## 2.3 Security Options

This section contains recommendations for security options.

## 2.3.1 Accounts

This section contains recommendations related to default accounts.

<a id="rec-2-3-1-1"></a>

### 2.3.1.1 (L1) Set 'Accounts: Administrator account status' to 'Disabled' (Scored)

*PDF pages 117-118*

> **Derived for automation** (not CIS text): Accounts: Administrator account status = Disabled

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting enables or disables the Administrator account during normal operation. When a computer is booted into safe mode, the Administrator account is always enabled, regardless of how this setting is configured. Note that this setting will have no impact when applied to the domain controller organizational unit via group policy because domain controllers have no local account database. It can be configured at the domain level via group policy, similar to account lockout and password policy settings.

The recommended state for this setting is: `Disabled`.

#### Rationale

In some organizations, it can be a daunting management challenge to maintain a regular schedule for periodic password changes for local accounts. Therefore, you may want to disable the built-in Administrator account instead of relying on regular password changes to protect it from attack. Another reason to disable this built-in account is that it cannot be locked out no matter how many failed logons it accrues, which makes it a prime target for brute force attacks thattempt to guess passwords. Also, this account has a well-known security identifier (SID) and there are third-party tools that allow authentication by using the SID rather than the account name. This capability means that even if you rename the Administrator account, an attacker could launch a brute force attack by using the SID to log on.

#### Impact

Maintenance issues can arise under certain circumstances if you disable the Administrator account. For example, if the secure channel between a member computer and the domain controller fails in a domain environment for any reason and there is no other local Administrator account, you must restart in safe mode to fix the problem that broke the secure channel. If the current Administrator password does not meet the password requirements, you will not be able to re-enable the Administrator account after it is disabled. If this situation occurs, another member of the Administrators group must set the password on the Administrator account with the Local Users and Groups tool.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Accounts: Administrator account status
```

#### Default Value

Disabled

<a id="rec-2-3-1-2"></a>

### 2.3.1.2 (L1) Set 'Accounts: Block Microsoft accounts' to 'Users can't add or log on with Microsoft accounts' (Scored)

*PDF pages 119-120*

> **Derived for automation** (not CIS text): Accounts: Block Microsoft accounts = Users can't add or log on with Microsoft accounts; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System\NoConnectedUser

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting prevents users from adding new Microsoft accounts on this computer. If you select the "Users can't add Microsoft accounts" option, users will not be able to create new Microsoft accounts on this computer, switch a local account to a Microsoft account, or connect a domain account to a Microsoft account. This is the preferred option if you need to limit the use of Microsoft accounts in your enterprise. If you select the "Users can't add or log on with Microsoft accounts" option, existing Microsoft account users will not be able to log on to Windows. Selecting this option might make it impossible for an existing administrator on this computer to log on and manage the system. If you disable or do not configure this policy (recommended), users will be able to use Microsoft accounts with Windows.

The recommended state for this setting is: `Users can't add or log on with Microsoft` `accounts`.

#### Rationale

Organizations that want to effectively implement identity management policies and maintain firm control of what accounts are used to log onto their computers will probably want to block Microsoft accounts. Organizations may also need to block Microsoft accounts in order to meet the requirements of compliance standards that apply to their information systems.

#### Impact

Users will not be able to log onto the computer with their Microsoft account.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System\NoConnectedUser
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Users` `can't add or log on with Microsoft accounts`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Accounts: Block Microsoft accounts
```

#### Default Value

Not defined

#### References

1. CCE-35487-8

<a id="rec-2-3-1-3"></a>

### 2.3.1.3 (L1) Set 'Accounts: Guest account status' to 'Disabled' (Scored)

*PDF pages 121-122*

> **Derived for automation** (not CIS text): Accounts: Guest account status = Disabled

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines whether the Guest account is enabled or disabled. The Guest account allows unauthenticated network users to gain access to the system. Note that this setting will have no impact when applied to the domain controller organizational unit via group policy because domain controllers have no local account database. It can be configured at the domain level via group policy, similar to account lockout and password policy settings.

The recommended state for this setting is: `Disabled`.

#### Rationale

The default Guest account allows unauthenticated network users to log on as Guest with no password. These unauthorized users could access any resources that are accessible to the Guest account over the network. This capability means that any network shares with permissions that allow access to the Guest account, the Guests group, or the Everyone group will be accessible over the network, which could lead to the exposure or corruption of data.

#### Impact

All network users will need to authenticate before they can access shared resources. If you disable the Guest account and the Network Access: Sharing and Security Model option is set to Guest Only, network logons, such as those performed by the Microsoft Network Server (SMB Service), will fail. This policy setting should have little impact on most organizations because it is the default setting in Microsoft Windows 2000, Windows XP, and Windows Server™ 2003.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Accounts: Guest account status
```

#### Default Value

Disabled

#### References

1. CCE-33949-9

<a id="rec-2-3-1-4"></a>

### 2.3.1.4 (L1) Set 'Accounts: Limit local account use of blank passwords to console logon only' to 'Enabled' (Scored)

*PDF pages 123-124*

> **Derived for automation** (not CIS text): Accounts: Limit local account use of blank passwords to console logon only = Enabled; HKLM\System\CurrentControlSet\Control\Lsa\LimitBlankPasswordUse

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines whether local accounts that are not password protected can be used to log on from locations other than the physical computer console. If you enable this policy setting, local accounts that have blank passwords will not be able to log on to the network from remote client computers. Such accounts will only be able to log on at the keyboard of the computer.

The recommended state for this setting is: `Enabled`.

#### Rationale

Blank passwords are a serious threat to computer security and should be forbidden through both organizational policy and suitable technical measures. In fact, the default settings for Active Directory domains require complex passwords of at least seven characters. However, if users with the ability to create new accounts bypass your domain-based password policies, they could create accounts with blank passwords. For example, a user could build a stand-alone computer, create one or more accounts with blank passwords, and then join the computer to the domain. The local accounts with blank passwords would still function. Anyone who knows the name of one of these unprotected accounts could then use it to log on.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa\LimitBlankPasswordUse
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Accounts: Limit local account use of blank passwords to console logon only
```

#### Default Value

Enabled

#### References

1. CCE-37615-2

<a id="rec-2-3-1-5"></a>

### 2.3.1.5 (L1) Configure 'Accounts: Rename administrator account' (Scored)

*PDF pages 125-126*

> **Derived for automation** (not CIS text): Accounts: Rename administrator account =

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

The built-in local administrator account is a well-known account name that attackers will target. It is recommended to choose another name for this account, and to avoid names that denote administrative or elevated access accounts. Be sure to also change the default description for the local administrator (through the Computer Management console).

#### Rationale

The Administrator account exists on all computers that run the Windows 2000 or later operating systems. If you rename this account, it is slightly more difficult for unauthorized persons to guess this privileged user name and password combination. The built-in Administrator account cannot be locked out, regardless of how many times an attacker might use a bad password. This capability makes the Administrator account a popular target for brute force attacks thattempt to guess passwords. The value of this countermeasure is lessened because this account has a well-known SID, and there are third-party tools that allow authentication by using the SID rather than the account name. Therefore, even if you rename the Administrator account, an attacker could launch a brute force attack by using the SID to log on.

#### Impact

You will have to inform users who are authorized to use this account of the new account name. (The guidance for this setting assumes that the Administrator account was not disabled, which was recommended earlier in this chapter.)

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, configure the following UI path:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Accounts: Rename administrator account
```

#### Default Value

Administrator

<a id="rec-2-3-1-6"></a>

### 2.3.1.6 (L1) Configure 'Accounts: Rename guest account' (Scored)

*PDF pages 127-127*

> **Derived for automation** (not CIS text): Accounts: Rename guest account =

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

The built-in local guest account is another well-known name to attackers. It is recommended to rename this account to something that does not indicate its purpose. Even if you disable this account, which is recommended, ensure that you rename it for added security.

#### Rationale

The Guest account exists on all computers that run the Windows 2000 or later operating systems. If you rename this account. it is slightly more difficult for unauthorized persons to guess this privileged user name and password combination.

#### Impact

There should be little impact, because the Guest account is disabled by default.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, configure the following UI path:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Accounts: Rename guest account
```

#### Default Value

Guest

#### References

1. CCE-38027-9

## 2.3.2 Audit

This section contains recommendations related to auditing controls.

<a id="rec-2-3-2-1"></a>

### 2.3.2.1 (L1) Set 'Audit: Force audit policy subcategory settings (Windows Vista or later) to override audit policy category settings' to 'Enabled' (Scored)

*PDF pages 129-130*

> **Derived for automation** (not CIS text): Audit: Force audit policy subcategory settings (Windows Vista or later) to override audit policy category settings = Enabled; HKLM\System\CurrentControlSet\Control\Lsa\scenoapplylegacyauditpolicy

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows administrators to enable the more precise auditing capabilities present in Windows Vista. The Audit Policy settings available in Windows Server 2003 Active Directory do not yet contain settings for managing the new auditing subcategories. To properly apply the auditing policies prescribed in this baseline, the Audit: Force audit policy subcategory settings (Windows Vista or later) to override audit policy category settings setting needs to be configured to Enabled.

The recommended state for this setting is: `Enabled`.

#### Rationale

Prior to the introduction of auditing subcategories in Windows Vista, it was difficult to track events at a per-system or per-user level. The larger event categories created too many events and the key information that needed to be audited was difficult to find.

#### Impact

The individual audit policy subcategories that are available in Windows Vista are not exposed in the interface of Group Policy tools. Administrators can deploy a custom audit policy that applies detailed security auditing settings to Windows Vista-based client computers in a Windows Server 2003 domain or in a Windows 2000 domain. If after enabling this setting, you attempt to modify an auditing setting by using Group Policy, the Group Policy auditing setting will be ignored in favor of the custom policy setting. To modify auditing settings by using Group Policy, you must first disable this key. Important Be very cautious about audit settings that can generate a large volume of traffic. For example, if you enable either success or failure auditing for all of the Privilege Use subcategories, the high volume of audit events generated can make it difficult to find other types of entries in the Security log. Such a configuration could also have a significant impact on system performance.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa\scenoapplylegacyauditpolicy
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Audit: Force audit policy subcategory settings (Windows Vista or later) to override audit policy category settings
```

#### Default Value

Not defined

#### References

1. CCE-37850-5

<a id="rec-2-3-2-2"></a>

### 2.3.2.2 (L1) Set 'Audit: Shut down system immediately if unable to log security audits' to 'Disabled' (Scored)

*PDF pages 131-132*

> **Derived for automation** (not CIS text): Audit: Shut down system immediately if unable to log security audits = Disabled; HKLM\System\CurrentControlSet\Control\Lsa\crashonauditfail

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines whether the system shuts down if it is unable to log Security events. It is a requirement for Trusted Computer System Evaluation Criteria (TCSEC)-C2 and Common Criteria certification to prevent auditable events from occurring if the audit system is unable to log them. Microsoft has chosen to meet this requirement by halting the system and displaying a stop message if the auditing system experiences a failure. When this policy setting is enabled, the system will be shut down if a security audit cannot be logged for any reason. If the Audit: Shut down system immediately if unable to log security audits setting is enabled, unplanned system failures can occur. Therefore, this policy setting is configured to Not Defined for both of the environments that are discussed in this chapter.

The recommended state for this setting is: `Disabled`.

#### Rationale

If the computer is unable to record events to the Security log, critical evidence or important troubleshooting information may not be available for review after a security incident. Also, an attacker could potentially generate a large volume of Security log events to purposely force a computer shutdown.

#### Impact

If you enable this policy setting, the administrative burden can be significant, especially if you also configure the Retention method for the Security log to Do not overwrite events (clear log manually). This configuration causes a repudiation threat (a backup operator could deny that they backed up or restored data) to become a denial of service (DoS) vulnerability, because a server could be forced to shut down if it is overwhelmed with logon events and other security events that are written to the Security log. Also, because the shutdown is not graceful, it is possible that irreparable damage to the operating system, applications, or data could result. Although the NTFS file system guarantees its integrity when an ungraceful computer shutdown occurs, it cannot guarantee that every data file for every application will still be in a usable form when the computer restarts.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa\crashonauditfail
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Audit: Shut down system immediately if unable to log security audits
```

#### Default Value

Disabled

#### References

1. CCE-35907-5

## 2.3.3 DCOM

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 2.3.4 Devices

This section contains recommendations related to managing devices.

<a id="rec-2-3-4-1"></a>

### 2.3.4.1 (L1) Set 'Devices: Allowed to format and eject removable media' to 'Administrators' (Scored)

*PDF pages 133-134*

> **Derived for automation** (not CIS text): Devices: Allowed to format and eject removable media = Administrators; HKLM\Software\Microsoft\Windows NT\CurrentVersion\Winlogon\AllocateDASD

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines who is allowed to format and eject removable NTFS media. You can use this policy setting to prevent unauthorized users from removing data on one computer to access it on another computer on which they have local administrator privileges.

The recommended state for this setting is: `Administrators`.

#### Rationale

Users may be able to move data on removable disks to a different computer where they have administrative privileges. The user could then take ownership of any file, grant themselves full control, and view or modify any file. The fact that most removable storage devices will eject media by pressing a mechanical button diminishes the advantage of this policy setting.

#### Impact

None - this is the default value. Only Administrators will be able to format and eject removable NTFS media.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows NT\CurrentVersion\Winlogon\AllocateDASD
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Devices: Allowed to format and eject removable media
```

#### Default Value

Administrators

#### References

1. CCE-37701-0

<a id="rec-2-3-4-2"></a>

### 2.3.4.2 (L1) Set 'Devices: Prevent users from installing printer drivers' to 'Enabled' (Scored)

*PDF pages 135-136*

> **Derived for automation** (not CIS text): Devices: Prevent users from installing printer drivers = Enabled; HKLM\System\CurrentControlSet\Control\Print\Providers\LanMan Print Services\Servers\AddPrinterDrivers

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

It is feasible for a attacker to disguise a Trojan horse program as a printer driver. The program may appear to users as if they must use it to print, but such a program could unleash malicious code on your computer network. To reduce the possibility of such an event, only administrators should be allowed to install printer drivers. However, because laptops are mobile devices, laptop users may occasionally need to install a printer driver from a remote source to continue their work. Therefore, this policy setting should be disabled for laptop users, but always enabled for desktop users.

The recommended state for this setting is: `Enabled`.

#### Rationale

It may be appropriate in some organizations to allow users to install printer drivers on their own workstations. However, you should allow only Administrators, not users, to do so on servers, because printer driver installation on a server may unintentionally cause the computer to become less stable. A malicious user could install inappropriate printer drivers in a deliberate attempt to damage the computer, or a user might accidentally install malicious software that masquerades as a printer driver.

#### Impact

Only users with Administrative, Power User, or Server Operator privileges will be able to install printers on the servers. If this policy setting is enabled but the driver for a network printer already exists on the local computer, users can still add the network printer.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Print\Providers\LanMan Print Services\Servers\AddPrinterDrivers
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Devices: Prevent users from installing printer drivers
```

#### Default Value

Enabled

#### References

1. CCE-37942-0

## 2.3.5 Domain controller

This section contains recommendations related to domain controllers.

<a id="rec-2-3-5-1"></a>

### 2.3.5.1 (L1) Set 'Domain controller: Allow server operators to schedule tasks' to 'Disabled' (Scored)

*PDF pages 137-138*

> **Derived for automation** (not CIS text): Domain controller: Allow server operators to schedule tasks = Disabled; HKLM\System\CurrentControlSet\Control\Lsa\SubmitControl

#### Profile Applicability

  Level 1 - Domain Controller

#### Description

This policy setting determines whether members of the Server Operators group are allowed to submit jobs by means of the AT schedule facility. The impact of this policy setting configuration should be small for most organizations. Users, including those in the Server Operators group, will still be able to create jobs by means of the Task Scheduler Wizard, but those jobs will run in the context of the account with which the user authenticates when they set up the job. Note: An AT Service Account can be modified to select a different account rather than the LOCAL SYSTEM account. To change the account, open System Tools, click Scheduled Tasks, and then click Accessories folder. Then click AT Service Account on the Advanced menu.

The recommended state for this setting is: `Disabled`.

#### Rationale

If you enable this policy setting, jobs that are created by server operators by means of the AT service will execute in the context of the account that runs that service. By default, that is the local SYSTEM account. If you enable this policy setting, server operators could perform tasks that SYSTEM is able to do but that they would typically not be able to do, such as add their account to the local Administrators group.

#### Impact

The impact should be small for most organizations. Users (including those in the Server Operators group) will still be able to create jobs by means of the Task Scheduler Wizard. However, those jobs will run in the context of the account that the user authenticates with when setting up the job.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa\SubmitControl
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Domain controller: Allow server operators to schedule tasks
```

#### Default Value

Not defined

#### References

1. CCE-37848-9

<a id="rec-2-3-5-2"></a>

### 2.3.5.2 (L1) Set 'Domain controller: LDAP server signing requirements' to 'Require signing' (Scored)

*PDF pages 139-140*

> **Derived for automation** (not CIS text): Domain controller: LDAP server signing requirements = Require signing; HKLM\System\CurrentControlSet\Services\NTDS\Parameters\ldapserverintegrity

#### Profile Applicability

  Level 1 - Domain Controller

#### Description

This policy setting determines whether the Lightweight Directory Access Protocol (LDAP) server requires LDAP clients to negotiate data signing.

The recommended state for this setting is: `Require signing`.

#### Rationale

Unsigned network traffic is susceptible to man-in-the-middle attacks. In such attacks, an intruder captures packets between the server and the client, modifies them, and then forwards them to the client. Where LDAP servers are concerned, an attacker could cause a client to make decisions that are based on false records from the LDAP directory. To lower the risk of such an intrusion in an organization's network, you can implement strong physical security measures to protect the network infrastructure. Also, you could implement Internet Protocol security (IPsec) authentication header mode (AH), which performs mutual authentication and packet integrity for IP traffic to make all types of man-in-the-middle attacks extremely difficult.

#### Impact

Clients that do not support LDAP signing will be unable to run LDAP queries against the domain controllers. All Windows 2000-based computers in your organization that are managed from Windows Server 2003-based or Windows XP-based computers and that use Windows NT Challenge/Response (NTLM) authentication must have Windows 2000 Service Pack 3 (SP3) installed. Alternatively, these clients must have a registry change. For information about this registry change, see article 325465, Windows 2000 domain controllers require SP3 or later when using Windows Server 2003 administration tools, in the Microsoft Knowledge Base (http://go.microsoft.com/fwlink/?LinkId=100900). Also, some non-Microsoft operating systems do not support LDAP signing. If you enable this policy setting, client computers that use those operating systems may be unable to access domain resources.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\NTDS\Parameters\ldapserverintegrity
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Require` `signing`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Domain controller: LDAP server signing requirements
```

#### Default Value

Not defined

#### References

1. CCE-35904-2

<a id="rec-2-3-5-3"></a>

### 2.3.5.3 (L1) Set 'Domain controller: Refuse machine account password changes' to 'Disabled' (Scored)

*PDF pages 141-142*

> **Derived for automation** (not CIS text): Domain controller: Refuse machine account password changes = Disabled; HKLM\System\CurrentControlSet\Services\Netlogon\Parameters\RefusePasswordChange

#### Profile Applicability

  Level 1 - Domain Controller

#### Description

This security setting determines whether domain controllers will refuse requests from member computers to change computer account passwords. By default, member computers change their computer account passwords every 30 days. If enabled, the domain controller will refuse computer account password change requests. If it is enabled, this setting does not allow a domain controller to accept any changes to a computer account's password. Default: This policy is not defined, which means that the system treats it as Disabled.

The recommended state for this setting is: `Disabled`.

#### Rationale

If you enable this policy setting on all domain controllers in a domain, domain members will not be able to change their computer account passwords, and those passwords will be more susceptible to attack.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Netlogon\Parameters\RefusePasswordChange
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Domain controller: Refuse machine account password changes
```

#### Default Value

Not defined

#### References

1. CCE-36921-5

## 2.3.6 Domain member

This section contains recommendations related to domain membership.

<a id="rec-2-3-6-1"></a>

### 2.3.6.1 (L1) Set 'Domain member: Digitally encrypt or sign secure channel data (always)' to 'Enabled' (Scored)

*PDF pages 143-145*

> **Derived for automation** (not CIS text): Domain member: Digitally encrypt or sign secure channel data (always) = Enabled; HKLM\System\CurrentControlSet\Services\Netlogon\Parameters\requiresignorseal

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines whether all secure channel traffic that is initiated by the domain member must be signed or encrypted. If a system is set to always encrypt or sign secure channel data, it cannot establish a secure channel with a domain controller that is not capable of signing or encrypting all secure channel traffic, because all secure channel data must be signed and encrypted. Microsoft recommends to configure the Domain member: Digitally encrypt or sign secure channel data (always) setting to Enabled.

The recommended state for this setting is: `Enabled`.

#### Rationale

When a computer joins a domain, a computer account is created. After it joins the domain, the computer uses the password for that account to create a secure channel with the domain controller for its domain every time that it restarts. Requests that are sent on the secure channel are authenticated—and sensitive information such as passwords are encrypted—but the channel is not integrity-checked, and not all information is encrypted. If a computer is configured to always encrypt or sign secure channel data but the domain controller cannot sign or encrypt any portion of the secure channel data, the computer and domain controller cannot establish a secure channel. If the computer is configured to encrypt or sign secure channel data when possible, a secure channel can be established, but the level of encryption and signing is negotiated.

#### Impact

Digital encryption and signing of the secure channel is a good idea where it is supported. The secure channel protects domain credentials as they are sent to the domain controller. However, only Windows NT 4.0 with Service Pack 6a (SP6a) and subsequent versions of the Windows operating system support digital encryption and signing of the secure channel. Windows 98 Second Edition clients do not support it unless they have the Dsclient installed. Therefore, you cannot enable the Domain member: Digitally encrypt or sign secure channel data (always) setting on domain controllers that support Windows 98 clients as members of the domain. Potential impacts can include the following:

- The ability to create or delete trust relationships with clients running versions of Windows earlier than Windows NT 4.0 with SP6a will be disabled.

- Logons from clients running versions of Windows earlier than Windows NT 4.0 with SP6a will be disabled.

- The ability to authenticate other domains' users from a domain controller running a version of Windows earlier than Windows NT 4.0 with SP6a in a trusted domain will be disabled. You can enable this policy setting after you eliminate all Windows 9x clients from the domain and upgrade all Windows NT 4.0 servers and domain controllers from trusted/trusting domains to Windows NT 4.0 with SP6a. You can enable the other two policy settings, Domain member: Digitally encrypt secure channel data (when possible) and Domain member: Digitally encrypt sign channel data (when possible), on all computers in the domain that support them and clients running versions of Windows earlier than Windows NT 4.0 with SP6a and applications that run on these versions of Windows will not be affected. Digital encryption and signing of the secure channel is a good idea where it is supported. The secure channel protects domain credentials as they are sent to the domain controller. However, only Windows NT 4.0 with Service Pack 6a (SP6a) and subsequent versions of the Windows operating system support digital encryption and signing of the secure channel. Windows 98 Second Edition clients do not support it unless they have the Dsclient installed. Therefore, you cannot enable the Domain member: Digitally encrypt or sign secure channel data (always) setting on domain controllers that support Windows 98 clients as members of the domain. Potential impacts can include the following:

- The ability to create or delete trust relationships with clients running versions of Windows earlier than Windows NT 4.0 with SP6a will be disabled.

- Logons from clients running versions of Windows earlier than Windows NT 4.0 with SP6a will be disabled.

- The ability to authenticate other domains' users from a domain controller running a version of Windows earlier than Windows NT 4.0 with SP6a in a trusted domain will be disabled. You can enable this policy setting after you eliminate all Windows 9x clients from the domain and upgrade all Windows NT 4.0 servers and domain controllers from trusted/trusting domains to Windows NT 4.0 with SP6a. You can enable the other two policy settings, Domain member: Digitally encrypt secure channel data (when possible) and Domain member: Digitally encrypt sign channel data (when possible), on all computers in the domain that support them and clients running versions of Windows earlier than Windows NT 4.0 with SP6a and applications that run on these versions of Windows will not be affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Netlogon\Parameters\requiresignorseal
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Domain member: Digitally encrypt or sign secure channel data (always)
```

#### Default Value

Enabled

#### References

1. CCE-36142-8

<a id="rec-2-3-6-2"></a>

### 2.3.6.2 (L1) Set 'Domain member: Digitally encrypt secure channel data (when possible)' to 'Enabled' (Scored)

*PDF pages 146-147*

> **Derived for automation** (not CIS text): Domain member: Digitally encrypt secure channel data (when possible) = Enabled; HKLM\System\CurrentControlSet\Services\Netlogon\Parameters\sealsecurechannel

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines whether a domain member should attempt to negotiate encryption for all secure channel traffic that it initiates. If you enable this policy setting, the domain member will request encryption of all secure channel traffic. If you disable this policy setting, the domain member will be prevented from negotiating secure channel encryption. Microsoft recommends to configure the Domain member: Digitally encrypt secure channel data (when possible) setting to Enabled.

The recommended state for this setting is: `Enabled`.

#### Rationale

When a Windows Server 2003, Windows XP, Windows 2000, or Windows NT computer joins a domain, a computer account is created. After it joins the domain, the computer uses the password for that account to create a secure channel with the domain controller for its domain every time that it restarts. Requests that are sent on the secure channel are authenticated—and sensitive information such as passwords are encrypted—but the channel is not integrity-checked, and not all information is encrypted. If a computer is configured to always encrypt or sign secure channel data but the domain controller cannot sign or encrypt any portion of the secure channel data, the computer and domain controller cannot establish a secure channel. If the computer is configured to encrypt or sign secure channel data when possible, a secure channel can be established, but the level of encryption and signing is negotiated.

#### Impact

Digital encryption and signing of the secure channel is a good idea where it is supported. The secure channel protects domain credentials as they are sent to the domain controller. However, only Windows NT 4.0 Service Pack 6a (SP6a) and subsequent versions of the Windows operating system support digital encryption and signing of the secure channel. Windows 98 Second Edition clients do not support it unless they have the Dsclient installed. Therefore, you cannot enable the Domain member: Digitally encrypt or sign secure channel data (always) setting on domain controllers that support Windows 98 clients as members of the domain. Potential impacts can include the following:

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Netlogon\Parameters\sealsecurechannel
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Domain member: Digitally encrypt secure channel data (when possible)
```

#### Default Value

Enabled

#### References

1. CCE-37130-2

<a id="rec-2-3-6-3"></a>

### 2.3.6.3 (L1) Set 'Domain member: Digitally sign secure channel data (when possible)' to 'Enabled' (Scored)

*PDF pages 148-149*

> **Derived for automation** (not CIS text): Domain member: Digitally sign secure channel data (when possible) = Enabled; HKLM\System\CurrentControlSet\Services\Netlogon\Parameters\signsecurechannel

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines whether a domain member should attempt to negotiate whether all secure channel traffic that it initiates must be digitally signed. Digital signatures protect the traffic from being modified by anyone who captures the data as it traverses the network. Microsoft recommends to configure the Domain member: Digitally sign secure channel data (when possible) setting to Enabled.

The recommended state for this setting is: `Enabled`.

#### Rationale

When a computer joins a domain, a computer account is created. After it joins the domain, the computer uses the password for that account to create a secure channel with the domain controller for its domain every time that it restarts. Requests that are sent on the secure channel are authenticated—and sensitive information such as passwords are encrypted—but the channel is not integrity-checked, and not all information is encrypted. If a computer is configured to always encrypt or sign secure channel data but the domain controller cannot sign or encrypt any portion of the secure channel data, the computer and domain controller cannot establish a secure channel. If the computer is configured to encrypt or sign secure channel data when possible, a secure channel can be established, but the level of encryption and signing is negotiated.

#### Impact

Digital encryption and signing of the secure channel is a good idea where it is supported. The secure channel protects domain credentials as they are sent to the domain controller. However, only Windows NT 4.0 with Service Pack 6a (SP6a) and subsequent versions of the Windows operating system support digital encryption and signing of the secure channel. Windows 98 Second Edition clients do not support it unless they have the Dsclient installed. Therefore, you cannot enable the Domain member: Digitally encrypt or sign secure channel data (always) setting on domain controllers that support Windows 98 clients as members of the domain. Potential impacts can include the following:

- The ability to create or delete trust relationships with clients running versions of Windows earlier than Windows NT 4.0 with SP6a will be disabled.

- Logons from clients running versions of Windows earlier than Windows NT 4.0 with SP6a will be disabled.

- The ability to authenticate other domains' users from a domain controller running a version of Windows earlier than Windows NT 4.0 with SP6a in a trusted domain will be disabled. You can enable this policy setting after you eliminate all Windows 9x clients from the domain and upgrade all Windows NT 4.0 servers and domain controllers from trusted/trusting domains to Windows NT 4.0 with SP6a. You can enable the other two policy settings, Domain member: Digitally encrypt secure channel data (when possible) and Domain member: Digitally encrypt sign channel data (when possible), on all computers in the domain that support them and clients running versions of Windows earlier than Windows NT 4.0 with SP6a and applications that run on these versions of Windows will not be affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Netlogon\Parameters\signsecurechannel
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Domain member: Digitally sign secure channel data (when possible)
```

#### Default Value

Enabled

#### References

1. CCE-37222-7

<a id="rec-2-3-6-4"></a>

### 2.3.6.4 (L1) Set 'Domain member: Disable machine account password changes' to 'Disabled' (Scored)

*PDF pages 150-151*

> **Derived for automation** (not CIS text): Domain member: Disable machine account password changes = Disabled; HKLM\System\CurrentControlSet\Services\Netlogon\Parameters\disablepasswordchange

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines whether a domain member can periodically change its computer account password. If you enable this policy setting, the domain member will be prevented from changing its computer account password. If you disable this policy setting, the domain member can change its computer account password as specified by the Domain Member: Maximum machine account password age setting, which by default is every 30 days. Computers that cannot automatically change their account passwords are potentially vulnerable, because an attacker might be able to determine the password for the system's domain account.

The recommended state for this setting is: `Disabled`.

#### Rationale

The default configuration for Windows Server 2003based computers that belong to a domain is that they are automatically required to change the passwords for their accounts every 30 days. If you disable this policy setting, computers that run Windows Server 2003 will retain the same passwords as their computer accounts. Computers that are no longer able to automatically change their account password are at risk from an attacker who could determine the password for the computer's domain account.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Netlogon\Parameters\disablepasswordchange
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Domain member: Disable machine account password changes
```

#### Default Value

Disabled

#### References

1. CCE-37508-9

<a id="rec-2-3-6-5"></a>

### 2.3.6.5 (L1) Set 'Domain member: Maximum machine account password age' to 30 or fewer days, but not 0 (Scored)

*PDF pages 152-153*

> **Derived for automation** (not CIS text): Domain member: Maximum machine account password age = to 30 or fewer days, but not 0

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines the maximum allowable age for a computer account password. By default, domain members automatically change their domain passwords every 30 days. If you increase this interval significantly so that the computers no longer change their passwords, an attacker would have more time to undertake a brute force attack against one of the computer accounts.

The recommended state for this setting is: `30 or fewer days, but not 0`.

**Note:** A value of `0` does not conform to the benchmark as it disables maximum password age.

#### Rationale

In Active Directory-based domains, each computer has an account and password just like every user. By default, the domain members automatically change their domain password every 30 days. If you increase this interval significantly, or set it to 0 so that the computers no longer change their passwords, an attacker will have more time to undertake a brute force attack to guess the password of one or more computer accounts.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `30 or` `fewer days, but not 0`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Domain member: Maximum machine account password age
```

#### Default Value

30 days

#### References

1. CCE-37431-4

<a id="rec-2-3-6-6"></a>

### 2.3.6.6 (L1) Set 'Domain member: Require strong (Windows 2000 or later) session key' to 'Enabled' (Scored)

*PDF pages 154-155*

> **Derived for automation** (not CIS text): Domain member: Require strong (Windows 2000 or later) session key = Enabled; HKLM\System\CurrentControlSet\Services\Netlogon\Parameters\requirestrongkey

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

When this policy setting is enabled, a secure channel can only be established with domain controllers that are capable of encrypting secure channel data with a strong (128-bit) session key. To enable this policy setting, all domain controllers in the domain must be able to encrypt secure channel data with a strong key, which means all domain controllers must be running Microsoft Windows 2000 or later. If communication to non-Windows 2000based domains is required, it is recommended that you disable this policy setting.

The recommended state for this setting is: `Enabled`.

#### Rationale

Session keys that are used to establish secure channel communications between domain controllers and member computers are much stronger in Windows 2000 than they were in previous Microsoft operating systems. Whenever possible, you should take advantage of these stronger session keys to help protect secure channel communications from attacks thattempt to hijack network sessions and eavesdropping. (Eavesdropping is a form of hacking in which network data is read or altered in transit. The data can be modified to hide or change the sender, or be redirected.)

#### Impact

Computers that have this policy setting enabled will not be able to join Windows NT 4.0 domains, and trusts between Active Directory domains and Windows NT-style domains may not work properly. Also, computers that do not support this policy setting will not be able to join domains in which the domain controllers have this policy setting enabled.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Netlogon\Parameters\requirestrongkey
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Domain member: Require strong (Windows 2000 or later) session key
```

#### Default Value

Disabled

#### References

1. CCE-37614-5

## 2.3.7 Interactive logon

This section contains recommendations related to interactive logons.

<a id="rec-2-3-7-1"></a>

### 2.3.7.1 (L1) Set 'Interactive logon: Do not display last user name' to 'Enabled' (Scored)

*PDF pages 156-157*

> **Derived for automation** (not CIS text): Interactive logon: Do not display last user name = Enabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System\DontDisplayLastUserName

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines whether the account name of the last user to log on to the client computers in your organization will be displayed in each computer's respective Windows logon screen. Enable this policy setting to prevent intruders from collecting account names visually from the screens of desktop or laptop computers in your organization.

The recommended state for this setting is: `Enabled`.

#### Rationale

An attacker with access to the console (for example, someone with physical access or someone who is able to connect to the server through Terminal Services) could view the name of the last user who logged on to the server. The attacker could then try to guess the password, use a dictionary, or use a brute-force attack to try and log on.

#### Impact

Users will not see their user name or domain name when unlocking their computer, they will have to enter that information.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System\DontDisplayLastUserName
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Interactive logon: Do not display last user name
```

#### Default Value

Disabled

#### References

1. CCE-36056-0

<a id="rec-2-3-7-2"></a>

### 2.3.7.2 (L1) Set 'Interactive logon: Do not require CTRL+ALT+DEL' to 'Disabled' (Scored)

*PDF pages 158-159*

> **Derived for automation** (not CIS text): Interactive logon: Do not require CTRL+ALT+DEL = Disabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System\DisableCAD

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines whether users must press CTRL+ALT+DEL before they log on. If you enable this policy setting, users can log on without this key combination. If you disable this policy setting, users must press CTRL+ALT+DEL before they log on to Windows unless they use a smart card for Windows logon. A smart card is a tamper-proof device that stores security information.

The recommended state for this setting is: `Disabled`.

#### Rationale

Microsoft developed this feature to make it easier for users with certain types of physical impairments to log on to computers that run Windows. If users are not required to press CTRL+ALT+DEL, they are susceptible to attacks thattempt to intercept their passwords. If CTRL+ALT+DEL is required before logon, user passwords are communicated by means of a trusted path. An attacker could install a Trojan horse program that looks like the standard Windows logon dialog box and capture the user's password. The attacker would then be able to log on to the compromised account with whatever level of privilege that user has.

#### Impact

Unless they use a smart card to log on, users will have to simultaneously press three keys before the logon dialog box will display.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System\DisableCAD
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Interactive logon: Do not require CTRL+ALT+DEL
```

#### Default Value

Disabled

#### References

1. CCE-37637-6

<a id="rec-2-3-7-3"></a>

### 2.3.7.3 (L1) Set 'Interactive logon: Machine inactivity limit' to '900 or fewer second(s), but not 0' (Scored)

*PDF pages 160-161*

> **Derived for automation** (not CIS text): Interactive logon: Machine inactivity limit = 900 or fewer second(s), but not 0; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System\InactivityTimeoutSecs

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

Windows notices inactivity of a logon session, and if the amount of inactive time exceeds the inactivity limit, then the screen saver will run, locking the session.

The recommended state for this setting is: `900 or fewer second(s), but not 0`.

**Note:** A value of `0` does not conform to the benchmark as it disables the machine inactivity limit.

#### Rationale

If a user forgets to lock their computer when they walk away it's possible that a passerby will hijack it.

#### Impact

The screen saver will automatically activate when the computer has been unattended for the amount of time specified. The impact should be minimal since the screen saver is enabled by default.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System\InactivityTimeoutSecs
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `900 or` `fewer seconds, but not 0`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Interactive logon: Machine inactivity limit
```

#### Default Value

Not defined

#### References

1. CCE-38235-8

<a id="rec-2-3-7-4"></a>

### 2.3.7.4 (L1) Configure 'Interactive logon: Message text for users attempting to log on' (Scored)

*PDF pages 162-163*

> **Derived for automation** (not CIS text): Interactive logon: Message text for users attempting to log on =; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System\LegalNoticeText

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting specifies a text message that displays to users when they log on. Configure this setting in a manner that is consistent with the security and operational requirements of your organization.

#### Rationale

Displaying a warning message before logon may help prevent an attack by warning the attacker about the consequences of their misconduct before it happens. It may also help to reinforce corporate policy by notifying employees of the appropriate policy during the logon process. This text is often used for legal reasons—for example, to warn users about the ramifications of misusing company information or to warn them that their actions may be audited. **Note:** Any warning that you display should first be approved by your organization's legal and human resources representatives.

#### Impact

Users will see a message in a dialog box before they can log on to the server console. Note Windows Vista and Windows XP Professional support logon banners that can exceed 512 characters in length and that can also contain carriage-return line-feed sequences. However, Windows 2000-based clients cannot interpret and display these messages. You must use a Windows 2000-based computer to create a logon message policy that applies to Windows 2000-based computers. If you inadvertently create a logon message policy on a Windows Vista-based or Windows XP Professional-based computer and you discover that it does not display properly on Windows 2000-based computers, do the following: Change the setting to Not Defined, and then change the setting to the desired value by using a Windows 2000-based computer. Important If you do not reconfigure this setting to Not Defined before reconfiguring the setting using a Windows 2000-based computer, the changes will not take effect properly.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System\LegalNoticeText
```

#### Remediation

To establish the recommended configuration via GP, configure the following UI path to a value that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Interactive logon: Message text for users attempting to log on
```

#### Default Value

Not defined

#### References

1. CCE-37226-8

<a id="rec-2-3-7-5"></a>

### 2.3.7.5 (L1) Configure 'Interactive logon: Message title for users attempting to log on' (Scored)

*PDF pages 164-165*

> **Derived for automation** (not CIS text): Interactive logon: Message title for users attempting to log on =; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System\LegalNoticeCaption

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting specifies the text displayed in the title bar of the window that users see when they log on to the system. Configure this setting in a manner that is consistent with the security and operational requirements of your organization.

#### Rationale

Displaying a warning message before logon may help prevent an attack by warning the attacker about the consequences of their misconduct before it happens. It may also help to reinforce corporate policy by notifying employees of the appropriate policy during the logon process.

#### Impact

Users will see a message in a dialog box before they can log on to the server console. Note Windows Vista and Windows XP Professional support logon banners that can exceed 512 characters in length and that can also contain carriage-return line-feed sequences. However, Windows 2000-based clients cannot interpret and display these messages. You must use a Windows 2000-based computer to create a logon message policy that applies to Windows 2000-based computers. If you inadvertently create a logon message policy on a Windows Vista-based or Windows XP Professional-based computer and you discover that it does not display properly on Windows 2000-based computers, do the following: Change the setting to Not Defined, and then change the setting to the desired value by using a Windows 2000-based computer. Important If you do not reconfigure this setting to Not Defined before reconfiguring the setting using a Windows 2000-based computer, the changes will not take effect properly.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System\LegalNoticeCaption
```

#### Remediation

To establish the recommended configuration via GP, configure the following UI path to a value that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Interactive logon: Message title for users attempting to log on
```

#### Default Value

Not defined

#### References

1. CCE-37512-1

<a id="rec-2-3-7-6"></a>

### 2.3.7.6 (L1) Set 'Interactive logon: Number of previous logons to cache (in case domain controller is not available)' to '4 or fewer logon(s)' (Scored)

*PDF pages 166-167*

> **Derived for automation** (not CIS text): Interactive logon: Number of previous logons to cache (in case domain controller is not available) = 4 or fewer logon(s); HKLM\Software\Microsoft\Windows NT\CurrentVersion\Winlogon\cachedlogonscount

#### Profile Applicability

  Level 1 - Member Server

#### Description

This policy setting determines whether a user can log on to a Windows domain using cached account information. Logon information for domain accounts can be cached locally to allow users to log on even if a domain controller cannot be contacted. This policy setting determines the number of unique users for whom logon information is cached locally. If this value is set to 0, the logon cache feature is disabled. An attacker who is able to access the file system of the server could locate this cached information and use a brute force attack to determine user passwords.

The recommended state for this setting is: `4 or fewer logon(s)`.

#### Rationale

The number that is assigned to this policy setting indicates the number of users whose logon information the servers will cache locally. If the number is set to 10, then the server caches logon information for 10 users. When an eleventh user logs on to the computer, the server overwrites the oldest cached logon session. Users who access the server console will have their logon credentials cached on that server. An attacker who is able to access the file system of the server could locate this cached information and use a brute force attack to attempt to determine user passwords. To mitigate this type of attack, Windows encrypts the information and obscures its physical location.

#### Impact

Users will be unable to log on to any computers if there is no domain controller available to authenticate them. Organizations may want to configure this value to 2 for end-user computers, especially for mobile users. A configuration value of 2 means that the user's logon information will still be in the cache, even if a member of the IT department has recently logged on to their computer to perform system maintenance. This method allows users to log on to their computers when they are not connected to the organization's network.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows NT\CurrentVersion\Winlogon\cachedlogonscount
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `4 or` `fewer logon(s)`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Interactive logon: Number of previous logons to cache (in case domain controller is not available)
```

#### Default Value

10 logons

#### References

1. CCE-37439-7

<a id="rec-2-3-7-7"></a>

### 2.3.7.7 (L1) Set 'Interactive logon: Prompt user to change password before expiration' to 'between 5 and 14 days' (Scored)

*PDF pages 168-169*

> **Derived for automation** (not CIS text): Interactive logon: Prompt user to change password before expiration = between 5 and 14 days; HKLM\Software\Microsoft\Windows NT\CurrentVersion\Winlogon\passwordexpirywarning

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines how far in advance users are warned that their password will expire. It is recommended that you configure this policy setting to at least 5 days but no more than 14 days to sufficiently warn users when their passwords will expire.

The recommended state for this setting is `between 5 and 14 days.`

#### Rationale

It is recommended that user passwords be configured to expire periodically. Users will need to be warned that their passwords are going to expire, or they may inadvertently be locked out of the computer when their passwords expire. This condition could lead to confusion for users who access the network locally, or make it impossible for users to access your organization's network through dial-up or virtual private network (VPN) connections.

#### Impact

Users will see a dialog box prompt to change their password each time that they log on to the domain when their password is configured to expire between 5 and 14 days.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows NT\CurrentVersion\Winlogon\passwordexpirywarning
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `between 5` `and 14 days`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Interactive logon: Prompt user to change password before expiration
```

#### Default Value

14 days

#### References

1. CCE-37622-8

<a id="rec-2-3-7-8"></a>

### 2.3.7.8 (L1) Set 'Interactive logon: Require Domain Controller Authentication to unlock workstation' to 'Enabled' (Scored)

*PDF pages 170-171*

> **Derived for automation** (not CIS text): Interactive logon: Require Domain Controller Authentication to unlock workstation = Enabled; HKLM\Software\Microsoft\Windows NT\CurrentVersion\Winlogon:ForceUnlockLogon

#### Profile Applicability

  Level 1 - Member Server

#### Description

Logon information is required to unlock a locked computer. For domain accounts, the Interactive logon: Require Domain Controller authentication to unlock workstation setting determines whether it is necessary to contact a domain controller to unlock a computer. If you enable this setting, a domain controller must authenticate the domain account that is being used to unlock the computer. If you disable this setting, logon information confirmation with a domain controller is not required for a user to unlock the computer. However, if you configure the Interactive logon: Number of previous logons to cache (in case domain controller is not available) setting to a value that is greater than zero, then the user's cached credentials will be used to unlock the computer.

The recommended state for this setting is: `Enabled`.

#### Rationale

By default, the computer caches in memory the credentials of any users who are authenticated locally. The computer uses these cached credentials to authenticate anyone who attempts to unlock the console. When cached credentials are used, any changes that have recently been made to the account—such as user rights assignments, account lockout, or the account being disabled—are not considered or applied after the account is authenticated. User privileges are not updated, and (more importantly) disabled accounts are still able to unlock the console of the computer.

#### Impact

When the console on a computer is locked, either by a user or automatically by a screen saver time-out, the console can only be unlocked if the user is able to re-authenticate to the domain controller. If no domain controller is available, then users cannot unlock their workstations. If you configure the Interactive logon: Number of previous logons to cache (in case domain controller is not available) setting to 0, users whose domain controllers are unavailable (such as mobile or remote users) will not be able to log on.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows NT\CurrentVersion\Winlogon:ForceUnlockLogon
```

#### Remediation

To implement the recommended configuration via GP, set the following UI path to `Enabled:`

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Interactive logon: Require Domain Controller Authentication to unlock workstation
```

#### Default Value

Not Configured

<a id="rec-2-3-7-9"></a>

### 2.3.7.9 (L1) Set 'Interactive logon: Smart card removal behavior' to 'Lock Workstation' (Scored)

*PDF pages 172-173*

> **Derived for automation** (not CIS text): Interactive logon: Smart card removal behavior = Lock Workstation; HKLM\Software\Microsoft\Windows NT\CurrentVersion\Winlogon\scremoveoption

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines what happens when the smart card for a logged-on user is removed from the smart card reader.

The recommended state for this setting is: `Lock Workstation`.  Configuring this setting to `Force Logoff` or `Disconnect if a Remote Desktop Services session` also conforms with the benchmark.

#### Rationale

Users sometimes forget to lock their workstations when they are away from them, allowing the possibility for malicious users to access their computers. If smart cards are used for authentication, the computer should automatically lock itself when the card is removed to ensure that only the user with the smart card is accessing resources using those credentials.

#### Impact

If you select Force Logoff, users will have to re-insert their smart cards and re-enter their PINs when they return to their workstations. Enforcing this setting on computers used by people who must log onto multiple computers in order to perform their duties could be frustating and lower productivity. For example, if network administrators are limited to a single account but need to log into several computers simultaneously in order to effectively manage the network enforcing this setting will limit them to logging onto one computer at a time. For these reasons it is recommended that this setting only be enforced on workstations used for purposes commonly associated with typical users such as document creation and email.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed, noting that values of `Force Logoff` or `Disconnect if a Remote Desktop` `Services session` are also acceptable settings. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows NT\CurrentVersion\Winlogon\scremoveoption
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Lock` `Workstation` (or, if applicable for your environment, `Force Logoff` or `Disconnect if a` `Remote Desktop Services session`):

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Interactive logon: Smart card removal behavior
```

#### Default Value

No Action

#### References

1. CCE-38333-1

## 2.3.8 Microsoft network client

This section contains recommendations related to configuring the Microsoft network client.

<a id="rec-2-3-8-1"></a>

### 2.3.8.1 (L1) Set 'Microsoft network client: Digitally sign communications (always)' to 'Enabled' (Scored)

*PDF pages 174-175*

> **Derived for automation** (not CIS text): Microsoft network client: Digitally sign communications (always) = Enabled; HKLM\System\CurrentControlSet\Services\LanmanWorkstation\Parameters\RequireSecuritySignature

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines whether packet signing is required by the SMB client component. If you enable this policy setting, the Microsoft network client computer cannot communicate with a Microsoft network server unless that server agrees to sign SMB packets. In mixed environments with legacy client computers, set this option to Disabled because these computers will not be able to authenticate or gain access to domain controllers. However, you can use this policy setting in Windows 2000 or later environments. Note When Windows Vistabased computers have this policy setting enabled and they connect to file or print shares on remote servers, it is important that the setting is synchronized with its companion setting, Microsoft network server: Digitally sign communications (always), on those servers. For more information about these settings, see the "Microsoft network client and server: Digitally sign communications (four related settings)" section in Chapter 5 of the Threats and Countermeasures guide.

The recommended state for this setting is: `Enabled`.

#### Rationale

Session hijacking uses tools that allow attackers who have access to the same network as the client or server to interrupt, end, or steal a session in progress. Attackers can potentially intercept and modify unsigned SMB packets and then modify the traffic and forward it so that the server might perform undesirable actions. Alternatively, the attacker could pose as the server or client after legitimate authentication and gain unauthorized access to data. SMB is the resource sharing protocol that is supported by many Windows operating systems. It is the basis of NetBIOS and many other protocols. SMB signatures authenticate both users and the servers that host the data. If either side fails the authentication process, data transmission will not take place.

#### Impact

The Windows 2000 Server, Windows 2000 Professional, Windows Server 2003, Windows XP Professional and Windows Vista implementations of the SMB file and print sharing protocol support mutual authentication, which prevents session hijacking attacks and supports message authentication to prevent man-in-the-middle attacks. SMB signing provides this authentication by placing a digital signature into each SMB, which is then verified by both the client and the server. Implementation of SMB signing may negatively affect performance, because each packet needs to be signed and verified. If these settings are enabled on a server that is performing multiple roles, such as a small business server that is serving as a domain controller, file server, print server, and application server performance may be substantially slowed. Additionally, if you configure computers to ignore all unsigned SMB communications, older applications and operating systems will not be able to connect. However, if you completely disable all SMB signing, computers will be vulnerable to session hijacking attacks. When SMB signing policies are enabled on domain controllers running Windows Server 2003 and member computers running Windows Vista SP1 or Windows Server 2008 group policy processing will fail. A hotfix is available from Microsoft that resolves this issue; see Microsoft Knowledgebase Article 950876 for more details: http://support.microsoft.com/default.aspx/kb/950876/.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\LanmanWorkstation\Parameters\RequireSecuritySignature
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Microsoft network client: Digitally sign communications (always)
```

#### Default Value

Disabled

#### References

1. CCE-36325-9

<a id="rec-2-3-8-2"></a>

### 2.3.8.2 (L1) Set 'Microsoft network client: Digitally sign communications (if server agrees)' to 'Enabled' (Scored)

*PDF pages 176-177*

> **Derived for automation** (not CIS text): Microsoft network client: Digitally sign communications (if server agrees) = Enabled; HKLM\System\CurrentControlSet\Services\LanmanWorkstation\Parameters\EnableSecuritySignature

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines whether the SMB client will attempt to negotiate SMB packet signing. The implementation of digital signing in Windowsbased networks helps to prevent sessions from being hijacked. If you enable this policy setting, the Microsoft network client will use signing only if the server with which it communicates accepts digitally signed communication.

**Note:** Enabling this policy setting on SMB clients on your network makes them fully effective for packet signing with all clients and servers in your environment.

The recommended state for this setting is: `Enabled`.

#### Rationale

Session hijacking uses tools that allow attackers who have access to the same network as the client or server to interrupt, end, or steal a session in progress. Attackers can potentially intercept and modify unsigned SMB packets and then modify the traffic and forward it so that the server might perform undesirable actions. Alternatively, the attacker could pose as the server or client after legitimate authentication and gain unauthorized access to data. SMB is the resource sharing protocol that is supported by many Windows operating systems. It is the basis of NetBIOS and many other protocols. SMB signatures authenticate both users and the servers that host the data. If either side fails the authentication process, data transmission will not take place.

#### Impact

The Windows 2000 Server, Windows 2000 Professional, Windows Server 2003, Windows XP Professional and Windows Vista implementations of the SMB file and print sharing protocol support mutual authentication, which prevents session hijacking attacks and supports message authentication to prevent man-in-the-middle attacks. SMB signing provides this authentication by placing a digital signature into each SMB, which is then verified by both the client and the server. Implementation of SMB signing may negatively affect performance, because each packet needs to be signed and verified. If these settings are enabled on a server that is performing multiple roles, such as a small business server that is serving as a domain controller, file server, print server, and application server performance may be substantially slowed. Additionally, if you configure computers to ignore all unsigned SMB communications, older applications and operating systems will not be able to connect. However, if you completely disable all SMB signing, computers will be vulnerable to session hijacking attacks. When SMB signing policies are enabled on domain controllers running Windows Server 2003 and member computers running Windows Vista SP1 or Windows Server 2008 group policy processing will fail. A hotfix is available from Microsoft that resolves this issue; see Microsoft Knowledgebase Article 950876 for more details: http://support.microsoft.com/default.aspx/kb/950876/.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\LanmanWorkstation\Parameters\EnableSecuritySignature
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Microsoft network client: Digitally sign communications (if server agrees)
```

#### Default Value

Enabled

#### References

1. CCE-36269-9

<a id="rec-2-3-8-3"></a>

### 2.3.8.3 (L1) Set 'Microsoft network client: Send unencrypted password to third-party SMB servers' to 'Disabled' (Scored)

*PDF pages 178-179*

> **Derived for automation** (not CIS text): Microsoft network client: Send unencrypted password to third-party SMB servers = Disabled; HKLM\System\CurrentControlSet\Services\LanmanWorkstation\Parameters\EnablePlainTextPassword

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

Disable this policy setting to prevent the SMB redirector from sending plaintext passwords during authentication to third-party SMB servers that do not support password encryption. It is recommended that you disable this policy setting unless there is a strong business case to enable it. If this policy setting is enabled, unencrypted passwords will be allowed across the network.

The recommended state for this setting is: `Disabled`.

#### Rationale

If you enable this policy setting, the server can transmit passwords in plaintext across the network to other computers that offer SMB services. These other computers may not use any of the SMB security mechanisms that are included with Windows Server 2003.

#### Impact

Some very old applications and operating systems such as MS-DOS, Windows for Workgroups 3.11, and Windows 95a may not be able to communicate with the servers in your organization by means of the SMB protocol.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\LanmanWorkstation\Parameters\EnablePlainTextPassword
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Microsoft network client: Send unencrypted password to third-party SMB servers
```

#### Default Value

Disabled

#### References

1. CCE-37863-8

## 2.3.9 Microsoft network server

This section contains recommendations related to configuring the Microsoft network server.

<a id="rec-2-3-9-1"></a>

### 2.3.9.1 (L1) Set 'Microsoft network server: Amount of idle time required before suspending session' to '15 or fewer minute(s), but not 0' (Scored)

*PDF pages 180-181*

> **Derived for automation** (not CIS text): Microsoft network server: Amount of idle time required before suspending session = 15 or fewer minute(s), but not 0; HKLM\System\CurrentControlSet\Services\LanManServer\Parameters\autodisconnect

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to specify the amount of continuous idle time that must pass in an SMB session before the session is suspended because of inactivity. Administrators can use this policy setting to control when a computer suspends an inactive SMB session. If client activity resumes, the session is automatically reestablished. A value of 0 appears to allow sessions to persist indefinitely. The maximum value is 99999, which is over 69 days; in effect, this value disables the setting.

The recommended state for this setting is: `15 or fewer minute(s), but not 0`.

#### Rationale

Each SMB session consumes server resources, and numerous null sessions will slow the server or possibly cause it to fail. An attacker could repeatedly establish SMB sessions until the server's SMB services become slow or unresponsive.

#### Impact

There will be little impact because SMB sessions will be re-established automatically if the client resumes activity.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\LanManServer\Parameters\autodisconnect
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `15 or` `fewer minute(s), but not 0`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Microsoft network server: Amount of idle time required before suspending session
```

#### Default Value

15 minutes

#### References

1. CCE-38046-9

<a id="rec-2-3-9-2"></a>

### 2.3.9.2 (L1) Set 'Microsoft network server: Digitally sign communications (always)' to 'Enabled' (Scored)

*PDF pages 182-183*

> **Derived for automation** (not CIS text): Microsoft network server: Digitally sign communications (always) = Enabled; HKLM\System\CurrentControlSet\Services\LanManServer\Parameters\requiresecuritysignature

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines if the server side SMB service is required to perform SMB packet signing. Enable this policy setting in a mixed environment to prevent downstream clients from using the workstation as a network server.

The recommended state for this setting is: `Enabled`.

#### Rationale

Session hijacking uses tools that allow attackers who have access to the same network as the client or server to interrupt, end, or steal a session in progress. Attackers can potentially intercept and modify unsigned SMB packets and then modify the traffic and forward it so that the server might perform undesirable actions. Alternatively, the attacker could pose as the server or client after legitimate authentication and gain unauthorized access to data. SMB is the resource sharing protocol that is supported by many Windows operating systems. It is the basis of NetBIOS and many other protocols. SMB signatures authenticate both users and the servers that host the data. If either side fails the authentication process, data transmission will not take place.

#### Impact

The Windows 2000 Server, Windows 2000 Professional, Windows Server 2003, Windows XP Professional and Windows Vista implementations of the SMB file and print sharing protocol support mutual authentication, which prevents session hijacking attacks and supports message authentication to prevent man-in-the-middle attacks. SMB signing provides this authentication by placing a digital signature into each SMB, which is then verified by both the client and the server. Implementation of SMB signing may negatively affect performance, because each packet needs to be signed and verified. If these settings are enabled on a server that is performing multiple roles, such as a small business server that is serving as a domain controller, file server, print server, and application server performance may be substantially slowed. Additionally, if you configure computers to ignore all unsigned SMB communications, older applications and operating systems will not be able to connect. However, if you completely disable all SMB signing, computers will be vulnerable to session hijacking attacks. When SMB signing policies are enabled on domain controllers running Windows Server 2003 and member computers running Windows Vista SP1 or Windows Server 2008 group policy processing will fail. A hotfix is available from Microsoft that resolves this issue; see Microsoft Knowledgebase Article 950876 for more details: http://support.microsoft.com/default.aspx/kb/950876/.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\LanManServer\Parameters\requiresecuritysignature
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Microsoft network server: Digitally sign communications (always)
```

#### Default Value

Disabled

#### References

1. CCE-37864-6

<a id="rec-2-3-9-3"></a>

### 2.3.9.3 (L1) Set 'Microsoft network server: Digitally sign communications (if client agrees)' to 'Enabled' (Scored)

*PDF pages 184-185*

> **Derived for automation** (not CIS text): Microsoft network server: Digitally sign communications (if client agrees) = Enabled; HKLM\System\CurrentControlSet\Services\LanManServer\Parameters\enablesecuritysignature

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines if the server side SMB service is able to sign SMB packets if it is requested to do so by a client that attempts to establish a connection. If no signing request comes from the client, a connection will be allowed without a signature if the Microsoft network server: Digitally sign communications (always) setting is not enabled. **Note:** Enable this policy setting on SMB clients on your network to make them fully effective for packet signing with all clients and servers in your environment.

The recommended state for this setting is: `Enabled`.

#### Rationale

Session hijacking uses tools that allow attackers who have access to the same network as the client or server to interrupt, end, or steal a session in progress. Attackers can potentially intercept and modify unsigned SMB packets and then modify the traffic and forward it so that the server might perform undesirable actions. Alternatively, the attacker could pose as the server or client after legitimate authentication and gain unauthorized access to data. SMB is the resource sharing protocol that is supported by many Windows operating systems. It is the basis of NetBIOS and many other protocols. SMB signatures authenticate both users and the servers that host the data. If either side fails the authentication process, data transmission will not take place.

#### Impact

The Windows 2000 Server, Windows 2000 Professional, Windows Server 2003, Windows XP Professional and Windows Vista implementations of the SMB file and print sharing protocol support mutual authentication, which prevents session hijacking attacks and supports message authentication to prevent man-in-the-middle attacks. SMB signing provides this authentication by placing a digital signature into each SMB, which is then verified by both the client and the server. Implementation of SMB signing may negatively affect performance, because each packet needs to be signed and verified. If these settings are enabled on a server that is performing multiple roles, such as a small business server that is serving as a domain controller, file server, print server, and application server performance may be substantially slowed. Additionally, if you configure computers to ignore all unsigned SMB communications, older applications and operating systems will not be able to connect. However, if you completely disable all SMB signing, computers will be vulnerable to session hijacking attacks. When SMB signing policies are enabled on domain controllers running Windows Server 2003 and member computers running Windows Vista SP1 or Windows Server 2008 group policy processing will fail. A hotfix is available from Microsoft that resolves this issue; see Microsoft Knowledgebase Article 950876 for more details: http://support.microsoft.com/default.aspx/kb/950876/.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\LanManServer\Parameters\enablesecuritysignature
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Microsoft network server: Digitally sign communications (if client agrees)
```

#### Default Value

Disabled

#### References

1. CCE-35988-5

<a id="rec-2-3-9-4"></a>

### 2.3.9.4 (L1) Set 'Microsoft network server: Disconnect clients when logon hours expire' to 'Enabled' (Scored)

*PDF pages 186-187*

> **Derived for automation** (not CIS text): Microsoft network server: Disconnect clients when logon hours expire = Enabled; HKLM\System\CurrentControlSet\Services\LanManServer\Parameters\enableforcedlogoff

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines whether to disconnect users who are connected to the local computer outside their user account's valid logon hours. It affects the SMB component. If you enable this policy setting, client sessions with the SMB service will be forcibly disconnected when the client's logon hours expire. If you disable this policy setting, established client sessions will be maintained after the client's logon hours expire. If you enable this policy setting you should also enable Network security: Force logoff when logon hours expire. If your organization configures logon hours for users, it makes sense to enable this policy setting.

The recommended state for this setting is: `Enabled`.

#### Rationale

If your organization configures logon hours for users, then it makes sense to enable this policy setting. Otherwise, users who should not have access to network resources outside of their logon hours may actually be able to continue to use those resources with sessions that were established during allowed hours.

#### Impact

If logon hours are not used in your organization, this policy setting will have no impact. If logon hours are used, existing user sessions will be forcibly terminated when their logon hours expire.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\LanManServer\Parameters\enableforcedlogoff
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Microsoft network server: Disconnect clients when logon hours expire
```

#### Default Value

Enabled

#### References

1. CCE-37972-7

<a id="rec-2-3-9-5"></a>

### 2.3.9.5 (L1) Set 'Microsoft network server: Server SPN target name validation level' to 'Accept if provided by client' (Scored)

*PDF pages 188-189*

> **Derived for automation** (not CIS text): Microsoft network server: Server SPN target name validation level = Accept if provided by client; HKLM\System\CurrentControlSet\Services\LanManServer\Parameters\SMBServerNameHardeningLevel

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting controls the level of validation a computer with shared folders or printers (the server) performs on the service principal name (SPN) that is provided by the client computer when it establishes a session using the server message block (SMB) protocol. The server message block (SMB) protocol provides the basis for file and print sharing and other networking operations, such as remote Windows administration. The SMB protocol supports validating the SMB server service principal name (SPN) within the authentication blob provided by a SMB client to prevent a class of attacks against SMB servers referred to as SMB relay attacks. This setting will affect both SMB1 and SMB2. This security setting determines the level of validation a SMB server performs on the service principal name (SPN) provided by the SMB client when trying to establish a session to an SMB server.

The recommended state for this setting is: `Accept if provided by client`. Configuring this setting to `Required from client` also conforms with the benchmark.

#### Rationale

The identity of a computer can be spoofed to gain unauthorized access to network resources.

#### Impact

ll Windows operating systems support both a client-side SMB component and a server-side SMB component. This setting affects the server SMB behavior, and its implementation should be carefully evaluated and tested to prevent disruptions to file and print serving capabilities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\LanManServer\Parameters\SMBServerNameHardeningLevel
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Accept if` `provided by client` (configuring to `Required from client` also conforms with the benchmark):

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Microsoft network server: Server SPN target name validation level
```

#### Default Value

Not defined

#### References

1. CCE-36170-9

## 2.3.10 MSS

The Microsoft Solutions for Security (MSS) settings covered in this section are not present by default in the Security Configuration Editor (SCE). To add them, use Microsoft's LocalGPO tool, which is available in Security Compliance Manager.

<a id="rec-2-3-10-1"></a>

### 2.3.10.1 (L1) Set 'MSS: (AutoAdminLogon) Enable Automatic Logon (not recommended)' to 'Disabled' (Scored)

*PDF pages 190-191*

> **Derived for automation** (not CIS text): MSS: (AutoAdminLogon) Enable Automatic Logon (not recommended) = Disabled; HKLM\Software\Microsoft\Windows NT\CurrentVersion\Winlogon\AutoAdminLogon; HKLM\Software\Microsoft\Windows NT\CurrentVersion\Winlogon\ registry key. The entry appears as MSS:(AutoAdminLogon) Enable Automatic Logon (not recommended) in the Security Configuration Editor. This setting is separate from the Welcome screen feature in Windows XP and Windows Vista; if that feature is disabled, this setting is not disabled. If you configure a computer for automatic logon, anyone who can physically gain access to the computer can also gain access to everything that is on the computer, including any network or networks to which the computer is connected. Also, if you enable automatic logon, the password is stored in the registry in plaintext, and the specific registry key that stores this value is remotely readable by the Authenticated Users group. For additional information, see the Knowledge Base article 315231, "How to turn on automatic logon in Windows XP."

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

The registry value entry AutoAdminLogon was added to the template file in the HKEY_LOCAL_MACHINE\Software\Microsoft\Windows NT\CurrentVersion\Winlogon\ registry key. The entry appears as MSS: (AutoAdminLogon) Enable Automatic Logon (not recommended) in the Security Configuration Editor. This setting is separate from the Welcome screen feature in Windows XP and Windows Vista; if that feature is disabled, this setting is not disabled. If you configure a computer for automatic logon, anyone who can physically gain access to the computer can also gain access to everything that is on the computer, including any network or networks to which the computer is connected. Also, if you enable automatic logon, the password is stored in the registry in plaintext, and the specific registry key that stores this value is remotely readable by the Authenticated Users group. For additional information, see the Knowledge Base article 315231, "How to turn on automatic logon in Windows XP."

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
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\MSS: (AutoAdminLogon) Enable Automatic Logon (not recommended)
```

#### Default Value

Not defined

#### References

1. CCE-37067-6

<a id="rec-2-3-10-2"></a>

### 2.3.10.2 (L1) Set 'MSS: (DisableIPSourceRouting IPv6) IP source routing protection level (protects against packet spoofing)' to 'Highest protection, source routing is completely disabled' (Scored)

*PDF pages 192-193*

> **Derived for automation** (not CIS text): MSS: (DisableIPSourceRouting IPv6) IP source routing protection level (protects against packet spoofing) = Highest protection, source routing is completely disabled; HKLM\System\CurrentControlSet\Services\Tcpip6\Parameters\DisableIPSourceRouting

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This entry appears as `MSS: (DisableIPSourceRouting) IPv6 source routing` `protection level (protects against packet spoofing)` in the SCE. IP source routing is a mechanism that allows the sender to determine the IP route that a datagram should follow through the network.

The recommended state for this setting is: `Highest protection, source routing is` `completely disabled`.

#### Rationale

An attacker could use source routed packets to obscure their identity and location. Source routing allows a computer that sends a packet to specify the route that the packet takes.

#### Impact

If you configure this value to 2, all incoming source routed packets will be dropped.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Tcpip6\Parameters\DisableIPSourceRouting
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Highest` `protection, source routing is completely disabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\MSS: (DisableIPSourceRouting IPv6) IP source routing protection level (protects against packet spoofing)
```

#### Default Value

Not defined

#### References

1. CCE-36871-2

<a id="rec-2-3-10-3"></a>

### 2.3.10.3 (L1) Set 'MSS: (DisableIPSourceRouting) IP source routing protection level (protects against packet spoofing)' to 'Highest protection, source routing is completely disabled' (Scored)

*PDF pages 194-195*

> **Derived for automation** (not CIS text): MSS: (DisableIPSourceRouting) IP source routing protection level (protects against packet spoofing) = Highest protection, source routing is completely disabled; HKLM\System\CurrentControlSet\Services\Tcpip\Parameters\DisableIPSourceRouting; HKLM\System\CurrentControlSet\Services\Tcpip\Parameters\ registry key. The entry appears as MSS:(DisableIPSourceRouting) IP source routing protection level (protects against packet spoofing) in the SCE. IP source routing is a mechanism that allows the sender to determine the IP route that a datagram should take through the network. It is recommended to configure this setting to Not Defined for enterprise environments and to Highest Protection for high security environments to completely disable source routing

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

The registry value entry `DisableIPSourceRouting` was added to the template file in the `HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Tcpip\Parameters\` registry key. The entry appears as `MSS: (DisableIPSourceRouting) IP source routing` `protection level (protects against packet spoofing)` in the SCE. IP source routing is a mechanism that allows the sender to determine the IP route that a datagram should take through the network. It is recommended to configure this setting to Not Defined for enterprise environments and to Highest Protection for high security environments to completely disable source routing.

The recommended state for this setting is: `Highest protection, source routing is` `completely disabled`.

#### Rationale

An attacker could use source routed packets to obscure their identity and location. Source routing allows a computer that sends a packet to specify the route that the packet takes.

#### Impact

If you configure this value to 2, all incoming source routed packets will be dropped.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Tcpip\Parameters\DisableIPSourceRouting
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Highest` `protection, source routing is completely disabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\MSS: (DisableIPSourceRouting) IP source routing protection level (protects against packet spoofing)
```

#### Default Value

Not defined

#### References

1. CCE-36535-3

<a id="rec-2-3-10-4"></a>

### 2.3.10.4 (L2) Set 'MSS: (KeepAliveTime) How often keep-alive packets are sent in milliseconds' to '300,000 or 5 minutes (recommended)' (Scored)

*PDF pages 196-197*

> **Derived for automation** (not CIS text): MSS: (KeepAliveTime) How often keep-alive packets are sent in milliseconds = 300,000 or 5 minutes (recommended); HKLM\System\CurrentControlSet\Services\Tcpip\Parameters:KeepAliveTime

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

#### Description

This value controls how often TCP attempts to verify that an idle connection is still intact by sending a keep-alive packet. If the remote computer is still reachable, it acknowledges the keep-alive packet.

The recommended state for this setting is: `300,000 or 5 minutes (recommended)`.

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

To establish the recommended configuration via GP, set the following UI path to `300,000` `or 5 minutes (recommended)`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\MSS: (KeepAliveTime) How often keep-alive packets are sent in milliseconds
```

#### Default Value

Not Configured

<a id="rec-2-3-10-5"></a>

### 2.3.10.5 (L2) Set 'MSS: (NoNameReleaseOnDemand) Allow the computer to ignore NetBIOS name release requests except from WINS servers' to 'Enabled' (Scored)

*PDF pages 198-199*

> **Derived for automation** (not CIS text): MSS: (NoNameReleaseOnDemand) Allow the computer to ignore NetBIOS name release requests except from WINS servers = Enabled; HKLM\System\CurrentControlSet\Services\NetBT\Parameters:nonamereleaseondemand

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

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
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\MSS: (NoNameReleaseOnDemand) Allow the computer to ignore NetBIOS name release requests except from WINS servers
```

#### Default Value

Not Configured

<a id="rec-2-3-10-6"></a>

### 2.3.10.6 (L2) Set 'MSS: (PerformRouterDiscovery) Allow IRDP to detect and configure Default Gateway addresses (could lead to DoS)' to 'Disabled' (Scored)

*PDF pages 200-201*

> **Derived for automation** (not CIS text): MSS: (PerformRouterDiscovery) Allow IRDP to detect and configure Default Gateway addresses (could lead to DoS) = Disabled; HKLM\System\CurrentControlSet\Services\Tcpip\Parameters:PerformRouterDiscovery

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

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
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\MSS: (PerformRouterDiscovery) Allow IRDP to detect and configure Default Gateway addresses (could lead to DoS)
```

#### Default Value

Not Configured

<a id="rec-2-3-10-7"></a>

### 2.3.10.7 (L1) Set 'MSS: (SafeDllSearchMode) Enable Safe DLL search mode (recommended)' to 'Enabled' (Scored)

*PDF pages 202-203*

> **Derived for automation** (not CIS text): MSS: (SafeDllSearchMode) Enable Safe DLL search mode (recommended) = Enabled; HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\SafeDllSearchMode; HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\ registry key. The entry appears as MSS: (SafeDllSearchMode) Enable Safe DLL search mode (recommended) in the SCE. The DLL search order can be configured to search for DLLs that are requested by running processes in one of two ways:

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

The registry value entry `SafeDllSearchMode` was added to the template file in the `HKEY_LOCAL_MACHINE\ SYSTEM\CurrentControlSet\Control\Session Manager\` registry key. The entry appears as `MSS: (SafeDllSearchMode) Enable Safe DLL search mode` `(recommended)` in the SCE. The DLL search order can be configured to search for DLLs that are requested by running processes in one of two ways:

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
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\MSS: (SafeDllSearchMode) Enable Safe DLL search mode (recommended)
```

#### Default Value

Not defined

#### References

1. CCE-36351-5

<a id="rec-2-3-10-8"></a>

### 2.3.10.8 (L1) Set 'MSS: (ScreenSaverGracePeriod) The time in seconds before the screen saver grace period expires (0 recommended)' to '5 or fewer seconds' (Scored)

*PDF pages 204-205*

> **Derived for automation** (not CIS text): MSS: (ScreenSaverGracePeriod) The time in seconds before the screen saver grace period expires (0 recommended) = 5 or fewer seconds; HKLM\Software\Microsoft\Windows NT\CurrentVersion\Winlogon\ScreenSaverGracePeriod

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

Windows includes a grace period between when the screen saver is launched and when the console is actually locked automatically when screen saver locking is enabled.

The recommended state for this setting is: `5 or fewer seconds`.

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

To establish the recommended configuration via GP, set the following UI path to `5 or` `fewer seconds`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\MSS: (ScreenSaverGracePeriod) The time in seconds before the screen saver grace period expires (0 recommended)
```

#### Default Value

5 seconds

#### References

1. CCE-37993-3

<a id="rec-2-3-10-9"></a>

### 2.3.10.9 (L2) Set 'MSS:(TcpMaxDataRetransmission IPv6) How many times unacknowledged data is retransmitted' to '3' (Scored)

*PDF pages 206-207*

> **Derived for automation** (not CIS text): MSS:(TcpMaxDataRetransmission IPv6) How many times unacknowledged data is retransmitted = 3; HKLM\System\CurrentControlSet\Services\TCPIP6\Parameters:tcpmaxdataretransmissions

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

#### Description

This setting controls the number of times that TCP retransmits an individual data segment (non-connect segment) before the connection is aborted. The retransmission time-out is doubled with each successive retransmission on a connection. It is reset when responses resume. The base time-out value is dynamically determined by the measured round-trip time on the connection.

The recommended state for this setting is: `3`.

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

To establish the recommended configuration via GP, set the following UI path to `3`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\MSS:(TcpMaxDataRetransmission IPv6) How many times unacknowledged data is retransmitted
```

#### Default Value

Not Configured

<a id="rec-2-3-10-10"></a>

### 2.3.10.10 (L2) Set 'MSS:(TcpMaxDataRetransmission) How many times unacknowledged data is retransmitted' to '3' (Scored)

*PDF pages 208-209*

> **Derived for automation** (not CIS text): MSS:(TcpMaxDataRetransmission) How many times unacknowledged data is retransmitted = 3; HKLM\System\CurrentControlSet\Services\Tcpip\Parameters:tcpmaxdataretransmissions

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

#### Description

This setting controls the number of times that TCP retransmits an individual data segment (non-connect segment) before the connection is aborted. The retransmission time-out is doubled with each successive retransmission on a connection. It is reset when responses resume. The base time-out value is dynamically determined by the measured round-trip time on the connection.

The recommended state for this setting is: `3`.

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

To establish the recommended configuration via GP, set the following UI path to `3`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\MSS:(TcpMaxDataRetransmission) How many times unacknowledged data is retransmitted
```

#### Default Value

Not Configured

<a id="rec-2-3-10-11"></a>

### 2.3.10.11 (L1) Set 'MSS: (WarningLevel) Percentage threshold for the security event log at which the system will generate a warning' to '90% or less' (Scored)

*PDF pages 210-211*

> **Derived for automation** (not CIS text): MSS: (WarningLevel) Percentage threshold for the security event log at which the system will generate a warning = 90% or less; HKLM\SYSTEM\CurrentControlSet\Services\Eventlog\Security\WarningLevel; HKLM\SYSTEM\CurrentControlSet\Services\Eventlog\Security

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

The registry value entry `WarningLevel` was added to the template file in the

```
HKEY_LOCAL_MACHINE\ SYSTEM\CurrentControlSet\Services\Eventlog\Security\
```

registry key. The entry appears as `MSS: (WarningLevel) Percentage threshold for the` `security event log at which the system will generate a warning` in the SCE. This setting can generate a security audit in the Security event log when the log reaches a user-defined threshold.

**Note:** If log settings are configured to Overwrite events as needed or Overwrite events older than x days, this event will not be generated.

The recommended state for this setting is: `90% or less`.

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

To establish the recommended configuration via GP, set the following UI path to `90% or` `less`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\MSS: (WarningLevel) Percentage threshold for the security event log at which the system will generate a warning
```

#### Default Value

Not defined

#### References

1. CCE-36880-3

## 2.3.11 Network access

This section contains recommendations related to network access.

<a id="rec-2-3-11-1"></a>

### 2.3.11.1 (L1) Set 'Network access: Allow anonymous SID/Name translation' to 'Disabled' (Scored)

*PDF pages 212-213*

> **Derived for automation** (not CIS text): Network access: Allow anonymous SID/Name translation = Disabled

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines whether an anonymous user can request security identifier (SID) attributes for another user, or use a SID to obtain its corresponding user name. Disable this policy setting to prevent unauthenticated users from obtaining user names that are associated with their respective SIDs.

The recommended state for this setting is: `Disabled`.

#### Rationale

If this policy setting is enabled, a user with local access could use the well-known Administrator's SID to learn the real name of the built-in Administrator account, even if it has been renamed. That person could then use the account name to initiate a password guessing attack.

#### Impact

Disabled is the default configuration for this policy setting on member computers; therefore it will have no impact on them. The default configuration for domain controllers is Enabled. If you disable this policy setting on domain controllers, legacy computers may be unable to communicate with Windows Server 2003-based domains. For example, the following computers may not work:

 Windows NT 4.0-based Remote Access Service servers.

 Microsoft SQL Servers™ that run on Windows NT 3.x-based or Windows NT 4.0-based computers.  Remote Access Service or Microsoft SQL servers that run on Windows 2000-based computers and are located in Windows NT 3.x domains or Windows NT 4.0 domains.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Allow anonymous SID/Name translation
```

#### Default Value

Disabled

#### References

1. CCE-36065-1

<a id="rec-2-3-11-2"></a>

### 2.3.11.2 (L1) Set 'Network access: Do not allow anonymous enumeration of SAM accounts' to 'Enabled' (Scored)

*PDF pages 214-215*

> **Derived for automation** (not CIS text): Network access: Do not allow anonymous enumeration of SAM accounts = Enabled; HKLM\System\CurrentControlSet\Control\Lsa\RestrictAnonymousSAM

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting controls the ability of anonymous users to enumerate the accounts in the Security Accounts Manager (SAM). If you enable this policy setting, users with anonymous connections cannot enumerate domain account user names on the workstations in your environment. This policy setting also allows additional restrictions on anonymous connections.

The recommended state for this setting is: `Enabled`.

#### Rationale

An unauthorized user could anonymously list account names and use the information to perform social engineering attacks or attempt to guess passwords. (Social engineering attacks try to deceive users in some way to obtain passwords or some form of security information.)

#### Impact

It will be impossible to establish trusts with Windows NT 4.0-based domains. Also, client computers that run older versions of the Windows operating system such as Windows NT 3.51 and Windows 95 will experience problems when they try to use resources on the server.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa\RestrictAnonymousSAM
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Do not allow anonymous enumeration of SAM accounts
```

#### Default Value

Enabled

#### References

1. CCE-36316-8

<a id="rec-2-3-11-3"></a>

### 2.3.11.3 (L1) Set 'Network access: Do not allow anonymous enumeration of SAM accounts and shares' to 'Enabled' (Scored)

*PDF pages 216-217*

> **Derived for automation** (not CIS text): Network access: Do not allow anonymous enumeration of SAM accounts and shares = Enabled; HKLM\System\CurrentControlSet\Control\Lsa\RestrictAnonymous

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting controls the ability of anonymous users to enumerate SAM accounts as well as shares. If you enable this policy setting, anonymous users will not be able to enumerate domain account user names and network share names on the workstations in your environment. The Network access: Do not allow anonymous enumeration of SAM accounts and shares setting is configured to Enabled for the two environments that are discussed in this guide.

The recommended state for this setting is: `Enabled`.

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

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Do not allow anonymous enumeration of SAM accounts and shares
```

#### Default Value

Disabled

#### References

1. CCE-36316-8

<a id="rec-2-3-11-4"></a>

### 2.3.11.4 (L2) Set 'Network access: Do not allow storage of passwords and credentials for network authentication' to 'Enabled' (Scored)

*PDF pages 218-219*

> **Derived for automation** (not CIS text): Network access: Do not allow storage of passwords and credentials for network authentication = Enabled; HKLM\System\CurrentControlSet\Control\Lsa:disabledomaincreds

#### Profile Applicability

  Level 2 - Domain Controller   Level 2 - Member Server

#### Description

This policy setting determines whether the Stored User Names and Passwords feature may save passwords or credentials for later use when it gains domain authentication. If you enable this policy setting, the Stored User Names and Passwords feature of Windows does not store passwords and credentials.

The recommended state for this setting is: `Enabled`.

#### Rationale

Passwords that are cached can be accessed by the user when logged on to the computer. Although this information may sound obvious, a problem can arise if the user unknowingly executes hostile code that reads the passwords and forwards them to another, unauthorized user.

#### Impact

Users will be forced to enter passwords whenever they log on to their Passport account or other network resources that aren't accessible to their domain account. Testing has shown that clients running Windows Vista or Windows Server 2008 will be unable to connect to Distributed File System (DFS) shares in untrusted domains. Enabling this setting also makes it impossible to specify alternate credentials for scheduled tasks, this can cause a variety of problems. For example, some third party backup products will no longer work. This policy setting should have no impact on users who access network resources that are configured to allow access with their Active Directory-based domain account.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa:disabledomaincreds
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Do not allow storage of passwords and credentials for network authentication
```

#### Default Value

Not Configured

<a id="rec-2-3-11-5"></a>

### 2.3.11.5 (L1) Set 'Network access: Let Everyone permissions apply to anonymous users' to 'Disabled' (Scored)

*PDF pages 220-221*

> **Derived for automation** (not CIS text): Network access: Let Everyone permissions apply to anonymous users = Disabled; HKLM\System\CurrentControlSet\Control\Lsa\EveryoneIncludesAnonymous

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines what additional permissions are assigned for anonymous connections to the computer. If you enable this policy setting, anonymous Windows users are allowed to perform certain activities, such as enumerate the names of domain accounts and network shares. An unauthorized user could anonymously list account names and shared resources and use the information to guess passwords or perform social engineering attacks.

The recommended state for this setting is: `Disabled`.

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

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Let Everyone permissions apply to anonymous users
```

#### Default Value

Disabled

#### References

1. CCE-36148-5

<a id="rec-2-3-11-6"></a>

### 2.3.11.6 (L1) Configure 'Network access: Named Pipes that can be accessed anonymously' (Scored)

*PDF pages 222-223*

> **Derived for automation** (not CIS text): Network access: Named Pipes that can be accessed anonymously =  Level 1 - Domain Controller; HKLM\SYSTEM\CurrentControlSet\Services\LanManServer\Parameters\NullSessionPipes

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines which communication sessions, or pipes, will have attributes and permissions that allow anonymous access.

The recommended state for this setting is:

 **Level 1 - Domain Controller.** The recommended state for this setting is: `LSARPC, NETLOGON, SAMR` and (when the legacy Computer Browser service is enabled) `BROWSER`.  **Level 1 - Member Server.** The recommended state for this setting is: `None`, or (when the legacy Computer Browser service is enabled) `BROWSER`.

**Note:** A server that holds the Remote Desktop Services Role with Remote Desktop Licensing Role Service will require a special exception to this recommendation, to allow the `HydraLSPipe` and `TermServLicensing` Named Pipes to be accessed anonymously.

#### Rationale

Limiting named pipes that can be accessed anonymously will reduce the attack surface of the system.

#### Impact

This configuration will disable null session access over named pipes, and applications that rely on this feature or on unauthenticated access to named pipes will no longer function. The `BROWSER` named pipe may need to be added to this list if the Computer Browser service is needed for supporting legacy components. The Computer Browser service is disabled by default.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\LanManServer\Parameters\NullSessionPipes
```

#### Remediation

To establish the recommended configuration via GP, configure the following UI path:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Named Pipes that can be accessed anonymously
```

#### Default Value

None

<a id="rec-2-3-11-7"></a>

### 2.3.11.7 (L1) Set 'Network access: Remotely accessible registry paths' (Scored)

*PDF pages 224-225*

> **Derived for automation** (not CIS text): Network access: Remotely accessible registry paths = :; HKLM\System\CurrentControlSet\Control\SecurePipeServers\Winreg\AllowedExactPaths\Machine

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines which registry paths will be accessible after referencing the WinReg key to determine access permissions to the paths. **Note:** This setting does not exist in Windows XP. There was a setting with that name in Windows XP, but it is called "Network access: Remotely accessible registry paths and subpaths" in Windows Server 2003, Windows Vista, and Windows Server 2008. **Note:** When you configure this setting you specify a list of one or more objects. The delimiter used when entering the list is a line feed or carriage return, that is, type the first object on the list, press the Enter button, type the next object, press Enter again, etc. The setting value is stored as a comma-delimited list in group policy security templates. It is also rendered as a comma-delimited list in Group Policy Editor's display pane and the Resultant Set of Policy console. It is recorded in the registry as a line-feed delimited list in a REG_MULTI_SZ value.

The recommended state for this setting is:

```
System\CurrentControlSet\Control\ProductOptions System\CurrentControlSet\Control\Server Applications
Software\Microsoft\Windows NT\CurrentVersion
```

#### Rationale

The registry is a database that contains computer configuration information, and much of the information is sensitive. An attacker could use this information to facilitate unauthorized activities. To reduce the risk of such an attack, suitable ACLs are assigned throughout the registry to help protect it from access by unauthorized users.

#### Impact

Remote management tools such as the Microsoft Baseline Security Analyzer and Microsoft Systems Management Server require remote access to the registry to properly monitor and manage those computers. If you remove the default registry paths from the list of accessible ones, such remote management tools could fail. **Note:** If you want to allow remote access, you must also enable the Remote Registry service.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\SecurePipeServers\Winreg\AllowedExactPaths\Machine
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to

```
System\CurrentControlSet\Control\ProductOptions System\CurrentControlSet\Control\Server Applications Software\Microsoft\Windows NT\CurrentVersion:
```

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Remotely accessible registry paths
```

#### Default Value

System\CurrentControlSet\Control\ProductOptions

System\CurrentControlSet\Control\Server Applications

Software\Microsoft\Windows NT\CurrentVersion

#### References

1. CCE-37194-8

<a id="rec-2-3-11-8"></a>

### 2.3.11.8 (L1) Set 'Network access: Remotely accessible registry paths and sub-paths' (Scored)

*PDF pages 226-228*

> **Derived for automation** (not CIS text): Network access: Remotely accessible registry paths and sub-paths = The recommended state for servers that hold the Active Directory Certificate Services Role with Certification Authority Role Service includes the above list and: The recommended state for servers that have the WINS Server Feature installed includes the above list and:; HKLM\System\CurrentControlSet\Control\SecurePipeServers\Winreg\AllowedPaths\Machine

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines which registry paths and sub-paths will be accessible when an application or process references the WinReg key to determine access permissions.

**Note:** In Windows XP this setting is called "Network access: Remotely accessible registry paths," the setting with that same name in Windows Vista, Windows Server 2008, and Windows Server 2003 does not exist in Windows XP.

**Note #2:** When you configure this setting you specify a list of one or more objects. The delimiter used when entering the list is a line feed or carriage return, that is, type the first object on the list, press the Enter button, type the next object, press Enter again, etc. The setting value is stored as a comma-delimited list in group policy security templates. It is also rendered as a comma-delimited list in Group Policy Editor's display pane and the Resultant Set of Policy console. It is recorded in the registry as a line-feed delimited list in a REG_MULTI_SZ value.

The recommended state for this setting is:

```
System\CurrentControlSet\Control\Print\Printers System\CurrentControlSet\Services\Eventlog
Software\Microsoft\OLAP Server
Software\Microsoft\Windows NT\CurrentVersion\Print
Software\Microsoft\Windows NT\CurrentVersion\Windows System\CurrentControlSet\Control\ContentIndex System\CurrentControlSet\Control\Terminal Server System\CurrentControlSet\Control\Terminal Server\UserConfig System\CurrentControlSet\Control\Terminal Server\DefaultUserConfiguration Software\Microsoft\Windows NT\CurrentVersion\Perflib System\CurrentControlSet\Services\SysmonLog
```

The recommended state for servers that hold the Active Directory Certificate Services Role with Certification Authority Role Service includes the above list and:

```
System\CurrentControlSet\Services\CertSvc
```

The recommended state for servers that have the WINS Server Feature installed includes the above list and:

```
System\CurrentControlSet\Services\WINS
```

#### Rationale

The registry contains sensitive computer configuration information that could be used by an attacker to facilitate unauthorized activities. The fact that the default ACLs assigned throughout the registry are fairly restrictive and help to protect the registry from access by unauthorized users reduces the risk of such an attack.

#### Impact

Remote management tools such as the Microsoft Baseline Security Analyzer and Microsoft Systems Management Server require remote access to the registry to properly monitor and manage those computers. If you remove the default registry paths from the list of accessible ones, such remote management tools could fail.

**Note:** If you want to allow remote access, you must also enable the Remote Registry service.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\SecurePipeServers\Winreg\AllowedPaths\Machine
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `System\CurrentControlSet\Control\Print\Printers`

```
System\CurrentControlSet\Services\Eventlog
Software\Microsoft\OLAP Server
Software\Microsoft\Windows NT\CurrentVersion\Print
Software\Microsoft\Windows NT\CurrentVersion\Windows System\CurrentControlSet\Control\ContentIndex System\CurrentControlSet\Control\Terminal Server System\CurrentControlSet\Control\Terminal Server\UserConfig System\CurrentControlSet\Control\Terminal Server\DefaultUserConfiguration Software\Microsoft\Windows NT\CurrentVersion\Perflib System\CurrentControlSet\Services\SysmonLog:
```

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Remotely accessible registry paths and sub-paths
```

When a server holds the Active Directory Certificate Services Role with Certification Authority Role Service, the above list should also include: `System\CurrentControlSet\Services\CertSvc`.

When a server has the WINS Server Feature installed, the above list should also include:

```
System\CurrentControlSet\Services\WINS
```

#### Default Value

System\CurrentControlSet\Control\Print\Printers

System\CurrentControlSet\Services\Eventlog

Software\Microsoft\OLAP Server

Software\Microsoft\Windows NT\CurrentVersion\Print

Software\Microsoft\Windows NT\CurrentVersion\Windows

System\CurrentControlSet\Control\ContentIndex

System\CurrentControlSet\Control\Terminal Server

System\CurrentControlSet\Control\Terminal Server\UserConfig

System\CurrentControlSet\Control\Terminal Server\DefaultUserConfiguration

Software\Microsoft\Windows NT\CurrentVersion\Perflib

System\CurrentControlSet\Services\SysmonLog

#### References

1. CCE-36347-3

<a id="rec-2-3-11-9"></a>

### 2.3.11.9 (L1) Set 'Network access: Restrict anonymous access to Named Pipes and Shares' to 'Enabled' (Scored)

*PDF pages 229-230*

> **Derived for automation** (not CIS text): Network access: Restrict anonymous access to Named Pipes and Shares = Enabled; HKLM\System\CurrentControlSet\Services\LanManServer\Parameters\restrictnullsessaccess; HKLM\System \CurrentControlSet\Services\LanManServer\Parameters registry key. This registry value toggles null session shares on or off to control whether the server service restricts unauthenticated clients' access to named resources

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

When enabled, this policy setting restricts anonymous access to only those shares and pipes that are named in the `Network access: Named pipes that can be accessed` `anonymously` and `Network access: Shares that can be accessed anonymously` settings. This policy setting controls null session access to shares on your computers by adding `RestrictNullSessAccess` with the value `1` in the `HKLM\System` `\CurrentControlSet\Services\LanManServer\Parameters` registry key. This registry value toggles null session shares on or off to control whether the server service restricts unauthenticated clients' access to named resources.

The recommended state for this setting is: `Enabled`.

#### Rationale

Null sessions are a weakness that can be exploited through shares (including the default shares) on computers in your environment.

#### Impact

You can enable this policy setting to restrict null session access for unauthenticated users to all server pipes and shared folders except those that are listed in the `NullSessionPipes` and `NullSessionShares` entries. If you choose to enable this setting and are supporting Windows NT 4.0 domains, you should check if any of the named pipes are required to maintain trust relationships between the domains, and then add the pipe to the **Network access: Named pipes that** **can be accessed anonymously** list:

- COMNAPSNA: session access

- COMNODESNA: session access

- SQL\QUERYSQL: instance access

- SPOOLSS: Spooler service

- LLSRPC: License Logging service

- NETLOGON: Net Logon service

- LSARPC: LSA access

- SAMR: Remote access to SAM objects

- BROWSER: Computer Browser service Previous to the release of Windows Server 2003 with Service Pack 1 (SP1) these named pipes were allowed anonymous access by default, but with the increased hardening in Windows Server 2003 with SP1 these pipes must be explicitly added if needed.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\LanManServer\Parameters\restrictnullsessaccess
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Restrict anonymous access to Named Pipes and Shares
```

#### Default Value

Enabled

#### References

1. CCE-36021-4

<a id="rec-2-3-11-10"></a>

### 2.3.11.10 (L1) Set 'Network access: Shares that can be accessed anonymously' to 'None' (Scored)

*PDF pages 231-232*

> **Derived for automation** (not CIS text): Network access: Shares that can be accessed anonymously = None; HKLM\System\CurrentControlSet\Services\LanManServer\Parameters\NullSessionShares

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines which network shares can be accessed by anonymous users. The default configuration for this policy setting has little effect because all users have to be authenticated before they can access shared resources on the server.

The recommended state for this setting is: `None`

#### Rationale

It is very dangerous to enable this setting. Any shares that are listed can be accessed by any network user, which could lead to the exposure or corruption of sensitive data.

#### Impact

There should be little impact because this is the default configuration. Only authenticated users will have access to shared resources on the server.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\LanManServer\Parameters\NullSessionShares
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled:None`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Shares that can be accessed anonymously
```

#### Default Value

Not defined

#### References

1.

<a id="rec-2-3-11-11"></a>

### 2.3.11.11 (L1) Set 'Network access: Sharing and security model for local accounts' to 'Classic - local users authenticate as themselves' (Scored)

*PDF pages 233-234*

> **Derived for automation** (not CIS text): Network access: Sharing and security model for local accounts = Classic - local users authenticate as themselves; HKLM\System\CurrentControlSet\Control\Lsa\ForceGuest

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines how network logons that use local accounts are authenticated. The Classic option allows precise control over access to resources, including the ability to assign different types of access to different users for the same resource. The Guest only option allows you to treat all users equally. In this context, all users authenticate as Guest only to receive the same access level to a given resource.

The recommended state for this setting is: `Classic - local users authenticate as` `themselves`.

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

To establish the recommended configuration via GP, set the following UI path to `Classic -` `local users authenticate as themselves`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Sharing and security model for local accounts
```

#### Default Value

Classic - local users authenticate as themselves

#### References

1. CCE-37623-6

## 2.3.12 Network security

This section contains recommendations related to network security.

<a id="rec-2-3-12-1"></a>

### 2.3.12.1 (L1) Set 'Network security: Allow Local System to use computer identity for NTLM' to 'Enabled' (Scored)

*PDF pages 235-236*

> **Derived for automation** (not CIS text): Network security: Allow Local System to use computer identity for NTLM = Enabled; HKLM\System\CurrentControlSet\Control\Lsa\UseMachineId

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

When enabled, this policy setting causes Local System services that use Negotiate to use the computer identity when NTLM authentication is selected by the negotiation. This policy is supported on at least Windows 7 or Windows Server 2008 R2.

The recommended state for this setting is: `Enabled`.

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

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network security: Allow Local System to use computer identity for NTLM
```

#### Default Value

Not defined

#### References

1. CCE-38341-4

<a id="rec-2-3-12-2"></a>

### 2.3.12.2 (L1) Set 'Network security: Allow LocalSystem NULL session fallback' to 'Disabled' (Scored)

*PDF pages 237-237*

> **Derived for automation** (not CIS text): Network security: Allow LocalSystem NULL session fallback = Disabled; HKLM\System\CurrentControlSet\Control\Lsa\MSV1_0\allownullsessionfallback

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

Allow NTLM to fall back to NULL session when used with LocalSystem. The default is TRUE up to Windows Vista / Server 2008 and FALSE from Windows 7 / Server 2008 R2 and beyond.

The recommended state for this setting is: `Disabled`.

#### Rationale

NULL sessions are less secure because by definition they are unauthenticated.

#### Impact

Any applications that require NULL sessions for LocalSystem will not work as designed.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa\MSV1_0\allownullsessionfallback
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network security: Allow LocalSystem NULL session fallback
```

#### Default Value

Not defined

#### References

1. CCE-37035-3

<a id="rec-2-3-12-3"></a>

### 2.3.12.3 (L1) Set 'Network Security: Allow PKU2U authentication requests to this computer to use online identities' to 'Disabled' (Scored)

*PDF pages 238-239*

> **Derived for automation** (not CIS text): Network Security: Allow PKU2U authentication requests to this computer to use online identities = Disabled; HKLM\System\CurrentControlSet\Control\Lsa\pku2u\AllowOnlineID

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This setting determines if online identities are able to authenticate to this computer.

Windows 7 and Windows Server 2008 R2 introduced an extension to the Negotiate authentication package, Spnego.dll. In previous versions of Windows, Negotiate decides whether to use Kerberos or NTLM for authentication. The extension SSP for Negotiate, Negoexts, which is treated as an authentication protocol by Windows, supports Microsoft SSPs including PKU2U.

When computers are configured to accept authentication requests by using online IDs, Negoexts.dll calls the PKU2U SSP on the computer that is used to log on. The PKU2U SSP obtains a local certificate and exchanges the policy between the peer computers. When validated on the peer computer, the certificate within the metadata is sent to the logon peer for validation and associates the user's certificate to a security token and the logon process completes.

The recommended state for this setting is: `Disabled`.

#### Rationale

The PKU2U protocol is a peer-to-peer authentication protocol, in most managed networks authentication should be managed centrally.

#### Impact

Disabling this setting will disallow the online identities to be able to authenticate to the domain joined machine in Windows 7 and later.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa\pku2u\AllowOnlineID
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network Security: Allow PKU2U authentication requests to this computer to use online identities
```

#### Default Value

This policy is turned off by default on domain joined machines.

#### References

1. CCE-38047-7

<a id="rec-2-3-12-4"></a>

### 2.3.12.4 (L1) Set 'Network Security: Configure encryption types allowed for Kerberos' to 'RC4\AES128\AES256\Future types' (Scored)

*PDF pages 240-241*

> **Derived for automation** (not CIS text): Network Security: Configure encryption types allowed for Kerberos = RC4\AES128\AES256\Future types; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System\Kerberos\Parameters\SupportedEncryptionTypes

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting allows you to set the encryption types that Kerberos is allowed to use. This policy is supported on at least Windows 7 or Windows Server 2008 R2.

The recommended state for this setting is: `RC4\AES128\AES256\Future types`.

#### Rationale

The strength of each encryption algorithm varies from one to the next, choosing stronger algorithms will reduce the risk of compromise however doing so may cause issues when the computer attempts to authenticate with systems that do not support them.

#### Impact

If not selected, the encryption type will not be allowed. This setting may affect compatibility with client computers or services and applications. Multiple selections are permitted.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System\Kerberos\Parameters\SupportedEncryptionTypes
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `RC4\AES128\AES256\Future types`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network Security: Configure encryption types allowed for Kerberos
```

#### Default Value

Not defined

#### References

1. CCE-37755-6

<a id="rec-2-3-12-5"></a>

### 2.3.12.5 (L1) Set 'Network security: Do not store LAN Manager hash value on next password change' to 'Enabled' (Scored)

*PDF pages 242-243*

> **Derived for automation** (not CIS text): Network security: Do not store LAN Manager hash value on next password change = Enabled; HKLM\System\CurrentControlSet\Control\Lsa\NoLMHash

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines whether the LAN Manager (LM) hash value for the new password is stored when the password is changed. The LM hash is relatively weak and prone to attack compared to the cryptographically stronger Microsoft Windows NT hash. **Note:** Older operating systems and some third-party applications may fail when this policy setting is enabled. Also, note that the password will need to be changed on all accounts after you enable this setting to gain the proper benefit.

The recommended state for this setting is: `Enabled`.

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

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network security: Do not store LAN Manager hash value on next password change
```

#### Default Value

Enabled

#### References

1. CCE-36326-7

<a id="rec-2-3-12-6"></a>

### 2.3.12.6 (L1) Set 'Network security: Force logoff when logon hours expire' to 'Enabled' (Scored)

*PDF pages 244-245*

> **Derived for automation** (not CIS text): Network security: Force logoff when logon hours expire = Enabled; HKLM\System\CurrentControlSet\Services\LanManServer\Parameters:EnableForcedLogOff

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting, which determines whether to disconnect users who are connected to the local computer outside their user account's valid logon hours, affects the SMB component. If you enable this policy setting, client sessions with the SMB server will be disconnected when the client's logon hours expire. If you disable this policy setting, established client sessions will be maintained after the client's logon hours expire.

The recommended state for this setting is: `Enabled`.

#### Rationale

If this setting is disabled, a user could remain connected to the computer outside of their allotted logon hours.

#### Impact

When a user's logon time expires, SMB sessions will terminate. The user will be unable to log on to the computer until their next scheduled access time commences.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\LanManServer\Parameters:EnableForcedLogOff
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network security: Force logoff when logon hours expire
```

#### Default Value

Disabled

#### References

1. CCE-36270-7

<a id="rec-2-3-12-7"></a>

### 2.3.12.7 (L1) Set 'Network security: LAN Manager authentication level' to 'Send NTLMv2 response only. Refuse LM & NTLM' (Scored)

*PDF pages 246-248*

> **Derived for automation** (not CIS text): Network security: LAN Manager authentication level = Send NTLMv2 response only. Refuse LM & NTLM; HKLM\System\CurrentControlSet\Control\Lsa\LmCompatibilityLevel

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

LAN Manager (LM) is a family of early Microsoft client/server software that allows users to link personal computers together on a single network. Network capabilities include transparent file and print sharing, user security features, and network administration tools. In Active Directory domains, the Kerberos protocol is the default authentication protocol. However, if the Kerberos protocol is not negotiated for some reason, Active Directory will use LM, NTLM, or NTLMv2. LAN Manager authentication includes the LM, NTLM, and NTLM version 2 (NTLMv2) variants, and is the protocol that is used to authenticate all Windows clients when they perform the following operations:

 Join a domain  Authenticate between Active Directory forests  Authenticate to down-level domains  Authenticate to computers that do not run Windows 2000, Windows Server 2003, or Windows XP)  Authenticate to computers that are not in the domain

The possible values for the Network security: LAN Manager authentication level setting are:

 Send LM & NTLM responses  Send LM & NTLM — use NTLMv2 session security if negotiated  Send NTLM responses only  Send NTLMv2 responses only  Send NTLMv2 responses only\refuse LM  Send NTLMv2 responses only\refuse LM & NTLM  Not Defined

The Network security: LAN Manager authentication level setting determines which challenge/response authentication protocol is used for network logons. This choice affects the authentication protocol level that clients use, the session security level that the computers negotiate, and the authentication level that servers accept as follows:

 Send LM & NTLM responses. Clients use LM and NTLM authentication and never use NTLMv2 session security. Domain controllers accept LM, NTLM, and NTLMv2 authentication.  Send LM & NTLM - use NTLMv2 session security if negotiated. Clients use LM and NTLM authentication and use NTLMv2 session security if the server supports it. Domain controllers accept LM, NTLM, and NTLMv2 authentication.

 Send NTLM response only. Clients use NTLM authentication only and use NTLMv2 session security if the server supports it. Domain controllers accept LM, NTLM, and NTLMv2 authentication.  Send NTLMv2 response only. Clients use NTLMv2 authentication only and use NTLMv2 session security if the server supports it. Domain controllers accept LM, NTLM, and NTLMv2 authentication.  Send NTLMv2 response only\refuse LM. Clients use NTLMv2 authentication only and use NTLMv2 session security if the server supports it. Domain controllers refuse LM (accept only NTLM and NTLMv2 authentication).  Send NTLMv2 response only\refuse LM & NTLM. Clients use NTLMv2 authentication only and use NTLMv2 session security if the server supports it. Domain controllers refuse LM and NTLM (accept only NTLMv2 authentication).  These settings correspond to the levels discussed in other Microsoft documents as follows:  Level 0 - Send LM and NTLM response; never use NTLMv2 session security. Clients use LM and NTLM authentication, and never use NTLMv2 session security. Domain controllers accept LM, NTLM, and NTLMv2 authentication.  Level 1 - Use NTLMv2 session security if negotiated. Clients use LM and NTLM authentication, and use NTLMv2 session security if the server supports it. Domain controllers accept LM, NTLM, and NTLMv2 authentication.  Level 2 - Send NTLM response only. Clients use only NTLM authentication, and use NTLMv2 session security if the server supports it. Domain controllers accept LM, NTLM, and NTLMv2 authentication.  Level 3 - Send NTLMv2 response only. Clients use NTLMv2 authentication, and use NTLMv2 session security if the server supports it. Domain controllers accept LM, NTLM, and NTLMv2 authentication.  Level 4 - Domain controllers refuse LM responses. Clients use NTLM authentication, and use NTLMv2 session security if the server supports it. Domain controllers refuse LM authentication, that is, they accept NTLM and NTLMv2.  Level 5 - Domain controllers refuse LM and NTLM responses (accept only NTLMv2). Clients use NTLMv2 authentication, use and NTLMv2 session security if the server supports it. Domain controllers refuse NTLM and LM authentication (they accept only NTLMv2).

The recommended state for this setting is: `Send NTLMv2 response only. Refuse LM &` `NTLM`.

#### Rationale

In Windows Vista, this setting is undefined. However, in Windows 2000, Windows Server 2003, and Windows XP clients are configured by default to send LM and NTLM authentication responses (Windows 95-based and Windows 98-based clients only send LM). The default setting on servers allows all clients to authenticate with servers and use their resources. However, this means that LM responses—the weakest form of authentication response—are sent over the network, and it is potentially possible for attackers to sniff that traffic to more easily reproduce the user's password. The Windows 95, Windows 98, and Windows NT operating systems cannot use the Kerberos version 5 protocol for authentication. For this reason, in a Windows Server 2003 domain, these computers authenticate by default with both the LM and NTLM protocols for network authentication. You can enforce a more secure authentication protocol for Windows 95, Windows 98, and Windows NT by using NTLMv2. For the logon process, NTLMv2 uses a secure channel to protect the authentication process. Even if you use NTLMv2 for earlier clients and servers, Windows-based clients and servers that are members of the domain will use the Kerberos authentication protocol to authenticate with Windows Server 2003 domain controllers.

#### Impact

Clients that do not support NTLMv2 authentication will not be able to authenticate in the domain and access domain resources by using LM and NTLM. **Note:** For information about a hotfix to ensure that this setting works in networks that include Windows NT 4.0-based computers along with Windows 2000, Windows XP, and Windows Server 2003-based computers, see article 305379, Authentication Problems in Windows 2000 with NTLM 2 Levels Above 2 in a Windows NT 4.0 Domain, in the Microsoft Knowledge Base (http://go.microsoft.com/fwlink/?LinkId=100907).

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa\LmCompatibilityLevel
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to: `Send` `NTLMv2 response only. Refuse LM & NTLM`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network security: LAN Manager authentication level
```

#### Default Value

Send NTLMv2 response only

#### References

1. CCE-36173-3

<a id="rec-2-3-12-8"></a>

### 2.3.12.8 (L1) Set 'Network security: LDAP client signing requirements' to 'Negotiate signing' or higher (Scored)

*PDF pages 249-250*

> **Derived for automation** (not CIS text): Network security: LDAP client signing requirements = Negotiate signing; HKLM\System\CurrentControlSet\Services\LDAP\LDAPClientIntegrity

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines the level of data signing that is requested on behalf of clients that issue LDAP BIND requests, as follows:

- None. The LDAP BIND request is issued with the caller-specified options.

- Negotiate signing. If Transport Layer Security/Secure Sockets Layer (TLS/SSL) has not been started, the LDAP BIND request is initiated with the LDAP data signing option set in addition to the caller-specified options. If TLS/SSL has been started, the LDAP BIND request is initiated with the caller-specified options.

- Require signature. This level is the same as Negotiate signing. However, if the LDAP server's intermediate saslBindInProgress response does not indicate that LDAP traffic signing is required, the caller is told that the LDAP BIND command request failed. Note: This policy setting does not have any impact on ldap_simple_bind or ldap_simple_bind_s. No Microsoft LDAP clients that are included with Windows XP Professional use ldap_simple_bind or ldap_simple_bind_s to communicate with a domain controller. The possible values for the Network security: LDAP client signing requirements setting are:

- None

- Negotiate signing

- Require signature

- Not Defined

The recommended state for this setting is: `Negotiate signing` or higher.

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

To establish the recommended configuration via GP, set the following UI path to `Negotiate` `signing` or higher:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network security: LDAP client signing requirements
```

#### Default Value

Negotiate signing

#### References

1. CCE-36858-9

<a id="rec-2-3-12-9"></a>

### 2.3.12.9 (L1) Set 'Network security: Minimum session security for NTLM SSP based (including secure RPC) clients' to 'Require NTLMv2 session security, Require 128-bit encryption' (Scored)

*PDF pages 251-252*

> **Derived for automation** (not CIS text): Network security: Minimum session security for NTLM SSP based (including secure RPC) clients = Require NTLMv2 session security, Require 128-bit encryption; HKLM\System\CurrentControlSet\Control\Lsa\MSV1_0\NTLMMinClientSec

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines which behaviors are allowed for applications using the NTLM Security Support Provider (SSP). The SSP Interface (SSPI) is used by applications that need authentication services. The setting does not modify how the authentication sequence works but instead require certain behaviors in applications that use the SSPI. The possible values for the Network security: Minimum session security for NTLM SSP based (including secure RPC) clients setting are:

- Require message confidentiality. This option is only available in Windows XP and Windows Server 2003, the connection will fail if encryption is not negotiated. Encryption converts data into a form that is not readable until decrypted.

- Require message integrity. This option is only available in Windows XP and Windows Server 2003, the connection will fail if message integrity is not negotiated. The integrity of a message can be assessed through message signing. Message signing proves that the message has not been tampered with; it attaches a cryptographic signature that identifies the sender and is a numeric representation of the contents of the message.

- Require 128-bit encryption. The connection will fail if strong encryption (128-bit) is not negotiated.

- Require NTLMv2 session security. The connection will fail if the NTLMv2 protocol is not negotiated.

- Not Defined.

The recommended state for this setting is: `Require NTLMv2 session security, Require` `128-bit encryption`.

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

To establish the recommended configuration via GP, set the following UI path to `Require` `NTLMv2 session security, Require 128-bit encryption`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network security: Minimum session security for NTLM SSP based (including secure RPC) clients
```

#### Default Value

No minimum

#### References

1. CCE-37553-5

<a id="rec-2-3-12-10"></a>

### 2.3.12.10 (L1) Set 'Network security: Minimum session security for NTLM SSP based (including secure RPC) servers' to 'Require NTLMv2 session security, Require 128-bit encryption' (Scored)

*PDF pages 253-254*

> **Derived for automation** (not CIS text): Network security: Minimum session security for NTLM SSP based (including secure RPC) servers = Require NTLMv2 session security, Require 128-bit encryption; HKLM\System\CurrentControlSet\Control\Lsa\MSV1_0\NTLMMinServerSec

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines which behaviors are allowed for applications using the NTLM Security Support Provider (SSP). The SSP Interface (SSPI) is used by applications that need authentication services. The setting does not modify how the authentication sequence works but instead require certain behaviors in applications that use the SSPI. The possible values for the Network security: Minimum session security for NTLM SSP based (including secure RPC) servers setting are:

- Require message confidentiality. This option is only available in Windows XP and Windows Server 2003, the connection will fail if encryption is not negotiated. Encryption converts data into a form that is not readable until decrypted.

- Require message integrity. This option is only available in Windows XP and Windows Server 2003, the connection will fail if message integrity is not negotiated. The integrity of a message can be assessed through message signing. Message signing proves that the message has not been tampered with; it attaches a cryptographic signature that identifies the sender and is a numeric representation of the contents of the message.

- Require 128-bit encryption. The connection will fail if strong encryption (128-bit) is not negotiated.

- Require NTLMv2 session security. The connection will fail if the NTLMv2 protocol is not negotiated.

- Not Defined.

The recommended state for this setting is: `Require NTLMv2 session security, Require` `128-bit encryption`.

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

To implement the recommended configuration state, set the following Group Policy setting to `Require NTLMv2 session security, Require 128-bit encryption`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network security: Minimum session security for NTLM SSP based (including secure RPC) servers
```

#### Default Value

No minimum

#### References

1. CCE-37835-6

## 2.3.13 Recovery console

This section contains recommendations related to the recovery console.

<a id="rec-2-3-13-1"></a>

### 2.3.13.1 (L1) Set 'Recovery console: Allow automatic administrative logon' to 'Disabled' (Scored)

*PDF pages 255-256*

> **Derived for automation** (not CIS text): Recovery console: Allow automatic administrative logon = Disabled; HKLM\Software\Microsoft\Windows NT\CurrentVersion\Setup\RecoveryConsole\securitylevel

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

The recovery console is a command-line environment that is used to recover from system problems. If you enable this policy setting, the administrator account is automatically logged on to the recovery console when it is invoked during startup.

The recommended state for this setting is: `Disabled`.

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

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Recovery console: Allow automatic administrative logon
```

#### Default Value

Disabled

#### References

1. CCE-37624-4

<a id="rec-2-3-13-2"></a>

### 2.3.13.2 (L1) Set 'Recovery console: Allow floppy copy and access to all drives and all folders' to 'Disabled' (Scored)

*PDF pages 257-258*

> **Derived for automation** (not CIS text): Recovery console: Allow floppy copy and access to all drives and all folders = Disabled; HKLM\Software\Microsoft\Windows NT\CurrentVersion\Setup\RecoveryConsole\setcommand

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting makes the Recovery Console SET command available, which allows you to set the following recovery console environment variables:

- `AllowWildCards.` Enables wildcard support for some commands (such as the DEL command).

- `AllowAllPaths.` Allows access to all files and folders on the computer.

- `AllowRemovableMedia.` Allows files to be copied to removable media, such as a floppy disk.

- `NoCopyPrompt.` Does not prompt when overwriting an existing file.

The recommended state for this setting is: `Disabled`.

#### Rationale

An attacker who can cause the system to restart into the Recovery Console could steal sensitive data and leave no audit or access trail.

#### Impact

Users who have started a server through the Recovery Console and logged in with the built-in Administrator account will not be able to copy files and folders to a floppy disk.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows NT\CurrentVersion\Setup\RecoveryConsole\setcommand
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Recovery console: Allow floppy copy and access to all drives and all folders
```

#### Default Value

Disabled

#### References

1. CCE-37307-6

## 2.3.14 Shutdown

This section contains recommendations related to the Windows shutdown functionality.

<a id="rec-2-3-14-1"></a>

### 2.3.14.1 (L1) Set 'Shutdown: Allow system to be shut down without having to log on' to 'Disabled' (Scored)

*PDF pages 259-260*

> **Derived for automation** (not CIS text): Shutdown: Allow system to be shut down without having to log on = Disabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System\ShutdownWithoutLogon

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines whether a computer can be shut down when a user is not logged on. If this policy setting is enabled, the shutdown command is available on the Windows logon screen. It is recommended to disable this policy setting to restrict the ability to shut down the computer to users with credentials on the system.

The recommended state for this setting is: `Disabled`.

#### Rationale

Users who can access the console locally could shut down the computer. Attackers could also walk to the local console and restart the server, which would cause a temporary DoS condition. Attackers could also shut down the server and leave all of its applications and services unavailable.

#### Impact

Operators will have to log on to servers to shut them down or restart them.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System\ShutdownWithoutLogon
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Shutdown: Allow system to be shut down without having to log on
```

#### Default Value

Disabled

#### References

1. CCE-36788-8

## 2.3.15 System cryptography

This section is intentionally left blank and exists to ensure the structure of Windows benchmarks is consistent.

## 2.3.16 System objects

This section contains recommendations related to system objects.

<a id="rec-2-3-16-1"></a>

### 2.3.16.1 (L1) Set 'System objects: Require case insensitivity for non- Windows subsystems' to 'Enabled' (Scored)

*PDF pages 261-262*

> **Derived for automation** (not CIS text): System objects: Require case insensitivity for non- Windows subsystems = Enabled; HKLM\System\CurrentControlSet\Control\Session Manager\Kernel\ObCaseInsensitive

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines whether case insensitivity is enforced for all subsystems. The Microsoft Win32' subsystem is case insensitive. However, the kernel supports case sensitivity for other subsystems, such as the Portable Operating System Interface for UNIX (POSIX). Because Windows is case insensitive (but the POSIX subsystem will support case sensitivity), failure to enforce this policy setting makes it possible for a user of the POSIX subsystem to create a file with the same name as another file by using mixed case to label it. Such a situation can block access to these files by another user who uses typical Win32 tools, because only one of the files will be available.

The recommended state for this setting is: `Enabled`.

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

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\System objects: Require case insensitivity for non-Windows subsystems
```

#### Default Value

Enabled

#### References

1. CCE-37885-1

<a id="rec-2-3-16-2"></a>

### 2.3.16.2 (L1) Set 'System objects: Strengthen default permissions of internal system objects (e.g. Symbolic Links)' to 'Enabled' (Scored)

*PDF pages 263-264*

> **Derived for automation** (not CIS text): System objects: Strengthen default permissions of internal system objects (e.g. Symbolic Links) = Enabled; HKLM\System\CurrentControlSet\Control\Session Manager\ProtectionMode

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting determines the strength of the default discretionary access control list (DACL) for objects. The setting helps secure objects that can be located and shared among processes and its default configuration strengthens the DACL, because it allows users who are not administrators to read shared objects but does not allow them to modify any that they did not create.

The recommended state for this setting is: `Enabled`.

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

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\System objects: Strengthen default permissions of internal system objects (e.g. Symbolic Links)
```

#### Default Value

Enabled

#### References

1. CCE-37644-2

## 2.3.17 System settings

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 2.3.18 User Account Control

This section contains recommendations related to User Account Control.

<a id="rec-2-3-18-1"></a>

### 2.3.18.1 (L1) Set 'User Account Control: Admin Approval Mode for the Built-in Administrator account' to 'Enabled' (Scored)

*PDF pages 265-266*

> **Derived for automation** (not CIS text): User Account Control: Admin Approval Mode for the Built-in Administrator account = Enabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System\FilterAdministratorToken

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting controls the behavior of Admin Approval Mode for the built-in Administrator account. The options are:

- Enabled: The built-in Administrator account uses Admin Approval Mode. By default, any operation that requires elevation of privilege will prompt the user to approve the operation.

- Disabled: (Default) The built-in Administrator account runs all applications with full administrative privilege.

The recommended state for this setting is: `Enabled`.

#### Rationale

One of the risks that the User Account Control feature introduced with Windows Vista is trying to mitigate is that of malicious software running under elevated credentials without the user or administrator being aware of its activity. An attack vector for these programs was to discover the password of the account named "Administrator" because that user account was created for all installations of Windows. To address this risk, in Windows Vista the built-in Administrator account is disabled. In a default installation of a new computer, accounts with administrative control over the computer are initially set up in one of two ways:

- If the computer is not joined to a domain, the first user account you create has the equivalent permissions as a local administrator.

- If the computer is joined to a domain, no local administrator accounts are created. The Enterprise or Domain Administrator must log on to the computer and create one if a local administrator account is warranted. Once Windows Vista is installed, the built-in Administrator account may be enabled, but we strongly recommend that this account remain disabled.

#### Impact

Users that log on using the local Administrator account will be prompted for consent whenever a program requests an elevation in privilege.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System\FilterAdministratorToken
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\User Account Control: Admin Approval Mode for the Built-in Administrator account
```

#### Default Value

Disabled

#### References

1. CCE-36494-3

<a id="rec-2-3-18-2"></a>

### 2.3.18.2 (L1) Set 'User Account Control: Allow UIAccess applications to prompt for elevation without using the secure desktop' to 'Disabled' (Scored)

*PDF pages 267-268*

> **Derived for automation** (not CIS text): User Account Control: Allow UIAccess applications to prompt for elevation without using the secure desktop = Disabled; HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System\EnableUIADesktopToggle

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting controls whether User Interface Accessibility (UIAccess or UIA) programs can automatically disable the secure desktop for elevation prompts used by a standard user.

- Enabled: UIA programs, including Windows Remote Assistance, automatically disable the secure desktop for elevation prompts. If you do not disable the "User Account Control: Switch to the secure desktop when prompting for elevation" policy setting, the prompts appear on the interactive user's desktop instead of the secure desktop.

- Disabled: (Default) The secure desktop can be disabled only by the user of the interactive desktop or by disabling the "User Account Control: Switch to the secure desktop when prompting for elevation" policy setting.

The recommended state for this setting is: `Disabled`.

#### Rationale

One of the risks that the UAC feature introduced with Windows Vista is trying to mitigate is that of malicious software running under elevated credentials without the user or administrator being aware of its activity. This setting allows the administrator to perform operations that require elevated privileges while connected via Remote Assistance. This increases security in that organizations can use UAC even when end user support is provided remotely. However, it also reduces security by adding the risk that an administrator might allow an unprivileged user to share elevated privileges for an application that the adminstrator needs to use during the Remote Desktop session.

#### Impact

If you enable this setting, ("User Account Control: Allow UIAccess applications to prompt for elevation without using the secure desktop), requests for elevation are automatically sent to the interactive desktop (not the secure desktop) and also appear on the remote administrator's view of the desktop during a Windows Remote Assistance session, and the remote administrator is able to provide the appropriate credentials for elevation. This setting does not change the behavior of the UAC elevation prompt for administrators.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System\EnableUIADesktopToggle
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\User Account Control: Allow UIAccess applications to prompt for elevation without using the secure desktop
```

#### Default Value

Disabled

#### References

1. CCE-36863-9

<a id="rec-2-3-18-3"></a>

### 2.3.18.3 (L1) Set 'User Account Control: Behavior of the elevation prompt for administrators in Admin Approval Mode' to 'Prompt for consent on the secure desktop' (Scored)

*PDF pages 269-270*

> **Derived for automation** (not CIS text): User Account Control: Behavior of the elevation prompt for administrators in Admin Approval Mode = Prompt for consent on the secure desktop; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System\ConsentPromptBehaviorAdmin

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting controls the behavior of the elevation prompt for administrators. The options are:

- Elevate without prompting: Allows privileged accounts to perform an operation that requires elevation without requiring consent or credentials. Note: Use this option only in the most constrained environments.

- Prompt for credentials on the secure desktop: When an operation requires elevation of privilege, the user is prompted on the secure desktop to enter a privileged user name and password. If the user enters valid credentials, the operation continues with the user's highest available privilege.

- Prompt for consent on the secure desktop: When an operation requires elevation of privilege, the user is prompted on the secure desktop to select either Permit or Deny. If the user selects Permit, the operation continues with the user's highest available privilege.

- Prompt for credentials: When an operation requires elevation of privilege, the user is prompted to enter an administrative user name and password. If the user enters valid credentials, the operation continues with the applicable privilege.

- Prompt for consent: When an operation requires elevation of privilege, the user is prompted to select either Permit or Deny. If the user selects Permit, the operation continues with the user's highest available privilege.

- Prompt for consent for non-Windows binaries: (Default) When an operation for a non-Microsoft application requires elevation of privilege, the user is prompted on the secure desktop to select either Permit or Deny. If the user selects Permit, the operation continues with the user's highest available privilege.

The recommended state for this setting is: `Prompt for consent on the secure desktop`.

#### Rationale

One of the risks that the UAC feature introduced with Windows Vista is trying to mitigate is that of malicious software running under elevated credentials without the user or administrator being aware of its activity. This setting raises awareness to the administrator of elevated privilege operations and permits the administrator to prevent a malicious program from elevating its privilege when the program attempts to do so.

#### Impact

This policy setting controls the behavior of the elevation prompt for administrators.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System\ConsentPromptBehaviorAdmin
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Prompt` `for consent on the secure desktop`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\User Account Control: Behavior of the elevation prompt for administrators in Admin Approval Mode
```

#### Default Value

Prompt for consent for non-Windows binaries

#### References

1. CCE-37029-6

<a id="rec-2-3-18-4"></a>

### 2.3.18.4 (L1) Set 'User Account Control: Behavior of the elevation prompt for standard users' to 'Automatically deny elevation requests' (Scored)

*PDF pages 271-272*

> **Derived for automation** (not CIS text): User Account Control: Behavior of the elevation prompt for standard users = Automatically deny elevation requests; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System\ConsentPromptBehaviorUser

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting controls the behavior of the elevation prompt for standard users. The options are:

 Prompt for credentials: When an operation requires elevation of privilege, the user is prompted to enter an administrative user name and password. If the user enters valid credentials, the operation continues with the applicable privilege.  Automatically deny elevation requests: When an operation requires elevation of privilege, a configurable access denied error message is displayed. An enterprise that is running desktops as standard user may choose this setting to reduce help desk calls.  Prompt for credentials on the secure desktop: (Default) When an operation requires elevation of privilege, the user is prompted on the secure desktop to enter a different user name and password. If the user enters valid credentials, the operation continues with the applicable privilege. Note that this option was introduced in Windows 7 and it is not applicable to computers running Windows Vista or Windows Server 2008.

The recommended state for this setting is: `Automatically deny elevation requests`.

#### Rationale

One of the risks that the User Account Control feature introduced with Windows Vista is trying to mitigate is that of malicious programs running under elevated credentials without the user or administrator being aware of their activity. This setting raises awareness to the user that a program requires the use of elevated privilege operations and requires that the user be able to supply administrative credentials in order for the program to run.

#### Impact

Users will need to provide administrative passwords to be able to run programs with elevated privileges. This could cause an increased load on IT staff while the programs that are impacted are identified and standard operating procedures are modified to support least privilege operations.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System\ConsentPromptBehaviorUser
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to

```
Automatically deny elevation requests:
```

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\User Account Control: Behavior of the elevation prompt for standard users
```

#### Default Value

Prompt for credentials

#### References

1. CCE-36864-7

<a id="rec-2-3-18-5"></a>

### 2.3.18.5 (L1) Set 'User Account Control: Detect application installations and prompt for elevation' to 'Enabled' (Scored)

*PDF pages 273-274*

> **Derived for automation** (not CIS text): User Account Control: Detect application installations and prompt for elevation = Enabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System\EnableInstallerDetection

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting controls the behavior of application installation detection for the computer. The options are:

- Enabled: (Default for home) When an application installation package is detected that requires elevation of privilege, the user is prompted to enter an administrative user name and password. If the user enters valid credentials, the operation continues with the applicable privilege.

- Disabled: (Default for enterprise) Application installation packages are not detected and prompted for elevation. Enterprises that are running standard user desktops and use delegated installation technologies such as Group Policy Software Installation or Systems Management Server (SMS) should disable this policy setting. In this case, installer detection is unnecessary.

The recommended state for this setting is: `Enabled`.

#### Rationale

Some malicious software will attempt to install itself after being given permission to run. For example, malicious software with a trusted application shell. The user may have given permission for the program to run because the program is trusted, but if they are then prompted for installation of an unknown component this provides another way of trapping the software before it can do damage

#### Impact

Users will need to provide administrative passwords to be able to install programs.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System\EnableInstallerDetection
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\User Account Control: Detect application installations and prompt for elevation
```

#### Default Value

Enabled

#### References

1. CCE-36533-8

<a id="rec-2-3-18-6"></a>

### 2.3.18.6 (L1) Set 'User Account Control: Only elevate UIAccess applications that are installed in secure locations' to 'Enabled' (Scored)

*PDF pages 275-276*

> **Derived for automation** (not CIS text): User Account Control: Only elevate UIAccess applications that are installed in secure locations = Enabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System\EnableSecureUIAPaths

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting controls whether applications that request to run with a User Interface Accessibility (UIAccess) integrity level must reside in a secure location in the file system. Secure locations are limited to the following:

- …\Program Files\, including subfolders

- …\Windows\system32\

- …\Program Files (x86)\, including subfolders for 64-bit versions of Windows Note: Windows enforces a public key infrastructure (PKI) signature check on any interactive application that requests to run with a UIAccess integrity level regardless of the state of this security setting. The options are:

- Enabled: (Default) If an application resides in a secure location in the file system, it runs only with UIAccess integrity.

- Disabled: An application runs with UIAccess integrity even if it does not reside in a secure location in the file system.

The recommended state for this setting is: `Enabled`.

#### Rationale

UIAccess Integrity allows an application to bypass User Interface Privilege Isolation (UIPI) restrictions when an application is elevated in privilege from a standard user to an administrator. This is required to support accessibility features such as screen readers that are transmitting user interfaces to alternative forms. A process that is started with UIAccess rights has the following abilities:

- To set the foreground window.

- To drive any application window using SendInput function.

- To use read input for all integrity levels using low-level hooks, raw input, GetKeyState, GetAsyncKeyState, and GetKeyboardInput.

- To set journal hooks.

- To uses AttachThreadInput to attach a thread to a higher integrity input queue.

#### Impact

If the application that requests UIAccess meets the UIAccess setting requirements, Windows Vista starts the application with the ability to bypass most of the UIPI restrictions. If the application does not meet the security restrictions, the application will be started without UIAccess rights and can interact only with applications at the same or lower privilege level.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System\EnableSecureUIAPaths
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\User Account Control: Only elevate UIAccess applications that are installed in secure locations
```

#### Default Value

Enabled

#### References

1. CCE-37057-7

<a id="rec-2-3-18-7"></a>

### 2.3.18.7 (L1) Set 'User Account Control: Run all administrators in Admin Approval Mode' to 'Enabled' (Scored)

*PDF pages 277-278*

> **Derived for automation** (not CIS text): User Account Control: Run all administrators in Admin Approval Mode = Enabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System\EnableLUA

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting controls the behavior of all User Account Control (UAC) policy settings for the computer. If you change this policy setting, you must restart your computer. The options are:

- Enabled: (Default) Admin Approval Mode is enabled. This policy must be enabled and related UAC policy settings must also be set appropriately to allow the built-in Administrator account and all other users who are members of the Administrators group to run in Admin Approval Mode.

- Disabled: Admin Approval Mode and all related UAC policy settings are disabled. Note: If this policy setting is disabled, the Security Center notifies you that the overall security of the operating system has been reduced.

The recommended state for this setting is: `Enabled`.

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

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\User Account Control: Run all administrators in Admin Approval Mode
```

#### Default Value

Enabled

#### References

1. CCE-36869-6

<a id="rec-2-3-18-8"></a>

### 2.3.18.8 (L1) Set 'User Account Control: Switch to the secure desktop when prompting for elevation' to 'Enabled' (Scored)

*PDF pages 279-280*

> **Derived for automation** (not CIS text): User Account Control: Switch to the secure desktop when prompting for elevation = Enabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System\PromptOnSecureDesktop

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting controls whether the elevation request prompt is displayed on the interactive user's desktop or the secure desktop. The options are:

- Enabled: (Default) All elevation requests go to the secure desktop regardless of prompt behavior policy settings for administrators and standard users.

- Disabled: All elevation requests go to the interactive user's desktop. Prompt behavior policy settings for administrators and standard users are used.

The recommended state for this setting is: `Enabled`.

#### Rationale

Elevation prompt dialog boxes can be spoofed, causing users to disclose their passwords to malicious software.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System\PromptOnSecureDesktop
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\User Account Control: Switch to the secure desktop when prompting for elevation
```

#### Default Value

Enabled

#### References

1. CCE-36866-2

<a id="rec-2-3-18-9"></a>

### 2.3.18.9 (L1) Set 'User Account Control: Virtualize file and registry write failures to per-user locations' to 'Enabled' (Scored)

*PDF pages 281-282*

> **Derived for automation** (not CIS text): User Account Control: Virtualize file and registry write failures to per-user locations = Enabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System\EnableVirtualization; HKLM\Software. The options are:

#### Profile Applicability

  Level 1 - Domain Controller   Level 1 - Member Server

#### Description

This policy setting controls whether application write failures are redirected to defined registry and file system locations. This policy setting mitigates applications that run as administrator and write run-time application data to %ProgramFiles%, %Windir%, %Windir%\system32, or HKLM\Software. The options are:

- Enabled: (Default) Application write failures are redirected at run time to defined user locations for both the file system and registry.

- Disabled: Applications that write data to protected locations fail.

The recommended state for this setting is: `Enabled`.

#### Rationale

This setting reduces vulnerabilities by ensuring that legacy applications only write data to permitted locations.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System\EnableVirtualization
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\User Account Control: Virtualize file and registry write failures to per-user locations
```

#### Default Value

Enabled

#### References

1. CCE-37064-3
