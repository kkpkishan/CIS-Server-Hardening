# CIS Microsoft Windows Server 2022 STIG Benchmark v1.0.0

[Back to index](../README.md)

## 17 Advanced Audit Policy Configuration

This section contains recommendations for configuring the Windows audit facilities.

## 17.1 Account Logon

This section contains recommendations for configuring the Account Logon audit policy.

<a id="rec-17-1-1"></a>

### 17.1.1 Ensure 'Audit Credential Validation' is set to 'Success and Failure' (Automated)

*PDF pages 444-445*

> **Derived for automation** (not CIS text): Audit Credential Validation = Success and Failure; auditpol Credential Validation; STIG WN22-AU-000070

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This subcategory reports the results of validation tests on credentials submitted for a user account logon request. These events occur on the computer that is authoritative for the credentials. For domain accounts, the Domain Controller is authoritative, whereas for local accounts, the local computer is authoritative. In domain environments, most of the Account Logon events occur in the Security log of the Domain Controllers that are authoritative for the domain accounts. However, these events can occur on other computers in the organization when local accounts are used to log on. Events for this subcategory include:

- 4774: An account was mapped for logon.

- 4775: An account could not be mapped for logon.

- 4776: The Domain Controller attempted to validate the credentials for an account.

- 4777: The Domain Controller failed to validate the credentials for an account.

The recommended state for this setting is: `Success and Failure`.

#### Rationale

Auditing these events may be useful when investigating a security incident.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. OR To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"Credential Validation"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Success and Failure`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\Account Logon\Audit Credential Validation
```

#### Default Value

Success.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |
| v7 | 16.12 Monitor Attempts to Access Deactivated Accounts<br>Monitor attempts to access deactivated accounts through audit logging. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254300 and V-254301
Rule ID:  SV-254300r848716_rule and SV-254301r848719_rule
STIG ID:  WN22-AU-000070 and WN22-AU-000080
Severity: CAT II
```

<a id="rec-17-1-2"></a>

### 17.1.2 Ensure 'Audit Kerberos Authentication Service' is set to 'Success and Failure' (DC Only) (Automated)

*PDF pages 446-447*

> **Derived for automation** (not CIS text): Audit Kerberos Authentication Service = Success and Failure; auditpol Kerberos Authentication Service

#### Profile Applicability

- Level 1 - Domain Controller

#### Description

This subcategory reports the results of events generated after a Kerberos authentication TGT request. Kerberos is a distributed authentication service that allows a client running on behalf of a user to prove its identity to a server without sending data across the network. This helps mitigate an attacker or server from impersonating a user.

- 4768: A Kerberos authentication ticket (TGT) was requested.

- 4771: Kerberos pre-authentication failed.

- 4772: A Kerberos authentication ticket request failed.

The recommended state for this setting is: `Success and Failure`.

#### Rationale

Auditing these events may be useful when investigating a security incident.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"Kerberos Authentication Service"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Success and Failure`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\Account Logon\Audit Kerberos Authentication Service
```

#### Default Value

Success.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-17-1-3"></a>

### 17.1.3 Ensure 'Audit Kerberos Service Ticket Operations' is set to 'Success and Failure' (DC Only) (Automated)

*PDF pages 448-449*

> **Derived for automation** (not CIS text): Audit Kerberos Service Ticket Operations = Success and Failure; auditpol Kerberos Service Ticket Operations

#### Profile Applicability

- Level 1 - Domain Controller

#### Description

This subcategory reports the results of events generated by Kerberos authentication ticket-granting ticket (TGT) requests. Kerberos Service Ticket requests (TGS requests) occur as part of service use and access requests by specific accounts. Auditing these events will record the IP address from which the account requested TGS, when TGS was requested, and which encryption type was used.

- 4769: A Kerberos service ticket was requested.

- 4770: A Kerberos service ticket was renewed.

- 4773: A Kerberos service ticket request failed.

The recommended state for this setting is: `Success and Failure`.

#### Rationale

Auditing these events may be useful when investigating a security incident.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"Kerberos Service Ticket Operations"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Success and Failure`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\Account Logon\Audit Kerberos Service Ticket Operations
```

#### Default Value

Success.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

## 17.2 Account Management

This section contains recommendations for configuring the Account Management audit policy.

<a id="rec-17-2-1"></a>

### 17.2.1 Ensure 'Audit Application Group Management' is set to 'Success and Failure' (Automated)

*PDF pages 451-452*

> **Derived for automation** (not CIS text): Audit Application Group Management = Success and Failure; auditpol Application Group Management

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows you to audit events generated by changes to application groups such as the following:

- Application group is created, changed, or deleted.

- Member is added or removed from an application group.

Application groups are utilized by Windows Authorization Manager, which is a flexible framework created by Microsoft for integrating role-based access control (RBAC) into applications. More information on Windows Authorization Manager is available at MSDN

- Windows Authorization Manager.

The recommended state for this setting is: `Success and Failure`.

#### Rationale

Auditing events in this category may be useful when investigating an incident.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"Application Group Management"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Success and Failure`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\Account Management\Audit Application Group Management
```

#### Default Value

No Auditing.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-17-2-2"></a>

### 17.2.2 Ensure 'Audit Computer Account Management' is set to include 'Success' (DC only) (Automated)

*PDF pages 453-454*

> **Derived for automation** (not CIS text): Audit Computer Account Management' is set to include 'Success = to include: Success; auditpol Computer Account Management; STIG WN22-DC-000230

#### Profile Applicability

- Level 1 - Domain Controller

- STIG Domain Controller

#### Description

This subcategory reports each event of computer account management, such as when a computer account is created, changed, deleted, renamed, disabled, or enabled. Events for this subcategory include:

- 4741: A computer account was created.

- 4742: A computer account was changed.

- 4743: A computer account was deleted.

The recommended state for this setting is to include: `Success`.

#### Rationale

Auditing events in this category may be useful when investigating an incident.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"Computer Account Management"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Success`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\Account Management\Audit Computer Account Management
```

#### Default Value

Success.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254407
Rule ID:  SV-254407r849037_rule
STIG ID:  WN22-DC-000230
Severity: CAT II
```

<a id="rec-17-2-3"></a>

### 17.2.3 Ensure 'Audit Distribution Group Management' is set to include 'Success' (DC only) (Automated)

*PDF pages 455-456*

> **Derived for automation** (not CIS text): Audit Distribution Group Management' is set to include 'Success = to include: Success; auditpol Distribution Group Management

#### Profile Applicability

- Level 1 - Domain Controller

#### Description

This subcategory reports each event of distribution group management, such as when a distribution group is created, changed, or deleted or when a member is added to or removed from a distribution group. If you enable this Audit policy setting, administrators can track events to detect malicious, accidental, and authorized creation of group accounts. Events for this subcategory include:

- 4744: A security-disabled local group was created.

- 4745: A security-disabled local group was changed.

- 4746: A member was added to a security-disabled local group.

- 4747: A member was removed from a security-disabled local group.

- 4748: A security-disabled local group was deleted.

- 4749: A security-disabled global group was created.

- 4750: A security-disabled global group was changed.

- 4751: A member was added to a security-disabled global group.

- 4752: A member was removed from a security-disabled global group.

- 4753: A security-disabled global group was deleted.

- 4759: A security-disabled universal group was created.

- 4760: A security-disabled universal group was changed.

- 4761: A member was added to a security-disabled universal group.

- 4762: A member was removed from a security-disabled universal group.

- 4763: A security-disabled universal group was deleted.

The recommended state for this setting is to include: `Success`.

#### Rationale

Auditing these events may provide an organization with insight when investigating an incident. For example, when a given unauthorized user was added to a sensitive distribution group.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"Distribution Group Management"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Success`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\Account Management\Audit Distribution Group Management
```

#### Default Value

No Auditing.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-17-2-4"></a>

### 17.2.4 Ensure 'Audit Other Account Management Events' is set to include 'Success' (DC only) (Automated)

*PDF pages 457-458*

> **Derived for automation** (not CIS text): Audit Other Account Management Events' is set to include 'Success = to include: Success; auditpol Other Account Management Events

#### Profile Applicability

- Level 1 - Domain Controller

#### Description

This subcategory reports other account management events. Events for this subcategory include:

- 4782: The password hash an account was accessed.

- 4793: The Password Policy Checking API was called.

The recommended state for this setting is to include: `Success`.

#### Rationale

Auditing these events may be useful when investigating a security incident.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"Other Account Management Events"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Success`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\Account Management\Audit Other Account Management Events
```

#### Default Value

No Auditing.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-17-2-5"></a>

### 17.2.5 Ensure 'Audit Other Account Management Events' is set to include 'Success' (STIG only) (Automated)

*PDF pages 459-460*

> **Derived for automation** (not CIS text): Audit Other Account Management Events' is set to include 'Success = to include: Success; STIG WN22-AU-000090

#### Profile Applicability

- STIG Domain Controller

- STIG Member Server

#### Description

This subcategory reports other account management events. Events for this subcategory include:

- 4782: The password hash an account was accessed.

- 4793: The Password Policy Checking API was called.

The recommended state for this setting is to include: `Success`.

**Note:** The CIS recommended state for this setting is: `Success` for Domain Controllers only, which differs from the STIG recommended state of Domain Controllers and Member Servers.

#### Rationale

Auditing these events may be useful when investigating a security incident.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Success`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\Account Management\Audit Other Account Management Events
```

#### Default Value

No Auditing.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254302
Rule ID:  SV-254302r848722_rule
STIG ID:  WN22-AU-000090
Severity: CAT II
```

<a id="rec-17-2-6"></a>

### 17.2.6 Ensure 'Audit Security Group Management' is set to include 'Success' (Automated)

*PDF pages 461-463*

> **Derived for automation** (not CIS text): Audit Security Group Management' is set to include 'Success = to include: Success; auditpol Security Group Management; STIG WN22-AU-000100

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This subcategory reports each event of security group management, such as when a security group is created, changed, or deleted or when a member is added to or removed from a security group. If you enable this Audit policy setting, administrators can track events to detect malicious, accidental, and authorized creation of security group accounts. Events for this subcategory include:

- 4727: A security-enabled global group was created.

- 4728: A member was added to a security-enabled global group.

- 4729: A member was removed from a security-enabled global group.

- 4730: A security-enabled global group was deleted.

- 4731: A security-enabled local group was created.

- 4732: A member was added to a security-enabled local group.

- 4733: A member was removed from a security-enabled local group.

- 4734: A security-enabled local group was deleted.

- 4735: A security-enabled local group was changed.

- 4737: A security-enabled global group was changed.

- 4754: A security-enabled universal group was created.

- 4755: A security-enabled universal group was changed.

- 4756: A member was added to a security-enabled universal group.

- 4757: A member was removed from a security-enabled universal group.

- 4758: A security-enabled universal group was deleted.

- 4764: A group's type was changed.

The recommended state for this setting is to include: `Success`.

#### Rationale

Auditing these events may be useful when investigating a security incident.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"Security Group Management"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Success`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\Account Management\Audit Security Group Management
```

#### Default Value

Success.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |
| v7 | 16.6 Maintain an Inventory of Accounts<br>Maintain an inventory of all accounts organized by authentication system. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254303
Rule ID:  SV-254303r848725_rule
STIG ID:  WN22-AU-000100
Severity: CAT II
```

<a id="rec-17-2-7"></a>

### 17.2.7 Ensure 'Audit User Account Management' is set to 'Success and Failure' (Automated)

*PDF pages 464-466*

> **Derived for automation** (not CIS text): Audit User Account Management = Success and Failure; auditpol User Account Management; STIG WN22-AU-000110

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This subcategory reports each event of user account management, such as when a user account is created, changed, or deleted; a user account is renamed, disabled, or enabled; or a password is set or changed. If you enable this Audit policy setting, administrators can track events to detect malicious, accidental, and authorized creation of user accounts. Events for this subcategory include:

- 4720: A user account was created.

- 4722: A user account was enabled.

- 4723: An attempt was made to change an account's password.

- 4724: An attempt was made to reset an account's password.

- 4725: A user account was disabled.

- 4726: A user account was deleted.

- 4738: A user account was changed.

- 4740: A user account was locked out.

- 4765: SID History was added to an account.

- 4766: An attempt to add SID History to an account failed.

- 4767: A user account was unlocked.

- 4780: The ACL was set on accounts which are members of administrators groups.

- 4781: The name of an account was changed:

- 4794: An attempt was made to set the Directory Services Restore Mode.

- 5376: Credential Manager credentials were backed up.

- 5377: Credential Manager credentials were restored from a backup.

The recommended state for this setting is: `Success and Failure`.

#### Rationale

Auditing these events may be useful when investigating a security incident.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"User Account Management"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Success and Failure`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\Account Management\Audit User Account Management
```

#### Default Value

Success.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254304 and V-254305
Rule ID:  SV-254304r848728_rule and SV-254305r848731_rule
STIG ID:  WN22-AU-000110 and WN22-AU-000120
Severity: CAT II
```

## 17.3 Detailed Tracking

This section contains recommendations for configuring the Detailed Tracking audit policy.

<a id="rec-17-3-1"></a>

### 17.3.1 Ensure 'Audit PNP Activity' is set to include 'Success' (Automated)

*PDF pages 468-469*

> **Derived for automation** (not CIS text): Audit PNP Activity' is set to include 'Success = to include: Success; auditpol PNP Activity; STIG WN22-AU-000130

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting allows you to audit when plug and play detects an external device.

The recommended state for this setting is to include: `Success`.

**Note:** A Windows 10, Server 2016 or newer OS is required to access and set this value in Group Policy.

#### Rationale

Enabling this setting will allow a user to audit events when a device is plugged into a system. This can help alert IT staff if unapproved devices are plugged in.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"PNP Activity"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Success`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\Detailed Tracking\Audit PNP Activity
```

#### Default Value

No Auditing.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254306
Rule ID:  SV-254306r848734_rule
STIG ID:  WN22-AU-000130
Severity: CAT II
```

<a id="rec-17-3-2"></a>

### 17.3.2 Ensure 'Audit Process Creation' is set to include 'Success' (Automated)

*PDF pages 470-471*

> **Derived for automation** (not CIS text): Audit Process Creation' is set to include 'Success = to include: Success; auditpol Process Creation; STIG WN22-AU-000140

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This subcategory reports the creation of a process and the name of the program or user that created it. Events for this subcategory include:

- 4688: A new process has been created.

- 4696: A primary token was assigned to process.

Refer to Microsoft Knowledge Base article 947226: Description of security events in Windows Vista and in Windows Server 2008 for the most recent information about this setting.

The recommended state for this setting is to include: `Success`.

#### Rationale

Auditing these events may be useful when investigating a security incident.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"Process Creation"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Success`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\Detailed Tracking\Audit Process Creation
```

#### Default Value

No Auditing.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254307
Rule ID:  SV-254307r848737_rule
STIG ID:  WN22-AU-000140
Severity: CAT II
```

## 17.4 DS Access

This section contains recommendations for configuring the Directory Services Access audit policy.

<a id="rec-17-4-1"></a>

### 17.4.1 Ensure 'Audit Directory Service Access' is set to include 'Failure' (DC only) (Automated)

*PDF pages 473-474*

> **Derived for automation** (not CIS text): Audit Directory Service Access' is set to include 'Failure = to include: Failure; auditpol Directory Service Access

#### Profile Applicability

- Level 1 - Domain Controller

#### Description

This subcategory reports when an AD DS object is accessed. Only objects with SACLs cause audit events to be generated, and only when they are accessed in a manner that matches their SACL. These events are similar to the directory service access events in previous versions of Windows Server. This subcategory applies only to Domain Controllers. Events for this subcategory include:

- 4662 : An operation was performed on an object.

The recommended state for this setting is to include: `Failure`.

#### Rationale

Auditing these events may be useful when investigating a security incident.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"Directory Service Access"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Failure`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\DS Access\Audit Directory Service Access
```

#### Default Value

Success.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-17-4-2"></a>

### 17.4.2 Ensure 'Audit Directory Service Access' is set to include 'Success and Failure' (STIG DC only) (Automated)

*PDF pages 475-476*

> **Derived for automation** (not CIS text): Audit Directory Service Access' is set to include 'Success and Failure = to include: Success and Failure; STIG WN22-DC-000240

#### Profile Applicability

- STIG Domain Controller

#### Description

This subcategory reports when an AD DS object is accessed. Only objects with SACLs cause audit events to be generated, and only when they are accessed in a manner that matches their SACL. These events are similar to the directory service access events in previous versions of Windows Server. This subcategory applies only to Domain Controllers. Events for this subcategory include:

- 4662 : An operation was performed on an object.

The recommended state for this setting is to include: `Success and Failure`.

**Note:** The CIS recommended state for this setting is: `Failure`, which differs from the STIG recommended state.

#### Rationale

Auditing these events may be useful when investigating a security incident.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Success and Failure`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\DS Access\Audit Directory Service Access
```

#### Default Value

Success.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254408 and V-254409
Rule ID:  SV-254408r849040_rule and SV-254409r849043_rule
STIG ID:  WN22-DC-000240 and WN22-DC-000250
Severity: CAT II
```

<a id="rec-17-4-3"></a>

### 17.4.3 Ensure 'Audit Directory Service Changes' is set to include 'Success' (DC only) (Automated)

*PDF pages 477-478*

> **Derived for automation** (not CIS text): Audit Directory Service Changes' is set to include 'Success = to include: Success; auditpol Directory Service Changes

#### Profile Applicability

- Level 1 - Domain Controller

#### Description

This subcategory reports changes to objects in Active Directory Domain Services (AD DS). The types of changes that are reported are create, modify, move, and undelete operations that are performed on an object. DS Change auditing, where appropriate, indicates the old and new values of the changed properties of the objects that were changed. Only objects with SACLs cause audit events to be generated, and only when they are accessed in a manner that matches their SACL. Some objects and properties do not cause audit events to be generated due to settings on the object class in the schema. This subcategory applies only to Domain Controllers. Events for this subcategory include:

- 5136 : A directory service object was modified.

- 5137 : A directory service object was created.

- 5138 : A directory service object was undeleted.

- 5139 : A directory service object was moved.

The recommended state for this setting is to include: `Success`.

#### Rationale

Auditing these events may be useful when investigating a security incident.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"Directory Service Changes"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Success`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\DS Access\Audit Directory Service Changes
```

#### Default Value

No Auditing.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-17-4-4"></a>

### 17.4.4 Ensure 'Audit Directory Service Changes' is set to include 'Success' (STIG DC only) (Automated)

*PDF pages 479-480*

> **Derived for automation** (not CIS text): Audit Directory Service Changes' is set to include 'Success = to include: Success; auditpol Directory Service Changes; STIG WN22-DC-000260

#### Profile Applicability

- STIG Domain Controller

#### Description

This subcategory reports changes to objects in Active Directory Domain Services (AD DS). The types of changes that are reported are create, modify, move, and undelete operations that are performed on an object. DS Change auditing, where appropriate, indicates the old and new values of the changed properties of the objects that were changed. Only objects with SACLs cause audit events to be generated, and only when they are accessed in a manner that matches their SACL. Some objects and properties do not cause audit events to be generated due to settings on the object class in the schema. This subcategory applies only to Domain Controllers. Events for this subcategory include:

- 5136 : A directory service object was modified.

- 5137 : A directory service object was created.

- 5138 : A directory service object was undeleted.

- 5139 : A directory service object was moved.

The recommended state for this setting is to include: `Success`.

#### Rationale

Auditing these events may be useful when investigating a security incident.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"Directory Service Changes"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Success`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\DS Access\Audit Directory Service Changes
```

#### Default Value

No Auditing.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254410
Rule ID:  SV-254410r849046_rule
STIG ID:  WN22-DC-000260
Severity: CAT II
```

## 17.5 Logon/Logoff

This section contains recommendations for configuring the Logon/Logoff audit policy.

<a id="rec-17-5-1"></a>

### 17.5.1 Ensure 'Audit Account Lockout' is set to include 'Failure' (Automated)

*PDF pages 482-483*

> **Derived for automation** (not CIS text): Audit Account Lockout' is set to include 'Failure = to include: Failure; auditpol Account Lockout; STIG WN22-AU-000160

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This subcategory reports when a user's account is locked out as a result of too many failed logon attempts. Events for this subcategory include:

- 4625: An account failed to log on.

The recommended state for this setting is to include: `Failure`.

#### Rationale

Auditing these events may be useful when investigating a security incident.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"Account Lockout"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Failure`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\Logon/Logoff\Audit Account Lockout
```

#### Default Value

Success.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |
| v7 | 16.6 Maintain an Inventory of Accounts<br>Maintain an inventory of all accounts organized by authentication system. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254309
Rule ID:  SV-254309r848743_rule
STIG ID:  WN22-AU-000160
Severity: CAT II
```

<a id="rec-17-5-2"></a>

### 17.5.2 Ensure 'Audit Group Membership' is set to include 'Success' (Automated)

*PDF pages 484-485*

> **Derived for automation** (not CIS text): Audit Group Membership' is set to include 'Success = to include: Success; auditpol Group Membership; STIG WN22-AU-000170

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy allows you to audit the group membership information in the user’s logon token. Events in this subcategory are generated on the computer on which a logon session is created. For an interactive logon, the security audit event is generated on the computer that the user logged on to. For a network logon, such as accessing a shared folder on the network, the security audit event is generated on the computer hosting the resource.

The recommended state for this setting is to include: `Success`.

**Note:** A Windows 10, Server 2016 or newer OS is required to access and set this value in Group Policy.

#### Rationale

Auditing these events may be useful when investigating a security incident.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"Group Membership"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Success`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\Logon/Logoff\Audit Group Membership
```

#### Default Value

No Auditing.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254310
Rule ID:  SV-254310r848746_rule
STIG ID:  WN22-AU-000170
Severity: CAT II
```

<a id="rec-17-5-3"></a>

### 17.5.3 Ensure 'Audit Logoff' is set to include 'Success' (Automated)

*PDF pages 486-487*

> **Derived for automation** (not CIS text): Audit Logoff' is set to include 'Success = to include: Success; auditpol Logoff; STIG WN22-AU-000180

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This subcategory reports when a user logs off from the system. These events occur on the accessed computer. For interactive logons, the generation of these events occurs on the computer that is logged on to. If a network logon takes place to access a share, these events generate on the computer that hosts the accessed resource. If you configure this setting to No auditing, it is difficult or impossible to determine which user has accessed or attempted to access organization computers. Events for this subcategory include:

- 4634: An account was logged off.

- 4647: User initiated logoff.

The recommended state for this setting is to include: `Success`.

#### Rationale

Auditing these events may be useful when investigating a security incident.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"Logoff"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Success`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\Logon/Logoff\Audit Logoff
```

#### Default Value

Success.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |
| v7 | 16.13 Alert on Account Login Behavior Deviation<br>Alert when users deviate from normal login behavior, such as time-of-day, workstation location and duration. |  |  | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254311
Rule ID:  SV-254311r848749_rule
STIG ID:  WN22-AU-000180
Severity: CAT II
```

<a id="rec-17-5-4"></a>

### 17.5.4 Ensure 'Audit Logon' is set to 'Success and Failure' (Automated)

*PDF pages 488-489*

> **Derived for automation** (not CIS text): Audit Logon = Success and Failure; auditpol Logon; STIG WN22-AU-000190

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This subcategory reports when a user attempts to log on to the system. These events occur on the accessed computer. For interactive logons, the generation of these events occurs on the computer that is logged on to. If a network logon takes place to access a share, these events generate on the computer that hosts the accessed resource. If you configure this setting to No auditing, it is difficult or impossible to determine which user has accessed or attempted to access organization computers. Events for this subcategory include:

- 4624: An account was successfully logged on.

- 4625: An account failed to log on.

- 4648: A logon was attempted using explicit credentials.

- 4675: SIDs were filtered.

The recommended state for this setting is: `Success and Failure`.

#### Rationale

Auditing these events may be useful when investigating a security incident.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"Logon"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Success and Failure`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\Logon/Logoff\Audit Logon
```

#### Default Value

Success and Failure.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |
| v7 | 16.13 Alert on Account Login Behavior Deviation<br>Alert when users deviate from normal login behavior, such as time-of-day, workstation location and duration. |  |  | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254312 and V-254313
Rule ID:  SV-254312r848752_rule and SV-254313r848755_rule
STIG ID:  WN22-AU-000190 and WN22-AU-000200
Severity: CAT II
```

<a id="rec-17-5-5"></a>

### 17.5.5 Ensure 'Audit Other Logon/Logoff Events' is set to 'Success and Failure' (Automated)

*PDF pages 490-491*

> **Derived for automation** (not CIS text): Audit Other Logon/Logoff Events = Success and Failure; auditpol Other Logon/Logoff Events

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This subcategory reports other logon/logoff-related events, such as Remote Desktop Services session disconnects and reconnects, using RunAs to run processes under a different account, and locking and unlocking a workstation. Events for this subcategory include:

- 4649: A replay attack was detected.

- 4778: A session was reconnected to a Window Station.

- 4779: A session was disconnected from a Window Station.

- 4800: The workstation was locked.

- 4801: The workstation was unlocked.

- 4802: The screen saver was invoked.

- 4803: The screen saver was dismissed.

- 5378: The requested credentials delegation was disallowed by policy.

- 5632: A request was made to authenticate to a wireless network.

- 5633: A request was made to authenticate to a wired network.

The recommended state for this setting is: `Success and Failure`.

#### Rationale

Auditing these events may be useful when investigating a security incident.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"Other Logon/Logoff Events"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Success and Failure`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\Logon/Logoff\Audit Other Logon/Logoff Events
```

#### Default Value

No Auditing.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |
| v7 | 16.13 Alert on Account Login Behavior Deviation<br>Alert when users deviate from normal login behavior, such as time-of-day, workstation location and duration. |  |  | ● |

<a id="rec-17-5-6"></a>

### 17.5.6 Ensure 'Audit Special Logon' is set to include 'Success' (Automated)

*PDF pages 492-493*

> **Derived for automation** (not CIS text): Audit Special Logon' is set to include 'Success = to include: Success; auditpol Special Logon; STIG WN22-AU-000210

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This subcategory reports when a special logon is used. A special logon is a logon that has administrator-equivalent privileges and can be used to elevate a process to a higher level. Events for this subcategory include:

- 4964 : Special groups have been assigned to a new logon.

The recommended state for this setting is to include: `Success`.

#### Rationale

Auditing these events may be useful when investigating a security incident.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"Special Logon"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Success`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\Logon/Logoff\Audit Special Logon
```

#### Default Value

Success.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |
| v7 | 16.13 Alert on Account Login Behavior Deviation<br>Alert when users deviate from normal login behavior, such as time-of-day, workstation location and duration. |  |  | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254314
Rule ID:  SV-254314r848758_rule
STIG ID:  WN22-AU-000210
Severity: CAT II
```

## 17.6 Object Access

This section contains recommendations for configuring the Object Access audit policy.

<a id="rec-17-6-1"></a>

### 17.6.1 Ensure 'Audit Detailed File Share' is set to include 'Failure' (Automated)

*PDF pages 495-496*

> **Derived for automation** (not CIS text): Audit Detailed File Share' is set to include 'Failure = to include: Failure; auditpol Detailed File Share

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This subcategory allows you to audit attempts to access files and folders on a shared folder. Events for this subcategory include:

- 5145: network share object was checked to see whether client can be granted desired access.

The recommended state for this setting is to include: `Failure`

#### Rationale

Auditing the Failures will log which unauthorized users attempted (and failed) to get access to a file or folder on a network share on this computer, which could possibly be an indication of malicious intent.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"Detailed File Share"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Failure`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\Object Access\Audit Detailed File Share
```

#### Default Value

No Auditing.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-17-6-2"></a>

### 17.6.2 Ensure 'Audit File Share' is set to 'Success and Failure' (Automated)

*PDF pages 497-498*

> **Derived for automation** (not CIS text): Audit File Share = Success and Failure; auditpol File Share

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting allows you to audit attempts to access a shared folder.

The recommended state for this setting is: `Success and Failure`.

**Note:** There are no system access control lists (SACLs) for shared folders. If this policy setting is enabled, access to all shared folders on the system is audited.

#### Rationale

In an enterprise managed environment, it's important to track deletion, creation, modification, and access events for network shares. Any unusual file sharing activity may be useful in an investigation of potentially malicious activity.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"File Share"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Success and Failure`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\Object Access\Audit File Share
```

#### Default Value

No Auditing.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-17-6-3"></a>

### 17.6.3 Ensure 'Audit Other Object Access Events' is set to 'Success and Failure' (Automated)

*PDF pages 499-500*

> **Derived for automation** (not CIS text): Audit Other Object Access Events = Success and Failure; auditpol Audit Other Object Access Events; STIG WN22-AU-000220

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting allows you to audit events generated by the management of task scheduler jobs or COM+ objects.

For scheduler jobs, the following are audited:

- Job created.

- Job deleted.

- Job enabled.

- Job disabled.

- Job updated.

For COM+ objects, the following are audited:

- Catalog object added.

- Catalog object updated.

- Catalog object deleted.

The recommended state for this setting is: `Success and Failure`.

#### Rationale

The unexpected creation of scheduled tasks and COM+ objects could potentially be an indication of malicious activity. Since these types of actions are generally low volume, it may be useful to capture them in the audit logs for use during an investigation.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"Audit Other Object Access Events"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Success and Failure`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\Object Access\Audit Other Object Access Events
```

#### Default Value

No Auditing.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254315 and V-254316
Rule ID:  SV-254315r848761_rule and SV-254316r848764_rule
STIG ID: WN22-AU-000220 and WN22-AU-000230
Severity: CAT II
```

<a id="rec-17-6-4"></a>

### 17.6.4 Ensure 'Audit Removable Storage' is set to 'Success and Failure' (Automated)

*PDF pages 501-502*

> **Derived for automation** (not CIS text): Audit Removable Storage = Success and Failure; auditpol Removable Storage; STIG WN22-AU-000240

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This policy setting allows you to audit user attempts to access file system objects on a removable storage device. A security audit event is generated only for all objects for all types of access requested. If you configure this policy setting, an audit event is generated each time an account accesses a file system object on a removable storage. Success audits record successful attempts and Failure audits record unsuccessful attempts. If you do not configure this policy setting, no audit event is generated when an account accesses a file system object on a removable storage.

The recommended state for this setting is: `Success and Failure`.

**Note:** A Windows 8.0, Server 2012 (non-R2) or newer OS is required to access and set this value in Group Policy.

#### Rationale

Auditing removable storage may be useful when investigating an incident. For example, if an individual is suspected of copying sensitive information onto a USB drive.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"Removable Storage"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Success and Failure`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\Object Access\Audit Removable Storage
```

#### Default Value

No Auditing.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254317 and V-254318
Rule ID:  SV-254317r848767_rule and SV-254318r848770_rule
STIG ID:  WN22-AU-000240 and WN22-AU-000250
Severity: CAT II
```

## 17.7 Policy Change

This section contains recommendations for configuring the Policy Change audit policy.

<a id="rec-17-7-1"></a>

### 17.7.1 Ensure 'Audit Audit Policy Change' is set to include 'Success' (Automated)

*PDF pages 504-505*

> **Derived for automation** (not CIS text): Audit Audit Policy Change' is set to include 'Success = include: Success; auditpol Audit Policy Change

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This subcategory reports changes in audit policy including SACL changes. Events for this subcategory include:

- 4715: The audit policy (SACL) on an object was changed.

- 4719: System audit policy was changed.

- 4902: The Per-user audit policy table was created.

- 4904: An attempt was made to register a security event source.

- 4905: An attempt was made to unregister a security event source.

- 4906: The CrashOnAuditFail value has changed.

- 4907: Auditing settings on object were changed.

- 4908: Special Groups Logon table modified.

- 4912: Per User Audit Policy was changed.

The recommended state for this setting is include: `Success`.

#### Rationale

Auditing these events may be useful when investigating a security incident.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"Audit Policy Change"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Success`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\Policy Change\Audit Audit Policy Change
```

#### Default Value

Success.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-17-7-2"></a>

### 17.7.2 Ensure 'Audit Audit Policy Change' is set to include 'Success and Failure' (STIG only) (Automated)

*PDF pages 506-507*

> **Derived for automation** (not CIS text): Audit Audit Policy Change' is set to include 'Success and Failure = Success, which differs from the STIG recommended state; STIG WN22-AU-000260

#### Profile Applicability

- STIG Domain Controller

- STIG Member Server

#### Description

This subcategory reports changes in audit policy including SACL changes. Events for this subcategory include:

- 4715: The audit policy (SACL) on an object was changed.

- 4719: System audit policy was changed.

- 4902: The Per-user audit policy table was created.

- 4904: An attempt was made to register a security event source.

- 4905: An attempt was made to unregister a security event source.

- 4906: The CrashOnAuditFail value has changed.

- 4907: Auditing settings on object were changed.

- 4908: Special Groups Logon table modified.

- 4912: Per User Audit Policy was changed.

The recommended STIG state for this setting is include: `Success and Failure`.

**Note:** The CIS recommended state for this setting is: `Success`, which differs from the STIG recommended state.

#### Rationale

Auditing these events may be useful when investigating a security incident.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Success and Failure`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\Policy Change\Audit Audit Policy Change
```

#### Default Value

Success.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254319 and V-254320
Rule ID:  SV-254319r848773_rule and SV-254320r848776_rule
STIG ID:  WN22-AU-000260 and WN22-AU-000270
Severity: CAT II
```

<a id="rec-17-7-3"></a>

### 17.7.3 Ensure 'Audit Authentication Policy Change' is set to include 'Success' (Automated)

*PDF pages 508-510*

> **Derived for automation** (not CIS text): Audit Authentication Policy Change' is set to include 'Success = to include: Success; auditpol Authentication Policy Change; STIG WN22-AU-000280

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This subcategory reports changes in authentication policy. Events for this subcategory include:

- 4706: A new trust was created to a domain.

- 4707: A trust to a domain was removed.

- 4713: Kerberos policy was changed.

- 4716: Trusted domain information was modified.

- 4717: System security access was granted to an account.

- 4718: System security access was removed from an account.

- 4739: Domain Policy was changed.

- 4864: A namespace collision was detected.

- 4865: A trusted forest information entry was added.

- 4866: A trusted forest information entry was removed.

- 4867: A trusted forest information entry was modified.

The recommended state for this setting is to include: `Success`.

#### Rationale

Auditing these events may be useful when investigating a security incident.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"Authentication Policy Change"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Success`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\Policy Change\Audit Authentication Policy Change
```

#### Default Value

Success.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254321
Rule ID:  SV-254321r848779_rule
STIG ID:  WN22-AU-000280
Severity: CAT II
```

<a id="rec-17-7-4"></a>

### 17.7.4 Ensure 'Audit Authorization Policy Change' is set to include 'Success' (Automated)

*PDF pages 511-513*

> **Derived for automation** (not CIS text): Audit Authorization Policy Change' is set to include 'Success = to include: Success; auditpol Authorization Policy Change; STIG WN22-AU-000290

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This subcategory reports changes in authorization policy. Events for this subcategory include:

- 4703: A user right was adjusted.

- 4704: A user right was assigned.

- 4705: A user right was removed.

- 4670: Permissions on an object were changed.

- 4911: Resource attributes of the object were changed.

- 4913: Central Access Policy on the object was changed.

The recommended state for this setting is to include: `Success`.

#### Rationale

Auditing these events may be useful when investigating a security incident.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"Authorization Policy Change"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Success`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\Policy Change\Audit Authorization Policy Change
```

#### Default Value

Success.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254322
Rule ID:  SV-254322r848782_rule
STIG ID:  WN22-AU-000290
Severity: CAT II
```

<a id="rec-17-7-5"></a>

### 17.7.5 Ensure 'Audit MPSSVC Rule-Level Policy Change' is set to 'Success and Failure' (Automated)

*PDF pages 514-515*

> **Derived for automation** (not CIS text): Audit MPSSVC Rule-Level Policy Change = Success and Failure; auditpol MPSSVC Rule-Level Policy Change

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This subcategory determines whether the operating system generates audit events when changes are made to policy rules for the Microsoft Protection Service (MPSSVC.exe). Events for this subcategory include:

- 4944: The following policy was active when the Windows Firewall started.

- 4945: A rule was listed when the Windows Firewall started.

- 4946: A change has been made to Windows Firewall exception list. A rule was added.

- 4947: A change has been made to Windows Firewall exception list. A rule was modified.

- 4948: A change has been made to Windows Firewall exception list. A rule was deleted.

- 4949: Windows Firewall settings were restored to the default values.

- 4950: A Windows Firewall setting has changed.

- 4951: A rule has been ignored because its major version number was not recognized by Windows Firewall.

- 4952: Parts of a rule have been ignored because its minor version number was not recognized by Windows Firewall. The other parts of the rule will be enforced.

- 4953: A rule has been ignored by Windows Firewall because it could not parse the rule.

- 4954: Windows Firewall Group Policy settings have changed. The new settings have been applied.

- 4956: Windows Firewall has changed the active profile.

- 4957: Windows Firewall did not apply the following rule.

- 4958: Windows Firewall did not apply the following rule because the rule referred to items not configured on this computer.

The recommended state for this setting is : `Success and Failure`

#### Rationale

Changes to firewall rules are important for understanding the security state of the computer and how well it is protected against network attacks.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"MPSSVC Rule-Level Policy Change"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Success and Failure`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\Policy Change\Audit MPSSVC Rule-Level Policy Change
```

#### Default Value

No Auditing.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-17-7-6"></a>

### 17.7.6 Ensure 'Audit Other Policy Change Events' is set to include 'Failure' (Automated)

*PDF pages 516-517*

> **Derived for automation** (not CIS text): Audit Other Policy Change Events' is set to include 'Failure = to include: Failure; auditpol Other Policy Change Events

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This subcategory contains events about EFS Data Recovery Agent policy changes, changes in Windows Filtering Platform filter, status on Security policy settings updates for local Group Policy settings, Central Access Policy changes, and detailed troubleshooting events for Cryptographic Next Generation (CNG) operations.

- 5063: A cryptographic provider operation was attempted.

- 5064: A cryptographic context operation was attempted.

- 5065: A cryptographic context modification was attempted.

- 5066: A cryptographic function operation was attempted.

- 5067: A cryptographic function modification was attempted.

- 5068: A cryptographic function provider operation was attempted.

- 5069: A cryptographic function property operation was attempted.

- 5070: A cryptographic function property modification was attempted.

- 6145: One or more errors occurred while processing security policy in the group policy objects.

The recommended state for this setting is to include: `Failure`.

#### Rationale

This setting can help detect errors in applied Security settings which came from Group Policy, and failure events related to Cryptographic Next Generation (CNG) functions.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"Other Policy Change Events"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Failure`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\Policy Change\Audit Other Policy Change Events
```

#### Default Value

No Auditing.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

## 17.8 Privilege Use

This section contains recommendations for configuring the Privilege Use audit policy.

<a id="rec-17-8-1"></a>

### 17.8.1 Ensure 'Audit Sensitive Privilege Use' is set to 'Success and Failure' (Automated)

*PDF pages 519-521*

> **Derived for automation** (not CIS text): Audit Sensitive Privilege Use = Success and Failure; auditpol Sensitive Privilege Use; STIG WN22-AU-000300

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This subcategory reports when a user account or service uses a sensitive privilege. A sensitive privilege includes the following user rights:

- Act as part of the operating system

- Back up files and directories

- Create a token object

- Debug programs

- Enable computer and user accounts to be trusted for delegation

- Generate security audits

- Impersonate a client after authentication

- Load and unload device drivers

- Manage auditing and security log

- Modify firmware environment values

- Replace a process-level token

- Restore files and directories

- Take ownership of files or other objects

Auditing this subcategory will create a high volume of events. Events for this subcategory include:

- 4672: Special privileges assigned to new logon.

- 4673: A privileged service was called.

- 4674: An operation was attempted on a privileged object.

The recommended state for this setting is: `Success and Failure`.

#### Rationale

Auditing these events may be useful when investigating a security incident.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"Sensitive Privilege Use"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Success and Failure`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\Privilege Use\Audit Sensitive Privilege Use
```

#### Default Value

No Auditing.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254323 and V-254324
Rule ID:  SV-254323r848785_rule and SV-254324r848788_rule
STIG ID:  WN22-AU-000300 and WN22-AU-000310
Severity: CAT II
```

## 17.9 System

This section contains recommendations for configuring the System audit policy.

<a id="rec-17-9-1"></a>

### 17.9.1 Ensure 'Audit IPsec Driver' is set to 'Success and Failure' (Automated)

*PDF pages 523-525*

> **Derived for automation** (not CIS text): Audit IPsec Driver = Success and Failure; auditpol IPsec Driver; STIG WN22-AU-000320

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This subcategory reports on the activities of the Internet Protocol security (IPsec) driver. Events for this subcategory include:

- 4960: IPsec dropped an inbound packet that failed an integrity check. If this problem persists, it could indicate a network issue or that packets are being modified in transit to this computer. Verify that the packets sent from the remote computer are the same as those received by this computer. This error might also indicate interoperability problems with other IPsec implementations.

- 4961: IPsec dropped an inbound packet that failed a replay check. If this problem persists, it could indicate a replay attack against this computer.

- 4962: IPsec dropped an inbound packet that failed a replay check. The inbound packet had too low a sequence number to ensure it was not a replay.

- 4963: IPsec dropped an inbound clear text packet that should have been secured. This is usually due to the remote computer changing its IPsec policy without informing this computer. This could also be a spoofing attack attempt.

- 4965: IPsec received a packet from a remote computer with an incorrect Security Parameter Index (SPI). This is usually caused by malfunctioning hardware that is corrupting packets. If these errors persist, verify that the packets sent from the remote computer are the same as those received by this computer. This error may also indicate interoperability problems with other IPsec implementations. In that case, if connectivity is not impeded, then these events can be ignored.

- 5478: IPsec Services has started successfully.

- 5479: IPsec Services has been shut down successfully. The shutdown of IPsec Services can put the computer at greater risk of network attack or expose the computer to potential security risks.

- 5480: IPsec Services failed to get the complete list of network interfaces on the computer. This poses a potential security risk because some of the network interfaces may not get the protection provided by the applied IPsec filters. Use the IP Security Monitor snap-in to diagnose the problem.

- 5483: IPsec Services failed to initialize RPC server. IPsec Services could not be started.

- 5484: IPsec Services has experienced a critical failure and has been shut down. The shutdown of IPsec Services can put the computer at greater risk of network attack or expose the computer to potential security risks.

- 5485: IPsec Services failed to process some IPsec filters on a plug-and-play event for network interfaces. This poses a potential security risk because some of the network interfaces may not get the protection provided by the applied IPsec filters. Use the IP Security Monitor snap-in to diagnose the problem.

The recommended state for this setting is: `Success and Failure`.

#### Rationale

Auditing these events may be useful when investigating a security incident.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"IPsec Driver"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Success and Failure`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\System\Audit IPsec Driver
```

#### Default Value

No Auditing.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254325 and V-254326
Rule ID:  SV-254325r848791_rule and SV-254326r848794_rule
STIG ID:  WN22-AU-000320 and WN22-AU-000330
Severity: CAT II
```

<a id="rec-17-9-2"></a>

### 17.9.2 Ensure 'Audit Other System Events' is set to 'Success and Failure' (Automated)

*PDF pages 526-528*

> **Derived for automation** (not CIS text): Audit Other System Events = Success and Failure; auditpol Other System Events; STIG WN22-AU-000350

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This subcategory reports on other system events. Events for this subcategory include:

- 5024 : The Windows Firewall Service has started successfully.

- 5025 : The Windows Firewall Service has been stopped.

- 5027 : The Windows Firewall Service was unable to retrieve the security policy from the local storage. The service will continue enforcing the current policy.

- 5028 : The Windows Firewall Service was unable to parse the new security policy. The service will continue with currently enforced policy.

- 5029: The Windows Firewall Service failed to initialize the driver. The service will continue to enforce the current policy.

- 5030: The Windows Firewall Service failed to start.

- 5032: Windows Firewall was unable to notify the user that it blocked an application from accepting incoming connections on the network.

- 5033 : The Windows Firewall Driver has started successfully.

- 5034 : The Windows Firewall Driver has been stopped.

- 5035 : The Windows Firewall Driver failed to start.

- 5037 : The Windows Firewall Driver detected critical runtime error. Terminating.

- 5058: Key file operation.

- 5059: Key migration operation.

The recommended state for this setting is: `Success and Failure`.

#### Rationale

Capturing these audit events may be useful for identifying when the Windows Firewall is not performing as expected.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"Other System Events"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Success and Failure`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\System\Audit Other System Events
```

#### Default Value

Success and Failure.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254328 and V-254327
Rule ID:  SV-254328r848800_rule and SV-254327r848797_rule
STIG ID:  WN22-AU-000350 and WN22-AU-000340
Severity: CAT II
```

<a id="rec-17-9-3"></a>

### 17.9.3 Ensure 'Audit Security State Change' is set to include 'Success' (Automated)

*PDF pages 529-530*

> **Derived for automation** (not CIS text): Audit Security State Change' is set to include 'Success = to include: Success; auditpol Security State Change; STIG WN22-AU-000360

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This subcategory reports changes in security state of the system, such as when the security subsystem starts and stops. Events for this subcategory include:

- 4608: Windows is starting up.

- 4609: Windows is shutting down.

- 4616: The system time was changed.

- 4621: Administrator recovered system from CrashOnAuditFail. Users who are not administrators will now be allowed to log on. Some auditable activity might not have been recorded.

The recommended state for this setting is to include: `Success`.

#### Rationale

Auditing these events may be useful when investigating a security incident.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"Security State Change"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Success`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\System\Audit Security State Change
```

#### Default Value

Success.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254329
Rule ID:  SV-254329r848803_rule
STIG ID:  WN22-AU-000360
Severity: CAT II
```

<a id="rec-17-9-4"></a>

### 17.9.4 Ensure 'Audit Security System Extension' is set to include 'Success' (Automated)

*PDF pages 531-532*

> **Derived for automation** (not CIS text): Audit Security System Extension' is set to include 'Success = to include: Success; auditpol Security System Extension; STIG WN22-AU-000370

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This subcategory reports the loading of extension code such as authentication packages by the security subsystem. Events for this subcategory include:

- 4610: An authentication package has been loaded by the Local Security Authority.

- 4611: A trusted logon process has been registered with the Local Security Authority.

- 4614: A notification package has been loaded by the Security Account Manager.

- 4622: A security package has been loaded by the Local Security Authority.

- 4697: A service was installed in the system.

The recommended state for this setting is to include: `Success`.

#### Rationale

Auditing these events may be useful when investigating a security incident.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"Security System Extension"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to include `Success`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\System\Audit Security System Extension
```

#### Default Value

No Auditing.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254330
Rule ID:  SV-254330r848806_rule
STIG ID:  WN22-AU-000370
Severity: CAT II
```

<a id="rec-17-9-5"></a>

### 17.9.5 Ensure 'Audit System Integrity' is set to 'Success and Failure' (Automated)

*PDF pages 533-534*

> **Derived for automation** (not CIS text): Audit System Integrity = Success and Failure; auditpol System Integrity; STIG WN22-AU-000380

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

- STIG Domain Controller

- STIG Member Server

#### Description

This subcategory reports on violations of integrity of the security subsystem. Events for this subcategory include:

- 4612 : Internal resources allocated for the queuing of audit messages have been exhausted, leading to the loss of some audits.

- 4615 : Invalid use of LPC port.

- 4618 : A monitored security event pattern has occurred.

- 4816 : RPC detected an integrity violation while decrypting an incoming message.

- 5038 : Code integrity determined that the image hash of a file is not valid. The file could be corrupt due to unauthorized modification or the invalid hash could indicate a potential disk device error.

- 5056: A cryptographic self test was performed.

- 5057: A cryptographic primitive operation failed.

- 5060: Verification operation failed.

- 5061: Cryptographic operation.

- 5062: A kernel-mode cryptographic self test was performed.

The recommended state for this setting is: `Success and Failure`.

#### Rationale

Auditing these events may be useful when investigating a security incident.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

OR

To audit the system using `auditpol.exe`, perform the following and confirm it is set as prescribed:

```
auditpol /get /subcategory:"System Integrity"
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to

```
Success and Failure:
```

```
Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\System\Audit System Integrity
```

#### Default Value

Success and Failure.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

```
Microsoft Windows Server 2022 Security Technical Implementation Guide: Version 1, Release 3, Benchmark Date: June 7, 2023

Vul ID:   V-254331 and V-254332
Rule ID:  SV-254331r848809_rule and SV-254332r848812_rule
STIG ID:  WN22-AU-000380 and WN22-AU-000390
Severity: CAT II
```
