# CIS Microsoft Windows Server 2022 STIG Benchmark v2.0.0

[Back to index](../README.md)

## 2 Local Policies

This section contains recommendations for local policies.

## 2.1 Audit Policy

This section is intentionally blank and exists to ensure the structure of Windows benchmarks is consistent.

## 2.2 User Rights Assignment

This section contains recommendations for user rights assignments.

<a id="rec-2-2-1"></a>

### 2.2.1 Ensure 'Access Credential Manager as a trusted caller' is set to 'No One' (Automated)

*PDF pages 85-86*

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

To establish the recommended configuration via GP, set the following UI path to `No` `One`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Access Credential Manager as a trusted caller
```

#### Default Value

No one.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |
| v7 | 4.8 Log and Alert on Changes to Administrative Group Membership<br>Configure systems to issue a log entry and alert when an account is added to or removed from any group assigned administrative privileges. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254491
Rule ID:  SV-254491r958726_rule
STIG ID:  WN22-UR-000010
Severity: CAT II
```

<a id="rec-2-2-2"></a>

### 2.2.2 Ensure 'Access this computer from the network' is set to 'Administrators, Authenticated Users, ENTERPRISE DOMAIN CONTROLLERS' (DC only) (Automated)

*PDF pages 87-88*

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
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254418
Rule ID:  SV-254418r958472_rule
STIG ID:  WN22-DC-000340
Severity: CAT II
```

<a id="rec-2-2-3"></a>

### 2.2.3 Ensure 'Access this computer from the network' is set to 'Administrators, Authenticated Users' (MS only) (Automated)

*PDF pages 89-90*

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
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254434
Rule ID:  SV-254434r849118_rule
STIG ID:  WN22-MS-000070
Severity: CAT II
```

<a id="rec-2-2-4"></a>

### 2.2.4 Ensure 'Act as part of the operating system' is set to 'No One' (Automated)

*PDF pages 91-92*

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

To establish the recommended configuration via GP, set the following UI path to `No` `One`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Act as part of the operating system
```

#### Default Value

No one.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254492
Rule ID:  SV-254492r958726_rule
STIG ID:  WN22-UR-000020
Severity: CAT I
```

<a id="rec-2-2-5"></a>

### 2.2.5 Ensure 'Add workstations to domain' is set to 'Administrators' (DC only) (Automated)

*PDF pages 93-94*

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
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254419
Rule ID:  SV-254419r958726_rule
STIG ID:  WN22-DC-000350
Severity: CAT II
```

<a id="rec-2-2-6"></a>

### 2.2.6 Ensure 'Adjust memory quotas for a process' is set to 'Administrators, LOCAL SERVICE, NETWORK SERVICE' (Automated)

*PDF pages 95-96*

> **Derived for automation** (not CIS text): Adjust memory quotas for a process = Administrators, LOCAL SERVICE, NETWORK SERVICE

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows a user to adjust the maximum amount of memory that is available to a process. The ability to adjust memory quotas is useful for system tuning, but it can be abused. In the wrong hands, it could be used to launch a denial of service (DoS) attack.

The recommended state for this setting is: `Administrators, LOCAL SERVICE,` `NETWORK SERVICE`.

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

<a id="rec-2-2-7"></a>

### 2.2.7 Ensure 'Allow log on locally' is set to 'Administrators, ENTERPRISE DOMAIN CONTROLLERS' (DC only) (Automated)

*PDF pages 97-98*

> **Derived for automation** (not CIS text): Allow log on locally = Administrators, ENTERPRISE DOMAIN CONTROLLERS

#### Profile Applicability

- Level 1 - Domain Controller

#### Description

This policy setting determines which users can interactively log on to computers in your environment. Logons that are initiated by pressing the CTRL+ALT+DEL key sequence on the client computer keyboard require this user right. Users who attempt to log on through Terminal Services / Remote Desktop Services or IIS also require this user right.

The recommended state for this setting is: `Administrators, ENTERPRISE DOMAIN` `CONTROLLERS`.

**Note:** This user right should generally be restricted to the `Administrators` group. Assign this user right to the `Backup Operators` group if your organization requires that they have this capability.

**Note #2:** When a server is promoted to a Domain Controller `ENTERPRISE DOMAIN` `CONTROLLERS` is granted this user right by default.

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

Account Operators, Administrators, Backup Operators, ENTERPRISE DOMAIN CONTROLLERS, Print Operators, Server Operators.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

<a id="rec-2-2-8"></a>

### 2.2.8 Ensure 'Allow log on locally' is set to 'Administrators' (MS only) (Automated)

*PDF pages 99-100*

> **Derived for automation** (not CIS text): Allow log on locally = Administrators

#### Profile Applicability

- Level 1 - Member Server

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

Administrators, Backup Operators, Users.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

<a id="rec-2-2-9"></a>

### 2.2.9 Ensure 'Allow log on locally' is set to 'Administrators' (STIG only) (Automated)

*PDF pages 101-102*

> **Derived for automation** (not CIS text): Allow log on locally = Administrators; STIG WN22-UR-000030

#### Profile Applicability

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines which users can interactively log on to computers in your environment. Logons that are initiated by pressing the CTRL+ALT+DEL key sequence on the client computer keyboard require this user right. Users who attempt to log on through Terminal Services / Remote Desktop Services or IIS also require this user right.

The recommended STIG state for this setting is: `Administrators`.

**Note:** The CIS recommended state for this setting differs from the STIG recommended state.

**Note #2:** This user right should generally be restricted to the `Administrators` group. Assign this user right to the `Backup Operators` group if your organization requires that they have this capability.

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

Administrators, Backup Operators, Users.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254493
Rule ID:  SV-254493r958472_rule
STIG ID:  WN22-UR-000030
Severity: CAT II
```

<a id="rec-2-2-10"></a>

### 2.2.10 Ensure 'Allow log on through Remote Desktop Services' is set to 'Administrators' (DC only) (Automated)

*PDF pages 103-104*

> **Derived for automation** (not CIS text): Allow log on through Remote Desktop Services = Administrators; STIG WN22-DC-000360

#### Profile Applicability

- Level 1 - Domain Controller

- STIG Domain Controller

#### Description

This policy setting determines which users or groups have the right to log on as a Remote Desktop Services client. If your organization uses Remote Assistance as part of its help desk strategy, create a group and assign it this user right through Group Policy. If the help desk in your organization does not use Remote Assistance, assign this user right only to the `Administrators` group or use the Restricted Groups feature to ensure that no user accounts are part of the `Remote Desktop Users` group.

Restrict this user right to the `Administrators` group, and possibly the `Remote` `Desktop Users` group, to prevent unwanted users from gaining access to computers on your network by means of the Remote Assistance feature.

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
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254420
Rule ID:  SV-254420r958472_rule
STIG ID:  WN22-DC-000360
Severity: CAT II
```

<a id="rec-2-2-11"></a>

### 2.2.11 Ensure 'Allow log on through Remote Desktop Services' is set to 'Administrators, Remote Desktop Users' (MS only) (Automated)

*PDF pages 105-106*

> **Derived for automation** (not CIS text): Allow log on through Remote Desktop Services = Administrators, Remote Desktop Users

#### Profile Applicability

- Level 1 - Member Server

#### Description

This policy setting determines which users or groups have the right to log on as a Remote Desktop Services client. If your organization uses Remote Assistance as part of its help desk strategy, create a group and assign it this user right through Group Policy. If the help desk in your organization does not use Remote Assistance, assign this user right only to the `Administrators` group or use the Restricted Groups feature to ensure that no user accounts are part of the `Remote Desktop Users` group.

Restrict this user right to the `Administrators` group, and possibly the `Remote` `Desktop Users` group, to prevent unwanted users from gaining access to computers on your network by means of the Remote Assistance feature.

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
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

<a id="rec-2-2-12"></a>

### 2.2.12 Ensure 'Back up files and directories' is set to 'Administrators' (Automated)

*PDF pages 107-108*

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254494
Rule ID:  SV-254494r958726_rule
STIG ID:  WN22-UR-000040
Severity: CAT II
```

<a id="rec-2-2-13"></a>

### 2.2.13 Ensure 'Change the system time' is set to 'Administrators, LOCAL SERVICE' (Automated)

*PDF pages 109-111*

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

<a id="rec-2-2-14"></a>

### 2.2.14 Ensure 'Change the time zone' is set to 'Administrators, LOCAL SERVICE' (Automated)

*PDF pages 112-113*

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

<a id="rec-2-2-15"></a>

### 2.2.15 Ensure 'Create a pagefile' is set to 'Administrators' (Automated)

*PDF pages 114-115*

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254495
Rule ID:  SV-254495r958726_rule
STIG ID:  WN22-UR-000050
Severity: CAT II
```

<a id="rec-2-2-16"></a>

### 2.2.16 Ensure 'Create a token object' is set to 'No One' (Automated)

*PDF pages 116-117*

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

To establish the recommended configuration via GP, set the following UI path to `No` `One`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Create a token object
```

#### Default Value

No one.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254496
Rule ID:  SV-254496r877392_rule
STIG ID:  WN22-UR-000060
Severity: CAT II
```

<a id="rec-2-2-17"></a>

### 2.2.17 Ensure 'Create global objects' is set to 'Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE' (Automated)

*PDF pages 118-119*

> **Derived for automation** (not CIS text): Create global objects = Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE; STIG WN22-UR-000070

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting determines whether users can create global objects that are available to all sessions. Users can still create objects that are specific to their own session if they do not have this user right.

Users who can create global objects could affect processes that run under other users' sessions. This capability could lead to a variety of problems, such as application failure or data corruption.

The recommended state for this setting is: `Administrators, LOCAL SERVICE,` `NETWORK SERVICE, SERVICE`.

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254497
Rule ID:  SV-254497r958726_rule
STIG ID:  WN22-UR-000070
Severity: CAT II
```

<a id="rec-2-2-18"></a>

### 2.2.18 Ensure 'Create permanent shared objects' is set to 'No One' (Automated)

*PDF pages 120-121*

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

To establish the recommended configuration via GP, set the following UI path to `No` `One`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Create permanent shared objects
```

#### Default Value

No one.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254498
Rule ID:  SV-254498r958726_rule
STIG ID:  WN22-UR-000080
Severity: CAT II
```

<a id="rec-2-2-19"></a>

### 2.2.19 Ensure 'Create symbolic links' is set to 'Administrators' (DC only) (Automated)

*PDF pages 122-123*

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

<a id="rec-2-2-20"></a>

### 2.2.20 Ensure 'Create symbolic links' is set to 'Administrators, NT VIRTUAL MACHINE\Virtual Machines' (MS only) (Automated)

*PDF pages 124-125*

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

<a id="rec-2-2-21"></a>

### 2.2.21 Ensure 'Create symbolic links' is set to 'Administrators, NT VIRTUAL MACHINE\Virtual Machines' (STIG only) (Automated)

*PDF pages 126-127*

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
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254499
Rule ID:  SV-254499r958726_rule
STIG ID:  WN22-UR-000090
Severity: CAT II
```

<a id="rec-2-2-22"></a>

### 2.2.22 Ensure 'Debug programs' is set to 'Administrators' (Automated)

*PDF pages 128-129*

> **Derived for automation** (not CIS text): Debug programs = Administrators; STIG WN22-UR-000100

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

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
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |
| v7 | 18.2 Ensure Explicit Error Checking is Performed for All In- house Developed Software<br>For in-house developed software, ensure that explicit error checking is performed and documented for all input, including for size, data type, and acceptable ranges or formats. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254500
Rule ID:  SV-254500r958726_rule
STIG ID:  WN22-UR-000100
Severity: CAT I
```

<a id="rec-2-2-23"></a>

### 2.2.23 Ensure 'Deny access to this computer from the network' to include 'Guests' (DC only) (Automated)

*PDF pages 130-131*

> **Derived for automation** (not CIS text): Deny access to this computer from the network' to include 'Guests = to include: Guests; STIG WN22-DC-000370

#### Profile Applicability

- Level 1 - Domain Controller

- STIG Domain Controller

#### Description

This policy setting prohibits users from connecting to a computer from across the network, which would allow users to access and potentially modify data remotely. In high security environments, there should be no need for remote users to access data on a computer. Instead, file sharing should be accomplished through the use of network servers. This user right supersedes the **Access this computer from the network** user right if an account is subject to both policies.

The recommended state for this setting is to include: `Guests`.

**Caution:** Configuring a standalone (non-domain-joined) server as described above may result in an inability to remotely administer the server.

**Note:** The security identifier `Local account and member of Administrators` `group` is not available in Server 2008 R2 and Server 2012 (non-R2) unless MSKB 2871997 has been installed.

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254421
Rule ID:  SV-254421r958472_rule
STIG ID:  WN22-DC-000370
Severity: CAT II
```

<a id="rec-2-2-24"></a>

### 2.2.24 Ensure 'Deny access to this computer from the network' to include 'Guests, Local account and member of Administrators group' (MS only) (Automated)

*PDF pages 132-133*

> **Derived for automation** (not CIS text): Deny access to this computer from the network' to include 'Guests, Local account and member of Administrators group = to include: Guests, Local account and member of Administrators group

#### Profile Applicability

- Level 1 - Member Server

#### Description

This policy setting prohibits users from connecting to a computer from across the network, which would allow users to access and potentially modify data remotely. In high security environments, there should be no need for remote users to access data on a computer. Instead, file sharing should be accomplished through the use of network servers. This user right supersedes the **Access this computer from the network** user right if an account is subject to both policies.

The recommended state for this setting is to include: `Guests, Local account and` `member of Administrators group`.

**Caution:** Configuring a standalone (non-domain-joined) server as described above may result in an inability to remotely administer the server.

**Note:** The security identifier `Local account and member of Administrators` `group` is not available in Server 2008 R2 and Server 2012 (non-R2) unless MSKB 2871997 has been installed.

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

<a id="rec-2-2-25"></a>

### 2.2.25 Ensure 'Deny access to this computer from the network' to include 'Guests, Enterprise Admins Group, Domains Admins Group, Local account, and member of Administrators group' (STIG MS only) (Automated)

*PDF pages 134-135*

> **Derived for automation** (not CIS text): Deny access to this computer from the network' to include 'Guests, Enterprise Admins Group, Domains Admins Group, Local account, and member of Administrators group = Guests, Local account, and member of Administrators group, which differs from the STIG recommended state; STIG WN22-MS-000080

#### Profile Applicability

- STIG Member Server

#### Description

This policy setting prohibits users from connecting to a computer from across the network, which would allow users to access and potentially modify data remotely. In high security environments, there should be no need for remote users to access data on a computer. Instead, file sharing should be accomplished through the use of network servers. This user right supersedes the **Access this computer from the network** user right if an account is subject to both policies.

The recommended STIG state for this setting is to include: `Guests, Enterprise` `Admins Group, Domains Admins Group, Local account, and member of` `Administrators group`.

**Note:** The CIS recommended state for this setting is: `Guests, Local account, and` `member of Administrators group`, which differs from the STIG recommended state.

**Caution:** Configuring a standalone (non-domain-joined) server as described above may result in an inability to remotely administer the server.

**Note:** The security identifier `Local account and member of Administrators` `group` is not available in Server 2008 R2 and Server 2012 (non-R2) unless MSKB 2871997 has been installed.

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
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254435
Rule ID:  SV-254435r958472_rule
STIG ID:  WN22-MS-000080
Severity: CAT II
```

<a id="rec-2-2-26"></a>

### 2.2.26 Ensure 'Deny log on as a batch job' to include 'Guests' (Automated)

*PDF pages 136-137*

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254422
Rule ID:  SV-254422r958472_rule
STIG ID:  WN22-DC-000380
Severity: CAT II
```

<a id="rec-2-2-27"></a>

### 2.2.27 Ensure 'Deny log on as a batch job' to include 'Guests, Enterprise Admins Group, and Domain Admins Group' (STIG MS only) (Automated)

*PDF pages 138-139*

> **Derived for automation** (not CIS text): Deny log on as a batch job' to include 'Guests, Enterprise Admins Group, and Domain Admins Group = Guests for both Domain Controllers and Member Servers, which differs from the STIG recommended state; STIG WN22-MS-000090

#### Profile Applicability

- STIG Member Server

#### Description

This policy setting determines which accounts will not be able to log on to the computer as a batch job. A batch job is not a batch (.bat) file, but rather a batch-queue facility. Accounts that use the Task Scheduler to schedule jobs need this user right.

This user right supersedes the **Log on as a batch job** user right, which could be used to allow accounts to schedule jobs that consume excessive system resources. Such an occurrence could cause a DoS condition. Failure to assign this user right to the recommended accounts can be a security risk.

The recommended STIG state for this setting is to include: `Guests, Enterprise` `Admins Group, and Domain Admins Group`.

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
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254436
Rule ID:  SV-254436r958472_rule
STIG ID:  WN22-MS-000090
Severity: CAT II
```

<a id="rec-2-2-28"></a>

### 2.2.28 Ensure 'Deny log on as a service' to include 'Guests' (Automated)

*PDF pages 140-141*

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

<a id="rec-2-2-29"></a>

### 2.2.29 Ensure 'Deny log on as a service' to include 'No one' (STIG DC only) (Automated)

*PDF pages 142-143*

> **Derived for automation** (not CIS text): Deny log on as a service' to include 'No one = Guests for both Domain Controllers and Member Servers, which differs from the STIG recommended state; STIG WN22-DC-000390

#### Profile Applicability

- STIG Domain Controller

#### Description

This security setting determines which service accounts are prevented from registering a process as a service. This user right supersedes the **Log on as a service** user right if an account is subject to both policies.

The recommended STIG state for this setting is to include: `No One`.

**Note:** The CIS recommended state for this setting is: `Guests` for both Domain Controllers and Member Servers, which differs from the STIG recommended state.

**Note #2:** This security setting does not apply to the `System`, `Local Service`, or `Network Service` accounts.

#### Rationale

Accounts that can log on as a service could be used to configure and start new unauthorized services, such as a keylogger or other malicious software. The benefit of the specified countermeasure is somewhat reduced by the fact that only users with administrative privileges can install and configure services, and an attacker who has already attained that level of access could configure the service to run with the `System` account.

#### Impact

If you assign the **Deny log on as a service** user right to specific accounts, services may not be able to start and a DoS condition could result.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `No one`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Deny log on as a service
```

#### Default Value

No one.

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254423
Rule ID:  SV-254423r958472_rule
STIG ID:  WN22-DC-000390
Severity: CAT II
```

<a id="rec-2-2-30"></a>

### 2.2.30 Ensure 'Deny log on as a service' to include 'Enterprise Admins Group and Domain Admins Group' (STIG MS only) (Automated)

*PDF pages 144-145*

> **Derived for automation** (not CIS text): Deny log on as a service' to include 'Enterprise Admins Group and Domain Admins Group = Guests for both Domain Controllers and Member Servers, which differs from the STIG recommended state; STIG WN22-MS-000100

#### Profile Applicability

- STIG Member Server

#### Description

This security setting determines which service accounts are prevented from registering a process as a service. This user right supersedes the **Log on as a service** user right if an account is subject to both policies.

The recommended STIG state for this setting is to include: `Enterprise Admins Group` `and Domain Admins Group`.

**Note:** The CIS recommended state for this setting is: `Guests` for both Domain Controllers and Member Servers, which differs from the STIG recommended state.

**Note #2:** This security setting does not apply to the `System`, `Local Service`, or `Network Service` accounts.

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
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254437
Rule ID:  SV-254437r958472_rule
STIG ID:  WN22-MS-000100
Severity: CAT II
```

<a id="rec-2-2-31"></a>

### 2.2.31 Ensure 'Deny log on locally' to include 'Guests' (Automated)

*PDF pages 146-147*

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

<a id="rec-2-2-32"></a>

### 2.2.32 Ensure 'Deny log on locally' to include 'Guests' (STIG DC only) (Automated)

*PDF pages 148-149*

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
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254424
Rule ID:  SV-254424r958472_rule
STIG ID:  WN22-DC-000400
Severity: CAT II
```

<a id="rec-2-2-33"></a>

### 2.2.33 Ensure 'Deny log on locally' to include 'Guests, Enterprise Admins group, and Domain Admins group' (STIG MS only) (Automated)

*PDF pages 150-151*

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
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254438
Rule ID:  SV-254438r958472_rule
STIG ID:  WN22-MS-000110
Severity: CAT II
```

<a id="rec-2-2-34"></a>

### 2.2.34 Ensure 'Deny log on through Remote Desktop Services' to include 'Guests' (DC only) (Automated)

*PDF pages 152-153*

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254425
Rule ID:  SV-254425r958672_rule
STIG ID:  WN22-DC-000410
Severity: CAT II
```

<a id="rec-2-2-35"></a>

### 2.2.35 Ensure 'Deny log on through Remote Desktop Services' is set to 'Guests, Local account' (MS only) (Automated)

*PDF pages 154-155*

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

<a id="rec-2-2-36"></a>

### 2.2.36 Ensure 'Deny log on through Remote Desktop Services' is set to 'Guests, Local account, Enterprise Admins Group, and Domain Admins Group' (STIG MS only) (Automated)

*PDF pages 156-157*

> **Derived for automation** (not CIS text): Deny log on through Remote Desktop Services = Guests, Local account, Enterprise Admins Group, and Domain Admins Group; STIG WN22-MS-000120

#### Profile Applicability

- STIG Member Server

#### Description

This policy setting determines whether users can log on as Remote Desktop clients. After the baseline Member Server is joined to a domain environment, there is no need to use local accounts to access the server from the network. Domain accounts can access the server for administration and end-user processing. This user right supersedes the **Allow log on through Remote Desktop Services** user right if an account is subject to both policies.

The recommended STIG state for this setting is: `Guests, Local account,` `Enterprise Admins Group, and Domain Admins Group`.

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
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254439
Rule ID:  SV-254439r958672_rule
STIG ID:  WN22-MS-000120
Severity: CAT II
```

<a id="rec-2-2-37"></a>

### 2.2.37 Ensure 'Enable computer and user accounts to be trusted for delegation' is set to 'Administrators' (DC only) (Automated)

*PDF pages 158-159*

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
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |
| v7 | 4.1 Maintain Inventory of Administrative Accounts<br>Use automated tools to inventory all administrative accounts, including domain and local accounts, to ensure that only authorized individuals have elevated privileges. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254426
Rule ID:  SV-254426r958726_rule
STIG ID:  WN22-DC-000420
Severity: CAT II
```

<a id="rec-2-2-38"></a>

### 2.2.38 Ensure 'Enable computer and user accounts to be trusted for delegation' is set to 'No One' (MS only) (Automated)

*PDF pages 160-161*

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
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |
| v7 | 4.1 Maintain Inventory of Administrative Accounts<br>Use automated tools to inventory all administrative accounts, including domain and local accounts, to ensure that only authorized individuals have elevated privileges. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254440
Rule ID:  SV-254440r958726_rule
STIG ID:  WN22-MS-000130
Severity: CAT II
```

<a id="rec-2-2-39"></a>

### 2.2.39 Ensure 'Enable computer and user accounts to be trusted for delegation' is set to 'No One' (MS only) (Automated)

*PDF pages 162-163*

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
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |
| v7 | 4.1 Maintain Inventory of Administrative Accounts<br>Use automated tools to inventory all administrative accounts, including domain and local accounts, to ensure that only authorized individuals have elevated privileges. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254440
Rule ID:  SV-254440r958726_rule
STIG ID:  WN22-MS-000130
Severity: CAT II
```

<a id="rec-2-2-40"></a>

### 2.2.40 Ensure 'Force shutdown from a remote system' is set to 'Administrators' (Automated)

*PDF pages 164-165*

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
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |
| v7 | 4.1 Maintain Inventory of Administrative Accounts<br>Use automated tools to inventory all administrative accounts, including domain and local accounts, to ensure that only authorized individuals have elevated privileges. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254501
Rule ID:  SV-254501r958726_rule
STIG ID:  WN22-UR-000110
Severity: CAT II
```

<a id="rec-2-2-41"></a>

### 2.2.41 Ensure 'Generate security audits' is set to 'LOCAL SERVICE, NETWORK SERVICE' (Automated)

*PDF pages 166-167*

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
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254502
Rule ID:  SV-254502r958726_rule
STIG ID:  WN22-UR-000120
Severity: CAT II
```

<a id="rec-2-2-42"></a>

### 2.2.42 Ensure 'Impersonate a client after authentication' is set to 'Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE' (DC only) (Automated)

*PDF pages 168-169*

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

The recommended state for this setting is: `Administrators, LOCAL SERVICE,` `NETWORK SERVICE, SERVICE`.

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254503
Rule ID:  SV-254503r958726_rule
STIG ID:  WN22-UR-000130
Severity: CAT II
```

<a id="rec-2-2-43"></a>

### 2.2.43 Ensure 'Impersonate a client after authentication' is set to 'Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE' and (when the Web Server (IIS) Role with Web Services Role Service is installed) 'IIS_IUSRS' (MS only) (Automated)

*PDF pages 170-171*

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

The recommended state for this setting is: `Administrators, LOCAL SERVICE,` `NETWORK SERVICE, SERVICE` and (when the Web Server (IIS) Role with Web Services Role Service is installed) `IIS_IUSRS`.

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

<a id="rec-2-2-44"></a>

### 2.2.44 Ensure 'Impersonate a client after authentication' is set to 'Administrators, LOCAL SERVICE, NETWORK SERVICE, SERVICE' (STIG MS only) (Automated)

*PDF pages 172-173*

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

**Note:** The CIS recommended state for this setting is: `Administrators, LOCAL` `SERVICE, NETWORK SERVICE, SERVICE` and (when the Web Server (IIS) Role with Web Services Role Service is installed) `IIS_IUSRS` (MS), which differs from the STIG recommended state.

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
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254503
Rule ID:  SV-254503r958726_rule
STIG ID:  WN22-UR-000130
Severity: CAT II
```

<a id="rec-2-2-45"></a>

### 2.2.45 Ensure 'Increase scheduling priority' is set to 'Administrators, Window Manager\Window Manager Group' (Automated)

*PDF pages 174-175*

> **Derived for automation** (not CIS text): Increase scheduling priority = Administrators, Window Manager\Window Manager Group

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines whether users can increase the base priority class of a process. (It is not a privileged operation to increase relative priority within a priority class.) This user right is not required by administrative tools that are supplied with the operating system but might be required by software development tools.

The recommended state for this setting is: `Administrators, Window` `Manager\Window Manager Group`.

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

<a id="rec-2-2-46"></a>

### 2.2.46 Ensure 'Increase scheduling priority' is set to 'Administrators' (STIG only) (Automated)

*PDF pages 176-177*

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
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254504
Rule ID:  SV-254504r958726_rule
STIG ID:  WN22-UR-000140
Severity: CAT II
```

**Note from STIG:** If an application requires this user right, this would not be a finding. Vendor documentation must support the requirement for having the user right.

<a id="rec-2-2-47"></a>

### 2.2.47 Ensure 'Load and unload device drivers' is set to 'Administrators' (Automated)

*PDF pages 178-179*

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254505
Rule ID:  SV-254505r958726_rule
STIG ID:  WN22-UR-000150
Severity: CAT II
```

<a id="rec-2-2-48"></a>

### 2.2.48 Ensure 'Lock pages in memory' is set to 'No One' (Automated)

*PDF pages 180-181*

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

To establish the recommended configuration via GP, set the following UI path to `No` `One`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Lock pages in memory
```

#### Default Value

No one.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254506
Rule ID:  SV-254506r958726_rule
STIG ID:  WN22-UR-000160
Severity: CAT II
```

<a id="rec-2-2-49"></a>

### 2.2.49 Ensure 'Log on as a batch job' is set to 'Administrators' (DC Only) (Automated)

*PDF pages 182-183*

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

<a id="rec-2-2-50"></a>

### 2.2.50 Ensure 'Manage auditing and security log' is set to 'Administrators' and (when Exchange is running in the environment) 'Exchange Servers' (DC only) (Automated)

*PDF pages 184-185*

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254507
Rule ID:  SV-254507r958434_rule
STIG ID:  WN22-UR-000170
Severity: CAT II
```

<a id="rec-2-2-51"></a>

### 2.2.51 Ensure 'Manage auditing and security log' is set to 'Administrators' (MS only) (Automated)

*PDF pages 186-187*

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254507
Rule ID:  SV-254507r958434_rule
STIG ID:  WN22-UR-000170
Severity: CAT II
```

<a id="rec-2-2-52"></a>

### 2.2.52 Ensure 'Modify an object label' is set to 'No One' (Automated)

*PDF pages 188-189*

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

To establish the recommended configuration via GP, set the following UI path to `No` `One`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Modify an object label
```

#### Default Value

No one.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

<a id="rec-2-2-53"></a>

### 2.2.53 Ensure 'Modify firmware environment values' is set to 'Administrators' (Automated)

*PDF pages 190-191*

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254508
Rule ID:  SV-254508r958726_rule
STIG ID:  WN22-UR-000180
Severity: CAT II
```

<a id="rec-2-2-54"></a>

### 2.2.54 Ensure 'Perform volume maintenance tasks' is set to 'Administrators' (Automated)

*PDF pages 192-193*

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254509
Rule ID:  SV-254509r958726_rule
STIG ID:  WN22-UR-000190
Severity: CAT II
```

<a id="rec-2-2-55"></a>

### 2.2.55 Ensure 'Profile single process' is set to 'Administrators' (Automated)

*PDF pages 194-195*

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254510
Rule ID:  SV-254510r958726_rule
STIG ID:  WN22-UR-000200
Severity: CAT II
```

<a id="rec-2-2-56"></a>

### 2.2.56 Ensure 'Profile system performance' is set to 'Administrators, NT SERVICE\WdiServiceHost' (Automated)

*PDF pages 196-197*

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

<a id="rec-2-2-57"></a>

### 2.2.57 Ensure 'Replace a process level token' is set to 'LOCAL SERVICE, NETWORK SERVICE' (Automated)

*PDF pages 198-199*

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

<a id="rec-2-2-58"></a>

### 2.2.58 Ensure 'Restore files and directories' is set to 'Administrators' (Automated)

*PDF pages 200-201*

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254511
Rule ID:  SV-254511r958726_rule
STIG ID:  WN22-UR-000210
Severity: CAT II
```

<a id="rec-2-2-59"></a>

### 2.2.59 Ensure 'Shut down the system' is set to 'Administrators' (Automated)

*PDF pages 202-203*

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

<a id="rec-2-2-60"></a>

### 2.2.60 Ensure 'Synchronize directory service data' is set to 'No One' (DC only) (Automated)

*PDF pages 204-205*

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

To establish the recommended configuration via GP, set the following UI path to `No` `One`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Synchronize directory service data
```

#### Default Value

No one.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |

<a id="rec-2-2-61"></a>

### 2.2.61 Ensure 'Take ownership of files or other objects' is set to 'Administrators' (Automated)

*PDF pages 206-207*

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
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 2, Release 2, Benchmark Date: November 24, 2024

Vul ID:   V-254512
Rule ID:  SV-254512r958726_rule
STIG ID:  WN22-UR-000220
Severity: CAT II
```

