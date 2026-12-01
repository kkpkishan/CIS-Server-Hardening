# CIS Microsoft Windows Server 2019 STIG Benchmark v3.0.0

[Back to index](../README.md)

## 20 Additional Security Technical Implementation Guide (STIG) Settings

This section contains additional Security Technical Implementation Guide (STIG) settings that may not be controlled through Group Policy.

<a id="rec-20-1"></a>

### 20.1 Ensure 'Accounts require passwords' (Manual)

*PDF pages 1144-1145*

> **Derived for automation** (not CIS text): Accounts require passwords =; STIG WN19-00-000200

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that all accounts are password protected.

#### Rationale

The lack of password protection enables anyone to gain access to the system, which opens a backdoor opportunity for intruders to compromise the system as well as other resources.

#### Impact

All accounts will be required to have a password for protection.

#### Audit

Verify that all accounts have passwords:

**Domain Controllers:**

- Open PowerShell

- Type Get-Aduser -Filter * -Properties Passwordnotrequired |FT Name, Passwordnotrequired, Enabled

Ensure that no entries for `Passwordnotrequired` is marked `True` or `blank` for any enabled user account.

**Note:** Exclude disabled accounts (e.g., DefaultAccount, Guest) and Trusted Domain Objects (TDOs).

**Member servers and standalone systems**:

- Open PowerShell

- Type Get-CimInstance -Class Win32_Useraccount -Filter "PasswordRequired=False and LocalAccount=True" | FT Name, PasswordRequired, Disabled, LocalAccount

Ensure that no entries for `Passwordnotrequired` are marked `False`. **Note:** Exclude disabled accounts (e.g., DefaultAccount, Guest).

#### Remediation

Configure all enabled accounts to require passwords.

**Note:** The password required flag can be set by entering the following on a command line: "Net user [username] /passwordreq:yes", substituting [username] with the name of the user account.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205700
Rule ID:  SV-205700r958482_rule
STIG ID:  WN19-00-000200
Severity: CAT II
```

<a id="rec-20-2"></a>

### 20.2 Ensure 'Active Directory AdminSDHolder object is configured with proper audit settings' (STIG DC only) (Manual)

*PDF pages 1146-1149*

> **Derived for automation** (not CIS text): Active Directory AdminSDHolder object is configured with proper audit settings =; STIG WN19-DC-000210

#### Profile Applicability

- STIG Domain Controller

#### Description

This policy setting ensures that the Active Directory AdminSDHolder object is configured with the proper audit settings.

The recommended STIG state for this setting is: `Type - Fail`, `Principal -` `Everyone`, `Access - Full Control`, `Inherited from - None`, and `Applies to -` `This object only`

#### Rationale

When inappropriate audit settings are configured for directory service database objects, it may be possible for a user or process to update the data without generating any tracking data.

The impact of missing audit data is related to the type of object. A failure to capture audit data for objects used by identification, authentication, or authorization functions could degrade or eliminate the ability to track changes to access policy for systems or data.

For Active Directory (AD), there are a number of critical object types in the domain naming context of the AD database for which auditing is essential. This includes the AdminSDHolder object. Because changes to these objects can significantly impact access controls or the availability of systems, the absence of auditing data makes it impossible to identify the source of changes that impact the confidentiality, integrity, and availability of data and systems throughout an AD domain. The lack of proper auditing can result in insufficient forensic evidence needed to investigate an incident and prosecute the intruder.

#### Impact

None - this is the default behavior.

#### Audit

Verify that the AdminSDHolder object is configured with at least the following permissions: `Type - Fail`, `Principal - Everyone`, `Access - Full Control`, `Inherited from - None`, and `Applies to - This object only`

- Open Active Directory Users and Computers

- Ensure Advanced Features is selected in the View menu

- Select System under the domain being reviewed

- Right-click the AdminSDHolder object

- Select Properties

- Select the Security tab

- Select the Advanced button

- Select the Auditing tab.

Ensure the above auditing permissions are set.

#### Remediation

Configure the audit settings for AdminSDHolder object to include at least the following: `Type - Fail`, `Principal - Everyone`, `Access - Full Control`, `Inherited from`

`- None`, and `Applies to - This object only`

- Open Active Directory Users and Computers

- Ensure Advanced Features is selected in the View menu

- Select System under the domain being reviewed

- Right-click the AdminSDHolder object

- Select Properties

- Select the Security tab

- Select the Advanced button

- Select the Auditing tab.

Configure the above audit permission settings.

**Note:** The success types listed below are defaults. Where Special is listed in the summary screens for Access, detailed Permissions are provided for reference. Various Properties selections may also exist by default.

- Type - Success

- Principal - Everyone

- Access - Special

- Inherited from - None

- Applies to - This object only

- (Access - Special = Write all properties, Modify permissions, Modify owner)

Two instances with the following summary information will be listed:

- Type - Success

- Principal - Everyone

- Access - (blank)

- Inherited from - (CN of domain)

- Applies to - Descendant Organizational Unit objects

#### Default Value

Type - Success; Principal - Everyone; Access - Special; Inherited from - None; Applies to - This object only

(Access - Special = Write all properties, Modify permissions, Modify owner)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205789
Rule ID:  SV-205789r958732_rule
STIG ID:  WN19-DC-000210
Severity: CAT II
```

<a id="rec-20-3"></a>

### 20.3 Ensure 'Active Directory Domain Controllers Organizational Unit (OU) object have the proper access control permissions' (STIG DC only) (Manual)

*PDF pages 1150-1153*

> **Derived for automation** (not CIS text): Active Directory Domain Controllers Organizational Unit (OU) object have the proper access control permissions =; STIG WN19-DC-000100

#### Profile Applicability

- STIG Domain Controller

#### Description

This policy setting ensures that Active Directory Domain Controllers Organizational Unit (OU) objects have the proper access control permissions.

The recommended STIG state for this setting is: `System`, `Domain Admins`, `Enterprise` `Admins`, and `Administrators`

#### Rationale

When Active Directory objects do not have appropriate access control permissions, it may be possible for malicious users to create, read, update, or delete the objects and degrade or destroy the integrity of the data. When the directory service is used for identification, authentication, or authorization functions, a compromise of the database objects could lead to a compromise of all systems that rely on the directory service.

The Domain Controllers OU object requires special attention as the Domain Controllers are central to the configuration and management of the domain. Inappropriate access permissions defined for the Domain Controllers OU could allow an intruder or unauthorized personnel to make changes that could lead to the compromise of the domain.

#### Impact

Only authorized users will have access control permissions.

#### Audit

Verify access control permissions on the Domain Controllers OU are: `System`, `Domain` `Admins`, `Enterprise Admins` and `Administrators`

- Open Active Directory Users and Computers

- Ensure Advanced Features is selected in the View menu

- Select the Domain Controllers OU

- Right-click and select Properties

- Select the Security tab

**Note** The default permissions listed below satisfy this requirement. The permissions shown are at the summary level. More detailed permissions can be viewed by selecting the Advanced button, the desired Permission entry, and the View or Edit button.

**Note #2** Except where noted otherwise, the special permissions may include a wide range of permissions and properties and are acceptable for this requirement.

**Summary:**

`CREATOR OWNER - Special permissions`, `SELF - Special permissions`, and `Authenticated Users - Read, Special permissions`

**Detailed:**

`SYSTEM - Full Control`, `Domain Admins - Read, Write, Create all child` `objects, Generate resultant set of policy (logging), Generate` `resultant set of policy (planning), Special permissions`, `Enterprise` `Admins - Full Control`, `Key Admins - Special permissions`, `Enterprise Key` `Admins - Special permissions`, `Administrators - Read, Write, Create all` `child objects, Generate resultant set of policy (logging), and` `Generate resultant set of policy (planning), Special permissions`, `Pre-``Windows 2000 Compatible Access - Special permissions`, and `ENTERPRISE` `DOMAIN CONTROLLERS - Read, Special permissions`

**Note:** Domains supporting Microsoft Exchange will have additional Exchange related permissions on the Domain Controllers OU. These may include some change related permissions and are not a finding.

**Note #2:** The Special permissions for Pre-Windows 2000 Compatible Access are Read types.

**Note #3:** If detailed permissions include any Create, Delete, Modify, or Write Permissions or Properties it is not in compliance with this recommendation.

**Note #4:** The special permissions for Authenticated Users are Read types. If detailed permissions include any Create, Delete, Modify, or Write Permissions or Properties it is not in compliance with this recommendation.

#### Remediation

Limit the permissions on the Domain Controllers OU to restrict changes to: `System`, `Domain Admins`, `Enterprise Admins` and `Administrators`.

- Open Active Directory Users and Computers

- Ensure Advanced Features is selected in the View menu

- Select the Domain Controllers OU

- Right-click and select Properties

- Select the Security tab

Ensure the permissions are set to the above recommendation.

**Note** The default permissions listed below satisfy this requirement. The permissions shown are at the summary level. More detailed permissions can be viewed by selecting the Advanced button, the desired Permission entry, and the View or Edit button.

**Note #2** Except where noted otherwise, the special permissions may include a wide range of permissions and properties and are acceptable for this requirement.

**Summary:**

`CREATOR OWNER - Special permissions`, `SELF - Special permissions`, and `Authenticated Users - Read, Special permissions` The special permissions for Authenticated Users are Read types. If detailed permissions include any Create, Delete, Modify, or Write Permissions or Properties it is not in compliance with this recommendation.

**Detailed:**

`SYSTEM - Full Control`, `Domain Admins - Read, Write, Create all child` `objects, Generate resultant set of policy (logging), Generate` `resultant set of policy (planning), Special permissions`, `Enterprise` `Admins - Full Control`, `Key Admins - Special permissions`, `Enterprise Key` `Admins - Special permissions`, `Administrators - Read, Write, Create all` `child objects, Generate resultant set of policy (logging), and` `Generate resultant set of policy (planning), Special permissions`, `Pre-``Windows 2000 Compatible Access - Special permissions`, and `ENTERPRISE` `DOMAIN CONTROLLERS - Read, Special permissions`

**Note:** The Special permissions for Pre-Windows 2000 Compatible Access are Read types.

**Note #2:** If detailed permissions include any Create, Delete, Modify, or Write Permissions or Properties it is not in compliance with this recommendation.

#### Default Value

`SYSTEM - Full Control`, `Domain Admins - Read, Write, Create all child` `objects, Generate resultant set of policy (logging), Generate` `resultant set of policy (planning), Special permissions`, `Enterprise` `Admins - Full Control`, `Key Admins - Special permissions`, `Enterprise Key` `Admins - Special permissions`, `Administrators - Read, Write, Create all` `child objects, Generate resultant set of policy (logging), and` `Generate resultant set of policy (planning), Special permissions`, `Pre-``Windows 2000 Compatible Access - Special permissions`, and `ENTERPRISE` `DOMAIN CONTROLLERS - Read, Special permissions`

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205742
Rule ID:  SV-205742r958726_rule
STIG ID:  WN19-DC-000100
Severity: CAT I
```

<a id="rec-20-4"></a>

### 20.4 Ensure 'Active Directory Domain Controllers Organizational Unit (OU) object is configured with proper audit settings' (STIG DC only) (Manual)

*PDF pages 1154-1157*

> **Derived for automation** (not CIS text): Active Directory Domain Controllers Organizational Unit (OU) object is configured with proper audit settings =; STIG WN19-DC-000200

#### Profile Applicability

- STIG Domain Controller

#### Description

This policy setting ensures that the Active Directory Domain Controllers Organizational Unit (OU) object is configured with the proper audit settings.

The recommended STIG state for this setting is: `Type - Fail`, `Principal -` `Everyone`, `Access - Full Control`, and `Inherited from - None`.

**Note:** These audit settings apply to this object and all descendant objects.

#### Rationale

When inappropriate audit settings are configured for directory service database objects, it may be possible for a user or process to update the data without generating any tracking data.

The impact of missing audit data is related to the type of object. A failure to capture audit data for objects used by identification, authentication, or authorization functions could degrade or eliminate the ability to track changes to access policy for systems or data.

For Active Directory (AD), there are a number of critical object types in the domain naming context of the AD database for which auditing is essential. This includes the Domain Controllers Organizational Unit (OU) object. Because changes to these objects can significantly impact access controls or the availability of systems, the absence of auditing data makes it impossible to identify the source of changes that impact the confidentiality, integrity, and availability of data and systems throughout an AD domain. The lack of proper auditing can result in insufficient forensic evidence needed to investigate an incident and prosecute the intruder.

#### Impact

None - this is the default behavior.

#### Audit

Verify that the Domain Controllers Organizational Unit (OU) object is configured with at least the following: `Type - Fail`, `Principal - Everyone`, `Access - Full Control`, and `Inherited from - None`. These audit settings apply to this object and all descendant objects.

- Open Active Directory Users and Computers

- Ensure Advanced Features is selected in the View menu

- Select System under the domain being reviewed

- Right-click the Domain Controllers Organizational Unit (OU) object and select Properties

- Select the Security tab

- Select the Advanced button

- Select the Auditing tab

Ensure the above auditing permissions are set.

#### Remediation

Configure the audit settings for Domain Controllers Organizational Unit (OU) object to include at least the following: `Type - Fail`, `Principal - Everyone`, `Access - Full` `Control`, and `Inherited from - None`.

- Open Active Directory Users and Computers

- Ensure Advanced Features is selected in the View menu

- Select System under the domain being reviewed

- Right-click the Domain Controllers Organizational Unit (OU) object and select Properties

- Select the Security tab

- Select the Advanced button

- Select the Auditing tab

**Note:** These audit settings apply to this object and all descendant objects.

**Note #2:** The success types listed below are defaults. Where Special is listed in the summary screens for Access, detailed Permissions are provided for reference. Various Properties selections may also exist by default.

- Type - Success

- Principal - Everyone

- Access - Special

- Inherited from - None

- (Access - Special = Write all properties, All extended rights, Change RID master)

Two instances with the following summary information will be listed:

- Type - Success

- Principal - Everyone

- Access - (blank)

- Inherited from - (CN of domain)

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205788
Rule ID:  SV-205788r958732_rule
STIG ID:  WN19-DC-000200
Severity: CAT II
```

<a id="rec-20-5"></a>

### 20.5 Ensure 'Active Directory Domain object is configured with proper audit settings' (STIG DC only) (Manual)

*PDF pages 1158-1161*

> **Derived for automation** (not CIS text): Active Directory Domain object is configured with proper audit settings =; STIG WN19-DC-000180

#### Profile Applicability

- STIG Domain Controller

#### Description

This policy setting ensures that the Active Directory Domain object is configured with the proper audit settings.

The recommended STIG state for this setting is: `Type - Fail`, `Principal -` `Everyone`, `Access - Full Control`, and `Inherited from - None`. These audit settings apply to this object only.

#### Rationale

When inappropriate audit settings are configured for directory service database objects, it may be possible for a user or process to update the data without generating any tracking data.

The impact of missing audit data is related to the type of object. A failure to capture audit data for objects used by identification, authentication, or authorization functions could degrade or eliminate the ability to track changes to access policy for systems or data.

For Active Directory (AD), there are a number of critical object types in the domain naming context of the AD database for which auditing is essential. This includes the Domain object. Because changes to these objects can significantly impact access controls or the availability of systems, the absence of auditing data makes it impossible to identify the source of changes that impact the confidentiality, integrity, and availability of data and systems throughout an AD domain. The lack of proper auditing can result in insufficient forensic evidence needed to investigate an incident and prosecute the intruder.

#### Impact

None - this is the default behavior.

#### Audit

Verify that the Domain object is configured with at least the following: `Type - Fail`, `Principal - Everyone`, `Access - Full Control`, and `Inherited from - None`. These audit settings apply to this object only.

- Open Active Directory Users and Computers

- Ensure Advanced Features is selected in the View menu

- Select System under the domain being reviewed

- Right-click the Domain object and select Properties

- Select the Security tab

- Select the Advanced button

- Select the Auditing tab

Ensure the above auditing permissions are set.

#### Remediation

Configure audit settings for Domain object to include at least the following: `Type -` `Fail`, `Principal - Everyone`, `Access - Full Control`, and `Inherited from -` `None`. These audit settings apply to this object only.

- Open Active Directory Users and Computers

- Ensure Advanced Features is selected in the View menu

- Select System under the domain being reviewed

- Right-click the Domain object and select Properties

- Select the Security tab

- Select the Advanced button

- Select the Auditing tab

**Note:** The success types listed below are defaults. Where Special is listed in the summary screens for Access, detailed Permissions are provided for reference. Various Properties selections may also exist by default. Two instances with the following summary information will be listed:

- Type - Success

- Principal - Everyone

- Access - (blank)

- Inherited from - None

- Applies to - Special

OR

- Type - Success

- Principal - Domain Users

- Access - All extended rights

- Inherited from - None

Applies to - This object only

- Type - Success

- Principal - Administrators

- Access - All extended rights

- Inherited from - None

Applies to - This object only

OR

- Type - Success

- Principal - Everyone

- Access - Special

- Inherited from - None Applies to - This object only (Access - Special = Permissions: Write all properties, Modify permissions, Modify owner)

#### Default Value

Type - Success; Principal - Everyone; Access - (blank); Inherited from - None; Applies to - Special

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205786
Rule ID:  SV-205786r958732_rule
STIG ID:  WN19-DC-000180
Severity: CAT II
```

<a id="rec-20-6"></a>

### 20.6 Ensure 'Active Directory Group Policy objects are configured with proper audit settings' (STIG DC only) (Manual)

*PDF pages 1162-1165*

> **Derived for automation** (not CIS text): Active Directory Group Policy objects are configured with proper audit settings =; STIG WN19-DC-000170

#### Profile Applicability

- STIG Domain Controller

#### Description

This policy setting ensures that the Active Directory Group Policy objects are configured with the proper audit settings.

The recommended STIG state for this setting is: `Type - Fail`, `Principal -` `Everyone`, and `Access - Full Control`.

**Note:** These audit settings apply to this object and all descendant objects or Descendant `groupPolicyContainer` objects.

#### Rationale

When inappropriate audit settings are configured for directory service database objects, it may be possible for a user or process to update the data without generating any tracking data.

The impact of missing audit data is related to the type of object. A failure to capture audit data for objects used by identification, authentication, or authorization functions could degrade or eliminate the ability to track changes to access policy for systems or data.

For Active Directory (AD), there are a number of critical object types in the domain naming context of the AD database for which auditing is essential. This includes the Group Policy objects. Because changes to these objects can significantly impact access controls or the availability of systems, the absence of auditing data makes it impossible to identify the source of changes that impact the confidentiality, integrity, and availability of data and systems throughout an AD domain. The lack of proper auditing can result in insufficient forensic evidence needed to investigate an incident and prosecute the intruder.

#### Impact

None - this is the default behavior.

#### Audit

Verify that Group Policy objects are configured with at least the following: `Type - Fail`, `Principal - Everyone`, `Access - Full Control`, and `Inherited from - None`.

- Open Group Policy Management

- Navigate to Group Policy Objects in the domain being reviewed (Forest > Domains > Domain).

**For each Group Policy object:**

- Select the Group Policy object item in the left pane

- Select the Delegation tab in the right pane

- Select the Advanced button

- Select the Advanced button again

- Select the Auditing tab

Ensure at least the above auditing permissions are set.

**Note:** These audit settings apply to this object and all descendant objects or Descendant groupPolicyContainer objects.

#### Remediation

Configure the audit settings for Group Policy objects to include at least the following: `Type - Fail`, `Principal - Everyone`, `Access - Full Control`, and `Inherited` `from - None`.

**Note:** These audit settings apply to this object and all descendant objects or Descendant groupPolicyContainer objects.

- Open Active Directory Users and Computers

- Ensure Advanced Features is selected in the View menu

- Select System under the domain being reviewed

- Right-click Policies and select Properties

- Select the Security tab

- Select the Advanced button

- Select the Auditing tab

Ensure at least the above auditing permissions are set.

**Note:** The three Success types listed below are defaults inherited from the Parent Object. Where Special is listed in the summary screens for Access, detailed Permissions are provided for reference.

- Type - Success

- Principal - Everyone

- Access - Special (Permissions: Write all properties, Modify permissions; Properties: all "Write" type selected)

- Inherited from - Parent Object

Applies to - Descendant groupPolicyContainer objects Two instances with the following summary information will be listed:

- Type - Success

- Principal - Everyone

- Access - blank (Permissions: none selected; Properties: one instance - Write gPLink, one instance - Write gPOptions)

- Inherited from - Parent Object

Applies to - Descendant Organization Unit Objects

#### Default Value

Type - Success; Principal - Everyone; Access - Special (Permissions: Write all properties, Modify permissions; Properties: all "Write" type selected); Inherited from - Parent Object; Applies to - Descendant groupPolicyContainer objects

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205785
Rule ID:  SV-205785r958732_rule
STIG ID:  WN19-DC-000170
Severity: CAT II
```

<a id="rec-20-7"></a>

### 20.7 Ensure 'Active Directory Group Policy objects have proper access control permissions' (STIG DC only) (Manual)

*PDF pages 1166-1169*

> **Derived for automation** (not CIS text): Active Directory Group Policy objects have proper access control permissions =; STIG WN19-DC-000090

#### Profile Applicability

- STIG Domain Controller

#### Description

This policy setting ensure that Active Directory Group Policy objects have proper access control permissions.

#### Rationale

When directory service database objects do not have appropriate access control permissions, it may be possible for malicious users to create, read, update, or delete the objects and degrade or destroy the integrity of the data. When the directory service is used for identification, authentication, or authorization functions, a compromise of the database objects could lead to a compromise of all systems relying on the directory service.

For Active Directory (AD), the Group Policy objects require special attention. In a distributed administration model (i.e., help desk), Group Policy objects are more likely to have access permissions changed from the secure defaults. If inappropriate access permissions are defined for Group Policy objects, this could allow an intruder to change the security policy applied to all domain client computers (workstations and servers).

#### Impact

Only authorized users will have access control permissions.

#### Audit

Verify permissions on Group Policy objects via the Group Policy Management Console:

- Open Group Policy Management Console

- Navigate to the Group Policy Objects in the domain being reviewed.

**For each Group Policy object:**

- Select the Group Policy object item in the left pane

- Select the Delegation tab in the right pane

- Select the Advanced button

- Select each Group or user name

Review the permissions. If any standard user accounts or groups have "Allow" permissions greater than Read and Apply group policy it is not in compliance with this recommendation.

Other access permissions that allow the objects to be updated are considered not in compliance unless specifically documented by the ISSO.

The default permissions noted below satisfy this requirement.

The permissions shown are at the summary level. More detailed permissions can be viewed by selecting the next "Advanced" button, the desired Permission entry, and the "Edit" button.

`Authenticated Users - Read, Apply group policy, Special permissions` The special permissions for Authenticated Users are for Read-type Properties. If detailed permissions include any Create, Delete, Modify, or Write Permissions or Properties, this is not in compliance.

The special permissions for the following default groups are not the focus of this requirement and may include a wide range of permissions and properties: `CREATOR OWNER - Special permissions`, `SYSTEM - Read, Write, Create all` `child objects, Delete all child objects, Special permissions`, `Domain` `Admins - Read, Write, Create all child objects, Delete all child` `objects, Special permissions`, `Enterprise Admins - Read, Write, Create` `all child objects, Delete all child objects, Special permissions`, and `ENTERPRISE DOMAIN CONTROLLERS - Read, Special permissions`

The Domain Admins and Enterprise Admins will not have the Delete all child objects permission on the two default Group Policy objects: Default Domain Policy and Default Domain Controllers Policy. They will have this permission on organization created Group Policy objects.

#### Remediation

Maintain the permissions on Group Policy objects to not allow greater than Read and Apply group policy for standard user accounts or groups.

The default permissions below meet this requirement: `Authenticated Users - Read, Apply group policy, Special permissions`

The special permissions for Authenticated Users are for Read-type Properties. `CREATOR OWNER - Special permissions`, `SYSTEM - Read, Write, Create all` `child objects, Delete all child objects, Special permissions`, `Domain` `Admins - Read, Write, Create all child objects, Delete all child` `objects, Special permissions`, `Enterprise Admins - Read, Write, Create` `all child objects, Delete all child objects, Special permissions`, and `ENTERPRISE DOMAIN CONTROLLERS - Read, Special permissions`

Document any other access permissions that allow the objects to be updated with the ISSO.

The Domain Admins and Enterprise Admins will not have the Delete all child objects permission on the two default Group Policy objects: Default Domain Policy and Default Domain Controllers Policy. They will have this permission on created Group Policy objects.

#### Default Value

`Authenticated Users - Read, Apply group policy, Special permissions`, `CREATOR OWNER - Special permissions`, `SYSTEM - Read, Write, Create all` `child objects, Delete all child objects, Special permissions`, `Domain` `Admins - Read, Write, Create all child objects, Delete all child` `objects, Special permissions`, `Enterprise Admins - Read, Write, Create` `all child objects, Delete all child objects, Special permissions`, and `ENTERPRISE DOMAIN CONTROLLERS - Read, Special permissions`

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205741
Rule ID:  SV-205741r958726_rule
STIG ID:  WN19-DC-000090
Severity: CAT I
```

<a id="rec-20-8"></a>

### 20.8 Ensure 'Active Directory Infrastructure object is configured with proper audit settings' (STIG DC only) (Manual)

*PDF pages 1170-1173*

> **Derived for automation** (not CIS text): Active Directory Infrastructure object is configured with proper audit settings =; STIG WN19-DC-000190

#### Profile Applicability

- STIG Domain Controller

#### Description

This policy setting ensures that the Active Directory Infrastructure object is configured with the proper audit settings.

The recommended STIG state for this setting is: `Type - Fail`, `Principal -` `Everyone`, `Access - Full Control`, and `Inherited from - None`.

#### Rationale

When inappropriate audit settings are configured for directory service database objects, it may be possible for a user or process to update the data without generating any tracking data.

The impact of missing audit data is related to the type of object. A failure to capture audit data for objects used by identification, authentication, or authorization functions could degrade or eliminate the ability to track changes to access policy for systems or data.

For Active Directory (AD), there are a number of critical object types in the domain naming context of the AD database for which auditing is essential. This includes the Infrastructure object. Because changes to these objects can significantly impact access controls or the availability of systems, the absence of auditing data makes it impossible to identify the source of changes that impact the confidentiality, integrity, and availability of data and systems throughout an AD domain. The lack of proper auditing can result in insufficient forensic evidence needed to investigate an incident and prosecute the intruder.

#### Impact

None - this is the default behavior.

#### Audit

Verify that the Infrastructure object is configured with at least the following permissions: `Type - Fail`, `Principal - Everyone`, `Access - Full Control`, and `Inherited` `from - None`.

- Open Active Directory Users and Computers

- Ensure Advanced Features is selected in the View menu

- Select System under the domain being reviewed

- Right-click the Infrastructure object and select Properties

- Select the Security tab

- Select the Advanced button

- Select the Auditing tab

Ensure the above auditing permissions are set.

#### Remediation

Configure the audit settings for Infrastructure object to include at least the following: `Type - Fail`, `Principal - Everyone`, `Access - Full Control`, and `Inherited` `from - None`.

- Open Active Directory Users and Computers

- Ensure Advanced Features is selected in the View menu

- Select System under the domain being reviewed

- Right-click the Infrastructure object and select Properties

- Select the Security tab

- Select the Advanced button

- Select the Auditing tab

Configure the above audit permission settings.

**Note:** The success types listed below are defaults. Where Special is listed in the summary screens for Access, detailed Permissions are provided for reference. Various Properties selections may also exist by default.

- Type - Success

- Principal - Everyone

- Access - Special

- Inherited from - None

- (Access - Special = Write all properties, All extended rights, Change RID master)

Two instances with the following summary information will be listed:

- Type - Success

- Principal - Everyone

- Access - (blank)

- Inherited from - (CN of domain)

#### Default Value

Type - Success; Principal - Everyone; Access - Special; Inherited from - None; (Access

- Special = Write all properties, All extended rights, Change RID master)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205787
Rule ID:  SV-205787r958732_rule
STIG ID:  WN19-DC-000190
Severity: CAT II
```

<a id="rec-20-9"></a>

### 20.9 Ensure 'Active Directory RID Manager$ object is configured with proper audit settings' (STIG DC only) (Manual)

*PDF pages 1174-1177*

> **Derived for automation** (not CIS text): Active Directory RID Manager$ object is configured with proper audit settings =; STIG WN19-DC-000220

#### Profile Applicability

- STIG Domain Controller

#### Description

This policy setting ensures that the Active Directory RID Manager$ object is configured with the proper audit settings.

The recommended STIG state for this setting is: `Type - Fail`, `Principal -` `Everyone`, `Access - Full Control`, and `Inherited from - None`

#### Rationale

When inappropriate audit settings are configured for directory service database objects, it may be possible for a user or process to update the data without generating any tracking data.

The impact of missing audit data is related to the type of object. A failure to capture audit data for objects used by identification, authentication, or authorization functions could degrade or eliminate the ability to track changes to access policy for systems or data.

For Active Directory (AD), there are a number of critical object types in the domain naming context of the AD database for which auditing is essential. This includes the RID Manager$ object. Because changes to these objects can significantly impact access controls or the availability of systems, the absence of auditing data makes it impossible to identify the source of changes that impact the confidentiality, integrity, and availability of data and systems throughout an AD domain. The lack of proper auditing can result in insufficient forensic evidence needed to investigate an incident and prosecute the intruder.

#### Impact

None - this is the default behavior.

#### Audit

Verify that the RID Manager$ object is configured with at least the following permissions: `Type - Fail`, `Principal - Everyone`, `Access - Full Control`, and `Inherited from - None`

- Open Active Directory Users and Computers

- Ensure Advanced Features is selected in the View menu

- Select System under the domain being reviewed

- Right-click the RID Manager$ object and select Properties

- Select the Security tab

- Select the Advanced button

- Select the Auditing tab

Ensure the above auditing permissions are set.

#### Remediation

Configure the audit settings for RID Manager$ object to include at least the following: `Type - Fail`, `Principal - Everyone`, `Access - Full Control`, and `Inherited` `from - None`

- Open Active Directory Users and Computers

- Ensure Advanced Features is selected in the View menu

- Select System under the domain being reviewed

- Right-click the RID Manager$ object and select Properties

- Select the Security tab

- Select the Advanced button

- Select the Auditing tab

Configure the above audit permissions.

**Note:** The success types listed below are defaults. Where Special is listed in the summary screens for Access, detailed Permissions are provided for reference. Various Properties selections may also exist by default.

- Type - Success

- Principal - Everyone

- Access - Special

- Inherited from - None

- (Access - Special = Write all properties, All extended rights, Change RID master)

Two instances with the following summary information will be listed:

- Type - Success

- Principal - Everyone

- Access - (blank)

- Inherited from - (CN of domain)

#### Default Value

Type - Success; Principal - Everyone; Access - Special; Inherited from - None; (Access

- Special = Write all properties, All extended rights, Change RID master)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205790
Rule ID:  SV-205790r958732_rule
STIG ID:  WN19-DC-000220
Severity: CAT II
```

<a id="rec-20-10"></a>

### 20.10 Ensure 'Active Directory SYSVOL directory must have the proper access control permissions' (STIG DC only) (Manual)

*PDF pages 1178-1181*

> **Derived for automation** (not CIS text): Active Directory SYSVOL directory must have the proper access control permissions =; STIG WN19-DC-000080

#### Profile Applicability

- STIG Domain Controller

#### Description

This policy setting ensures that the Active Directory SYSVOL directory has proper access control permissions.

The recommended STIG state for this setting is: `NT AUTHORITY\Authenticated` `Users:(RX)`, `NT AUTHORITY\Authenticated Users:(OI)(CI)(IO)(GR,GE)`, `BUILTIN\Server Operators:(RX)`, `BUILTIN\Server` `Operators:(OI)(CI)(IO)(GR,GE)`, `BUILTIN\Administrators:(M,WDAC,WO)`, `BUILTIN\Administrators:(OI)(CI)(IO)(F)`, `NT AUTHORITY\SYSTEM:(F)`, `NT` `AUTHORITY\SYSTEM:(OI)(CI)(IO)(F)`, and `CREATOR OWNER:(OI)(CI)(IO)(F)`

#### Rationale

Improper access permissions for directory data files could allow unauthorized users to read, modify, or delete directory data.

#### Impact

Users that do not have access will not be able to read, modify, or delete directory data or audit trails.

#### Audit

Verify that the following permissions are present for SYSVOL:

- Open the Command Prompt

- Type icacls c:\Windows\SYSVOL

The following results should be displayed: `NT AUTHORITY\Authenticated Users:(RX)`, `NT AUTHORITY\Authenticated` `Users:(OI)(CI)(IO)(GR,GE)`, `BUILTIN\Server Operators:(RX)`, `BUILTIN\Server` `Operators:(OI)(CI)(IO)(GR,GE)`, `BUILTIN\Administrators:(M,WDAC,WO)`, `BUILTIN\Administrators:(OI)(CI)(IO)(F)`, `NT AUTHORITY\SYSTEM:(F)`, `NT` `AUTHORITY\SYSTEM:(OI)(CI)(IO)(F)`, and `CREATOR OWNER:(OI)(CI)(IO)(F)` (RX) = Read & execute Run icacls /help to view definitions of other permission codes. Alternately check you can view permission via File Explorer.

- Open File Explorer

- Navigate to \Windows\SYSVOL (or the directory noted previously if different)

- Right-click the directory and select properties

- Select the Security tab

- Click Advanced

Permissions should be the following: C:\Windows\SYSVOL `Type - "Allow" for all` `Inherited from - "None" for all`

Principal - Access - Applies to `Authenticated Users - Read & execute - This folder, subfolder, and` `files`, `Server Operators - Read & execute- This folder, subfolder, and` `files`, `Administrators - Special - This folder only (Special = Basic` `Permissions: all selected except Full control)`, `CREATOR OWNER - Full` `control - Subfolders and files only`, `Administrators - Full control -` `Subfolders and files only`, and `SYSTEM - Full control - This folder,` `subfolders, and files`

#### Remediation

Modify permissions on the SYSVOL directory, if necessary. Do not allow greater than `Read & execute` permissions for standard user accounts or groups. The defaults below meet this requirement:

- Open File Explorer

- Navigate to \Windows\SYSVOL (or the directory noted previously if different)

- Right-click the directory and select properties

- Select the Security tab

- Click Advanced

Configure the audit permission settings. C:\Windows\SYSVOL `Type - "Allow" for all` `Inherited from - "None" for all`

Principal - Access - Applies to `Authenticated Users - Read & execute - This folder, subfolder, and` `files`, `Server Operators - Read & execute- This folder, subfolder, and` `files`, `Administrators - Special - This folder only (Special = Basic` `Permissions: all selected except Full control)`, `CREATOR OWNER - Full` `control - Subfolders and files only`, `Administrators - Full control -` `Subfolders and files only`, and `SYSTEM - Full control - This folder,` `subfolders, and files`

#### Default Value

C:\Windows\SYSVOL `Type - "Allow" for all Inherited from - "None" for` `all`

Principal - Access - Applies to

`Authenticated Users - Read & execute - This folder, subfolder, and` `files`, `Server Operators - Read & execute- This folder, subfolder, and` `files`, `Administrators - Special - This folder only (Special = Basic` `Permissions: all selected except Full control)`, `CREATOR OWNER - Full` `control - Subfolders and files only`, `Administrators - Full control -` `Subfolders and files only`, and `SYSTEM - Full control - This folder,` `subfolders, and files`

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205740
Rule ID:  SV-205740r958726_rule
STIG ID:  WN19-DC-000080
Severity: CAT I
```

<a id="rec-20-11"></a>

### 20.11 Ensure 'Active Directory user accounts are configured to require the use of a Common Access Card (CAC), Personal Identity Verification (PIV)-compliant hardware token, or Alternate Logon Token (ALT)' (STIG DC only) (Manual)

*PDF pages 1182-1183*

> **Derived for automation** (not CIS text): Active Directory user accounts are configured to require the use of a Common Access Card (CAC), Personal Identity Verification (PIV)-compliant hardware token, or Alternate Logon Token (ALT) =; STIG WN19-DC-000310

#### Profile Applicability

- STIG Domain Controller

#### Description

This policy setting ensures that all Active Directory user accounts, including administrators, are configured to use a Common Access Card (CAC), Personal Identity Verification (PIV)-compliant hardware token, or Alternate Logon Token (ALT) for user authentication.

#### Rationale

Requiring two-factor authentication provides a higher level of security, and therefore credentials are less likely to be compromised.

#### Impact

Users will have to carry a form of two-factor authentication.

#### Audit

Verify that Active Directory user accounts are configured to require the use of a Common Access Card (CAC), Personal Identity Verification (PIV)-compliant hardware token, or Alternate Logon Token (ALT):

- Open PowerShell

- Type Get-ADUser -Filter {(Enabled -eq $True) -and (SmartcardLogonRequired -eq $False)} | FT Name command (DistinguishedName may be substituted for Name for more detailed output)

If any user accounts, including administrators are listed, then this recommendation is not in compliance. To check a single user account open Active Directory Users and Computer right click the user account and select properties, select the account tab, and ensure Smart card is required for interactive logon is checked.

#### Remediation

To configure all user accounts, including administrator accounts in Active Directory to enable the option Smart card is required for interactive logon, do the following:

- Open Active Directory Users and Computer

- Right click the user account and select properties

- Select the account tab

- Ensure Smart card is required for interactive logon is checked

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.3 Require MFA for Externally-Exposed Applications<br>Require all externally-exposed enterprise or third-party applications to enforce MFA, where supported. Enforcing MFA through a directory service or SSO provider is a satisfactory implementation of this Safeguard. |  | ● | ● |
| v7 | 16.3 Require Multi-factor Authentication<br>Require multi-factor authentication for all user accounts, on all systems, whether managed onsite or by a third-party provider. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205701
Rule ID:  SV-205701r1016455_rule
STIG ID:  WN19-DC-000310
Severity: CAT II
```

<a id="rec-20-12"></a>

### 20.12 Ensure 'Administrative accounts can not be used with applications that access the Internet, such as web browsers, or with potential Internet sources, such as email' (Manual)

*PDF pages 1184-1185*

> **Derived for automation** (not CIS text): Administrative accounts can not be used with applications that access the Internet, such as web browsers, or with potential Internet sources, such as email =; STIG WN19-00-000030

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that administrative accounts can not be used with applications that access the Internet, such as web browsers, or with potential Internet sources, such as email.

#### Rationale

Using applications that access the Internet or have potential Internet sources using administrative privileges exposes a system to compromise. If a flaw in an application is exploited while running as a privileged user, the entire system could be compromised. Web browsers and email are common attack vectors for introducing malicious code and must not be run with an administrative account.

Since administrative accounts may generally change or work around technical restrictions for running a web browser or other applications, it is essential that policy require administrative accounts to not access the Internet or use applications such as email.

**Note:** The policy should define specific exceptions for local service administration. These exceptions may include HTTP(S)-based tools that are used for the administration of the local system, services, or attached devices.

**Note #2:** Allow-listing can be used to enforce the policy to ensure compliance.

#### Impact

Accounts with administrative privileges will not be able to access the Internet, such as web browsers, or with potential Internet sources, such as email.

**Note:** The policy should define specific exceptions for local service administration. These exceptions may include HTTP(S)-based tools that are used for the administration of the local system, services, or attached devices.

**Note #2:** Allow-listing can be used to enforce the policy to ensure compliance.

#### Audit

Determine whether organization policy, at a minimum, prohibits administrative accounts from using applications that access the Internet, such as web browsers, or with potential Internet sources, such as email, except as necessary for local service administration.

**Note:** The organization may use technical means such as whitelisting to prevent the use of browsers and mail applications to enforce this requirement.

#### Remediation

Establish a policy, at minimum, to prohibit administrative accounts from using applications that access the Internet, such as web browsers, or with potential Internet sources, such as email. Ensure the policy is enforced. **Note:** The organization may use technical means such as whitelisting to prevent the use of browsers and mail applications to enforce this requirement.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205845
Rule ID:  SV-205845r991589_rule
STIG ID:  WN19-00-000030
Severity: CAT I
```

<a id="rec-20-13"></a>

### 20.13 Ensure 'Audit records must be backed up to a different system or media than the system being audited' (Manual)

*PDF pages 1186-1187*

> **Derived for automation** (not CIS text): Audit records must be backed up to a different system or media than the system being audited =; STIG WN19-AU-000010

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that audit records are backed up to a different system or media than the system being audited.

#### Rationale

Protection of log data includes assuring the log data is not accidentally lost or deleted. Audit information stored in one location is vulnerable to accidental or incidental deletion or alteration.

#### Impact

A secondary system that has enough resources to store large amounts of log data will be needed.

#### Audit

Verify that audit records are backed up to a different system or media than the system being audited.

#### Remediation

Establish and implement a process for backing up log data to another system or media other than the system being audited.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.9 Centralize Audit Logs<br>Centralize, to the extent possible, audit log collection and retention across enterprise assets. |  | ● | ● |
| v7 | 6.5 Central Log Management<br>Ensure that appropriate logs are being aggregated to a central log management system for analysis and review. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205799
Rule ID:  SV-205799r958754_rule
STIG ID:  WN19-AU-000010
Severity: CAT II
```

<a id="rec-20-14"></a>

### 20.14 Ensure 'Automated mechanisms must be employed to determine the state of system components' (Manual)

*PDF pages 1188-1189*

> **Derived for automation** (not CIS text): Automated mechanisms must be employed to determine the state of system components =; STIG WN19-00-000290

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that automated mechanisms are in place to determine the state of system components with regard to flaw remediation using the following frequency: `continuously, where Endpoint Security Solution (ESS) is used`; `30 days, for any additional internal network scans not covered by ESS`; and `annually, for external scans by Computer Network Defense Service` `Provider (CNDSP)`.

#### Rationale

Without the use of automated mechanisms to scan for security flaws on a continuous and/or periodic basis, the operating system or other system components may remain vulnerable to the exploits presented by undetected software flaws. The operating system may have an integrated solution incorporating continuous scanning using ESS and periodic scanning using other tools.

#### Impact

Automated mechanisms will need to be put in place to determine the state of system components. Resources for system will need to be procured.

#### Audit

Verify DoD approved ESS software is installed, configured, and properly operating. Ask the operator to document the ESS software installation and configuration. A documented configuration for an installed ESS or if the ESS software needs to be presented.

#### Remediation

Install a DoD approved ESS software and ensure it is operating continuously. In addition, a documented configuration for an installed ESS or if the ESS software needs to be created.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 7.5 Perform Automated Vulnerability Scans of Internal Enterprise Assets<br>Perform automated vulnerability scans of internal enterprise assets on a quarterly, or more frequent, basis. Conduct both authenticated and unauthenticated scans, using a SCAP-compliant vulnerability scanning tool. |  | ● | ● |
| v7 | 3.1 Run Automated Vulnerability Scanning Tools<br>Utilize an up-to-date SCAP-compliant vulnerability scanning tool to automatically scan all systems on the network on a weekly or more frequent basis to identify all potential vulnerabilities on the organization's systems. |  | ● | ● |
| v7 | 3.2 Perform Authenticated Vulnerability Scanning<br>Perform authenticated vulnerability scanning with agents running locally on each system or with remote scanners that are configured with elevated rights on the system being tested. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205728
Rule ID:  SV-205728r1000127_rule
STIG ID:  WN19-00-000290
Severity: CAT II
```

<a id="rec-20-15"></a>

### 20.15 Ensure 'Data files owned by users must be on a different logical partition from the directory server data files' (STIG DC only) (Manual)

*PDF pages 1190-1191*

> **Derived for automation** (not CIS text): Data files owned by users must be on a different logical partition from the directory server data files =; HKLM\SYSTEM\CurrentControlSet\Services\NTDS\Parameters; STIG WN19-DC-000120

#### Profile Applicability

- STIG Domain Controller

#### Description

This policy setting ensure that data files that are owned by users are on a different logical partition from the directory server data files.

#### Rationale

When directory service data files, especially for directories used for identification, authentication, or authorization, reside on the same logical partition as user-owned files, the directory service data may be more vulnerable to unauthorized access or other availability compromises. Directory service and user-owned data files sharing a partition may be configured with less restrictive permissions in order to allow access to the user data.

The directory service may be vulnerable to a denial of service attack when user-owned files on a common partition are expanded to an extent preventing the directory service from acquiring more space for directory or audit data.

#### Impact

Multiple partitions must be created for the system.

#### Audit

Navigate to the following registry key and note the directory locations in the values for DSA Database file.

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Parameters
```

- Open the Command Prompt

- Type net share

If user shares are located on the same logical partition as the directory server data files it is not in compliance with this recommendation.

**Note:** The logical drive(s) or file system partition for any organization-created data shares. Ignore system shares (e.g., NETLOGON, SYSVOL, and administrative shares ending in $). User shares that are hidden (ending with $) should not be ignored.

#### Remediation

Move shares used to store files owned by users to a different logical partition than the directory server data files.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205723
Rule ID:  SV-205723r958524_rule
STIG ID:  WN19-DC-000120
Severity: CAT II
```

<a id="rec-20-16"></a>

### 20.16 Ensure 'Default permissions for the HKEY_LOCAL_MACHINE registry hive must be maintained' (Manual)

*PDF pages 1192-1196*

> **Derived for automation** (not CIS text): Default permissions for the HKEY_LOCAL_MACHINE registry hive must be maintained =; HKLM\SECURITY Type - "Allow" for all Inherited from - "None" for all Principal - Access - Applies to:SYSTEM - Full Control - This key and subkeys, and Administrators - Special - This key and subkeys; HKLM\SOFTWARE Type - "Allow" for all Inherited from - "None" for all Principal - Access - Applies to Users - Read - This key and subkeys, Administrators - Full Control - This key and subkeys, SYSTEM - Full Control - This key and subkeys, CREATOR OWNER - Full Control - This key and subkeys, and ALL APPLICATION PACKAGES - Read - This key and subkeys; STIG WN19-00-000170

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that default permissions for the HKEY_LOCAL_MACHINE registry hive are maintained.

The recommended STIG state for this setting is:

HKEY_LOCAL_MACHINE\SECURITY `SYSTEM - Full Control - This key and` `subkeys`, and `Administrators - Special - This key and subkeys`;

HKEY_LOCAL_MACHINE\SOFTWARE `Users - Read - This key and subkeys`, `Administrators - Full Control - This key and subkeys`, `SYSTEM - Full` `Control - This key and subkeys`, `CREATOR OWNER - Full Control - This key` `and subkeys`, and `ALL APPLICATION PACKAGES - Read - This key and subkeys`;

HKEY_LOCAL_MACHINE\SYSTEM `Administrators - Full Control - This key` `and subkeys`, `SYSTEM - Full Control - This key and subkeys`, `CREATOR OWNER`

`- Full Control - Subkeys only`, and `ALL APPLICATION PACKAGES - Read -` `This key and subkeys`

#### Rationale

The registry is integral to the function, security, and stability of the Windows system. Changing the system's registry permissions allows the possibility of unauthorized and anonymous modification to the operating system.

#### Impact

Non-privileged groups such as Users or Authenticated Users must not have greater than "Read" permissions except where noted as defaults. Individual accounts must not be used to assign permissions.

#### Audit

Verify that the registry permissions for the keys of the HKEY_LOCAL_MACHINE hive noted below:

- Open Regedit

- Right-click on the registry areas noted below

Select Permissions and the Advanced button.

**HKEY_LOCAL_MACHINE\SECURITY** Type - "Allow" for all Inherited from - "None" for all Principal - Access - Applies to: `SYSTEM - Full Control - This key and subkeys`, and `Administrators -` `Special - This key and subkeys`

**HKEY_LOCAL_MACHINE\SOFTWARE** Type - "Allow" for all Inherited from - "None" for all Principal - Access - Applies to `Users - Read - This key and subkeys`, `Administrators - Full Control -` `This key and subkeys`, `SYSTEM - Full Control - This key and subkeys`, `CREATOR OWNER - Full Control - This key and subkeys`, and `ALL APPLICATION` `PACKAGES - Read - This key and subkeys`

**HKEY_LOCAL_MACHINE\SYSTEM** Type - "Allow" for all Inherited from - "None" for all Principal - Access - Applies to Users - Read - This key and subkeys `Administrators - Full Control - This key and subkeys`, `SYSTEM - Full` `Control - This key and subkeys`, `CREATOR OWNER - Full Control - Subkeys` `only`, and `ALL APPLICATION PACKAGES - Read - This key and subkeys`

**Note:** Other examples under the noted keys may also be sampled. There may be some instances where non-privileged groups have greater than Read permission.

**Note #2:** Microsoft has given Read permission to the SOFTWARE and SYSTEM registry keys in Windows Server 2019 to the following SID: `S-1-15-3-1024-``1065365936-1281604716-3511738428-1654721687-432734479-3232135806-``4053264122-3456934681` this is in compliance with the recommendation.

#### Remediation

Maintain the default permissions for the registry keys of the HKEY_LOCAL_MACHINE hive as noted below.

- Open Regedit

- Right-click on the registry areas noted below

If the default settings are not present change the permissions to the following:

Select Permissions and the Advanced button. **HKEY_LOCAL_MACHINE\SECURITY** Type - "Allow" for all Inherited from - "None" for all Principal - Access - Applies to: `SYSTEM - Full Control - This key and subkeys`, and `Administrators -` `Special - This key and subkeys`

**HKEY_LOCAL_MACHINE\SOFTWARE** Type - "Allow" for all Inherited from - "None" for all Principal - Access - Applies to `Users - Read - This key and subkeys`, `Administrators - Full Control -` `This key and subkeys`, `SYSTEM - Full Control - This key and subkeys`, `CREATOR OWNER - Full Control - This key and subkeys`, and `ALL APPLICATION` `PACKAGES - Read - This key and subkeys`

**HKEY_LOCAL_MACHINE\SYSTEM** Type - "Allow" for all Inherited from - "None" for all Principal - Access - Applies to Users - Read - This key and subkeys `Administrators - Full Control - This key and subkeys`, `SYSTEM - Full` `Control - This key and subkeys`, `CREATOR OWNER - Full Control - Subkeys` `only`, and `ALL APPLICATION PACKAGES - Read - This key and subkeys`

**Note:** Microsoft has given Read permission to the SOFTWARE and SYSTEM registry keys in Windows Server 2019 to the following SID: `S-1-15-3-1024-1065365936-``1281604716-3511738428-1654721687-432734479-3232135806-4053264122-``3456934681` this is in compliance with the recommendation.

#### Default Value

**HKEY_LOCAL_MACHINE\SECURITY**

Type - "Allow" for all

Inherited from - "None" for all

Principal - Access - Applies to:

`SYSTEM - Full Control - This key and subkeys`, and `Administrators -` `Special - This key and subkeys`

**HKEY_LOCAL_MACHINE\SOFTWARE**

Type - "Allow" for all

Inherited from - "None" for all

Principal - Access - Applies to

`Users - Read - This key and subkeys`, `Administrators - Full Control -` `This key and subkeys`, `SYSTEM - Full Control - This key and subkeys`, `CREATOR OWNER - Full Control - This key and subkeys`, and `ALL APPLICATION` `PACKAGES - Read - This key and subkeys`

**HKEY_LOCAL_MACHINE\SYSTEM**

Type - "Allow" for all

Inherited from - "None" for all

Principal - Access - Applies to

Users - Read - This key and subkeys

`Administrators - Full Control - This key and subkeys`, `SYSTEM - Full` `Control - This key and subkeys`, `CREATOR OWNER - Full Control - Subkeys` `only`, and `ALL APPLICATION PACKAGES - Read - This key and subkeys`

**Note:** Microsoft has given Read permission to the SOFTWARE and SYSTEM registry keys in Windows Server 2019 to the following SID: `S-1-15-3-1024-1065365936-``1281604716-3511738428-1654721687-432734479-3232135806-4053264122-``3456934681` this is in compliance with the recommendation.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205737
Rule ID:  SV-205737r958726_rule
STIG ID:  WN19-00-000170
Severity: CAT II
```

<a id="rec-20-17"></a>

### 20.17 Ensure 'Deny-all, permit-by-exception policy to allow the execution of authorized software programs' (Manual)

*PDF pages 1197-1199*

> **Derived for automation** (not CIS text): Deny-all, permit-by-exception policy to allow the execution of authorized software programs =; STIG WN19-00-000080

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that a deny-all, permit-by-exception policy is deployed to the system. This policy will only allow the execution of authorized software programs.

**Note:** The organization must identify authorized software programs and only permit execution of authorized software. The process used to identify software programs that are authorized to execute on organizational information systems is commonly referred to as allow-listing.

#### Rationale

Using a allow-list provides a configuration management method to allow the execution of only authorized software which can decrease the likelihood of malicious software executing on the system.

#### Impact

Only authorized software will execute on the system.

#### Audit

Verify that the operating system employs a deny-all, permit-by-exception policy to allow the execution of authorized software programs.

**Note:** Configuration of allow-listing applications will vary by the program. AppLocker is a allow-listing application that is built into the Windows Operating system. A deny-by-default implementation is initiated by enabling any AppLocker rules within a category, only allowing what is specified by defined rules. If AppLocker is used on the system, perform the following to view the configuration of AppLocker:

- Open PowerShell

- Type Get-AppLockerPolicy -Effective -XML > c:\temp\file.xml, where [c:\temp\file.xml] is the location and file name appropriate for the system

This will produce an xml file with the effective settings that can be viewed in a browser or opened in a program such as Excel for review.

**Note:** If the AppLocker PowerShell module has not been imported previously, execute the following first: Import-Module AppLocker

#### Remediation

Configure an application allow-listing program to employ a deny-all, permit-by-exception policy to allow the execution of authorized software programs. If AppLocker is used, it is configured through group policy:

```
Computer Configuration\Windows Settings\Security Settings\Application Control Policies\AppLocker
```

Implementation guidance for AppLocker is available in the NSA paper: Application Whitelisting using Microsoft AppLocker.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 2.5 Allowlist Authorized Software<br>Use technical controls, such as application allowlisting, to ensure that only authorized software can execute or be accessed. Reassess bi-annually, or more frequently. |  | ● | ● |
| v7 | 2.7 Utilize Application Whitelisting<br>Utilize application whitelisting technology on all assets to ensure that only authorized software executes and all unauthorized software is blocked from executing on assets. |  |  | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205807
Rule ID:  SV-205807r958808_rule
STIG ID:  WN19-00-000080
Severity: CAT II
```

<a id="rec-20-18"></a>

### 20.18 Ensure 'Directory data (outside the root DSE) of a non- public directory is configured' (STIG DC only) (Manual)

*PDF pages 1200-1202*

> **Derived for automation** (not CIS text): Directory data (outside the root DSE) of a non- public directory is configured =; STIG WN19-DC-000150

#### Profile Applicability

- STIG Domain Controller

#### Description

This policy setting ensures that directory data outside of the the root DSE of a non-public directory is configured to prevent anonymous access.

#### Rationale

To the extent that anonymous access to directory data (outside the root DSE) is permitted, read access control of the data is effectively disabled. If other means of controlling access (such as network restrictions) are compromised, there may be nothing else to protect the confidentiality of sensitive directory data.

#### Impact

Anonymous access to directory data outside the root DSE will not be permitted.

#### Audit

Verify the following:

- Open Command Prompt (not elevated)

- Type ldp.exe

- From the Connection menu, select Bind

- Clear the User, Password, and Domain fields

- Select Simple bind for the Bind type and click OK

Confirmation of anonymous access will be displayed at the end: `res = ldap_simple_bind_s` and `Authenticated as: 'NT AUTHORITY\ANONYMOUS` `LOGON'`

- From the _Browse_menu, select Search

In the Search dialog, enter the DN of the domain naming context (ex: dc=disaost,dc=mil) in the Base DN field.

- Clear the Attributes field and select Run

Error messages should display related to Bind and user not authenticated. If attribute data is displayed, anonymous access is enabled to the domain naming context and this not in compliance.

The following network controls allow the finding severity to be downgraded to a CAT II since these measures lower the risk associated with anonymous access. Network hardware ports at the site are subject to 802.1x authentication or MAC address restrictions.

Premise firewall or host restrictions prevent access to ports 389, 636, 3268, and 3269 from client hosts not explicitly identified by domain (.mil) or IP address.

#### Remediation

Configure directory data outside the root DSE)of a non-public directory to prevent anonymous access.

For Active Directory, there are multiple configuration items that could enable anonymous access.

Changing the access permissions on the `domain naming context object` (from the secure defaults) could enable anonymous access. If the check procedures indicate this is the cause, the process that was used to change the permissions should be reversed. This could have been through the Windows Support Tools ADSI Edit console (adsiedit.msc).

The `dsHeuristics` option is used. This is addressed in check V-8555 in the Active Directory Forest STIG.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205875
Rule ID:  SV-205875r991589_rule
STIG ID:  WN19-DC-000150
Severity: CAT I
```

<a id="rec-20-19"></a>

### 20.19 Ensure 'Directory service must be configured to terminate LDAP-based network connections to the directory server after five minutes of inactivity' (STIG DC only) (Manual)

*PDF pages 1203-1204*

> **Derived for automation** (not CIS text): Directory service must be configured to terminate LDAP-based network connections to the directory server after five minutes of inactivity = 300 (5 minutes) or less; STIG WN19-DC-000160

#### Profile Applicability

- STIG Domain Controller

#### Description

This policy setting ensures that the directory service is configured to terminate LDAP-based network connections to the directory server after five minutes of inactivity.

The STIG recommended state for this setting is: `300 (5 minutes) or less`.

#### Rationale

Failure to terminate inactive network connections increases the risk of a successful attack on the directory server. The longer an established session is in progress, the more time an attacker has to hijack the session, implement a means to passively intercept data, or compromise any protections on client access. For example, if an attacker gains control of a client computer, an existing (already authenticated) session with the directory server could allow access to the directory. The lack of confidentiality protection in LDAP-based sessions increases exposure to this vulnerability.

#### Impact

LDAP-based network connections to the directory server will terminate after five minutes of inactivity.

#### Audit

Verify that LDAP-based network connections to the directory server will terminate after `300 (5 minutes) or less` of inactivity:

- Open an elevated Command Prompt (run as administrator)

- Type ntdsutil

- At the ntdsutil: prompt: type LDAP policies

- At the ldap policy: prompt: type connections

- At the server connections: prompt: type connect to server [host-name] (where [host-name] is the computer name of the domain controller)

- At the server connections: prompt, type q

- At the ldap policy: prompt, type show values

If the value for `MaxConnIdleTime` is greater than `300 (5 minutes)` or is not specified, it is not in compliance with this recommendation.

- Type q at the ldap policy: and ntdsutil: prompts to exit.

#### Remediation

Configure the directory service to terminate LDAP-based network connections to the directory server after `300 (5 minutes) or less` of inactivity:

- Open an elevated Command Prompt (run as administrator), type ntdsutil

- At the ntdsutil: prompt: type LDAP policies

- At the ldap policy: prompt: type connections

- At the server connections: prompt: type connect to server [host-name] (where [host-name] is the computer name of the domain controller)

- At the server connections: prompt, type q

- At the ldap policy: prompt: type Set MaxConnIdleTime to 300

- Type Commit Changes to save

- Type Show values to verify changes

- Type q at the ldap policy: and ntdsutil: prompts to exit

#### Default Value

120 seconds.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205726
Rule ID:  SV-205726r970703_rule
STIG ID:  WN19-DC-000160
Severity: CAT III
```

<a id="rec-20-20"></a>

### 20.20 Ensure 'DoD Interoperability Root CA cross-certificates' are installed in the 'Untrusted Certificates Store' on unclassified systems (Manual)

*PDF pages 1205-1206*

> **Derived for automation** (not CIS text): DoD Interoperability Root CA cross-certificates' are installed in the 'Untrusted Certificates Store = on unclassified systems; STIG WN19-PK-000020

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that the DoD Interoperability Root CA cross-certificates are installed in the Untrusted Certificate Store on unclassified systems.

The STIG recommended state for this setting is: `DoD Root CA 2 - DoD` `Interoperability Root CA 1 - A8C27332CCB4CA49554CE55D34062A7DD2850C02` and `DoD Root CA 3 - DoD Interoperability Root CA 2 -` `AC06108CA348CC03B53795C64BF84403C1DBD341`

#### Rationale

If the Interoperability Root CA cross-certificates are not installed in the Untrusted Certificates Store users may experience denial of service when performing certificate-based authentication to DoD websites due to the system chaining to a root other than DoD Root CAs.

**Note:** This requirement only applies to unclassified systems.

#### Impact

N/A

#### Audit

To establish the recommended configuration, navigate to the Untrusted Certificate Store to ensure the following certificates are installed: `DoD Root CA 2 - DoD Interoperability Root CA 1 -` `A8C27332CCB4CA49554CE55D34062A7DD2850C02` and `DoD Root CA 3 - DoD Interoperability Root CA 2 -` `AC06108CA348CC03B53795C64BF84403C1DBD341`

**Note:** The Certificate Store can be loaded by executing the Microsoft Management Console (MMC) and loading the Certificates snap-in.

#### Remediation

Install the following DoD Root CA certificates in the Untrusted Certificates Store: `DoD Root CA 2 - DoD Interoperability Root CA 1 -` `A8C27332CCB4CA49554CE55D34062A7DD2850C02` and `DoD Root CA 3 - DoD Interoperability Root CA 2 -` `AC06108CA348CC03B53795C64BF84403C1DBD341`

**Note:** The InstallRoot tool is available on IASE at http://iase.disa.mil/pki-pke/Pages/tools.aspx.

**Note #2:** The Certificate Store can be loaded by executing the Microsoft Management Console (MMC) and loading the Certificates snap-in.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205649
Rule ID:  SV-205649r958448_rule
STIG ID:  WN19-PK-000020
Severity: CAT II
```

<a id="rec-20-21"></a>

### 20.21 Ensure 'DoD Root Certificate Authority (CA) certificates' are installed in the 'Trusted Root Store' (Manual)

*PDF pages 1207-1208*

> **Derived for automation** (not CIS text): DoD Root Certificate Authority (CA) certificates' are installed in the 'Trusted Root Store = DoD Root CA 3, DoD Root CA 4, DoD Root CA 5, and DoD Root CA 6; STIG WN19-PK-000010

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that the DoD Root CA certificates are installed in the Trusted Root Store to make sure that secure DoD websites and DoD-signed code are properly validated.

The STIG recommended state for this setting is: `DoD Root CA 3`, `DoD Root CA 4`, `DoD` `Root CA 5`, and `DoD Root CA 6`

#### Rationale

The DoD root certificates will ensure that the trust chain is established for server certificates issued from the DoD CAs.

#### Impact

N/A

#### Audit

To establish the recommended configuration, navigate to the Trusted Certificate Store to ensure the following certificates are installed: `DoD Root CA 3`, `DoD Root CA 4`, `DoD Root CA 5`, and `DoD Root CA 6`

With the Value for the thumbprint filed as followed: **DoD Root CA 3** `Thumbprint: D73CA91102A2204A36459ED32213B467D7CE97FB` Valid to: Sunday, December 30, 2029 **DoD Root CA 4** `Thumbprint: B8269F25DBD937ECAFD4C35A9838571723F2D026` Valid to: Sunday, July 25, 2032 **DoD Root CA 5** `Thumbprint: 4ECB5CC3095670454DA1CBD410FC921F46B8564B` Valid to: Friday, June 14, 2041 **DoD Root CA 6** `Thumbprint: D37ECF61C0B4ED88681EF3630C4E2FC787B37AEF` Valid to: Friday, January 24, 2053

**Note:** The Certificate Store can be loaded by executing the Microsoft Management Console (MMC) and loading the Certificates snap-in.

#### Remediation

Install the following DoD Root CA certificates in the Trusted Certificates Store: `DoD Root CA 3`, `DoD Root CA 4`, `DoD Root CA 5`, and `DoD Root CA 6`

With the Value for the thumbprint filed as followed: **DoD Root CA 3** `Thumbprint: D73CA91102A2204A36459ED32213B467D7CE97FB` Valid to: Sunday, December 30, 2029 **DoD Root CA 4** `Thumbprint: B8269F25DBD937ECAFD4C35A9838571723F2D026` Valid to: Sunday, July 25, 2032 **DoD Root CA 5** `Thumbprint: 4ECB5CC3095670454DA1CBD410FC921F46B8564B` Valid to: Friday, June 14, 2041 **DoD Root CA 6** `Thumbprint: D37ECF61C0B4ED88681EF3630C4E2FC787B37AEF` Valid to: Friday, January 24, 2053

**Note:** The InstallRoot tool is available on IASE at http://iase.disa.mil/pki-pke/Pages/tools.aspx.

**Note #2:** The Certificate Store can be loaded by executing the Microsoft Management Console (MMC) and loading the Certificates snap-in.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205648
Rule ID:  SV-205648r958448_rule
STIG ID:  WN19-PK-000010
Severity: CAT II
```

<a id="rec-20-22"></a>

### 20.22 Ensure 'Domain Controller PKI certificates must be issued by the DoD PKI or an approved External Certificate Authority' (STIG DC only) (Manual)

*PDF pages 1209-1210*

> **Derived for automation** (not CIS text): Domain Controller PKI certificates must be issued by the DoD PKI or an approved External Certificate Authority =; STIG WN19-DC-000290

#### Profile Applicability

- STIG Domain Controller

#### Description

This policy setting ensures that Domain Controller Public Key Infrastructure (PKI) certificates are issued by the DoD PKI or an approved External Certificate Authority (ECA).

#### Rationale

The use of multiple CAs from separate PKI implementations results in interoperability issues and if servers and clients do not have a common set of root CA certificates, they will not be able to authenticate each other.

#### Impact

Only authorized CA certificates are allowed.

#### Audit

To establish the recommended configuration, navigate to the Certificate Store to ensure the certificates are issued by the DoD PKI or an approved ECA. The Certificate Store can be loaded by executing the Microsoft Management Console (MMC) and loading the Certificates snap-in (Computer account). Expand the certificates and ensure the **personal** entry is DoD PKI or an approved ECA.

#### Remediation

Install DoD PKI or an approved ECA certificates. **Note:** The Global Directory Service (GDS) website provides an online source for approved certificates.

**Note #2:** DoD Public Key Enablement (PKE) Engineering Support maintains the InstallRoot utility to manage DoD supported root certificates on Windows computers, which includes a list of authorized CAs. The utility package can be downloaded from the PKI and PKE Tools page on IASE.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205646
Rule ID:  SV-205646r958448_rule
STIG ID:  WN19-DC-000290
Severity: CAT I
```

<a id="rec-20-23"></a>

### 20.23 Ensure 'Domain controllers have a PKI server certificate' (STIG DC only) (Manual)

*PDF pages 1211-1212*

> **Derived for automation** (not CIS text): Domain controllers have a PKI server certificate =; STIG WN19-DC-000280

#### Profile Applicability

- STIG Domain Controller

#### Description

This policy setting ensures that Domain controllers have a server certificate to establish authenticity as part of PKI authentications in the domain.

#### Rationale

Domain controllers are part of the chain of trust for PKI authentications. Without the appropriate certificate, the authenticity of the domain controller cannot be verified.

#### Impact

Without the appropriate certificate, the authenticity of the domain controller cannot be verified.

#### Audit

To establish the recommended configuration, navigate to the Certificate Store to ensure that a server certificate is issued to the Domain Controller by the DoD PKI or an approved ECA.

The Certificate Store can be loaded by executing the Microsoft Management Console (MMC) and loading the Certificates snap-in (Computer account). Expand the certificates and ensure a Domain Controller certificates is present in the **personal** directory.

#### Remediation

If no certificate exists, install an approved certificate on the Domain Controller. **Note:** The Certificate Store can be loaded by executing the Microsoft Management Console (MMC) and loading the Certificates snap-in (Computer account).

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205645
Rule ID:  SV-205645r958448_rule
STIG ID:  WN19-DC-000280
Severity: CAT II
```

<a id="rec-20-24"></a>

### 20.24 Ensure 'Domain Controllers run on a machine dedicated to that function' (STIG DC only) (Manual)

*PDF pages 1213-1215*

> **Derived for automation** (not CIS text): Domain Controllers run on a machine dedicated to that function =; STIG WN19-DC-000130

#### Profile Applicability

- STIG Domain Controller

#### Description

This policy setting ensures that Domain Controllers are run on a system that is dedicated to Domain Controller functions only.

#### Rationale

Executing application servers on the same host machine with a directory server may substantially weaken the security of the directory server. Web or database server applications usually require the addition of many programs and accounts, increasing the attack surface of the computer.

In addition, some applications require the addition of privileged accounts, providing potential sources of compromise. Some applications (such as Microsoft Exchange) may require the use of network ports or services conflicting with the directory server. In this case, non-standard ports might be selected, and this could interfere with intrusion detection or prevention services.

#### Impact

A system must be dedicated to the Domain Controller and can not have other applications, Roles and Features, or Programs and Features installed.

#### Audit

Review the installed roles on the Domain Controller by doing the following:

- Open Server Manager

- Select AD DS in the left pane

- Select the server name under Servers

- Select Add (or Remove) Roles and Features from Tasks in the Roles and Features section

Determine if any server roles are installed. A basic domain controller setup will include the following:

- Active Directory Domain Services

- DNS Server

- File and Storage Services

Cancel out of Roles and Features before any changes are made.

AND

Run Programs and Features. Determine if any Programs and Features are installed that are not needed on the domain controller.

If Roles and Features or Programs and Features that are not required on a domain controller are installed it is not in compliance with this recommendation.

**Note:** A Domain Name System (DNS) server integrated with the directory server (e.g., AD-integrated DNS) is an acceptable application. However, the DNS server must comply with the DNS STIG security requirements.

#### Remediation

Remove any Roles and Features or Programs and Features that are not required for the domain controller to function.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205695
Rule ID:  SV-205695r958478_rule
STIG ID:  WN19-DC-000130
Severity: CAT II
```

<a id="rec-20-25"></a>

### 20.25 Ensure 'Domain-joined systems have a Trusted Platform Module (TPM) enabled and ready for use' (Manual)

*PDF pages 1216-1217*

> **Derived for automation** (not CIS text): Domain-joined systems have a Trusted Platform Module (TPM) enabled and ready for use =; STIG WN19-00-000090

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that all domain-joined systems have a Trusted Platform Module (TPM) enabled and ready for use.

**Note:** This recommendation does not apply to stand-alone systems.

#### Rationale

Credential Guard uses virtualization-based security to protect data that could be used in credential theft attacks if compromised. A number of system requirements must be met in order for Credential Guard to be configured and enabled properly. Without a TPM enabled and ready for use, Credential Guard keys are stored in a less secure method using software.

#### Impact

Systems without a Trusted Platform Module (TPM) enabled are not authorized.

#### Audit

Verify the system has a TPM and it is ready for use: Execute tpm.msc, review the sections in the center pane. The Status must indicate it has been configured with a message such as The TPM is ready for use or The TPM is on and ownership has been taken. **TPM Manufacturer Information - Specific Version** **= 2.0 or 1.2.**

**Note:** Current hardware and virtual environments may not support virtualization-based security features, including Credential Guard, due to specific supporting requirements including a TPM, UEFI with Secure Boot, and the capability to run the Hyper-V feature within a virtual machine.

#### Remediation

Ensure that domain-joined systems have a TPM that is configured for use. (Versions 2.0 or 1.2 support Credential Guard.) Execute tpm.msc for configuration options in the Windows Operating System.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205848
Rule ID:  SV-205848r991589_rule
STIG ID:  WN19-00-000090
Severity: CAT II
```

<a id="rec-20-26"></a>

### 20.26 Ensure 'Emergency accounts must be automatically removed or disabled after the crisis is resolved or within 72 hours' (Manual)

*PDF pages 1218-1220*

> **Derived for automation** (not CIS text): Emergency accounts must be automatically removed or disabled after the crisis is resolved or within 72 hours =; STIG WN19-00-000310

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that emergency accounts are automatically remove or disabled after the crisis is resolved or within 72 hours of the crisis.

#### Rationale

Emergency administrator accounts are privileged accounts established in response to crisis situations where the need for rapid account activation is required. Therefore, emergency account activation may bypass normal account authorization processes. If these accounts are automatically disabled, system maintenance during emergencies may not be possible, thus adversely affecting system availability.

Emergency administrator accounts are different from infrequently used accounts (i.e., local logon accounts used by system administrators when network or normal logon/access is not available). Infrequently used accounts are not subject to automatic termination dates. Emergency accounts are accounts created in response to crisis situations, usually for use by maintenance personnel. The automatic expiration or disabling time period may be extended as needed until the crisis is resolved; however, it must not be extended indefinitely. A permanent account should be established for privileged users who need long-term maintenance accounts.

To address access requirements, many operating systems can be integrated with enterprise-level authentication/access mechanisms that meet or exceed access control policy requirements.

#### Impact

Emergency administrator accounts are not authorized to be enabled after the crisis is complete.

#### Audit

Verify if emergency administrator accounts are used and identify any that exist: **Domain Controller**:

- Open PowerShell

- Type Search-ADAccount -AccountExpiring | FT Name, AccountExpirationDate

If `AccountExpirationDate` has been defined and is not within 72 hours for an emergency administrator account, this is a finding.

**Member servers/Stand-alone systems**:

- Open the Command Prompt

- Type Net user [username] where [username] is the name of the emergency account.

If `Account expires` has been defined and is not within 72 hours for an emergency administrator account, this is a finding.

If emergency administrator accounts cannot be configured with an expiration date due to an ongoing crisis, the accounts must be disabled or removed when the crisis is resolved.

If emergency administrator accounts have not been configured with an expiration date or have not been disabled or removed following the resolution of a crisis, this is a finding.

#### Remediation

Remove any emergency administrator accounts after a crisis has been resolved or configure the accounts to automatically expire within 72 hours.

Domain accounts can be configured with an account expiration date, under Account properties.

Local accounts can be configured to expire with the following command:

- Open the Command Prompt

- Type Net user [username] /expires:[mm/dd/yyyy] where username is the name of the temporary user account

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.3 Disable Dormant Accounts<br>Delete or disable any dormant accounts after a period of 45 days of inactivity, where supported. | ● | ● | ● |
| v7 | 16.8 Disable Any Unassociated Accounts<br>Disable any account that cannot be associated with a business process or business owner. | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205710
Rule ID:  SV-205710r958508_rule
STIG ID:  WN19-00-000310
Severity: CAT II
```

<a id="rec-20-27"></a>

### 20.27 Ensure 'Event Viewer must be protected from unauthorized modification and deletion' (Manual)

*PDF pages 1221-1222*

> **Derived for automation** (not CIS text): Event Viewer must be protected from unauthorized modification and deletion = TrustedInstaller - Full Control, Administrators - Read & Execute, SYSTEM - Read & Execute, Users - Read & Execute, ALL APPLICATION PACKAGES - Read & Execute, and ALL RESTRICTED APPLICATION PACKAGES - Read & Execute; STIG WN19-AU-000060

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This setting restricts permissions to the Event Viewer, which is used to view and manipulate log data.

The STIG recommended state for this setting is: `TrustedInstaller - Full Control`, `Administrators - Read & Execute`, `SYSTEM - Read & Execute`, `Users - Read &` `Execute`, `ALL APPLICATION PACKAGES - Read & Execute`, and `ALL RESTRICTED` `APPLICATION PACKAGES - Read & Execute`.

#### Rationale

Protecting audit information also includes identifying and protecting the tools used to view and manipulate log data. Therefore, protecting audit tools is necessary to prevent unauthorized operation on audit information.

#### Impact

Users will be able to open Event Viewer and view logs, but not able to delete logs.

#### Audit

Navigate to the path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration, set the NTFS permissions on the file below to `TrustedInstaller - Full Control`, `Administrators - Read & Execute`, `SYSTEM - Read & Execute`, `Users - Read & Execute`, `ALL APPLICATION` `PACKAGES - Read & Execute`, and `ALL RESTRICTED APPLICATION PACKAGES -` `Read & Execute`:

```
%SystemRoot%\ System32\Eventvwr.exe
```

#### Default Value

`TrustedInstaller - Full Control`, `Administrators - Read & Execute`, `SYSTEM`

`- Read & Execute`, `Users - Read & Execute`, `ALL APPLICATION PACKAGES -` `Read & Execute`, and `ALL RESTRICTED APPLICATION PACKAGES - Read & Execute`

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205731
Rule ID:  SV-205731r991558_rule
STIG ID:  WN19-AU-000060
Severity: CAT II
```

<a id="rec-20-28"></a>

### 20.28 Ensure 'Fax Server role' is set to 'Not Installed' (Manual)

*PDF pages 1223-1224*

> **Derived for automation** (not CIS text): Fax Server role = Not Installed; STIG WN19-00-000320

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This setting provides a single interface that administrators can use to efficiently administer fax resources.

The STIG recommended state for this setting is: `Not installed`

**Note:** A fax server is comprised of four different parts:

- Fax Server role

- Fax service

- Fax Service Manager

- Windows Fax and Scan

#### Rationale

Unnecessary services increase the attack surface of a system. Some of these services may not support required levels of authentication or encryption or may provide unauthorized access to the system.

#### Impact

Fax Server features such as automatically making fax connections available to users and computers in your organization will not be possible.

#### Audit

Navigate to the path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To Uninstall the Fax Server role:

- Start "Server Manager"

- Select the server with the role

- Scroll down to "ROLES AND FEATURES" in the right pane

- Select "Remove Roles and Features" from the drop-down "TASKS" list

- Select the appropriate server on the "Server Selection" page and click "Next"

- Deselect "Fax Server" on the "Roles" page

- Click "Next" and "Remove" as prompted (if installed).

#### Default Value

Not installed.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205678
Rule ID:  SV-205678r958478_rule
STIG ID:  WN19-00-000320
Severity: CAT II
```

<a id="rec-20-29"></a>

### 20.29 Ensure 'FTP servers are configured to prevent access to the system drive' (Manual)

*PDF pages 1225-1226*

> **Derived for automation** (not CIS text): FTP servers are configured to prevent access to the system drive =; STIG WN19-00-000430

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that File Transfer Protocol (FTP) servers are configured to prevent access to the system drive.

#### Rationale

The FTP service allows remote users to access shared files and directories that could provide access to system resources and compromise the system, especially if the user can gain access to the root directory of the boot drive.

#### Impact

The system drive will not be accessible through FTP.

#### Audit

Verify that the FTP role is not installed on the system:

- Open Internet Information Services (IIS) Manager

- Select Sites under the server name.

- For any sites with a Binding that lists FTP: right-click the site and select Explore

If the site is not defined to a specific folder for shared FTP resources, this is a finding. If the site includes any system areas such as root of the drive, Program Files, or Windows directories, this is a finding.

#### Remediation

Configure the FTP sites to allow access only to specific FTP shared resources. Do not allow access to other areas of the system.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205854
Rule ID:  SV-205854r991589_rule
STIG ID:  WN19-00-000430
Severity: CAT II
```

<a id="rec-20-30"></a>

### 20.30 Ensure 'FTP servers must be configured to prevent anonymous logons' (Manual)

*PDF pages 1227-1228*

> **Derived for automation** (not CIS text): FTP servers must be configured to prevent anonymous logons = Disabled; STIG WN19-00-000420

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that File Transfer Protocol (FTP) servers are configured to prevent anonymous logons.

The STIG recommended state for this setting is: `Disabled`

#### Rationale

The FTP service allows remote users to access shared files and directories. Allowing anonymous FTP connections makes user auditing difficult and can allow attackers to gain access to data and store malware and launch attacks from the system.

#### Impact

Using accounts that have administrator privileges to log on to FTP risks that the userid and password will be captured on the network and give administrator access to an unauthorized user.

#### Audit

Verify that FTP is not installed:

- Open Internet Information Services (IIS) Manager

- Select the server, double-click FTP Authentication

- Select Anonymous Authentication

Ensure `Anonymous Authentication` is set to `Disabled`.

#### Remediation

To configure the FTP service to prevent anonymous logons:

- Open Internet Information Services (IIS) Manager

- Select the server

- Double-click FTP Authentication

- Select Anonymous Authentication

- Select `Disabled` under Actions

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205853
Rule ID:  SV-205853r991589_rule
STIG ID:  WN19-00-000420
Severity: CAT II
```

<a id="rec-20-31"></a>

### 20.31 Ensure 'Host-based firewall is installed and enabled' (Manual)

*PDF pages 1229-1230*

> **Derived for automation** (not CIS text): Host-based firewall is installed and enabled = Installed and Enabled; STIG WN19-00-000280

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that a host-based firewall is installed and enabled on the system.

The STIG recommended state for this setting is: `Installed` and `Enabled`

#### Rationale

A firewall provides a line of defense against attack, allowing or blocking inbound and outbound connections based on a set of rules.

#### Impact

Some system features might be blocked by the Firewall if its not properly configured.

#### Audit

Verify that a host-based firewall is installed and enabled on the system. **Note:** The configuration requirements will be determined by the applicable Firewall Security Technical Implementation Guide (STIG).

#### Remediation

Install and enable a host-based firewall on the system.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-214936
Rule ID:  SV-214936r991589_rule
STIG ID:  WN19-00-000280
Severity: CAT II
```

<a id="rec-20-32"></a>

### 20.32 Ensure 'krbtgt account password' is no more than '180 days old' (STIG DC only) (Manual)

*PDF pages 1231-1232*

> **Derived for automation** (not CIS text): krbtgt account password' is no more than '180 days old = No more than 180 days old; STIG WN19-DC-000430

#### Profile Applicability

- STIG Domain Controller

#### Description

This policy setting ensures that the krbtgt account which acts as a service account for the Kerberos Key Distribution Center (KDC) service is no more than 180 days old. This account is created when a domain is created.

The STIG recommended state for this setting is: `No more than 180 days old`

#### Rationale

If the krbtgt account is compromised, attackers can create valid Kerberos Ticket Granting Tickets (TGT).

#### Impact

The krbtgt account password will need to be changed manually every 180 days.

#### Audit

Verify that the krbtgt account password is no more than `180 days old`

- Open PowerShell

- Type Get-ADUser krbtgt -Property PasswordLastSet

If the `PasswordLastSet` date is more than `180 days old`, it is not in compliance with this recommendation.

#### Remediation

Reset the krbtgt account password via PowerShell. PowerShell scripts to reset the password can be found at the following Microsoft webpage: Browse code samples | Microsoft Docs

**Note:** The password must be changed twice to effectively remove the password history. Changing the password once and waiting for replication to complete and then changing again reduces the risk of issues. Changing the password twice in rapid succession forces clients to re-authenticate (including application services) but is desired if a compromise is suspected.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16.10 Ensure All Accounts Have An Expiration Date<br>Ensure that all accounts have an expiration date that is monitored and enforced. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205877
Rule ID:  SV-205877r991589_rule
STIG ID:  WN19-DC-000430
Severity: CAT II
```

<a id="rec-20-33"></a>

### 20.33 Ensure 'Local volumes must use a format that supports NTFS attributes' (Manual)

*PDF pages 1233-1234*

> **Derived for automation** (not CIS text): Local volumes must use a format that supports NTFS attributes =; STIG WN19-00-000130

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that volumes are formatted to use NT file system (NTFS) or Resilient File System (ReFS).

**Note:** The (ReFS) file system is a Microsoft proprietary file system introduced with Windows Server 2012 with the intent of becoming the "next generation" file system after NTFS.

#### Rationale

The ability to set access permissions and auditing is critical to maintaining the security and proper access controls of a system. To support this, volumes must be formatted using a file system that supports NTFS attributes.

#### Impact

Only NTFS or ReFS file systems are authorized for a volume.

#### Audit

Verify that the file system uses NTFS or ReFS

- Open Computer Management

- Select Disk Management under Storage

For each local volume, verify that the file system indicate NTFS or ReFS.

**Note:** This does not apply to system partitions such the Recovery and EFI System Partition.

#### Remediation

Format volumes to use NTFS or ReFS.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205663
Rule ID:  SV-205663r958472_rule
STIG ID:  WN19-00-000130
Severity: CAT I
```

<a id="rec-20-34"></a>

### 20.34 Ensure 'Manually managed application account passwords are 14 characters in length' (Manual)

*PDF pages 1235-1236*

> **Derived for automation** (not CIS text): Manually managed application account passwords are 14 characters in length =; STIG WN19-00-000050

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that all manually managed application account passwords are at least 14 characters in length.

The recommended STIG state for this setting is: `14 or more characters`

#### Rationale

Application account passwords must be of sufficient length to prevent being easily cracked. Application accounts that are manually managed must have passwords at least 14 characters in length.

#### Impact

All manually managed account will need to be at least 14 characters in length.

#### Audit

Verify if manually managed application accounts exist and are at `14 characters or` `more`.

Verify the organization has a policy to ensure passwords for manually managed application accounts are at least 14 characters in length.

#### Remediation

Establish a policy that requires application/service account passwords that are manually managed to be `14 characters or more` in length. Ensure that the policy is enforced.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205661
Rule ID:  SV-205661r1016453_rule
STIG ID:  WN19-00-000050
Severity: CAT II
```

<a id="rec-20-35"></a>

### 20.35 Ensure 'Manually managed application account passwords be changed at least annually or when a system administrator with knowledge of the password leaves the organization' (Manual)

*PDF pages 1237-1239*

> **Derived for automation** (not CIS text): Manually managed application account passwords be changed at least annually or when a system administrator with knowledge of the password leaves the organization =; STIG WN19-00-000060

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that all manually managed application account passwords are changed at least annually or when a system administrator with knowledge of the password leaves the organization.

#### Rationale

Setting application account passwords to expire may cause applications to stop functioning. However, not changing them on a regular basis exposes them to attack. If managed service accounts are used, this alleviates the need to manually change application account passwords.

#### Impact

Manually managed application account passwords will need to be changed at least annually.

#### Audit

Verify that manually managed application account passwords are changed at least annually or when a system administrator with knowledge of the password leaves the organization:

**Domain controllers:**

- Open PowerShell

- Type Get-AdUser -Identity [application account name] -Properties PasswordLastSet | FT Name, PasswordLastSet, where [application account name] is the name of the manually managed application/service account

Ensure the `PasswordLastSet` date is no more than `one year old`.

**Member servers and standalone systems:**

- Open the Command Prompt

- Type Net User [application account name] | Find /i "Password Last Set", where [application account name] is the name of the manually managed application/service account

Ensure the `PasswordLastSet` date is no more than `one year old`.

#### Remediation

Change passwords for manually managed application/service accounts at least annually or when an administrator with knowledge of the password leaves the organization.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16.10 Ensure All Accounts Have An Expiration Date<br>Ensure that all accounts have an expiration date that is monitored and enforced. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205847
Rule ID:  SV-205847r991589_rule
STIG ID:  WN19-00-000060
Severity: CAT II
```

<a id="rec-20-36"></a>

### 20.36 Ensure 'Members of the Backup Operators group have separate accounts for backup duties and normal operational tasks' (Manual)

*PDF pages 1240-1241*

> **Derived for automation** (not CIS text): Members of the Backup Operators group have separate accounts for backup duties and normal operational tasks =; STIG WN19-00-000040

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that members of the Backup Operators group have separate accounts for backup duties and normal operational tasks.

#### Rationale

Backup Operators are able to read and write to any file in the system, regardless of the rights assigned to it. Backup and restore rights permit users to circumvent the file access restrictions present on NTFS disk drives for backup and restore purposes. Members of the Backup Operators group must have separate logon accounts for performing backup duties.

#### Impact

Members of the Backup Operators group will not be able to use the account associated with the Backup Operators group for standard user tasks.

#### Audit

Verify users with accounts in the Backup Operators group have a separate user account for backup functions and for performing standard user tasks.

**Note:** If no accounts are members of the Backup Operators group, this recommendation N/A.

#### Remediation

Ensure each member of the Backup Operators group has separate accounts for backup functions and standard user functions.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts<br>Restrict administrator privileges to dedicated administrator accounts on enterprise assets. Conduct general computing activities, such as internet browsing, email, and productivity suite use, from the user’s primary, non-privileged account. | ● | ● | ● |
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205846
Rule ID:  SV-205846r991589_rule
STIG ID:  WN19-00-000040
Severity: CAT II
```

<a id="rec-20-37"></a>

### 20.37 Ensure 'Non-administrative accounts or groups only have print permissions on printer shares' (Manual)

*PDF pages 1242-1243*

> **Derived for automation** (not CIS text): Non-administrative accounts or groups only have print permissions on printer shares =; STIG WN19-00-000180

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that non-administrative accounts or groups only have print permissions on printer shares.

#### Rationale

Windows shares are a means by which files, folders, printers, and other resources can be published for network users to access. Improper configuration can permit access to devices and data beyond a user's need.

#### Impact

Standard user accounts will only have print permissions on printer shares.

#### Audit

Verify that standard user accounts only have print permissions on printer shares. Open Printers & scanners in Settings. If there are no printers configured, this is NA. (Exclude Microsoft Print to PDF and Microsoft XPS Document Writer, which do not support sharing.)

**For each printer:**

- Select the printer

- Select Manage

- Select Printer Properties

- Select the Sharing tab

If `Share this printer` is checked, select the Security tab.

If any standard user accounts or groups have permissions other than "Print", this does not conform with this recommendation.

The default is for the `Everyone` group to be given Print permission.

**Note:** `All APPLICATION PACKAGES` and `CREATOR OWNER` are not standard user accounts.

#### Remediation

Configure the permissions on shared printers to restrict standard users to only have Print permissions.

Open Printers & scanners in Settings.

**For each printer:**

- Select the printer

- Select Manage

- Select Printer Properties

- Select the Sharing tab

If `Share this printer` is checked, select the Security tab and change the permissions.

#### Default Value

Everyone group - Print permissions.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205664
Rule ID:  SV-205664r958472_rule
STIG ID:  WN19-00-000180
Severity: CAT III
```

<a id="rec-20-38"></a>

### 20.38 Ensure 'Non-system-created file shares must limit access to groups that require it' (Manual)

*PDF pages 1244-1245*

> **Derived for automation** (not CIS text): Non-system-created file shares must limit access to groups that require it =; STIG WN19-00-000230

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that non-system-created file shares limit access to groups that require it.

#### Rationale

Shares on a system provide network access. To prevent exposing sensitive information, where shares are necessary, permissions must be reconfigured to give the minimum access to accounts that require it.

#### Impact

Shares will be locked down to Users/Groups that need access.

#### Audit

Verify that permissions have been configured to restrict permissions to the specific groups or accounts that require access.

- Run Computer Management

- Navigate to System Tools > Shared Folders > Shares

- Right-click any non-system-created shares

- Select Properties

- Select the Share Permissions tab

- Select the Security tab

**Note:** If only system-created shares such as `ADMIN$`, `C$`, and `IPC$` exist on the system, this is NA. (System-created shares will display a message that it has been shared for administrative purposes when "Properties" is selected.)

#### Remediation

If a non-system-created share is required on a system, configure the share and NTFS permissions to limit access to the specific groups or accounts that require it. Remove any unnecessary non-system-created shares.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205721
Rule ID:  SV-205721r958524_rule
STIG ID:  WN19-00-000230
Severity: CAT II
```

<a id="rec-20-39"></a>

### 20.39 Ensure 'Off-load of audit records of interconnected systems in real time and off-load standalone systems weekly' (Manual)

*PDF pages 1246-1247*

> **Derived for automation** (not CIS text): Off-load of audit records of interconnected systems in real time and off-load standalone systems weekly =; STIG WN19-AU-000020

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that at a minimum, audit records of interconnected systems are off-loaded in real time and stand-alone system audit records are off-loaded at least weekly.

#### Rationale

Protection of log data includes assuring the log data is not accidentally lost or deleted. Audit information stored in one location is vulnerable to accidental or incidental deletion or alteration.

#### Impact

A secondary system that has enough resources to store large amounts of log data will be needed.

#### Audit

Verify that audit records for interconnected systems are off-loaded in real time and stand-alone systems are off- weekly.

#### Remediation

Configure the system to, at a minimum, off-load audit records of interconnected systems in real time and off-load standalone systems weekly.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.9 Centralize Audit Logs<br>Centralize, to the extent possible, audit log collection and retention across enterprise assets. |  | ● | ● |
| v7 | 6.5 Central Log Management<br>Ensure that appropriate logs are being aggregated to a central log management system for analysis and review. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205843
Rule ID:  SV-205843r959008_rule
STIG ID:  WN19-AU-000020
Severity: CAT II
```

<a id="rec-20-40"></a>

### 20.40 Ensure 'Only Administrators have Administrator rights on the system' (STIG MS only) (Manual)

*PDF pages 1248-1249*

> **Derived for automation** (not CIS text): Only Administrators have Administrator rights on the system = Authorized Administrators; STIG WN19-MS-000010

#### Profile Applicability

- STIG Member Server

#### Description

This policy setting ensures that only authorized Administrators responsible for the system have administrator rights.

The STIG recommended state for this setting is: `Authorized Administrators`

#### Rationale

A standard user account should not have administrator rights on a system. Having these rights could allow the account if compromised, to bypass or modify required security restrictions on that machine.

#### Impact

Standard user accounts must not be members of the domain and built-in Administrators group.

#### Audit

Verify that only authorized Administrators responsible for the system have administrator rights.

**Stand-alone system**

- Open Local Users and Groups

- Navigate to Groups

- Review the `Administrators` group for unauthorized accounts or standard user accounts that should not have administrator privileges.

**Domain-joined system**

- Open Active Directory Users and Computers

- Review the `Administrators` and `Domain Admins` groups (which must be replaced with a domain member server administrator group) group for unauthorized accounts or standard user accounts that should not have administrator privileges.

#### Remediation

Remove any unauthorized or standard user accounts from the `Administrators` group. **Stand-alone system**

- Open Local Users and Groups

- Navigate to Groups

- Review the `Administrators` group for unauthorized accounts or standard user accounts that should not have administrator privileges.

Remove any unauthorized or standard user accounts. **Domain-joined system**

- Open Active Directory Users and Computers

- Review the `Administrators` and `Domain Admins` groups (which must be replaced with a domain member server administrator group) group for unauthorized accounts or standard user accounts that should not have administrator privileges.

Remove any unauthorized or standard user accounts.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205746
Rule ID:  SV-205746r958726_rule
STIG ID:  WN19-MS-000010
Severity: CAT I
```

<a id="rec-20-41"></a>

### 20.41 Ensure 'Only administrators responsible for the Domain Controller to have Administrator rights on the system' (STIG DC only) (Manual)

*PDF pages 1250-1251*

> **Derived for automation** (not CIS text): Only administrators responsible for the Domain Controller to have Administrator rights on the system =; STIG WN19-DC-000010

#### Profile Applicability

- STIG Domain Controller

#### Description

This policy setting ensures that only administrators responsible for Domain Controllers have Administrator rights on the system.

#### Rationale

An account that does not have Administrator duties must not have Administrator rights. Such rights would allow the account to bypass or modify required security restrictions on that machine and make it vulnerable to attack.

#### Impact

Only users that administrator rights will have administrator rights.

#### Audit

Verify that only appropriate administrator groups or accounts responsible for administration of the system are members of the Administrators group (domain and built-it/local). **Stand-alone system**

- Open Local Users and Groups

- Select Groups and review the `Administrators` group for unauthorized accounts or standard user accounts that should not have administrator privileges.

**Domain-joined system**

- Open Active Directory Users and Computers and review the `Administrators` group for unauthorized accounts or standard user accounts that should not have administrator privileges.

#### Remediation

Remove any unauthorized or standard user accounts from the `Administrators` group. **Stand-alone system**

- Open Local Users and Groups

- Select Groups and review the `Administrators` group for unauthorized accounts or standard user accounts that should not have administrator privileges.

Remove any unauthorized or standard user accounts. **Domain-joined system**

- Open Active Directory Users and Computers and review the `Administrators` group for unauthorized accounts or standard user accounts that should not have administrator privileges.

Remove any unauthorized or standard user accounts.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205738
Rule ID:  SV-205738r958726_rule
STIG ID:  WN19-DC-000010
Severity: CAT I
```

<a id="rec-20-42"></a>

### 20.42 Ensure 'Operating System is maintained at a supported servicing level' (Manual)

*PDF pages 1252-1253*

> **Derived for automation** (not CIS text): Operating System is maintained at a supported servicing level =; STIG WN19-00-000100

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that the Operating System is maintained at a supported servicing level.

#### Rationale

Systems at unsupported servicing levels will not receive security updates for new vulnerabilities, which leave them subject to exploitation. Systems must be maintained at a servicing level supported by the vendor with new security updates.

#### Impact

The Windows Operating System must be at least `Microsoft Windows Server` `Version 1809 (Build 17763.xxx:)` or newer.

#### Audit

Verify that the operating system is at least `Microsoft Windows Server Version` `1809 (Build 17763.xxx:)` or newer.

- Open Command Prompt

- Type winver.exe

Ensure that the "About Windows" dialog box displays "Microsoft Windows Server Version 1809 (Build 17763.xxx)" or greater.

#### Remediation

Update the system to a `Version 1809 (Build 17763.xxx)` or newer.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 2.2 Ensure Authorized Software is Currently Supported<br>Ensure that only currently supported software is designated as authorized in the software inventory for enterprise assets. If software is unsupported, yet necessary for the fulfillment of the enterprise’s mission, document an exception detailing mitigating controls and residual risk acceptance. For any unsupported software without an exception documentation, designate as unauthorized. Review the software list to verify software support at least monthly, or more frequently. | ● | ● | ● |
| v7 | 2.2 Ensure Software is Supported by Vendor<br>Ensure that only software applications or operating systems currently supported by the software's vendor are added to the organization's authorized software inventory. Unsupported software should be tagged as unsupported in the inventory system. | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205849
Rule ID:  SV-205849r991589_rule
STIG ID:  WN19-00-000100
Severity: CAT I
```

<a id="rec-20-43"></a>

### 20.43 Ensure 'Organization created Active Directory Organizational Unit (OU) objects have proper access control permissions' (STIG DC only) (Manual)

*PDF pages 1254-1257*

> **Derived for automation** (not CIS text): Organization created Active Directory Organizational Unit (OU) objects have proper access control permissions =; STIG WN19-DC-000110

#### Profile Applicability

- STIG Domain Controller

#### Description

This policy setting ensures that Active Directory Organizational Unit (OU) objects that are created by the organization have proper access control permissions.

The recommended STIG state for this setting is: `CREATOR OWNER - Special` `permissions`, `Self - Special permissions`, `Authenticated Users - Read,` `Special permissions`, `SYSTEM - Full Control`, `Domain Admins - Full Control`, `Enterprise Admins - Full Control`, `Key Admins - Special permissions`, `Enterprise Key Admins - Special permissions`, `Administrators - Read,` `Write, Create all child objects, Generate resultant set of policy` `(logging), Generate resultant set of policy (planning), Special` `permissions`, `Pre-Windows 2000 Compatible Access - Special permissions`, and `ENTERPRISE DOMAIN CONTROLLERS - Read, Special permissions`

**Note:** The special permissions for Authenticated Users are Read type.

**Note #2:** The special permissions for Pre-Windows 2000 Compatible Access are for Read types.

#### Rationale

When directory service database objects do not have appropriate access control permissions, it may be possible for malicious users to create, read, update, or delete the objects and degrade or destroy the integrity of the data. When the directory service is used for identification, authentication, or authorization functions, a compromise of the database objects could lead to a compromise of all systems that rely on the directory service.

For Active Directory, the OU objects require special attention. In a distributed administration model (i.e., help desk), OU objects are more likely to have access permissions changed from the secure defaults. If inappropriate access permissions are defined for OU objects, it could allow an intruder to add or delete users in the OU. This could result in unauthorized access to data or a denial of service (DoS) to authorized users.

#### Impact

Only authorized users will have access control permissions.

#### Audit

Verify access control permissions on organization-defined OUs:

- Open Active Directory Users and Computers

- Ensure Advanced Features is selected in the View menu

For each OU that is defined (folder in folder icon) excluding the Domain Controllers OU:

- Right-click the OU and select Properties

- Select the Security tab

If the **Allow** type permissions on the OU are not at least as restrictive as those below it is not in compliance with this recommendation.

The permissions shown are at the summary level. More detailed permissions can be viewed by selecting the Advanced button, the desired Permission entry, and the Edit or View button. `CREATOR OWNER - Special permissions`, `Self - Special permissions`, `Authenticated Users - Read, Special permissions`, `SYSTEM - Full Control`, `Domain Admins - Full Control`, `Enterprise Admins - Full Control`, `Key` `Admins - Special permissions`, `Enterprise Key Admins - Special` `permissions`, `Administrators - Read, Write, Create all child objects,` `Generate resultant set of policy (logging), Generate resultant set of` `policy (planning), Special permissions`, `Pre-Windows 2000 Compatible` `Access - Special permissions`, and `ENTERPRISE DOMAIN CONTROLLERS - Read,` `Special permissions`.

If an ISSO-approved distributed administration model (help desk or other user support staff) is implemented, permissions above Read may be allowed for groups documented by the ISSO.

If any OU with improper permissions includes identification or authentication data (e.g., accounts, passwords, or password hash data) used by systems to determine access control, the severity is CAT I (e.g., OUs that include user accounts, including service/application accounts).

If an OU with improper permissions does not include identification and authentication data used by systems to determine access control, the severity is CAT II (e.g., Workstation, Printer OUs).

**Note:** Except where noted otherwise, the special permissions may include a wide range of permissions and properties and are acceptable for this requirement.

**Note #2:** The Special permissions for Authenticated Users are Read type. If detailed permissions include any Create, Delete, Modify, or Write Permissions or Properties is not in compliance with this recommendation.

**Note #3:** The Special permissions for Pre-Windows 2000 Compatible Access are for Read types. If detailed permissions include any Create, Delete, Modify, or Write Permissions or Properties is not in compliance with this recommendation.

#### Remediation

Maintain the **Allow** type permissions on organization-defined OUs to be at least as restrictive as the defaults below.

- Open Active Directory Users and Computers

- Ensure Advanced Features is selected in the View menu

For each OU that is defined (folder in folder icon) excluding the Domain Controllers OU:

- Right-click the OU and select Properties

- Select the Security tab

Set the permission to the following: `CREATOR OWNER - Special permissions`, `Self -` `Special permissions`, `Authenticated Users - Read, Special permissions`, `SYSTEM - Full Control`, `Domain Admins - Full Control`, `Enterprise Admins -` `Full Control`, `Key Admins - Special permissions`, `Enterprise Key Admins -` `Special permissions`, `Administrators - Read, Write, Create all child` `objects, Generate resultant set of policy (logging), Generate` `resultant set of policy (planning), Special permissions`, `Pre-Windows` `2000 Compatible Access - Special permissions`, and `ENTERPRISE DOMAIN` `CONTROLLERS - Read, Special permissions`

**Note:** The special permissions for Authenticated Users are Read type.

**Note #2:** The special permissions for Pre-Windows 2000 Compatible Access are for Read types.

**Note #3:** Document any additional permissions above Read with the ISSO if an approved distributed administration model (help desk or other user support staff) is implemented.

#### Default Value

`CREATOR OWNER - Special permissions`, `Self - Special permissions`, `Authenticated Users - Read, Special permissions`, `SYSTEM - Full Control`, `Domain Admins - Full Control`, `Enterprise Admins - Full Control`, `Key` `Admins - Special permissions`, `Enterprise Key Admins - Special` `permissions`, `Administrators - Read, Write, Create all child objects,` `Generate resultant set of policy (logging), Generate resultant set of` `policy (planning), Special permissions`, `Pre-Windows 2000 Compatible` `Access - Special permissions`, and `ENTERPRISE DOMAIN CONTROLLERS - Read,` `Special permissions`

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205743
Rule ID:  SV-205743r958726_rule
STIG ID:  WN19-DC-000110
Severity: CAT I
```

<a id="rec-20-44"></a>

### 20.44 Ensure 'Orphaned security identifiers (SIDs) must be removed from user rights' (Manual)

*PDF pages 1258-1260*

> **Derived for automation** (not CIS text): Orphaned security identifiers (SIDs) must be removed from user rights =; STIG WN19-00-000450

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that orphaned security identifiers (SIDs) are removed from user rights.

#### Rationale

Accounts or groups given rights on a system may show up as unresolved SIDs for various reasons including deletion of the accounts or groups. If the account or group objects are reanimated, there is a potential they may still have rights no longer intended. Valid domain accounts or groups may also show up as unresolved SIDs if a connection to the domain cannot be established for some reason.

#### Impact

Orphaned security identifiers (SIDs) must removed from user rights.

#### Audit

Verify that orphaned security identifiers (SIDs) are not present in user rights assignment.

- Run gpedit.msc

- Navigate to Local Computer Policy > Computer Configuration > Windows Settings > Security Settings > Local Policies > User Rights Assignment

Review each User Right listed for any unresolved SIDs to determine whether they are valid, such as due to being temporarily disconnected from the domain. (Unresolved SIDs have the format that begins with "*S-1-".) **SID Groups**

- S-1-5-11 - Authenticated Users

- S-1-5-113 - Local account

- S-1-5-114 - Local account and member of Administrators group

- S-1-5-19 - Local Service

- S-1-5-20 - Network Service

- S-1-5-32-544 - Administrators

- S-1-5-32-546 - Guests

- S-1-5-6 - Service

- S-1-5-9 - Enterprise Domain Controllers

- S-1-5-domain-512 - Domain Admins

- S-1-5-root domain-519 - Enterprise Admins

- S-1-5-80-3139157870-2983391045-3678747466-658725712-1809340420 - NT Service\WdiServiceHost

#### Remediation

Remove any unresolved SIDs found in User Rights assignments and determined to not be for currently valid accounts or groups by removing the accounts or groups from the appropriate group policy.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.3 Disable Dormant Accounts<br>Delete or disable any dormant accounts after a period of 45 days of inactivity, where supported. | ● | ● | ● |
| v7 | 16.8 Disable Any Unassociated Accounts<br>Disable any account that cannot be associated with a business process or business owner. | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205855
Rule ID:  SV-205855r991589_rule
STIG ID:  WN19-00-000450
Severity: CAT II
```

<a id="rec-20-45"></a>

### 20.45 Ensure 'Outdated or unused accounts are removed or disabled' (Manual)

*PDF pages 1261-1263*

> **Derived for automation** (not CIS text): Outdated or unused accounts are removed or disabled =; STIG WN19-00-000190

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that all outdated or unused accounts are removed or disabled.

The recommended STIG state for this setting is: `35 days or older`

#### Rationale

Outdated or unused accounts provide penetration points that may go undetected. Inactive accounts must be deleted if no longer necessary or, if still required, disabled until needed.

#### Impact

Outdated or unused accounts that are older than 35 days will be deleted or disabled.

#### Audit

Verify that the system has no outdated or unused accounts 35 days and older:

**Domain Controllers:**

- Open Windows PowerShell

- Type Search-ADAccount -AccountInactive -UsersOnly -TimeSpan 35.00:00:00

This will return accounts that have not been logged on to for 35 days, along with various attributes such as the `Enabled` status and `LastLogonDate`.

**Member servers and standalone systems:**

- Open Windows PowerShell

- Type:

"([ADSI]('WinNT://{0}' -f $env:COMPUTERNAME)).Children | Where { $.SchemaClassName -eq 'user' } | ForEach { $user = ([ADSI]$.Path) $lastLogin = $user.Properties.LastLogin.Value $enabled = ($user.Properties.UserFlags.Value -band 0x2) -ne 0x2 if ($lastLogin -eq $null) { $lastLogin = 'Never' } Write-Host $user.Name $lastLogin $enabled }" **Note:** You can copy or enter the lines above to the PowerShell window and hot enter. (Entering twice may be required. Do not include the quotes at the beginning and end of the query.)

This will return a list of local accounts with the account name, last logon, and if the account is enabled (True/False). For example: User1 10/31/2015 5:49:56 AM True Review the list of accounts returned by the above queries to determine the finding validity for each account reported.

**Exclude the following accounts:**

- Built-in administrator account (Renamed, SID ending in 500)

- Built-in guest account (Renamed, Disabled, SID ending in 501)

- Application accounts

Disable or delete any accounts 35 days or older.

**Note:** Inactive accounts that have been reviewed and deemed to be required must be documented with the ISSO.

#### Remediation

Regularly review accounts to determine if they are still active. Remove or disable accounts that have not been used in the last 35 days.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.3 Disable Dormant Accounts<br>Delete or disable any dormant accounts after a period of 45 days of inactivity, where supported. | ● | ● | ● |
| v7 | 16.9 Disable Dormant Accounts<br>Automatically disable dormant accounts after a set period of inactivity. | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205707
Rule ID:  SV-205707r1016461_rule
STIG ID:  WN19-00-000190
Severity: CAT II
```

<a id="rec-20-46"></a>

### 20.46 Ensure 'Passwords are configured to expire' (Manual)

*PDF pages 1264-1265*

> **Derived for automation** (not CIS text): Passwords are configured to expire =; STIG WN19-00-000210

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that all passwords for accounts are configured to expire.

#### Rationale

Passwords that do not expire or are reused increase the exposure of a password with greater probability of being discovered or cracked.

#### Impact

All password will be configured to expire.

#### Audit

Verift that all password are configured to expire.

**Domain Controllers:**

- Open PowerShell

- Type Search-ADAccount -PasswordNeverExpires -UsersOnly | FT Name, PasswordNeverExpires, Enabled

Verify that all user accounts are **not** returned with `PasswordNeverExpires` with a status of True.

**Note:** Exclude application accounts, disabled accounts (e.g., DefaultAccount, Guest) and the krbtgt account.

**Member servers and standalone systems:**

- Open PowerShell

- Type Get-CimInstance -Class Win32_Useraccount -Filter "PasswordExpires=False and LocalAccount=True" | FT Name, PasswordExpires, Disabled, LocalAccount

Verify that all user accounts are **not** returned with `PasswordNeverExpires` with a status of False.

**Note:** Exclude application accounts and disabled accounts (e.g., DefaultAccount, Guest).

#### Remediation

Configure all enabled user account passwords to expire.

**Domain Controllers:**

- Open Active Directory Users and Computers

- Uncheck `Password never expires` for all enabled user accounts

**Member servers and standalone systems**

- Open Computer Management

- Go to Users

- Uncheck `Password never expires` for all enabled user accounts

**Note:** Document any exceptions with the ISSO.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16.10 Ensure All Accounts Have An Expiration Date<br>Ensure that all accounts have an expiration date that is monitored and enforced. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205658
Rule ID:  SV-205658r1016451_rule
STIG ID:  WN19-00-000210
Severity: CAT II
```

<a id="rec-20-47"></a>

### 20.47 Ensure 'Permissions for program file directories must conform to minimum requirements' (Manual)

*PDF pages 1266-1269*

> **Derived for automation** (not CIS text): Permissions for program file directories must conform to minimum requirements =; STIG WN19-00-000150

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that permissions for program file directories conform to minimum requirements.

The recommended STIG state for this setting is: `TrustedInstaller - Full control`

`- This folder and subfolders`, `SYSTEM - Modify - This folder only`, `SYSTEM`

`- Full control - Subfolders and files only`, `Administrators - Modify -` `This folder only`, `Administrators - Full control - Subfolders and files` `only`, `Users - Read & execute - This folder, subfolders and files`, `CREATOR OWNER - Full control - Subfolders and files only`, `ALL` `APPLICATION PACKAGES - Read & execute - This folder, subfolders, and` `files`, and `ALL RESTRICTED APPLICATION PACKAGES - Read & execute - This` `folder, subfolders, and files`

#### Rationale

Changing the system's file and directory permissions allows the possibility of unauthorized and anonymous modification to the operating system and installed applications.

#### Impact

Non-privileged groups such as Users or Authenticated Users must not have greater than "Read & execute" permissions except where noted as defaults. Individual accounts must not be used to assign permissions.

#### Audit

Verify that program file directories (Program Files and Program Files [x86]) conform to minimum requirements:

**Viewing in File Explorer:**

- For each folder, view the Properties

- Select the Security tab

- Select the Advanced button

Default permissions: \Program Files and \Program Files (x86) Type - "Allow" for all Inherited from - "None" for all Principal - Access - Applies to `TrustedInstaller - Full control - This folder and subfolders`, `SYSTEM -` `Modify - This folder only`, `SYSTEM - Full control - Subfolders and files` `only`, `Administrators - Modify - This folder only`, `Administrators - Full` `control - Subfolders and files only`, `Users - Read & execute - This` `folder, subfolders and files`, `CREATOR OWNER - Full control - Subfolders` `and files only`, `ALL APPLICATION PACKAGES - Read & execute - This` `folder, subfolders, and files`, and `ALL RESTRICTED APPLICATION PACKAGES -` `Read & execute - This folder, subfolders, and files`

**Note:** The default permissions are adequate when recommendation 2.3.10.5 Ensure 'Network access: Let Everyone permissions apply to anonymous users' is set to 'Disabled' is applied. (WN19-SO-000240).

OR

**Verify with icacls:**

- Open the Command Prompt as Administrator (Run as Admin)

- Type icacls followed by the directory:

```
o
```

icacls "c:\program files"

```
o
```

icacls "c:\program files (x86)" The following results should be displayed: c:\program files (c:\program files (x86)) `NT SERVICE\TrustedInstaller:(F)`, `NT` `SERVICE\TrustedInstaller:(CI)(IO)(F)`. `NT AUTHORITY\SYSTEM:(M)`, `NT` `AUTHORITY\SYSTEM:(OI)(CI)(IO)(F)`, `BUILTIN\Administrators:(M)`, `BUILTIN\Administrators:(OI)(CI)(IO)(F)`, `BUILTIN\Users:(RX)`, `BUILTIN\Users:(OI)(CI)(IO)(GR,GE)`, `CREATOR OWNER:(OI)(CI)(IO)(F)`, `APPLICATION PACKAGE AUTHORITY\ALL APPLICATION PACKAGES:(RX)`, `APPLICATION PACKAGE AUTHORITY\ALL APPLICATION` `PACKAGES:(OI)(CI)(IO)(GR,GE)`, `APPLICATION PACKAGE AUTHORITY\ALL` `RESTRICTED APPLICATION PACKAGES:(RX)`, and `APPLICATION PACKAGE` `AUTHORITY\ALL RESTRICTED APPLICATION PACKAGES:(OI)(CI)(IO)(GR,GE)` Successfully processed 1 files; Failed processing 0 files

#### Remediation

Maintain the default permissions for program file directories (Program Files and Program Files [x86]) and configure 2.3.10.5 Ensure 'Network access: Let Everyone permissions apply to anonymous users' is set to 'Disabled' (WN19-SO-000240).

**Changing in File Explorer:**

View the Properties of program file directories (Program Files and Program Files [x86]).

- For each folder, view the Properties

- Select the Security tab

- Select the Advanced button

`TrustedInstaller - Full control - This folder and subfolders`, `SYSTEM -` `Modify - This folder only`, `SYSTEM - Full control - Subfolders and files` `only`, `Administrators - Modify - This folder only`, `Administrators - Full` `control - Subfolders and files only`, `Users - Read & execute - This` `folder, subfolders and files`, `CREATOR OWNER - Full control - Subfolders` `and files only`, `ALL APPLICATION PACKAGES - Read & execute - This` `folder, subfolders, and files`, and `ALL RESTRICTED APPLICATION PACKAGES -` `Read & execute - This folder, subfolders, and files`

#### Default Value

`TrustedInstaller - Full control - This folder and subfolders`, `SYSTEM -` `Modify - This folder only`, `SYSTEM - Full control - Subfolders and files` `only`, `Administrators - Modify - This folder only`, `Administrators - Full` `control - Subfolders and files only`, `Users - Read & execute - This` `folder, subfolders and files`, `CREATOR OWNER - Full control - Subfolders` `and files only`, `ALL APPLICATION PACKAGES - Read & execute - This` `folder, subfolders, and files`, and `ALL RESTRICTED APPLICATION PACKAGES -` `Read & execute - This folder, subfolders, and files`

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205735
Rule ID:  SV-205735r958702_rule
STIG ID:  WN19-00-000150
Severity: CAT II
```

<a id="rec-20-48"></a>

### 20.48 Ensure 'Permissions for the Application Event Log must prevent access by non-privileged accounts' (Manual)

*PDF pages 1270-1271*

> **Derived for automation** (not CIS text): Permissions for the Application Event Log must prevent access by non-privileged accounts = Eventlog - Full Control, SYSTEM - Full Control, and Administrators -Full Control; STIG WN19-AU-000030

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting restricts permissions to the Application Event Log for all non-privileged users.

The STIG recommended state for this setting is: `Eventlog - Full Control`, `SYSTEM`

`- Full Control`, and `Administrators -Full Control`.

#### Rationale

Restricting permissions on the Application Event Log will prevent non-privileged users from viewing and deleting the log. Preserving an audit trail of system activity can help identify possible compromises, detect attacks, and troubleshoot system performance and configuration errors.

#### Impact

Non-privileged accounts will not be able to view or delete the Application Event Log.

#### Audit

Navigate to the path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration, set the NTFS permissions on the file below to `Eventlog - Full Control`, `SYSTEM - Full Control`, and `Administrators`

`- Full Control`:

```
%SystemRoot%\ System32\winevt\Logs\Application.evtx
```

**Note:** If the location of the event logs has been changed, when adding permissions, the event log user, `Eventlog` must be entered as `NT Service\Eventlog`.

#### Default Value

`Eventlog - Full Control`; `SYSTEM - Full Control`; and `Administrators - Full` `Control`:

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205640
Rule ID:  SV-205640r958434_rule
STIG ID:  WN19-AU-000030
Severity: CAT II
```

<a id="rec-20-49"></a>

### 20.49 Ensure 'Permissions for the Security Event Log must prevent access by non-privileged accounts' (Manual)

*PDF pages 1272-1273*

> **Derived for automation** (not CIS text): Permissions for the Security Event Log must prevent access by non-privileged accounts = Eventlog - Full Control, SYSTEM - Full Control, and Administrators - Full Control; STIG WN19-AU-000040

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This setting restricts permissions to the Security Event Log for all non-privileged users.

The STIG recommended state for this setting is: `Eventlog - Full Control`, `SYSTEM`

`- Full Control`, and `Administrators - Full Control`.

#### Rationale

Restricting permissions on the Security Event Log will prevent non-privileged users from viewing and deleting the log. Preserving an audit trail of system activity can help identify possible compromises, detect attacks, and troubleshoot system performance and configuration errors.

#### Impact

Non-privileged accounts will not be able to view or delete the Security Event Log.

#### Audit

Navigate to the path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration, set the NTFS permissions on the file below to `Eventlog - Full Control`, `SYSTEM - Full Control`, and `Administrators`

`- Full Control`:

```
%SystemRoot%\ System32\winevt\Logs\Security.evtx
```

**Note:** If the location of the event logs has been changed, when adding permissions, the event log user, `Eventlog` must be entered as `NT Service\Eventlog`.

#### Default Value

`Eventlog - Full Control`; `SYSTEM - Full Control`; and `Administrators - Full` `Control`

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205641
Rule ID:  SV-205641r958434_rule
STIG ID:  WN19-AU-000040
Severity: CAT II
```

<a id="rec-20-50"></a>

### 20.50 Ensure 'Permissions for the System Event Log must prevent access by non-privileged accounts' (Manual)

*PDF pages 1274-1275*

> **Derived for automation** (not CIS text): Permissions for the System Event Log must prevent access by non-privileged accounts = Eventlog - Full Control, SYSTEM - Full Control, and Administrators - Full Control; STIG WN19-AU-000050

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This setting restricts permissions to the System Event Log for all non-privileged users.

The STIG recommended state for this setting is: `Eventlog - Full Control`, `SYSTEM`

`- Full Control`, and `Administrators - Full Control`.

#### Rationale

Restricting permissions on the System Event Log will prevent non-privileged users from viewing and deleting the log. Preserving an audit trail of system activity can help identify possible compromises, detect attacks, and troubleshoot system performance and configuration errors.

#### Impact

Non-privileged accounts will not be able to view or delete the System Event Log.

#### Audit

Navigate to the path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration, set the NTFS permissions on the file below to `Eventlog - Full Control`, `SYSTEM - Full Control`, and `Administrators`

`- Full Control`:

```
%SystemRoot%\ System32\winevt\Logs\System.evtx
```

**Note:** If the location of the event logs has been changed, when adding permissions, the event log user, `Eventlog` must be entered as `NT Service\Eventlog`.

#### Default Value

`Eventlog - Full Control`; `SYSTEM - Full Control`; and `Administrators - Full` `Control`.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205642
Rule ID:  SV-205642r958434_rule
STIG ID:  WN19-AU-000050
Severity: CAT II
```

<a id="rec-20-51"></a>

### 20.51 Ensure 'Permissions for the system drive root directory must conform to minimum requirements' (Manual)

*PDF pages 1276-1279*

> **Derived for automation** (not CIS text): Permissions for the system drive root directory must conform to minimum requirements =; STIG WN19-00-000140

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that the permissions for the system drive root directory (usually C:) conform to minimum requirements.

The recommended STIG state for this setting is: `SYSTEM - Full control - This` `folder, subfolders, and files`, `Administrators - Full control - This` `folder, subfolders, and files`, `Users - Read & execute - This folder,` `subfolders, and files`, `Users - Create folders/append data - This folder` `and subfolders`, `Users - Create files/write data - Subfolders only`, and `CREATOR OWNER - Full Control - Subfolders and files only`

#### Rationale

Changing the system's file and directory permissions allows the possibility of unauthorized and anonymous modification to the operating system and installed applications.

#### Impact

Non-privileged groups such as Users or Authenticated Users must not have greater than "Read & execute" permissions except where noted as defaults. Individual accounts must not be used to assign permissions.

#### Audit

Verify that the system drive's root directory conform to minimum requirements:

**Viewing in File Explorer:**

- View the Properties of the system drive's root directory (usually C:)

- Select the Security tab

- Select the Advanced button

Default permissions: C:\ Type - "Allow" for all Inherited from - "None" for all Principal - Access - Applies to `SYSTEM - Full control - This folder,` `subfolders, and files`, `Administrators - Full control - This folder,` `subfolders, and files`, `Users - Read & execute - This folder,` `subfolders, and files`, `Users - Create folders/append data - This folder` `and subfolders`, `Users - Create files/write data - Subfolders only`, and `CREATOR OWNER - Full Control - Subfolders and files only`

**Note:** The default permissions are adequate when recommendation 2.3.10.5 Ensure 'Network access: Let Everyone permissions apply to anonymous users' is set to 'Disabled' is applied. (WN19-SO-000240).

OR

**Verify with icacls:**

- Open Command Prompt as Administrator (Run as Admin)

- Type icacls followed by the directory: `o` icacls c:\

The following results should be displayed: c:\ `NT AUTHORITY\SYSTEM:(OI)(CI)(F)`, `BUILTIN\Administrators:(OI)(CI)(F)`, `BUILTIN\Users:(OI)(CI)(RX)`, `BUILTIN\Users:(CI)(AD)`, `BUILTIN\Users:(CI)(IO)(WD)`, and `CREATOR OWNER:(OI)(CI)(IO)(F)` Successfully processed 1 files; Failed processing 0 files

#### Remediation

Maintain the default permissions for the system drive's root directory and configure 2.3.10.5 Ensure 'Network access: Let Everyone permissions apply to anonymous users' is set to 'Disabled' (WN19-SO-000240).

**Changing in File Explorer:**

- View the Properties of the system drive's root directory (usually C:)

- Select the Security tab

- Select the Advanced button

Change the permissions to match the default. Default permissions: C:

Type - "Allow" for all Inherited from - "None" for all Principal - Access - Applies to `SYSTEM - Full control - This folder,` `subfolders, and files`, `Administrators - Full control - This folder,` `subfolders, and files`, `Users - Read & execute - This folder,` `subfolders, and files`, `Users - Create folders/append data - This folder` `and subfolders`, `Users - Create files/write data - Subfolders only`, and `CREATOR OWNER - Full Control - Subfolders and files only`

#### Default Value

Type - "Allow" for all

Inherited from - "None" for all

Principal - Access - Applies to `SYSTEM - Full control - This folder,` `subfolders, and files`, `Administrators - Full control - This folder,` `subfolders, and files`, `Users - Read & execute - This folder,` `subfolders, and files`, `Users - Create folders/append data - This folder` `and subfolders`, `Users - Create files/write data - Subfolders only`, and `CREATOR OWNER - Full Control - Subfolders and files only`

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205734
Rule ID:  SV-205734r958702_rule
STIG ID:  WN19-00-000140
Severity: CAT II
```

<a id="rec-20-52"></a>

### 20.52 Ensure 'Permissions for the Windows installation directory conform to minimum requirements' (Manual)

*PDF pages 1280-1284*

> **Derived for automation** (not CIS text): Permissions for the Windows installation directory conform to minimum requirements =; STIG WN19-00-000160

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures permissions for the Windows installation directory conform to minimum requirements.

The recommended STIG state for this setting is: `TrustedInstaller - Full control`

`- This folder and subfolders`, `SYSTEM - Modify - This folder only`, `SYSTEM`

`- Full control - Subfolders and files only`, `Administrators - Modify -` `This folder only`, `Administrators - Full control - Subfolders and files` `only`, `Users - Read & execute - This folder, subfolders, and files`, `CREATOR OWNER - Full control - Subfolders and files only`, `ALL` `APPLICATION PACKAGES - Read & execute - This folder, subfolders, and` `files`, and `ALL RESTRICTED APPLICATION PACKAGES - Read & execute - This` `folder, subfolders, and files`

#### Rationale

Changing the system's file and directory permissions allows the possibility of unauthorized and anonymous modification to the operating system and installed applications.

#### Impact

Non-privileged groups such as Users or Authenticated Users must not have greater than "Read & execute" permissions except where noted as defaults. Individual accounts must not be used to assign permissions.

#### Audit

Verify that the Windows installation directory conform to minimum requirements:

**Viewing in File Explorer:**

- For each folder, view the Properties

- Select the Security tab

- Select the Advanced button

Default permissions: \Windows Type - "Allow" for all Inherited from - "None" for all Principal - Access - Applies to `TrustedInstaller - Full control - This folder and subfolders`, `SYSTEM -` `Modify - This folder only`, `SYSTEM - Full control - Subfolders and files` `only`, `Administrators - Modify - This folder only`, `Administrators - Full` `control - Subfolders and files only`, `Users - Read & execute - This` `folder, subfolders, and files`, `CREATOR OWNER - Full control -` `Subfolders and files only`, `ALL APPLICATION PACKAGES - Read & execute -` `This folder, subfolders, and files`, and `ALL RESTRICTED APPLICATION` `PACKAGES - Read & execute - This folder, subfolders, and files`

**Note:** Review the permissions for the Windows installation directory (usually C:\Windows). Non-privileged groups such as Users or Authenticated Users must not have greater than "Read & execute" permissions. Individual accounts must not be used to assign permissions.

**Note #2:** The default permissions are adequate when recommendation 2.3.10.5 Ensure 'Network access: Let Everyone permissions apply to anonymous users' is set to 'Disabled' is applied. (WN19-SO-000240).

OR

**Verify with icacls:**

- Open the Command Prompt as Administrator (Run as Admin)

- Type icacls followed by the directory: `o` icacls c:\windows The following results should be displayed: c:\windows `NT SERVICE\TrustedInstaller:(F)`, `NT` `SERVICE\TrustedInstaller:(CI)(IO)(F)`, `NT AUTHORITY\SYSTEM:(M)`, `NT` `AUTHORITY\SYSTEM:(OI)(CI)(IO)(F)`, `BUILTIN\Administrators:(M)`, `BUILTIN\Administrators:(OI)(CI)(IO)(F)`, `BUILTIN\Users:(RX)`, `BUILTIN\Users:(OI)(CI)(IO)(GR,GE)`, `CREATOR OWNER:(OI)(CI)(IO)(F)`, `APPLICATION PACKAGE AUTHORITY\ALL APPLICATION PACKAGES:(RX)`, `APPLICATION PACKAGE AUTHORITY\ALL APPLICATION` `PACKAGES:(OI)(CI)(IO)(GR,GE)`, `APPLICATION PACKAGE AUTHORITY\ALL` `RESTRICTED APPLICATION PACKAGES:(RX)`, and `APPLICATION PACKAGE` `AUTHORITY\ALL RESTRICTED APPLICATION PACKAGES:(OI)(CI)(IO)(GR,GE)`

Successfully processed 1 files; Failed processing 0 files

#### Remediation

Maintain the default permissions for the Windows installation directory and configure 2.3.10.5 Ensure 'Network access: Let Everyone permissions apply to anonymous users' is set to 'Disabled' (WN19-SO-000240).

- View the Properties of the Windows installation directory

- Select the Security tab

- Select the Advanced button

Change the permissions to match the default. Default permissions: \Windows Type - "Allow" for all Inherited from - "None" for all Principal - Access - Applies to `TrustedInstaller - Full control - This folder and subfolders`, `SYSTEM -` `Modify - This folder only`, `SYSTEM - Full control - Subfolders and files` `only`, `Administrators - Modify - This folder only`, `Administrators - Full` `control - Subfolders and files only`, `Users - Read & execute - This` `folder, subfolders, and files`, `CREATOR OWNER - Full control -` `Subfolders and files only`, `ALL APPLICATION PACKAGES - Read & execute -` `This folder, subfolders, and files`, and `ALL RESTRICTED APPLICATION` `PACKAGES - Read & execute - This folder, subfolders, and files`

#### Default Value

`TrustedInstaller - Full control - This folder and subfolders`, `SYSTEM -` `Modify - This folder only`, `SYSTEM - Full control - Subfolders and files` `only`, `Administrators - Modify - This folder only`, `Administrators - Full` `control - Subfolders and files only`, `Users - Read & execute - This` `folder, subfolders, and files`, `CREATOR OWNER - Full control -` `Subfolders and files only`, `ALL APPLICATION PACKAGES - Read & execute -` `This folder, subfolders, and files`, and `ALL RESTRICTED APPLICATION` `PACKAGES - Read & execute - This folder, subfolders, and files`

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205736
Rule ID:  SV-205736r1016383_rule
STIG ID:  WN19-00-000160
Severity: CAT II
```

<a id="rec-20-53"></a>

### 20.53 Ensure 'Permissions on Active Directory data files only allow System and Administrator access' (STIG DC only) (Manual)

*PDF pages 1285-1286*

> **Derived for automation** (not CIS text): Permissions on Active Directory data files only allow System and Administrator access =; HKLM\SYSTEM\CurrentControlSet\Services\NTDS\Parameters; STIG WN19-DC-000070

#### Profile Applicability

- STIG Domain Controller

#### Description

This policy setting ensures that permissions on Active Directory data files only allow System and Administrator access.

#### Rationale

Improper access permissions for directory data-related files could allow unauthorized users to read, modify, or delete directory data or audit trails.

#### Impact

Users that do not have Administrator access will not be able to read, modify, or delete directory data or audit trails.

#### Audit

Navigate to the following registry key and note the directory locations in the values for Database log files path and DSA Database file file.

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Parameters
```

By default the location will be \Windows\NTDS. If the locations are different, the following will need to be run for each location.

- Open the Command Prompt (Run as Administrator)_

- Navigate to the NTDS directory (typically \Windows\NTDS by default)

- Type icacls .

If the permissions on each file are not as restrictive as the following it is not in compliance with this recommendation: `NT AUTHORITY\SYSTEM:(I)(F)` `BUILTIN\Administrators:(I)(F)` (I) - permission inherited from parent container (F) - full access

#### Remediation

Change the permissions on the NTDS database and log files to the following: `NT AUTHORITY\SYSTEM:(I)(F)` `BUILTIN\Administrators:(I)(F)` (I) - permission inherited from parent container (F) - full access

#### Default Value

\Windows\NTDS

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205739
Rule ID:  SV-205739r958726_rule
STIG ID:  WN19-DC-000070
Severity: CAT I
```

<a id="rec-20-54"></a>

### 20.54 Ensure 'PKI certificates associated with user accounts must be issued by a DoD PKI or an approved External Certificate Authority (ECA)' (STIG DC only) (Manual)

*PDF pages 1287-1288*

> **Derived for automation** (not CIS text): PKI certificates associated with user accounts must be issued by a DoD PKI or an approved External Certificate Authority (ECA) =; STIG WN19-DC-000300

#### Profile Applicability

- STIG Domain Controller

#### Description

This policy setting ensures that Public Key Infrastructure (PKI) certificates associated with user accounts are issued by DoD PKI or an approved External Certificate Authority (ECA).

#### Rationale

Without proper issuance, certificates issued by an unauthorized Certificate Authority (CA) have limited value in authentication functions.

#### Impact

None

#### Audit

Verify that the PKI certificates associated with user accounts are issued by a DoD PKI or an approved External Certificate Authority (ECA):

- Open PowerShell

- Type Get-ADUser -Filter * | FT Name, UserPrincipalName, Enabled

If the User Principal Name (UPN) is not in the format of an individual's identifier for the certificate type and for the appropriate domain suffix, then this recommendation is not in compliance.

**Note:** Exclude disabled accounts (ex., DefaultAccount, Guest, and accounts).

**Note #2:** For standard NIPRNet certificates, the individual's identifier is in the format of an Electronic Data Interchange - Personnel Identifier (EDI-PI).

**Note #3:** Alternative Tokens and other certificates may use a different UPN format than the EDI-PI which vary by organization.

#### Remediation

Map the user account to PKI certificates using the appropriate User Principal Name (UPN) for the network. See PKE documentation for details.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205647
Rule ID:  SV-205647r958448_rule
STIG ID:  WN19-DC-000300
Severity: CAT I
```

<a id="rec-20-55"></a>

### 20.55 Ensure 'Protection methods such as TLS, encrypted VPN's, or IPsec must be implemented if the data owner has a strict requirement for ensuring data integrity and confidentiality is maintained at every step of the data transfer and handling process' (Manual)

*PDF pages 1289-1290*

> **Derived for automation** (not CIS text): Protection methods such as TLS, encrypted VPN's, or IPsec must be implemented if the data owner has a strict requirement for ensuring data integrity and confidentiality is maintained at every step of the data transfer and handling process =; STIG WN19-00-000260

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that protection methods such as TLS, encrypted VPNs, or IPsec are used if the data owner has a strict requirement for ensuring data integrity and confidentiality is maintained at every step of the data transfer and handling process.

#### Rationale

Information can be either unintentionally or maliciously disclosed or modified during preparation for transmission, for example, during aggregation, at protocol transformation points, and during packing/unpacking. These unauthorized disclosures or modifications compromise the confidentiality or integrity of the information.

Ensuring the confidentiality of transmitted information requires the operating system to take measures in preparing information for transmission. This can be accomplished via access control and encryption.

Use of this requirement will be limited to situations where the data owner has a strict requirement for ensuring data integrity and confidentiality is maintained at every step of the data transfer and handling process. When transmitting data, operating systems need to support transmission protection mechanisms such as TLS, encrypted VPNs, or IPsec.

#### Impact

Data integrity and confidentiality will need to be maintained at every step of the data transfer and handling process.

#### Audit

If the data owner has a strict requirement for ensuring data integrity and confidentiality is maintained at every step of the data transfer and handling process, verify protection methods such as TLS, encrypted VPNs, or IPsec have been implemented.

#### Remediation

Configure protection methods such as TLS, encrypted VPNs, or IPsec when the data owner has a strict requirement for ensuring data integrity and confidentiality is maintained at every step of the data transfer and handling process.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v8 | 3.11 Encrypt Sensitive Data at Rest<br>Encrypt sensitive data at rest on servers, applications, and databases containing sensitive data. Storage-layer encryption, also known as server-side encryption, meets the minimum requirement of this Safeguard. Additional encryption methods may include application-layer encryption, also known as client-side encryption, where access to the data storage device(s) does not permit access to the plain-text data. |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |
| v7 | 14.8 Encrypt Sensitive Information at Rest<br>Encrypt all sensitive information at rest using a tool that requires a secondary authentication mechanism not integrated into the operating system, in order to access the information. |  |  | ● |
| v7 | 17.7 Train Workforce on Sensitive Data Handling<br>Train workforce on how to identify and properly store, transfer, archive and destroy sensitive information. | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205829
Rule ID:  SV-205829r958912_rule
STIG ID:  WN19-00-000260
Severity: CAT II
```

<a id="rec-20-56"></a>

### 20.56 Ensure 'Separate NSA-approved (Type 1) cryptography is used' (STIG DC only) (Manual)

*PDF pages 1291-1292*

> **Derived for automation** (not CIS text): Separate NSA-approved (Type 1) cryptography is used =; STIG WN19-DC-000140

#### Profile Applicability

- STIG Domain Controller

#### Description

This policy setting ensures that separate NSA-approved (Type 1) cryptography is used to protect the directory data in transit for directory service implementations at a classified confidentiality level when replication data traverses a network cleared to a lower level than the data.

#### Rationale

Directory data that is not appropriately encrypted is subject to compromise. Commercial-grade encryption does not provide adequate protection when the classification level of directory data in transit is higher than the level of the network.

#### Impact

NSA approved cryptography and cryptographic equipment will be needed to comply with this recommendation.

#### Audit

To ensure that separate NSA-approved (Type 1) cryptography is used, perform the following:

- Review the organization network diagram(s) or documentation to determine the level of classification for the network(s) over which replication data is transmitted.

- Determine the classification level of the Windows domain controller.

If the classification level of the Windows domain controller is higher than the level of the networks, review the organization network diagram(s) and directory implementation documentation to determine if NSA-approved encryption is used to protect the replication network traffic. If the classification level of the Windows domain controller is higher than the level of the network traversed and NSA-approved encryption is not used, this is not in compliance.

#### Remediation

Configure a NSA-approved (Type 1) cryptography to protect the directory data in transit for directory service implementations at a classified confidentiality level that transfer replication data through a network cleared to a lower level than the data.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205818
Rule ID:  SV-205818r987791_rule
STIG ID:  WN19-DC-000140
Severity: CAT II
```

<a id="rec-20-57"></a>

### 20.57 Ensure 'Server Message Block (SMB) v1 protocol must not be installed' (Manual)

*PDF pages 1293-1295*

> **Derived for automation** (not CIS text): Server Message Block (SMB) v1 protocol must not be installed = Not installed; STIG WN19-00-000380

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that Server Message Block (SMB) v1 protocol NOT installed on the system. SMBv1 is a legacy version of the Server Message Block protocol Windows uses for file sharing on a local network.

The STIG recommended state for this setting is: `Not installed`

#### Rationale

SMBv1 is a legacy protocol that uses the MD5 algorithm as part of SMB. MD5 is known to be vulnerable to a number of attacks such as collision and preimage attacks and is not FIPS compliant.

#### Impact

Disabling SMBv1 without thoroughly testing for SMBv1 traffic in your environment can have unintended consequences, up to and including a complete suspension of all network services, denied access to all resources, and remote authentication failures (like LDAP).

#### Audit

Navigate to the path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To uninstall the SMBv1 protocol:

- Start Server Manager

- Select the server with the role

- Scroll down to ROLES AND FEATURES in the right pane

- Select Remove Roles and Features from the drop-down TASKS list

- Select the appropriate server on the Server Selection page and click Next

- Deselect SMB 1.0/CIFS File Sharing Support on the Features page

- Click next and Remove as prompted (if installed).

OR

- Open Windows PowerShell with elevated privileges (run as administrator)

- Type Uninstall-WindowsFeature -Name FS-SMB1 -Restart (Omit the Restart parameter if an immediate restart of the system cannot be done.)

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |
| v7 | 14.3 Disable Workstation to Workstation Communication<br>Disable all workstation to workstation communication to limit an attacker's ability to move laterally and compromise neighboring systems, through technologies such as Private VLANs or microsegmentation. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205682
Rule ID:  SV-205682r958478_rule
STIG ID:  WN19-00-000380
Severity: CAT II
```

<a id="rec-20-58"></a>

### 20.58 Ensure 'Shared user accounts do not exist' (Manual)

*PDF pages 1296-1297*

> **Derived for automation** (not CIS text): Shared user accounts do not exist =; STIG WN19-00-000070

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that shared user accounts do not exist.

**Note:** Shared accounts, such as required by an application, may be approved by the organization. This must be documented with the ISSO. Documentation must include the reason for the account, who has access to the account, and how the risk of using the shared account is mitigated to include monitoring account activity.

#### Rationale

Shared accounts (accounts where two or more people log on with the same user identification) do not provide adequate identification and authentication. There is no way to provide for nonrepudiation or individual accountability for system access and resource usage.

#### Impact

Shared users accounts will not be permitted within the organization.

#### Audit

Determine whether any shared accounts exist.

#### Remediation

Remove unapproved shared accounts from the system.

**Note:** Shared accounts, such as required by an application, may be approved by the organization. This must be documented with the ISSO. Documentation must include the reason for the account, who has access to the account, and how the risk of using the shared account is mitigated to include monitoring account activity.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205699
Rule ID:  SV-205699r958482_rule
STIG ID:  WN19-00-000070
Severity: CAT II
```

<a id="rec-20-59"></a>

### 20.59 Ensure 'Software certificate installation files must be removed' (Manual)

*PDF pages 1298-1299*

> **Derived for automation** (not CIS text): Software certificate installation files must be removed = Remove all .p12 and .pfx files; STIG WN19-00-000240

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that unauthorized certificate installation files (*.p12 and .pfx) are not installed on the system. _.p12 and *.pfx_ files are a binary format used for storing the server certificate, any intermediate certificates, and the private key into a single encryptable file.

The STIG recommended state for this setting is: Remove all `*.p12` and `*.pfx` files.

**Note:** This does not apply to server-based applications that have a requirement for .p12 certificate files or Adobe PreFlight certificate files.

#### Rationale

Use of software certificates and their accompanying installation files for end users to access resources is less secure than the use of hardware-based certificates.

#### Impact

*.p12 and *.pfx will not be allowed on the system.

**Note:** This does not apply to server-based applications that have a requirement for .p12 certificate files or Adobe PreFlight certificate files. Some applications create files with extensions of .p12 that are not certificate installation files. Removal of non-certificate installation files from systems is not required. These must be documented with the ISSO.

#### Audit

Navigate to the path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

Remove any certificate installation files `*.p12` and `*.pfx` found on a system.

**Note:** The Certificate Store can be loaded by executing the Microsoft Management Console (MMC) and loading the Certificates snap-in.

**Note #2:** This does not apply to server-based applications that have a requirement for .p12 certificate files or Adobe PreFlight certificate files. Some applications create files with extensions of .p12 that are not certificate installation files. Removal of non-certificate installation files from systems is not required. These must be documented with the ISSO.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205852
Rule ID:  SV-205852r991589_rule
STIG ID:  WN19-00-000240
Severity: CAT II
```

<a id="rec-20-60"></a>

### 20.60 Ensure 'System files must be monitored for unauthorized changes' (Manual)

*PDF pages 1300-1301*

> **Derived for automation** (not CIS text): System files must be monitored for unauthorized changes =; STIG WN19-00-000220

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that system files are monitored for unauthorized changes.

#### Rationale

Monitoring system files for changes against a baseline on a regular basis may help detect the possible introduction of malicious code on a system.

#### Impact

Monitoring system files for changes against a baseline on a regular basis will be required.

#### Audit

Verify that the system is monitored for unauthorized changes to system files (e.g., *.exe, *.bat, *.com, *.cmd, and *.dll) against a baseline on a weekly basis.

**Note:** A properly configured and approved DoD HBSS solution that supports a File Integrity Monitor (FIM) module will meet the requirement for file integrity checking.

#### Remediation

Monitor the system for unauthorized changes to system files (e.g., *.exe, *.bat, *.com, *.cmd, and *.dll) against a baseline on a weekly basis. This can be done with the use of various monitoring tools including the approved DoD HBSS solution that supports a File Integrity Monitor (FIM) module.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205803
Rule ID:  SV-205803r958794_rule
STIG ID:  WN19-00-000220
Severity: CAT II
```

<a id="rec-20-61"></a>

### 20.61 Ensure 'Systems requiring data at rest protections must employ cryptographic mechanisms to prevent unauthorized disclosure and modification of the information at rest' (Manual)

*PDF pages 1302-1303*

> **Derived for automation** (not CIS text): Systems requiring data at rest protections must employ cryptographic mechanisms to prevent unauthorized disclosure and modification of the information at rest =; STIG WN19-00-000250

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that systems requiring data at rest protections must employ cryptographic mechanisms to prevent unauthorized disclosure and modification of the information at rest.

#### Rationale

Encrypting data at rest protects the organization from the physical theft of the file system storage devices. It can also protect the organization from unauthorized access to computer data.

#### Impact

Selection of a cryptographic mechanism is based on the need to protect the integrity of organizational information. The strength of the mechanism is commensurate with the security category and/or classification of the information. Organizations have the flexibility to either encrypt all information on storage devices (i.e., full disk encryption) or encrypt specific data structures (e.g., files, records, or fields).

#### Audit

Verify systems that require additional protections due to factors such as inadequate physical protection or sensitivity of the data employ encryption to protect the confidentiality and integrity of all information at rest.

#### Remediation

Configure systems that require additional protections due to factors such as inadequate physical protection or sensitivity of the data to employ encryption to protect the confidentiality and integrity of all information at rest.

**Note:** This requirement addresses protection of user-generated data as well as operating system-specific configuration data. Organizations may choose to employ different mechanisms to achieve confidentiality and integrity protections, as appropriate, in accordance with the security category and/or classification of the information.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.11 Encrypt Sensitive Data at Rest<br>Encrypt sensitive data at rest on servers, applications, and databases containing sensitive data. Storage-layer encryption, also known as server-side encryption, meets the minimum requirement of this Safeguard. Additional encryption methods may include application-layer encryption, also known as client-side encryption, where access to the data storage device(s) does not permit access to the plain-text data. |  | ● | ● |
| v7 | 14.8 Encrypt Sensitive Information at Rest<br>Encrypt all sensitive information at rest using a tool that requires a secondary authentication mechanism not integrated into the operating system, in order to access the information. |  |  | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205727
Rule ID:  SV-205727r958552_rule
STIG ID:  WN19-00-000250
Severity: CAT I
```

<a id="rec-20-62"></a>

### 20.62 Ensure 'Telnet Client is not installed' (Manual)

*PDF pages 1304-1305*

> **Derived for automation** (not CIS text): Telnet Client is not installed = Not Installed; STIG WN19-00-000360

#### Profile Applicability

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting enables a remote user to log on to this computer and run programs, and supports various TCP/IP Telnet clients, including UNIX-based and Windows-based computers.

The STIG recommended state for this setting is: `Not Installed`.

**Note:** This service is not installed by default. It is supplied with Windows, but is installed by enabling an optional Windows feature (_Telnet Client).

#### Rationale

Hosting a Telnet server (especially a non-secure Telnet) from a workstation is an increased security risk, as the attack surface of that workstation is then greatly increased.

**Note:** This security concern applies to any Telnet application installed on a workstation, not just the one supplied with Windows.

#### Impact

Remote user Telnet access will not be available.

#### Audit

To establish the recommended configuration, navigate to the the following and ensure that the Telnet Client feature is `Not installed`:

- Run PowerShell

- Type Get-WindowsFeature | Where Name -eq Telnet-Client If Installed State is `Installed` this is not in compliance with the recommendation.

**Note:** An Installed State of `Available` or `Removed` is in compliance with the recommendation.

**Note #2:** Alternately this Windows Feature can be uninstalled by using Roles and Features in Server Manager.

#### Remediation

To establish the recommended configuration, navigate to the the following and `Uninstall` the Telnet Client feature:

To Uninstall the Telnet Client feature:

- Start Server Manager

- Select the server with the role

- Scroll down to ROLES AND FEATURES in the right pane

- Select Remove Roles and Features from the drop-down TASKS list

- Select the appropriate server on the Server Selection page and click Next

- Deselect Telnet Client on the Features page

- Click Next and Remove as prompted (if installed).

#### Default Value

Not installed

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205698
Rule ID:  SV-205698r958480_rule
STIG ID:  WN19-00-000360
Severity: CAT II
```

<a id="rec-20-63"></a>

### 20.63 Ensure 'Temporary user accounts must be automatically removed or disabled after 72 hours' (Manual)

*PDF pages 1306-1308*

> **Derived for automation** (not CIS text): Temporary user accounts must be automatically removed or disabled after 72 hours =; STIG WN19-00-000300

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that temporary user accounts are automatically removed or disabled after the crisis is resolved or within 72 hours of the crisis.

Temporary accounts are established as part of normal account activation procedures when there is a need for short-term accounts without the demand for immediacy in account activation.

#### Rationale

If temporary user accounts remain active when no longer needed or for an excessive period, these accounts may be used to gain unauthorized access. To mitigate this risk, automated termination of all temporary accounts must be set upon account creation.

To address access requirements, many operating systems may be integrated with enterprise-level authentication/access mechanisms that meet or exceed access control policy requirements.

#### Impact

If temporary accounts are used, the operating system must be configured to automatically terminate these types of accounts after a DoD-defined time period of 72 hours.

#### Audit

Verify if temporary user accounts are used and identify any that exist:

**Domain Controller**:

- Open PowerShell

- Type Search-ADAccount -AccountExpiring | FT Name, AccountExpirationDate

If `AccountExpirationDate` has been defined and is not within 72 hours for an emergency administrator account, this is a finding.

**Member servers/Stand-alone systems**:

- Open the Command Prompt

- Type Net user [username] where [username] is the name of the emergency account.

If `Account expires` has been defined and is not within 72 hours for an emergency administrator account, this is a finding.

If temporary user cannot be configured with an expiration date due to an ongoing crisis, the accounts must be disabled or removed when the crisis is resolved. If temporary user accounts have not been configured with an expiration date or have not been disabled or removed following the resolution of a crisis, this is a finding.

#### Remediation

Remove any temporary user accounts after a crisis has been resolved or configure the accounts to automatically expire within 72 hours.

Domain accounts can be configured with an account expiration date, under Account properties.

Local accounts can be configured to expire with the following command:

- Open the Command Prompt

- Type Net user [username] /expires:[mm/dd/yyyy] where username is the name of the temporary user account

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16.8 Disable Any Unassociated Accounts<br>Disable any account that cannot be associated with a business process or business owner. | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205624
Rule ID:  SV-205624r958364_rule
STIG ID:  WN19-00-000300
Severity: CAT II
```

<a id="rec-20-64"></a>

### 20.64 Ensure 'TFTP Client' is 'not installed' (Manual)

*PDF pages 1309-1310*

> **Derived for automation** (not CIS text): TFTP Client = not installed; STIG WN19-00-000370

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This setting provides the transfer of files to and from a remote computer, typically a computer running UNIX, that is running the Trivial File Transfer Protocol (tftp) service or daemon. tftp is typically used by embedded devices or systems that retrieve firmware, configuration information, or a system image during the boot process from a tftp server.

The STIG recommended state for this setting is: `Not installed`

#### Rationale

Unnecessary services increase the attack surface of a system. Some of these services may not support required levels of authentication or encryption or may provide unauthorized access to the system.

#### Impact

Trivial File Transfer Protocol (tftp) features, such as the transferring of files, will not be available to users in your organization.

#### Audit

Navigate to the path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To Uninstall the TFTP Client feature:

- Start "Server Manager"

- Select the server with the role

- Scroll down to "ROLES AND FEATURES" in the right pane

- Select "Remove Roles and Features" from the drop-down "TASKS" list

- Select the appropriate server on the "Server Selection" page and click "Next"

- Deselect "TFTP Client" on the "Features" page

- Click "Next" and "Remove" as prompted (if installed).

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205681
Rule ID:  SV-205681r958478_rule
STIG ID:  WN19-00-000370
Severity: CAT II
```

<a id="rec-20-65"></a>

### 20.65 Ensure 'The system must have the Roles and Features required for it documented' (Manual)

*PDF pages 1311-1312*

> **Derived for automation** (not CIS text): The system must have the Roles and Features required for it documented =; STIG WN19-00-000270

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that Roles and Features required by the system documented.

#### Rationale

Unnecessary Roles and Features increase the attack surface of a system. Limiting roles and features of a system to only those necessary reduces this potential. The standard installation option (previously called Server Core) further reduces this when selected at installation.

#### Impact

Roles and Features must be documented.

#### Audit

Verify that only necessary roles and features are installed on the system.

- Open PowerShell

- Run Get-WindowsFeature

- Review the roles and features with an Install State and determine if they are necessary on the system

**Note:** Required roles and features will vary based on the function of the individual system.

**Note #2:** Roles and features specifically required to be disabled per the STIG are identified in separate requirements.

#### Remediation

Document the roles and features required for the system to operate. Uninstall roles and features that are not required.

#### Default Value

N/A

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205677
Rule ID:  SV-205677r958478_rule
STIG ID:  WN19-00-000270
Severity: CAT II
```

<a id="rec-20-66"></a>

### 20.66 Ensure 'The system uses a host-based intrusion detection or prevention system' (Manual)

*PDF pages 1313-1314*

> **Derived for automation** (not CIS text): The system uses a host-based intrusion detection or prevention system =; STIG WN19-00-000120

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that the operating system (OS) has a host-based intrusion detection (HIDS) or prevention system (HIPS) installed.

#### Rationale

A properly configured Host-based Intrusion Detection System (HIDS) or Host-based Intrusion Prevention System (HIPS) provides another level of defense against unauthorized access to critical servers. With proper configuration and logging enabled, such a system can stop and/or alert for attempts to gain unauthorized access to resources.

#### Impact

A host-based intrusion detection (HIDS) or prevention system (HIPS) must be installed on the system.

#### Audit

Determine whether there is a HIDS or HIPS on each server.

If the HIPS component of HBSS is installed and active on the host and the alerts of blocked activity are being logged and monitored, this meets the requirement. A HIDS device is not required on a system that has the role as the Network Intrusion Device (NID). However, this exception needs to be documented with the ISSO.

#### Remediation

Install a HIDS or HIPS on each server.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 10.6 Centrally Manage Anti-Malware Software<br>Centrally manage anti-malware software. |  | ● | ● |
| v7 | 8.1 Utilize Centrally Managed Anti-malware Software<br>Utilize centrally managed anti-malware software to continuously monitor and defend each of the organization's workstations and servers. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205851
Rule ID:  SV-205851r991589_rule
STIG ID:  WN19-00-000120
Severity: CAT II
```

<a id="rec-20-67"></a>

### 20.67 Ensure 'The system uses an anti-virus program' (Manual)

*PDF pages 1315-1316*

> **Derived for automation** (not CIS text): The system uses an anti-virus program =; STIG WN19-00-000110

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that the system uses an anti-virus program.

#### Rationale

Malicious software can establish a base on individual desktops and servers. Employing an automated mechanism to detect this type of software will aid in elimination of the software from the operating system.

#### Impact

Anti-virus software must be installed on the system and if not configured correctly may prohibit the user of Features and Programs.

#### Audit

Verify an anti-virus solution is installed on the system. The anti-virus solution may be bundled with an approved host-based security solution.

**To verify if Windows Defender is in use:**

- Open PowerShell

- Type get-service | where {$.DisplayName -Like "Defender"} | Select Status,DisplayName_

**To verify if third-party anti-virus is in use or enabled:**

- Open PowerShell

- Type get-service | where {$.DisplayName -Like "mcafee"} | Select Status,DisplayName_, type get-service | where {$.DisplayName -Like "symantec"} | Select Status,DisplayName_

#### Remediation

If no anti-virus software is in use, install Windows Defender or third-party anti-virus.

- Open PowerShell

- Type Install-WindowsFeature -Name Windows-Defender

For third-party anti-virus, install per anti-virus instructions and disable Windows Defender.

- Open PowerShell

- Type Uninstall-WindowsFeature -Name Windows-Defender

#### Default Value

Windows defender - Enabled

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 10.6 Centrally Manage Anti-Malware Software<br>Centrally manage anti-malware software. |  | ● | ● |
| v7 | 8.1 Utilize Centrally Managed Anti-malware Software<br>Utilize centrally managed anti-malware software to continuously monitor and defend each of the organization's workstations and servers. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205850
Rule ID:  SV-205850r991589_rule
STIG ID:  WN19-00-000110
Severity: CAT I
```

<a id="rec-20-68"></a>

### 20.68 Ensure 'Unified Extensible Firmware Interface (UEFI) firmware must be configured and run in UEFI mode, not Legacy BIOS' (Manual)

*PDF pages 1317-1318*

> **Derived for automation** (not CIS text): Unified Extensible Firmware Interface (UEFI) firmware must be configured and run in UEFI mode, not Legacy BIOS = UEFI mode; STIG WN19-00-000460

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that systems have Unified Extensible Firmware Interface (UEFI) firmware and is configured to run in UEFI mode, and not Legacy BIOS mode.

The STIG recommended state for this setting is: `UEFI mode`

#### Rationale

UEFI provides additional security features in comparison to legacy BIOS firmware, including Secure Boot. UEFI is required to support additional security features in Windows, including Virtualization Based Security and Credential Guard.

#### Impact

Systems with UEFI that are operating in Legacy BIOS mode will not support Virtualization Based Security and Credential Guard.

#### Audit

To verify the system firmware is configured to run in UEFI mode, not Legacy BIOS:

- Run System Information

- Go to System Summary

- Ensure BIOS Mode displays UEFI

**Note:** Some older systems may not have UEFI firmware. This is currently a CAT III; it will be raised in severity at a future date when broad support of Windows hardware and firmware requirements are expected to be met. Devices that have UEFI firmware must run in `UEFI` mode.

#### Remediation

To enable UEFI firmware to run in `UEFI` mode, not Legacy BIOS mode.

- Open the PC BIOS menu. This menu can usually be accessed by pressing a key during the bootup sequence, such as F1, F2, F12, or Esc

- OR from Windows, hold the Shift key while selecting Restart. Go to Troubleshoot > Advanced Options: UEFI Firmware Settings

- Find the Boot Device Menu select the command that identifies both the firmware mode and the device

- Select UEFI mode

- Save changes and exit. The PC will reboot

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 10.5 Enable Anti-Exploitation Features<br>Enable anti-exploitation features on enterprise assets and software, where possible, such as Microsoft® Data Execution Prevention (DEP), Windows® Defender Exploit Guard (WDEG), or Apple® System Integrity Protection (SIP) and Gatekeeper™. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205856
Rule ID:  SV-205856r991589_rule
STIG ID:  WN19-00-000460
Severity: CAT III
```

<a id="rec-20-69"></a>

### 20.69 Ensure 'US DoD CCEB Interoperability Root CA cross- certificates' are installed in the 'Untrusted Certificates Store' on unclassified systems (Manual)

*PDF pages 1319-1320*

> **Derived for automation** (not CIS text): US DoD CCEB Interoperability Root CA cross- certificates' are installed in the 'Untrusted Certificates Store = on unclassified systems; STIG WN19-PK-000030

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that the US DoD Combined Communications-Electronics Board (CCEB) Interoperability Root CA cross-certificates are installed in the Untrusted Certificate Store on unclassified systems.

The STIG recommended state for this setting is: `DoD Root CA 3 - US DoD CCEB` `Interoperability Root CA 2 - 9B74964506C7ED9138070D08D5F8B969866560C8` and `DoD Root CA 6 - US DOD CCEB Interoperability Root CA 2 -``D471CA32F7A692CE6CBB6196BD3377FE4DBCD106`.

#### Rationale

If the Interoperability Root CA cross-certificates are not installed in the Untrusted Certificates Store users may experience denial of service when performing certificate-based authentication to DoD websites due to the system chaining to a root other than DoD Root CAs.

**Note:** This requirement only applies to unclassified systems.

#### Impact

N/A

#### Audit

To establish the recommended configuration, navigate to the Untrusted Certificate Store to ensure the following certificates are installed: `DoD Root CA 3 - US DoD CCEB Interoperability Root CA 2 -` `9B74964506C7ED9138070D08D5F8B969866560C8` and `DoD Root CA 6 - US DOD CCEB Interoperability Root CA 2 -``D471CA32F7A692CE6CBB6196BD3377FE4DBCD106`

**Note:** The Certificate Store can be loaded by executing the Microsoft Management Console (MMC) and loading the Certificates snap-in.

#### Remediation

Install the following DoD Root CA certificates in the Untrusted Certificates Store: `DoD Root CA 3 - US DoD CCEB Interoperability Root CA 2 -` `9B74964506C7ED9138070D08D5F8B969866560C8` and `DoD Root CA 6 - US DOD CCEB Interoperability Root CA 2 -``D471CA32F7A692CE6CBB6196BD3377FE4DBCD106`

**Note:** The InstallRoot tool is available on IASE at http://iase.disa.mil/pki-pke/Pages/tools.aspx.

**Note #2:** The Certificate Store can be loaded by executing the Microsoft Management Console (MMC) and loading the Certificates snap-in.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205650
Rule ID:  SV-205650r1028366_rule
STIG ID:  WN19-PK-000030
Severity: CAT II
```

<a id="rec-20-70"></a>

### 20.70 Ensure 'Users with Administrative privileges have separate accounts for administrative duties and normal operational tasks' (Manual)

*PDF pages 1321-1322*

> **Derived for automation** (not CIS text): Users with Administrative privileges have separate accounts for administrative duties and normal operational tasks =; STIG WN19-00-000010

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

This policy setting ensures that users with administrative privileges must have separate accounts for administrative duties and normal user tasks.

#### Rationale

Allowing a user with administrative privileges to perform normal user tasks such as checking email or accessing the Internet is a security risk. If an attacker gains control of administrate privileges, this makes the computer and network vulnerable to malicious software due to having full administrative privileges.

#### Impact

A user with administrative privileges will have two accounts, one for normal user tasks and one for administrative duties.

#### Audit

Ensure each user with administrative privileges has been assigned a unique administrative account separate from their standard user account. This can be achieved by checking the users account in Active Directory Users and Computers.

#### Remediation

If a standard user account is found to have administrative privileges, remove the privileges from the standard user account, and create an administrative account for the user.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts<br>Restrict administrator privileges to dedicated administrator accounts on enterprise assets. Conduct general computing activities, such as internet browsing, email, and productivity suite use, from the user’s primary, non-privileged account. | ● | ● | ● |
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205844
Rule ID:  SV-205844r991589_rule
STIG ID:  WN19-00-000010
Severity: CAT I
```

<a id="rec-20-71"></a>

### 20.71 Ensure 'Windows PowerShell 2.0' is 'not installed' (Manual)

*PDF pages 1323-1324*

> **Derived for automation** (not CIS text): Windows PowerShell 2.0 = not installed; STIG WN19-00-000410

#### Profile Applicability

- STIG Member Server

- STIG Domain Controller

#### Description

Windows PowerShell was designed with purpose of task automation and configuration management.

The STIG recommended state for this setting is: `Not installed`

#### Rationale

Windows PowerShell 2.0 can be used in some scenarios by attackers who want to bypass the script block logging feature that was added in PowerShell 5.0.7.

#### Impact

PowerShell scripts that rely on PowerShell 2.0 will not function in your environment.

#### Audit

Navigate to the path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To Uninstall the Windows PowerShell 2.0 Engine feature:

- Open Server Manager

- Select the server with the role

- Scroll down to ROLES AND FEATURES in the right pane

- Select Remove Roles and Features from the drop-down TASKS list

- Select the appropriate server on the Server Selection page and click next

- Deselect Windows PowerShell 2.0 Engine under Windows PowerShell on the Features page

- Click next and Remove as prompted (if installed)

**Note:** Windows PowerShell 5.0 added advanced logging features that can provide additional detail when malware has been run on a system.

#### Default Value

N/A

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 2.3 Address Unauthorized Software<br>Ensure that unauthorized software is either removed from use on enterprise assets or receives a documented exception. Review monthly, or more frequently. | ● | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2019 Security Technical Implementation Guide: Version 3, Release 2, Benchmark Date: November 15, 2024

Vul ID:   V-205685
Rule ID:  SV-205685r958478_rule
STIG ID:  WN19-00-000410
Severity: CAT II
```
