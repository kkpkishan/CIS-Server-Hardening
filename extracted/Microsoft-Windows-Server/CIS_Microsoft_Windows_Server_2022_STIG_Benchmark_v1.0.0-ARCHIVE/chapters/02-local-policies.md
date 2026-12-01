# CIS Microsoft Windows Server 2022 STIG Benchmark v1.0.0

[Back to index](../README.md)

## 2 Local Policies

This section contains recommendations for local policies.

## 2.1 Audit Policy

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 2.2 User Rights Assignment

This section contains recommendations for user rights assignments.

<a id="rec-2-2-1"></a>

### 2.2.1 Ensure 'Access Credential Manager as a trusted caller' is set to 'No One' (Automated)

*PDF pages 79-80*

> **Derived for automation** (not CIS text): Access Credential Manager as a trusted caller = No One; STIG WN22-UR-000010

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This security setting is used by Credential Manager during Backup and Restore. No accounts should have this user right, as it is only assigned to Winlogon. Users' saved credentials might be compromised if this user right is assigned to other entities.

The recommended state for this setting is: `No One`.

#### Rationale

If an account is given this right the user of the account may create an application that calls into Credential Manager and is returned the credentials for another user.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `No One`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Access Credential Manager as a trusted caller
```

#### Default Value

No one.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 4.8 Log and Alert on Changes to Administrative Group Membership<br>Configure systems to issue a log entry and alert when an account is added to or removed from any group assigned administrative privileges. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254491
Rule ID:  SV-254491r877392_rule
STIG ID:  WN22-UR-000010
Severity: CAT II
```

<a id="rec-2-2-2"></a>

### 2.2.2 Ensure 'Access this computer from the network' is set to 'Administrators, Authenticated Users, ENTERPRISE DOMAIN CONTROLLERS' (DC only) (Automated)

*PDF pages 81-82*

> **Derived for automation** (not CIS text): Access this computer from the network = Administrators, Authenticated Users, ENTERPRISE DOMAIN CONTROLLERS; STIG WN22-DC-000340

#### Profile Applicability

- Level 1 - Domain Controller

- STIG Domain Controller

#### Description

This policy setting allows other users on the network to connect to the computer and is required by various network protocols that include Server Message Block (SMB)-based protocols, NetBIOS, Common Internet File System (CIFS), and Component Object Model Plus (COM+).

The recommended state for this setting is: `Administrators, Authenticated Users,` `ENTERPRISE DOMAIN CONTROLLERS`.

#### Rationale

Users who can connect from their computer to the network can access resources on target computers for which they have permission. For example, the **Access this** **computer from the network** user right is required for users to connect to shared printers and folders. If this user right is assigned to the `Everyone` group, then anyone will be able to read the files in those shared folders. However, this situation is unlikely for new installations of Windows Server 2003 with Service Pack 1 (SP1), because the default share and NTFS permissions in Windows Server 2003 do not include the `Everyone` group. This vulnerability may have a higher level of risk for computers that you upgrade from Windows NT 4.0 or Windows 2000, because the default permissions for these operating systems are not as restrictive as the default permissions in Windows Server 2003.

#### Impact

If you remove the **Access this computer from the network** user right on Domain Controllers for all users, no one will be able to log on to the domain or use network resources. If you remove this user right on Member Servers, users will not be able to connect to those servers through the network. Successful negotiation of IPsec connections requires that the initiating machine has this right, therefore if using IPsec, it is recommended that it is assigned to the `Authenticated Users` group. If you have installed optional components such as ASP.NET or Internet Information Services (IIS), you may need to assign this user right to additional accounts that are required by those components. It is important to verify that authorized users are assigned this user right for the computers they need to access the network.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, configure the following UI path:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Access this computer from the network
```

#### Default Value

Administrators, Authenticated Users, Enterprise Domain Controllers, Everyone, Pre-Windows 2000 Compatible Access.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254418
Rule ID:  SV-254418r849070_rule
STIG ID:  WN22-DC-000340
Severity: CAT II
```

<a id="rec-2-2-3"></a>

### 2.2.3 Ensure 'Access this computer from the network' is set to 'Administrators, Authenticated Users' (MS only) (Automated)

*PDF pages 83-84*

> **Derived for automation** (not CIS text): Access this computer from the network = Administrators, Authenticated Users; STIG WN22-MS-000070

#### Profile Applicability

- Level 1 - Member Server

- STIG Member Server

#### Description

This policy setting allows other users on the network to connect to the computer and is required by various network protocols that include Server Message Block (SMB)-based protocols, NetBIOS, Common Internet File System (CIFS), and Component Object Model Plus (COM+).

The recommended state for this setting is: `Administrators, Authenticated Users`.

#### Rationale

Users who can connect from their computer to the network can access resources on target computers for which they have permission. For example, the **Access this** **computer from the network** user right is required for users to connect to shared printers and folders. If this user right is assigned to the `Everyone` group, then anyone will be able to read the files in those shared folders. However, this situation is unlikely for new installations of Windows Server 2003 with Service Pack 1 (SP1), because the default share and NTFS permissions in Windows Server 2003 do not include the `Everyone` group. This vulnerability may have a higher level of risk for computers that you upgrade from Windows NT 4.0 or Windows 2000, because the default permissions for these operating systems are not as restrictive as the default permissions in Windows Server 2003.

#### Impact

If you remove the **Access this computer from the network** user right on Domain Controllers for all users, no one will be able to log on to the domain or use network resources. If you remove this user right on Member Servers, users will not be able to connect to those servers through the network. Successful negotiation of IPsec connections requires that the initiating machine has this right, therefore if using IPsec, it is recommended that it is assigned to the `Authenticated Users` group. If you have installed optional components such as ASP.NET or Internet Information Services (IIS), you may need to assign this user right to additional accounts that are required by those components. It is important to verify that authorized users are assigned this user right for the computers they need to access the network.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, configure the following UI path:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Access this computer from the network
```

#### Default Value

Administrators, Backup Operators, Users, Everyone.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254434
Rule ID:  SV-254434r849118_rule
STIG ID:  WN22-MS-000070
Severity: CAT II
```

<a id="rec-2-2-4"></a>

### 2.2.4 Ensure 'Act as part of the operating system' is set to 'No One' (Automated)

*PDF pages 85-86*

> **Derived for automation** (not CIS text): Act as part of the operating system = No One; STIG WN22-UR-000020

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting allows a process to assume the identity of any user and thus gain access to the resources that the user is authorized to access.

The recommended state for this setting is: `No One`.

**Note:** This user right is considered a "sensitive privilege" for the purposes of auditing.

#### Rationale

The **Act as part of the operating system** user right is extremely powerful. Anyone with this user right can take complete control of the computer and erase evidence of their activities.

#### Impact

There should be little or no impact because the **Act as part of the operating system** user right is rarely needed by any accounts other than the `Local System` account, which implicitly has this right.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `No One`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Act as part of the operating system
```

#### Default Value

No one.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254492
Rule ID:  SV-254492r877392_rule
STIG ID:  WN22-UR-000020
Severity: CAT I
```

<a id="rec-2-2-5"></a>

### 2.2.5 Ensure 'Add workstations to domain' is set to 'Administrators' (DC only) (Automated)

*PDF pages 87-88*

> **Derived for automation** (not CIS text): Add workstations to domain = Administrators; STIG WN22-DC-000350

#### Profile Applicability

- Level 1 - Domain Controller

- STIG Domain Controller

#### Description

This policy setting specifies which users can add computer workstations to the domain. For this policy setting to take effect, it must be assigned to the user as part of the **Default Domain Controller Policy** for the domain. A user who has been assigned this right can add up to 10 workstations to the domain. Users who have been assigned the Create Computer Objects permission for an OU or the Computers container in Active Directory can add an unlimited number of computers to the domain, regardless of whether or not they have been assigned the **Add workstations to domain** user right.

In Windows-based networks, the term security principal is defined as a user, group, or computer that is automatically assigned a security identifier to control access to resources. In an Active Directory domain, each computer account is a full security principal with the ability to authenticate and access domain resources. However, some organizations may want to limit the number of computers in an Active Directory environment so that they can consistently track, build, and manage the computers. If users are allowed to add computers to the domain, tracking and management efforts would be hampered. Also, users could perform activities that are more difficult to trace because of their ability to create additional unauthorized domain computers.

The recommended state for this setting is: `Administrators`.

#### Rationale

The **Add workstations to domain** user right presents a moderate vulnerability. Users with this right could add a computer to the domain that is configured in a way that violates organizational security policies. For example, if your organization does not want its users to have administrative privileges on their computers, a user could (re-)install Windows on his or her computer and then add the computer to the domain. The user would know the password for the local Administrator account, and could log on with that account and then add his or her domain account to the local Administrators group.

#### Impact

For organizations that have never allowed users to set up their own computers and add them to the domain, this countermeasure will have no impact. For those that have allowed some or all users to configure their own computers, this countermeasure will force the organization to establish a formal process for these procedures going forward. It will not affect existing domain computers unless they are removed from and re-added to the domain.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Add workstations to domain
```

#### Default Value

Authenticated Users. (All domain users have the ability to add up to 10 computer accounts to an Active Directory domain. These new computer accounts are created in the Computers container.)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254419
Rule ID:  SV-254419r877392_rule
STIG ID:  WN22-DC-000350
Severity: CAT II
```

<a id="rec-2-2-6"></a>

### 2.2.6 Ensure 'Adjust memory quotas for a process' is set to 'Administrators, LOCAL SERVICE, NETWORK SERVICE' (Automated)

*PDF pages 89-90*

> **Derived for automation** (not CIS text): Adjust memory quotas for a process = Administrators, LOCAL SERVICE, NETWORK SERVICE

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows a user to adjust the maximum amount of memory that is available to a process. The ability to adjust memory quotas is useful for system tuning, but it can be abused. In the wrong hands, it could be used to launch a denial of service (DoS) attack.

The recommended state for this setting is: `Administrators, LOCAL SERVICE, NETWORK` `SERVICE`.

**Note:** A Member Server that holds the Web Server (IIS) Role with Web Server Role Service will require a special exception to this recommendation, to allow IIS application pool(s) to be granted this user right.

**Note #2:** A Member Server with Microsoft SQL Server installed will require a special exception to this recommendation for additional SQL-generated entries to be granted this user right.

#### Rationale

A user with the **Adjust memory quotas for a process** user right can reduce the amount of memory that is available to any process, which could cause business-critical network applications to become slow or to fail. In the wrong hands, this privilege could be used to start a denial of service (DoS) attack.

#### Impact

Organizations that have not restricted users to roles with limited privileges will find it difficult to impose this countermeasure. Also, if you have installed optional components such as ASP.NET or IIS, you may need to assign the **Adjust memory quotas for a** **process** user right to additional accounts that are required by those components. Otherwise, this countermeasure should have no impact on most computers. If this user right is necessary for a user account, it can be assigned to a local computer account instead of a domain account.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators, LOCAL SERVICE, NETWORK SERVICE`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Adjust memory quotas for a process
```

#### Default Value

Administrators, LOCAL SERVICE, NETWORK SERVICE.

<a id="rec-2-2-7"></a>

### 2.2.7 Ensure 'Allow log on locally' is set to 'Administrators' (Automated)

*PDF pages 91-92*

> **Derived for automation** (not CIS text): Allow log on locally = Administrators; STIG WN22-UR-000030

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines which users can interactively log on to computers in your environment. Logons that are initiated by pressing the CTRL+ALT+DEL key sequence on the client computer keyboard require this user right. Users who attempt to log on through Terminal Services / Remote Desktop Services or IIS also require this user right.

The recommended state for this setting is: `Administrators`.

**Note:** This user right should generally be restricted to the `Administrators` group. Assign this user right to the `Backup Operators` group if your organization requires that they have this capability.

#### Rationale

Any account with the **Allow log on locally** user right can log on at the console of the computer. If you do not restrict this user right to legitimate users who need to be able to log on to the console of the computer, unauthorized users could download and run malicious software to elevate their privileges.

#### Impact

If you remove these default groups, you could limit the abilities of users who are assigned to specific administrative roles in your environment. You should confirm that delegated activities will not be adversely affected by any changes that you make to the **Allow log on locally** user right.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, configure the following UI path:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Allow log on locally
```

#### Default Value

On Member Servers: Administrators, Backup Operators, Users.

On Domain Controllers: Account Operators, Administrators, Backup Operators, Print Operators.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254493
Rule ID:  SV-254493r849295_rule
STIG ID:  WN22-UR-000030
Severity: CAT II
```

<a id="rec-2-2-8"></a>

### 2.2.8 Ensure 'Allow log on through Remote Desktop Services' is set to 'Administrators' (DC only) (Automated)

*PDF pages 93-94*

> **Derived for automation** (not CIS text): Allow log on through Remote Desktop Services = Administrators; STIG WN22-DC-000360

#### Profile Applicability

- Level 1 - Domain Controller

- STIG Domain Controller

#### Description

This policy setting determines which users or groups have the right to log on as a Remote Desktop Services client. If your organization uses Remote Assistance as part of its help desk strategy, create a group and assign it this user right through Group Policy. If the help desk in your organization does not use Remote Assistance, assign this user right only to the `Administrators` group or use the Restricted Groups feature to ensure that no user accounts are part of the `Remote Desktop Users` group.

Restrict this user right to the `Administrators` group, and possibly the `Remote Desktop` `Users` group, to prevent unwanted users from gaining access to computers on your network by means of the Remote Assistance feature.

The recommended state for this setting is: `Administrators`.

**Note:** A Member Server that holds the Remote Desktop Services Role with Remote Desktop Connection Broker Role Service will require a special exception to this recommendation, to allow the `Authenticated Users` group to be granted this user right.

**Note #2:** The above lists are to be treated as whitelists, which implies that the above principals need not be present for assessment of this recommendation to pass.

**Note #3:** In all versions of Windows Server prior to Server 2008 R2, **Remote Desktop** **Services** was known as **Terminal Services**, so you should substitute the older term if comparing against an older OS.

#### Rationale

Any account with the **Allow log on through Remote Desktop Services** user right can log on to the remote console of the computer. If you do not restrict this user right to legitimate users who need to log on to the console of the computer, unauthorized users could download and run malicious software to elevate their privileges.

#### Impact

Removal of the **Allow log on through Remote Desktop Services** user right from other groups or membership changes in these default groups could limit the abilities of users who perform specific administrative roles in your environment. You should confirm that delegated activities will not be adversely affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, configure the following UI path:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Allow log on through Remote Desktop Services
```

#### Default Value

Administrators.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254420
Rule ID:  SV-254420r849076_rule
STIG ID:  WN22-DC-000360
Severity: CAT II
```

<a id="rec-2-2-9"></a>

### 2.2.9 Ensure 'Allow log on through Remote Desktop Services' is set to 'Administrators, Remote Desktop Users' (MS only) (Automated)

*PDF pages 95-96*

> **Derived for automation** (not CIS text): Allow log on through Remote Desktop Services = Administrators, Remote Desktop Users

#### Profile Applicability

- Level 1 - Member Server

#### Description

This policy setting determines which users or groups have the right to log on as a Remote Desktop Services client. If your organization uses Remote Assistance as part of its help desk strategy, create a group and assign it this user right through Group Policy. If the help desk in your organization does not use Remote Assistance, assign this user right only to the `Administrators` group or use the Restricted Groups feature to ensure that no user accounts are part of the `Remote Desktop Users` group.

Restrict this user right to the `Administrators` group, and possibly the `Remote Desktop` `Users` group, to prevent unwanted users from gaining access to computers on your network by means of the Remote Assistance feature.

The recommended state for this setting is: `Administrators, Remote Desktop Users`.

**Note:** A Member Server that holds the Remote Desktop Services Role with Remote Desktop Connection Broker Role Service will require a special exception to this recommendation, to allow the `Authenticated Users` group to be granted this user right.

**Note #2:** The above lists are to be treated as whitelists, which implies that the above principals need not be present for assessment of this recommendation to pass.

**Note #3:** In all versions of Windows Server prior to Server 2008 R2, **Remote Desktop** **Services** was known as **Terminal Services**, so you should substitute the older term if comparing against an older OS.

#### Rationale

Any account with the **Allow log on through Remote Desktop Services** user right can log on to the remote console of the computer. If you do not restrict this user right to legitimate users who need to log on to the console of the computer, unauthorized users could download and run malicious software to elevate their privileges.

#### Impact

Removal of the **Allow log on through Remote Desktop Services** user right from other groups or membership changes in these default groups could limit the abilities of users who perform specific administrative roles in your environment. You should confirm that delegated activities will not be adversely affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, configure the following UI path:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Allow log on through Remote Desktop Services
```

#### Default Value

Administrators, Remote Desktop Users.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

<a id="rec-2-2-10"></a>

### 2.2.10 Ensure 'Back up files and directories' is set to 'Administrators' (Automated)

*PDF pages 97-98*

> **Derived for automation** (not CIS text): Back up files and directories = Administrators; STIG WN22-UR-000040

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting allows users to circumvent file and directory permissions to back up the system. This user right is enabled only when an application (such as `NTBACKUP`) attempts to access a file or directory through the NTFS file system backup application programming interface (API). Otherwise, the assigned file and directory permissions apply.

The recommended state for this setting is: `Administrators`.

**Note:** This user right is considered a "sensitive privilege" for the purposes of auditing.

#### Rationale

Users who are able to back up data from a computer could take the backup media to a non-domain computer on which they have administrative privileges and restore the data. They could take ownership of the files and view any unencrypted data that is contained within the backup set.

#### Impact

Changes in the membership of the groups that have the **Back up files and directories** user right could limit the abilities of users who are assigned to specific administrative roles in your environment. You should confirm that authorized backup administrators are still able to perform backup operations.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators`.

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Back up files and directories
```

#### Default Value

On Member Servers: Administrators, Backup Operators.

On Domain Controllers: Administrators, Backup Operators, Server Operators.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254494
Rule ID:  SV-254494r877392_rule
STIG ID:  WN22-UR-000040
Severity: CAT II
```

<a id="rec-2-2-11"></a>

### 2.2.11 Ensure 'Change the system time' is set to 'Administrators, LOCAL SERVICE' (Automated)

*PDF pages 99-101*

> **Derived for automation** (not CIS text): Change the system time = Administrators, LOCAL SERVICE

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines which users and groups can change the time and date on the internal clock of the computers in your environment. Users who are assigned this user right can affect the appearance of event logs. When a computer's time setting is changed, logged events reflect the new time, not the actual time that the events occurred.

The recommended state for this setting is: `Administrators, LOCAL SERVICE`.

**Note:** Discrepancies between the time on the local computer and on the Domain Controllers in your environment may cause problems for the Kerberos authentication protocol, which could make it impossible for users to log on to the domain or obtain authorization to access domain resources after they are logged on. Also, problems will occur when Group Policy is applied to client computers if the system time is not synchronized with the Domain Controllers.

#### Rationale

Users who can change the time on a computer could cause several problems. For example, time stamps on event log entries could be made inaccurate, time stamps on files and folders that are created or modified could be incorrect, and computers that belong to a domain may not be able to authenticate themselves or users who try to log on to the domain from them. Also, because the Kerberos authentication protocol requires that the requestor and authenticator have their clocks synchronized within an administrator-defined skew period, an attacker who changes a computer's time may cause that computer to be unable to obtain or grant Kerberos tickets.

The risk from these types of events is mitigated on most Domain Controllers, Member Servers, and end-user computers because the Windows Time service automatically synchronizes time with Domain Controllers in the following ways:

- All client desktop computers and Member Servers use the authenticating Domain Controller as their inbound time partner.

- All Domain Controllers in a domain nominate the Primary Domain Controller (PDC) Emulator operations master as their inbound time partner.

- All PDC Emulator operations masters follow the hierarchy of domains in the selection of their inbound time partner.

- The PDC Emulator operations master at the root of the domain is authoritative for the organization. Therefore it is recommended that you configure this computer to synchronize with a reliable external time server.

This vulnerability becomes much more serious if an attacker is able to change the system time and then stop the Windows Time service or reconfigure it to synchronize with a time server that is not accurate.

#### Impact

There should be no impact, because time synchronization for most organizations should be fully automated for all computers that belong to the domain. Computers that do not belong to the domain should be configured to synchronize with an external source.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators, LOCAL SERVICE`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Change the system time
```

#### Default Value

On Member Servers: Administrators, LOCAL SERVICE.

On Domain Controllers: Administrators, Server Operators, LOCAL SERVICE.

<a id="rec-2-2-12"></a>

### 2.2.12 Ensure 'Change the time zone' is set to 'Administrators, LOCAL SERVICE' (Automated)

*PDF pages 102-102*

> **Derived for automation** (not CIS text): Change the time zone = Administrators, LOCAL SERVICE

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This setting determines which users can change the time zone of the computer. This ability holds no great danger for the computer and may be useful for mobile workers.

The recommended state for this setting is: `Administrators, LOCAL SERVICE`.

#### Rationale

Changing the time zone represents little vulnerability because the system time is not affected. This setting merely enables users to display their preferred time zone while being synchronized with Domain Controllers in different time zones.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators, LOCAL SERVICE`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Change the time zone
```

#### Default Value

Administrators, LOCAL SERVICE.

<a id="rec-2-2-13"></a>

### 2.2.13 Ensure 'Create a pagefile' is set to 'Administrators' (Automated)

*PDF pages 103-104*

> **Derived for automation** (not CIS text): Create a pagefile = Administrators; STIG WN22-UR-000050

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting allows users to change the size of the pagefile. By making the pagefile extremely large or extremely small, an attacker could easily affect the performance of a compromised computer.

The recommended state for this setting is: `Administrators`.

#### Rationale

Users who can change the page file size could make it extremely small or move the file to a highly fragmented storage volume, which could cause reduced computer performance.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Create a pagefile
```

#### Default Value

Administrators.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254495
Rule ID:  SV-254495r877392_rule
STIG ID:  WN22-UR-000050
Severity: CAT II
```

<a id="rec-2-2-14"></a>

### 2.2.14 Ensure 'Create a token object' is set to 'No One' (Automated)

*PDF pages 105-106*

> **Derived for automation** (not CIS text): Create a token object = No One; STIG WN22-UR-000060

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting allows a process to create an access token, which may provide elevated rights to access sensitive data.

The recommended state for this setting is: `No One`.

**Note:** This user right is considered a "sensitive privilege" for the purposes of auditing.

#### Rationale

A user account that is given this user right has complete control over the system and can lead to the system being compromised. It is highly recommended that you do not assign any user accounts this right.

The operating system examines a user's access token to determine the level of the user's privileges. Access tokens are built when users log on to the local computer or connect to a remote computer over a network. When you revoke a privilege, the change is immediately recorded, but the change is not reflected in the user's access token until the next time the user logs on or connects. Users with the ability to create or modify tokens can change the level of access for any currently logged on account. They could escalate their own privileges or create a DoS condition.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `No One`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Create a token object
```

#### Default Value

No one.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254496
Rule ID:  SV-254496r877392_rule
STIG ID:  WN22-UR-000060
Severity: CAT II
```

<a id="rec-2-2-15"></a>

### 2.2.15 Ensure 'Create global objects' is set to 'Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE' (Automated)

*PDF pages 107-108*

> **Derived for automation** (not CIS text): Create global objects = Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE; STIG WN22-UR-000070

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines whether users can create global objects that are available to all sessions. Users can still create objects that are specific to their own session if they do not have this user right.

Users who can create global objects could affect processes that run under other users' sessions. This capability could lead to a variety of problems, such as application failure or data corruption.

The recommended state for this setting is: `Administrators, LOCAL SERVICE, NETWORK` `SERVICE, SERVICE`.

**Note:** A Member Server with Microsoft SQL Server and its optional "Integration Services" component installed will require a special exception to this recommendation for additional SQL-generated entries to be granted this user right.

#### Rationale

Users who can create global objects could affect Windows services and processes that run under other user or system accounts. This capability could lead to a variety of problems, such as application failure, data corruption and elevation of privilege.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Create global objects
```

#### Default Value

Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254497
Rule ID:  SV-254497r877392_rule
STIG ID:  WN22-UR-000070
Severity: CAT II
```

<a id="rec-2-2-16"></a>

### 2.2.16 Ensure 'Create permanent shared objects' is set to 'No One' (Automated)

*PDF pages 109-110*

> **Derived for automation** (not CIS text): Create permanent shared objects = No One; STIG WN22-UR-000080

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This user right is useful to kernel-mode components that extend the object namespace. However, components that run in kernel mode have this user right inherently. Therefore, it is typically not necessary to specifically assign this user right.

The recommended state for this setting is: `No One`.

#### Rationale

Users who have the **Create permanent shared objects** user right could create new shared objects and expose sensitive data to the network.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `No One`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Create permanent shared objects
```

#### Default Value

No one.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254498
Rule ID:  SV-254498r877392_rule
STIG ID:  WN22-UR-000080
Severity: CAT II
```

<a id="rec-2-2-17"></a>

### 2.2.17 Ensure 'Create symbolic links' is set to 'Administrators' (DC only) (Automated)

*PDF pages 111-112*

> **Derived for automation** (not CIS text): Create symbolic links = Administrators

#### Profile Applicability

- Level 1 - Domain Controller

#### Description

This policy setting determines which users can create symbolic links. In Windows Vista, existing NTFS file system objects, such as files and folders, can be accessed by referring to a new kind of file system object called a symbolic link. A symbolic link is a pointer (much like a shortcut or .lnk file) to another file system object, which can be a file, folder, shortcut or another symbolic link. The difference between a shortcut and a symbolic link is that a shortcut only works from within the Windows shell. To other programs and applications, shortcuts are just another file, whereas with symbolic links, the concept of a shortcut is implemented as a feature of the NTFS file system.

Symbolic links can potentially expose security vulnerabilities in applications that are not designed to use them. For this reason, the privilege for creating symbolic links should only be assigned to trusted users. By default, only `Administrators` can create symbolic links.

The recommended state for this setting is: `Administrators`.

#### Rationale

Users who have the **Create symbolic links** user right could inadvertently or maliciously expose your system to symbolic link attacks. Symbolic link attacks can be used to change the permissions on a file, to corrupt data, to destroy data, or as a Denial of Service attack.

#### Impact

In most cases there will be no impact because this is the default configuration. However, on Windows Servers with the Hyper-V server role installed, this user right should also be granted to the special group `Virtual Machines` - otherwise you will not be able to create new virtual machines.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, configure the following UI path:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Create symbolic links
```

#### Default Value

Administrators.

<a id="rec-2-2-18"></a>

### 2.2.18 Ensure 'Create symbolic links' is set to 'Administrators, NT VIRTUAL MACHINE\Virtual Machines' (MS only) (Automated)

*PDF pages 113-114*

> **Derived for automation** (not CIS text): Create symbolic links = Administrators, NT VIRTUAL MACHINE\Virtual Machines

#### Profile Applicability

- Level 1 - Member Server

#### Description

This policy setting determines which users can create symbolic links. In Windows Vista, existing NTFS file system objects, such as files and folders, can be accessed by referring to a new kind of file system object called a symbolic link. A symbolic link is a pointer (much like a shortcut or .lnk file) to another file system object, which can be a file, folder, shortcut or another symbolic link. The difference between a shortcut and a symbolic link is that a shortcut only works from within the Windows shell. To other programs and applications, shortcuts are just another file, whereas with symbolic links, the concept of a shortcut is implemented as a feature of the NTFS file system.

Symbolic links can potentially expose security vulnerabilities in applications that are not designed to use them. For this reason, the privilege for creating symbolic links should only be assigned to trusted users. By default, only `Administrators` can create symbolic links.

The recommended state for this setting is: `Administrators` and (when the Hyper-V Role is installed) `NT VIRTUAL MACHINE\Virtual Machines`.

#### Rationale

Users who have the **Create symbolic links** user right could inadvertently or maliciously expose your system to symbolic link attacks. Symbolic link attacks can be used to change the permissions on a file, to corrupt data, to destroy data, or as a Denial of Service attack.

#### Impact

In most cases there will be no impact because this is the default configuration. However, on Windows Servers with the Hyper-V server role installed, this user right should also be granted to the special group `Virtual Machines` - otherwise you will not be able to create new virtual machines.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, configure the following UI path:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Create symbolic links
```

#### Default Value

Administrators.

<a id="rec-2-2-19"></a>

### 2.2.19 Ensure 'Create symbolic links' is set to 'Administrators, NT VIRTUAL MACHINE\Virtual Machines' (Automated)

*PDF pages 115-116*

> **Derived for automation** (not CIS text): Create symbolic links = Administrators, NT VIRTUAL MACHINE\Virtual Machines; STIG WN22-UR-000090

#### Profile Applicability

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines which users can create symbolic links. In Windows Vista, existing NTFS file system objects, such as files and folders, can be accessed by referring to a new kind of file system object called a symbolic link. A symbolic link is a pointer (much like a shortcut or .lnk file) to another file system object, which can be a file, folder, shortcut or another symbolic link. The difference between a shortcut and a symbolic link is that a shortcut only works from within the Windows shell. To other programs and applications, shortcuts are just another file, whereas with symbolic links, the concept of a shortcut is implemented as a feature of the NTFS file system.

Symbolic links can potentially expose security vulnerabilities in applications that are not designed to use them. For this reason, the privilege for creating symbolic links should only be assigned to trusted users. By default, only `Administrators` can create symbolic links.

The recommended STIG state for this setting is: `Administrators` and (when the Hyper-V Role is installed) `NT VIRTUAL MACHINE\Virtual Machines`.

**Note:** The CIS recommended state for this setting is: `Administrators` and (when the Hyper-V Role is installed) `NT VIRTUAL MACHINE\Virtual Machines` (MS only) and `Administrators` (DC only), which differs from the STIG recommended state.

#### Rationale

Users who have the **Create symbolic links** user right could inadvertently or maliciously expose your system to symbolic link attacks. Symbolic link attacks can be used to change the permissions on a file, to corrupt data, to destroy data, or as a Denial of Service attack.

#### Impact

In most cases there will be no impact because this is the default configuration. However, on Windows Servers with the Hyper-V server role installed, this user right should also be granted to the special group `Virtual Machines` - otherwise you will not be able to create new virtual machines.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, configure the following UI path:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Create symbolic links
```

#### Default Value

Administrators.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254499
Rule ID:  SV-254499r877392_rule
STIG ID:  WN22-UR-000090
Severity: CAT II
```

<a id="rec-2-2-20"></a>

### 2.2.20 Ensure 'Debug programs' is set to 'Administrators' (Automated)

*PDF pages 117-118*

> **Derived for automation** (not CIS text): Debug programs = Administrators; STIG WN22-UR-000100

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines which user accounts will have the right to attach a debugger to any process or to the kernel, which provides complete access to sensitive and critical operating system components. Developers who are debugging their own applications do not need to be assigned this user right; however, developers who are debugging new system components will need it.

The recommended state for this setting is: `Administrators`.

**Note:** This user right is considered a "sensitive privilege" for the purposes of auditing.

#### Rationale

The **Debug programs** user right can be exploited to capture sensitive computer information from system memory, or to access and modify kernel or application structures. Some attack tools exploit this user right to extract hashed passwords and other private security information, or to insert rootkit code. By default, the **Debug** **programs** user right is assigned only to administrators, which helps to mitigate the risk from this vulnerability.

#### Impact

If you revoke this user right, no one will be able to debug programs. However, typical circumstances rarely require this capability on production computers. If a problem arises that requires an application to be debugged on a production server, you can move the server to a different OU temporarily and assign the **Debug programs** user right to a separate Group Policy for that OU.

The service account that is used for the cluster service needs the **Debug programs** user right; if it does not have it, Windows Clustering will fail.

Tools that are used to manage processes will be unable to affect processes that are not owned by the person who runs the tools. For example, the Windows Server 2003 Resource Kit tool `Kill.exe` requires this user right for administrators to terminate processes that they did not start.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Debug programs
```

#### Default Value

Administrators.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 18.2 Ensure Explicit Error Checking is Performed for All In-house Developed Software<br>For in-house developed software, ensure that explicit error checking is performed and documented for all input, including for size, data type, and acceptable ranges or formats. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254500
Rule ID:  SV-254500r877392_rule
STIG ID:  WN22-UR-000100
Severity: CAT I
```

<a id="rec-2-2-21"></a>

### 2.2.21 Ensure 'Deny access to this computer from the network' to include 'Guests' (DC only) (Automated)

*PDF pages 119-120*

> **Derived for automation** (not CIS text): Deny access to this computer from the network' to include 'Guests = to include: Guests; STIG WN22-DC-000370

#### Profile Applicability

- Level 1 - Domain Controller

- STIG Domain Controller

#### Description

This policy setting prohibits users from connecting to a computer from across the network, which would allow users to access and potentially modify data remotely. In high security environments, there should be no need for remote users to access data on a computer. Instead, file sharing should be accomplished through the use of network servers. This user right supersedes the **Access this computer from the network** user right if an account is subject to both policies.

The recommended state for this setting is to include: `Guests`.

**Caution:** Configuring a standalone (non-domain-joined) server as described above may result in an inability to remotely administer the server.

**Note:** The security identifier `Local account and member of Administrators group` is not available in Server 2008 R2 and Server 2012 (non-R2) unless MSKB 2871997 has been installed.

**Note #2:** Configuring a Member Server or standalone server as described above may adversely affect applications that create a local service account and place it in the Administrators group - in which case you must either convert the application to use a domain-hosted service account, or remove `Local account and member of` `Administrators group` from this User Right Assignment. Using a domain-hosted service account is strongly preferred over making an exception to this rule, where possible.

#### Rationale

Users who can log on to the computer over the network can enumerate lists of account names, group names, and shared resources. Users with permission to access shared folders and files can connect over the network and possibly view or modify data.

#### Impact

If you configure the **Deny access to this computer from the network** user right for other groups, you could limit the abilities of users who are assigned to specific administrative roles in your environment. You should verify that delegated tasks will not be negatively affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, configure the following UI path:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Deny access to this computer from the network
```

#### Default Value

Guest.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254421
Rule ID:  SV-254421r849079_rule
STIG ID:  WN22-DC-000370
Severity: CAT II
```

<a id="rec-2-2-22"></a>

### 2.2.22 Ensure 'Deny access to this computer from the network' to include 'Guests, Local account and member of Administrators group' (MS only) (Automated)

*PDF pages 121-122*

> **Derived for automation** (not CIS text): Deny access to this computer from the network' to include 'Guests, Local account and member of Administrators group = to include: Guests, Local account and member of Administrators group

#### Profile Applicability

- Level 1 - Member Server

#### Description

This policy setting prohibits users from connecting to a computer from across the network, which would allow users to access and potentially modify data remotely. In high security environments, there should be no need for remote users to access data on a computer. Instead, file sharing should be accomplished through the use of network servers. This user right supersedes the **Access this computer from the network** user right if an account is subject to both policies.

The recommended state for this setting is to include: `Guests, Local account and` `member of Administrators group`.

**Caution:** Configuring a standalone (non-domain-joined) server as described above may result in an inability to remotely administer the server.

**Note:** The security identifier `Local account and member of Administrators group` is not available in Server 2008 R2 and Server 2012 (non-R2) unless MSKB 2871997 has been installed.

**Note #2:** Configuring a Member Server or standalone server as described above may adversely affect applications that create a local service account and place it in the Administrators group - in which case you must either convert the application to use a domain-hosted service account, or remove `Local account and member of` `Administrators group` from this User Right Assignment. Using a domain-hosted service account is strongly preferred over making an exception to this rule, where possible.

#### Rationale

Users who can log on to the computer over the network can enumerate lists of account names, group names, and shared resources. Users with permission to access shared folders and files can connect over the network and possibly view or modify data.

#### Impact

If you configure the **Deny access to this computer from the network** user right for other groups, you could limit the abilities of users who are assigned to specific administrative roles in your environment. You should verify that delegated tasks will not be negatively affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, configure the following UI path:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Deny access to this computer from the network
```

#### Default Value

No one.

<a id="rec-2-2-23"></a>

### 2.2.23 Ensure 'Deny access to this computer from the network' to include 'Guests, Enterprise Admins Group, Domains Admins Group, Local account, and member of Administrators group' (STIG MS only) (Automated)

*PDF pages 123-124*

> **Derived for automation** (not CIS text): Deny access to this computer from the network' to include 'Guests, Enterprise Admins Group, Domains Admins Group, Local account, and member of Administrators group = Guests, Local account, and member of Administrators group, which differs from the STIG recommended state; STIG WN22-MS-000080

#### Profile Applicability

- STIG Member Server

#### Description

This policy setting prohibits users from connecting to a computer from across the network, which would allow users to access and potentially modify data remotely. In high security environments, there should be no need for remote users to access data on a computer. Instead, file sharing should be accomplished through the use of network servers. This user right supersedes the **Access this computer from the network** user right if an account is subject to both policies.

The recommended STIG state for this setting is to include: `Guests, Enterprise Admins`

```
Group, Domains Admins Group, Local account, and member of Administrators
```

`group`.

**Note:** The CIS recommended state for this setting is: `Guests, Local account, and` `member of Administrators group`, which differs from the STIG recommended state.

**Caution:** Configuring a standalone (non-domain-joined) server as described above may result in an inability to remotely administer the server.

**Note:** The security identifier `Local account and member of Administrators group` is not available in Server 2008 R2 and Server 2012 (non-R2) unless MSKB 2871997 has been installed.

**Note #2:** Configuring a Member Server or standalone server as described above may adversely affect applications that create a local service account and place it in the Administrators group - in which case you must either convert the application to use a domain-hosted service account, or remove `Local account and member of` `Administrators group` from this User Right Assignment. Using a domain-hosted service account is strongly preferred over making an exception to this rule, where possible.

#### Rationale

Users who can log on to the computer over the network can enumerate lists of account names, group names, and shared resources. Users with permission to access shared folders and files can connect over the network and possibly view or modify data.

#### Impact

If you configure the **Deny access to this computer from the network** user right for other groups, you could limit the abilities of users who are assigned to specific administrative roles in your environment. You should verify that delegated tasks will not be negatively affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, configure the following UI path:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Deny access to this computer from the network
```

#### Default Value

No one.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254435
Rule ID:  SV-254435r849121_rule
STIG ID:  WN22-MS-000080
Severity: CAT II
```

<a id="rec-2-2-24"></a>

### 2.2.24 Ensure 'Deny log on as a batch job' to include 'Guests' (Automated)

*PDF pages 125-126*

> **Derived for automation** (not CIS text): Deny log on as a batch job' to include 'Guests = to include: Guests; STIG WN22-DC-000380

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

#### Description

This policy setting determines which accounts will not be able to log on to the computer as a batch job. A batch job is not a batch (.bat) file, but rather a batch-queue facility. Accounts that use the Task Scheduler to schedule jobs need this user right.

This user right supersedes the **Log on as a batch job** user right, which could be used to allow accounts to schedule jobs that consume excessive system resources. Such an occurrence could cause a DoS condition. Failure to assign this user right to the recommended accounts can be a security risk.

The recommended state for this setting is to include: `Guests`.

#### Rationale

Accounts that have the **Log on as a batch job** user right could be used to schedule jobs that could consume excessive computer resources and cause a DoS condition.

#### Impact

If you assign the **Deny log on as a batch job** user right to other accounts, you could deny users who are assigned to specific administrative roles the ability to perform their required job activities. You should confirm that delegated tasks will not be affected adversely.

For example, if you assign this user right to the `IWAM_`(ComputerName) account, the MSM Management Point will fail. On a newly installed computer that runs Windows Server 2003 this account does not belong to the `Guests` group, but on a computer that was upgraded from Windows 2000 this account is a member of the `Guests` group. Therefore, it is important that you understand which accounts belong to any groups that you assign the **Deny log on as a batch job** user right.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Guests`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Deny log on as a batch job
```

#### Default Value

No one.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254422
Rule ID:  SV-254422r849082_rule
STIG ID:  WN22-DC-000380
Severity: CAT II
```

<a id="rec-2-2-25"></a>

### 2.2.25 Ensure 'Deny log on as a batch job' to include 'Guests, Enterprise Admins Group, and Domain Admins Group' (STIG MS only) (Automated)

*PDF pages 127-128*

> **Derived for automation** (not CIS text): Deny log on as a batch job' to include 'Guests, Enterprise Admins Group, and Domain Admins Group = Guests for both Domain Controllers and Member Servers, which differs from the STIG recommended state; STIG WN22-MS-000090

#### Profile Applicability

- STIG Member Server

#### Description

This policy setting determines which accounts will not be able to log on to the computer as a batch job. A batch job is not a batch (.bat) file, but rather a batch-queue facility. Accounts that use the Task Scheduler to schedule jobs need this user right.

This user right supersedes the **Log on as a batch job** user right, which could be used to allow accounts to schedule jobs that consume excessive system resources. Such an occurrence could cause a DoS condition. Failure to assign this user right to the recommended accounts can be a security risk.

The recommended STIG state for this setting is to include: `Guests, Enterprise Admins` `Group, and Domain Admins Group`.

**Note:** The CIS recommended state for this setting is: `Guests` for both Domain Controllers and Member Servers, which differs from the STIG recommended state.

#### Rationale

Accounts that have the **Log on as a batch job** user right could be used to schedule jobs that could consume excessive computer resources and cause a DoS condition.

#### Impact

If you assign the **Deny log on as a batch job** user right to other accounts, you could deny users who are assigned to specific administrative roles the ability to perform their required job activities. You should confirm that delegated tasks will not be affected adversely.

For example, if you assign this user right to the `IWAM_`(ComputerName) account, the MSM Management Point will fail. On a newly installed computer that runs Windows Server 2003 this account does not belong to the `Guests` group, but on a computer that was upgraded from Windows 2000 this account is a member of the `Guests` group. Therefore, it is important that you understand which accounts belong to any groups that you assign the **Deny log on as a batch job** user right.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Guests, Enterprise Admins Group, and Domain Admins Group`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Deny log on as a batch job
```

#### Default Value

No one.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254436
Rule ID:  SV-254436r849124_rule
STIG ID:  WN22-MS-000090
Severity: CAT II
```

<a id="rec-2-2-26"></a>

### 2.2.26 Ensure 'Deny log on as a service' to include 'Guests' (Automated)

*PDF pages 129-129*

> **Derived for automation** (not CIS text): Deny log on as a service' to include 'Guests = to include: Guests

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This security setting determines which service accounts are prevented from registering a process as a service. This user right supersedes the **Log on as a service** user right if an account is subject to both policies.

The recommended state for this setting is to include: `Guests`.

**Note:** This security setting does not apply to the `System`, `Local Service`, or `Network` `Service` accounts.

#### Rationale

Accounts that can log on as a service could be used to configure and start new unauthorized services, such as a keylogger or other malicious software. The benefit of the specified countermeasure is somewhat reduced by the fact that only users with administrative privileges can install and configure services, and an attacker who has already attained that level of access could configure the service to run with the `System` account.

#### Impact

If you assign the **Deny log on as a service** user right to specific accounts, services may not be able to start and a DoS condition could result.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Guests`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Deny log on as a service
```

#### Default Value

No one.

<a id="rec-2-2-27"></a>

### 2.2.27 Ensure 'Deny log on as a service' to include 'No one' (STIG DC only) (Automated)

*PDF pages 130-131*

> **Derived for automation** (not CIS text): Deny log on as a service' to include 'No one = Guests for both Domain Controllers and Member Servers, which differs from the STIG recommended state; STIG WN22-DC-000390

#### Profile Applicability

- STIG Domain Controller

#### Description

This security setting determines which service accounts are prevented from registering a process as a service. This user right supersedes the **Log on as a service** user right if an account is subject to both policies.

The recommended STIG state for this setting is to include: `Guests`.

**Note:** The CIS recommended state for this setting is: `Guests` for both Domain Controllers and Member Servers, which differs from the STIG recommended state.

**Note #2:** This security setting does not apply to the `System`, `Local Service`, or `Network` `Service` accounts.

#### Rationale

Accounts that can log on as a service could be used to configure and start new unauthorized services, such as a keylogger or other malicious software. The benefit of the specified countermeasure is somewhat reduced by the fact that only users with administrative privileges can install and configure services, and an attacker who has already attained that level of access could configure the service to run with the `System` account.

#### Impact

If you assign the **Deny log on as a service** user right to specific accounts, services may not be able to start and a DoS condition could result.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Guests`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Deny log on as a service
```

#### Default Value

No one.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254423
Rule ID:  SV-254423r849085_rule
STIG ID:  WN22-DC-000390
Severity: CAT II
```

<a id="rec-2-2-28"></a>

### 2.2.28 Ensure 'Deny log on as a service' to include 'Enterprise Admins Group and Domain Admins Group' (STIG MS only) (Automated)

*PDF pages 132-133*

> **Derived for automation** (not CIS text): Deny log on as a service' to include 'Enterprise Admins Group and Domain Admins Group = Guests for both Domain Controllers and Member Servers, which differs from the STIG recommended state; STIG WN22-MS-000100

#### Profile Applicability

- STIG Member Server

#### Description

This security setting determines which service accounts are prevented from registering a process as a service. This user right supersedes the **Log on as a service** user right if an account is subject to both policies.

The recommended STIG state for this setting is to include: `Enterprise Admins Group` `and Domain Admins Group`.

**Note:** The CIS recommended state for this setting is: `Guests` for both Domain Controllers and Member Servers, which differs from the STIG recommended state.

**Note #2:** This security setting does not apply to the `System`, `Local Service`, or `Network` `Service` accounts.

#### Rationale

Accounts that can log on as a service could be used to configure and start new unauthorized services, such as a keylogger or other malicious software. The benefit of the specified countermeasure is somewhat reduced by the fact that only users with administrative privileges can install and configure services, and an attacker who has already attained that level of access could configure the service to run with the `System` account.

#### Impact

If you assign the **Deny log on as a service** user right to specific accounts, services may not be able to start and a DoS condition could result.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Enterprise Admins Group and Domain Admins Group`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Deny log on as a service
```

#### Default Value

No one.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254437
Rule ID:  SV-254437r890547_rule
STIG ID:  WN22-MS-000100
Severity: CAT II
```

<a id="rec-2-2-29"></a>

### 2.2.29 Ensure 'Deny log on locally' to include 'Guests' (Automated)

*PDF pages 134-134*

> **Derived for automation** (not CIS text): Deny log on locally' to include 'Guests = to include: Guests

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This security setting determines which users are prevented from logging on at the computer. This policy setting supersedes the **Allow log on locally** policy setting if an account is subject to both policies.

The recommended state for this setting is to include: `Guests`.

**Important:** If you apply this security policy to the `Everyone` group, no one will be able to log on locally.

#### Rationale

Any account with the ability to log on locally could be used to log on at the console of the computer. If this user right is not restricted to legitimate users who need to log on to the console of the computer, unauthorized users might download and run malicious software that elevates their privileges.

#### Impact

If you assign the **Deny log on locally** user right to additional accounts, you could limit the abilities of users who are assigned to specific roles in your environment. However, this user right should explicitly be assigned to the `ASPNET` account on computers that run IIS 6.0. You should confirm that delegated activities will not be adversely affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Guests`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Deny log on locally
```

#### Default Value

No one.

<a id="rec-2-2-30"></a>

### 2.2.30 Ensure 'Deny log on locally' to include 'Guests' (STIG DC only) (Automated)

*PDF pages 135-136*

> **Derived for automation** (not CIS text): Deny log on locally' to include 'Guests = Guests for both Domain Controllers and Member Servers, which differs from the STIG recommended state; STIG WN22-DC-000400

#### Profile Applicability

- STIG Domain Controller

#### Description

This security setting determines which users are prevented from logging on at the computer. This policy setting supersedes the **Allow log on locally** policy setting if an account is subject to both policies.

The recommended STIG state for this setting is to include: `Guests`.

**Note:** The CIS recommended state for this setting is: `Guests` for both Domain Controllers and Member Servers, which differs from the STIG recommended state.

#### Rationale

Any account with the ability to log on locally could be used to log on at the console of the computer. If this user right is not restricted to legitimate users who need to log on to the console of the computer, unauthorized users might download and run malicious software that elevates their privileges.

#### Impact

If you assign the **Deny log on locally** user right to additional accounts, you could limit the abilities of users who are assigned to specific roles in your environment. However, this user right should explicitly be assigned to the `ASPNET` account on computers that run IIS 6.0. You should confirm that delegated activities will not be adversely affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Guests`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Deny log on locally
```

#### Default Value

No one.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254424
Rule ID:  SV-254424r849088_rule
STIG ID:  WN22-DC-000400
Severity: CAT II
```

<a id="rec-2-2-31"></a>

### 2.2.31 Ensure 'Deny log on locally' to include 'Guests, Enterprise Admins group, and Domain Admins group' (STIG MS only) (Automated)

*PDF pages 137-138*

> **Derived for automation** (not CIS text): Deny log on locally' to include 'Guests, Enterprise Admins group, and Domain Admins group = to include: Guests, Enterprise Admins group, and Domain Admins group; STIG WN22-MS-000110

#### Profile Applicability

- STIG Member Server

#### Description

This security setting determines which users are prevented from logging on at the computer. This policy setting supersedes the **Allow log on locally** policy setting if an account is subject to both policies.

The recommended state for this setting is to include: `Guests, Enterprise Admins` `group, and Domain Admins group`.

**Important:** If you apply this security policy to the `Everyone` group, no one will be able to log on locally.

**Note:** The CIS recommended state for this setting is: `Guests`, which differs from the STIG recommended state.

#### Rationale

Any account with the ability to log on locally could be used to log on at the console of the computer. If this user right is not restricted to legitimate users who need to log on to the console of the computer, unauthorized users might download and run malicious software that elevates their privileges.

#### Impact

If you assign the **Deny log on locally** user right to additional accounts, you could limit the abilities of users who are assigned to specific roles in your environment. However, this user right should explicitly be assigned to the `ASPNET` account on computers that run IIS 6.0. You should confirm that delegated activities will not be adversely affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Guests, Enterprise Admins group, and Domain Admins group`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Deny log on locally
```

#### Default Value

No one.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254438
Rule ID:  SV-254438r849130_rule
STIG ID:  WN22-MS-000110
Severity: CAT II
```

<a id="rec-2-2-32"></a>

### 2.2.32 Ensure 'Deny log on through Remote Desktop Services' to include 'Guests' (DC only) (Automated)

*PDF pages 139-140*

> **Derived for automation** (not CIS text): Deny log on through Remote Desktop Services' to include 'Guests = to include: Guests; STIG WN22-DC-000410

#### Profile Applicability

- Level 1 - Domain Controller

- STIG Domain Controller

#### Description

This policy setting determines whether users can log on as Remote Desktop clients. After the baseline Member Server is joined to a domain environment, there is no need to use local accounts to access the server from the network. Domain accounts can access the server for administration and end-user processing. This user right supersedes the **Allow log on through Remote Desktop Services** user right if an account is subject to both policies.

The recommended state for this setting is to include: `Guests`.

**Caution:** Configuring a standalone (non-domain-joined) server as described above may result in an inability to remotely administer the server.

**Note:** The security identifier `Local account` is not available in Server 2008 R2 and Server 2012 (non-R2) unless MSKB 2871997 has been installed.

**Note #2:** In all versions of Windows Server prior to Server 2008 R2, **Remote Desktop** **Services** was known as **Terminal Services**, so you should substitute the older term if comparing against an older OS.

#### Rationale

Any account with the right to log on through Remote Desktop Services could be used to log on to the remote console of the computer. If this user right is not restricted to legitimate users who need to log on to the console of the computer, unauthorized users might download and run malicious software that elevates their privileges.

#### Impact

If you assign the **Deny log on through Remote Desktop Services** user right to other groups, you could limit the abilities of users who are assigned to specific administrative roles in your environment. Accounts that have this user right will be unable to connect to the computer through either Remote Desktop Services or Remote Assistance. You should confirm that delegated tasks will not be negatively impacted.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, configure the following UI path:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Deny log on through Remote Desktop Services
```

#### Default Value

No one.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254425
Rule ID:  SV-254425r849091_rule
STIG ID:  WN22-DC-000410
Severity: CAT II
```

<a id="rec-2-2-33"></a>

### 2.2.33 Ensure 'Deny log on through Remote Desktop Services' is set to 'Guests, Local account' (MS only) (Automated)

*PDF pages 141-142*

> **Derived for automation** (not CIS text): Deny log on through Remote Desktop Services = Guests, Local account

#### Profile Applicability

- Level 1 - Member Server

#### Description

This policy setting determines whether users can log on as Remote Desktop clients. After the baseline Member Server is joined to a domain environment, there is no need to use local accounts to access the server from the network. Domain accounts can access the server for administration and end-user processing. This user right supersedes the **Allow log on through Remote Desktop Services** user right if an account is subject to both policies.

The recommended state for this setting is: `Guests, Local account`.

**Caution:** Configuring a standalone (non-domain-joined) server as described above may result in an inability to remotely administer the server.

**Note:** The security identifier `Local account` is not available in Server 2008 R2 and Server 2012 (non-R2) unless MSKB 2871997 has been installed.

**Note #2:** In all versions of Windows Server prior to Server 2008 R2, **Remote Desktop** **Services** was known as **Terminal Services**, so you should substitute the older term if comparing against an older OS.

#### Rationale

Any account with the right to log on through Remote Desktop Services could be used to log on to the remote console of the computer. If this user right is not restricted to legitimate users who need to log on to the console of the computer, unauthorized users might download and run malicious software that elevates their privileges.

#### Impact

If you assign the **Deny log on through Remote Desktop Services** user right to other groups, you could limit the abilities of users who are assigned to specific administrative roles in your environment. Accounts that have this user right will be unable to connect to the computer through either Remote Desktop Services or Remote Assistance. You should confirm that delegated tasks will not be negatively impacted.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, configure the following UI path:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Deny log on through Remote Desktop Services
```

#### Default Value

No one.

<a id="rec-2-2-34"></a>

### 2.2.34 Ensure 'Deny log on through Remote Desktop Services' is set to 'Guests, Local account, Enterprise Admins Group, and Domain Admins Group' (STIG MS only) (Automated)

*PDF pages 143-144*

> **Derived for automation** (not CIS text): Deny log on through Remote Desktop Services = Guests, Local account, Enterprise Admins Group, and Domain Admins Group; STIG WN22-MS-000120

#### Profile Applicability

- STIG Member Server

#### Description

This policy setting determines whether users can log on as Remote Desktop clients. After the baseline Member Server is joined to a domain environment, there is no need to use local accounts to access the server from the network. Domain accounts can access the server for administration and end-user processing. This user right supersedes the **Allow log on through Remote Desktop Services** user right if an account is subject to both policies.

The recommended STIG state for this setting is: `Guests, Local account, Enterprise` `Admins Group, and Domain Admins Group`.

**Note:** The CIS recommended state for this setting is: `Guests and Local account`, which differs from the STIG recommended state.

**Caution:** Configuring a standalone (non-domain-joined) server as described above may result in an inability to remotely administer the server.

**Note:** The security identifier `Local account` is not available in Server 2008 R2 and Server 2012 (non-R2) unless MSKB 2871997 has been installed.

**Note #2:** In all versions of Windows Server prior to Server 2008 R2, **Remote Desktop** **Services** was known as **Terminal Services**, so you should substitute the older term if comparing against an older OS.

#### Rationale

Any account with the right to log on through Remote Desktop Services could be used to log on to the remote console of the computer. If this user right is not restricted to legitimate users who need to log on to the console of the computer, unauthorized users might download and run malicious software that elevates their privileges.

#### Impact

If you assign the **Deny log on through Remote Desktop Services** user right to other groups, you could limit the abilities of users who are assigned to specific administrative roles in your environment. Accounts that have this user right will be unable to connect to the computer through either Remote Desktop Services or Remote Assistance. You should confirm that delegated tasks will not be negatively impacted.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, configure the following UI path:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Deny log on through Remote Desktop Services
```

#### Default Value

No one.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254439
Rule ID:  SV-254439r849133_rule
STIG ID:  WN22-MS-000120
Severity: CAT II
```

<a id="rec-2-2-35"></a>

### 2.2.35 Ensure 'Enable computer and user accounts to be trusted for delegation' is set to 'Administrators' (DC only) (Automated)

*PDF pages 145-146*

> **Derived for automation** (not CIS text): Enable computer and user accounts to be trusted for delegation = Administrators; STIG WN22-DC-000420

#### Profile Applicability

- Level 1 - Domain Controller

- STIG Domain Controller

#### Description

This policy setting allows users to change the Trusted for Delegation setting on a computer object in Active Directory. Abuse of this privilege could allow unauthorized users to impersonate other users on the network.

The recommended state for this setting is: `Administrators`.

**Note:** This user right is considered a "sensitive privilege" for the purposes of auditing.

#### Rationale

Misuse of the **Enable computer and user accounts to be trusted for delegation** user right could allow unauthorized users to impersonate other users on the network. An attacker could exploit this privilege to gain access to network resources and make it difficult to determine what has happened after a security incident.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, configure the following UI path:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Enable computer and user accounts to be trusted for delegation
```

#### Default Value

Administrators.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 4.1 Maintain Inventory of Administrative Accounts<br>Use automated tools to inventory all administrative accounts, including domain and local accounts, to ensure that only authorized individuals have elevated privileges. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254426
Rule ID:  SV-254426r877392_rule
STIG ID:  WN22-DC-000420
Severity: CAT II
```

<a id="rec-2-2-36"></a>

### 2.2.36 Ensure 'Enable computer and user accounts to be trusted for delegation' is set to 'No One' (MS only) (Automated)

*PDF pages 147-148*

> **Derived for automation** (not CIS text): Enable computer and user accounts to be trusted for delegation = No One; STIG WN22-MS-000130

#### Profile Applicability

- Level 1 - Member Server

- STIG Member Server

#### Description

This policy setting allows users to change the Trusted for Delegation setting on a computer object in Active Directory. Abuse of this privilege could allow unauthorized users to impersonate other users on the network.

The recommended state for this setting is: `No One`.

**Note:** This user right is considered a "sensitive privilege" for the purposes of auditing.

#### Rationale

Misuse of the **Enable computer and user accounts to be trusted for delegation** user right could allow unauthorized users to impersonate other users on the network. An attacker could exploit this privilege to gain access to network resources and make it difficult to determine what has happened after a security incident.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, configure the following UI path:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Enable computer and user accounts to be trusted for delegation
```

#### Default Value

No one.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 4.1 Maintain Inventory of Administrative Accounts<br>Use automated tools to inventory all administrative accounts, including domain and local accounts, to ensure that only authorized individuals have elevated privileges. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254440
Rule ID:  SV-254440r877392_rule
STIG ID:  WN22-MS-000130
Severity: CAT II
```

<a id="rec-2-2-37"></a>

### 2.2.37 Ensure 'Force shutdown from a remote system' is set to 'Administrators' (Automated)

*PDF pages 149-150*

> **Derived for automation** (not CIS text): Force shutdown from a remote system = Administrators; STIG WN22-UR-000110

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting allows users to shut down Windows Vista-based or newer computers from remote locations on the network. Anyone who has been assigned this user right can cause a denial of service (DoS) condition, which would make the computer unavailable to service user requests. Therefore, it is recommended that only highly trusted administrators be assigned this user right.

The recommended state for this setting is: `Administrators`.

#### Rationale

Any user who can shut down a computer could cause a DoS condition to occur. Therefore, this user right should be tightly restricted.

#### Impact

If you remove the **Force shutdown from a remote system** user right from the Server Operators group you could limit the abilities of users who are assigned to specific administrative roles in your environment. You should confirm that delegated activities will not be adversely affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Force shutdown from a remote system
```

#### Default Value

On Member Servers: Administrators.

On Domain Controllers: Administrators, Server Operators.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 4.1 Maintain Inventory of Administrative Accounts<br>Use automated tools to inventory all administrative accounts, including domain and local accounts, to ensure that only authorized individuals have elevated privileges. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254501
Rule ID:  SV-254501r877392_rule
STIG ID:  WN22-UR-000110
Severity: CAT II
```

<a id="rec-2-2-38"></a>

### 2.2.38 Ensure 'Generate security audits' is set to 'LOCAL SERVICE, NETWORK SERVICE' (Automated)

*PDF pages 151-152*

> **Derived for automation** (not CIS text): Generate security audits = LOCAL SERVICE, NETWORK SERVICE; STIG WN22-UR-000120

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines which users or processes can generate audit records in the Security log.

The recommended state for this setting is: `LOCAL SERVICE, NETWORK SERVICE`.

**Note:** This user right is considered a "sensitive privilege" for the purposes of auditing.

**Note #2:** A Member Server that holds the Web Server (IIS) Role with Web Server Role Service will require a special exception to this recommendation, to allow IIS application pool(s) to be granted this user right.

**Note #3:** A Member Server that holds the Active Directory Federation Services Role will require a special exception to this recommendation, to allow the `NT SERVICE\ADFSSrv` and `NT SERVICE\DRS` services, as well as the associated Active Directory Federation Services service account, to be granted this user right.

#### Rationale

An attacker could use this capability to create a large number of audited events, which would make it more difficult for a system administrator to locate any illicit activity. Also, if the event log is configured to overwrite events as needed, any evidence of unauthorized activities could be overwritten by a large number of unrelated events.

#### Impact

On most computers, this is the default configuration and there will be no negative impact. However, if you have installed the Web Server (IIS) Role with Web Services Role Service, you will need to allow the IIS application pool(s) to be granted this user right.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `LOCAL` `SERVICE, NETWORK SERVICE`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Generate security audits
```

#### Default Value

LOCAL SERVICE, NETWORK SERVICE.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254502
Rule ID:  SV-254502r877392_rule
STIG ID:  WN22-UR-000120
Severity: CAT II
```

<a id="rec-2-2-39"></a>

### 2.2.39 Ensure 'Impersonate a client after authentication' is set to 'Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE' (DC only) (Automated)

*PDF pages 153-154*

> **Derived for automation** (not CIS text): Impersonate a client after authentication = Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE; STIG WN22-UR-000130

#### Profile Applicability

- Level 1 - Domain Controller

- STIG Domain Controller

#### Description

The policy setting allows programs that run on behalf of a user to impersonate that user (or another specified account) so that they can act on behalf of the user. If this user right is required for this kind of impersonation, an unauthorized user will not be able to convince a client to connect—for example, by remote procedure call (RPC) or named pipes—to a service that they have created to impersonate that client, which could elevate the unauthorized user's permissions to administrative or system levels.

Services that are started by the Service Control Manager have the built-in Service group added by default to their access tokens. COM servers that are started by the COM infrastructure and configured to run under a specific account also have the Service group added to their access tokens. As a result, these processes are assigned this user right when they are started.

Also, a user can impersonate an access token if any of the following conditions exist:

- The access token that is being impersonated is for this user.

- The user, in this logon session, logged on to the network with explicit credentials to create the access token.

- The requested level is less than Impersonate, such as Anonymous or Identify.

An attacker with the **Impersonate a client after authentication** user right could create a service, trick a client to make them connect to the service, and then impersonate that client to elevate the attacker's level of access to that of the client.

The recommended state for this setting is: `Administrators, LOCAL SERVICE, NETWORK` `SERVICE, SERVICE`.

**Note:** This user right is considered a "sensitive privilege" for the purposes of auditing.

**Note #2:** A Member Server with Microsoft SQL Server and its optional "Integration Services" component installed will require a special exception to this recommendation for additional SQL-generated entries to be granted this user right.

#### Rationale

An attacker with the **Impersonate a client after authentication** user right could create a service, trick a client to make them connect to the service, and then impersonate that client to elevate the attacker's level of access to that of the client.

#### Impact

In most cases this configuration will have no impact. If you have installed the Web Server (IIS) Role with Web Services Role Service, you will need to also assign the user right to `IIS_IUSRS`.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, configure the following UI path:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Impersonate a client after authentication
```

#### Default Value

Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254503
Rule ID:  SV-254503r877392_rule
STIG ID:  WN22-UR-000130
Severity: CAT II
```

<a id="rec-2-2-40"></a>

### 2.2.40 Ensure 'Impersonate a client after authentication' is set to 'Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE' and (when the Web Server (IIS) Role with Web Services Role Service is installed) 'IIS_IUSRS' (MS only) (Automated)

*PDF pages 155-156*

> **Derived for automation** (not CIS text): Impersonate a client after authentication = Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE' and (when the Web Server (IIS) Role with Web Services Role Service is installed) 'IIS_IUSRS

#### Profile Applicability

- Level 1 - Member Server

#### Description

The policy setting allows programs that run on behalf of a user to impersonate that user (or another specified account) so that they can act on behalf of the user. If this user right is required for this kind of impersonation, an unauthorized user will not be able to convince a client to connect—for example, by remote procedure call (RPC) or named pipes—to a service that they have created to impersonate that client, which could elevate the unauthorized user's permissions to administrative or system levels.

Services that are started by the Service Control Manager have the built-in Service group added by default to their access tokens. COM servers that are started by the COM infrastructure and configured to run under a specific account also have the Service group added to their access tokens. As a result, these processes are assigned this user right when they are started.

Also, a user can impersonate an access token if any of the following conditions exist:

- The access token that is being impersonated is for this user.

- The user, in this logon session, logged on to the network with explicit credentials to create the access token.

- The requested level is less than Impersonate, such as Anonymous or Identify.

An attacker with the **Impersonate a client after authentication** user right could create a service, trick a client to make them connect to the service, and then impersonate that client to elevate the attacker's level of access to that of the client.

The recommended state for this setting is: `Administrators, LOCAL SERVICE, NETWORK` `SERVICE, SERVICE` and (when the Web Server (IIS) Role with Web Services Role Service is installed) `IIS_IUSRS`.

**Note:** This user right is considered a "sensitive privilege" for the purposes of auditing.

**Note #2:** A Member Server with Microsoft SQL Server and its optional "Integration Services" component installed will require a special exception to this recommendation for additional SQL-generated entries to be granted this user right.

#### Rationale

An attacker with the **Impersonate a client after authentication** user right could create a service, trick a client to make them connect to the service, and then impersonate that client to elevate the attacker's level of access to that of the client.

#### Impact

In most cases this configuration will have no impact. If you have installed the Web Server (IIS) Role with Web Services Role Service, you will need to also assign the user right to `IIS_IUSRS`.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, configure the following UI path:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Impersonate a client after authentication
```

#### Default Value

Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE.

<a id="rec-2-2-41"></a>

### 2.2.41 Ensure 'Impersonate a client after authentication' is set to 'Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE' (STIG MS only) (Automated)

*PDF pages 157-158*

> **Derived for automation** (not CIS text): Impersonate a client after authentication = Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE; STIG WN22-UR-000130

#### Profile Applicability

- STIG Member Server

#### Description

The policy setting allows programs that run on behalf of a user to impersonate that user (or another specified account) so that they can act on behalf of the user. If this user right is required for this kind of impersonation, an unauthorized user will not be able to convince a client to connect—for example, by remote procedure call (RPC) or named pipes—to a service that they have created to impersonate that client, which could elevate the unauthorized user's permissions to administrative or system levels.

Services that are started by the Service Control Manager have the built-in Service group added by default to their access tokens. COM servers that are started by the COM infrastructure and configured to run under a specific account also have the Service group added to their access tokens. As a result, these processes are assigned this user right when they are started.

Also, a user can impersonate an access token if any of the following conditions exist:

- The access token that is being impersonated is for this user.

- The user, in this logon session, logged on to the network with explicit credentials to create the access token.

- The requested level is less than Impersonate, such as Anonymous or Identify.

An attacker with the **Impersonate a client after authentication** user right could create a service, trick a client to make them connect to the service, and then impersonate that client to elevate the attacker's level of access to that of the client.

The recommended STIG state for this setting is: `Administrators, LOCAL SERVICE,` `NETWORK SERVICE, SERVICE`.

**Note:** The CIS recommended state for this setting is: `Administrators, LOCAL SERVICE,` `NETWORK SERVICE, SERVICE` and (when the Web Server (IIS) Role with Web Services Role Service is installed) `IIS_IUSRS` (MS), which differs from the STIG recommended state.

**Note:** This user right is considered a "sensitive privilege" for the purposes of auditing.

**Note #2:** A Member Server with Microsoft SQL Server and its optional "Integration Services" component installed will require a special exception to this recommendation for additional SQL-generated entries to be granted this user right.

#### Rationale

An attacker with the **Impersonate a client after authentication** user right could create a service, trick a client to make them connect to the service, and then impersonate that client to elevate the attacker's level of access to that of the client.

#### Impact

In most cases this configuration will have no impact. If you have installed the Web Server (IIS) Role with Web Services Role Service, you will need to also assign the user right to `IIS_IUSRS`.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, configure the following UI path:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Impersonate a client after authentication
```

#### Default Value

Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254503
Rule ID:  SV-254503r877392_rule
STIG ID:  WN22-UR-000130
Severity: CAT II
```

<a id="rec-2-2-42"></a>

### 2.2.42 Ensure 'Increase scheduling priority' is set to 'Administrators, Window Manager\Window Manager Group' (Automated)

*PDF pages 159-159*

> **Derived for automation** (not CIS text): Increase scheduling priority = Administrators, Window Manager\Window Manager Group

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines whether users can increase the base priority class of a process. (It is not a privileged operation to increase relative priority within a priority class.) This user right is not required by administrative tools that are supplied with the operating system but might be required by software development tools.

The recommended state for this setting is: `Administrators, Window Manager\Window` `Manager Group`.

#### Rationale

A user who is assigned this user right could increase the scheduling priority of a process to Real-Time, which would leave little processing time for all other processes and could lead to a DoS condition.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators, Window Manager\Window Manager Group`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Increase scheduling priority
```

#### Default Value

On Windows Server 2016 or older: Administrators.

On Windows Server 2019 or newer: Administrators, Window Manager\Window Manager Group.

<a id="rec-2-2-43"></a>

### 2.2.43 Ensure 'Increase scheduling priority' is set to 'Administrators' (STIG only) (Automated)

*PDF pages 160-161*

> **Derived for automation** (not CIS text): Increase scheduling priority = Administrators; STIG WN22-UR-000140

#### Profile Applicability

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines whether users can increase the base priority class of a process. (It is not a privileged operation to increase relative priority within a priority class.) This user right is not required by administrative tools that are supplied with the operating system but might be required by software development tools.

The recommended STIG state for this setting is: `Administrators`.

**Note:** The CIS recommended state for this setting is: `Administrators, Window` `Manager\Window Manager Group`, which differs from the STIG recommended state.

#### Rationale

A user who is assigned this user right could increase the scheduling priority of a process to Real-Time, which would leave little processing time for all other processes and could lead to a DoS condition.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Increase scheduling priority
```

#### Default Value

On Windows Server 2016 or older: Administrators.

On Windows Server 2019 or newer: Administrators, Window Manager\Window Manager Group.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254504
Rule ID:  SV-254504r877392_rule
STIG ID:  WN22-UR-000140
Severity: CAT II
```

<a id="rec-2-2-44"></a>

### 2.2.44 Ensure 'Load and unload device drivers' is set to 'Administrators' (Automated)

*PDF pages 162-163*

> **Derived for automation** (not CIS text): Load and unload device drivers = Administrators; STIG WN22-UR-000150

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting allows users to dynamically load a new device driver on a system. An attacker could potentially use this capability to install malicious code that appears to be a device driver. This user right is required for users to add local printers or printer drivers in Windows Vista.

The recommended state for this setting is: `Administrators`.

**Note:** This user right is considered a "sensitive privilege" for the purposes of auditing.

#### Rationale

Device drivers run as highly privileged code. A user who has the **Load and unload** **device drivers** user right could unintentionally install malicious code that masquerades as a device driver. Administrators should exercise greater care and install only drivers with verified digital signatures.

#### Impact

If you remove the **Load and unload device drivers** user right from the `Print` `Operators` group or other accounts you could limit the abilities of users who are assigned to specific administrative roles in your environment. You should ensure that delegated tasks will not be negatively affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Load and unload device drivers
```

#### Default Value

On Member Servers: Administrators.

On Domain Controllers: Administrators, Print Operators.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254505
Rule ID:  SV-254505r877392_rule
STIG ID:  WN22-UR-000150
Severity: CAT II
```

<a id="rec-2-2-45"></a>

### 2.2.45 Ensure 'Lock pages in memory' is set to 'No One' (Automated)

*PDF pages 164-165*

> **Derived for automation** (not CIS text): Lock pages in memory = No One; STIG WN22-UR-000160

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting allows a process to keep data in physical memory, which prevents the system from paging the data to virtual memory on disk. If this user right is assigned, significant degradation of system performance can occur.

The recommended state for this setting is: `No One`.

**Note:** A Member Server with Microsoft SQL Server installed will require a special exception to this recommendation for additional SQL-generated entries to be granted this user right.

#### Rationale

Users with the **Lock pages in memory** user right could assign physical memory to several processes, which could leave little or no RAM for other processes and result in a DoS condition.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `No One`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Lock pages in memory
```

#### Default Value

No one.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254506
Rule ID:  SV-254506r877392_rule
STIG ID:  WN22-UR-000160
Severity: CAT II
```

<a id="rec-2-2-46"></a>

### 2.2.46 Ensure 'Log on as a batch job' is set to 'Administrators' (DC Only) (Automated)

*PDF pages 166-166*

> **Derived for automation** (not CIS text): Log on as a batch job = Administrators

#### Profile Applicability

- Level 2 - Domain Controller

#### Description

This policy setting allows accounts to log on using the task scheduler service. Because the task scheduler is often used for administrative purposes, it may be needed in enterprise environments. However, its use should be restricted in high security environments to prevent misuse of system resources or to prevent attackers from using the right to launch malicious code after gaining user level access to a computer.

The recommended state for this setting is: `Administrators`.

#### Rationale

The **Log on as a batch job** user right presents a low-risk vulnerability. For most organizations, the default settings are sufficient.

#### Impact

If you configure the **Log on as a batch job** setting through domain-based Group Policies, the computer will not be able to assign the user right to accounts that are used for scheduled jobs in the Task Scheduler. If you install optional components such as ASP.NET or IIS, you might need to assign this user right to additional accounts that are required by those components. For example, IIS requires assignment of this user right to the `IIS_WPG` group and the `IUSR_`(ComputerName), `ASPNET`, and `IWAM_`(ComputerName) accounts. If this user right is not assigned to this group and these accounts, IIS will be unable to run some COM objects that are necessary for proper functionality.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Log on as a batch job
```

#### Default Value

Administrators, Backup Operators.

<a id="rec-2-2-47"></a>

### 2.2.47 Ensure 'Log on as a batch job' is set to 'Administrators' (DC Only) (Automated)

*PDF pages 167-167*

> **Derived for automation** (not CIS text): Log on as a batch job = Administrators

#### Profile Applicability

- Level 2 - Domain Controller

#### Description

This policy setting allows accounts to log on using the task scheduler service. Because the task scheduler is often used for administrative purposes, it may be needed in enterprise environments. However, its use should be restricted in high security environments to prevent misuse of system resources or to prevent attackers from using the right to launch malicious code after gaining user level access to a computer.

The recommended state for this setting is: `Administrators`.

#### Rationale

The **Log on as a batch job** user right presents a low-risk vulnerability. For most organizations, the default settings are sufficient.

#### Impact

If you configure the **Log on as a batch job** setting through domain-based Group Policies, the computer will not be able to assign the user right to accounts that are used for scheduled jobs in the Task Scheduler. If you install optional components such as ASP.NET or IIS, you might need to assign this user right to additional accounts that are required by those components. For example, IIS requires assignment of this user right to the `IIS_WPG` group and the `IUSR_`(ComputerName), `ASPNET`, and `IWAM_`(ComputerName) accounts. If this user right is not assigned to this group and these accounts, IIS will be unable to run some COM objects that are necessary for proper functionality.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators`:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Log on as a batch job
```

#### Default Value

Administrators, Backup Operators.

<a id="rec-2-2-48"></a>

### 2.2.48 Ensure 'Manage auditing and security log' is set to 'Administrators' and (when Exchange is running in the environment) 'Exchange Servers' (DC only) (Automated)

*PDF pages 168-169*

> **Derived for automation** (not CIS text): Manage auditing and security log = Administrators' and (when Exchange is running in the environment) 'Exchange Servers; STIG WN22-UR-000170

#### Profile Applicability

- Level 1 - Domain Controller

- STIG Domain Controller

#### Description

This policy setting determines which users can change the auditing options for files and directories and clear the Security log.

For environments running Microsoft Exchange Server, the `Exchange Servers` group must possess this privilege on Domain Controllers to properly function. Given this, DCs that grant the `Exchange Servers` group this privilege also conform to this benchmark. If the environment does not use Microsoft Exchange Server, then this privilege should be limited to only `Administrators` on DCs.

The recommended state for this setting is: `Administrators` and (when Exchange is running in the environment) `Exchange Servers`.

**Note:** This user right is considered a "sensitive privilege" for the purposes of auditing.

#### Rationale

The ability to manage the Security event log is a powerful user right and it should be closely guarded. Anyone with this user right can clear the Security log to erase important evidence of unauthorized activity.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, configure the following UI path:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Manage auditing and security log
```

#### Default Value

Administrators.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254507
Rule ID:  SV-254507r849337_rule
STIG ID:  WN22-UR-000170
Severity: CAT II
```

<a id="rec-2-2-49"></a>

### 2.2.49 Ensure 'Manage auditing and security log' is set to 'Administrators' (MS only) (Automated)

*PDF pages 170-171*

> **Derived for automation** (not CIS text): Manage auditing and security log = Administrators; STIG WN22-UR-000170

#### Profile Applicability

- Level 1 - Member Server

- STIG Member Server

#### Description

This policy setting determines which users can change the auditing options for files and directories and clear the Security log.

For environments running Microsoft Exchange Server, the `Exchange Servers` group must possess this privilege on Domain Controllers to properly function. Given this, DCs that grant the `Exchange Servers` group this privilege also conform to this benchmark. If the environment does not use Microsoft Exchange Server, then this privilege should be limited to only `Administrators` on DCs.

The recommended state for this setting is: `Administrators`.

**Note:** This user right is considered a "sensitive privilege" for the purposes of auditing.

#### Rationale

The ability to manage the Security event log is a powerful user right and it should be closely guarded. Anyone with this user right can clear the Security log to erase important evidence of unauthorized activity.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, configure the following UI path:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Manage auditing and security log
```

#### Default Value

Administrators.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254507
Rule ID:  SV-254507r849337_rule
STIG ID:  WN22-UR-000170
Severity: CAT II
```

<a id="rec-2-2-50"></a>

### 2.2.50 Ensure 'Modify an object label' is set to 'No One' (Automated)

*PDF pages 172-172*

> **Derived for automation** (not CIS text): Modify an object label = No One

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This privilege determines which user accounts can modify the integrity label of objects, such as files, registry keys, or processes owned by other users. Processes running under a user account can modify the label of an object owned by that user to a lower level without this privilege.

The recommended state for this setting is: `No One`.

#### Rationale

By modifying the integrity label of an object owned by another user a malicious user may cause them to execute code at a higher level of privilege than intended.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `No One`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Modify an object label
```

#### Default Value

No one.

<a id="rec-2-2-51"></a>

### 2.2.51 Ensure 'Modify firmware environment values' is set to 'Administrators' (Automated)

*PDF pages 173-174*

> **Derived for automation** (not CIS text): Modify firmware environment values = Administrators; STIG WN22-UR-000180

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting allows users to configure the system-wide environment variables that affect hardware configuration. This information is typically stored in the Last Known Good Configuration. Modification of these values and could lead to a hardware failure that would result in a denial of service condition.

The recommended state for this setting is: `Administrators`.

**Note:** This user right is considered a "sensitive privilege" for the purposes of auditing.

#### Rationale

Anyone who is assigned the **Modify firmware environment values** user right could configure the settings of a hardware component to cause it to fail, which could lead to data corruption or a DoS condition.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Modify firmware environment values
```

#### Default Value

Administrators.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254508
Rule ID:  SV-254508r877392_rule
STIG ID:  WN22-UR-000180
Severity: CAT II
```

<a id="rec-2-2-52"></a>

### 2.2.52 Ensure 'Perform volume maintenance tasks' is set to 'Administrators' (Automated)

*PDF pages 175-176*

> **Derived for automation** (not CIS text): Perform volume maintenance tasks = Administrators; STIG WN22-UR-000190

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting allows users to manage the system's volume or disk configuration, which could allow a user to delete a volume and cause data loss as well as a denial-of-service condition.

The recommended state for this setting is: `Administrators`.

**Note:** A Member Server with Microsoft SQL Server installed will require a special exception to this recommendation for the account that runs the SQL Server service to be granted this user right.

#### Rationale

A user who is assigned the **Perform volume maintenance tasks** user right could delete a volume, which could result in the loss of data or a DoS condition.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Perform volume maintenance tasks
```

#### Default Value

Administrators.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254509
Rule ID:  SV-254509r877392_rule
STIG ID:  WN22-UR-000190
Severity: CAT II
```

<a id="rec-2-2-53"></a>

### 2.2.53 Ensure 'Profile single process' is set to 'Administrators' (Automated)

*PDF pages 177-178*

> **Derived for automation** (not CIS text): Profile single process = Administrators; STIG WN22-UR-000200

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines which users can use tools to monitor the performance of non-system processes. Typically, you do not need to configure this user right to use the Microsoft Management Console (MMC) Performance snap-in. However, you do need this user right if System Monitor is configured to collect data using Windows Management Instrumentation (WMI). Restricting the **Profile single process** user right prevents intruders from gaining additional information that could be used to mount an attack on the system.

The recommended state for this setting is: `Administrators`.

#### Rationale

The **Profile single process** user right presents a moderate vulnerability. An attacker with this user right could monitor a computer's performance to help identify critical processes that they might wish to attack directly. The attacker may also be able to determine what processes run on the computer so that they could identify countermeasures that they may need to avoid, such as antivirus software, an intrusion-detection system, or which other users are logged on to a computer.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Profile single process
```

#### Default Value

Administrators.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254510
Rule ID:  SV-254510r877392_rule
STIG ID:  WN22-UR-000200
Severity: CAT II
```

<a id="rec-2-2-54"></a>

### 2.2.54 Ensure 'Profile system performance' is set to 'Administrators, NT SERVICE\WdiServiceHost' (Automated)

*PDF pages 179-179*

> **Derived for automation** (not CIS text): Profile system performance = Administrators, NT SERVICE\WdiServiceHost

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows users to use tools to view the performance of different system processes, which could be abused to allow attackers to determine a system's active processes and provide insight into the potential attack surface of the computer.

The recommended state for this setting is: `Administrators, NT` `SERVICE\WdiServiceHost`.

#### Rationale

The **Profile system performance** user right poses a moderate vulnerability. Attackers with this user right could monitor a computer's performance to help identify critical processes that they might wish to attack directly. Attackers may also be able to determine what processes are active on the computer so that they could identify countermeasures that they may need to avoid, such as antivirus software or an intrusion detection system.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators, NT SERVICE\WdiServiceHost`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Profile system performance
```

#### Default Value

Windows Server 2008 (non-R2): Administrators.

Windows Server 2008 R2 or newer: Administrators, NT SERVICE\WdiServiceHost.

<a id="rec-2-2-55"></a>

### 2.2.55 Ensure 'Replace a process level token' is set to 'LOCAL SERVICE, NETWORK SERVICE' (Automated)

*PDF pages 180-181*

> **Derived for automation** (not CIS text): Replace a process level token = LOCAL SERVICE, NETWORK SERVICE

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows one process or service to start another service or process with a different security access token, which can be used to modify the security access token of that sub-process and result in the escalation of privileges.

The recommended state for this setting is: `LOCAL SERVICE, NETWORK SERVICE`.

**Note:** This user right is considered a "sensitive privilege" for the purposes of auditing.

**Note #2:** A Member Server that holds the Web Server (IIS) Role with Web Server Role Service will require a special exception to this recommendation, to allow IIS application pool(s) to be granted this user right.

**Note #3:** A Member Server with Microsoft SQL Server installed will require a special exception to this recommendation for additional SQL-generated entries to be granted this user right.

#### Rationale

Users with the **Replace a process level token** privilege are able to start processes as other users whose credentials they know. They could use this method to hide their unauthorized actions on the computer. (On Windows 2000-based computers, use of the **Replace a process level token** user right also requires the user to have the **Adjust** **memory quotas for a process** user right that is discussed earlier in this section.)

#### Impact

On most computers, this is the default configuration and there will be no negative impact. However, if you have installed the Web Server (IIS) Role with Web Services Role Service, you will need to allow the IIS application pool(s) to be granted this User Right Assignment.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `LOCAL` `SERVICE, NETWORK SERVICE`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Replace a process level token
```

#### Default Value

LOCAL SERVICE, NETWORK SERVICE.

<a id="rec-2-2-56"></a>

### 2.2.56 Ensure 'Restore files and directories' is set to 'Administrators' (Automated)

*PDF pages 182-183*

> **Derived for automation** (not CIS text): Restore files and directories = Administrators; STIG WN22-UR-000210

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines which users can bypass file, directory, registry, and other persistent object permissions when restoring backed up files and directories on computers that run Windows Vista (or newer) in your environment. This user right also determines which users can set valid security principals as object owners; it is similar to the **Back up files and directories** user right.

The recommended state for this setting is: `Administrators`.

**Note:** This user right is considered a "sensitive privilege" for the purposes of auditing.

#### Rationale

An attacker with the **Restore files and directories** user right could restore sensitive data to a computer and overwrite data that is more recent, which could lead to loss of important data, data corruption, or a denial of service. Attackers could overwrite executable files that are used by legitimate administrators or system services with versions that include malicious software to grant themselves elevated privileges, compromise data, or install backdoors for continued access to the computer.

**Note:** Even if the following countermeasure is configured, an attacker could still restore data to a computer in a domain that is controlled by the attacker. Therefore, it is critical that organizations carefully protect the media that is used to back up data.

#### Impact

If you remove the **Restore files and directories** user right from the `Backup Operators` group and other accounts you could make it impossible for users who have been delegated specific tasks to perform those tasks. You should verify that this change won't negatively affect the ability of your organization's personnel to do their jobs.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Restore files and directories
```

#### Default Value

On Member Servers: Administrators, Backup Operators.

On Domain Controllers: Administrators, Backup Operators, Server Operators.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254511
Rule ID:  SV-254511r877392_rule
STIG ID:  WN22-UR-000210
Severity: CAT II
```

<a id="rec-2-2-57"></a>

### 2.2.57 Ensure 'Shut down the system' is set to 'Administrators' (Automated)

*PDF pages 184-185*

> **Derived for automation** (not CIS text): Shut down the system = Administrators

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines which users who are logged on locally to the computers in your environment can shut down the operating system with the Shut Down command. Misuse of this user right can result in a denial of service condition.

The recommended state for this setting is: `Administrators`.

#### Rationale

The ability to shut down Domain Controllers and Member Servers should be limited to a very small number of trusted Administrators. Although the **Shut down the system** user right requires the ability to log on to the server, you should be very careful about which accounts and groups you allow to shut down a Domain Controller or Member Server.

When a Domain Controller is shut down, it is no longer available to process logons, serve Group Policy, and answer Lightweight Directory Access Protocol (LDAP) queries. If you shut down Domain Controllers that possess Flexible Single Master Operations (FSMO) roles, you can disable key domain functionality, such as processing logons for new passwords — one of the functions of the Primary Domain Controller (PDC) Emulator role.

#### Impact

The impact of removing these default groups from the **Shut down the system** user right could limit the delegated abilities of assigned roles in your environment. You should confirm that delegated activities will not be adversely affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Shut down the system
```

#### Default Value

On Member Servers: Administrators, Backup Operators.

On Domain Controllers: Administrators, Backup Operators, Server Operators, Print Operators.

<a id="rec-2-2-58"></a>

### 2.2.58 Ensure 'Synchronize directory service data' is set to 'No One' (DC only) (Automated)

*PDF pages 186-186*

> **Derived for automation** (not CIS text): Synchronize directory service data = No One

#### Profile Applicability

- Level 1 - Domain Controller

#### Description

This security setting determines which users and groups have the authority to synchronize all directory service data. This is also known as Active Directory synchronization.

The recommended state for this setting is: `No One`.

#### Rationale

The **Synchronize directory service data** user right affects Domain Controllers; only Domain Controllers should be able to synchronize directory service data. Domain Controllers have this user right inherently, because the synchronization process runs in the context of the `System` account on Domain Controllers. Attackers who have this user right can view all information stored within the directory. They could then use some of that information to facilitate additional attacks or expose sensitive data, such as direct telephone numbers or physical addresses.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `No One`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Synchronize directory service data
```

#### Default Value

No one.

<a id="rec-2-2-59"></a>

### 2.2.59 Ensure 'Take ownership of files or other objects' is set to 'Administrators' (Automated)

*PDF pages 187-188*

> **Derived for automation** (not CIS text): Take ownership of files or other objects = Administrators; STIG WN22-UR-000220

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting allows users to take ownership of files, folders, registry keys, processes, or threads. This user right bypasses any permissions that are in place to protect objects to give ownership to the specified user.

The recommended state for this setting is: `Administrators`.

**Note:** This user right is considered a "sensitive privilege" for the purposes of auditing.

#### Rationale

Any users with the **Take ownership of files or other objects** user right can take control of any object, regardless of the permissions on that object, and then make any changes they wish to that object. Such changes could result in exposure of data, corruption of data, or a DoS condition.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Take ownership of files or other objects
```

#### Default Value

Administrators.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254512
Rule ID:  SV-254512r877392_rule
STIG ID:  WN22-UR-000220
Severity: CAT II
```

## 2.3 Security Options

This section contains recommendations for security options.

## 2.3.1 Accounts

This section contains recommendations related to default accounts.

<a id="rec-2-3-1-1"></a>

### 2.3.1.1 Ensure 'Accounts: Block Microsoft accounts' is set to 'Users can't add or log on with Microsoft accounts' (Automated)

*PDF pages 190-191*

> **Derived for automation** (not CIS text): Accounts: Block Microsoft accounts = Users can't add or log on with Microsoft accounts; HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:NoConnectedUser

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting prevents users from adding new Microsoft accounts on this computer.

The recommended state for this setting is: `Users can't add or log on with Microsoft` `accounts`.

#### Rationale

Organizations that want to effectively implement identity management policies and maintain firm control of what accounts are used to log onto their computers will probably want to block Microsoft accounts. Organizations may also need to block Microsoft accounts in order to meet the requirements of compliance standards that apply to their information systems.

#### Impact

Users will not be able to log onto the computer with their Microsoft account.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:NoConnectedUser
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Users` `can't add or log on with Microsoft accounts`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Accounts: Block Microsoft accounts
```

#### Default Value

Users are able to use Microsoft accounts with Windows.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16.2 Configure Centralized Point of Authentication<br>Configure access for all accounts through as few centralized points of authentication as possible, including network, security, and cloud systems. |  | ● | ● |

<a id="rec-2-3-1-2"></a>

### 2.3.1.2 Ensure 'Accounts: Guest account status' is set to 'Disabled' (MS only) (Automated)

*PDF pages 192-193*

> **Derived for automation** (not CIS text): Accounts: Guest account status = Disabled

#### Profile Applicability

- Level 1 - Member Server

#### Description

This policy setting determines whether the Guest account is enabled or disabled. The Guest account allows unauthenticated network users to gain access to the system.

The recommended state for this setting is: `Disabled`.

**Note:** This setting will have no impact when applied to the Domain Controllers organizational unit via group policy because Domain Controllers have no local account database. It can be configured at the domain level via group policy, similar to account lockout and password policy settings.

#### Rationale

The default Guest account allows unauthenticated network users to log on as Guest with no password. These unauthorized users could access any resources that are accessible to the Guest account over the network. This capability means that any network shares with permissions that allow access to the Guest account, the Guests group, or the Everyone group will be accessible over the network, which could lead to the exposure or corruption of data.

#### Impact

All network users will need to authenticate before they can access shared resources. If you disable the Guest account and the Network Access: Sharing and Security Model option is set to Guest Only, network logons, such as those performed by the Microsoft Network Server (SMB Service), will fail. This policy setting should have little impact on most organizations because it is the default setting in Microsoft Windows 2000, Windows XP, and Windows Server™ 2003.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Accounts: Guest account status
```

#### Default Value

Disabled.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.7 Manage Default Accounts on Enterprise Assets and Software<br>Manage default accounts on enterprise assets and software, such as root, administrator, and other pre-configured vendor accounts. Example implementations can include: disabling default accounts or making them unusable. | ● | ● | ● |
| v7 | 16.8 Disable Any Unassociated Accounts<br>Disable any account that cannot be associated with a business process or business owner. | ● | ● | ● |

<a id="rec-2-3-1-3"></a>

### 2.3.1.3 Ensure 'Accounts: Guest account status' is set to 'Disabled' (STIG DC & MS only) (Automated)

*PDF pages 194-195*

> **Derived for automation** (not CIS text): Accounts: Guest account status = Disabled; STIG WN22-SO-000010

#### Profile Applicability

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines whether the Guest account is enabled or disabled. The Guest account allows unauthenticated network users to gain access to the system.

The recommended STIG state for this setting is: `Disabled`.

**Note:** The CIS recommended state for this setting is: `Disabled` on Member servers only, which differs from the STIG recommended state.

**Note #2:** This setting will have no impact when applied to the Domain Controllers organizational unit via group policy because Domain Controllers have no local account database. It can be configured at the domain level via group policy, similar to account lockout and password policy settings.

#### Rationale

The default Guest account allows unauthenticated network users to log on as Guest with no password. These unauthorized users could access any resources that are accessible to the Guest account over the network. This capability means that any network shares with permissions that allow access to the Guest account, the Guests group, or the Everyone group will be accessible over the network, which could lead to the exposure or corruption of data.

#### Impact

All network users will need to authenticate before they can access shared resources. If you disable the Guest account and the Network Access: Sharing and Security Model option is set to Guest Only, network logons, such as those performed by the Microsoft Network Server (SMB Service), will fail. This policy setting should have little impact on most organizations because it is the default setting in Microsoft Windows 2000, Windows XP, and Windows Server™ 2003.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Accounts: Guest account status
```

#### Default Value

Disabled.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.7 Manage Default Accounts on Enterprise Assets and Software<br>Manage default accounts on enterprise assets and software, such as root, administrator, and other pre-configured vendor accounts. Example implementations can include: disabling default accounts or making them unusable. | ● | ● | ● |
| v7 | 16.8 Disable Any Unassociated Accounts<br>Disable any account that cannot be associated with a business process or business owner. | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254445
Rule ID:  SV-254445r849151_rule
STIG ID:  WN22-SO-000010
Severity: CAT II
```

<a id="rec-2-3-1-4"></a>

### 2.3.1.4 Ensure 'Accounts: Limit local account use of blank passwords to console logon only' is set to 'Enabled' (Automated)

*PDF pages 196-197*

> **Derived for automation** (not CIS text): Accounts: Limit local account use of blank passwords to console logon only = Enabled; HKLM\SYSTEM\CurrentControlSet\Control\Lsa:LimitBlankPasswordUse; STIG WN22-SO-000020

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines whether local accounts that are not password protected can be used to log on from locations other than the physical computer console. If you enable this policy setting, local accounts that have blank passwords will not be able to log on to the network from remote client computers. Such accounts will only be able to log on at the keyboard of the computer.

The recommended state for this setting is: `Enabled`.

#### Rationale

Blank passwords are a serious threat to computer security and should be forbidden through both organizational policy and suitable technical measures. In fact, the default settings for Active Directory domains require complex passwords of at least seven characters. However, if users with the ability to create new accounts bypass your domain-based password policies, they could create accounts with blank passwords. For example, a user could build a stand-alone computer, create one or more accounts with blank passwords, and then join the computer to the domain. The local accounts with blank passwords would still function. Anyone who knows the name of one of these unprotected accounts could then use it to log on.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Lsa:LimitBlankPasswordUse
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Accounts: Limit local account use of blank passwords to console logon only
```

#### Default Value

Enabled.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254446
Rule ID:  SV-254446r849154_rule
STIG ID:  WN22-SO-000020
Severity: CAT II
```

<a id="rec-2-3-1-5"></a>

### 2.3.1.5 Configure 'Accounts: Rename administrator account' (Automated)

*PDF pages 198-199*

> **Derived for automation** (not CIS text): Accounts: Rename administrator account =; STIG WN22-SO-000030

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

The built-in local administrator account is a well-known account name that attackers will target. It is recommended to choose another name for this account, and to avoid names that denote administrative or elevated access accounts. Be sure to also change the default description for the local administrator (through the Computer Management console). On Domain Controllers, since they do not have their own local accounts, this rule refers to the built-in Administrator account that was established when the domain was first created.

#### Rationale

The Administrator account exists on all computers that run the Windows 2000 or newer operating systems. If you rename this account, it is slightly more difficult for unauthorized persons to guess this privileged user name and password combination.

The built-in Administrator account cannot be locked out, regardless of how many times an attacker might use a bad password. This capability makes the Administrator account a popular target for brute force attacks that attempt to guess passwords. The value of this countermeasure is lessened because this account has a well-known SID, and there are third-party tools that allow authentication by using the SID rather than the account name. Therefore, even if you rename the Administrator account, an attacker could launch a brute force attack by using the SID to log on.

#### Impact

You will have to inform users who are authorized to use this account of the new account name. (The guidance for this setting assumes that the Administrator account was not disabled, which was recommended earlier in this chapter.)

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, configure the following UI path:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Accounts: Rename administrator account
```

#### Default Value

Administrator.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.7 Manage Default Accounts on Enterprise Assets and Software<br>Manage default accounts on enterprise assets and software, such as root, administrator, and other pre-configured vendor accounts. Example implementations can include: disabling default accounts or making them unusable. | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254447
Rule ID:  SV-254447r849157_rule
STIG ID:  WN22-SO-000030
Severity: CAT II
```

<a id="rec-2-3-1-6"></a>

### 2.3.1.6 Configure 'Accounts: Rename guest account' (Automated)

*PDF pages 200-201*

> **Derived for automation** (not CIS text): Accounts: Rename guest account =; STIG WN22-SO-000040

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

The built-in local guest account is another well-known name to attackers. It is recommended to rename this account to something that does not indicate its purpose. Even if you disable this account, which is recommended, ensure that you rename it for added security. On Domain Controllers, since they do not have their own local accounts, this rule refers to the built-in Guest account that was established when the domain was first created.

#### Rationale

The Guest account exists on all computers that run the Windows 2000 or newer operating systems. If you rename this account, it is slightly more difficult for unauthorized persons to guess this privileged user name and password combination.

#### Impact

There should be little impact, because the Guest account is disabled by default.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, configure the following UI path:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Accounts: Rename guest account
```

#### Default Value

Guest.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.7 Manage Default Accounts on Enterprise Assets and Software<br>Manage default accounts on enterprise assets and software, such as root, administrator, and other pre-configured vendor accounts. Example implementations can include: disabling default accounts or making them unusable. | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254448
Rule ID:  SV-254448r849160_rule
STIG ID:  WN22-SO-000040
Severity: CAT II
```

## 2.3.2 Audit

This section contains recommendations related to auditing controls.

<a id="rec-2-3-2-1"></a>

### 2.3.2.1 Ensure 'Audit: Force audit policy subcategory settings (Windows Vista or later) to override audit policy category settings' is set to 'Enabled' (Automated)

*PDF pages 203-205*

> **Derived for automation** (not CIS text): Audit: Force audit policy subcategory settings (Windows Vista or later) to override audit policy category settings = Enabled; HKLM\SYSTEM\CurrentControlSet\Control\Lsa:SCENoApplyLegacyAuditPolicy; STIG WN22-AU-000070

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting allows administrators to enable the more precise auditing capabilities present in Windows Vista.

The Audit Policy settings available in Windows Server 2003 Active Directory do not yet contain settings for managing the new auditing subcategories. To properly apply the auditing policies prescribed in this baseline, the Audit: Force audit policy subcategory settings (Windows Vista or later) to override audit policy category settings setting needs to be configured to Enabled.

The recommended state for this setting is: `Enabled`.

**Important:** Be very cautious about audit settings that can generate a large volume of traffic. For example, if you enable either success or failure auditing for all of the Privilege Use subcategories, the high volume of audit events generated can make it difficult to find other types of entries in the Security log. Such a configuration could also have a significant impact on system performance.

#### Rationale

Prior to the introduction of auditing subcategories in Windows Vista, it was difficult to track events at a per-system or per-user level. The larger event categories created too many events and the key information that needed to be audited was difficult to find.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Lsa:SCENoApplyLegacyAuditPolicy
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Audit: Force audit policy subcategory settings (Windows Vista or later) to override audit policy category settings
```

#### Default Value

Enabled. (Advanced Audit Policy Configuration settings will be used for auditing configuration, and legacy Audit Policy configuration settings will be ignored.)

#### References

1. https://docs.microsoft.com/en-us/windows-server/identity/ad-ds/manage/component-updates/command-line-process-auditing#to-ensure-that-advanced-audit-policy-configuration-settings-are-not-overwritten

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254300
Rule ID:  SV-254300r848716_rule
STIG ID:  WN22-AU-000070
Severity: CAT II
```

<a id="rec-2-3-2-2"></a>

### 2.3.2.2 Ensure 'Audit: Shut down system immediately if unable to log security audits' is set to 'Disabled' (Automated)

*PDF pages 206-207*

> **Derived for automation** (not CIS text): Audit: Shut down system immediately if unable to log security audits = Disabled; HKLM\SYSTEM\CurrentControlSet\Control\Lsa:CrashOnAuditFail

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines whether the system shuts down if it is unable to log Security events. It is a requirement for Trusted Computer System Evaluation Criteria (TCSEC)-C2 and Common Criteria certification to prevent auditable events from occurring if the audit system is unable to log them. Microsoft has chosen to meet this requirement by halting the system and displaying a stop message if the auditing system experiences a failure. When this policy setting is enabled, the system will be shut down if a security audit cannot be logged for any reason.

If the Audit: Shut down system immediately if unable to log security audits setting is enabled, unplanned system failures can occur. The administrative burden can be significant, especially if you also configure the Retention method for the Security log to Do not overwrite events (clear log manually). This configuration causes a repudiation threat (a backup operator could deny that they backed up or restored data) to become a denial of service (DoS) vulnerability, because a server could be forced to shut down if it is overwhelmed with logon events and other security events that are written to the Security log. Also, because the shutdown is not graceful, it is possible that irreparable damage to the operating system, applications, or data could result. Although the NTFS file system guarantees its integrity when an ungraceful computer shutdown occurs, it cannot guarantee that every data file for every application will still be in a usable form when the computer restarts.

The recommended state for this setting is: `Disabled`.

#### Rationale

If the computer is unable to record events to the Security log, critical evidence or important troubleshooting information may not be available for review after a security incident. Also, an attacker could potentially generate a large volume of Security log events to purposely force a computer shutdown.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Lsa:CrashOnAuditFail
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Audit: Shut down system immediately if unable to log security audits
```

#### Default Value

Disabled.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. | ● | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

## 2.3.3 DCOM

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 2.3.4 Devices

This section contains recommendations related to managing devices.

<a id="rec-2-3-4-1"></a>

### 2.3.4.1 Ensure 'Devices: Allowed to format and eject removable media' is set to 'Administrators' (Automated)

*PDF pages 209-210*

> **Derived for automation** (not CIS text): Devices: Allowed to format and eject removable media = Administrators; HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon:AllocateDASD

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines who is allowed to format and eject removable NTFS media. You can use this policy setting to prevent unauthorized users from removing data on one computer to access it on another computer on which they have local administrator privileges.

The recommended state for this setting is: `Administrators`.

#### Rationale

Users may be able to move data on removable disks to a different computer where they have administrative privileges. The user could then take ownership of any file, grant themselves full control, and view or modify any file. The fact that most removable storage devices will eject media by pressing a mechanical button diminishes the advantage of this policy setting.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon:AllocateDASD
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Devices: Allowed to format and eject removable media
```

#### Default Value

Administrators. (Only Administrators will be able to format and eject removable NTFS media.)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 13.7 Manage USB Devices<br>If USB storage devices are required, enterprise software should be used that can configure systems to allow the use of specific devices. An inventory of such devices should be maintained. |  | ● | ● |

<a id="rec-2-3-4-2"></a>

### 2.3.4.2 Ensure 'Devices: Prevent users from installing printer drivers' is set to 'Enabled' (Automated)

*PDF pages 211-212*

> **Derived for automation** (not CIS text): Devices: Prevent users from installing printer drivers = Enabled; HKLM\SYSTEM\CurrentControlSet\Control\Print\Providers\LanMan Print Services\Servers:AddPrinterDrivers

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

For a computer to print to a shared printer, the driver for that shared printer must be installed on the local computer. This security setting determines who is allowed to install a printer driver as part of connecting to a shared printer.

The recommended state for this setting is: `Enabled`.

**Note:** This setting does not affect the ability to add a local printer. This setting does not affect Administrators.

#### Rationale

It may be appropriate in some organizations to allow users to install printer drivers on their own workstations. However, you should allow only Administrators, not users, to do so on servers, because printer driver installation on a server may unintentionally cause the computer to become less stable. A malicious user could install inappropriate printer drivers in a deliberate attempt to damage the computer, or a user might accidentally install malicious software that masquerades as a printer driver. It is feasible for an attacker to disguise a Trojan horse program as a printer driver. The program may appear to users as if they must use it to print, but such a program could unleash malicious code on your computer network.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Print\Providers\LanMan Print Services\Servers:AddPrinterDrivers
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Devices: Prevent users from installing printer drivers
```

#### Default Value

Enabled. (Only Administrators will be able to install a printer driver as part of connecting to a shared printer. The ability to add a local printer will not be affected.)

## 2.3.5 Domain controller

This section contains recommendations related to Domain Controllers.

<a id="rec-2-3-5-1"></a>

### 2.3.5.1 Ensure 'Domain controller: Allow server operators to schedule tasks' is set to 'Disabled' (DC only) (Automated)

*PDF pages 214-215*

> **Derived for automation** (not CIS text): Domain controller: Allow server operators to schedule tasks = Disabled; HKLM\SYSTEM\CurrentControlSet\Control\Lsa:SubmitControl

#### Profile Applicability

- Level 1 - Domain Controller

#### Description

This policy setting determines whether members of the Server Operators group are allowed to submit jobs by means of the AT schedule facility. The impact of this policy setting configuration should be small for most organizations. Users, including those in the Server Operators group, will still be able to create jobs by means of the Task Scheduler Wizard, but those jobs will run in the context of the account with which the user authenticates when they set up the job.

**Note:** An AT Service Account can be modified to select a different account rather than the LOCAL SYSTEM account. To change the account, open System Tools, click Scheduled Tasks, and then click Accessories folder. Then click AT Service Account on the Advanced menu.

The recommended state for this setting is: `Disabled`.

#### Rationale

If you enable this policy setting, jobs that are created by server operators by means of the AT service will execute in the context of the account that runs that service. By default, that is the local SYSTEM account. If you enable this policy setting, server operators could perform tasks that SYSTEM is able to do but that they would typically not be able to do, such as add their account to the local Administrators group.

#### Impact

None - this is the default behavior. Note that users (including those in the Server Operators group) are still able to create jobs by means of the Task Scheduler Wizard. However, those jobs will run in the context of the account that the user authenticates with when setting up the job.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Lsa:SubmitControl
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Domain controller: Allow server operators to schedule tasks
```

#### Default Value

Disabled. (Server Operators are not allowed to submit jobs by means of the AT schedule facility.)

<a id="rec-2-3-5-2"></a>

### 2.3.5.2 Ensure 'Domain controller: Allow vulnerable Netlogon secure channel connections' is set to 'Not Configured' (DC Only) (Automated)

*PDF pages 216-217*

> **Derived for automation** (not CIS text): Domain controller: Allow vulnerable Netlogon secure channel connections = Not Configured; HKLM\SYSTEM\CurrentControlSet\Services\Netlogon\Parameters:VulnerableChannelAllowList

#### Profile Applicability

- Level 1 - Domain Controller

#### Description

This security setting determines whether the domain controller bypasses secure RPC for Netlogon secure channel connections for specified machine accounts.

When deployed, this policy should be applied to all domain controllers in a forest by enabling the policy on the domain controllers OU.

When the `Create Vulnerable Connections` list (allow list) is configured:

- Given allow permission, the domain controller will allow accounts to use a Netlogon secure channel without secure RPC.

- Given deny permission, the domain controller will require accounts to use a Netlogon secure channel with secure RPC which is the same as the default (not necessary).

**Note:** Warning from Microsoft - enabling this policy will expose your domain-joined devices and can expose your Active Directory forest to risk. This policy should be used as a temporary measure for 3rd-party devices as you deploy updates. Once a 3rd-party device is updated to support using secure RPC with Netlogon secure channels, the account should be removed from the Create Vulnerable Connections list. To better understand the risk of configuring accounts to be allowed to use vulnerable Netlogon secure channel connections, please visit How to manage the changes in Netlogon secure channel connections associated with CVE-2020-1472.

The recommended state for this setting is: `Not Configured`.

#### Rationale

Enabling this policy will expose your domain-joined devices and can expose your Active Directory forest to security risks. It is highly recommended that this setting not be used (i.e. be left completely unconfigured) so as not to add risk.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Netlogon\Parameters:VulnerableChannelAllowList
```

**Note:** If this policy is set as prescribed, the registry key `vulnerablechannelallowlist`, will not be present in the above registry location.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Not` `Configured`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Domain controller: Allow vulnerable Netlogon secure channel connections
```

#### Default Value

Not Configured. (No machines or trust accounts are explicitly exempt from secure RPC with Netlogon secure channel connections enforcement.)

#### References

1. https://go.microsoft.com/fwlink/?linkid=2133485

<a id="rec-2-3-5-3"></a>

### 2.3.5.3 Ensure 'Domain controller: LDAP server channel binding token requirements' is set to 'Always' (DC Only) (Automated)

*PDF pages 218-220*

> **Derived for automation** (not CIS text): Domain controller: LDAP server channel binding token requirements = Always; HKLM\SYSTEM\CurrentControlSet\Services\NTDS\Parameters:LdapEnforceChannelBinding

#### Profile Applicability

- Level 1 - Domain Controller

#### Description

This setting determines whether the LDAP server (Domain Controller) enforces validation of Channel Binding Tokens (CBT) received in LDAP bind requests that are sent over SSL/TLS (i.e. LDAPS).

The recommended state for this setting is: `Always`.

**Note:** All LDAP clients must have the CVC-2017-8563 security update to be compatible with Domain Controllers that have this setting enabled. More information on this setting is available at: MSKB 4520412: 2020 LDAP channel binding and LDAP signing requirements for Windows

#### Rationale

Requiring Channel Binding Tokens (CBT) can prevent an attacker who is able to capture users' authentication credentials (e.g. OAuth tokens, session identifiers, etc.) from reusing those credentials in another TLS session. This also helps to increase protection against "man-in-the-middle" attacks using LDAP authentication over SSL/TLS (LDAPS).

#### Impact

All LDAP clients must provide channel binding information over SSL/TLS (i.e. LDAPS). The LDAP server (Domain Controller) rejects authentication requests from clients that do not do so. Clients must have the CVC-2017-8563 security update to support this feature, and may have compatibility issues with this setting without the security update. This may also mean that LDAP authentication requests over SSL/TLS that previously worked may stop working until the security update is installed.

When first deploying this setting, you may **initially** want to only set it to the alternate setting of `When supported` (instead of `Always`) on all Domain Controllers. This alternate, **interim** setting enables support for LDAP client channel binding but does not require it. Then set one DC that is not currently being targeted by LDAP clients to `Always`, and test each of the critical LDAP clients against that DC (and remediating as necessary), before deploying `Always` to the rest of the DCs.

We also recommend using the new Event ID 3039 on your Domain Controllers (added with the March 2020 security update) to help locate clients that do not use Channel Binding Tokens (CBT) in their LDAPS connections. This new Event ID requires increasing the logging level of the `16 LDAP Interface Events` portion of the NTDS service diagnostics to a value of `2` (Basic). For more information, please see Table 2: CBT events at this link: MSKB 4520412: 2020 LDAP channel binding and LDAP signing requirements for Windows

Older OSes such as Windows XP, Windows Server 2003, Windows Vista and Windows Server 2008 (non-R2), will first require patches for Microsoft Security Advisory 973811, as well as all associated fixes, in order to be compatible with domain controllers that have this setting deployed.

**Note:** Only `Always` is actually considered compliant to the CIS benchmark.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Parameters:LdapEnforceChannelBinding
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Always`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Domain controller: LDAP server channel binding token requirements
```

**Note:** This Group Policy path requires the installation of the March 2020 (or later) Windows security update. With that update, Microsoft added this setting to the built-in OS security template.

#### Default Value

Never. (No LDAP channel binding validation is performed.)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 16.5 Encrypt Transmittal of Username and Authentication Credentials<br>Ensure that all account usernames and authentication credentials are transmitted across networks using encrypted channels. |  | ● | ● |

<a id="rec-2-3-5-4"></a>

### 2.3.5.4 Ensure 'Domain controller: LDAP server signing requirements' is set to 'Require signing' (DC only) (Automated)

*PDF pages 221-223*

> **Derived for automation** (not CIS text): Domain controller: LDAP server signing requirements = Require signing; HKLM\SYSTEM\CurrentControlSet\Services\NTDS\Parameters:LDAPServerIntegrity; STIG WN22-DC-000320

#### Profile Applicability

- Level 1 - Domain Controller

- STIG Domain Controller

#### Description

This policy setting determines whether the Lightweight Directory Access Protocol (LDAP) server requires LDAP clients to negotiate data signing.

The recommended state for this setting is: `Require signing`.

**Note:** Domain member computers must have Network security: LDAP signing requirements (Rule 2.3.11.8) set to `Negotiate signing` or higher. If not, they will fail to authenticate once the above `Require signing` value is configured on the Domain Controllers. Fortunately, `Negotiate signing` is the default in the client configuration.

**Note #2:** This policy setting does not have any impact on LDAP simple bind (`ldap_simple_bind`) or LDAP simple bind through SSL (`ldap_simple_bind_s`). No Microsoft LDAP clients that are shipped with Windows XP Professional use LDAP simple bind or LDAP simple bind through SSL to talk to a Domain Controller.

**Note #3:** Before enabling this setting, you should first ensure that there are no clients (including server-based applications) that are configured to authenticate with Active Directory via unsigned LDAP, because changing this setting will break those applications. Such applications should first be reconfigured to use signed LDAP, Secure LDAP (LDAPS), or IPsec-protected connections. For more information on how to identify whether your DCs are being accessed via unsigned LDAP (and where those accesses are coming from), see this Microsoft TechNet blog article: Identifying Clear Text LDAP binds to your DC’s – Practical Windows Security

#### Rationale

Unsigned network traffic is susceptible to man-in-the-middle attacks. In such attacks, an intruder captures packets between the server and the client, modifies them, and then forwards them to the client. Where LDAP servers are concerned, an attacker could cause a client to make decisions that are based on false records from the LDAP directory. To lower the risk of such an intrusion in an organization's network, you can implement strong physical security measures to protect the network infrastructure. Also, you could implement Internet Protocol security (IPsec) authentication header mode (AH), which performs mutual authentication and packet integrity for IP traffic to make all types of man-in-the-middle attacks extremely difficult.

Additionally, allowing the use of regular, unsigned LDAP permits credentials to be received over the network in clear text, which could very easily result in the interception of account passwords by other systems on the network.

#### Impact

Unless TLS/SSL is being used, the LDAP data signing option must be negotiated. Clients that do not support LDAP signing will be unable to run LDAP queries against the Domain Controllers. All Windows 2000-based computers in your organization that are managed from Windows Server 2003-based or Windows XP-based computers and that use Windows NT Challenge/Response (NTLM) authentication must have Windows 2000 Service Pack 3 (SP3) installed. Alternatively, these clients must have a registry change. For information about this registry change, see Microsoft Knowledge Base article 325465: Windows 2000 domain controllers require SP3 or later when using Windows Server 2003 administration tools. Also, some non-Microsoft operating systems do not support LDAP signing. If you enable this policy setting, client computers that use those operating systems may be unable to access domain resources.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Parameters:LDAPServerIntegrity
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Require signing`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Domain controller: LDAP server signing requirements
```

#### Default Value

None. (Data signing is not required in order to bind with the server. If the client requests data signing, the server supports it.)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254416
Rule ID:  SV-254416r849064_rule
STIG ID:  WN22-DC-000320
Severity: CAT II
```

<a id="rec-2-3-5-5"></a>

### 2.3.5.5 Ensure 'Domain controller: Refuse machine account password changes' is set to 'Disabled' (DC only) (Automated)

*PDF pages 224-225*

> **Derived for automation** (not CIS text): Domain controller: Refuse machine account password changes = Disabled; HKLM\SYSTEM\CurrentControlSet\Services\Netlogon\Parameters:RefusePasswordChange; STIG WN22-DC-000330

#### Profile Applicability

- Level 1 - Domain Controller

- STIG Domain Controller

#### Description

This security setting determines whether Domain Controllers will refuse requests from member computers to change computer account passwords.

The recommended state for this setting is: `Disabled`.

**Note:** Some problems can occur as a result of machine account password expiration, particularly if a machine is reverted to a previous point-in-time state, as is common with virtual machines. Depending on how far back the reversion is, the older machine account password stored on the machine may no longer be recognized by the domain controllers, and therefore the computer loses its domain trust. This can also disrupt non-persistent VDI implementations, and devices with write filters that disallow permanent changes to the OS volume. Some organizations may choose to exempt themselves from this recommendation and disable machine account password expiration for these situations.

#### Rationale

If you enable this policy setting on all Domain Controllers in a domain, domain members will not be able to change their computer account passwords, and those passwords will be more susceptible to attack.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Netlogon\Parameters:RefusePasswordChange
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Domain controller: Refuse machine account password changes
```

#### Default Value

Disabled. (By default, member computers change their computer account passwords as specified by the Domain member: Maximum machine account password age setting (Rule 2.3.6.5), which is by default every 30 days.)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254417
Rule ID:  SV-254417r849067_rule
STIG ID:  WN22-DC-000330
Severity: CAT II
```

## 2.3.6 Domain member

This section contains recommendations related to domain membership.

<a id="rec-2-3-6-1"></a>

### 2.3.6.1 Ensure 'Domain member: Digitally encrypt or sign secure channel data (always)' is set to 'Enabled' (Automated)

*PDF pages 227-229*

> **Derived for automation** (not CIS text): Domain member: Digitally encrypt or sign secure channel data (always) = Enabled; HKLM\SYSTEM\CurrentControlSet\Services\Netlogon\Parameters:RequireSignOrSeal; STIG WN22-SO-000060

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines whether all secure channel traffic that is initiated by the domain member must be signed or encrypted.

The recommended state for this setting is: `Enabled`.

#### Rationale

When a computer joins a domain, a computer account is created. After it joins the domain, the computer uses the password for that account to create a secure channel with the Domain Controller for its domain every time that it restarts. Requests that are sent on the secure channel are authenticated—and sensitive information such as passwords are encrypted—but the channel is not integrity-checked, and not all information is encrypted.

Digital encryption and signing of the secure channel is a good idea where it is supported. The secure channel protects domain credentials as they are sent to the Domain Controller.

#### Impact

None - this is the default behavior. However, only Windows NT 4.0 with Service Pack 6a (SP6a) and subsequent versions of the Windows operating system support digital encryption and signing of the secure channel. Windows 98 Second Edition clients do not support it unless they have `Dsclient` installed. Therefore, you cannot enable the Domain member: Digitally encrypt or sign secure channel data (always) setting on Domain Controllers that support Windows 98 clients as members of the domain. Potential impacts can include the following:

- The ability to create or delete trust relationships with clients running versions of Windows earlier than Windows NT 4.0 with SP6a will be disabled.

- Logons from clients running versions of Windows earlier than Windows NT 4.0 with SP6a will be disabled.

- The ability to authenticate other domains' users from a Domain Controller running a version of Windows earlier than Windows NT 4.0 with SP6a in a trusted domain will be disabled.

You can enable this policy setting after you eliminate all Windows 9x clients from the domain and upgrade all Windows NT 4.0 servers and Domain Controllers from trusted/trusting domains to Windows NT 4.0 with SP6a.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Netlogon\Parameters:RequireSignOrSeal
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Domain member: Digitally encrypt or sign secure channel data (always)
```

#### Default Value

Enabled. (All secure channel data must be signed or encrypted.)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254450
Rule ID:  SV-254450r849166_rule
STIG ID:  WN22-SO-000060
Severity: CAT II
```

<a id="rec-2-3-6-2"></a>

### 2.3.6.2 Ensure 'Domain member: Digitally encrypt secure channel data (when possible)' is set to 'Enabled' (Automated)

*PDF pages 230-231*

> **Derived for automation** (not CIS text): Domain member: Digitally encrypt secure channel data (when possible) = Enabled; HKLM\SYSTEM\CurrentControlSet\Services\Netlogon\Parameters:SealSecureChannel; STIG WN22-SO-000070

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines whether a domain member should attempt to negotiate encryption for all secure channel traffic that it initiates.

The recommended state for this setting is: `Enabled`.

#### Rationale

When a computer joins a domain, a computer account is created. After it joins the domain, the computer uses the password for that account to create a secure channel with the Domain Controller for its domain every time that it restarts. Requests that are sent on the secure channel are authenticated—and sensitive information such as passwords are encrypted—but the channel is not integrity-checked, and not all information is encrypted.

Digital encryption and signing of the secure channel is a good idea where it is supported. The secure channel protects domain credentials as they are sent to the Domain Controller.

#### Impact

None - this is the default behavior. However, only Windows NT 4.0 Service Pack 6a (SP6a) and subsequent versions of the Windows operating system support digital encryption and signing of the secure channel. Windows 98 Second Edition clients do not support it unless they have `Dsclient` installed.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Netlogon\Parameters:SealSecureChannel
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Domain member: Digitally encrypt secure channel data (when possible)
```

#### Default Value

Enabled. (The domain member will request encryption of all secure channel traffic.)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254451
Rule ID:  SV-254451r849169_rule
STIG ID:  WN22-SO-000070
Severity: CAT II
```

<a id="rec-2-3-6-3"></a>

### 2.3.6.3 Ensure 'Domain member: Digitally sign secure channel data (when possible)' is set to 'Enabled' (Automated)

*PDF pages 232-233*

> **Derived for automation** (not CIS text): Domain member: Digitally sign secure channel data (when possible) = Enabled; HKLM\SYSTEM\CurrentControlSet\Services\Netlogon\Parameters:SignSecureChannel; STIG WN22-SO-000080

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines whether a domain member should attempt to negotiate whether all secure channel traffic that it initiates must be digitally signed. Digital signatures protect the traffic from being modified by anyone who captures the data as it traverses the network.

The recommended state for this setting is: `Enabled`.

#### Rationale

When a computer joins a domain, a computer account is created. After it joins the domain, the computer uses the password for that account to create a secure channel with the Domain Controller for its domain every time that it restarts. Requests that are sent on the secure channel are authenticated—and sensitive information such as passwords are encrypted—but the channel is not integrity-checked, and not all information is encrypted.

Digital encryption and signing of the secure channel is a good idea where it is supported. The secure channel protects domain credentials as they are sent to the Domain Controller.

#### Impact

None - this is the default behavior. However, only Windows NT 4.0 with Service Pack 6a (SP6a) and subsequent versions of the Windows operating system support digital encryption and signing of the secure channel. Windows 98 Second Edition clients do not support it unless they have `Dsclient` installed.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Netlogon\Parameters:SignSecureChannel
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Domain member: Digitally sign secure channel data (when possible)
```

#### Default Value

Enabled. (The domain member will request digital signing of all secure channel traffic.)

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254452
Rule ID:  SV-254452r849172_rule
STIG ID:  WN22-SO-000080
Severity: CAT II
```

<a id="rec-2-3-6-4"></a>

### 2.3.6.4 Ensure 'Domain member: Disable machine account password changes' is set to 'Disabled' (Automated)

*PDF pages 234-235*

> **Derived for automation** (not CIS text): Domain member: Disable machine account password changes = Disabled; HKLM\SYSTEM\CurrentControlSet\Services\Netlogon\Parameters:DisablePasswordChange; STIG WN22-SO-000090

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines whether a domain member can periodically change its computer account password. Computers that cannot automatically change their account passwords are potentially vulnerable, because an attacker might be able to determine the password for the system's domain account.

The recommended state for this setting is: `Disabled`.

**Note:** Some problems can occur as a result of machine account password expiration, particularly if a machine is reverted to a previous point-in-time state, as is common with virtual machines. Depending on how far back the reversion is, the older machine account password stored on the machine may no longer be recognized by the domain controllers, and therefore the computer loses its domain trust. This can also disrupt non-persistent VDI implementations, and devices with write filters that disallow permanent changes to the OS volume. Some organizations may choose to exempt themselves from this recommendation and disable machine account password expiration for these situations.

#### Rationale

The default configuration for Windows Server 2003-based computers that belong to a domain is that they are automatically required to change the passwords for their accounts every 30 days. If you disable this policy setting, computers that run Windows Server 2003 will retain the same passwords as their computer accounts. Computers that are no longer able to automatically change their account password are at risk from an attacker who could determine the password for the computer's domain account.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Netlogon\Parameters:DisablePasswordChange
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Domain member: Disable machine account password changes
```

#### Default Value

Disabled. (The domain member can change its computer account password as specified by the recommendation Domain Member: Maximum machine account password age, which by default is every 30 days.)

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254453
Rule ID:  SV-254453r877039_rule
STIG ID:  WN22-SO-000090
Severity: CAT II
```

<a id="rec-2-3-6-5"></a>

### 2.3.6.5 Ensure 'Domain member: Maximum machine account password age' is set to '30 or fewer days, but not 0' (Automated)

*PDF pages 236-237*

> **Derived for automation** (not CIS text): Domain member: Maximum machine account password age = 30 or fewer days, but not 0; HKLM\System\CurrentControlSet\Services\Netlogon\Parameters:MaximumPasswordAge; STIG WN22-SO-000100

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines the maximum allowable age for a computer account password. By default, domain members automatically change their domain passwords every 30 days.

The recommended state for this setting is: `30 or fewer days, but not 0`.

**Note:** A value of `0` does not conform to the benchmark as it disables maximum password age.

**Note #2:** Some problems can occur as a result of machine account password expiration, particularly if a machine is reverted to a previous point-in-time state, as is common with virtual machines. Depending on how far back the reversion is, the older machine account password stored on the machine may no longer be recognized by the domain controllers, and therefore the computer loses its domain trust. This can also disrupt non-persistent VDI implementations, and devices with write filters that disallow permanent changes to the OS volume. Some organizations may choose to exempt themselves from this recommendation and disable machine account password expiration for these situations.

#### Rationale

In Active Directory-based domains, each computer has an account and password just like every user. By default, the domain members automatically change their domain password every 30 days. If you increase this interval significantly, or set it to 0 so that the computers no longer change their passwords, an attacker will have more time to undertake a brute force attack to guess the passwords of computer accounts.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Netlogon\Parameters:MaximumPasswordAge
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `30 or` `fewer days, but not 0`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Domain member: Maximum machine account password age
```

#### Default Value

30 days.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254454
Rule ID:  SV-254454r849178_rule
STIG ID:  WN22-SO-000100
Severity: CAT II
```

<a id="rec-2-3-6-6"></a>

### 2.3.6.6 Ensure 'Domain member: Require strong (Windows 2000 or later) session key' is set to 'Enabled' (Automated)

*PDF pages 238-239*

> **Derived for automation** (not CIS text): Domain member: Require strong (Windows 2000 or later) session key = Enabled; HKLM\SYSTEM\CurrentControlSet\Services\Netlogon\Parameters:RequireStrongKey; STIG WN22-SO-000110

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

When this policy setting is enabled, a secure channel can only be established with Domain Controllers that are capable of encrypting secure channel data with a strong (128-bit) session key.

To enable this policy setting, all Domain Controllers in the domain must be able to encrypt secure channel data with a strong key, which means all Domain Controllers must be running Microsoft Windows 2000 or newer.

The recommended state for this setting is: `Enabled`.

#### Rationale

Session keys that are used to establish secure channel communications between Domain Controllers and member computers are much stronger in Windows 2000 than they were in previous Microsoft operating systems. Whenever possible, you should take advantage of these stronger session keys to help protect secure channel communications from attacks that attempt to hijack network sessions and eavesdropping. (Eavesdropping is a form of hacking in which network data is read or altered in transit. The data can be modified to hide or change the sender, or be redirected.)

#### Impact

None - this is the default behavior. However, computers will not be able to join Windows NT 4.0 domains, and trusts between Active Directory domains and Windows NT-style domains may not work properly. Also, Domain Controllers with this setting configured will not allow older pre-Windows 2000 clients (that that do not support this policy setting) to join the domain.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Netlogon\Parameters:RequireStrongKey
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Domain member: Require strong (Windows 2000 or later) session key
```

#### Default Value

Enabled. (The secure channel will not be established unless 128-bit encryption can be performed.)

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254455
Rule ID:  SV-254455r849181_rule
STIG ID:  WN22-SO-000110
Severity: CAT II
```

## 2.3.7 Interactive logon

This section contains recommendations related to interactive logons.

<a id="rec-2-3-7-1"></a>

### 2.3.7.1 Ensure 'Interactive logon: Do not require CTRL+ALT+DEL' is set to 'Disabled' (Automated)

*PDF pages 241-242*

> **Derived for automation** (not CIS text): Interactive logon: Do not require CTRL+ALT+DEL = Disabled; HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:DisableCAD

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines whether users must press CTRL+ALT+DEL before they log on.

The recommended state for this setting is: `Disabled`.

#### Rationale

Microsoft developed this feature to make it easier for users with certain types of physical impairments to log on to computers that run Windows. If users are not required to press CTRL+ALT+DEL, they are susceptible to attacks that attempt to intercept their passwords. If CTRL+ALT+DEL is required before logon, user passwords are communicated by means of a trusted path.

An attacker could install a Trojan horse program that looks like the standard Windows logon dialog box and capture the user's password. The attacker would then be able to log on to the compromised account with whatever level of privilege that user has.

#### Impact

Users must press CTRL+ALT+DEL before they log on to Windows unless they use a smart card for Windows logon. A smart card is a tamper-proof device that stores security information.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:DisableCAD
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Interactive logon: Do not require CTRL+ALT+DEL
```

#### Default Value

On Windows Server 2008 R2 or older: Disabled.

On Windows Server 2012 (non-R2) or newer: Enabled.

<a id="rec-2-3-7-2"></a>

### 2.3.7.2 Ensure 'Interactive logon: Don't display last signed-in' is set to 'Enabled' (Automated)

*PDF pages 243-244*

> **Derived for automation** (not CIS text): Interactive logon: Don't display last signed-in = Enabled; HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:DontDisplayLastUserName

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines whether the account name of the last user to log on to the client computers in your organization will be displayed in each computer's respective Windows logon screen. Enable this policy setting to prevent intruders from collecting account names visually from the screens of desktop or laptop computers in your organization.

The recommended state for this setting is: `Enabled`.

#### Rationale

An attacker with access to the console (for example, someone with physical access or someone who is able to connect to the server through Remote Desktop Services) could view the name of the last user who logged on to the server. The attacker could then try to guess the password, use a dictionary, or use a brute-force attack to try and log on.

#### Impact

The name of the last user to successfully log on will not be displayed in the Windows logon screen.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:DontDisplayLastUserName
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Interactive logon: Don't display last signed-in
```

**Note:** In older versions of Microsoft Windows, this setting was named Interactive logon: Do not display last user name, but it was renamed starting with Windows Server 2019.

#### Default Value

Disabled. (The name of the last user to log on is displayed in the Windows logon screen.)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-2-3-7-3"></a>

### 2.3.7.3 Ensure 'Interactive logon: Machine inactivity limit' is set to '900 or fewer second(s), but not 0' (Automated)

*PDF pages 245-246*

> **Derived for automation** (not CIS text): Interactive logon: Machine inactivity limit = 900 or fewer second(s), but not 0; HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:InactivityTimeoutSecs; STIG WN22-SO-000120

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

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
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:InactivityTimeoutSecs
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `900 or` `fewer seconds, but not 0`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Interactive logon: Machine inactivity limit
```

#### Default Value

0 seconds. (There is no inactivity limit).

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.3 Configure Automatic Session Locking on Enterprise Assets<br>Configure automatic session locking on enterprise assets after a defined period of inactivity. For general purpose operating systems, the period must not exceed | ● | ● | ● |
| v8 | 15 minutes. For mobile end-user devices, the period must not exceed 2 minutes. |  |  |  |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254456
Rule ID:  SV-254456r849184_rule
STIG ID:  WN22-SO-000120
Severity: CAT II
```

<a id="rec-2-3-7-4"></a>

### 2.3.7.4 Configure 'Interactive logon: Message text for users attempting to log on' (Automated)

*PDF pages 247-248*

> **Derived for automation** (not CIS text): Interactive logon: Message text for users attempting to log on =; HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:LegalNoticeText; STIG WN22-SO-000130

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting specifies a text message that displays to users when they log on. Configure this setting in a manner that is consistent with the security and operational requirements of your organization.

#### Rationale

Displaying a warning message before logon may help prevent an attack by warning the attacker about the consequences of their misconduct before it happens. It may also help to reinforce corporate policy by notifying employees of the appropriate policy during the logon process. This text is often used for legal reasons—for example, to warn users about the ramifications of misusing company information or to warn them that their actions may be audited.

**Note:** Any warning that you display should first be approved by your organization's legal and human resources representatives.

#### Impact

Users will have to acknowledge a dialog box containing the configured text before they can log on to the computer.

**Note:** Windows Vista and Windows XP Professional support logon banners that can exceed 512 characters in length and that can also contain carriage-return line-feed sequences. However, Windows 2000-based clients cannot interpret and display these messages. You must use a Windows 2000-based computer to create a logon message policy that applies to Windows 2000-based computers.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:LegalNoticeText
```

#### Remediation

To establish the recommended configuration via GP, configure the following UI path to a value that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Interactive logon: Message text for users attempting to log on
```

#### Default Value

No message.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254457
Rule ID:  SV-254457r849187_rule
STIG ID:  WN22-SO-000130
Severity: CAT II
```

<a id="rec-2-3-7-5"></a>

### 2.3.7.5 Configure 'Interactive logon: Message title for users attempting to log on' (Automated)

*PDF pages 249-250*

> **Derived for automation** (not CIS text): Interactive logon: Message title for users attempting to log on =; HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:LegalNoticeCaption; STIG WN22-SO-000140

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting specifies the text displayed in the title bar of the window that users see when they log on to the system. Configure this setting in a manner that is consistent with the security and operational requirements of your organization.

#### Rationale

Displaying a warning message before logon may help prevent an attack by warning the attacker about the consequences of their misconduct before it happens. It may also help to reinforce corporate policy by notifying employees of the appropriate policy during the logon process.

#### Impact

Users will have to acknowledge a dialog box with the configured title before they can log on to the computer.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:LegalNoticeCaption
```

#### Remediation

To establish the recommended configuration via GP, configure the following UI path to a value that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Interactive logon: Message title for users attempting to log on
```

#### Default Value

No message.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254458
Rule ID:  SV-254458r849190_rule
STIG ID:  WN22-SO-000140
Severity: CAT II
```

<a id="rec-2-3-7-6"></a>

### 2.3.7.6 Ensure 'Interactive logon: Number of previous logons to cache (in case domain controller is not available)' is set to '4 or fewer logon(s)' (MS only) (Automated)

*PDF pages 251-252*

> **Derived for automation** (not CIS text): Interactive logon: Number of previous logons to cache (in case domain controller is not available) = 4 or fewer logon(s); HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon:CachedLogonsCount; STIG WN22-MS-000050

#### Profile Applicability

- Level 2 - Member Server

- STIG Member Server

#### Description

This policy setting determines whether a user can log on to a Windows domain using cached account information. Logon information for domain accounts can be cached locally to allow users to log on even if a Domain Controller cannot be contacted. This policy setting determines the number of unique users for whom logon information is cached locally. If this value is set to 0, the logon cache feature is disabled. An attacker who is able to access the file system of the server could locate this cached information and use a brute force attack to determine user passwords.

The recommended state for this setting is: `4 or fewer logon(s)`.

#### Rationale

The number that is assigned to this policy setting indicates the number of users whose logon information the computer will cache locally. If the number is set to 4, then the computer caches logon information for 4 users. When a 5th user logs on to the computer, the server overwrites the oldest cached logon session.

Users who access the computer console will have their logon credentials cached on that computer. An attacker who is able to access the file system of the computer could locate this cached information and use a brute force attack to attempt to determine user passwords. To mitigate this type of attack, Windows encrypts the information and obscures its physical location.

#### Impact

Users will be unable to log on to any computers if there is no Domain Controller available to authenticate them. Organizations may want to configure this value to 2 for end-user computers, especially for mobile users. A configuration value of 2 means that the user's logon information will still be in the cache, even if a member of the IT department has recently logged on to their computer to perform system maintenance. This method allows users to log on to their computers when they are not connected to the organization's network.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon:CachedLogonsCount
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `4 or` `fewer logon(s)`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Interactive logon: Number of previous logons to cache (in case domain controller is not available)
```

#### Default Value

On Windows Server 2008 (non-R2): 25 logons.

On Windows Server 2008 R2 or newer: 10 logons.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254432
Rule ID:  SV-254432r849112_rule
STIG ID:  WN22-MS-000050
Severity: CAT II
```

<a id="rec-2-3-7-7"></a>

### 2.3.7.7 Ensure 'Interactive logon: Prompt user to change password before expiration' is set to 'between 5 and 14 days' (Automated)

*PDF pages 253-254*

> **Derived for automation** (not CIS text): Interactive logon: Prompt user to change password before expiration = between 5 and 14 days; HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon:PasswordExpiryWarning

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines how far in advance users are warned that their password will expire. It is recommended that you configure this policy setting to at least 5 days but no more than 14 days to sufficiently warn users when their passwords will expire.

The recommended state for this setting is: `between 5 and 14 days`.

#### Rationale

It is recommended that user passwords be configured to expire periodically. Users will need to be warned that their passwords are going to expire, or they may inadvertently be locked out of the computer when their passwords expire. This condition could lead to confusion for users who access the network locally, or make it impossible for users to access your organization's network through dial-up or virtual private network (VPN) connections.

#### Impact

Users will see a dialog box prompt to change their password each time that they log on to the domain when their password is configured to expire between 5 and 14 days.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon:PasswordExpiryWarning
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to a value `between 5 and 14 days`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Interactive logon: Prompt user to change password before expiration
```

#### Default Value

5 days.

<a id="rec-2-3-7-8"></a>

### 2.3.7.8 Ensure 'Interactive logon: Require Domain Controller Authentication to unlock workstation' is set to 'Enabled' (MS only) (Automated)

*PDF pages 255-256*

> **Derived for automation** (not CIS text): Interactive logon: Require Domain Controller Authentication to unlock workstation = Enabled; HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon:ForceUnlockLogon

#### Profile Applicability

- Level 1 - Member Server

#### Description

Logon information is required to unlock a locked computer. For domain accounts, this security setting determines whether it is necessary to contact a Domain Controller to unlock a computer.

The recommended state for this setting is: `Enabled`.

#### Rationale

By default, the computer caches in memory the credentials of any users who are authenticated locally. The computer uses these cached credentials to authenticate anyone who attempts to unlock the console. When cached credentials are used, any changes that have recently been made to the account — such as user rights assignments, account lockout, or the account being disabled — are not considered or applied after the account is authenticated. User privileges are not updated, and (more importantly) disabled accounts are still able to unlock the console of the computer.

#### Impact

When the console on a computer is locked, either by a user or automatically by a screen saver time-out, the console can only be unlocked if a Domain Controller is available to re-authenticate the domain account that is being used to unlock the computer. If no Domain Controller is available, the user cannot unlock the computer.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon:ForceUnlockLogon
```

#### Remediation

To implement the recommended configuration via GP, set the following UI path to

```
Enabled:
```

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Interactive logon: Require Domain Controller Authentication to unlock workstation
```

#### Default Value

Disabled. (Logon information confirmation with a Domain Controller is not required for a user to unlock the computer, and the user can unlock the computer using cached credentials, if they are present.)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.3 Configure Automatic Session Locking on Enterprise Assets<br>Configure automatic session locking on enterprise assets after a defined period of inactivity. For general purpose operating systems, the period must not exceed | ● | ● | ● |
| v8 | 15 minutes. For mobile end-user devices, the period must not exceed 2 minutes. |  |  |  |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

<a id="rec-2-3-7-9"></a>

### 2.3.7.9 Ensure 'Interactive logon: Smart card removal behavior' is set to 'Lock Workstation' or higher (Automated)

*PDF pages 257-258*

> **Derived for automation** (not CIS text): Interactive logon: Smart card removal behavior = Lock Workstation; HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon:ScRemoveOption

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines what happens when the smart card for a logged-on user is removed from the smart card reader.

The recommended state for this setting is: `Lock Workstation`. Configuring this setting to `Force Logoff` or `Disconnect if a Remote Desktop Services session` also conforms to the benchmark.

#### Rationale

Users sometimes forget to lock their workstations when they are away from them, allowing the possibility for malicious users to access their computers. If smart cards are used for authentication, the computer should automatically lock itself when the card is removed to ensure that only the user with the smart card is accessing resources using those credentials.

#### Impact

If you select `Lock Workstation`, the workstation is locked when the smart card is removed, allowing users to leave the area, take their smart card with them, and still maintain a protected session.

If you select `Force Logoff`, users are automatically logged off when their smart card is removed.

If you select `Disconnect if a Remote Desktop Services session`, removal of the smart card disconnects the session without logging the users off. This allows the user to insert the smart card and resume the session later, or at another smart card reader-equipped computer, without having to log on again. If the session is local, this policy will function identically to `Lock Workstation`.

Enforcing this setting on computers used by people who must log onto multiple computers in order to perform their duties could be frustrating and lower productivity. For example, if network administrators are limited to a single account but need to log into several computers simultaneously in order to effectively manage the network enforcing this setting will limit them to logging onto one computer at a time. For these reasons it is recommended that this setting only be enforced on workstations used for purposes commonly associated with typical users such as document creation and email.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed, noting that values of `Force Logoff` or `Disconnect if a Remote Desktop` `Services session` are also acceptable settings. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon:ScRemoveOption
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Lock` `Workstation` (or, if applicable for your environment, `Force Logoff` or `Disconnect if a` `Remote Desktop Services session`):

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Interactive logon: Smart card removal behavior
```

#### Default Value

No action.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.3 Configure Automatic Session Locking on Enterprise Assets<br>Configure automatic session locking on enterprise assets after a defined period of inactivity. For general purpose operating systems, the period must not exceed | ● | ● | ● |
| v8 | 15 minutes. For mobile end-user devices, the period must not exceed 2 minutes. |  |  |  |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

<a id="rec-2-3-7-10"></a>

### 2.3.7.10 Ensure 'Interactive logon: Smart card removal behavior' is set to 'Lock Workstation' or 'Force Logoff' (STIG DC & MS only) (Automated)

*PDF pages 259-261*

> **Derived for automation** (not CIS text): Interactive logon: Smart card removal behavior = Lock Workstation' or 'Force Logoff; HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon:ScRemoveOption; STIG WN22-SO-000150

#### Profile Applicability

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines what happens when the smart card for a logged-on user is removed from the smart card reader.

The recommended STIG state for this setting is: `Lock Workstation` or `Force Logoff`.

**Note:** The CIS recommended state for this setting is: `Lock Workstation` or higher, which differs from the STIG recommended state. Configuring this setting to `Force` `Logoff` or `Disconnect if a Remote Desktop Services session` also conforms to the CIS recommended state.

#### Rationale

Users sometimes forget to lock their workstations when they are away from them, allowing the possibility for malicious users to access their computers. If smart cards are used for authentication, the computer should automatically lock itself when the card is removed to ensure that only the user with the smart card is accessing resources using those credentials.

#### Impact

If you select `Lock Workstation`, the workstation is locked when the smart card is removed, allowing users to leave the area, take their smart card with them, and still maintain a protected session.

If you select `Force Logoff`, users are automatically logged off when their smart card is removed.

If you select `Disconnect if a Remote Desktop Services session`, removal of the smart card disconnects the session without logging the users off. This allows the user to insert the smart card and resume the session later, or at another smart card reader-equipped computer, without having to log on again. If the session is local, this policy will function identically to `Lock Workstation`.

Enforcing this setting on computers used by people who must log onto multiple computers in order to perform their duties could be frustrating and lower productivity. For example, if network administrators are limited to a single account but need to log into several computers simultaneously in order to effectively manage the network enforcing this setting will limit them to logging onto one computer at a time. For these reasons it is recommended that this setting only be enforced on workstations used for purposes commonly associated with typical users such as document creation and email.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed, noting that values of `Force Logoff` or `Disconnect if a Remote Desktop` `Services session` are also acceptable settings. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon:ScRemoveOption
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Lock` `Workstation` (or, if applicable for your environment, `Force Logoff` or `Disconnect if a` `Remote Desktop Services session`):

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Interactive logon: Smart card removal behavior
```

#### Default Value

No action.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.3 Configure Automatic Session Locking on Enterprise Assets<br>Configure automatic session locking on enterprise assets after a defined period of inactivity. For general purpose operating systems, the period must not exceed | ● | ● | ● |
| v8 | 15 minutes. For mobile end-user devices, the period must not exceed 2 minutes. |  |  |  |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254459
Rule ID:  SV-254459r849193_rule
STIG ID:  WN22-SO-000150
Severity: CAT II
```

## 2.3.8 Microsoft network client

This section contains recommendations related to configuring the Microsoft network client.

<a id="rec-2-3-8-1"></a>

### 2.3.8.1 Ensure 'Microsoft network client: Digitally sign communications (always)' is set to 'Enabled' (Automated)

*PDF pages 263-265*

> **Derived for automation** (not CIS text): Microsoft network client: Digitally sign communications (always) = Enabled; HKLM\SYSTEM\CurrentControlSet\Services\LanmanWorkstation\Parameters:RequireSecuritySignature; STIG WN22-SO-000160

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines whether packet signing is required by the SMB client component.

**Note:** When Windows Vista-based computers have this policy setting enabled and they connect to file or print shares on remote servers, it is important that the setting is synchronized with its companion setting, **Microsoft network server: Digitally sign** **communications (always)**, on those servers. For more information about these settings, see the "Microsoft network client and server: Digitally sign communications (four related settings)" section in Chapter 5 of the Threats and Countermeasures guide.

The recommended state for this setting is: `Enabled`.

#### Rationale

Session hijacking uses tools that allow attackers who have access to the same network as the client or server to interrupt, end, or steal a session in progress. Attackers can potentially intercept and modify unsigned SMB packets and then modify the traffic and forward it so that the server might perform undesirable actions. Alternatively, the attacker could pose as the server or client after legitimate authentication and gain unauthorized access to data.

SMB is the resource sharing protocol that is supported by many Windows operating systems. It is the basis of NetBIOS and many other protocols. SMB signatures authenticate both users and the servers that host the data. If either side fails the authentication process, data transmission will not take place.

#### Impact

The Microsoft network client will not communicate with a Microsoft network server unless that server agrees to perform SMB packet signing.

The Windows 2000 Server, Windows 2000 Professional, Windows Server 2003, Windows XP Professional and Windows Vista implementations of the SMB file and print sharing protocol support mutual authentication, which prevents session hijacking attacks and supports message authentication to prevent man-in-the-middle attacks. SMB signing provides this authentication by placing a digital signature into each SMB, which is then verified by both the client and the server.

Implementation of SMB signing may negatively affect performance, because each packet needs to be signed and verified. If these settings are enabled on a server that is performing multiple roles, such as a small business server that is serving as a Domain Controller, file server, print server, and application server performance may be substantially slowed. Additionally, if you configure computers to ignore all unsigned SMB communications, older applications and operating systems will not be able to connect. However, if you completely disable all SMB signing, computers will be vulnerable to session hijacking attacks.

When SMB signing policies are enabled on Domain Controllers running Windows Server 2003 and member computers running Windows Vista SP1 or Windows Server 2008 group policy processing will fail. A hotfix is available from Microsoft that resolves this issue; see Microsoft Knowledge Base article 950876 for more details: Group Policy settings are not applied on member computers that are running Windows Server 2008 or Windows Vista SP1 when certain SMB signing policies are enabled.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\LanmanWorkstation\Parameters:RequireSecuritySignature
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Microsoft network client: Digitally sign communications (always)
```

#### Default Value

Disabled. (SMB packet signing is negotiated between the client and server.)

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254460
Rule ID:  SV-254460r849196_rule
STIG ID:  WN22-SO-000160
Severity: CAT II
```

<a id="rec-2-3-8-2"></a>

### 2.3.8.2 Ensure 'Microsoft network client: Digitally sign communications (if server agrees)' is set to 'Enabled' (Automated)

*PDF pages 266-268*

> **Derived for automation** (not CIS text): Microsoft network client: Digitally sign communications (if server agrees) = Enabled; HKLM\SYSTEM\CurrentControlSet\Services\LanmanWorkstation\Parameters:EnableSecuritySignature; STIG WN22-SO-000170

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines whether the SMB client will attempt to negotiate SMB packet signing.

**Note:** Enabling this policy setting on SMB clients on your network makes them fully effective for packet signing with all clients and servers in your environment.

The recommended state for this setting is: `Enabled`.

#### Rationale

Session hijacking uses tools that allow attackers who have access to the same network as the client or server to interrupt, end, or steal a session in progress. Attackers can potentially intercept and modify unsigned SMB packets and then modify the traffic and forward it so that the server might perform undesirable actions. Alternatively, the attacker could pose as the server or client after legitimate authentication and gain unauthorized access to data.

SMB is the resource sharing protocol that is supported by many Windows operating systems. It is the basis of NetBIOS and many other protocols. SMB signatures authenticate both users and the servers that host the data. If either side fails the authentication process, data transmission will not take place.

#### Impact

None - this is the default behavior.

The Windows 2000 Server, Windows 2000 Professional, Windows Server 2003, Windows XP Professional and Windows Vista implementations of the SMB file and print sharing protocol support mutual authentication, which prevents session hijacking attacks and supports message authentication to prevent man-in-the-middle attacks. SMB signing provides this authentication by placing a digital signature into each SMB, which is then verified by both the client and the server.

Implementation of SMB signing may negatively affect performance, because each packet needs to be signed and verified. If these settings are enabled on a server that is performing multiple roles, such as a small business server that is serving as a Domain Controller, file server, print server, and application server performance may be substantially slowed. Additionally, if you configure computers to ignore all unsigned SMB communications, older applications and operating systems will not be able to connect. However, if you completely disable all SMB signing, computers will be vulnerable to session hijacking attacks.

When SMB signing policies are enabled on Domain Controllers running Windows Server 2003 and member computers running Windows Vista SP1 or Windows Server 2008 group policy processing will fail. A hotfix is available from Microsoft that resolves this issue; see Microsoft Knowledge Base article 950876 for more details: Group Policy settings are not applied on member computers that are running Windows Server 2008 or Windows Vista SP1 when certain SMB signing policies are enabled.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\LanmanWorkstation\Parameters:EnableSecuritySignature
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Microsoft network client: Digitally sign communications (if server agrees)
```

#### Default Value

Enabled. (The Microsoft network client will ask the server to perform SMB packet signing upon session setup. If packet signing has been enabled on the server, packet signing will be negotiated.)

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254461
Rule ID:  SV-254461r849199_rule
STIG ID:  WN22-SO-000170
Severity: CAT II
```

<a id="rec-2-3-8-3"></a>

### 2.3.8.3 Ensure 'Microsoft network client: Send unencrypted password to third-party SMB servers' is set to 'Disabled' (Automated)

*PDF pages 269-270*

> **Derived for automation** (not CIS text): Microsoft network client: Send unencrypted password to third-party SMB servers = Disabled; HKLM\SYSTEM\CurrentControlSet\Services\LanmanWorkstation\Parameters:EnablePlainTextPassword; STIG WN22-SO-000180

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines whether the SMB redirector will send plaintext passwords during authentication to third-party SMB servers that do not support password encryption.

It is recommended that you disable this policy setting unless there is a strong business case to enable it. If this policy setting is enabled, unencrypted passwords will be allowed across the network.

The recommended state for this setting is: `Disabled`.

#### Rationale

If you enable this policy setting, the server can transmit passwords in plaintext across the network to other computers that offer SMB services, which is a significant security risk. These other computers may not use any of the SMB security mechanisms that are included with Windows Server 2003.

#### Impact

None - this is the default behavior.

Some very old applications and operating systems such as MS-DOS, Windows for Workgroups 3.11, and Windows 95a may not be able to communicate with the servers in your organization by means of the SMB protocol.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\LanmanWorkstation\Parameters:EnablePlainTextPassword
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Microsoft network client: Send unencrypted password to third-party SMB servers
```

#### Default Value

Disabled. (Plaintext passwords will not be sent during authentication to third-party SMB servers that do not support password encryption.)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254462
Rule ID:  SV-254462r877396_rule
STIG ID:  WN22-SO-000180
Severity: CAT II
```

## 2.3.9 Microsoft network server

This section contains recommendations related to configuring the Microsoft network server.

<a id="rec-2-3-9-1"></a>

### 2.3.9.1 Ensure 'Microsoft network server: Amount of idle time required before suspending session' is set to '15 or fewer minute(s)' (Automated)

*PDF pages 272-273*

> **Derived for automation** (not CIS text): Microsoft network server: Amount of idle time required before suspending session = 15 or fewer minute(s); HKLM\SYSTEM\CurrentControlSet\Services\LanManServer\Parameters:AutoDisconnect

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows you to specify the amount of continuous idle time that must pass in an SMB session before the session is suspended because of inactivity. Administrators can use this policy setting to control when a computer suspends an inactive SMB session. If client activity resumes, the session is automatically reestablished.

The maximum value is 99999, which is over 69 days; in effect, this value disables the setting.

The recommended state for this setting is: `15 or fewer minute(s)`.

#### Rationale

Each SMB session consumes server resources, and numerous null sessions will slow the server or possibly cause it to fail. An attacker could repeatedly establish SMB sessions until the server's SMB services become slow or unresponsive.

#### Impact

There will be little impact because SMB sessions will be re-established automatically if the client resumes activity.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\LanManServer\Parameters:AutoDisconnect
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `15 or` `fewer minute(s)`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Microsoft network server: Amount of idle time required before suspending session
```

#### Default Value

15 minutes.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.3 Configure Automatic Session Locking on Enterprise Assets<br>Configure automatic session locking on enterprise assets after a defined period of inactivity. For general purpose operating systems, the period must not exceed | ● | ● | ● |
| v8 | 15 minutes. For mobile end-user devices, the period must not exceed 2 minutes. |  |  |  |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

<a id="rec-2-3-9-2"></a>

### 2.3.9.2 Ensure 'Microsoft network server: Digitally sign communications (always)' is set to 'Enabled' (Automated)

*PDF pages 274-276*

> **Derived for automation** (not CIS text): Microsoft network server: Digitally sign communications (always) = Enabled; HKLM\SYSTEM\CurrentControlSet\Services\LanManServer\Parameters:RequireSecuritySignature; STIG WN22-SO-000190

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines whether packet signing is required by the SMB server component. Enable this policy setting in a mixed environment to prevent downstream clients from using the workstation as a network server.

The recommended state for this setting is: `Enabled`.

#### Rationale

Session hijacking uses tools that allow attackers who have access to the same network as the client or server to interrupt, end, or steal a session in progress. Attackers can potentially intercept and modify unsigned SMB packets and then modify the traffic and forward it so that the server might perform undesirable actions. Alternatively, the attacker could pose as the server or client after legitimate authentication and gain unauthorized access to data.

SMB is the resource sharing protocol that is supported by many Windows operating systems. It is the basis of NetBIOS and many other protocols. SMB signatures authenticate both users and the servers that host the data. If either side fails the authentication process, data transmission will not take place.

#### Impact

The Microsoft network server will not communicate with a Microsoft network client unless that client agrees to perform SMB packet signing.

The Windows 2000 Server, Windows 2000 Professional, Windows Server 2003, Windows XP Professional and Windows Vista implementations of the SMB file and print sharing protocol support mutual authentication, which prevents session hijacking attacks and supports message authentication to prevent man-in-the-middle attacks. SMB signing provides this authentication by placing a digital signature into each SMB, which is then verified by both the client and the server.

Implementation of SMB signing may negatively affect performance, because each packet needs to be signed and verified. If these settings are enabled on a server that is performing multiple roles, such as a small business server that is serving as a Domain Controller, file server, print server, and application server performance may be substantially slowed. Additionally, if you configure computers to ignore all unsigned SMB communications, older applications and operating systems will not be able to connect. However, if you completely disable all SMB signing, computers will be vulnerable to session hijacking attacks.

When SMB signing policies are enabled on Domain Controllers running Windows Server 2003 and member computers running Windows Vista SP1 or Windows Server 2008 group policy processing will fail. A hotfix is available from Microsoft that resolves this issue; see Microsoft Knowledge Base article 950876 for more details: Group Policy settings are not applied on member computers that are running Windows Server 2008 or Windows Vista SP1 when certain SMB signing policies are enabled.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\LanManServer\Parameters:RequireSecuritySignature
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Microsoft network server: Digitally sign communications (always)
```

#### Default Value

On Member Servers: Disabled. (SMB packet signing is negotiated between the client and server.)

On Domain Controllers: Enabled. (The Microsoft network server will not communicate with a Microsoft network client unless that client agrees to perform SMB packet signing.)

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254463
Rule ID:  SV-254463r849205_rule
STIG ID:  WN22-SO-000190
Severity: CAT II
```

<a id="rec-2-3-9-3"></a>

### 2.3.9.3 Ensure 'Microsoft network server: Digitally sign communications (if client agrees)' is set to 'Enabled' (Automated)

*PDF pages 277-279*

> **Derived for automation** (not CIS text): Microsoft network server: Digitally sign communications (if client agrees) = Enabled; HKLM\SYSTEM\CurrentControlSet\Services\LanManServer\Parameters:EnableSecuritySignature; STIG WN22-SO-000200

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines whether the SMB server will negotiate SMB packet signing with clients that request it. If no signing request comes from the client, a connection will be allowed without a signature if the **Microsoft network server:** **Digitally sign communications (always)** setting is not enabled.

**Note:** Enable this policy setting on SMB clients on your network to make them fully effective for packet signing with all clients and servers in your environment.

The recommended state for this setting is: `Enabled`.

#### Rationale

Session hijacking uses tools that allow attackers who have access to the same network as the client or server to interrupt, end, or steal a session in progress. Attackers can potentially intercept and modify unsigned SMB packets and then modify the traffic and forward it so that the server might perform undesirable actions. Alternatively, the attacker could pose as the server or client after legitimate authentication and gain unauthorized access to data.

SMB is the resource sharing protocol that is supported by many Windows operating systems. It is the basis of NetBIOS and many other protocols. SMB signatures authenticate both users and the servers that host the data. If either side fails the authentication process, data transmission will not take place.

#### Impact

The Microsoft network server will negotiate SMB packet signing as requested by the client. That is, if packet signing has been enabled on the client, packet signing will be negotiated.

The Windows 2000 Server, Windows 2000 Professional, Windows Server 2003, Windows XP Professional and Windows Vista implementations of the SMB file and print sharing protocol support mutual authentication, which prevents session hijacking attacks and supports message authentication to prevent man-in-the-middle attacks. SMB signing provides this authentication by placing a digital signature into each SMB, which is then verified by both the client and the server.

Implementation of SMB signing may negatively affect performance, because each packet needs to be signed and verified. If these settings are enabled on a server that is performing multiple roles, such as a small business server that is serving as a Domain Controller, file server, print server, and application server performance may be substantially slowed. Additionally, if you configure computers to ignore all unsigned SMB communications, older applications and operating systems will not be able to connect. However, if you completely disable all SMB signing, computers will be vulnerable to session hijacking attacks.

When SMB signing policies are enabled on Domain Controllers running Windows Server 2003 and member computers running Windows Vista SP1 or Windows Server 2008 group policy processing will fail. A hotfix is available from Microsoft that resolves this issue; see Microsoft Knowledge Base article 950876 for more details: Group Policy settings are not applied on member computers that are running Windows Server 2008 or Windows Vista SP1 when certain SMB signing policies are enabled.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\LanManServer\Parameters:EnableSecuritySignature
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Microsoft network server: Digitally sign communications (if client agrees)
```

#### Default Value

On Member Servers: Disabled. (The SMB client will never negotiate SMB packet signing.)

On Domain Controllers: Enabled. (The Microsoft network server will negotiate SMB packet signing as requested by the client. That is, if packet signing has been enabled on the client, packet signing will be negotiated.)

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254464
Rule ID:  SV-254464r849208_rule
STIG ID:  WN22-SO-000200
Severity: CAT II
```

<a id="rec-2-3-9-4"></a>

### 2.3.9.4 Ensure 'Microsoft network server: Disconnect clients when logon hours expire' is set to 'Enabled' (Automated)

*PDF pages 280-281*

> **Derived for automation** (not CIS text): Microsoft network server: Disconnect clients when logon hours expire = Enabled; HKLM\SYSTEM\CurrentControlSet\Services\LanManServer\Parameters:enableforcedlogoff

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This security setting determines whether to disconnect users who are connected to the local computer outside their user account's valid logon hours. This setting affects the Server Message Block (SMB) component. If you enable this policy setting you should also enable Network security: Force logoff when logon hours expire (Rule 2.3.11.6).

If your organization configures logon hours for users, this policy setting is necessary to ensure they are effective.

The recommended state for this setting is: `Enabled`.

#### Rationale

If your organization configures logon hours for users, then it makes sense to enable this policy setting. Otherwise, users who should not have access to network resources outside of their logon hours may actually be able to continue to use those resources with sessions that were established during allowed hours.

#### Impact

None - this is the default behavior. If logon hours are not used in your organization, this policy setting will have no impact. If logon hours are used, existing user sessions will be forcibly terminated when their logon hours expire.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\LanManServer\Parameters:enableforcedlogoff
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Microsoft network server: Disconnect clients when logon hours expire
```

#### Default Value

Enabled. (Client sessions with the SMB service are forcibly disconnected when the client's logon hours expire.)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.6 Centralize Account Management<br>Centralize account management through a directory or identity service. |  | ● | ● |
| v7 | 16.13 Alert on Account Login Behavior Deviation<br>Alert when users deviate from normal login behavior, such as time-of-day, workstation location and duration. |  |  | ● |

<a id="rec-2-3-9-5"></a>

### 2.3.9.5 Ensure 'Microsoft network server: Server SPN target name validation level' is set to 'Accept if provided by client' or higher (MS only) (Automated)

*PDF pages 282-284*

> **Derived for automation** (not CIS text): Microsoft network server: Server SPN target name validation level = Accept if provided by client; HKLM\SYSTEM\CurrentControlSet\Services\LanManServer\Parameters:SMBServerNameHardeningLevel

#### Profile Applicability

- Level 1 - Member Server

#### Description

This policy setting controls the level of validation a computer with shared folders or printers (the server) performs on the service principal name (SPN) that is provided by the client computer when it establishes a session using the server message block (SMB) protocol.

The server message block (SMB) protocol provides the basis for file and print sharing and other networking operations, such as remote Windows administration. The SMB protocol supports validating the SMB server service principal name (SPN) within the authentication blob provided by a SMB client to prevent a class of attacks against SMB servers referred to as SMB relay attacks. This setting will affect both SMB1 and SMB2.

The recommended state for this setting is: `Accept if provided by client`. Configuring this setting to `Required from client` also conforms to the benchmark.

**Note:** Since the release of the MS KB3161561 security patch, this setting can cause significant issues (such as replication problems, group policy editing issues and blue screen crashes) on Domain Controllers when used simultaneously with UNC path hardening (i.e. Rule 18.5.14.1). **CIS therefore recommends against deploying this** **setting on Domain Controllers.**

#### Rationale

The identity of a computer can be spoofed to gain unauthorized access to network resources.

#### Impact

All Windows operating systems support both a client-side SMB component and a server-side SMB component. This setting affects the server SMB behavior, and its implementation should be carefully evaluated and tested to prevent disruptions to file and print serving capabilities.

If configured to `Accept if provided by client`, the SMB server will accept and validate the SPN provided by the SMB client and allow a session to be established if it matches the SMB server’s list of SPN’s for itself. If the SPN does NOT match, the session request for that SMB client will be denied.

If configured to `Required from client`, the SMB client MUST send a SPN name in session setup, and the SPN name provided MUST match the SMB server that is being requested to establish a connection. If no SPN is provided by client, or the SPN provided does not match, the session is denied.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\LanManServer\Parameters:SMBServerNameHardeningLevel
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Accept` `if provided by client` (configuring to `Required from client` also conforms to the benchmark):

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Microsoft network server: Server SPN target name validation level
```

#### Default Value

Off. (The SPN is not required or validated by the SMB server from a SMB client.)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

## 2.3.10 Network access

This section contains recommendations related to network access.

<a id="rec-2-3-10-1"></a>

### 2.3.10.1 Ensure 'Network access: Allow anonymous SID/Name translation' is set to 'Disabled' (Automated)

*PDF pages 286-287*

> **Derived for automation** (not CIS text): Network access: Allow anonymous SID/Name translation = Disabled; HKLM\System\CurrentControlSet\Control\Lsa:TurnOffAnonymousBlock; STIG WN22-SO-000210

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines whether an anonymous user can request security identifier (SID) attributes for another user, or use a SID to obtain its corresponding user name.

The recommended state for this setting is: `Disabled`.

#### Rationale

If this policy setting is enabled, a user with local access could use the well-known Administrator's SID to learn the real name of the built-in Administrator account, even if it has been renamed. That person could then use the account name to initiate a password guessing attack.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa:TurnOffAnonymousBlock
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Allow anonymous SID/Name translation
```

#### Default Value

Disabled. (An anonymous user cannot request the SID attribute for another user.)

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254465
Rule ID:  SV-254465r849211_rule
STIG ID:  WN22-SO-000210
Severity: CAT II
```

<a id="rec-2-3-10-2"></a>

### 2.3.10.2 Ensure 'Network access: Do not allow anonymous enumeration of SAM accounts' is set to 'Enabled' (MS only) (Automated)

*PDF pages 288-289*

> **Derived for automation** (not CIS text): Network access: Do not allow anonymous enumeration of SAM accounts = Enabled; HKLM\SYSTEM\CurrentControlSet\Control\Lsa:RestrictAnonymousSAM; STIG WN22-SO-000220

#### Profile Applicability

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting controls the ability of anonymous users to enumerate the accounts in the Security Accounts Manager (SAM). If you enable this policy setting, users with anonymous connections will not be able to enumerate domain account user names on the systems in your environment. This policy setting also allows additional restrictions on anonymous connections.

The recommended state for this setting is: `Enabled`.

**Note:** This policy has no effect on Domain Controllers.

#### Rationale

An unauthorized user could anonymously list account names and use the information to attempt to guess passwords or perform social engineering attacks. (Social engineering attacks try to deceive users in some way to obtain passwords or some form of security information.)

#### Impact

None - this is the default behavior. It will be impossible to establish trusts with Windows NT 4.0-based domains. Also, client computers that run older versions of the Windows operating system such as Windows NT 3.51 and Windows 95 will experience problems when they try to use resources on the server.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Lsa:RestrictAnonymousSAM
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Do not allow anonymous enumeration of SAM accounts
```

#### Default Value

Enabled. (Do not allow anonymous enumeration of SAM accounts. This option replaces Everyone with Authenticated Users in the security permissions for resources.)

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254466
Rule ID:  SV-254466r849214_rule
STIG ID:  WN22-SO-000220
Severity: CAT II
```

<a id="rec-2-3-10-3"></a>

### 2.3.10.3 Ensure 'Network access: Do not allow anonymous enumeration of SAM accounts' is set to 'Enabled' (STIG DC & MS only) (Automated)

*PDF pages 290-291*

> **Derived for automation** (not CIS text): Network access: Do not allow anonymous enumeration of SAM accounts = Enabled; HKLM\SYSTEM\CurrentControlSet\Control\Lsa:RestrictAnonymousSAM; STIG WN22-SO-000220

#### Profile Applicability

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting controls the ability of anonymous users to enumerate the accounts in the Security Accounts Manager (SAM). If you enable this policy setting, users with anonymous connections will not be able to enumerate domain account user names on the systems in your environment. This policy setting also allows additional restrictions on anonymous connections.

The recommended STIG state for this setting is: `Enabled`.

**Note:** The STIG guidance for this setting is Enabled on Domain Controllers and Member Servers, which differs from the CIS guidance of Member Servers.

**Note #2:** This policy has no effect on Domain Controllers.

#### Rationale

An unauthorized user could anonymously list account names and use the information to attempt to guess passwords or perform social engineering attacks. (Social engineering attacks try to deceive users in some way to obtain passwords or some form of security information.)

#### Impact

None - this is the default behavior. It will be impossible to establish trusts with Windows NT 4.0-based domains. Also, client computers that run older versions of the Windows operating system such as Windows NT 3.51 and Windows 95 will experience problems when they try to use resources on the server.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Lsa:RestrictAnonymousSAM
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Do not allow anonymous enumeration of SAM accounts
```

#### Default Value

Enabled. (Do not allow anonymous enumeration of SAM accounts. This option replaces Everyone with Authenticated Users in the security permissions for resources.)

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254466
Rule ID:  SV-254466r849214_rule
STIG ID:  WN22-SO-000220
Severity: CAT I
```

<a id="rec-2-3-10-4"></a>

### 2.3.10.4 Ensure 'Network access: Do not allow anonymous enumeration of SAM accounts and shares' is set to 'Enabled' (MS only) (Automated)

*PDF pages 292-293*

> **Derived for automation** (not CIS text): Network access: Do not allow anonymous enumeration of SAM accounts and shares = Enabled; HKLM\SYSTEM\CurrentControlSet\Control\Lsa:RestrictAnonymous

#### Profile Applicability

- Level 1 - Member Server

#### Description

This policy setting controls the ability of anonymous users to enumerate SAM accounts as well as shares. If you enable this policy setting, anonymous users will not be able to enumerate domain account user names and network share names on the systems in your environment.

The recommended state for this setting is: `Enabled`.

**Note:** This policy has no effect on Domain Controllers.

#### Rationale

An unauthorized user could anonymously list account names and shared resources and use the information to attempt to guess passwords or perform social engineering attacks. (Social engineering attacks try to deceive users in some way to obtain passwords or some form of security information.)

#### Impact

It will be impossible to establish trusts with Windows NT 4.0-based domains. Also, client computers that run older versions of the Windows operating system such as Windows NT 3.51 and Windows 95 will experience problems when they try to use resources on the server. Users who access file and print servers anonymously will be unable to list the shared network resources on those servers; the users will have to authenticate before they can view the lists of shared folders and printers. However, even with this policy setting enabled, anonymous users will have access to resources with permissions that explicitly include the built-in group, `ANONYMOUS LOGON`.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Lsa:RestrictAnonymous
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Do not allow anonymous enumeration of SAM accounts and shares
```

#### Default Value

Disabled. (Allow anonymous enumeration of SAM accounts and shares. No additional permissions can be assigned by the administrator for anonymous connections to the computer. Anonymous connections will rely on default permissions.)

<a id="rec-2-3-10-5"></a>

### 2.3.10.5 Ensure 'Network access: Do not allow anonymous enumeration of SAM accounts and shares' is set to 'Enabled' (STIG DC & MS only) (Automated)

*PDF pages 294-295*

> **Derived for automation** (not CIS text): Network access: Do not allow anonymous enumeration of SAM accounts and shares = Enabled; HKLM\SYSTEM\CurrentControlSet\Control\Lsa:RestrictAnonymous; STIG WN22-SO-000230

#### Profile Applicability

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting controls the ability of anonymous users to enumerate SAM accounts as well as shares. If you enable this policy setting, anonymous users will not be able to enumerate domain account user names and network share names on the systems in your environment.

The recommended state for this setting is: `Enabled`.

**Note:** The STIG guidance for this setting is `Enabled` on Domain Controllers and Member Servers, which differs from the CIS guidance of Member Servers.

**Note:** This policy has no effect on Domain Controllers.

#### Rationale

An unauthorized user could anonymously list account names and shared resources and use the information to attempt to guess passwords or perform social engineering attacks. (Social engineering attacks try to deceive users in some way to obtain passwords or some form of security information.)

#### Impact

It will be impossible to establish trusts with Windows NT 4.0-based domains. Also, client computers that run older versions of the Windows operating system such as Windows NT 3.51 and Windows 95 will experience problems when they try to use resources on the server. Users who access file and print servers anonymously will be unable to list the shared network resources on those servers; the users will have to authenticate before they can view the lists of shared folders and printers. However, even with this policy setting enabled, anonymous users will have access to resources with permissions that explicitly include the built-in group, `ANONYMOUS LOGON`.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Lsa:RestrictAnonymous
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Do not allow anonymous enumeration of SAM accounts and shares
```

#### Default Value

Disabled. (Allow anonymous enumeration of SAM accounts and shares. No additional permissions can be assigned by the administrator for anonymous connections to the computer. Anonymous connections will rely on default permissions.)

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254467
Rule ID:  SV-254467r849217_rule
STIG ID:  WN22-SO-000230
Severity: CAT I
```

<a id="rec-2-3-10-6"></a>

### 2.3.10.6 Ensure 'Network access: Do not allow storage of passwords and credentials for network authentication' is set to 'Enabled' (Automated)

*PDF pages 296-297*

> **Derived for automation** (not CIS text): Network access: Do not allow storage of passwords and credentials for network authentication = Enabled; HKLM\SYSTEM\CurrentControlSet\Control\Lsa:DisableDomainCreds

#### Profile Applicability

- Level 2 - Domain Controller

- Level 2 - Member Server

#### Description

This policy setting determines whether Credential Manager (formerly called Stored User Names and Passwords) saves passwords or credentials for later use when it gains domain authentication.

The recommended state for this setting is: `Enabled`.

**Note:** Changes to this setting will not take effect until Windows is restarted.

#### Rationale

Passwords that are cached can be accessed by the user when logged on to the computer. Although this information may sound obvious, a problem can arise if the user unknowingly executes hostile code that reads the passwords and forwards them to another, unauthorized user.

#### Impact

Credential Manager will not store passwords and credentials on the computer. Users will be forced to enter passwords whenever they log on to their Passport account or other network resources that aren't accessible to their domain account. Testing has shown that clients running Windows Vista or Windows Server 2008 will be unable to connect to Distributed File System (DFS) shares in untrusted domains. Enabling this setting also makes it impossible to specify alternate credentials for scheduled tasks, this can cause a variety of problems. For example, some third-party backup products will no longer work. This policy setting should have no impact on users who access network resources that are configured to allow access with their Active Directory-based domain account.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Lsa:DisableDomainCreds
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Do not allow storage of passwords and credentials for network authentication
```

#### Default Value

Disabled. (Credential Manager will store passwords and credentials on the computer for later use for domain authentication.)

<a id="rec-2-3-10-7"></a>

### 2.3.10.7 Ensure 'Network access: Let Everyone permissions apply to anonymous users' is set to 'Disabled' (Automated)

*PDF pages 298-299*

> **Derived for automation** (not CIS text): Network access: Let Everyone permissions apply to anonymous users = Disabled; HKLM\SYSTEM\CurrentControlSet\Control\Lsa:EveryoneIncludesAnonymous; STIG WN22-SO-000240

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines what additional permissions are assigned for anonymous connections to the computer.

The recommended state for this setting is: `Disabled`.

#### Rationale

An unauthorized user could anonymously list account names and shared resources and use the information to attempt to guess passwords, perform social engineering attacks, or launch DoS attacks.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Lsa:EveryoneIncludesAnonymous
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Let Everyone permissions apply to anonymous users
```

#### Default Value

Disabled. (Anonymous users can only access those resources for which the built-in group `ANONYMOUS LOGON` has been explicitly given permission.)

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254468
Rule ID:  SV-254468r849220_rule
STIG ID:  WN22-SO-000240
Severity: CAT II
```

<a id="rec-2-3-10-8"></a>

### 2.3.10.8 Configure 'Network access: Named Pipes that can be accessed anonymously' (DC only) (Automated)

*PDF pages 300-301*

> **Derived for automation** (not CIS text): Network access: Named Pipes that can be accessed anonymously = LSARPC, NETLOGON, SAMR and (when the legacy Computer Browser service is enabled) BROWSER; HKLM\SYSTEM\CurrentControlSet\Services\LanManServer\Parameters:NullSessionPipes

#### Profile Applicability

- Level 1 - Domain Controller

#### Description

This policy setting determines which communication sessions, or pipes, will have attributes and permissions that allow anonymous access.

The recommended state for this setting is: `LSARPC, NETLOGON, SAMR` and (when the legacy Computer Browser service is enabled) `BROWSER`.

**Note:** A Member Server that holds the Remote Desktop Services Role with Remote Desktop Licensing Role Service will require a special exception to this recommendation, to allow the `HydraLSPipe` and `TermServLicensing` Named Pipes to be accessed anonymously.

#### Rationale

Limiting named pipes that can be accessed anonymously will reduce the attack surface of the system.

#### Impact

Null session access over named pipes will be disabled unless they are included, and applications that rely on this feature or on unauthenticated access to named pipes will no longer function. The `BROWSER` named pipe may need to be added to this list if the Computer Browser service is needed for supporting legacy components. The Computer Browser service is disabled by default.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\LanManServer\Parameters:NullSessionPipes
```

#### Remediation

To establish the recommended configuration via GP, configure the following UI path:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Named Pipes that can be accessed anonymously
```

#### Default Value

None.

<a id="rec-2-3-10-9"></a>

### 2.3.10.9 Configure 'Network access: Named Pipes that can be accessed anonymously' (MS only) (Automated)

*PDF pages 302-303*

> **Derived for automation** (not CIS text): Network access: Named Pipes that can be accessed anonymously = <blank> (i.e; HKLM\SYSTEM\CurrentControlSet\Services\LanManServer\Parameters:NullSessionPipes

#### Profile Applicability

- Level 1 - Member Server

#### Description

This policy setting determines which communication sessions, or pipes, will have attributes and permissions that allow anonymous access.

The recommended state for this setting is: `<blank>` (i.e. None), or (when the legacy Computer Browser service is enabled) `BROWSER`.

**Note:** A Member Server that holds the Remote Desktop Services Role with Remote Desktop Licensing Role Service will require a special exception to this recommendation, to allow the `HydraLSPipe` and `TermServLicensing` Named Pipes to be accessed anonymously.

#### Rationale

Limiting named pipes that can be accessed anonymously will reduce the attack surface of the system.

#### Impact

Null session access over named pipes will be disabled unless they are included, and applications that rely on this feature or on unauthenticated access to named pipes will no longer function. The `BROWSER` named pipe may need to be added to this list if the Computer Browser service is needed for supporting legacy components. The Computer Browser service is disabled by default.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\LanManServer\Parameters:NullSessionPipes
```

#### Remediation

To establish the recommended configuration via GP, configure the following UI path:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Named Pipes that can be accessed anonymously
```

#### Default Value

None.

<a id="rec-2-3-10-10"></a>

### 2.3.10.10 Configure 'Network access: Remotely accessible registry paths' is configured (Automated)

*PDF pages 304-305*

> **Derived for automation** (not CIS text): Network access: Remotely accessible registry paths = is configured; HKLM\SYSTEM\CurrentControlSet\Control\SecurePipeServers\Winreg\AllowedExactPaths:Machine

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines which registry paths will be accessible over the network, regardless of the users or groups listed in the access control list (ACL) of the `winreg` registry key.

**Note:** This setting does not exist in Windows XP. There was a setting with that name in Windows XP, but it is called "Network access: Remotely accessible registry paths and sub-paths" in Windows Server 2003, Windows Vista, and Windows Server 2008 (non-R2).

**Note #2:** When you configure this setting you specify a list of one or more objects. The delimiter used when entering the list is a line feed or carriage return, that is, type the first object on the list, press the Enter button, type the next object, press Enter again, etc. The setting value is stored as a comma-delimited list in group policy security templates. It is also rendered as a comma-delimited list in Group Policy Editor's display pane and the Resultant Set of Policy console. It is recorded in the registry as a line-feed delimited list in a REG_MULTI_SZ value.

The recommended state for this setting is:

```
System\CurrentControlSet\Control\ProductOptions System\CurrentControlSet\Control\Server Applications Software\Microsoft\Windows NT\CurrentVersion
```

#### Rationale

The registry is a database that contains computer configuration information, and much of the information is sensitive. An attacker could use this information to facilitate unauthorized activities. To reduce the risk of such an attack, suitable ACLs are assigned throughout the registry to help protect it from access by unauthorized users.

#### Impact

None - this is the default behavior. However, if you remove the default registry paths from the list of accessible ones, remote management tools such as the Microsoft Baseline Security Analyzer and Microsoft Systems Management Server could fail, as they require remote access to the registry to properly monitor and manage computers.

**Note:** If you want to allow remote access, you must also enable the Remote Registry service.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\SecurePipeServers\Winreg\AllowedExactPaths:Machine
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to:

```
System\CurrentControlSet\Control\ProductOptions System\CurrentControlSet\Control\Server Applications Software\Microsoft\Windows NT\CurrentVersion
```

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Remotely accessible registry paths
```

#### Default Value

System\CurrentControlSet\Control\ProductOptions System\CurrentControlSet\Control\Server Applications Software\Microsoft\Windows NT\CurrentVersion

<a id="rec-2-3-10-11"></a>

### 2.3.10.11 Configure 'Network access: Remotely accessible registry paths and sub-paths' is configured (Automated)

*PDF pages 306-308*

> **Derived for automation** (not CIS text): Network access: Remotely accessible registry paths and sub-paths = is configured; HKLM\SYSTEM\CurrentControlSet\Control\SecurePipeServers\Winreg\AllowedPaths:Machine

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines which registry paths and sub-paths will be accessible over the network, regardless of the users or groups listed in the access control list (ACL) of the `winreg` registry key.

**Note:** In Windows XP this setting is called "Network access: Remotely accessible registry paths," the setting with that same name in Windows Vista, Windows Server 2008 (non-R2), and Windows Server 2003 does not exist in Windows XP.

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

None - this is the default behavior. However, if you remove the default registry paths from the list of accessible ones, remote management tools such as the Microsoft Baseline Security Analyzer and Microsoft Systems Management Server could fail, as they require remote access to the registry to properly monitor and manage computers.

**Note:** If you want to allow remote access, you must also enable the Remote Registry service.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\SecurePipeServers\Winreg\AllowedPaths:Machine
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to:

```
System\CurrentControlSet\Control\Print\Printers System\CurrentControlSet\Services\Eventlog
Software\Microsoft\OLAP Server
Software\Microsoft\Windows NT\CurrentVersion\Print
Software\Microsoft\Windows NT\CurrentVersion\Windows System\CurrentControlSet\Control\ContentIndex System\CurrentControlSet\Control\Terminal Server System\CurrentControlSet\Control\Terminal Server\UserConfig System\CurrentControlSet\Control\Terminal Server\DefaultUserConfiguration Software\Microsoft\Windows NT\CurrentVersion\Perflib System\CurrentControlSet\Services\SysmonLog
```

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Remotely accessible registry paths and sub-paths
```

When a server holds the Active Directory Certificate Services Role with Certification Authority Role Service, the above list should also include: `System\CurrentControlSet\Services\CertSvc`. When a server has the WINS Server Feature installed, the above list should also include:

```
System\CurrentControlSet\Services\WINS
```

#### Default Value

System\CurrentControlSet\Control\Print\Printers System\CurrentControlSet\Services\Eventlog Software\Microsoft\OLAP Server Software\Microsoft\Windows NT\CurrentVersion\Print Software\Microsoft\Windows NT\CurrentVersion\Windows System\CurrentControlSet\Control\ContentIndex System\CurrentControlSet\Control\Terminal Server System\CurrentControlSet\Control\Terminal Server\UserConfig System\CurrentControlSet\Control\Terminal Server\DefaultUserConfiguration Software\Microsoft\Windows NT\CurrentVersion\Perflib System\CurrentControlSet\Services\SysmonLog

<a id="rec-2-3-10-12"></a>

### 2.3.10.12 Ensure 'Network access: Restrict anonymous access to Named Pipes and Shares' is set to 'Enabled' (Automated)

*PDF pages 309-311*

> **Derived for automation** (not CIS text): Network access: Restrict anonymous access to Named Pipes and Shares = Enabled; HKLM\SYSTEM\CurrentControlSet\Services\LanManServer\Parameters:RestrictNullSessAccess; HKLM\SYSTEM\CurrentControlSet\Services\LanManServer\Parameters; STIG WN22-SO-000250

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

When enabled, this policy setting restricts anonymous access to only those shares and pipes that are named in the `Network access: Named pipes that can be accessed` `anonymously` and `Network access: Shares that can be accessed anonymously` settings. This policy setting controls null session access to shares on your computers by adding `RestrictNullSessAccess` with the value `1` in the

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\LanManServer\Parameters
```

registry key. This registry value toggles null session shares on or off to control whether the server service restricts unauthenticated clients' access to named resources.

The recommended state for this setting is: `Enabled`.

#### Rationale

Null sessions are a weakness that can be exploited through shares (including the default shares) on computers in your environment.

#### Impact

None - this is the default behavior. If you choose to enable this setting and are supporting Windows NT 4.0 domains, you should check if any of the named pipes are required to maintain trust relationships between the domains, and then add the pipe to the **Network access: Named pipes that can be accessed anonymously** list:

- COMNAP: SNA session access

- COMNODE: SNA session access

- SQL\QUERY: SQL instance access

- SPOOLSS: Spooler service

- LLSRPC: License Logging service

- NETLOGON: Net Logon service

- LSARPC: LSA access

- SAMR: Remote access to SAM objects

- BROWSER: Computer Browser service

Previous to the release of Windows Server 2003 with Service Pack 1 (SP1) these named pipes were allowed anonymous access by default, but with the increased hardening in Windows Server 2003 with SP1 these pipes must be explicitly added if needed.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\LanManServer\Parameters:RestrictNullSessAccess
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Restrict anonymous access to Named Pipes and Shares
```

#### Default Value

Enabled. (Anonymous access is restricted to shares and pipes listed in the `Network` `access: Named pipes that can be accessed anonymously` and `Network access:` `Shares that can be accessed anonymously` settings.)

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254469
Rule ID:  SV-254469r849223_rule
STIG ID:  WN22-SO-000250
Severity: CAT II
```

<a id="rec-2-3-10-13"></a>

### 2.3.10.13 Ensure 'Network access: Restrict clients allowed to make remote calls to SAM' is set to 'Administrators: Remote Access: Allow' (MS only) (Automated)

*PDF pages 312-313*

> **Derived for automation** (not CIS text): Network access: Restrict clients allowed to make remote calls to SAM = Administrators: Remote Access: Allow; HKLM\SYSTEM\CurrentControlSet\Control\Lsa:restrictremotesam; STIG WN22-MS-000060

#### Profile Applicability

- Level 1 - Member Server

- STIG Member Server

#### Description

This policy setting allows you to restrict remote RPC connections to SAM.

The recommended state for this setting is: `Administrators: Remote Access: Allow`.

**Note:** A Windows 10 R1607, Server 2016 or newer OS is required to access and set this value in Group Policy.

**Note #2:** This setting was originally only supported on Windows Server 2016 and newer, then support for it was added to Windows Server 2008 R2 and newer via the March 2017 security patches.

**Note #3:** If your organization is using Azure Advanced Threat Protection (APT), the service account, “AATP Service” will need to be added to the recommendation configuration. For more information on adding the “AATP Service” account please see Configure SAM-R to enable lateral movement path detection in Microsoft Defender for Identity | Microsoft Docs.

#### Rationale

To ensure that an unauthorized user cannot anonymously list local account names or groups and use the information to attempt to guess passwords or perform social engineering attacks. (Social engineering attacks try to deceive users in some way to obtain passwords or some form of security information.)

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Lsa:restrictremotesam
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Administrators: Remote Access: Allow`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Restrict clients allowed to make remote calls to SAM
```

#### Default Value

Administrators: Remote Access: Allow.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254433
Rule ID:  SV-254433r877392_rule
STIG ID:  WN22-MS-000060
Severity: CAT II
```

<a id="rec-2-3-10-14"></a>

### 2.3.10.14 Ensure 'Network access: Shares that can be accessed anonymously' is set to 'None' (Automated)

*PDF pages 314-315*

> **Derived for automation** (not CIS text): Network access: Shares that can be accessed anonymously = None; HKLM\SYSTEM\CurrentControlSet\Services\LanManServer\Parameters:NullSessionShares

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines which network shares can be accessed by anonymous users. The default configuration for this policy setting has little effect because all users have to be authenticated before they can access shared resources on the server.

The recommended state for this setting is: `<blank>` (i.e. None).

#### Rationale

It is very dangerous to allow any values in this setting. Any shares that are listed can be accessed by any network user, which could lead to the exposure or corruption of sensitive data.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\LanManServer\Parameters:NullSessionShares
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `<blank>` (i.e. None):

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Shares that can be accessed anonymously
```

#### Default Value

None. (Only authenticated users will have access to all shared resources on the server.)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-2-3-10-15"></a>

### 2.3.10.15 Ensure 'Network access: Sharing and security model for local accounts' is set to 'Classic - local users authenticate as themselves' (Automated)

*PDF pages 316-317*

> **Derived for automation** (not CIS text): Network access: Sharing and security model for local accounts = Classic - local users authenticate as themselves; HKLM\SYSTEM\CurrentControlSet\Control\Lsa:ForceGuest

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines how network logons that use local accounts are authenticated. The Classic option allows precise control over access to resources, including the ability to assign different types of access to different users for the same resource. The Guest only option allows you to treat all users equally. In this context, all users authenticate as Guest only to receive the same access level to a given resource.

The recommended state for this setting is: `Classic - local users authenticate as` `themselves`.

**Note:** This setting does not affect interactive logons that are performed remotely by using such services as Telnet or Remote Desktop Services (formerly called Terminal Services).

#### Rationale

With the Guest only model, any user who can authenticate to your computer over the network does so with guest privileges, which probably means that they will not have write access to shared resources on that computer. Although this restriction does increase security, it makes it more difficult for authorized users to access shared resources on those computers because ACLs on those resources must include access control entries (ACEs) for the Guest account. With the Classic model, local accounts should be password protected. Otherwise, if Guest access is enabled, anyone can use those user accounts to access shared system resources.

#### Impact

None - this is the default configuration for domain-joined computers.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Lsa:ForceGuest
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Classic - local users authenticate as themselves`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Sharing and security model for local accounts
```

#### Default Value

On domain-joined computers: Classic - local users authenticate as themselves. (Network logons that use local account credentials authenticate by using those credentials.)

On stand-alone computers: Guest only - local users authenticate as Guest. (Network logons that use local accounts are automatically mapped to the Guest account.)

## 2.3.11 Network security

This section contains recommendations related to network security.

<a id="rec-2-3-11-1"></a>

### 2.3.11.1 Ensure 'Network security: Allow Local System to use computer identity for NTLM' is set to 'Enabled' (Automated)

*PDF pages 319-320*

> **Derived for automation** (not CIS text): Network security: Allow Local System to use computer identity for NTLM = Enabled; HKLM\SYSTEM\CurrentControlSet\Control\Lsa:UseMachineId; STIG WN22-SO-000260

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines whether Local System services that use Negotiate when reverting to NTLM authentication can use the computer identity. This policy is supported on at least Windows 7 or Windows Server 2008 R2.

The recommended state for this setting is: `Enabled`.

#### Rationale

When connecting to computers running versions of Windows earlier than Windows Vista or Windows Server 2008 (non-R2), services running as Local System and using SPNEGO (Negotiate) that revert to NTLM use the computer identity. In Windows 7, if you are connecting to a computer running Windows Server 2008 or Windows Vista, then a system service uses either the computer identity or a NULL session. When connecting with a NULL session, a system-generated session key is created, which provides no protection but allows applications to sign and encrypt data without errors. When connecting with the computer identity, both signing and encryption is supported in order to provide data protection.

#### Impact

Services running as Local System that use Negotiate when reverting to NTLM authentication will use the computer identity. This might cause some authentication requests between Windows operating systems to fail and log an error.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Lsa:UseMachineId
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Network security: Allow Local System to use computer identity for NTLM
```

#### Default Value

Disabled. (Services running as Local System that use Negotiate when reverting to NTLM authentication will authenticate anonymously.)

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254470
Rule ID:  SV-254470r849226_rule
STIG ID:  WN22-SO-000260
Severity: CAT II
```

<a id="rec-2-3-11-2"></a>

### 2.3.11.2 Ensure 'Network security: Allow LocalSystem NULL session fallback' is set to 'Disabled' (Automated)

*PDF pages 321-322*

> **Derived for automation** (not CIS text): Network security: Allow LocalSystem NULL session fallback = Disabled; HKLM\SYSTEM\CurrentControlSet\Control\Lsa\MSV1_0:AllowNullSessionFallback; STIG WN22-SO-000270

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines whether NTLM is allowed to fall back to a NULL session when used with LocalSystem.

The recommended state for this setting is: `Disabled`.

#### Rationale

NULL sessions are less secure because by definition they are unauthenticated.

#### Impact

Any applications that require NULL sessions for LocalSystem will not work as designed.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Lsa\MSV1_0:AllowNullSessionFallback
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Network security: Allow LocalSystem NULL session fallback
```

#### Default Value

On Windows Server 2008 (non-R2): Enabled. (NTLM will be permitted to fall back to a NULL session when used with LocalSystem.)

On Windows Server 2008 R2 and newer: Disabled. (NTLM will not be permitted to fall back to a NULL session when used with LocalSystem.)

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254471
Rule ID:  SV-254471r849229_rule
STIG ID:  WN22-SO-000270
Severity: CAT II
```

<a id="rec-2-3-11-3"></a>

### 2.3.11.3 Ensure 'Network Security: Allow PKU2U authentication requests to this computer to use online identities' is set to 'Disabled' (Automated)

*PDF pages 323-324*

> **Derived for automation** (not CIS text): Network Security: Allow PKU2U authentication requests to this computer to use online identities = Disabled; HKLM\SYSTEM\CurrentControlSet\Control\Lsa\pku2u:AllowOnlineID; STIG WN22-SO-000280

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This setting determines if online identities are able to authenticate to this computer.

The Public Key Cryptography Based User-to-User (PKU2U) protocol introduced in Windows 7 and Windows Server 2008 R2 is implemented as a security support provider (SSP). The SSP enables peer-to-peer authentication, particularly through the Windows 7 media and file sharing feature called HomeGroup, which permits sharing between computers that are not members of a domain.

With PKU2U, a new extension was introduced to the Negotiate authentication package, `Spnego.dll`. In previous versions of Windows, Negotiate decided whether to use Kerberos or NTLM for authentication. The extension SSP for Negotiate, `Negoexts.dll`, which is treated as an authentication protocol by Windows, supports Microsoft SSPs including PKU2U.

When computers are configured to accept authentication requests by using online IDs, `Negoexts.dll` calls the PKU2U SSP on the computer that is used to log on. The PKU2U SSP obtains a local certificate and exchanges the policy between the peer computers. When validated on the peer computer, the certificate within the metadata is sent to the logon peer for validation and associates the user's certificate to a security token and the logon process completes.

The recommended state for this setting is: `Disabled`.

#### Rationale

The PKU2U protocol is a peer-to-peer authentication protocol - authentication should be managed centrally in most managed networks.

#### Impact

None - this is the default configuration for domain-joined computers.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Lsa\pku2u:AllowOnlineID
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Network Security: Allow PKU2U authentication requests to this computer to use online identities
```

#### Default Value

Disabled. (Online identities will not to be allowed to authenticate to a domain-joined machine.)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254472
Rule ID:  SV-254472r849232_rule
STIG ID:  WN22-SO-000280
Severity: CAT II
```

<a id="rec-2-3-11-4"></a>

### 2.3.11.4 Ensure 'Network security: Configure encryption types allowed for Kerberos' is set to 'AES128_HMAC_SHA1, AES256_HMAC_SHA1, Future encryption types' (Automated)

*PDF pages 325-327*

> **Derived for automation** (not CIS text): Network security: Configure encryption types allowed for Kerberos = AES128_HMAC_SHA1, AES256_HMAC_SHA1, Future encryption types; HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System\Kerberos\Parameters:SupportedEncryptionTypes; STIG WN22-SO-000290

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting allows you to set the encryption types that Kerberos is allowed to use.

The recommended state for this setting is: `AES128_HMAC_SHA1, AES256_HMAC_SHA1,` `Future encryption types`.

**Note:** Some legacy applications and OSes may still require `RC4_HMAC_MD5` - we recommend you test in your environment and verify whether you can safely remove it.

#### Rationale

The strength of each encryption algorithm varies from one to the next, choosing stronger algorithms will reduce the risk of compromise however doing so may cause issues when the computer attempts to authenticate with systems that do not support them.

#### Impact

If not selected, the encryption type will not be allowed. This setting may affect compatibility with client computers or services and applications. Multiple selections are permitted.

**Note:** Some legacy applications and OSes may still require `RC4_HMAC_MD5` - we recommend you test in your environment and verify whether you can safely remove it.

**Note #2:** Windows Server 2008 (non-R2) and below allow DES for Kerberos by default, but later OS versions do not.

**Note #3:** Some prerequisites might need to be met on Domain Controllers to support Kerberos AES 128 and 256 bit encryption types, as well as enabling support for Kerberos AES 128 and 256 bit on user accounts (in account options) for this recommendation to work correctly.

**Note #4:** If your organization uses Azure Files, please note that Microsoft did not introduce AES 256 Kerberos encryption support for it until AD DS authentication module v0.2.2. Please see this link for more information:

Azure Files on-premises AD DS Authentication support for AES 256 Kerberos encryption | Microsoft Docs

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System\Kerberos\Parameters:SupportedEncryptionTypes
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `AES128_HMAC_SHA1, AES256_HMAC_SHA1, Future encryption types`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Network security: Configure encryption types allowed for Kerberos
```

#### Default Value

RC4_HMAC_MD5, AES128_HMAC_SHA1, AES256_HMAC_SHA1, Future encryption types.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |
| v7 | 18.5 Use Only Standardized and Extensively Reviewed Encryption Algorithms<br>Use only standardized and extensively reviewed encryption algorithms. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254473
Rule ID:  SV-254473r849235_rule
STIG ID:  WN22-SO-000290
Severity: CAT II
```

<a id="rec-2-3-11-5"></a>

### 2.3.11.5 Ensure 'Network security: Do not store LAN Manager hash value on next password change' is set to 'Enabled' (Automated)

*PDF pages 328-329*

> **Derived for automation** (not CIS text): Network security: Do not store LAN Manager hash value on next password change = Enabled; HKLM\SYSTEM\CurrentControlSet\Control\Lsa:NoLMHash; STIG WN22-SO-000300

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines whether the LAN Manager (LM) hash value for the new password is stored when the password is changed. The LM hash is relatively weak and prone to attack compared to the cryptographically stronger Microsoft Windows NT hash. Since LM hashes are stored on the local computer in the security database, passwords can then be easily compromised if the database is attacked.

**Note:** Older operating systems and some third-party applications may fail when this policy setting is enabled. Also, note that the password will need to be changed on all accounts after you enable this setting to gain the proper benefit.

The recommended state for this setting is: `Enabled`.

#### Rationale

The SAM file can be targeted by attackers who seek access to username and password hashes. Such attacks use special tools to crack passwords, which can then be used to impersonate users and gain access to resources on your network. These types of attacks will not be prevented if you enable this policy setting, but it will be much more difficult for these types of attacks to succeed.

#### Impact

None - this is the default behavior. Earlier operating systems such as Windows 95, Windows 98, and Windows ME as well as some third-party applications will fail.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Lsa:NoLMHash
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Network security: Do not store LAN Manager hash value on next password change
```

#### Default Value

Enabled. (LAN Manager hash values are not stored when passwords are changed.)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.11 Encrypt Sensitive Data at Rest<br>Encrypt sensitive data at rest on servers, applications, and databases containing sensitive data. Storage-layer encryption, also known as server-side encryption, meets the minimum requirement of this Safeguard. Additional encryption methods may include application-layer encryption, also known as client-side encryption, where access to the data storage device(s) does not permit access to the plain-text data. |  | ● | ● |
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254474
Rule ID:  SV-254474r877397_rule
STIG ID:  WN22-SO-000300
Severity: CAT I
```

<a id="rec-2-3-11-6"></a>

### 2.3.11.6 Ensure 'Network security: Force logoff when logon hours expire' is set to 'Enabled' (Manual)

*PDF pages 330-331*

> **Derived for automation** (not CIS text): Network security: Force logoff when logon hours expire = Enabled

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines whether to disconnect users who are connected to the local computer outside their user account's valid logon hours. This setting affects the Server Message Block (SMB) component. If you enable this policy setting you should also enable Microsoft network server: Disconnect clients when logon hours expire (Rule 2.3.9.4).

The recommended state for this setting is: `Enabled`.

#### Rationale

If this setting is disabled, a user could remain connected to the computer outside of their allotted logon hours.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`.

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Network security: Force logoff when logon hours expire
```

#### Default Value

Enabled. (When a user's logon time expires, client sessions with the SMB server will be forcibly disconnected. The user will be unable to log on to the computer until their next scheduled access time commences.)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.6 Centralize Account Management<br>Centralize account management through a directory or identity service. |  | ● | ● |
| v7 | 16.13 Alert on Account Login Behavior Deviation<br>Alert when users deviate from normal login behavior, such as time-of-day, workstation location and duration. |  |  | ● |

<a id="rec-2-3-11-7"></a>

### 2.3.11.7 Ensure 'Network security: LAN Manager authentication level' is set to 'Send NTLMv2 response only. Refuse LM & NTLM' (Automated)

*PDF pages 332-334*

> **Derived for automation** (not CIS text): Network security: LAN Manager authentication level = Send NTLMv2 response only. Refuse LM & NTLM; HKLM\SYSTEM\CurrentControlSet\Control\Lsa:LmCompatibilityLevel; STIG WN22-SO-000310

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

LAN Manager (LM) was a family of early Microsoft client/server software (predating Windows NT) that allowed users to link personal computers together on a single network. LM network capabilities included transparent file and print sharing, user security features, and network administration tools. In Active Directory domains, the Kerberos protocol is the default authentication protocol. However, if the Kerberos protocol is not negotiated for some reason, Active Directory will use LM, NTLM, or NTLMv2. LAN Manager authentication includes the LM, NTLM, and NTLM version 2 (NTLMv2) variants, and is the protocol that is used to authenticate all Windows clients when they perform the following operations:

- Join a domain

- Authenticate between Active Directory forests

- Authenticate to down-level domains

- Authenticate to computers that do not run Windows 2000, Windows Server 2003, or Windows XP

- Authenticate to computers that are not in the domain

The Network security: LAN Manager authentication level setting determines which challenge/response authentication protocol is used for network logons. This choice affects the level of authentication protocol used by clients, the level of session security negotiated, and the level of authentication accepted by servers.

The recommended state for this setting is: `Send NTLMv2 response only. Refuse LM &` `NTLM`.

#### Rationale

Windows 2000 and Windows XP clients were configured by default to send LM and NTLM authentication responses (Windows 95-based and Windows 98-based clients only send LM). The default settings in OSes predating Windows Vista / Windows Server 2008 (non-R2) allowed all clients to authenticate with servers and use their resources. However, this meant that LM responses - the weakest form of authentication response - were sent over the network, and it was potentially possible for attackers to sniff that traffic to more easily reproduce the user's password.

The Windows 95, Windows 98, and Windows NT operating systems cannot use the Kerberos version 5 protocol for authentication. For this reason, in a Windows Server 2003 domain, these computers authenticate by default with both the LM and NTLM protocols for network authentication. You can enforce a more secure authentication protocol for Windows 95, Windows 98, and Windows NT by using NTLMv2. For the logon process, NTLMv2 uses a secure channel to protect the authentication process. Even if you use NTLMv2 for older clients and servers, Windows-based clients and servers that are members of the domain will use the Kerberos authentication protocol to authenticate with Windows Server 2003 or newer Domain Controllers. For these reasons, it is strongly preferred to restrict the use of LM & NTLM (non-v2) as much as possible.

#### Impact

Clients use NTLMv2 authentication only and use NTLMv2 session security if the server supports it; Domain Controllers refuse LM and NTLM (accept only NTLMv2 authentication). Clients that do not support NTLMv2 authentication will not be able to authenticate in the domain and access domain resources by using LM and NTLM.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Lsa:LmCompatibilityLevel
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to: `Send` `NTLMv2 response only. Refuse LM & NTLM`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Network security: LAN Manager authentication level
```

#### Default Value

Send NTLMv2 response only. (Clients use NTLMv2 authentication only and use NTLMv2 session security if the server supports it; Domain Controllers accept LM, NTLM & NTLMv2 authentication.)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 18.5 Use Only Standardized and Extensively Reviewed Encryption Algorithms<br>Use only standardized and extensively reviewed encryption algorithms. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254475
Rule ID:  SV-254475r849241_rule
STIG ID:  WN22-SO-000310
Severity: CAT II
```

<a id="rec-2-3-11-8"></a>

### 2.3.11.8 Ensure 'Network security: LDAP client signing requirements' is set to 'Negotiate signing' or higher (Automated)

*PDF pages 335-336*

> **Derived for automation** (not CIS text): Network security: LDAP client signing requirements = Negotiate signing; HKLM\SYSTEM\CurrentControlSet\Services\LDAP:LDAPClientIntegrity; STIG WN22-SO-000320

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines the level of data signing that is requested on behalf of clients that issue LDAP BIND requests.

**Note:** This policy setting does not have any impact on LDAP simple bind (`ldap_simple_bind`) or LDAP simple bind through SSL (`ldap_simple_bind_s`). No Microsoft LDAP clients that are included with Windows XP Professional use `ldap_simple_bind` or `ldap_simple_bind_s` to communicate with a Domain Controller.

The recommended state for this setting is: `Negotiate signing`. Configuring this setting to `Require signing` also conforms to the benchmark.

#### Rationale

Unsigned network traffic is susceptible to man-in-the-middle attacks in which an intruder captures the packets between the client and server, modifies them, and then forwards them to the server. For an LDAP server, this susceptibility means that an attacker could cause a server to make decisions that are based on false or altered data from the LDAP queries. To lower this risk in your network, you can implement strong physical security measures to protect the network infrastructure. Also, you can make all types of man-in-the-middle attacks extremely difficult if you require digital signatures on all network packets by means of IPsec authentication headers.

#### Impact

None - this is the default behavior. However, if you choose instead to configure the server to require LDAP signatures then you must also configure the client. If you do not configure the client it will not be able to communicate with the server, which could cause many features to fail, including user authentication, Group Policy, and logon scripts, because the caller will be told that the LDAP BIND command request failed.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\LDAP:LDAPClientIntegrity
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Negotiate signing` (configuring to `Require signing` also conforms to the benchmark):

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Network security: LDAP client signing requirements
```

#### Default Value

Negotiate signing. (If Transport Layer Security/Secure Sockets Layer (TLS/SSL) has not been started, the LDAP BIND request is initiated with the LDAP data signing option set in addition to the caller-specified options. If TLS/SSL has been started, the LDAP BIND request is initiated with the caller-specified options.)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 18.5 Use Only Standardized and Extensively Reviewed Encryption Algorithms<br>Use only standardized and extensively reviewed encryption algorithms. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254476
Rule ID:  SV-254476r849244_rule
STIG ID:  WN22-SO-000320
Severity: CAT II
```

<a id="rec-2-3-11-9"></a>

### 2.3.11.9 Ensure 'Network security: Minimum session security for NTLM SSP based (including secure RPC) clients' is set to 'Require NTLMv2 session security, Require 128-bit encryption' (Automated)

*PDF pages 337-338*

> **Derived for automation** (not CIS text): Network security: Minimum session security for NTLM SSP based (including secure RPC) clients = Require NTLMv2 session security, Require 128-bit encryption; HKLM\SYSTEM\CurrentControlSet\Control\Lsa\MSV1_0:NTLMMinClientSec; STIG WN22-SO-000330

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines which behaviors are allowed by clients for applications using the NTLM Security Support Provider (SSP). The SSP Interface (SSPI) is used by applications that need authentication services. The setting does not modify how the authentication sequence works but instead require certain behaviors in applications that use the SSPI.

The recommended state for this setting is: `Require NTLMv2 session security, Require` `128-bit encryption`.

**Note:** These values are dependent on the Network security: LAN Manager Authentication Level (Rule 2.3.11.7) security setting value.

#### Rationale

You can enable both options for this policy setting to help protect network traffic that uses the NTLM Security Support Provider (NTLM SSP) from being exposed or tampered with by an attacker who has gained access to the same network. In other words, these options help protect against man-in-the-middle attacks.

#### Impact

NTLM connections will fail if NTLMv2 protocol and strong encryption (128-bit) are not **both** negotiated. Client applications that are enforcing these settings will be unable to communicate with older servers that do not support them.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Lsa\MSV1_0:NTLMMinClientSec
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Require NTLMv2 session security, Require 128-bit encryption`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Network security: Minimum session security for NTLM SSP based (including secure RPC) clients
```

#### Default Value

On Windows Server 2008 (non-R2): No requirements.

On Windows Server 2008 R2 and newer: Require 128-bit encryption. (NTLM connections will fail if strong encryption (128-bit) is not negotiated.)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 18.5 Use Only Standardized and Extensively Reviewed Encryption Algorithms<br>Use only standardized and extensively reviewed encryption algorithms. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254477
Rule ID:  SV-254477r849247_rule
STIG ID:  WN22-SO-000330
Severity: CAT II
```

<a id="rec-2-3-11-10"></a>

### 2.3.11.10 Ensure 'Network security: Minimum session security for NTLM SSP based (including secure RPC) servers' is set to 'Require NTLMv2 session security, Require 128-bit encryption' (Automated)

*PDF pages 339-340*

> **Derived for automation** (not CIS text): Network security: Minimum session security for NTLM SSP based (including secure RPC) servers = Require NTLMv2 session security, Require 128-bit encryption; HKLM\SYSTEM\CurrentControlSet\Control\Lsa\MSV1_0:NTLMMinServerSec; STIG WN22-SO-000340

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines which behaviors are allowed by servers for applications using the NTLM Security Support Provider (SSP). The SSP Interface (SSPI) is used by applications that need authentication services. The setting does not modify how the authentication sequence works but instead require certain behaviors in applications that use the SSPI.

The recommended state for this setting is: `Require NTLMv2 session security, Require` `128-bit encryption`.

**Note:** These values are dependent on the Network security: LAN Manager Authentication Level (Rule 2.3.11.7) security setting value.

#### Rationale

You can enable all of the options for this policy setting to help protect network traffic that uses the NTLM Security Support Provider (NTLM SSP) from being exposed or tampered with by an attacker who has gained access to the same network. That is, these options help protect against man-in-the-middle attacks.

#### Impact

NTLM connections will fail if NTLMv2 protocol and strong encryption (128-bit) are not **both** negotiated. Server applications that are enforcing these settings will be unable to communicate with older servers that do not support them.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Lsa\MSV1_0:NTLMMinServerSec
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Require NTLMv2 session security, Require 128-bit encryption`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Network security: Minimum session security for NTLM SSP based (including secure RPC) servers
```

#### Default Value

On Windows Server 2008 (non-R2): No requirements.

On Windows Server 2008 R2 and newer: Require 128-bit encryption. (NTLM connections will fail if strong encryption (128-bit) is not negotiated.)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 18.5 Use Only Standardized and Extensively Reviewed Encryption Algorithms<br>Use only standardized and extensively reviewed encryption algorithms. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254478
Rule ID:  SV-254478r849250_rule
STIG ID:  WN22-SO-000340
Severity: CAT II
```

## 2.3.12 Recovery console

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 2.3.13 Shutdown

This section contains recommendations related to the Windows shutdown functionality.

<a id="rec-2-3-13-1"></a>

### 2.3.13.1 Ensure 'Shutdown: Allow system to be shut down without having to log on' is set to 'Disabled' (Automated)

*PDF pages 342-343*

> **Derived for automation** (not CIS text): Shutdown: Allow system to be shut down without having to log on = Disabled; HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:ShutdownWithoutLogon

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines whether a computer can be shut down when a user is not logged on. If this policy setting is enabled, the shutdown command is available on the Windows logon screen. It is recommended to disable this policy setting to restrict the ability to shut down the computer to users with credentials on the system.

The recommended state for this setting is: `Disabled`.

**Note:** In Server 2008 R2 and older versions, this setting had no impact on Remote Desktop (RDP) / Terminal Services sessions - it only affected the local console. However, Microsoft changed the behavior in Windows Server 2012 (non-R2) and above, where if set to Enabled, RDP sessions are also allowed to shut down or restart the server.

#### Rationale

Users who can access the console locally could shut down the computer. Attackers could also walk to the local console and restart the server, which would cause a temporary DoS condition. Attackers could also shut down the server and leave all of its applications and services unavailable. As noted in the Description above, the Denial of Service (DoS) risk of enabling this setting dramatically increases in Windows Server 2012 (non-R2) and above, as even remote users could then shut down or restart the server from the logon screen of an RDP session.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:ShutdownWithoutLogon
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\Shutdown: Allow system to be shut down without having to log on
```

#### Default Value

Disabled. (Operators will have to log on to servers to shut them down or restart them.)

## 2.3.14 System cryptography

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

<a id="rec-2-3-14-1"></a>

### 2.3.14.1 Ensure 'System cryptography: Force strong key protection for user keys stored on the computer' is set to 'User must enter a password each time they use a key' (Automated)

*PDF pages 345-346*

> **Derived for automation** (not CIS text): System cryptography: Force strong key protection for user keys stored on the computer = User must enter a password each time they use a key; HKLM\Software\Policies\Microsoft\Cryptography:ForceKeyProtection; STIG WN22-SO-000350

#### Profile Applicability

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines whether users can use private keys, such as their Secure/Multipurpose Internet Mail Extensions (S/MIME) key, without a password.

The STIG recommended state for this setting is: `User must enter a password each` `time they use a key`.

#### Rationale

If a private key is compromised, an attacker can use the keys that are stored to gain access to the network. If users must provide a password each time they use the key, it will make it more difficult for an attacker to access locally stored keys.

#### Impact

A user must provide a password each time they use a key. This is in addition to their domain password.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Cryptography:ForceKeyProtection
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `User` `must enter a password each time they use a key`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\System Cryptography: Force strong key protection for user keys stored on the computer
```

#### Default Value

Not Configured

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.11 Encrypt Sensitive Data at Rest<br>Encrypt sensitive data at rest on servers, applications, and databases containing sensitive data. Storage-layer encryption, also known as server-side encryption, meets the minimum requirement of this Safeguard. Additional encryption methods may include application-layer encryption, also known as client-side encryption, where access to the data storage device(s) does not permit access to the plain-text data. |  | ● | ● |
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254479
Rule ID:  SV-254479r849253_rule
STIG ID:  WN22-SO-000350
Severity: CAT II
```

<a id="rec-2-3-14-2"></a>

### 2.3.14.2 Ensure 'System cryptography: Use FIPS compliant algorithms for encryption, hashing, and signing' is set to 'Enabled' (Automated)

*PDF pages 347-349*

> **Derived for automation** (not CIS text): System cryptography: Use FIPS compliant algorithms for encryption, hashing, and signing = Enabled; HKLM\SYSTEM\CurrentControlSet\Control\Lsa\FIPSAlgorithmPolicy:Enabled; STIG WN22-SO-000360

#### Profile Applicability

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines if the Federal Information Processing Standard (FIPS) compliant algorithms for encryption, hashing, and signing are used.

FIPS is a set of security implementation standards that are used for document processing, encryption algorithms and other information technology standards. These standards are used by departments and agencies of the United States federal government.

The STIG recommended state for this setting is: `Enabled`.

**Note:** For TLS/SSL this setting determines whether the security provider supports only the FIPS-compliant strong cipher suite known as TLS_RSA_WITH_3DES_EDE_CBC_SHA.

**Note #2:** For the Encrypting File System (EFS) service, this policy setting supports the 3DES and Advanced Encryption Standard (AES) encryption algorithms for encrypting file data supported by the NTFS file system.

**Note #3:** For Remote Desktop Services (RDP), this policy should only be enabled if the 3DES encryption algorithm is supported.

**Note #4:** For BitLocker this policy setting needs to be enabled before any encryption key is generated.

**Note #5:** For more information on this policy setting please visit System cryptography Use FIPS compliant algorithms for encryption, hashing, and signing (Windows 10) - Windows security | Microsoft Docs and FIPS 140 Validation - Windows security | Microsoft Docs.

#### Rationale

This policy setting ensures that the system uses algorithms that are Federal Information Processing Standard (FIPS) compliant for digital encryption, hashing, and signing.

#### Impact

Client devices that have this policy setting enabled will not be able to communicate by means of digitally encrypted or signed protocols with servers that do not support these algorithms. Network clients that do not support these algorithms will not be able to use servers that require them for network communications.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Lsa\FIPSAlgorithmPolicy:Enabled
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\System cryptography: Use FIPS compliant algorithms for encryption, hashing, and signing
```

#### Default Value

Disabled.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v8 | 3.11 Encrypt Sensitive Data at Rest<br>Encrypt sensitive data at rest on servers, applications, and databases containing sensitive data. Storage-layer encryption, also known as server-side encryption, meets the minimum requirement of this Safeguard. Additional encryption methods may include application-layer encryption, also known as client-side encryption, where access to the data storage device(s) does not permit access to the plain-text data. |  | ● | ● |
| v7 | 18.5 Use Only Standardized and Extensively Reviewed Encryption Algorithms<br>Use only standardized and extensively reviewed encryption algorithms. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254480
Rule ID:  SV-254480r877466_rule
STIG ID:  WN22-SO-000360
Severity: CAT II
```

## 2.3.15 System objects

This section contains recommendations related to system objects.

<a id="rec-2-3-15-1"></a>

### 2.3.15.1 Ensure 'System objects: Require case insensitivity for non-Windows subsystems' is set to 'Enabled' (Automated)

*PDF pages 351-352*

> **Derived for automation** (not CIS text): System objects: Require case insensitivity for non-Windows subsystems = Enabled; HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\Kernel:ObCaseInsensitive

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines whether case insensitivity is enforced for all subsystems. The Microsoft Win32 subsystem is case insensitive. However, the kernel supports case sensitivity for other subsystems, such as the Portable Operating System Interface for UNIX (POSIX). Because Windows is case insensitive (but the POSIX subsystem will support case sensitivity), failure to enforce this policy setting makes it possible for a user of the POSIX subsystem to create a file with the same name as another file by using mixed case to label it. Such a situation can block access to these files by another user who uses typical Win32 tools, because only one of the files will be available.

The recommended state for this setting is: `Enabled`.

#### Rationale

Because Windows is case-insensitive but the POSIX subsystem will support case sensitivity, failure to enable this policy setting would make it possible for a user of that subsystem to create a file with the same name as another file but with a different mix of upper and lower case letters. Such a situation could potentially confuse users when they try to access such files from normal Win32 tools because only one of the files will be available.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Session Manager\Kernel:ObCaseInsensitive
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\System objects: Require case insensitivity for non-Windows subsystems
```

#### Default Value

Enabled. (All subsystems will be forced to observe case insensitivity. This configuration may confuse users who are familiar with any UNIX-based operating systems that is case-sensitive.)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v8 | 5.1 Establish and Maintain an Inventory of Accounts<br>Establish and maintain an inventory of all accounts managed in the enterprise. The inventory must include both user and administrator accounts. The inventory, at a minimum, should contain the person’s name, username, start/stop dates, and department. Validate that all active accounts are authorized, on a recurring schedule at a minimum quarterly, or more frequently. | ● | ● | ● |

<a id="rec-2-3-15-2"></a>

### 2.3.15.2 Ensure 'System objects: Strengthen default permissions of internal system objects (e.g. Symbolic Links)' is set to 'Enabled' (Automated)

*PDF pages 353-354*

> **Derived for automation** (not CIS text): System objects: Strengthen default permissions of internal system objects (e.g. Symbolic Links) = Enabled; HKLM\SYSTEM\CurrentControlSet\Control\Session Manager:ProtectionMode; STIG WN22-SO-000370

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines the strength of the default discretionary access control list (DACL) for objects. Active Directory maintains a global list of shared system resources, such as DOS device names, mutexes, and semaphores. In this way, objects can be located and shared among processes. Each type of object is created with a default DACL that specifies who can access the objects and what permissions are granted.

The recommended state for this setting is: `Enabled`.

#### Rationale

This setting determines the strength of the default DACL for objects. Windows maintains a global list of shared computer resources so that objects can be located and shared among processes. Each type of object is created with a default DACL that specifies who can access the objects and with what permissions.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Session Manager:ProtectionMode
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\System objects: Strengthen default permissions of internal system objects (e.g. Symbolic Links)
```

#### Default Value

Enabled. (The default DACL is stronger, allowing users who are not administrators to read shared objects but not allowing these users to modify shared objects that they did not create.)

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254481
Rule ID:  SV-254481r849259_rule
STIG ID:  WN22-SO-000370
Severity: CAT II
```

## 2.3.16 System settings

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 2.3.17 User Account Control

This section contains recommendations related to User Account Control.

<a id="rec-2-3-17-1"></a>

### 2.3.17.1 Ensure 'User Account Control: Admin Approval Mode for the Built-in Administrator account' is set to 'Enabled' (Automated)

*PDF pages 356-357*

> **Derived for automation** (not CIS text): User Account Control: Admin Approval Mode for the Built-in Administrator account = Enabled; HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:FilterAdministratorToken; STIG WN22-SO-000380

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting controls the behavior of Admin Approval Mode for the built-in Administrator account.

The recommended state for this setting is: `Enabled`.

#### Rationale

One of the risks that the User Account Control feature introduced with Windows Vista is trying to mitigate is that of malicious software running under elevated credentials without the user or administrator being aware of its activity. An attack vector for these programs was to discover the password of the account named "Administrator" because that user account was created for all installations of Windows. To address this risk, in Windows Vista or newer, the built-in Administrator account is now disabled by default. In a default installation of a new computer, accounts with administrative control over the computer are initially set up in one of two ways:

- If the computer is not joined to a domain, the first user account you create has the equivalent permissions as a local administrator.

- If the computer is joined to a domain, no local administrator accounts are created. The Enterprise or Domain Administrator must log on to the computer and create one if a local administrator account is warranted.

Once Windows is installed, the built-in Administrator account may be manually enabled, but we strongly recommend that this account remain disabled.

#### Impact

The built-in Administrator account uses Admin Approval Mode. Users that log on using the local Administrator account will be prompted for consent whenever a program requests an elevation in privilege, just like any other user would.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:FilterAdministratorToken
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\User Account Control: Admin Approval Mode for the Built-in Administrator account
```

#### Default Value

Disabled. (The built-in Administrator account runs all applications with full administrative privilege.)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254482
Rule ID:  SV-254482r849262_rule
STIG ID:  WN22-SO-000380
Severity: CAT II
```

<a id="rec-2-3-17-2"></a>

### 2.3.17.2 Ensure 'User Account Control: Allow UIAccess applications to prompt for elevation without using the secure desktop' is set to 'Disabled' (Automated)

*PDF pages 358-359*

> **Derived for automation** (not CIS text): User Account Control: Allow UIAccess applications to prompt for elevation without using the secure desktop = Disabled; HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:EnableUIADesktopToggle; STIG WN22-SO-000390

#### Profile Applicability

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting controls whether User Interface Accessibility (UIAccess or UIA) programs can automatically disable the secure desktop for elevation prompts used by a standard user.

The recommended STIG state for this setting is: `Disabled`.

#### Rationale

Standard elevation prompt dialog boxes can be spoofed, which may cause users to disclose their passwords to malicious software. The secure desktop presents a very distinct appearance when prompting for elevation, where the user desktop dims, and the elevation prompt UI is more prominent. This increases the likelihood that users who become accustomed to the secure desktop will recognize a spoofed elevation prompt dialog box and not fall for the trick.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:EnableUIADesktopToggle
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\User Account Control: Allow UIAccess applications to prompt for elevation without using the secure desktop
```

#### Default Value

Disabled. (The secure desktop can be disabled only by the user of the interactive desktop or by disabling the User Account Control: Switch to the secure desktop when prompting for elevation policy setting.)

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254483
Rule ID:  SV-254483r849265_rule
STIG ID:  WN22-SO-000390
Severity: CAT II
```

<a id="rec-2-3-17-3"></a>

### 2.3.17.3 Ensure 'User Account Control: Behavior of the elevation prompt for administrators in Admin Approval Mode' is set to 'Prompt for consent on the secure desktop' or higher (Automated)

*PDF pages 360-361*

> **Derived for automation** (not CIS text): User Account Control: Behavior of the elevation prompt for administrators in Admin Approval Mode = Prompt for consent on the secure desktop; HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:ConsentPromptBehaviorAdmin

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting controls the behavior of the elevation prompt for administrators.

The recommended state for this setting is: `Prompt for consent on the secure` `desktop`. Configuring this setting to `Prompt for credentials on the secure desktop` also conforms to the benchmark.

#### Rationale

One of the risks that the UAC feature introduced with Windows Vista is trying to mitigate is that of malicious software running under elevated credentials without the user or administrator being aware of its activity. This setting raises awareness to the administrator of elevated privilege operations and permits the administrator to prevent a malicious program from elevating its privilege when the program attempts to do so.

#### Impact

When an operation (including execution of a Windows binary) requires elevation of privilege, the user is prompted on the secure desktop to select either Permit or Deny. If the user selects Permit, the operation continues with the user's highest available privilege.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:ConsentPromptBehaviorAdmin
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Prompt` `for consent on the secure desktop` or `Prompt for credentials on the secure` `desktop`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\User Account Control: Behavior of the elevation prompt for administrators in Admin Approval Mode
```

#### Default Value

Prompt for consent for non-Windows binaries. (When an operation for a non-Microsoft application requires elevation of privilege, the user is prompted on the secure desktop to select either Permit or Deny. If the user selects Permit, the operation continues with the user's highest available privilege.)

<a id="rec-2-3-17-4"></a>

### 2.3.17.4 Ensure 'User Account Control: Behavior of the elevation prompt for administrators in Admin Approval Mode' is set to 'Prompt for consent on the secure desktop or Prompt for credentials on the secure desktop' (STIG only) (Automated)

*PDF pages 362-363*

> **Derived for automation** (not CIS text): User Account Control: Behavior of the elevation prompt for administrators in Admin Approval Mode = Prompt for consent on the secure desktop or Prompt for credentials on the secure desktop; HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:ConsentPromptBehaviorAdmin; STIG WN22-SO-000400

#### Profile Applicability

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting controls the behavior of the elevation prompt for administrators.

The recommended STIG state for this setting is: `Prompt for consent on the secure` `desktop` or `Prompt for credentials on the secure desktop`.

**Note:** The CIS recommended state for this setting is: `Prompt for consent on the` `secure desktop`, which differs from the STIG recommended state.

#### Rationale

One of the risks that the UAC feature introduced with Windows Vista is trying to mitigate is that of malicious software running under elevated credentials without the user or administrator being aware of its activity. This setting raises awareness to the administrator of elevated privilege operations and permits the administrator to prevent a malicious program from elevating its privilege when the program attempts to do so.

#### Impact

When an operation (including execution of a Windows binary) requires elevation of privilege, the user is prompted on the secure desktop to select either Permit or Deny. If the user selects Permit, the operation continues with the user's highest available privilege.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:ConsentPromptBehaviorAdmin
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Prompt` `for consent on the secure desktop` or `Prompt for credentials on the secure` `desktop`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\User Account Control: Behavior of the elevation prompt for administrators in Admin Approval Mode
```

#### Default Value

Prompt for consent for non-Windows binaries. (When an operation for a non-Microsoft application requires elevation of privilege, the user is prompted on the secure desktop to select either Permit or Deny. If the user selects Permit, the operation continues with the user's highest available privilege.)

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254484
Rule ID:  SV-254484r849268_rule
STIG ID:  WN22-SO-000400
Severity: CAT II
```

<a id="rec-2-3-17-5"></a>

### 2.3.17.5 Ensure 'User Account Control: Behavior of the elevation prompt for standard users' is set to 'Automatically deny elevation requests' (Automated)

*PDF pages 364-365*

> **Derived for automation** (not CIS text): User Account Control: Behavior of the elevation prompt for standard users = Automatically deny elevation requests; HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:ConsentPromptBehaviorUser; STIG WN22-SO-000410

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting controls the behavior of the elevation prompt for standard users.

The recommended state for this setting is: `Automatically deny elevation requests`.

#### Rationale

One of the risks that the User Account Control feature introduced with Windows Vista is trying to mitigate is that of malicious programs running under elevated credentials without the user or administrator being aware of their activity. This setting raises awareness to the user that a program requires the use of elevated privilege operations and requires that the user be able to supply administrative credentials in order for the program to run.

#### Impact

When an operation requires elevation of privilege, a configurable access denied error message is displayed. An enterprise that is running desktops as standard user may choose this setting to reduce help desk calls.

**Note:** With this setting configured as recommended, the default error message displayed when a user attempts to perform an operation or run a program requiring privilege elevation (without Administrator rights) is "This program will not run. This program is blocked by group policy. For more information, contact your system administrator." Some users who are not used to seeing this message may believe that the operation or program they attempted to run is specifically blocked by group policy, as that is what the message seems to imply. This message may therefore result in user questions as to why that specific operation/program is blocked, when in fact, the problem is that they need to perform the operation or run the program with an Administrative account (or "Run as Administrator" if it is already an Administrator account), and they are not doing that.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:ConsentPromptBehaviorUser
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to

```
Automatically deny elevation requests:
```

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\User Account Control: Behavior of the elevation prompt for standard users
```

#### Default Value

Prompt for credentials. (When an operation requires elevation of privilege, the user is prompted to enter an administrative user name and password. If the user enters valid credentials, the operation continues with the applicable privilege.)

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254485
Rule ID:  SV-254485r849271_rule
STIG ID:  WN22-SO-000410
Severity: CAT II
```

<a id="rec-2-3-17-6"></a>

### 2.3.17.6 Ensure 'User Account Control: Detect application installations and prompt for elevation' is set to 'Enabled' (Automated)

*PDF pages 366-367*

> **Derived for automation** (not CIS text): User Account Control: Detect application installations and prompt for elevation = Enabled; HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:EnableInstallerDetection; STIG WN22-SO-000420

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting controls the behavior of application installation detection for the computer.

The recommended state for this setting is: `Enabled`.

#### Rationale

Some malicious software will attempt to install itself after being given permission to run. For example, malicious software with a trusted application shell. The user may have given permission for the program to run because the program is trusted, but if they are then prompted for installation of an unknown component this provides another way of trapping the software before it can do damage

#### Impact

When an application installation package is detected that requires elevation of privilege, the user is prompted to enter an administrative user name and password. If the user enters valid credentials, the operation continues with the applicable privilege.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:EnableInstallerDetection
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\User Account Control: Detect application installations and prompt for elevation
```

#### Default Value

Disabled. (Default for enterprise. Application installation packages are not detected and prompted for elevation.)

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254486
Rule ID:  SV-254486r849274_rule
STIG ID:  WN22-SO-000420
Severity: CAT II
```

<a id="rec-2-3-17-7"></a>

### 2.3.17.7 Ensure 'User Account Control: Only elevate UIAccess applications that are installed in secure locations' is set to 'Enabled' (Automated)

*PDF pages 368-369*

> **Derived for automation** (not CIS text): User Account Control: Only elevate UIAccess applications that are installed in secure locations = Enabled; HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:EnableSecureUIAPaths; STIG WN22-SO-000430

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting controls whether applications that request to run with a User Interface Accessibility (UIAccess) integrity level must reside in a secure location in the file system. Secure locations are limited to the following:

- `…\Program Files\`, including subfolders

- 

```
…\Windows\System32\
```

- `…\Program Files (x86)\`, including subfolders (for 64-bit versions of Windows)

**Note:** Windows enforces a public key infrastructure (PKI) signature check on any interactive application that requests to run with a UIAccess integrity level regardless of the state of this security setting.

The recommended state for this setting is: `Enabled`.

#### Rationale

UIAccess Integrity allows an application to bypass User Interface Privilege Isolation (UIPI) restrictions when an application is elevated in privilege from a standard user to an administrator. This is required to support accessibility features such as screen readers that are transmitting user interfaces to alternative forms. A process that is started with UIAccess rights has the following abilities:

- To set the foreground window.

- To drive any application window using SendInput function.

- To use read input for all integrity levels using low-level hooks, raw input, GetKeyState, GetAsyncKeyState, and GetKeyboardInput.

- To set journal hooks.

- To uses AttachThreadInput to attach a thread to a higher integrity input queue.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:EnableSecureUIAPaths
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\User Account Control: Only elevate UIAccess applications that are installed in secure locations
```

#### Default Value

Enabled. (If an application resides in a secure location in the file system, it runs only with UIAccess integrity.)

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254487
Rule ID:  SV-254487r849277_rule
STIG ID:  WN22-SO-000430
Severity: CAT II
```

<a id="rec-2-3-17-8"></a>

### 2.3.17.8 Ensure 'User Account Control: Run all administrators in Admin Approval Mode' is set to 'Enabled' (Automated)

*PDF pages 370-371*

> **Derived for automation** (not CIS text): User Account Control: Run all administrators in Admin Approval Mode = Enabled; HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:EnableLUA; STIG WN22-SO-000440

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting controls the behavior of all User Account Control (UAC) policy settings for the computer. If you change this policy setting, you must restart your computer.

The recommended state for this setting is: `Enabled`.

**Note:** If this policy setting is disabled, the Security Center notifies you that the overall security of the operating system has been reduced.

#### Rationale

This is the setting that turns on or off UAC. If this setting is disabled, UAC will not be used and any security benefits and risk mitigations that are dependent on UAC will not be present on the system.

#### Impact

None - this is the default behavior. Users and administrators will need to learn to work with UAC prompts and adjust their work habits to use least privilege operations.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:EnableLUA
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\User Account Control: Run all administrators in Admin Approval Mode
```

#### Default Value

Enabled. (Admin Approval Mode is enabled. This policy must be enabled and related UAC policy settings must also be set appropriately to allow the built-in Administrator account and all other users who are members of the Administrators group to run in Admin Approval Mode.)

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254488
Rule ID:  SV-254488r849280_rule
STIG ID:  WN22-SO-000440
Severity: CAT II
```

<a id="rec-2-3-17-9"></a>

### 2.3.17.9 Ensure 'User Account Control: Switch to the secure desktop when prompting for elevation' is set to 'Enabled' (Automated)

*PDF pages 372-372*

> **Derived for automation** (not CIS text): User Account Control: Switch to the secure desktop when prompting for elevation = Enabled; HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:PromptOnSecureDesktop

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting controls whether the elevation request prompt is displayed on the interactive user's desktop or the secure desktop.

The recommended state for this setting is: `Enabled`.

#### Rationale

Standard elevation prompt dialog boxes can be spoofed, which may cause users to disclose their passwords to malicious software. The secure desktop presents a very distinct appearance when prompting for elevation, where the user desktop dims, and the elevation prompt UI is more prominent. This increases the likelihood that users who become accustomed to the secure desktop will recognize a spoofed elevation prompt dialog box and not fall for the trick.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:PromptOnSecureDesktop
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\User Account Control: Switch to the secure desktop when prompting for elevation
```

#### Default Value

Enabled. (All elevation requests go to the secure desktop regardless of prompt behavior policy settings for administrators and standard users.)

<a id="rec-2-3-17-10"></a>

### 2.3.17.10 Ensure 'User Account Control: Virtualize file and registry write failures to per-user locations' is set to 'Enabled' (Automated)

*PDF pages 373-374*

> **Derived for automation** (not CIS text): User Account Control: Virtualize file and registry write failures to per-user locations = Enabled; HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:EnableVirtualization; HKLM\SOFTWARE; STIG WN22-SO-000450

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting controls whether application write failures are redirected to defined registry and file system locations. This policy setting mitigates applications that run as administrator and write run-time application data to:

- 

```
%ProgramFiles%
```

- 

```
%windir%
```

- 

```
%windir%\System32
```

- 

```
HKEY_LOCAL_MACHINE\SOFTWARE
```

The recommended state for this setting is: `Enabled`.

#### Rationale

This setting reduces vulnerabilities by ensuring that legacy applications only write data to permitted locations.

#### Impact

None - this is the default behavior.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System:EnableVirtualization
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\Security Options\User Account Control: Virtualize file and registry write failures to per-user locations
```

#### Default Value

Enabled. (Application write failures are redirected at run time to defined user locations for both the file system and registry.)

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254489
Rule ID:  SV-254489r849283_rule
STIG ID:  WN22-SO-000450
Severity: CAT II
```
