# CIS Microsoft Windows Server 2022 Benchmark v5.1.0

[Back to index](../README.md)

## 1 Account Policies

This section contains recommendations for account policies.

## 1.1 Password Policy

This section contains recommendations for password policy.

<a id="rec-1-1-1"></a>

### 1.1.1 Ensure 'Enforce password history' is set to '24 or more password(s)' (Automated)

*PDF pages 36-38*

> **Derived for automation** (not CIS text): Enforce password history = 24 or more password(s)

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines the number of renewed, unique passwords that have to be associated with a user account before you can reuse an old password. The value for this policy setting must be between 0 and 24 passwords. The default value for stand-alone systems is 0 passwords, but the default setting when joined to a domain is 24 passwords. To maintain the effectiveness of this policy setting, use the Minimum password age setting to prevent users from repeatedly changing their password.

The recommended state for this setting is: `24 or more password(s)`.

**Note:** Password Policy settings (section 1.1) and Account Lockout Policy settings (section 1.2) must be applied via the **Default Domain Policy** GPO in order to be globally in effect on **domain** user accounts as their default behavior. If these settings are configured in another GPO, they will only affect **local** user accounts on the computers that receive the GPO. However, custom exceptions to the default password policy and account lockout policy rules for specific domain users and/or groups can be defined using Password Settings Objects (PSOs), which are completely separate from Group Policy and most easily configured using Active Directory Administrative Center.

**Note #2:** As of the publication of this benchmark, Microsoft currently has a maximum limit of 24 saved passwords. For more information, please visit Enforce password history (Windows 10) - Windows security | Microsoft Docs

#### Rationale

The longer a password is reused, the greater the chance that a threat actor can determine the password through brute force attacks. Also, accounts that may have been compromised will remain exploitable if the password is left unchanged. If password changes are required but password reuse is not prevented, or if a continually small number of passwords are reused, the effectiveness of a good password policy is greatly reduced.

If a low number for this policy setting is specified, users will be able to use the same small number of passwords repeatedly.

**Note:** If the Minimum password age setting is not configured, users might repeatedly change their passwords until they can reuse their original password.

#### Impact

The major impact of this configuration is that users must create a new password every time they are required to change their old one. If users are required to change their passwords to new unique values, there is an increased risk of users who write their passwords somewhere so that they do not forget them. Another risk is that users may create passwords that change incrementally (for example, password01, password02, and so on) to facilitate memorization but make them easier to guess. Also, an excessively low value for the Minimum password age setting will likely increase administrative overhead, because users who forget their passwords might ask the help desk to reset them frequently.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `24 or` `more password(s)`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Account Policies\Password Policy\Enforce password history
```

#### Default Value

**On domain members:** 24 passwords remembered

**On stand-alone servers:** 0 passwords remembered

#### References

1. https://www.cisecurity.org/white-papers/cis-password-policy-guide/

2. GRID: MS-00000001

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 16.2 Configure Centralized Point of Authentication<br>Configure access for all accounts through as few centralized points of authentication as possible, including network, security, and cloud systems. |  | ● | ● |

<a id="rec-1-1-2"></a>

### 1.1.2 Ensure 'Maximum password age' is set to '365 or fewer days, but not 0' (Automated)

*PDF pages 39-40*

> **Derived for automation** (not CIS text): Maximum password age = 365 or fewer days, but not 0

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting defines how long a user can use their password before it expires.

Values for this policy setting range from 0 to 999 days. If you set the value to 0, the password will never expire.

Because threat actors can crack passwords, the more frequently you change the password the less opportunity an threat actor has to use a cracked password. However, the lower this value is set, the higher the potential for an increase in calls to help desk support due to users having to change their password or forgetting which password is current.

The recommended state for this setting is `365 or fewer days, but not 0`.

**Note:** Password Policy settings (section 1.1) and Account Lockout Policy settings (section 1.2) must be applied via the **Default Domain Policy** GPO in order to be globally in effect on **domain** user accounts as their default behavior. If these settings are configured in another GPO, they will only affect **local** user accounts on the computers that receive the GPO. However, custom exceptions to the default password policy and account lockout policy rules for specific domain users and/or groups can be defined using Password Settings Objects (PSOs), which are completely separate from Group Policy and most easily configured using Active Directory Administrative Center.

#### Rationale

The longer a password exists the higher the likelihood that it will be compromised by a brute force attack, a threat actor gaining general knowledge about the user, or by the user sharing the password. Configuring the Maximum password age setting to 0 so that users are never required to change their passwords is a major security risk because that allows a compromised password to be used by the threat actor for as long as the valid user has authorized access.

Because threat actors can crack passwords, the more frequently the password is changed, the less opportunity a threat actor has to use a cracked password. However, the lower this value is set, the higher the potential for an increase in calls to help desk support due to users having to change their password or forgetting which password is current.

#### Impact

If the Maximum password age setting is too low, users are required to change their passwords often. Such a configuration can reduce security in the organization because users might write their passwords in an insecure location or lose them. If the value for this policy setting is too high, the level of security within an organization is reduced because it allows threat actors more time in which to discover user passwords or to use compromised accounts.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `365 or` `fewer days, but not 0`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Account Policies\Password Policy\Maximum password age
```

#### Default Value

42 days.

#### References

1. https://www.cisecurity.org/white-papers/cis-password-policy-guide/

2. GRID: MS-00000002

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 16.10 Ensure All Accounts Have An Expiration Date<br>Ensure that all accounts have an expiration date that is monitored and enforced. |  | ● | ● |

<a id="rec-1-1-3"></a>

### 1.1.3 Ensure 'Minimum password age' is set to '1 or more day(s)' (Automated)

*PDF pages 41-43*

> **Derived for automation** (not CIS text): Minimum password age = 1 or more day(s)

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines the number of days that you must use a password before you can change it. The range of values for this policy setting is between 1 and 999 days. (You may also set the value to 0 to allow immediate password changes.) The default value for this setting is 0 days.

The recommended state for this setting is: `1 or more day(s)`.

**Note:** Password Policy settings (section 1.1) and Account Lockout Policy settings (section 1.2) must be applied via the **Default Domain Policy** GPO in order to be globally in effect on **domain** user accounts as their default behavior. If these settings are configured in another GPO, they will only affect **local** user accounts on the computers that receive the GPO. However, custom exceptions to the default password policy and account lockout policy rules for specific domain users and/or groups can be defined using Password Settings Objects (PSOs), which are completely separate from Group Policy and most easily configured using Active Directory Administrative Center.

#### Rationale

Users may have favorite passwords that they like to use because they are easy to remember Unfortunately, passwords are compromised and if a threat actor is targeting a specific individual's user account, with foreknowledge of data about that user, reuse of old passwords can cause a security breach. To address password reuse, a combination of security settings is required.

Using this policy setting with the Enforce password history setting prevents the easy reuse of old passwords. For example, if you configure the Enforce password history setting to ensure that users cannot reuse any of their last 12 passwords, they could change their password 13 times in a few minutes and reuse the password they started with, unless you also configure the Minimum password age setting to a number that is greater than 0. You must configure this policy setting to a number that is greater than 0 for the Enforce password history setting to be effective.

#### Impact

If an administrator sets a password for a user but wants that user to change the password when the user first logs on, the administrator must select the User must change password at next logon check box, or the user will not be able to change the password until the next day.

In environments where access is limited to Remote Desktop Services, users cannot change their password prior to logging in. They must be assigned a temporary password, and once it is set by the administrator, the user will not be able to change it until the following day.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `1 or` `more day(s)`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Account Policies\Password Policy\Minimum password age
```

#### Default Value

**On domain members:** 1 day.

**On stand-alone servers:** 0 days.

#### References

1. https://www.cisecurity.org/white-papers/cis-password-policy-guide/

2. GRID: MS-00000003

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 16.10 Ensure All Accounts Have An Expiration Date<br>Ensure that all accounts have an expiration date that is monitored and enforced. |  | ● | ● |

<a id="rec-1-1-4"></a>

### 1.1.4 Ensure 'Minimum password length' is set to '14 or more character(s)' (Automated)

*PDF pages 44-46*

> **Derived for automation** (not CIS text): Minimum password length = 14 or more character(s)

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines the least number of characters that make up a password for a user account.

The recommended state for this setting is: `14 or more character(s)`.

**Note:** In Windows Server 2016 and older versions of Windows Server, the GUI of the Local Security Policy (LSP), Local Group Policy Editor (LGPE) and Group Policy Management Editor (GPME) would not let you set this value higher than 14 characters. However, starting with Windows Server 2019, Microsoft changed the GUI to allow up to a 20 character minimum password length.

**Note #2:** Password Policy settings (section 1.1) and Account Lockout Policy settings (section 1.2) must be applied via the **Default Domain Policy** GPO in order to be globally in effect on **domain** user accounts as their default behavior. If these settings are configured in another GPO, they will only affect **local** user accounts on the computers that receive the GPO. However, custom exceptions to the default password policy and account lockout policy rules for specific domain users and/or groups can be defined using Password Settings Objects (PSOs), which are completely separate from Group Policy and most easily configured using Active Directory Administrative Center.

#### Rationale

Types of password attacks include dictionary attacks (which attempt to use common words and phrases) and brute force attacks (which try every possible combination of characters). Also, threat actors sometimes try to obtain the account database so they can use tools to discover the accounts and passwords.

#### Impact

Requirements for extremely long passwords can decrease the security of an organization, because users might leave the information in an insecure location or lose it. If very long passwords are required, mistyped passwords could cause account lockouts and increase the volume of help desk calls. If your organization has issues with forgotten passwords due to password length requirements, consider teaching your users about passphrases, which are often easier to remember and, due to the larger number of character combinations, much harder to discover.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `14 or` `more character(s)`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Account Policies\Password Policy\Minimum password length
```

#### Default Value

**On domain members:** 7 characters

**On stand-alone servers:** 0 characters

#### References

1. https://www.cisecurity.org/white-papers/cis-password-policy-guide/

2. GRID: MS-00000004

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

There are many different theories about how to determine the best password length for an organization, but perhaps "passphrase" is a better term than "password." In Microsoft Windows 2000 or newer, passphrases can be quite long and can include spaces. Therefore, a phrase such as "I want to drink a $5 milkshake" is a valid passphrase; it is a considerably stronger password than an 8- or 10-character string of random numbers and letters and yet is easier to remember. Users must be educated about the proper selection and maintenance of passwords, especially around password length. In enterprise environments, the ideal value for the Minimum password length setting is 14 characters, however you should adjust this value to meet your organization's business requirements.

<a id="rec-1-1-5"></a>

### 1.1.5 Ensure 'Password must meet complexity requirements' is set to 'Enabled' (Automated)

*PDF pages 47-49*

> **Derived for automation** (not CIS text): Password must meet complexity requirements = Enabled

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting checks all new passwords to ensure that they meet basic requirements for strong passwords.

When this policy is enabled, passwords must meet the following minimum requirements:

- Not contain the user's account name or parts of the user's full name that exceed two consecutive characters

- Be at least six characters in length

- Contain characters from three of the following categories:

- English uppercase characters (A through Z)

- English lowercase characters (a through z)

- Base 10 digits (0 through 9)

- Non-alphabetic characters (for example, !, $, #, %)

- A catch-all category of any Unicode character that does not fall under the previous four categories. This fifth category can be regionally specific.

Each additional character in a password increases its complexity exponentially. For instance, a seven-character, all lower-case alphabetic password would have 26 to the power of 7 (approximately 8 x 10 to the power of 9 or 8 billion) possible combinations. At 1,000,000 attempts per second (a capability of many password-cracking utilities), it would only take 133 minutes to crack. A seven-character alphabetic password with case sensitivity has 52 to the power of 7 combinations. A seven-character case-sensitive alphanumeric password without punctuation has 62 to the power of 7 combinations. An eight-character password has 26 to the power of 8 (or 2 x 1011) possible combinations. Although this might seem to be a large number, at 1,000,000 attempts per second it would take only 59 hours to try all possible passwords. Remember, these times will significantly increase for passwords that use ALT characters and other special keyboard characters such as "!" or "@". Proper use of the password settings can help make it difficult to mount a brute force attack.

The recommended state for this setting is: `Enabled`.

**Note:** Password Policy settings (section 1.1) and Account Lockout Policy settings (section 1.2) must be applied via the **Default Domain Policy** GPO in order to be globally in effect on **domain** user accounts as their default behavior. If these settings are configured in another GPO, they will only affect **local** user accounts on the computers that receive the GPO. However, custom exceptions to the default password policy and account lockout policy rules for specific domain users and/or groups can be defined using Password Settings Objects (PSOs), which are completely separate from Group Policy and most easily configured using Active Directory Administrative Center.

#### Rationale

Passwords that contain only alphanumeric characters are extremely easy to discover with several publicly available tools.

#### Impact

If the default password complexity configuration is retained, additional help desk calls for locked-out accounts could occur because users might not be accustomed to passwords that contain non-alphabetic characters. However, all users should be able to comply with the complexity requirement with minimal difficulty.

If your organization has more stringent security requirements, you can create a custom version of the Passfilt.dll file that allows the use of arbitrarily complex password strength rules. For example, a custom password filter might require the use of non-upper row characters. (Upper row characters are those that require you to hold down the SHIFT key and press any of the digits between 1 and 0.) A custom password filter might also perform a dictionary check to verify that the proposed password does not contain common dictionary words or fragments.

Also, the use of ALT key character combinations can greatly enhance the complexity of a password. However, such stringent password requirements can result in unhappy users and an extremely busy help desk. Alternatively, your organization could consider a requirement for all administrator passwords to use ALT characters in the 0128 - 0159 range. (ALT characters outside of this range can represent standard alphanumeric characters that would not add additional complexity to the password.)

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Account Policies\Password Policy\Password must meet complexity requirements
```

#### Default Value

**On domain members:** Enabled

**On stand-alone servers:** Disabled

#### References

1. https://www.cisecurity.org/white-papers/cis-password-policy-guide/

2. GRID: MS-00000005

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

<a id="rec-1-1-6"></a>

### 1.1.6 Ensure 'Relax minimum password length limits' is set to 'Enabled' (Automated)

*PDF pages 50-51*

> **Derived for automation** (not CIS text): Relax minimum password length limits = Enabled; HKLM\System\CurrentControlSet\Control\SAM:RelaxMinimumPasswordLengthLimits; REG_DWORD 1

#### Profile Applicability

- Level 1 - Member Server

#### Description

This policy setting determines whether the minimum password length setting can be increased beyond the legacy limit of 14 characters. For more information please see the following Microsoft Security Blog.

The recommended state for this setting is: `Enabled`.

**Note:** This setting only affects local accounts on the computer. Domain accounts are only affected by settings on the Domain Controllers, because that is where domain accounts are stored.

#### Rationale

This setting will enable the enforcement of longer and generally stronger passwords or passphrases where MFA is not in use.

#### Impact

The Minimum password length setting may be configured higher than 14 characters.

If very long passwords are required, mistyped passwords could cause account lockouts and increase the volume of help desk calls. If your organization has issues with forgotten passwords due to password length requirements, consider teaching your users about passphrases, which are often easier to remember and, due to the larger number of character combinations, much harder to discover.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy setting is backed by the following registry location with a `REG_DWORD` value of `1`.

```
HKLM\System\CurrentControlSet\Control\SAM:RelaxMinimumPasswordLengthLimits
```

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Account Policies\Password Policy\Relax minimum password length limits
```

**Note:** This setting is only available within the built-in OS security template of Windows 10 version 2004 and Server 2022 (or newer), and is not available via older versions of the OS, or via downloadable Administrative Templates (ADMX/ADML). Therefore, you must use a Windows 10 version 2004 or Server 2022 system (or newer) to view or edit this setting with the Group Policy Management Console (GPMC) or Group Policy Management Editor (GPME).

#### Default Value

Disabled. (The Minimum password length may be configured to a maximum of 14 characters.)

#### References

1. https://www.cisecurity.org/white-papers/cis-password-policy-guide/

2. https://support.microsoft.com/en-us/topic/minimum-password-length-auditing-and-enforcement-on-certain-versions-of-windows-5ef7fecf-3325-f56b-cc10-4fd565aacc59

3. GRID: MS-00000006

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

<a id="rec-1-1-7"></a>

### 1.1.7 Ensure 'Store passwords using reversible encryption' is set to 'Disabled' (Automated)

*PDF pages 52-53*

> **Derived for automation** (not CIS text): Store passwords using reversible encryption = Disabled

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines whether the operating system stores passwords in a way that uses reversible encryption, which provides support for application protocols that require knowledge of the user's password for authentication purposes. Passwords that are stored with reversible encryption are essentially the same as plaintext versions of the passwords.

The recommended state for this setting is: `Disabled`.

**Note:** Password Policy settings (section 1.1) and Account Lockout Policy settings (section 1.2) must be applied via the **Default Domain Policy** GPO in order to be globally in effect on **domain** user accounts as their default behavior. If these settings are configured in another GPO, they will only affect **local** user accounts on the computers that receive the GPO. However, custom exceptions to the default password policy and account lockout policy rules for specific domain users and/or groups can be defined using Password Settings Objects (PSOs), which are completely separate from Group Policy and most easily configured using Active Directory Administrative Center.

#### Rationale

Enabling this policy setting allows the operating system to store passwords in a weaker format that is much more susceptible to compromise and weakens your system security.

#### Impact

If your organization uses either the CHAP authentication protocol through remote access or IAS services or Digest Authentication in IIS, you must configure this policy setting to Enabled. This setting is extremely dangerous to apply through Group Policy on a user-by-user basis, because it requires the appropriate user account object to be opened in Active Directory Users and Computers.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Disabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Account Policies\Password Policy\Store passwords using reversible encryption
```

#### Default Value

Disabled.

#### References

1. https://www.cisecurity.org/white-papers/cis-password-policy-guide/

2. GRID: MS-00000007

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.11 Encrypt Sensitive Data at Rest<br>Encrypt sensitive data at rest on servers, applications, and databases containing sensitive data. Storage-layer encryption, also known as server-side encryption, meets the minimum requirement of this Safeguard. Additional encryption methods may include application-layer encryption, also known as client-side encryption, where access to the data storage device(s) does not permit access to the plain-text data. |  | ● | ● |
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  | ● | ● |

## 1.2 Account Lockout Policy

This section contains recommendations for account lockout policy.

<a id="rec-1-2-1"></a>

### 1.2.1 Ensure 'Account lockout duration' is set to '15 or more minute(s)' (Automated)

*PDF pages 55-56*

> **Derived for automation** (not CIS text): Account lockout duration = 15 or more minute(s)

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines the length of time that must pass before a locked account is unlocked and a user can try to log on again. The setting does this by specifying the number of minutes a locked-out account will remain unavailable. If the value for this policy setting is configured to 0, locked out accounts will remain locked out until an administrator manually unlocks them.

Although it might seem like a good idea to configure the value for this policy setting to a high value, such a configuration will likely increase the number of calls that the help desk receives to unlock accounts locked by mistake. Users should be aware of the length of time a lock remains in place, so that they realize they only need to call the help desk if they have an extremely urgent need to regain access to their computer.

The recommended state for this setting is: `15 or more minute(s)`.

**Note:** Password Policy settings (section 1.1) and Account Lockout Policy settings (section 1.2) must be applied via the **Default Domain Policy** GPO in order to be globally in effect on **domain** user accounts as their default behavior. If these settings are configured in another GPO, they will only affect **local** user accounts on the computers that receive the GPO. However, custom exceptions to the default password policy and account lockout policy rules for specific domain users and/or groups can be defined using Password Settings Objects (PSOs), which are completely separate from Group Policy and most easily configured using Active Directory Administrative Center.

#### Rationale

A denial-of-service (DoS) condition can be created if a threat actor abuses the Account lockout threshold and repeatedly attempts to log on with a specific account. Once the Account lockout threshold setting is configured, the account will be locked out after the specified number of failed attempts. If Account lockout duration is set to 0, then the account will remain locked out until an administrator unlocks it manually.

#### Impact

Although it may seem like a good idea to configure this policy setting to never automatically unlock an account, such a configuration can increase the number of requests that your organization's help desk receives to unlock accounts that were locked by mistake.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `15 or` `more minute(s)`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Account Policies\Account Lockout Policy\Account lockout duration
```

#### Default Value

None, because this policy setting only has meaning when an Account lockout threshold is specified. When an Account lockout threshold is configured, Windows automatically suggests a value of 30 minutes.

#### References

1. https://www.cisecurity.org/white-papers/cis-password-policy-guide/

2. GRID: MS-00000008

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.10 Enforce Automatic Device Lockout on Portable End- User Devices<br>Enforce automatic device lockout following a predetermined threshold of local failed authentication attempts on portable end-user devices, where supported. For laptops, do not allow more than 20 failed authentication attempts; for tablets and smartphones, no more than 10 failed authentication attempts. Example implementations include Microsoft® InTune Device Lock and Apple® Configuration Profile maxFailedAttempts. |  | ● | ● |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

<a id="rec-1-2-2"></a>

### 1.2.2 Ensure 'Account lockout threshold' is set to '5 or fewer invalid logon attempt(s), but not 0' (Automated)

*PDF pages 57-58*

> **Derived for automation** (not CIS text): Account lockout threshold = 5 or fewer invalid logon attempt(s), but not 0

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines the number of failed logon attempts before the account is locked.

The recommended state for this setting is: `5 or fewer invalid logon attempt(s),` `but not 0`.

**Note:** A value of `0` does not conform to the benchmark as it disables account lockout threshold.

**Note #2:** Password Policy settings (section 1.1) and Account Lockout Policy settings (section 1.2) must be applied via the **Default Domain Policy** GPO in order to be globally in effect on **domain** user accounts as their default behavior. If these settings are configured in another GPO, they will only affect **local** user accounts on the computers that receive the GPO. However, custom exceptions to the default password policy and account lockout policy rules for specific domain users and/or groups can be defined using Password Settings Objects (PSOs), which are completely separate from Group Policy and most easily configured using Active Directory Administrative Center.

#### Rationale

Setting an account lockout threshold reduces the likelihood that an online password brute force attack will be successful. Setting the account lockout threshold too low introduces risk of increased accidental lockouts and/or a threat actor intentionally locking out accounts.

#### Impact

If this policy setting is enabled, a locked-out account will not be usable until it is reset by an administrator or until the account lockout duration expires. This setting may generate additional help desk calls.

If you enforce this setting a threat actor could cause a denial-of-service condition by deliberately generating failed logons for multiple users, therefore you should also configure the Account Lockout Duration to a relatively low value.

If the Account Lockout Threshold is set to 0, there is a possibility that a threat actor's attempt to discover passwords with a brute force password attack might go undetected if a robust audit mechanism is not in place.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `5 or` `fewer invalid login attempt(s), but not 0`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Account Policies\Account Lockout Policy\Account lockout threshold
```

#### Default Value

0 failed logon attempts.

#### References

1. https://www.cisecurity.org/white-papers/cis-password-policy-guide/

2. GRID: MS-00000009

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.10 Enforce Automatic Device Lockout on Portable End- User Devices<br>Enforce automatic device lockout following a predetermined threshold of local failed authentication attempts on portable end-user devices, where supported. For laptops, do not allow more than 20 failed authentication attempts; for tablets and smartphones, no more than 10 failed authentication attempts. Example implementations include Microsoft® InTune Device Lock and Apple® Configuration Profile maxFailedAttempts. |  | ● | ● |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

<a id="rec-1-2-3"></a>

### 1.2.3 Ensure 'Allow Administrator account lockout' is set to 'Enabled' (MS only) (Manual)

*PDF pages 59-60*

> **Derived for automation** (not CIS text): Allow Administrator account lockout = Enabled

#### Profile Applicability

- Level 1 - Member Server

#### Description

This policy setting determines whether the built-in Administrator account is subject to the following Account Lockout Policy settings: Account lockout duration, Account lockout threshold, and Reset account lockout counter. By default, this account is excluded from the account lockout controls and will never be locked out with repeated bad password attempts.

The recommended state for this setting is: `Enabled`.

**Note:** This setting applies only to OSes patched as of October 11, 2022 (see MS KB5020282).

#### Rationale

Enabling account lockout policies for the built-in Administrator account will reduce the likelihood of a successful brute force attack.

#### Impact

The built-in Administrator account will be subject to the policies in Section 1.2 Account Lockout Policy of this benchmark.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `Enabled`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Account Policies\Account Lockout Policies\Allow Administrator account lockout
```

#### Default Value

Disabled. (The built-in Administrator account is not subject to the account lockout policy.)

#### References

1. https://support.microsoft.com/en-us/topic/kb5020282-account-lockout-available-for-built-in-local-administrators-bce45c4d-f28d-43ad-b6fe-70156cb2dc00

2. GRID: MS-00000010

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.10 Enforce Automatic Device Lockout on Portable End- User Devices<br>Enforce automatic device lockout following a predetermined threshold of local failed authentication attempts on portable end-user devices, where supported. For laptops, do not allow more than 20 failed authentication attempts; for tablets and smartphones, no more than 10 failed authentication attempts. Example implementations include Microsoft® InTune Device Lock and Apple® Configuration Profile maxFailedAttempts. |  | ● | ● |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |
| v7 | 16.12 Monitor Attempts to Access Deactivated Accounts<br>Monitor attempts to access deactivated accounts through audit logging. |  | ● | ● |

<a id="rec-1-2-4"></a>

### 1.2.4 Ensure 'Reset account lockout counter after' is set to '15 or more minute(s)' (Automated)

*PDF pages 61-62*

> **Derived for automation** (not CIS text): Reset account lockout counter after = 15 or more minute(s)

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines the length of time before the Account lockout threshold resets to zero. The default value for this policy setting is Not Defined. If the Account lockout threshold is defined, this reset time must be less than or equal to the value for the Account lockout duration setting.

The recommended state for this setting is: `15 or more minute(s)`.

**Note:** Password Policy settings (section 1.1) and Account Lockout Policy settings (section 1.2) must be applied via the **Default Domain Policy** GPO in order to be globally in effect on **domain** user accounts as their default behavior. If these settings are configured in another GPO, they will only affect **local** user accounts on the computers that receive the GPO. However, custom exceptions to the default password policy and account lockout policy rules for specific domain users and/or groups can be defined using Password Settings Objects (PSOs), which are completely separate from Group Policy and most easily configured using Active Directory Administrative Center.

#### Rationale

If the account lockout policy is left at its default setting or configured with an excessively long interval, the environment may be vulnerable to denial-of-service (DoS) attacks. A threat actor could repeatedly attempt to login across multiple accounts, triggering lockouts and disrupting access.

Without a defined lockout threshold, administrators would need to manually reset affected accounts. However, by setting a reasonable lockout duration, accounts will automatically unlock after a specified period, reducing administrative overhead and maintaining security.

#### Impact

Users can accidentally lock themselves out of their accounts if they mistype their password multiple times.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To establish the recommended configuration via GP, set the following UI path to `15 or` `more minute(s)`:

```
Computer Configuration\Policies\Windows Settings\Security Settings\Account Policies\Account Lockout Policy\Reset account lockout counter after
```

#### Default Value

None, because this policy setting only has meaning when an Account lockout threshold is specified. When an Account lockout threshold is configured, Windows automatically suggests a value of 30 minutes.

#### References

1. https://www.cisecurity.org/white-papers/cis-password-policy-guide/

2. GRID: MS-00000011

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.10 Enforce Automatic Device Lockout on Portable End- User Devices<br>Enforce automatic device lockout following a predetermined threshold of local failed authentication attempts on portable end-user devices, where supported. For laptops, do not allow more than 20 failed authentication attempts; for tablets and smartphones, no more than 10 failed authentication attempts. Example implementations include Microsoft® InTune Device Lock and Apple® Configuration Profile maxFailedAttempts. |  | ● | ● |
| v7 | 16.5 Encrypt Transmittal of Username and Authentication Credentials<br>Ensure that all account usernames and authentication credentials are transmitted across networks using encrypted channels. |  | ● | ● |
