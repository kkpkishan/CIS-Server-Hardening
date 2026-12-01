# CIS Microsoft Windows Server 2003 Benchmark [imported] v3.1.0

[Back to index](../README.md)

## 1 Computer Configuration

## 1.1 Windows Settings

## 1.1.1 Security Settings

## 1.1.1.1 Account Policies

## 1.1.1.1.1 Kerberos Policy

<a id="rec-1-1-1-1-1-1"></a>

### 1.1.1.1.1.1 Configure 'Maximum lifetime for service ticket' (Manual)

*PDF pages 18-18*

> **Derived for automation** (not CIS text): Maximum lifetime for service ticket =

#### Profile Applicability

- Level 1 - Domain Controller

#### Description

This security setting determines the maximum amount of time (in minutes) that a granted session ticket can be used to access a particular service. The setting must be greater than 10 minutes and less than or equal to the setting for Maximum lifetime for user ticket. If a client presents an expired session ticket when it requests a connection to a server, the server returns an error message. The client must request a new session ticket from the Kerberos V5 Key Distribution Center (KDC). Once a connection is authenticated, however, it no longer matters whether the session ticket remains valid. Session tickets are used only to authenticate new connections with servers. Ongoing operations are not interrupted if the session ticket that is used to authenticate the connection expires during the connection. Default: 600 minutes (10 hours).

#### Rationale

If you configure the value for the Maximum lifetime for service ticket setting too high, then users might be able to access network resources outside of their logon hours. Also, users whose accounts were disabled might have continued access to network services with valid service tickets that were issued before their accounts were disabled.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Account Policies\Kerberos Policy\Maximum lifetime for service ticket
```

#### References

1. CCE-3237-5

<a id="rec-1-1-1-1-1-2"></a>

### 1.1.1.1.1.2 Configure 'Enforce user logon restrictions' (Manual)

*PDF pages 19-19*

> **Derived for automation** (not CIS text): Enforce user logon restrictions =

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

Kerberos policy settings determine Kerberos-related attributes of domain user accounts, such as the Maximum lifetime for user ticket and Enforce user logon restrictions settings. However, these policy settings are not used for stand-alone client computers because they do not participate in a domain.

#### Rationale

If you disable this policy setting, users could receive session tickets for services that they no longer have the right to use because the right was removed after they logged on.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Account Policies\Kerberos Policy\Enforce user logon restrictions
```

#### References

1. CCE-3700-2

<a id="rec-1-1-1-1-1-3"></a>

### 1.1.1.1.1.3 Configure 'Maximum lifetime for user ticket' (Manual)

*PDF pages 20-20*

> **Derived for automation** (not CIS text): Maximum lifetime for user ticket =

#### Profile Applicability

- Level 1 - Domain Controller

#### Description

This security setting determines the maximum amount of time (in hours) that a user's ticket-granting ticket (TGT) may be used. When a user's TGT expires, a new one must be requested or the existing one must be renewed. Default: 10 hours.

#### Rationale

If you configure the value for the Maximum lifetime for user ticket setting too high, then users might be able to access network resources outside of their logon hours. Also, users whose accounts were disabled might continue to have access to network services with valid service tickets that were issued before their accounts were disabled.

#### Impact

Reducing this setting from the default value reduces the likelihood that the TGT will be used to access resources that the user does not have rights to. However, it will require more frequent requests to the KDC for TGTs on behalf of users. Most KDCs can support a value of four hours without too much additional burden.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Account Policies\Kerberos Policy\Maximum lifetime for user ticket
```

#### References

1. CCE-3625-1

<a id="rec-1-1-1-1-1-4"></a>

### 1.1.1.1.1.4 Configure 'Maximum tolerance for computer clock synchronization' (Manual)

*PDF pages 21-22*

> **Derived for automation** (not CIS text): Maximum tolerance for computer clock synchronization =

#### Profile Applicability

- Level 1 - Domain Controller

#### Description

Many security services, especially authentication, rely on an accurate computer clock to perform their jobs. You should ensure computer time is accurate and that all servers in your organization use the same time source. The Windows Server 2003 W32Time service provides time synchronization for Windows Server 2003 and Microsoft Windows XPbased computers that run in an Active Directory domain. The W32Time service synchronizes the clocks of Windows Server 2003based computers with the domain controllers in a domain. This synchronization is necessary for the Kerberos protocol and other authentication protocols to work properly. To function correctly, a number of Windows Server family components rely on accurate and synchronized time. If the clocks are not synchronized on the clients, the Kerberos authentication protocol might deny access to users. Another important benefit that time synchronization provides is event correlation on all of the clients in your enterprise. Synchronized clocks on the clients in your environment ensure that you can correctly analyze events that take place in uniform sequence on those clients throughout the organization. The W32Time service uses the Network Time Protocol (NTP) to synchronize clocks on computers that run Windows Server 2003. In a Windows Server 2003 forest, time is synchronized by default in the following manner: . The primary domain controller (PDC) emulator operations master in the forest root domain is the authoritative time source for the organization. . All PDC operation masters in other domains in the forest follow the hierarchy of domains when they select a PDC emulator with which to synchronize their time. . All domain controllers in a domain synchronize their time with the PDC emulator operations master in their domain as their inbound time partner. . All member servers and client desktop computers use the authenticating domain controller as their inbound time partner. To ensure that the time is accurate, the PDC emulator in the forest root domain can be synchronized to an authoritative time source, such as a reliable NTP source or a highly accurate clock on your network. Note that NTP synchronization uses UDP port 123 traffic. Before you synchronize with an external server, you should weigh the benefits of opening this port against the potential security risk. Also, if you synchronize with an external server that you do not control, you risk configuring your servers with the incorrect time. The external server could be compromised or spoofed by an attacker to maliciously manipulate the clocks on your computers. As explained earlier, the Kerberos authentication protocol requires synchronized computer clocks. If they are not synchronized, a denial of service may occur.

#### Rationale

To prevent "replay attacks," the Kerberos authentication protocol uses time stamps as part of its protocol definition. For time stamps to work properly, the clocks of the client and the domain controller need to be closely synchronized. Because the clocks of two computers are often not synchronized, administrators can use this policy to establish the maximum acceptable difference to Kerberos between a client clock and a domain controller clock. If the difference between the client clock and the domain controller clock is less than the maximum time difference specified in this setting, any time stamp that is used in a session between the two computers is considered to be authentic.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Account Policies\Kerberos Policy\Maximum tolerance for computer clock synchronization
```

#### Default Value

5

#### References

1. CCE-3396-9

<a id="rec-1-1-1-1-1-5"></a>

### 1.1.1.1.1.5 Configure 'Maximum lifetime for user ticket renewal' (Manual)

*PDF pages 23-23*

> **Derived for automation** (not CIS text): Maximum lifetime for user ticket renewal =

#### Profile Applicability

- Level 1 - Domain Controller

#### Description

This policy setting determines the period of time (in days) during which a user's ticket-granting ticket (TGT) can be renewed. To prevent replay attacks, the Kerberos authentication protocol uses time stamps as part of its protocol definition. For time stamps to work properly, the clocks of the client and the domain controller need to be synchronized as closely as possible. Because the clocks of two computers are often not synchronized, administrators can use this policy to establish the maximum elapsed time within which a Kerberos negotiation must complete; the elapsed time is computed from the timestamps. The value of this setting limits the maximum time difference that can be tolerated between the domain controller and the client computer.

#### Rationale

If the value for the Maximum lifetime for user ticket renewal setting is too high, users might be able to renew very old user tickets.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Account Policies\Kerberos Policy\Maximum lifetime for user ticket renewal
```

#### References

1. CCE-7606-7

## 1.1.1.1.2 Account Lockout Policy

<a id="rec-1-1-1-1-2-1"></a>

### 1.1.1.1.2.1 Set 'Reset account lockout counter after' to '15' or more (Automated)

*PDF pages 25-26*

> **Derived for automation** (not CIS text): Reset account lockout counter after = 15

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines the length of time before the Account lockout threshold resets to zero. The default value for this policy setting is Not Defined. If the Account lockout threshold is defined, this reset time must be less than or equal to the value for the Account lockout duration setting.

If you leave this policy setting at its default value or configure the value to an interval that is too long, your environment could be vulnerable to a DoS attack. An attacker could maliciously perform a number of failed logon attempts on all users in the organization, which will lock out their accounts. If no policy were determined to reset the account lockout, it would be a manual task for administrators. Conversely, if a reasonable time value is configured for this policy setting, users would be locked out for a set period until all of the accounts are unlocked automatically.

#### Rationale

Users can accidentally lock themselves out of their accounts if they mistype their password multiple times. To reduce the chance of such accidental lockouts, the Reset account lockout counter after setting determines the number of minutes that must elapse before the counter that tracks failed logon attempts and triggers lockouts is reset to 0.

#### Impact

If you do not configure this policy setting or if the value is configured to an interval that is too long, a denial of service (DoS) attack could occur. An attacker could maliciously attempt to log on to each user's account numerous times and lock out their accounts as described in the preceding paragraphs. If you do not configure the Reset account lockout counter after setting, administrators would have to manually unlock all accounts. If you configure this policy setting to a reasonable value the users would be locked out for some period, after which their accounts would unlock automatically. Be sure that you notify users of the values used for this policy setting so that they will wait for the lockout timer to expire before they call the help desk about their inability to log on.

#### Audit

Using Group Policy Management Console, or a similar tool, navigate to the following path and check whether `Reset account lockout counter` after is set to `15` or more.

```
Computer Configuration\Windows Settings\Security Settings\Account Policies\Account Lockout Policy\Reset account lockout counter after
```

#### Remediation

Navigate to the Group Policy UI path expressed in the Audit procedure and set `Reset` `account lockout counter after` as recommended.

#### References

1. CCE-3574-1

<a id="rec-1-1-1-1-2-2"></a>

### 1.1.1.1.2.2 Set 'Account lockout duration' to '15' or greater (Automated)

*PDF pages 27-28*

> **Derived for automation** (not CIS text): Account lockout duration = 15

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines the length of time that must pass before a locked account is unlocked and a user can try to log on again. The setting does this by specifying the number of minutes a locked out account will remain unavailable. If the value for this policy setting is configured to 0, locked out accounts will remain locked out until an administrator manually unlocks them.

Although it might seem like a good idea to configure the value for this policy setting to a high value, such a configuration will likely increase the number of calls that the help desk receives to unlock accounts locked by mistake. Users should be aware of the length of time a lock remains in place, so that they realize they only need to call the help desk if they have an extremely urgent need to regain access to their computer.

#### Rationale

A denial of service (DoS) condition can be created if an attacker abuses the Account lockout threshold and repeatedly attempts to log on with a specific account. Once you configure the Account lockout threshold setting, the account will be locked out after the specified number of failed attempts. If you configure the Account lockout duration setting to 0, then the account will remain locked out until an administrator unlocks it manually.

#### Impact

Although it may seem like a good idea to configure this policy setting to never automatically unlock an account, such a configuration can increase the number of requests that your organization's help desk receives to unlock accounts that were locked by mistake.

#### Audit

Using Group Policy Management Console, or a similar tool, navigate to the following path and check whether `Account lockout duration` is set to `15` or more.

```
Computer Configuration\Windows Settings\Security Settings\Account Policies\Account Lockout Policy\Account lockout duration
```

#### Remediation

Navigate to the Group Policy UI path expressed in the Audit procedure and set `Account` `lockout duration` as recommended.

#### References

1. CCE-2627-8

<a id="rec-1-1-1-1-2-3"></a>

### 1.1.1.1.2.3 Set 'Account lockout threshold' is set to '6' or fewer (Automated)

*PDF pages 29-30*

> **Derived for automation** (not CIS text): Account lockout threshold = 6

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines the number of failed logon attempts before a lock occurs. Authorized users can lock themselves out of an account by mistyping their password or by remembering it incorrectly, or by changing their password on one computer while logged on to another computer. The computer with the incorrect password will continuously try to authenticate the user, and because the password it uses to authenticate is incorrect, a lock occurs. To avoid accidental lockout of authorized users, set the account lockout threshold to a high number. The default value for this policy setting is 0 invalid logon attempts, which disables the account lockout feature.

Because it is possible for an attacker to use this lockout state as a denial of service (DoS) by triggering a lockout on a large number of accounts, your organization should determine whether to use this policy setting based on identified threats and the risks you want to mitigate. There are two options to consider for this policy setting.

- Configure the value for Account lockout threshold to 0 to ensure that accounts will not be locked out. This setting value will prevent a DoS attack that attempts to lock out accounts in your organization. It will also reduce help desk calls, because users will not be able to lock themselves out of their accounts accidentally. However, this setting value will not prevent a brute force attack. The following defenses should also be considered:

- A password policy that forces all users to have complex passwords made up of 8 or more characters.

- A robust auditing mechanism, which will alert administrators when a series of account lockouts occurs in the environment. For example, the auditing solution should monitor for security event 539, which is a logon failure. This event identifies that there was a lock on the account at the time of the logon attempt.

The second option is:

- Configure the value for Account lockout threshold to a value that provides users with the ability to mistype their password several times, but locks out the account if a brute force password attack occurs. This configuration will prevent accidental account lockouts and reduce help desk calls, but will not prevent a DoS attack.

#### Rationale

Password attacks can use automated methods to try millions of password combinations for any user account. The effectiveness of such attacks can be almost eliminated if you limit the number of failed logons that can be performed.

However, a denial of service (DoS) attack could be performed on a domain that has an account lockout threshold configured. An attacker could programmatically attempt a series of password attacks against all users in the organization. If the number of attempts is greater than the account lockout threshold, the attacker might be able to lock out every account.

#### Impact

If this policy setting is enabled, a locked-out account will not be usable until it is reset by an administrator or until the account lockout duration expires. This setting will likely generate a number of additional help desk calls. In fact, locked accounts cause the greatest number of calls to the help desk in many organizations.

If you enforce this setting an attacker could cause a denial of service condition by deliberately generating failed logons for multiple user, therefore you should also configure the Account Lockout Duration to a relatively low value such as 15 minutes.

If you configure the Account Lockout Threshold to 0, there is a possibility that an attacker's attempt to discover passwords with a brute force password attack might go undetected if a robust audit mechanism is not in place.

#### Audit

Using Group Policy Management Console, or a similar tool, navigate to the following path and check whether `Account lockout threshold` is set to 6 or less.

```
Computer Configuration\Windows Settings\Security Settings\Account Policies\Account Lockout Policy\Account lockout threshold
```

#### Remediation

Navigate to the Group Policy UI path expressed in the Audit procedure and set `Account` `lockout threshold` as recommended.

#### References

1. CCE-3551-9

## 1.1.1.1.3 Password Policy

<a id="rec-1-1-1-1-3-1"></a>

### 1.1.1.1.3.1 Set 'Maximum password age' to '60' or less (Automated)

*PDF pages 32-33*

> **Derived for automation** (not CIS text): Maximum password age = 60

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting defines how long a user can use their password before it expires.

Values for this policy setting range from 0 to 999 days. If you set the value to 0, the password will never expire. The default value for this policy setting is 42 days.

Because attackers can crack passwords, the more frequently you change the password the less opportunity an attacker has to use a cracked password. However, the lower this value is set, the higher the potential for an increase in calls to help desk support due to users having to change their password or forgetting which password is current.

#### Rationale

The longer a password exists the higher the likelihood that it will be compromised by a brute force attack, by an attacker gaining general knowledge about the user, or by the user sharing the password. Configuring the Maximum password age setting to 0 so that users are never required to change their passwords is a major security risk because that allows a compromised password to be used by the malicious user for as long as the valid user is authorized access.

#### Impact

If the Maximum password age setting is too low, users are required to change their passwords very often. Such a configuration can reduce security in the organization, because users might write their passwords in an insecure location or lose them. If the value for this policy setting is too high, the level of security within an organization is reduced because it allows potential attackers more time in which to discover user passwords or to use compromised accounts.

#### Audit

Using Group Policy Management Console, or a similar tool, navigate to the following path and check whether `Maximum password age` is set to 60 or less.

```
Computer Configuration\Windows Settings\Security Settings\Account Policies\Password Policy\Maximum password age
```

#### Remediation

Navigate to the Group Policy UI path expressed in the Audit procedure and set `Maximum` `password age` as recommended.

#### References

1. CCE-3530-3

<a id="rec-1-1-1-1-3-2"></a>

### 1.1.1.1.3.2 Set 'Enforce password history' to '24' or more (Automated)

*PDF pages 34-35*

> **Derived for automation** (not CIS text): Enforce password history = 24

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines the number of renewed, unique passwords that have to be associated with a user account before you can reuse an old password. The value for this policy setting must be between 0 and 24 passwords. The default value for Windows Vista is 0 passwords, but the default setting in a domain is 24 passwords. To maintain the effectiveness of this policy setting, use the Minimum password age setting to prevent users from repeatedly changing their password.

#### Rationale

The longer a user uses the same password, the greater the chance that an attacker can determine the password through brute force attacks. Also, any accounts that may have been compromised will remain exploitable for as long as the password is left unchanged. If password changes are required but password reuse is not prevented, or if users continually reuse a small number of passwords, the effectiveness of a good password policy is greatly reduced.

If you specify a low number for this policy setting, users will be able to use the same small number of passwords repeatedly. If you do not also configure the Minimum password age setting, users might repeatedly change their passwords until they can reuse their original password.

#### Impact

The major impact of this configuration is that users must create a new password every time they are required to change their old one. If users are required to change their passwords to new unique values, there is an increased risk of users who write their passwords somewhere so that they do not forget them. Another risk is that users may create passwords that change incrementally (for example, password01, password02, and so on) to facilitate memorization but make them easier to guess. Also, an excessively low value for the Minimum password age setting will likely increase administrative overhead, because users who forget their passwords might ask the help desk to reset them frequently.

#### Audit

Using Group Policy Management Console, or a similar tool, navigate to the following path and check whether `Enforce password history` is set to a value of `24` or greater.

```
Computer Configuration\Windows Settings\Security Settings\Account Policies\Password Policy\Enforce password history
```

#### Remediation

Navigate to the Group Policy UI path expressed in the Audit procedure and set `Enforce` `password history` as recommended.

#### References

1. CCE-3446-2

<a id="rec-1-1-1-1-3-3"></a>

### 1.1.1.1.3.3 Set 'Store passwords using reversible encryption' to 'Disabled' (Automated)

*PDF pages 36-36*

> **Derived for automation** (not CIS text): Store passwords using reversible encryption = Disabled

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines whether the operating system stores passwords in a way that uses reversible encryption, which provides support for application protocols that require knowledge of the user's password for authentication purposes. Passwords that are stored with reversible encryption are essentially the same as plaintext versions of the passwords.

#### Rationale

Enabling this policy setting allows the operating system to store passwords in a weaker format that is much more susceptible to compromise and weakens your system security.

#### Impact

If your organization uses either the CHAP authentication protocol through remote access or IAS services or Digest Authentication in IIS, you must configure this policy setting to Enabled. This setting is extremely dangerous to apply through Group Policy on a user-by-user basis, because it requires the appropriate user account object to be opened in Active Directory Users and Computers.

#### Audit

Using Group Policy Management Console, or a similar tool, navigate to the following path and check whether `Store passwords using reversible encryption` is set to `Disabled`.

```
Computer Configuration\Windows Settings\Security Settings\Account Policies\Password Policy\Store passwords using reversible encryption
```

#### Remediation

Navigate to the Group Policy UI path expressed in the Audit procedure and set `Store` `passwords using reversible encryption` as recommended.

#### References

1. CCE-2644-3

<a id="rec-1-1-1-1-3-4"></a>

### 1.1.1.1.3.4 Set 'Minimum password age' to '1' or more (Automated)

*PDF pages 37-38*

> **Derived for automation** (not CIS text): Minimum password age = 1

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines the number of days that you must use a password before you can change it. The range of values for this policy setting is between 1 and 999 days. (You may also set the value to 0 to allow immediate password changes.) The default value for this setting is 0 days.

#### Rationale

Users may have favorite passwords that they like to use because they are easy to remember and they believe that their password choice is secure from compromise. Unfortunately, passwords are compromised and if an attacker is targeting a specific individual user account, with foreknowledge of data about that user, reuse of old passwords can cause a security breach. To address password reuse a combination of security settings is required. Using this policy setting with the Enforce password history setting prevents the easy reuse of old passwords. For example, if you configure the Enforce password history setting to ensure that users cannot reuse any of their last 12 passwords, they could change their password 13 times in a few minutes and reuse the password they started with, unless you also configure the Minimum password age setting to a number that is greater than 0. You must configure this policy setting to a number that is greater than 0 for the Enforce password history setting to be effective.

#### Impact

If an administrator sets a password for a user but wants that user to change the password when the user first logs on, the administrator must select the User must change password at next logon check box, or the user will not be able to change the password until the next day.

#### Audit

Using Group Policy Management Console, or a similar tool, navigate to the following path and check whether `Minimum password age` is set to `1` or more.

```
Computer Configuration\Windows Settings\Security Settings\Account Policies\Password Policy\Minimum password age
```

#### Remediation

Navigate to the Group Policy UI path expressed in the Audit procedure and set `Minimum` `password age` as recommended.

#### Default Value

0

#### References

1. CCE-3548-5

<a id="rec-1-1-1-1-3-5"></a>

### 1.1.1.1.3.5 Set 'Password must meet complexity requirements' to 'Enabled' (Automated)

*PDF pages 39-40*

> **Derived for automation** (not CIS text): Password must meet complexity requirements = Enabled

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting checks all new passwords to ensure that they meet basic requirements for strong passwords.

When this policy is enabled, passwords must meet the following minimum requirements:

- Not contain the user's account name or parts of the user's full name that exceed two consecutive characters

- Be at least six characters in length

- Contain characters from three of the following four categories:

- English uppercase characters (A through Z)

- English lowercase characters (a through z)

- Base 10 digits (0 through 9)

- Non-alphabetic characters (for example, !, $, #, %)

- A catch-all category of any Unicode character that does not fall under the previous four categories. This fifth category can be regionally specific.

Each additional character in a password increases its complexity exponentially. For instance, a seven-character, all lower-case alphabetic password would have 267 (approximately 8 x 109 or 8 billion) possible combinations. At 1,000,000 attempts per second (a capability of many password-cracking utilities), it would only take 133 minutes to crack. A seven-character alphabetic password with case sensitivity has 527 combinations. A seven-character case-sensitive alphanumeric password without punctuation has 627 combinations. An eight-character password has 268 (or 2 x 1011) possible combinations. Although this might seem to be a large number, at 1,000,000 attempts per second it would take only 59 hours to try all possible passwords. Remember, these times will significantly increase for passwords that use ALT characters and other special keyboard characters such as "!" or "@". Proper use of the password settings can help make it difficult to mount a brute force attack.

#### Rationale

Passwords that contain only alphanumeric characters are extremely easy to discover with several publicly available tools.

#### Impact

If the default password complexity configuration is retained, additional help desk calls for locked-out accounts could occur because users might not be accustomed to passwords that contain non-alphabetic characters. However, all users should be able to comply with the complexity requirement with minimal difficulty.

If your organization has more stringent security requirements, you can create a custom version of the Passfilt.dll file that allows the use of arbitrarily complex password strength rules. For example, a custom password filter might require the use of non-upper row characters. (Upper row characters are those that require you to hold down the SHIFT key and press any of the digits between 1 and 0.) A custom password filter might also perform a dictionary check to verify that the proposed password does not contain common dictionary words or fragments.

Also, the use of ALT key character combinations can greatly enhance the complexity of a password. However, such stringent password requirements can result in unhappy users and an extremely busy help desk. Alternatively, your organization could consider a requirement for all administrator passwords to use ALT characters in the 0128â€“0159 range. (ALT characters outside of this range can represent standard alphanumeric characters that would not add additional complexity to the password.)

#### Audit

Using Group Policy Management Console, or a similar tool, navigate to the following path and check whether `Password must meet complexity requirements` is set to `Enabled`.

```
Computer Configuration\Windows Settings\Security Settings\Account Policies\Password Policy\Password must meet complexity requirements
```

#### Remediation

Navigate to the Group Policy UI path expressed in the Audit procedure and set `Password must meet complexity requirements` as recommended.

#### References

1. CCE-3442-1

<a id="rec-1-1-1-1-3-6"></a>

### 1.1.1.1.3.6 Set 'Minimum password length' to '14' or more (Automated)

*PDF pages 41-42*

> **Derived for automation** (not CIS text): Minimum password length = 14

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines the least number of characters that make up a password for a user account. There are many different theories about how to determine the best password length for an organization, but perhaps "pass phrase" is a better term than "password." In Microsoft Windows 2000 or later, pass phrases can be quite long and can include spaces. Therefore, a phrase such as "I want to drink a $5 milkshake" is a valid pass phrase; it is a considerably stronger password than an 8 or 10 character string of random numbers and letters, and yet is easier to remember. Users must be educated about the proper selection and maintenance of passwords, especially with regard to password length.

In enterprise environments, ensure that the value for the Minimum password length setting is configured to 8 characters. This policy setting is long enough to provide adequate security. In high security environments, configure the value to 12 characters.

#### Rationale

Types of password attacks include dictionary attacks (which attempt to use common words and phrases) and brute force attacks (which try every possible combination of characters). Also, attackers sometimes try to obtain the account database so they can use tools to discover the accounts and passwords.

#### Impact

Requirements for extremely long passwords can actually decrease the security of an organization, because users might leave the information in an insecure location or lose it. If very long passwords are required, mistyped passwords could cause account lockouts and increase the volume of help desk calls. If your organization has issues with forgotten passwords due to password length requirements, consider teaching your users about pass phrases, which are often easier to remember and, due to the larger number of character combinations, much harder to discover.

Note: Older versions of Windows such as Windows 98 and Windows NT® 4.0 do not support passwords that are longer than 14 characters. Computers that run these older operating systems are unable to authenticate with computers or domains that use accounts that require long passwords.

#### Audit

Using Group Policy Management Console, or a similar tool, navigate to the following path and check whether `Minimum password length` is set to `14` or more.

```
Computer Configuration\Windows Settings\Security Settings\Account Policies\Password Policy\Minimum password length
```

#### Remediation

Navigate to the Group Policy UI path expressed in the Audit procedure and set `Minimum` `password length` as recommended.

#### References

1. CCE-3424-9

## 1.1.1.2 Local Policies

## 1.1.1.2.1 Security Options

<a id="rec-1-1-1-2-1-1"></a>

### 1.1.1.2.1.1 Set 'Domain controller: Allow server operators to schedule tasks' to 'Disabled' (Automated)

*PDF pages 44-45*

> **Derived for automation** (not CIS text): Domain controller: Allow server operators to schedule tasks = Disabled; HKLM\System\CurrentControlSet\Control\Lsa:SubmitControl

#### Profile Applicability

- Level 1 - Domain Controller

#### Description

This policy setting determines whether members of the Server Operators group are allowed to submit jobs by means of the AT schedule facility. The impact of this policy setting configuration should be small for most organizations. Users, including those in the Server Operators group, will still be able to create jobs by means of the Task Scheduler Wizard, but those jobs will run in the context of the account with which the user authenticates when they set up the job. Note: An AT Service Account can be modified to select a different account rather than the LOCAL SYSTEM account. To change the account, open System Tools, click Scheduled Tasks, and then click Accessories folder. Then click AT Service Account on the Advanced menu.

#### Rationale

If you enable this policy setting, jobs that are created by server operators by means of the AT service will execute in the context of the account that runs that service. By default, that is the local SYSTEM account. If you enable this policy setting, server operators could perform tasks that SYSTEM is able to do but that they would typically not be able to do, such as add their account to the local Administrators group.

#### Impact

The impact should be small for most organizations. Users (including those in the Server Operators group) will still be able to create jobs by means of the Task Scheduler Wizard. However, those jobs will run in the context of the account that the user authenticates with when setting up the job.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa:SubmitControl
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `0`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Domain controller: Allow server operators to schedule tasks
```

#### References

1. CCE-3479-3

<a id="rec-1-1-1-2-1-2"></a>

### 1.1.1.2.1.2 Set 'Accounts: Guest account status' to 'Disabled' (Automated)

*PDF pages 46-47*

> **Derived for automation** (not CIS text): Accounts: Guest account status = Disabled

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines whether the Guest account is enabled or disabled. The Guest account allows unauthenticated network users to gain access to the system. Note that this setting will have no impact when applied to the domain controller organizational unit via group policy because domain controllers have no local account database. It can be configured at the domain level via group policy, similar to account lockout and password policy settings.

#### Rationale

The default Guest account allows unauthenticated network users to log on as Guest with no password. These unauthorized users could access any resources that are accessible to the Guest account over the network. This capability means that any network shares with permissions that allow access to the Guest account, the Guests group, or the Everyone group will be accessible over the network, which could lead to the exposure or corruption of data.

#### Impact

All network users will need to authenticate before they can access shared resources. If you disable the Guest account and the Network Access: Sharing and Security Model option is set to Guest Only, network logons, such as those performed by the Microsoft Network Server (SMB Service), will fail. This policy setting should have little impact on most organizations because it is the default setting in Microsoft Windows® 2000, Windows XP, and later versions of Windows.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `0`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Accounts: Guest account status
```

#### References

1. CCE-2908-2

<a id="rec-1-1-1-2-1-3"></a>

### 1.1.1.2.1.3 Set 'Accounts: Limit local account use of blank passwords to console logon only' to 'Enabled' (Automated)

*PDF pages 48-49*

> **Derived for automation** (not CIS text): Accounts: Limit local account use of blank passwords to console logon only = Enabled; HKLM\System\CurrentControlSet\Control\Lsa:LimitBlankPasswordUse

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether local accounts that are not password protected can be used to log on from locations other than the physical computer console. If you enable this policy setting, local accounts that have blank passwords will not be able to log on to the network from remote client computers. Such accounts will only be able to log on at the keyboard of the computer.

#### Rationale

Blank passwords are a serious threat to computer security and should be forbidden through both organizational policy and suitable technical measures. In fact, the default settings for Windows Server 2003 Active Directory® directory service domains require complex passwords of at least seven characters. However, if users with the ability to create new accounts bypass your domain-based password policies, they could create accounts with blank passwords. For example, a user could build a stand-alone computer, create one or more accounts with blank passwords, and then join the computer to the domain. The local accounts with blank passwords would still function. Anyone who knows the name of one of these unprotected accounts could then use it to log on.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa:LimitBlankPasswordUse
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `1`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Accounts: Limit local account use of blank passwords to console logon only
```

#### Default Value

Not defined

#### References

1. CCE-3357-1

<a id="rec-1-1-1-2-1-4"></a>

### 1.1.1.2.1.4 Set 'Domain controller: Refuse machine account password changes' to 'Disabled' (Automated)

*PDF pages 50-50*

> **Derived for automation** (not CIS text): Domain controller: Refuse machine account password changes = Disabled; HKLM\System\CurrentControlSet\Services\Netlogon\Parameters:RefusePasswordChange

#### Profile Applicability

- Level 1 - Domain Controller

#### Description

This security setting determines whether domain controllers will refuse requests from member computers to change computer account passwords. By default, member computers change their computer account passwords every 30 days. If enabled, the domain controller will refuse computer account password change requests. If it is enabled, this setting does not allow a domain controller to accept any changes to a computer account's password. Default: This policy is not defined, which means that the system treats it as Disabled.

#### Rationale

If you enable this policy setting on all domain controllers in a domain, domain members will not be able to change their computer account passwords, and those passwords will be more susceptible to attack.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Netlogon\Parameters:RefusePasswordChange
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `0`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Domain controller: Refuse machine account password changes
```

#### References

1. CCE-3605-3

<a id="rec-1-1-1-2-1-5"></a>

### 1.1.1.2.1.5 Set 'Accounts: Administrator account status' to 'Disabled' (Automated)

*PDF pages 51-52*

> **Derived for automation** (not CIS text): Accounts: Administrator account status = Disabled

#### Profile Applicability

- Level 1 - Member Server

#### Description

This policy setting enables or disables the Administrator account during normal operation. When a computer is booted into safe mode, the Administrator account is always enabled, regardless of how this setting is configured. Note that this setting will have no impact when applied to the domain controller organizational unit via group policy because domain controllers have no local account database. It can be configured at the domain level via group policy, similar to account lockout and password policy settings.

#### Rationale

In some organizations, it can be a daunting management challenge to maintain a regular schedule for periodic password changes for local accounts. Therefore, you may want to disable the built-in Administrator account instead of relying on regular password changes to protect it from attack. Another reason to disable this built-in account is that it cannot be locked out no matter how many failed logons it accrues, which makes it a prime target for brute force attacks thattempt to guess passwords. Also, this account has a well-known security identifier (SID) and there are third-party tools that allow authentication by using the SID rather than the account name. This capability means that even if you rename the Administrator account, an attacker could launch a brute force attack by using the SID to log on.

#### Impact

Maintenance issues can arise under certain circumstances if you disable the Administrator account. For example, if the secure channel between a member computer and the domain controller fails in a domain environment for any reason and there is no other local Administrator account, you must restart in safe mode to fix the problem that broke the secure channel. If the current Administrator password does not meet the password requirements, you will not be able to re-enable the Administrator account after it is disabled. If this situation occurs, another member of the Administrators group must set the password on the Administrator account with the Local Users and Groups tool.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `0`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Accounts: Administrator account status
```

#### Default Value

Enabled

#### References

1. CCE-8049-9

<a id="rec-1-1-1-2-1-6"></a>

### 1.1.1.2.1.6 Set 'System objects: Default owner for objects created by members of the Administrators group' to 'Object creator' (Automated)

*PDF pages 53-54*

> **Derived for automation** (not CIS text): System objects: Default owner for objects created by members of the Administrators group = Object creator; HKLM\System\CurrentControlSet\Control\Lsa:nodefaultadminowner

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether the Administrators group or an object creator is the default owner of any system objects that are created. When system objects are created, the ownership will reflect which account created the object rather than the more generic Administrators group.

#### Rationale

If you configure this policy setting to Administrators group, it will be impossible to hold individuals accountable for the creation of new system objects.

#### Impact

When system objects are created, the ownership will reflect which account created the object instead of the more generic Administrators group. A consequence of this policy setting is that objects will become orphaned when user accounts are deleted. For example, when a member of the information technology group leaves, any objects that they created anywhere in the domain will have no owner. This situation could become an administrative burden as administrators have to manually take ownership of orphaned objects to update their permissions. This potential burden can be minimized if you can ensure that Full Control is always assigned to new objects for a domain group such as Domain Admins.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa:nodefaultadminowner
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `1`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\System objects: Default owner for objects created by members of the Administrators group
```

#### Default Value

Administrators

#### References

1. CCE-2947-0

<a id="rec-1-1-1-2-1-7"></a>

### 1.1.1.2.1.7 Set 'Network access: Shares that can be accessed anonymously' to 'None' (Automated)

*PDF pages 55-56*

> **Derived for automation** (not CIS text): Network access: Shares that can be accessed anonymously = None; HKLM\System\CurrentControlSet\Services\LanManServer\Parameters:NullSessionShares

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines which network shares can be accessed by anonymous users. The default configuration for this policy setting has little effect because all users have to be authenticated before they can access shared resources on the server. Note: It can be very dangerous to add other shares to this Group Policy setting. Any network user can access any shares that are listed, which could exposure or corrupt sensitive data. Note: When you configure this setting you specify a list of one or more objects. The delimiter used when entering the list is a line feed or carriage return, that is, type the first object on the list, press the Enter button, type the next object, press Enter again, etc. The setting value is stored as a comma-delimited list in group policy security templates. It is also rendered as a comma-delimited list in Group Policy Editor's display pane and the Resultant Set of Policy console. It is recorded in the registry as a line-feed delimited list in a REG_MULTI_SZ value.

#### Rationale

It is very dangerous to enable this setting. Any shares that are listed can be accessed by any network user, which could lead to the exposure or corruption of sensitive data.

#### Impact

There should be little impact because this is the default configuration. Only authenticated users will have access to shared resources on the server.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\LanManServer\Parameters:NullSessionShares
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `None`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Shares that can be accessed anonymously
```

#### Default Value

COMCFG DFS$

#### References

1. CCE-3592-3

<a id="rec-1-1-1-2-1-8"></a>

### 1.1.1.2.1.8 Set 'Interactive logon: Smart card removal behavior' to 'Lock Workstation' (Automated)

*PDF pages 57-58*

> **Derived for automation** (not CIS text): Interactive logon: Smart card removal behavior = Lock Workstation; HKLM\Software\Microsoft\Windows NT\CurrentVersion\Winlogon:scremoveoption

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines what happens when the smart card for a logged-on user is removed from the smart card reader.

#### Rationale

Users sometimes forget to lock their workstations when they are away from them, allowing the possibility for malicious users to access their computers. If smart cards are used for authentication, the computer should automatically lock itself when the card is removed to ensure that only the user with the smart card is accessing resources using those credentials..

#### Impact

If you select Force Logoff, users will have to re-insert their smart cards and re-enter their PINs when they return to their workstations. Enforcing this setting on computers used by people who must log onto multiple computers in order to perform their duties could be frustrating and lower productivity. For example, if network administrators are limited to a single account but need to log into several computers simultaneously in order to effectively manage the network enforcing this setting will limit them to logging onto one computer at a time. For these reasons it is recommended that this setting only be enforced on workstations used for purposes commonly associated with typical users such as document creation and email.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows NT\CurrentVersion\Winlogon:scremoveoption
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `1`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Interactive logon: Smart card removal behavior
```

#### References

1. CCE-3674-9

<a id="rec-1-1-1-2-1-9"></a>

### 1.1.1.2.1.9 Set 'Network security: Minimum session security for NTLM SSP based (including secure RPC) clients' to 'Require message integrity,Require message confidentiality,Require NTLMv2 session security,Require 128-bit encryption' (Automated)

*PDF pages 59-60*

> **Derived for automation** (not CIS text): Network security: Minimum session security for NTLM SSP based (including secure RPC) clients = Require message integrity,Require message confidentiality,Require NTLMv2 session security,Require 128-bit encryption; HKLM\System\CurrentControlSet\Control\Lsa\MSV1_0:NTLMMinClientSec

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines which behaviors are allowed for applications using the NTLM Security Support Provider (SSP). The SSP Interface (SSPI) is used by applications that need authentication services. The setting does not modify how the authentication sequence works but instead require certain behaviors in applications that use the SSPI. The possible values for the Network security: Minimum session security for NTLM SSP based (including secure RPC) clients setting are: . Require message confidentiality. This option is only available in Windows XP and Windows Server 2003, the connection will fail if encryption is not negotiated. Encryption converts data into a form that is not readable until decrypted. . Require message integrity. This option is only available in Windows XP and Windows Server 2003, the connection will fail if message integrity is not negotiated. The integrity of a message can be assessed through message signing. Message signing proves that the message has not been tampered with; it attaches a cryptographic signature that identifies the sender and is a numeric representation of the contents of the message. . Require 128-bit encryption. The connection will fail if strong encryption (128-bit) is not negotiated. . Require NTLMv2 session security. The connection will fail if the NTLMv2 protocol is not negotiated. . Not Defined.

#### Rationale

You can enable all of the options for this policy setting to help protect network traffic that uses the NTLM Security Support Provider (NTLM SSP) from being exposed or tampered with by an attacker who has gained access to the same network. In other words, these options help protect against man-in-the-middle attacks.

#### Impact

Client applications that are enforcing these settings will be unable to communicate with older servers that do not support them. This setting could impact Windows Clustering when applied to servers running Windows Server 2003, see "How to apply more restrictive security settings on a Windows Server 2003-based cluster server" at http://support.microsoft.com/default.aspx?scid=kb;en-us;891597 and "You receive an "Error 0x8007042b" error message when you add or join a node to a cluster if you use NTLM version 2 in Windows Server 2003" at http://support.microsoft.com/kb/890761/ for more information on possible issues and how to resolve them.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa\MSV1_0:NTLMMinClientSec
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `537395248`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network security: Minimum session security for NTLM SSP based (including secure RPC) clients
```

#### Default Value

No minimum

#### References

1. CCE-3614-5

<a id="rec-1-1-1-2-1-10"></a>

### 1.1.1.2.1.10 Set 'Devices: Prevent users from installing printer drivers' to 'Enabled' (Automated)

*PDF pages 61-62*

> **Derived for automation** (not CIS text): Devices: Prevent users from installing printer drivers = Enabled; HKLM\System\CurrentControlSet\Control\Print\Providers\LanMan Print Services\Servers:AddPrinterDrivers

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

It is feasible for a attacker to disguise a Trojan horse program as a printer driver. The program may appear to users as if they must use it to print, but such a program could unleash malicious code on your computer network. To reduce the possibility of such an event, only administrators should be allowed to install printer drivers. However, because laptops are mobile devices, laptop users may occasionally need to install a printer driver from a remote source to continue their work. Therefore, this policy setting should be disabled for laptop users, but always enabled for desktop users.

#### Rationale

It may be appropriate in some organizations to allow users to install printer drivers on their own workstations. However, you should allow only Administrators, not users, to do so on servers, because printer driver installation on a server may unintentionally cause the computer to become less stable. A malicious user could install inappropriate printer drivers in a deliberate attempt to damage the computer, or a user might accidentally install malicious software that masquerades as a printer driver.

#### Impact

Only users with Administrative, Power User, or Server Operator privileges will be able to install printers on the servers. If this policy setting is enabled but the driver for a network printer already exists on the local computer, users can still add the network printer.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Print\Providers\LanMan Print Services\Servers:AddPrinterDrivers
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `1`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Devices: Prevent users from installing printer drivers
```

#### Default Value

Enabled

#### References

1. CCE-3769-7

<a id="rec-1-1-1-2-1-11"></a>

### 1.1.1.2.1.11 Set 'Devices: Unsigned driver installation behavior' to 'Warn but allow installation' (Automated)

*PDF pages 63-64*

> **Derived for automation** (not CIS text): Devices: Unsigned driver installation behavior = Warn but allow installation; HKLM\Software\Microsoft\Driver Signing:Policy

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines what happens when an attempt is made to install a device driver (by means of Setup API) that has not been approved and signed by the Windows Hardware Quality Lab (WHQL). Depending on how you configure it, this policy setting will prevent the installation of unsigned drivers or warn the administrator that an unsigned driver is about to be installed. The Devices: Unsigned driver installation behavior setting can be used to prevent the installation of drivers that have not been certified to run on Windows Server 2003 with SP1. One potential problem with this configuration is that unattended installation scripts will fail when they attempt to install unsigned drivers.

#### Rationale

This policy setting will not prevent a method that is used by some attack tools in which malicious .sys files are copied and registered to start as system services.

#### Impact

Users with sufficient privileges to install device drivers will be able to install unsigned device drivers. However, this capability could result in stability problems for servers. Another potential problem with a Warn but allow installation configuration is that unattended installation scripts will fail if they attempt to install unsigned drivers.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Driver Signing:Policy
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `01`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Devices: Unsigned driver installation behavior
```

#### References

1. CCE-3787-9

<a id="rec-1-1-1-2-1-12"></a>

### 1.1.1.2.1.12 Set 'Recovery console: Allow floppy copy and access to all drives and all folders' to 'Disabled' (Automated)

*PDF pages 65-65*

> **Derived for automation** (not CIS text): Recovery console: Allow floppy copy and access to all drives and all folders = Disabled; HKLM\Software\Microsoft\Windows NT\CurrentVersion\Setup\RecoveryConsole:setcommand

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting makes the Recovery Console SET command available, which allows you to set the following recovery console environment variables: . AllowWildCards. Enables wildcard support for some commands (such as the DEL command). . AllowAllPaths. Allows access to all files and folders on the computer. . AllowRemovableMedia. Allows files to be copied to removable media, such as a floppy disk. . NoCopyPrompt. Does not prompt when overwriting an existing file.

#### Rationale

An attacker who can cause the system to restart into the Recovery Console could steal sensitive data and leave no audit or access trail.

#### Impact

Users who have started a server through the Recovery Console and logged in with the built-in Administrator account will not be able to copy files and folders to a floppy disk.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows NT\CurrentVersion\Setup\RecoveryConsole:setcommand
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `0`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Recovery console: Allow floppy copy and access to all drives and all folders
```

#### References

1. CCE-3676-4

<a id="rec-1-1-1-2-1-13"></a>

### 1.1.1.2.1.13 Set 'MSS: (DisableSavePassword) Prevent the dial- up password from being saved (recommended)' to 'Enabled' (Automated)

*PDF pages 66-67*

> **Derived for automation** (not CIS text): MSS: (DisableSavePassword) Prevent the dial- up password from being saved (recommended) = Enabled; HKLM\SYSTEM\CurrentControlSet\Services\RasMan\Parameters:DisableSavePassword; HKLM\System\CurrentControlSet\Services\LanmanServer\ Parameters\ subkey

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This entry appears as MSS: (DisableSavePassword) Prevent the dial-up password from being saved (recommended) in the SCE. By default, Windows will offer the option to save passwords for dial-up and VPN connections, which is not desirable on a server. You can add this registry value to the template file in the HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\LanmanServer\ Parameters\ subkey.

#### Rationale

An attacker who steals a mobile userâ€ s computer could automatically connect to the organizationâ€ s network if the Save This Password check box is enabled for the dial-up entry.

#### Impact

Users wonâ€ t be able to automatically store their logon credentials for dial-up and VPN connections.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\RasMan\Parameters:DisableSavePassword
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `1`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\MSS: (DisableSavePassword) Prevent the dial-up password from being saved (recommended)
```

#### References

1. CCE-3757-2

<a id="rec-1-1-1-2-1-14"></a>

### 1.1.1.2.1.14 Set 'Network access: Restrict anonymous access to Named Pipes and Shares' to 'Enabled' (Automated)

*PDF pages 68-69*

> **Derived for automation** (not CIS text): Network access: Restrict anonymous access to Named Pipes and Shares = Enabled; HKLM\System\CurrentControlSet\Services\LanManServer\Parameters:restrictnullsessaccess; HKLM\System \CurrentControlSet\Services\LanManServer\Parameters registry key. This registry value toggles null session shares on or off to control whether the server service restricts unauthenticated clients' access to named resources. Null sessions are a weakness that can be exploited through shares (including the default shares) on computers in your environment

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

When enabled, this policy setting restricts anonymous access to only those shares and pipes that are named in the Network access: Named pipes that can be accessed anonymously and Network access: Shares that can be accessed anonymously settings. This policy setting controls null session access to shares on your computers by adding RestrictNullSessAccess with the value 1 in the HKLM\System \CurrentControlSet\Services\LanManServer\Parameters registry key. This registry value toggles null session shares on or off to control whether the server service restricts unauthenticated clients' access to named resources. Null sessions are a weakness that can be exploited through shares (including the default shares) on computers in your environment.

#### Rationale

Null sessions are a weakness that can be exploited through shares (including the default shares) on computers in your environment.

#### Impact

You can enable this policy setting to restrict null session access for unauthenticated users to all server pipes and shared folders except those that are listed in the NullSessionPipes and NullSessionShares entries. If you choose to enable this setting and are supporting Windows NT 4.0 domains, you should check if any of the named pipes are required to maintain trust relationships between the domains, and then add the pipe to the Network access: Named pipes that can be accessed anonymously setting. Previous to the release of Windows Server 2003 with Service Pack 1 (SP1) some named pipes were allowed anonymous access by default, but with the increased hardening in Windows Server 2003 with SP1 more pipes must be explicitly added if needed.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\LanManServer\Parameters:restrictnullsessaccess
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `1`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Restrict anonymous access to Named Pipes and Shares
```

#### Default Value

Not Defined

#### References

1. CCE-8091-1

<a id="rec-1-1-1-2-1-15"></a>

### 1.1.1.2.1.15 Set 'MSS: (WarningLevel) Percentage threshold for the security event log at which the system will generate a warning' to '90' (Automated)

*PDF pages 70-71*

> **Derived for automation** (not CIS text): MSS: (WarningLevel) Percentage threshold for the security event log at which the system will generate a warning = 90; HKLM\SYSTEM\CurrentControlSet\Services\Eventlog\Security:WarningLevel; HKLM\SYSTEM\CurrentControlSet\Services\Eventlog\Security\ registry key. The entry appears as MSS:(WarningLevel) Percentage threshold for the security event log at which the system will generate a warning in the SCE. This setting can generate a security audit in the Security event log when the log reaches a user-defined threshold. Note If log settings are configured to Overwrite events as needed or Overwrite events older than x days, this event will not be generated

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

The registry value entry WarningLevel was added to the template file in the HKEY_LOCAL_MACHINE\ SYSTEM\CurrentControlSet\Services\Eventlog\Security\ registry key. The entry appears as MSS: (WarningLevel) Percentage threshold for the security event log at which the system will generate a warning in the SCE. This setting can generate a security audit in the Security event log when the log reaches a user-defined threshold. Note If log settings are configured to Overwrite events as needed or Overwrite events older than x days, this event will not be generated.

#### Rationale

If the Security log reaches 90 percent of its capacity and the computer has not been configured to overwrite events as needed, more recent events will not be written to the log. If the log reaches its capacity and the computer has been configured to shut down when it can no longer record events to the Security log, the computer will shut down and will no longer be available to provide network services.

#### Impact

This setting will generate an audit event when the Security log reaches the 90 percent-full threshold unless the log is configured to overwrite events as needed.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Eventlog\Security:WarningLevel
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `90`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\MSS: (WarningLevel) Percentage threshold for the security event log at which the system will generate a warning
```

#### References

1. CCE-8479-8

<a id="rec-1-1-1-2-1-16"></a>

### 1.1.1.2.1.16 Set 'MSS: (SynAttackProtect) Syn attack protection level (protects against DoS)' to 'Connections time out sooner if a SYN attack is detected' (Automated)

*PDF pages 72-73*

> **Derived for automation** (not CIS text): MSS: (SynAttackProtect) Syn attack protection level (protects against DoS) = Connections time out sooner if a SYN attack is detected; HKLM\System\CurrentControlSet\Services\Tcpip\Parameters:SynAttackProtect

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This entry appears as MSS: (SynAttackProtect) Syn attack protection level (protects against DoS) in the SCE. This entry causes TCP to adjust retransmission of SYN-ACKs. When you configure this entry, the overhead of incomplete transmissions in a connect request (SYN) attack is reduced. You can use this entry to configure Windows to send router discovery messages as broadcasts instead of multicasts, as described in RFC 1256. By default, if router discovery is enabled, router discovery solicitations are sent to the all-routers multicast group (224.0.0.2). Not applicable to Windows Vista or Windows Server 2008.

#### Rationale

In a SYN flood attack, the attacker sends a continuous stream of SYN packets to a server. The server leaves the half-open connections open until it is overwhelmed and is no longer able to respond to legitimate requests

#### Impact

This value adds more delays to connection indications, and TCP connection requests quickly time out when a SYN attack is in progress. If you configure this registry entry, the scalable windows and TCP parameters that are configured on each adapter (including Initial Round Trip Time (RTT) and window size), socket options no longer work. When the computer is attacked, the scalable windows (RFC 1323) and per adapter configured TCP parameters (Initial RTT, window size) options on any socket can no longer be enabled. The reasons these options cannot be enabled is because when protection is functioning, the route cache entry is not queried before the SYN-ACK is sent and the Winsock options are not available at this stage of the connection.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Tcpip\Parameters:SynAttackProtect
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `1`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\MSS: (SynAttackProtect) Syn attack protection level (protects against DoS)
```

#### References

1. CCE-3616-0

<a id="rec-1-1-1-2-1-17"></a>

### 1.1.1.2.1.17 Set 'System settings: Use Certificate Rules on Windows Executables for Software Restriction Policies' to 'Enabled' (Automated)

*PDF pages 74-75*

> **Derived for automation** (not CIS text): System settings: Use Certificate Rules on Windows Executables for Software Restriction Policies = Enabled; HKLM\Software\Policies\Microsoft\Windows\Safer\CodeIdentifiers:AuthenticodeEnabled

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether digital certificates are processed when software restriction policies are enabled and a user or process attempts to run software with an .exe file name extension. It enables or disables certificate rules (a type of software restriction policies rule). With software restriction policies, you can create a certificate rule that will allow or disallow the execution of Authenticode®-signed software, based on the digital certificate that is associated with the software. For certificate rules to take effect in software restriction policies, you must enable this policy setting.

#### Rationale

Software restriction policies help to protect users and computers because they can prevent the execution of unauthorized code, such as viruses and Trojans horses.

#### Impact

If you enable certificate rules, software restriction policies check a certificate revocation list (CRL) to ensure that the softwareâ€ s certificate and signature are valid. This checking process may negatively affect performance when signed programs start. To disable this feature you can edit the software restriction policies in the desired GPO. On the Trusted Publishers Properties dialog box, clear the Publisher and Timestamp check boxes.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\Safer\CodeIdentifiers:AuthenticodeEnabled
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `1`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\System settings: Use Certificate Rules on Windows Executables for Software Restriction Policies
```

#### References

1. CCE-7936-8

<a id="rec-1-1-1-2-1-18"></a>

### 1.1.1.2.1.18 Set 'MSS: (AutoShareServer) Enable Administrative Shares (recommended except for highly secure environments)' to 'Enabled' (Automated)

*PDF pages 76-77*

> **Derived for automation** (not CIS text): MSS: (AutoShareServer) Enable Administrative Shares (recommended except for highly secure environments) = Enabled; HKLM\System\CurrentControlSet\Services\LanmanServer\Parameters:AutoShareServer

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This entry appears as MSS: (AutoShareServer) Enable Administrative Shares (not recommended except for highly secure environments) in the SCE. For additional information, see the Microsoft Knowledge Base article How to remove administrative shares in Windows Server 2008 at http://support.microsoft.com/kb/954422/en-us.

#### Rationale

Because these built-in administrative shares are well-known and present on most Windows computers, malicious users often target them for brute-force attacks to guess passwords as well as other types of attacks.

#### Impact

If you delete these shares you could cause problems for administrators and programs or services that rely on these shares. For example, both Microsoft Systems Management Server (SMS) and Microsoft Operations Manager require administrative shares for correct installation and operation. Also, many third-party network backup applications require administrative shares.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\LanmanServer\Parameters:AutoShareServer
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `1`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\MSS: (AutoShareServer) Enable Administrative Shares (recommended except for highly secure environments)
```

#### Default Value

Enabled

#### References

1. CCE-5026-0

<a id="rec-1-1-1-2-1-19"></a>

### 1.1.1.2.1.19 Set 'Shutdown: Clear virtual memory pagefile' to 'Disabled' (Automated)

*PDF pages 78-79*

> **Derived for automation** (not CIS text): Shutdown: Clear virtual memory pagefile = Disabled; HKLM\System\CurrentControlSet\Control\Session Manager\Memory Management:ClearPageFileAtShutdown

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether the virtual memory pagefile is cleared when the system is shut down. When this policy setting is enabled, the system pagefile is cleared each time that the system shuts down properly. If you enable this security setting, the hibernation file (Hiberfil.sys) is zeroed out when hibernation is disabled on a portable computer system. It will take longer to shut down and restart the computer, and will be especially noticeable on computers with large paging files.

#### Rationale

Important information that is kept in real memory may be written periodically to the page file to help Windows handle multitasking functions. An attacker who has physical access to a server that has been shut down could view the contents of the paging file. The attacker could move the system volume into a different computer and then analyze the contents of the paging file. Although this process is time consuming, it could expose data that is cached from random access memory (RAM) to the paging file. Caution: An attacker who has physical access to the server could bypass this countermeasure by simply unplugging the server from its power source.

#### Impact

It will take longer to shut down and restart the server, especially on servers with large paging files. For a server with 2 gigabytes (GB) of RAM and a 2-GB paging file, this policy setting could increase the shutdown process by 20 to 30 minutes, or more. For some organizations, this downtime violates their internal service level agreements. Therefore, use caution before you implement this countermeasure in your environment.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Session Manager\Memory Management:ClearPageFileAtShutdown
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `0`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Shutdown: Clear virtual memory pagefile
```

#### Default Value

Disabled

#### References

1. CCE-3593-1

<a id="rec-1-1-1-2-1-20"></a>

### 1.1.1.2.1.20 Set 'Domain member: Disable machine account password changes' to 'Disabled' (Automated)

*PDF pages 80-81*

> **Derived for automation** (not CIS text): Domain member: Disable machine account password changes = Disabled; HKLM\System\CurrentControlSet\Services\Netlogon\Parameters:disablepasswordchange

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether a domain member can periodically change its computer account password. If you enable this policy setting, the domain member will be prevented from changing its computer account password. If you disable this policy setting, the domain member can change its computer account password as specified by the Domain Member: Maximum machine account password age setting, which by default is every 30 days. Computers that cannot automatically change their account passwords are potentially vulnerable, because an attacker might be able to determine the password for the system's domain account.

#### Rationale

The default configuration computers that belong to a domain is that they are automatically required to change the passwords for their accounts every 30 days. If you disable this policy setting, computers will retain the same passwords as their computer accounts. Computers that are no longer able to automatically change their account password are at risk from an attacker who could determine the password for the computer's domain account.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Netlogon\Parameters:disablepasswordchange
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `0`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Domain member: Disable machine account password changes
```

#### References

1. CCE-8592-8

<a id="rec-1-1-1-2-1-21"></a>

### 1.1.1.2.1.21 Set 'Microsoft network server: Amount of idle time required before suspending session' to '15' (Automated)

*PDF pages 82-82*

> **Derived for automation** (not CIS text): Microsoft network server: Amount of idle time required before suspending session = 15; HKLM\System\CurrentControlSet\Services\LanManServer\Parameters:autodisconnect

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting allows you to specify the amount of continuous idle time that must pass in an SMB session before the session is suspended because of inactivity. Administrators can use this policy setting to control when a computer suspends an inactive SMB session. If client activity resumes, the session is automatically reestablished. A value of 0 will disconnect an idle session as quickly as possible. The maximum value is 99999, which is 208 days; in effect, this value disables the setting.

#### Rationale

Each SMB session consumes server resources, and numerous null sessions will slow the server or possibly cause it to fail. An attacker could repeatedly establish SMB sessions until the server's SMB services become slow or unresponsive.

#### Impact

There will be little impact because SMB sessions will be re-established automatically if the client resumes activity.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\LanManServer\Parameters:autodisconnect
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `15`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Microsoft network server: Amount of idle time required before suspending session
```

#### References

1. CCE-3761-4

<a id="rec-1-1-1-2-1-22"></a>

### 1.1.1.2.1.22 Set 'MSS: (NoNameReleaseOnDemand) Allow the computer to ignore NetBIOS name release requests except from WINS servers' to 'Enabled' (Automated)

*PDF pages 83-84*

> **Derived for automation** (not CIS text): MSS: (NoNameReleaseOnDemand) Allow the computer to ignore NetBIOS name release requests except from WINS servers = Enabled; HKLM\System\CurrentControlSet\Services\Netbt\Parameters:NoNameReleaseOnDemand; HKLM\System\CurrentControlSet\Services\Netbt\ Parameters\ registry key. The entry appears as MSS:(NoNameReleaseOnDemand) Allow the computer to ignore NetBIOS name release requests except from WINS servers in the SCE. NetBIOS over TCP/IP is a network protocol that among other things provides a way to easily resolve NetBIOS names that are registered on Windowsbased systems to the IP addresses that are configured on those systems. This setting determines whether the computer releases its NetBIOS name when it receives a name-release request

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

The registry value entry NoNameReleaseOnDemand was added to the template file in the HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Netbt\ Parameters\ registry key. The entry appears as MSS: (NoNameReleaseOnDemand) Allow the computer to ignore NetBIOS name release requests except from WINS servers in the SCE. NetBIOS over TCP/IP is a network protocol that among other things provides a way to easily resolve NetBIOS names that are registered on Windowsbased systems to the IP addresses that are configured on those systems. This setting determines whether the computer releases its NetBIOS name when it receives a name-release request.

#### Rationale

The NetBT protocol is designed not to use authentication, and is therefore vulnerable to spoofing. Spoofing makes a transmission appear to come from a user other than the user who performed the action. A malicious user could exploit the unauthenticated nature of the protocol to send a name-conflict datagram to a target computer, which would cause the computer to relinquish its name and not respond to queries. The result of such an attack could be to cause intermittent connectivity issues on the target computer, or even to prevent the use of Network Neighborhood, domain logons, the NET SEND command, or additional NetBIOS name resolution. For more information, see the Microsoft Knowledge Base article "MS00-047: NetBIOS Vulnerability May Cause Duplicate Name on the Network Conflicts" at http://support.microsoft.com/default.aspx?kbid=269239.

#### Impact

An attacker could send a request over the network and query a computer to release its NetBIOS name. As with any change that could affect applications, it is recommended that you test this change in a non-production environment before you change the production environment.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Netbt\Parameters:NoNameReleaseOnDemand
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `1`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\MSS: (NoNameReleaseOnDemand) Allow the computer to ignore NetBIOS name release requests except from WINS servers
```

#### Default Value

Enabled

#### References

1. CCE-2817-5

<a id="rec-1-1-1-2-1-23"></a>

### 1.1.1.2.1.23 Configure 'Devices: Restrict CD-ROM access to locally logged-on user only' (Manual)

*PDF pages 85-86*

> **Derived for automation** (not CIS text): Devices: Restrict CD-ROM access to locally logged-on user only =; HKLM\Software\Microsoft\Windows NT\CurrentVersion\Winlogon:AllocateCDRoms

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether a CD-ROM is accessible to both local and remote users simultaneously. If you enable this policy setting, only the interactively logged-on user is allowed to access removable CD-ROM media. When this policy setting is enabled and no one is logged on interactively, the CD-ROM is accessible over the network.

#### Rationale

A remote user could potentially access a mounted CD that contains sensitive information. This risk is small, because CD drives are not automatically made available as shared drives; administrators must deliberately choose to share the drive. However, administrators may wish to deny network users the ability to view data or run applications from removable media on the server.

#### Impact

Users who connect to the server over the network will not be able to use any CD drives that are installed on the server whenever anyone is logged on to the local console of the server. System tools that require access to the CD drive will fail. For example, the Volume Shadow Copy service attempts to access all CD and floppy disk drives that are present on the computer when it initializes, and if the service cannot access one of these drives, it will fail. This condition will cause the Windows Backup tool to fail if volume shadow copies were specified for the backup job. Any non-Microsoft backup products that use volume shadow copies will also fail. This policy setting would not be suitable for a computer that serves as a CD jukebox for network users.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows NT\CurrentVersion\Winlogon:AllocateCDRoms
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Devices: Restrict CD-ROM access to locally logged-on user only
```

#### Default Value

Disabled

#### References

1. CCE-3694-7

<a id="rec-1-1-1-2-1-24"></a>

### 1.1.1.2.1.24 Set 'MSS: (KeepAliveTime) How often keep-alive packets are sent in milliseconds' to '300000 or 5 minutes (recommended)' (Automated)

*PDF pages 87-88*

> **Derived for automation** (not CIS text): MSS: (KeepAliveTime) How often keep-alive packets are sent in milliseconds = 300000 or 5 minutes (recommended); HKLM\System\CurrentControlSet\Services\Tcpip\Parameters:KeepAliveTime; HKLM\System\CurrentControlSet\Services\Tcpip\Parameters\ registry key. The entry appears as MSS:(KeepAliveTime) How often keep-alive packets are sent in milliseconds (300,000 is recommended) in the SCE. This value controls how often TCP attempts to verify that an idle connection is still intact by sending a keep-alive packet. If the remote computer is still reachable, it acknowledges the keep-alive packet

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

The registry value entry KeepAliveTime was added to the template file in the HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Tcpip\Parameters\ registry key. The entry appears as MSS: (KeepAliveTime) How often keep-alive packets are sent in milliseconds (300,000 is recommended) in the SCE. This value controls how often TCP attempts to verify that an idle connection is still intact by sending a keep-alive packet. If the remote computer is still reachable, it acknowledges the keep-alive packet.

#### Rationale

An attacker who is able to connect to network applications could establish numerous connections to cause a denial of service (DoS) condition.

#### Impact

Keep-alive packets are not sent by default by Windows. However, some applications may configure the TCP stack flag that requests keep-alive packets. For such configurations, you can lower this value from the default setting of two hours to five minutes to disconnect inactive sessions more quickly.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Tcpip\Parameters:KeepAliveTime
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `300000`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\MSS: (KeepAliveTime) How often keep-alive packets are sent in milliseconds
```

#### References

1. CCE-2812-6

<a id="rec-1-1-1-2-1-25"></a>

### 1.1.1.2.1.25 Set 'Shutdown: Allow system to be shut down without having to log on' to 'Disabled' (Automated)

*PDF pages 89-90*

> **Derived for automation** (not CIS text): Shutdown: Allow system to be shut down without having to log on = Disabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System:ShutdownWithoutLogon

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether a computer can be shut down when a user is not logged on. If this policy setting is enabled, the shutdown command is available on the Windows logon screen. It is recommended to disable this policy setting to restrict the ability to shut down the computer to users with credentials on the system.

#### Rationale

Users who can access the console locally could shut down the computer. Attackers could also walk to the local console and restart the server, which would cause a temporary denial of service (DoS) condition. Attackers could also shut down the server and leave all of its applications and services unavailable.

#### Impact

Operators will have to log on to servers to shut them down or restart them.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System:ShutdownWithoutLogon
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `0`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Shutdown: Allow system to be shut down without having to log on
```

#### Default Value

Disabled

#### References

1. CCE-3448-8

<a id="rec-1-1-1-2-1-26"></a>

### 1.1.1.2.1.26 Set 'Interactive logon: Do not display last user name' to 'Enabled' (Automated)

*PDF pages 91-91*

> **Derived for automation** (not CIS text): Interactive logon: Do not display last user name = Enabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System:DontDisplayLastUserName

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether the account name of the last user to log on to the client computers in your organization will be displayed in each computer's respective Windows logon screen. Enable this policy setting to prevent intruders from collecting account names visually from the screens of desktop or laptop computers in your organization.

#### Rationale

An attacker with access to the console (for example, someone with physical access or someone who is able to connect to the server through Terminal Services) could view the name of the last user who logged on to the server. The attacker could then try to guess the password, use a dictionary, or use a brute-force attack to try and log on.

#### Impact

Users will not see their user name or domain name when unlocking their computer, they will have to enter that information.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System:DontDisplayLastUserName
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `1`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Interactive logon: Do not display last user name
```

#### References

1. CCE-3527-9

<a id="rec-1-1-1-2-1-27"></a>

### 1.1.1.2.1.27 Set 'Network security: LAN Manager authentication level' to 'Send NTLMv2 response only. Refuse LM & NTLM' (Automated)

*PDF pages 92-94*

> **Derived for automation** (not CIS text): Network security: LAN Manager authentication level = Send NTLMv2 response only. Refuse LM & NTLM; HKLM\System\CurrentControlSet\Control\Lsa:LmCompatibilityLevel

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

LAN Manager (LM) is a family of early Microsoft client/server software that allows users to link personal computers together on a single network. Network capabilities include transparent file and print sharing, user security features, and network administration tools. In Active Directory domains, the Kerberos protocol is the default authentication protocol. However, if the Kerberos protocol is not negotiated for some reason, Active Directory will use LM, NTLM, or NTLMv2. LAN Manager authentication includes the LM, NTLM, and NTLM version 2 (NTLMv2) variants, and is the protocol that is used to authenticate all Windows clients when they perform the following operations: . Join a domain . Authenticate between Active Directory forests . Authenticate to down-level domains . Authenticate to computers that do not run Windows 2000, Windows Server 2003, or Windows XP) . Authenticate to computers that are not in the domain The possible values for the Network security: LAN Manager authentication level setting are: . Send LM & NTLM responses . Send LM & NTLM — use NTLMv2 session security if negotiated . Send NTLM responses only . Send NTLMv2 responses only . Send NTLMv2 responses only\refuse LM . Send NTLMv2 responses only\refuse LM & NTLM . Not Defined The Network security: LAN Manager authentication level setting determines which challenge/response authentication protocol is used for network logons. This choice affects the authentication protocol level that clients use, the session security level that the computers negotiate, and the authentication level that servers accept as follows: . Send LM & NTLM responses. Clients use LM and NTLM authentication and never use NTLMv2 session security. Domain controllers accept LM, NTLM, and NTLMv2 authentication. . Send LM & NTLM use NTLMv2 session security if negotiated. Clients use LM and NTLM authentication and use NTLMv2 session security if the server supports it. Domain controllers accept LM, NTLM, and NTLMv2 authentication. . Send NTLM response only. Clients use NTLM authentication only and use NTLMv2 session security if the server supports it. Domain controllers accept LM, NTLM, and NTLMv2 authentication. . Send NTLMv2 response only. Clients use NTLMv2 authentication only and use NTLMv2 session security if the server supports it. Domain controllers accept LM, NTLM, and NTLMv2 authentication. . Send NTLMv2 response only\refuse LM. Clients use NTLMv2 authentication only and use NTLMv2 session security if the server supports it. Domain controllers refuse LM (accept only NTLM and NTLMv2 authentication). . Send NTLMv2 response only\refuse LM & NTLM. Clients use NTLMv2 authentication only and use NTLMv2 session security if the server supports it. Domain controllers refuse LM and NTLM (accept only NTLMv2 authentication).

These settings correspond to the levels discussed in other Microsoft documents as follows: . Level 0 Send LM and NTLM response; never use NTLMv2 session security. Clients use LM and NTLM authentication, and never use NTLMv2 session security. Domain controllers accept LM, NTLM, and NTLMv2 authentication. . Level 1 Use NTLMv2 session security if negotiated. Clients use LM and NTLM authentication, and use NTLMv2 session security if the server supports it. Domain controllers accept LM, NTLM, and NTLMv2 authentication. . Level 2 Send NTLM response only. Clients use only NTLM authentication, and use NTLMv2 session security if the server supports it. Domain controllers accept LM, NTLM, and NTLMv2 authentication. . Level 3 Send NTLMv2 response only. Clients use NTLMv2 authentication, and use NTLMv2 session security if the server supports it. Domain controllers accept LM, NTLM, and NTLMv2 authentication. . Level 4 Domain controllers refuse LM responses. Clients use NTLM authentication, and use NTLMv2 session security if the server supports it. Domain controllers refuse LM authentication, that is, they accept NTLM and NTLMv2. . Level 5 Domain controllers refuse LM and NTLM responses (accept only NTLMv2). Clients use NTLMv2 authentication, use and NTLMv2 session security if the server supports it. Domain controllers refuse NTLM and LM authentication (they accept only NTLMv2).

#### Rationale

In Windows Vista, this setting is undefined. However, in Windows 2000, Windows Server 2003, and Windows XP clients are configured by default to send LM and NTLM authentication responses (Windows 95-based and Windows 98-based clients only send LM). The default setting on servers allows all clients to authenticate with servers and use their resources. However, this means that LM responses—the weakest form of authentication response—are sent over the network, and it is potentially possible for attackers to sniff that traffic to more easily reproduce the user's password. The Windows 95, Windows 98, and Windows NT operating systems cannot use the Kerberos version 5 protocol for authentication. For this reason, in a Windows Server 2003 domain, these computers authenticate by default with both the LM and NTLM protocols for network authentication. You can enforce a more secure authentication protocol for Windows 95, Windows 98, and Windows NT by using NTLMv2. For the logon process, NTLMv2 uses a secure channel to protect the authentication process. Even if you use NTLMv2 for earlier clients and servers, Windows-based clients and servers that are members of the domain will use the Kerberos authentication protocol to authenticate with Windows Server 2003 domain controllers.

#### Impact

Clients that do not support NTLMv2 authentication will not be able to authenticate in the domain and access domain resources by using LM and NTLM. Note: For information about a hotfix to ensure that this setting works in networks that include Windows NT 4.0-based computers along with Windows 2000, Windows XP, and Windows Server 2003-based computers, see article 305379, Authentication Problems in Windows 2000 with NTLM 2 Levels Above 2 in a Windows NT 4.0 Domain, in the Microsoft Knowledge Base (http://go.microsoft.com/fwlink/?LinkId=100907).

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa:LmCompatibilityLevel
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `5`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network security: LAN Manager authentication level
```

#### Default Value

Send NTLM response only

#### References

1. CCE-3703-6

<a id="rec-1-1-1-2-1-28"></a>

### 1.1.1.2.1.28 Configure 'DCOM: Machine Access Restrictions in Security Descriptor Definition Language (SDDL) syntax' (Manual)

*PDF pages 95-97*

> **Derived for automation** (not CIS text): DCOM: Machine Access Restrictions in Security Descriptor Definition Language (SDDL) syntax =; HKLM\Software\policies\Microsoft\windows NT\DCOM:MachineAccessRestriction

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines which users or groups might access DCOM application remotely or locally. This setting is used to control the attack surface of the computer for DCOM applications. You can use this policy setting to specify access permissions to all the computers to particular users for DCOM applications in the enterprise. When you specify the users or groups that are to be given permission, the security descriptor field is populated with the Security Descriptor Definition Language representation of those groups and privileges. If the security descriptor is left blank, the policy setting is defined in the template, but it is not enforced. Users and groups can be given explicit Allow or Deny privileges on both local access and remote access. The registry settings that are created as a result of enabling the DCOM: Machine Access Restrictions in Security Descriptor Definition Language (SDDL) syntax policy setting take precedence over (have higher priority) the previous registry settings in this area. RpcSs checks the new registry keys in the Policies section for the computer restrictions, and these registry entries take precedence over the existing registry keys under OLE. This means that previously existing registry settings are no longer effective, and if you make changes to the existing settings, the computer access permissions for any users are not changed. You should take care to correctly configure their list of users and groups. The possible values for this policy setting are: Blank. This represents the local security policy way of deleting the policy enforcement key. This value deletes the policy and then sets it as Not defined state. The Blank value is set by using the ACL editor and emptying the list, and then pressing OK. SDDL. This is the Security Descriptor Definition Language representation of the groups and privileges you specify when you enable this policy. Not Defined. This is the default value. Note If the administrator is denied permission to access DCOM applications due to the changes made to DCOM in SP2, the administrator can use the DCOM: Machine Access Restrictions in Security Descriptor Definition Language (SDDL) syntax policy setting to manage DCOM access to the computer. The administrator can specify which users and groups can access the DCOM application on the computer both locally and remotely by using this setting. This will restore control of the DCOM application to the administrator and users. To do this, open the DCOM: Machine Access Restrictions in Security Descriptor Definition Language (SDDL) syntax setting, and click Edit Security. Specify the groups you want to include and the computer access permissions for those groups. This defines the setting and sets the appropriate SDDL value.

#### Rationale

Many COM applications include some security-specific code (for example, to call CoInitializeSecurity) but use weak settings that often allow unauthenticated access to the process. Administrators cannot override these settings to force stronger security in earlier versions of Windows without modifying the application. An attacker could attempt to exploit weak security in an individual application by attacking it through COM calls. Also, COM infrastructure includes the Remote Procedure Call System Service (RPCSS), a system service that runs during computer startup and always runs after that. This service manages activation of COM objects and the running object table, and provides helper services to DCOM remoting. It exposes RPC interfaces that can be called remotely. Because some COM servers allow unauthenticated remote access, these interfaces can be called by anyone, including unauthenticated users. As a result, RPCSS can be attacked by malicious users who use remote, unauthenticated computers.

#### Impact

Windows operating systems implement default COM ACLs when they are installed. Modifying these ACLs from the default may cause some applications or components that communicate by using DCOM to fail. If you implement a COM server and you override the default security settings, confirm that the application-specific call permissions ACL assigns correct permission to appropriate users. If it does not, you need to change your application-specific permission ACL to provide appropriate users with activation rights so that applications and Windows components that use DCOM do not fail.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\policies\Microsoft\windows NT\DCOM:MachineAccessRestriction
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\DCOM: Machine Access Restrictions in Security Descriptor Definition Language (SDDL) syntax
```

#### Default Value

Not defined

#### References

1. CCE-7773-5

<a id="rec-1-1-1-2-1-29"></a>

### 1.1.1.2.1.29 Configure 'MSS: (Hidden) Hide Computer From the Browse List (not recommended except for highly secure environments)' (Manual)

*PDF pages 98-99*

> **Derived for automation** (not CIS text): MSS: (Hidden) Hide Computer From the Browse List (not recommended except for highly secure environments) =; HKLM\System\CurrentControlSet\Services\Lanmanserver\Parameters:Hidden; HKLM\System\CurrentControlSet\Services\Lanmanserver\Parameters\ registry key. The entry appears as MSS: (Hidden) Hide Computer From the Browse List (not recommended except for highly secure environments) in the SCE. You can configure a computer so that it does not send announcements to browsers on the domain. If you do so, you hide the computer from the Browse list, which means that the computer will stop announcing itself to other computers on the same network. An attacker who knows the name of a computer can more easily gather additional information about the system. You can enable this setting to remove one method that an attacker might use to gather information about computers on the network. Also, this setting can help reduce network traffic when enabled. However, the security benefits of this setting are small because attackers can use alternative methods to identify and locate potential targets. For this reason, Microsoft recommends to configure this setting to Enabled in high security environments, and to configure it to Not Defined in enterprise environments. For additional information, see the Knowledge Base article 321710, HOW TO:Hide a Windows 2000-Based Computer from the Browser List

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

The registry value entry Hidden was added to the template file in the HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Lanmanserver\Parameters\ registry key. The entry appears as MSS: (Hidden) Hide Computer From the Browse List (not recommended except for highly secure environments) in the SCE. You can configure a computer so that it does not send announcements to browsers on the domain. If you do so, you hide the computer from the Browse list, which means that the computer will stop announcing itself to other computers on the same network. An attacker who knows the name of a computer can more easily gather additional information about the system. You can enable this setting to remove one method that an attacker might use to gather information about computers on the network. Also, this setting can help reduce network traffic when enabled. However, the security benefits of this setting are small because attackers can use alternative methods to identify and locate potential targets. For this reason, Microsoft recommends to configure this setting to Enabled in high security environments, and to configure it to Not Defined in enterprise environments. For additional information, see the Knowledge Base article 321710, HOW TO: Hide a Windows 2000-Based Computer from the Browser List.

#### Rationale

An attacker who knows the name of a computer can more easily gather additional information about the computer. If you enable this entry, you remove one method that an attacker might use to gather information about computers on the network. Also, if you enable this entry you can help reduce network traffic. However, the vulnerability is small because attackers can use alternative methods to identify and locate potential targets.

#### Impact

The computer will no longer appear on the Browser list or in Network Neighborhood on other computers on the same network.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Lanmanserver\Parameters:Hidden
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\MSS: (Hidden) Hide Computer From the Browse List (not recommended except for highly secure environments)
```

#### Default Value

Disabled

#### References

1. CCE-8380-8

<a id="rec-1-1-1-2-1-30"></a>

### 1.1.1.2.1.30 Set 'MSS: (AutoAdminLogon) Enable Automatic Logon (not recommended)' to 'Disabled' (Automated)

*PDF pages 100-101*

> **Derived for automation** (not CIS text): MSS: (AutoAdminLogon) Enable Automatic Logon (not recommended) = Disabled; HKLM\Software\Microsoft\Windows NT\CurrentVersion\Winlogon:AutoAdminLogon; HKLM\Software\Microsoft\Windows NT\CurrentVersion\Winlogon\ registry key. The entry appears as MSS:(AutoAdminLogon) Enable Automatic Logon (not recommended) in the Security Configuration Editor. This setting is separate from the Welcome screen feature in Windows XP and Windows Vista; if that feature is disabled, this setting is not disabled. If you configure a computer for automatic logon, anyone who can physically gain access to the computer can also gain access to everything that is on the computer, including any network or networks to which the computer is connected. Also, if you enable automatic logon, the password is stored in the registry in plaintext, and the specific registry key that stores this value is remotely readable by the Authenticated Users group. For additional information, see the Knowledge Base article 315231, How to turn on automatic logon in Windows XP

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

The registry value entry AutoAdminLogon was added to the template file in the HKEY_LOCAL_MACHINE\Software\Microsoft\Windows NT\CurrentVersion\Winlogon\ registry key. The entry appears as MSS: (AutoAdminLogon) Enable Automatic Logon (not recommended) in the Security Configuration Editor. This setting is separate from the Welcome screen feature in Windows XP and Windows Vista; if that feature is disabled, this setting is not disabled. If you configure a computer for automatic logon, anyone who can physically gain access to the computer can also gain access to everything that is on the computer, including any network or networks to which the computer is connected. Also, if you enable automatic logon, the password is stored in the registry in plaintext, and the specific registry key that stores this value is remotely readable by the Authenticated Users group. For additional information, see the Knowledge Base article 315231, How to turn on automatic logon in Windows XP.

#### Rationale

If you configure a computer for automatic logon, anyone who can physically gain access to the computer can also gain access to everything that is on the computer, including any network or networks that the computer is connected to. Also, if you enable automatic logon, the password is stored in the registry in plaintext. The specific registry key that stores this setting is remotely readable by the Authenticated Users group. As a result, this entry is appropriate only if the computer is physically secured and if you ensure that untrusted users cannot remotely see the registry.

#### Impact

None. By default this entry is not enabled.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows NT\CurrentVersion\Winlogon:AutoAdminLogon
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `0`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\MSS: (AutoAdminLogon) Enable Automatic Logon (not recommended)
```

#### References

1. CCE-3690-5

<a id="rec-1-1-1-2-1-31"></a>

### 1.1.1.2.1.31 Set 'Network security: Minimum session security for NTLM SSP based (including secure RPC) servers' to 'Require message integrity,Require message confidentiality,Require NTLMv2 session security,Require 128-bit encryption' (Automated)

*PDF pages 102-103*

> **Derived for automation** (not CIS text): Network security: Minimum session security for NTLM SSP based (including secure RPC) servers = Require message integrity,Require message confidentiality,Require NTLMv2 session security,Require 128-bit encryption; HKLM\System\CurrentControlSet\Control\Lsa\MSV1_0:NTLMMinServerSec

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines which behaviors are allowed for applications using the NTLM Security Support Provider (SSP). The SSP Interface (SSPI) is used by applications that need authentication services. The setting does not modify how the authentication sequence works but instead require certain behaviors in applications that use the SSPI. The possible values for the Network security: Minimum session security for NTLM SSP based (including secure RPC) servers setting are: . Require message confidentiality. This option is only available in Windows XP and Windows Server 2003, the connection will fail if encryption is not negotiated. Encryption converts data into a form that is not readable until decrypted. . Require message integrity. This option is only available in Windows XP and Windows Server 2003, the connection will fail if message integrity is not negotiated. The integrity of a message can be assessed through message signing. Message signing proves that the message has not been tampered with; it attaches a cryptographic signature that identifies the sender and is a numeric representation of the contents of the message. . Require 128-bit encryption. The connection will fail if strong encryption (128-bit) is not negotiated. . Require NTLMv2 session security. The connection will fail if the NTLMv2 protocol is not negotiated. . Not Defined.

#### Rationale

You can enable all of the options for this policy setting to help protect network traffic that uses the NTLM Security Support Provider (NTLM SSP) from being exposed or tampered with by an attacker who has gained access to the same network. That is, these options help protect against man-in-the-middle attacks.

#### Impact

Server applications that are enforcing these settings will be unable to communicate with older servers that do not support them. This setting could impact Windows Clustering when applied to servers running Windows Server 2003, see "How to apply more restrictive security settings on a Windows Server 2003-based cluster server" at http://support.microsoft.com/default.aspx?scid=kb;en-us;891597 and "You receive an "Error 0x8007042b" error message when you add or join a node to a cluster if you use NTLM version 2 in Windows Server 2003" at http://support.microsoft.com/kb/890761/ for more information on possible issues and how to resolve them.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa\MSV1_0:NTLMMinServerSec
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `537395248`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network security: Minimum session security for NTLM SSP based (including secure RPC) servers
```

#### Default Value

No minimum

#### References

1. CCE-3759-8

<a id="rec-1-1-1-2-1-32"></a>

### 1.1.1.2.1.32 Set 'System objects: Require case insensitivity for non-Windows subsystems' to 'Enabled' (Automated)

*PDF pages 104-105*

> **Derived for automation** (not CIS text): System objects: Require case insensitivity for non-Windows subsystems = Enabled; HKLM\System\CurrentControlSet\Control\Session Manager\Kernel:ObCaseInsensitive

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether case insensitivity is enforced for all subsystems. The Microsoft Win32® subsystem is case insensitive. However, the kernel supports case sensitivity for other subsystems, such as the Portable Operating System Interface for UNIX (POSIX). Because Windows is case insensitive (but the POSIX subsystem will support case sensitivity), failure to enforce this policy setting makes it possible for a user of the POSIX subsystem to create a file with the same name as another file by using mixed case to label it. Such a situation can block access to these files by another user who uses typical Win32 tools, because only one of the files will be available.

#### Rationale

Because Windows is case-insensitive but the POSIX subsystem will support case sensitivity, failure to enable this policy setting would make it possible for a user of that subsystem to create a file with the same name as another file but with a different mix of upper and lower case letters. Such a situation could potentially confuse users when they try to access such files from normal Win32 tools because only one of the files will be available.

#### Impact

All subsystems will be forced to observe case insensitivity. This configuration may confuse users who are familiar with any UNIX-based operating systems that is case-sensitive.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Session Manager\Kernel:ObCaseInsensitive
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `1`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\System objects: Require case insensitivity for non-Windows subsystems
```

#### References

1. CCE-3714-3

<a id="rec-1-1-1-2-1-33"></a>

### 1.1.1.2.1.33 Configure 'DCOM: Machine Launch Restrictions in Security Descriptor Definition Language (SDDL) syntax' (Manual)

*PDF pages 106-107*

> **Derived for automation** (not CIS text): DCOM: Machine Launch Restrictions in Security Descriptor Definition Language (SDDL) syntax =; HKLM\Software\policies\Microsoft\windows NT\DCOM:MachineLaunchRestriction

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines which users or groups might launch or activate DCOM applications remotely or locally. This setting is used to control the attack surface of the computer for DCOM applications. You can use this Group Policy setting to grant access to all the computers to particular users for DCOM application in the enterprise. When you define this setting, and specify the users or groups that are to be given permission, the security descriptor field is populated with the Security Descriptor Definition Language representation of those groups and privileges. If the security descriptor is left blank, the policy setting is defined in the template, but it is not enforced. Users and groups can be given explicit Allow or Deny privileges on local launch, remote launch, local activation, and remote activation. The registry settings that are created as a result of this policy take precedence over the previous registry settings in this area. RpcSs checks the new registry keys in the Policies section for the computer restrictions; these entries take precedence over the existing registry keys under OLE. The possible values for this Group Policy setting are: Blank. This represents the local security policy way of deleting the policy enforcement key. This value deletes the policy and then sets it to Not defined state. The Blank value is set by using the ACL editor and emptying the list, and then pressing OK. SDDL. This is the Security Descriptor Definition Language representation of the groups and privileges you specify when you enable this policy. Not Defined. This is the default value. Note If the administrator is denied access to activate and launch DCOM applications due to the changes made to DCOM in SP2, this policy setting can be used for controlling the DCOM activation and launch to the computer. The administrator can specify which users and groups can launch and activate DCOM applications on the computer both locally and remotely by using the DCOM: Machine Launch Restrictions in Security Descriptor Definition Language (SDDL) syntax policy setting. This restores control of the DCOM application to the administrator and specified users. To do this, open the DCOM: Machine Launch Restrictions in Security Descriptor Definition Language (SDDL) syntax setting, and click Edit Security. Specify the groups you want to include and the computer launch permissions for those groups. This defines the setting and sets the appropriate SDDL value.

#### Rationale

Many COM applications include some security-specific code (for example, to call CoInitializeSecurity) but use weak settings that often allow unauthenticated access to the process. Administrators cannot override these settings to force stronger security in earlier versions of Windows without modifying the application. An attacker could attempt to exploit weak security in an individual application by attacking it through COM calls. Also, COM infrastructure includes the RPCSS, a system service that runs during computer startup and always runs after that. This service manages activation of COM objects and the running object table and provides helper services to DCOM remoting. It exposes RPC interfaces that can be called remotely. Because some COM servers allow unauthenticated remote component activation

#### Impact

Windows operating systems implement default COM ACLs when they are installed. Modifying these ACLs from the default may cause some applications to components that communicate by using DCOM to fail. If you implement a COM server and you override the default security settings, confirm that the application-specific launch permissions ACL assigns activation permission to appropriate users. If it does not, you need to change your application-specific launch permission ACL to provide appropriate users with activation rights so that applications and Windows components that use DCOM do not fail.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\policies\Microsoft\windows NT\DCOM:MachineLaunchRestriction
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\DCOM: Machine Launch Restrictions in Security Descriptor Definition Language (SDDL) syntax
```

#### Default Value

Not defined

#### References

1. CCE-8561-3

<a id="rec-1-1-1-2-1-34"></a>

### 1.1.1.2.1.34 Set 'System settings: Optional subsystems' to '' (Automated)

*PDF pages 108-109*

> **Derived for automation** (not CIS text): System settings: Optional subsystems =; HKLM\System\CurrentControlSet\Control\Session Manager\SubSystems:optional

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines which subsystems are used to support applications in your environment. Note: When you configure this setting you specify a list of one or more objects. The delimiter used when entering the list is a line feed or carriage return, that is, type the first object on the list, press the Enter button, type the next object, press Enter again, etc. The setting value is stored as a comma-delimited list in group policy security templates. It is also rendered as a comma-delimited list in Group Policy Editor's display pane and the Resultant Set of Policy console. It is recorded in the registry as a line-feed delimited list in a REG_MULTI_SZ value.

#### Rationale

The POSIX subsystem is an Institute of Electrical and Electronic Engineers (IEEE) standard that defines a set of operating system services. The POSIX subsystem is required if the server supports applications that use that subsystem. The POSIX subsystem introduces a security risk that relates to processes that can potentially persist across logons. If a user starts a process and then logs out, there is a potential that the next user who logs on to the computer could access the previous user's process. This potential is dangerous, because anything the second user does with that process will be performed with the privileges of the first user.

#### Impact

Applications that rely on the POSIX subsystem will no longer operate. For example, Microsoft Services for Unix (SFU) installs an updated version of the POSIX subsystem that is required, so you would need to reconfigure this setting in a Group Policy for any servers that use SFU.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Session Manager\SubSystems:optional
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to ``.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\System settings: Optional subsystems
```

#### References

1. CCE-17448-2

<a id="rec-1-1-1-2-1-35"></a>

### 1.1.1.2.1.35 Set 'Devices: Allowed to format and eject removable media' to 'Administrators' (Automated)

*PDF pages 110-111*

> **Derived for automation** (not CIS text): Devices: Allowed to format and eject removable media = Administrators; HKLM\Software\Microsoft\Windows NT\CurrentVersion\Winlogon:AllocateDASD

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines who is allowed to format and eject removable media. You can use this policy setting to prevent unauthorized users from removing data on one computer to access it on another computer on which they have local administrator privileges.

#### Rationale

Users may be able to move data on removable disks to a different computer where they have administrative privileges. The user could then take ownership of any file, grant themselves full control, and view or modify any file. The fact that most removable storage devices will eject media by pressing a mechanical button diminishes the advantage of this policy setting.

#### Impact

Only Administrators will be able to format and eject removable media. If users are in the habit of using removable media for file transfers and storage, they will need to be informed of the change in policy.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows NT\CurrentVersion\Winlogon:AllocateDASD
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `0`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Devices: Allowed to format and eject removable media
```

#### Default Value

Administrators

#### References

1. CCE-3586-5

<a id="rec-1-1-1-2-1-36"></a>

### 1.1.1.2.1.36 Set 'Microsoft network client: Digitally sign communications (always)' to 'Enabled' (Automated)

*PDF pages 112-113*

> **Derived for automation** (not CIS text): Microsoft network client: Digitally sign communications (always) = Enabled; HKLM\System\CurrentControlSet\Services\LanmanWorkstation\Parameters:RequireSecuritySignature

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether packet signing is required by the SMB client component. If you enable this policy setting, the Microsoft network client computer cannot communicate with a Microsoft network server unless that server agrees to sign SMB packets. In mixed environments with legacy client computers, set this option to Disabled because these computers will not be able to authenticate or gain access to domain controllers. However, you can use this policy setting in Windows 2000 or later environments. Note When Windows Vistabased computers have this policy setting enabled and they connect to file or print shares on remote servers, it is important that the setting is synchronized with its companion setting, Microsoft network server: Digitally sign communications (always), on those servers. For more information about these settings, see the Microsoft network client and server: Digitally sign communications (four related settings) section in Chapter 5 of the Threats and Countermeasures guide.

#### Rationale

Session hijacking uses tools that allow attackers who have access to the same network as the client or server to interrupt, end, or steal a session in progress. Attackers can potentially intercept and modify unsigned SMB packets and then forward themso that the server might perform undesirable actions. Alternatively, the attacker could pose as the server or client after legitimate authentication and gain unauthorized access to data. SMB is the resource sharing protocol that is supported by the Windows operating systems. SMB signatures authenticate both users and the servers that host the data. If either side fails the authentication process, data transmission will not take place.

#### Impact

The Windows 2000 and later implementations of the SMB file and print sharing protocol support mutual authentication, which protect against session hijacking attacks and support message authentication to prevent man-in-the-middle attacks. SMB signing provides this authentication by placing a digital signature into each SMB, which is then verified by both the client and the server. Implementation of SMB signing may negatively affect performance, because each packet needs to be signed and verified. If these settings are enabled on a server that is performing multiple roles, such as a small business server that is serving as a domain controller, file server, print server, and application server performance may be substantially slowed. Additionally, if you configure computers to ignore all unsigned SMB communications, older applications and operating systems will not be able to connect. However, if you completely disable all SMB signing, computers will be vulnerable to session hijacking attacks. When SMB signing policies are enabled on domain controllers running Windows Server 2003 and member computers running Windows Vista SP1 or Windows Server 2008 group policy processing will fail. A hotfix is available from Microsoft that resolves this issue; see Microsoft Knowledgebase Article 950876 for more details: http://support.microsoft.com/default.aspx/kb/950876/.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\LanmanWorkstation\Parameters:RequireSecuritySignature
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `1`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Microsoft network client: Digitally sign communications (always)
```

#### References

1. CCE-3652-5

<a id="rec-1-1-1-2-1-37"></a>

### 1.1.1.2.1.37 Set 'Interactive logon: Prompt user to change password before expiration' to '14' (Automated)

*PDF pages 114-114*

> **Derived for automation** (not CIS text): Interactive logon: Prompt user to change password before expiration = 14; HKLM\Software\Microsoft\Windows NT\CurrentVersion\Winlogon:passwordexpirywarning

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines how far in advance users are warned that their password will expire. It is recommended that you configure this policy setting to 14 days to sufficiently warn users when their passwords will expire.

#### Rationale

It is recommended that user passwords be configured to expire periodically. Users will need to be warned that their passwords are going to expire, or they may inadvertently be locked out of the computer when their passwords expire. This condition could lead to confusion for users who access the network locally, or make it impossible for users to access your organizationâ€ s network through dial-up or virtual private network (VPN) connections.

#### Impact

Users will see a dialog box prompt to change their password each time that they log on to the domain when their password is configured to expire in 14 or fewer days.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows NT\CurrentVersion\Winlogon:passwordexpirywarning
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `14`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Interactive logon: Prompt user to change password before expiration
```

#### References

1. CCE-3804-2

<a id="rec-1-1-1-2-1-38"></a>

### 1.1.1.2.1.38 Set 'Domain member: Maximum machine account password age' to '30' (Automated)

*PDF pages 115-115*

> **Derived for automation** (not CIS text): Domain member: Maximum machine account password age = 30

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines the maximum allowable age for a computer account password. By default, domain members automatically change their domain passwords every 30 days. If you increase this interval significantly or set it to 0 so that the computers no longer change their passwords, an attacker would have more time to undertake a brute force attack against one of the computer accounts.

#### Rationale

In Active Directorybased domains, each computer has an account and password just like every user. By default, the domain-joined computers automatically change their domain password every 30 days. If you increase this interval significantly, or set it to 0 so that the computers no longer change their passwords, an attacker will have more time to undertake a brute force attack to guess the password of one or more computer accounts.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `30`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Domain member: Maximum machine account password age
```

#### References

1. CCE-2984-3

<a id="rec-1-1-1-2-1-39"></a>

### 1.1.1.2.1.39 Set 'MSS: (SafeDllSearchMode) Enable Safe DLL search mode (recommended)' to 'Enabled' (Automated)

*PDF pages 116-117*

> **Derived for automation** (not CIS text): MSS: (SafeDllSearchMode) Enable Safe DLL search mode (recommended) = Enabled; HKLM\SYSTEM\CurrentControlSet\Control\Session Manager:SafeDllSearchMode; HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\ registry key. The entry appears as MSS: (SafeDllSearchMode) Enable Safe DLL search mode (recommended) in the SCE. The DLL search order can be configured to search for DLLs that are requested by running processes in one of two ways:. Search folders specified in the system path first, and then search the current working folder. . Search current working folder first, and then search the folders specified in the system path. When enabled, the registry value is set to 1. With a setting of 1, the system first searches the folders that are specified in the system path and then searches the current working folder. When disabled the registry value is set to 0 and the system first searches the current working folder and then searches the folders that are specified in the system path

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

The registry value entry SafeDllSearchMode was added to the template file in the HKEY_LOCAL_MACHINE\ SYSTEM\CurrentControlSet\Control\Session Manager\ registry key. The entry appears as MSS: (SafeDllSearchMode) Enable Safe DLL search mode (recommended) in the SCE. The DLL search order can be configured to search for DLLs that are requested by running processes in one of two ways: . Search folders specified in the system path first, and then search the current working folder. . Search current working folder first, and then search the folders specified in the system path. When enabled, the registry value is set to 1. With a setting of 1, the system first searches the folders that are specified in the system path and then searches the current working folder. When disabled the registry value is set to 0 and the system first searches the current working folder and then searches the folders that are specified in the system path.

#### Rationale

If a user unknowingly executes hostile code that was packaged with additional files that include modified versions of system DLLs, the hostile code could load its own versions of those DLLs and potentially increase the type and degree of damage the code can render.

#### Impact

Applications will be forced to search for DLLs in the system path first. For applications that require unique versions of these DLLs that are included with the application, this entry could cause performance or stability problems.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Session Manager:SafeDllSearchMode
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `1`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\MSS: (SafeDllSearchMode) Enable Safe DLL search mode (recommended)
```

#### Default Value

Enabled

#### References

1. CCE-3778-8

<a id="rec-1-1-1-2-1-40"></a>

### 1.1.1.2.1.40 Configure 'Interactive logon: Display user information when the session is locked' (Manual)

*PDF pages 118-119*

> **Derived for automation** (not CIS text): Interactive logon: Display user information when the session is locked =; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System:DontDisplayLockedUserId

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether the account name of the last user to log on to the client computers in your organization can display in each computer's respective Windows logon screen. If you enable this policy setting, intruders cannot collect account names visually from the screens of desktop or laptop computers in your organization.

#### Rationale

An attacker with access to the console (for example, someone with physical access or someone who is able to connect to the server through Terminal Services) could view the name of the last user who logged on to the server. The attacker could then try to guess the password, use a dictionary, or use a brute-force attack to try and log on.

#### Impact

Users will always have to type their user names when they log on to the servers.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System:DontDisplayLockedUserId
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Interactive logon: Display user information when the session is locked
```

#### Default Value

Not defined

#### References

1. CCE-17461-5

<a id="rec-1-1-1-2-1-41"></a>

### 1.1.1.2.1.41 Set 'MSS: (TcpMaxDataRetransmissions) How many times unacknowledged data is retransmitted (3 recommended, 5 is default)' to '3' (Automated)

*PDF pages 120-121*

> **Derived for automation** (not CIS text): MSS: (TcpMaxDataRetransmissions) How many times unacknowledged data is retransmitted (3 recommended, 5 is default) = 3; HKLM\System\CurrentControlSet\Services\Tcpip\Parameters:TcpMaxDataRetransmissions; HKLM\System\CurrentControlSet\Services\Tcpip \Parameters\ registry key. The entry appears as MSS:(TcpMaxDataRetransmissions) How many times unacknowledged data is retransmitted (3 recommended, 5 is default) in the SCE. This setting controls the number of times that TCP retransmits an individual data segment (non-connect segment) before the connection is aborted. The retransmission time-out is doubled with each successive retransmission on a connection. It is reset when responses resume. The base time-out value is dynamically determined by the measured round-trip time on the connection

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

The registry value entry TCPMaxDataRetransmissions was added to the template file in the HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Tcpip \Parameters\ registry key. The entry appears as MSS: (TcpMaxDataRetransmissions) How many times unacknowledged data is retransmitted (3 recommended, 5 is default) in the SCE. This setting controls the number of times that TCP retransmits an individual data segment (non-connect segment) before the connection is aborted. The retransmission time-out is doubled with each successive retransmission on a connection. It is reset when responses resume. The base time-out value is dynamically determined by the measured round-trip time on the connection.

#### Rationale

A malicious user could exhaust a target computer's resources if it never sent any acknowledgment messages for data that was transmitted by the target computer.

#### Impact

TCP starts a retransmission timer when each outbound segment is passed to the IP. If no acknowledgment is received for the data in a given segment before the timer expires, then the segment is retransmitted up to three times.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Tcpip\Parameters:TcpMaxDataRetransmissions
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `3`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\MSS: (TcpMaxDataRetransmissions) How many times unacknowledged data is retransmitted (3 recommended, 5 is default)
```

#### References

1. CCE-7613-3

<a id="rec-1-1-1-2-1-42"></a>

### 1.1.1.2.1.42 Set 'Domain member: Digitally sign secure channel data (when possible)' to 'Enabled' (Automated)

*PDF pages 122-123*

> **Derived for automation** (not CIS text): Domain member: Digitally sign secure channel data (when possible) = Enabled; HKLM\System\CurrentControlSet\Services\Netlogon\Parameters:signsecurechannel

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether a domain member should attempt to negotiate whether all secure channel traffic that it initiates must be digitally signed. Digital signatures protect the traffic from being modified by anyone who captures the data as it traverses the network. Microsoft recommends to configure the Domain member: Digitally sign secure channel data (when possible) setting to Enabled.

#### Rationale

When a computer joins a domain, a computer account is created. After it joins the domain, the computer uses the password for that account to create a secure channel with the domain controller for its domain every time that it restarts. Requests that are sent on the secure channel are authenticatedâ€and sensitive information such as passwords are encryptedâ€but the channel is not integrity-checked, and not all information is encrypted. If a computer is configured to always encrypt or sign secure channel data but the domain controller cannot sign or encrypt any portion of the secure channel data, the computer and domain controller cannot establish a secure channel. If the computer is configured to encrypt or sign secure channel data when possible, a secure channel can be established, but the level of encryption and signing is negotiated.

#### Impact

Digital encryption and signing of the â€œsecure channelâ€• is a good idea where it is supported. The secure channel protects domain credentials as they are sent to the domain controller. However, only Windows NT 4.0 with Service Pack 6a (SP6a) and subsequent versions of the Windows operating system support digital encryption and signing of the secure channel. Windows 98 Second Edition clients do not support it unless they have the Dsclient installed. Therefore, you cannot enable the Domain member: Digitally encrypt or sign secure channel data (always) setting on domain controllers that support Windows 98 clients as members of the domain. Potential impacts can include the following: â€¢ The ability to create or delete trust relationships with clients running versions of Windows earlier than Windows NT 4.0 with SP6a will be disabled. â€¢ Logons from clients running versions of Windows earlier than Windows NT 4.0 with SP6a will be disabled. â€¢ The ability to authenticate other domainsâ€ users from a domain controller running a version of Windows earlier than Windows NT 4.0 with SP6a in a trusted domain will be disabled. You can enable this policy setting after you eliminate all Windows 9x clients from the domain and upgrade all Windows NT 4.0 servers and domain controllers from trusted/trusting domains to Windows NT 4.0 with SP6a. You can enable the other two policy settings, Domain member: Digitally encrypt secure channel data (when possible) and Domain member: Digitally encrypt sign channel data (when possible), on all computers in the domain that support them and clients running versions of Windows earlier than Windows NT 4.0 with SP6a and applications that run on these versions of Windows will not be affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Netlogon\Parameters:signsecurechannel
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `1`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Domain member: Digitally sign secure channel data (when possible)
```

#### References

1. CCE-3514-7

<a id="rec-1-1-1-2-1-43"></a>

### 1.1.1.2.1.43 Set 'Domain member: Digitally encrypt secure channel data (when possible)' to 'Enabled' (Automated)

*PDF pages 124-125*

> **Derived for automation** (not CIS text): Domain member: Digitally encrypt secure channel data (when possible) = Enabled; HKLM\System\CurrentControlSet\Services\Netlogon\Parameters:sealsecurechannel

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether a domain member should attempt to negotiate encryption for all secure channel traffic that it initiates. If you enable this policy setting, the domain member will request encryption of all secure channel traffic. If you disable this policy setting, the domain member will be prevented from negotiating secure channel encryption. Microsoft recommends to configure the Domain member: Digitally encrypt secure channel data (when possible) setting to Enabled.

#### Rationale

When a computer running Windows NT, Windows 2000, or later versions of Windows joins a domain, a computer account is created. After it joins the domain, the computer uses the password for that account to create a secure channel with the domain controller for its domain every time that it restarts. Requests that are sent on the secure channel are authenticated—and sensitive information such as passwords are encrypted—but the channel is not integrity-checked, and not all information is encrypted. If a computer is configured to always encrypt or sign secure channel data but the domain controller cannot sign or encrypt any portion of the secure channel data, the computer and domain controller cannot establish a secure channel. If the computer is configured to encrypt or sign secure channel data when possible, a secure channel can be established, but the level of encryption and signing is negotiated.

#### Impact

Digital encryption and signing of the â€œsecure channelâ€• is a good idea where it is supported. The secure channel protects domain credentials as they are sent to the domain controller. However, only Windows NT 4.0 Service Pack 6a (SP6a) and subsequent versions of the Windows operating system support digital encryption and signing of the secure channel. Windows 98 Second Edition clients do not support it unless they have the Dsclient installed. Therefore, you cannot enable the Domain member: Digitally encrypt or sign secure channel data (always) setting on domain controllers that support Windows 98 clients as members of the domain. Potential impacts can include the following:

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Netlogon\Parameters:sealsecurechannel
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `1`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Domain member: Digitally encrypt secure channel data (when possible)
```

#### References

1. CCE-3796-0

<a id="rec-1-1-1-2-1-44"></a>

### 1.1.1.2.1.44 Configure 'Domain controller: LDAP server signing requirements' (Manual)

*PDF pages 126-127*

> **Derived for automation** (not CIS text): Domain controller: LDAP server signing requirements =; HKLM\System\CurrentControlSet\Services\NTDS\Parameters:ldapserverintegrity

#### Profile Applicability

- Level 1 - Domain Controller

#### Description

This policy setting determines whether the Lightweight Directory Access Protocol (LDAP) server requires LDAP clients to negotiate data signing.

#### Rationale

Unsigned network traffic is susceptible to man-in-the-middle attacks. In such attacks, an intruder captures packets between the server and the client, modifies them, and then forwards them to the client. Where LDAP servers are concerned, an attacker could cause a client to make decisions that are based on false records from the LDAP directory. To lower the risk of such an intrusion in an organizationâ€ s network, you can implement strong physical security measures to protect the network infrastructure. Also, you could implement Internet Protocol security (IPsec) authentication header mode (AH), which performs mutual authentication and packet integrity for IP traffic to make all types of man-in-the-middle attacks extremely difficult.

#### Impact

Clients that do not support LDAP signing will be unable to run LDAP queries against the domain controllers. All Windows 2000â€based computers in your organization that are managed from Windows Server 2003â€based or Windows XPâ€based computers and that use Windows NTÂ® Challenge/Response (NTLM) authentication must have Windows 2000 Service Pack 3 (SP3) installed. Alternatively, these clients must have a registry change. For information about this registry change, see article 325465, Windows 2000 domain controllers require SP3 or later when using Windows Server 2003 administration tools, in the Microsoft Knowledge Base (http://go.microsoft.com/fwlink/?LinkId=100900). Also, some non-Microsoft operating systems do not support LDAP signing. If you enable this policy setting, client computers that use those operating systems may be unable to access domain resources.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\NTDS\Parameters:ldapserverintegrity
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Domain controller: LDAP server signing requirements
```

#### References

1. CCE-3801-8

<a id="rec-1-1-1-2-1-45"></a>

### 1.1.1.2.1.45 Set 'Microsoft network client: Send unencrypted password to third-party SMB servers' to 'Disabled' (Automated)

*PDF pages 128-129*

> **Derived for automation** (not CIS text): Microsoft network client: Send unencrypted password to third-party SMB servers = Disabled; HKLM\System\CurrentControlSet\Services\LanmanWorkstation\Parameters:EnablePlainTextPassword

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

Disable this policy setting to prevent the SMB redirector from sending plaintext passwords during authentication to third-party SMB servers that do not support password encryption. It is recommended that you disable this policy setting unless there is a strong business case to enable it. If this policy setting is enabled, unencrypted passwords will be allowed across the network.

#### Rationale

If you enable this policy setting, the computer can transmit passwords in plaintext across the network to other computers that offer SMB services. These other computers may not use any of the SMB security mechanisms that are included with recent versions Windows.

#### Impact

Some very old applications and operating systems such as MS-DOS, Windows for Workgroups 3.11, and Windows 95a may not be able to communicate with the servers in your organization by means of the SMB protocol.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\LanmanWorkstation\Parameters:EnablePlainTextPassword
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `0`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Microsoft network client: Send unencrypted password to third-party SMB servers
```

#### References

1. CCE-2870-4

<a id="rec-1-1-1-2-1-46"></a>

### 1.1.1.2.1.46 Set 'Interactive logon: Do not require CTRL+ALT+DEL' to 'Disabled' (Automated)

*PDF pages 130-131*

> **Derived for automation** (not CIS text): Interactive logon: Do not require CTRL+ALT+DEL = Disabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System:DisableCAD

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether users must press CTRL+ALT+DEL before they log on. If you enable this policy setting, users can log on without this key combination. If you disable this policy setting, users must press CTRL+ALT+DEL before they log on to Windows unless they use a smart card for Windows logon. A smart card is a tamper-proof device that stores security information.

#### Rationale

Microsoft developed this feature to make it easier for users with certain types of physical impairments to log on to computers that run Windows. If users are not required to press CTRL+ALT+DEL, they are susceptible to attacks thattempt to intercept their passwords. If CTRL+ALT+DEL is required before logon, user passwords are communicated by means of a trusted path. An attacker could install a Trojan horse program that looks like the standard Windows logon dialog box and capture the user's password. The attacker would then be able to log on to the compromised account with whatever level of privilege that user has.

#### Impact

Unless they use a smart card to log on, users will have to simultaneously press three keys before the logon dialog box will display.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System:DisableCAD
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `0`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Interactive logon: Do not require CTRL+ALT+DEL
```

#### Default Value

Disabled

#### References

1. CCE-3060-1

<a id="rec-1-1-1-2-1-47"></a>

### 1.1.1.2.1.47 Configure 'Interactive logon: Message title for users attempting to log on' (Manual)

*PDF pages 132-133*

> **Derived for automation** (not CIS text): Interactive logon: Message title for users attempting to log on =; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System:LegalNoticeCaption

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

Microsoft recommends that you use this setting, if appropriate to your environment and your organization's business requirements, to help protect end user computers. This policy setting allows text to be specified in the title bar of the window that users see when they log on to the system.

#### Rationale

Displaying a warning message before logon may help prevent an attack by warning the attacker about the consequences of their misconduct before it happens. It may also help to reinforce corporate policy by notifying employees of the appropriate policy during the logon process.

#### Impact

Users will see a message in a dialog box before they can log on to the server console. Note that Windows XP and later versions of Windows support logon banners that can exceed 512 characters in length and that can also contain carriage-return line-feed sequences. However, Windows 2000-based clients cannot interpret and display these messages. You must use a Windows 2000-based computer to create a logon message policy that applies to Windows 2000-based computers. If you inadvertently create a logon message policy on a Windows Vista-based or Windows XP Professional-based computer and you discover that it does not display properly on Windows 2000-based computers, do the following: Change the setting to Not Defined, and then change the setting to the desired value by using a Windows 2000-based computer. Important: If you do not reconfigure this setting to Not Defined before reconfiguring the setting using a Windows 2000-based computer, the changes will not take effect properly.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System:LegalNoticeCaption
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Interactive logon: Message title for users attempting to log on
```

#### References

1. CCE-2790-4

<a id="rec-1-1-1-2-1-48"></a>

### 1.1.1.2.1.48 Configure 'Interactive logon: Message text for users attempting to log on' (Manual)

*PDF pages 134-135*

> **Derived for automation** (not CIS text): Interactive logon: Message text for users attempting to log on =; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System:LegalNoticeText

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

Microsoft recommends that you use this setting, if appropriate to your environment and your organization's business requirements, to help protect end user computers. This policy setting specifies a text message that displays to users when they log on.

#### Rationale

Displaying a warning message before logon may help prevent an attack by warning the attacker about the consequences of their misconduct before it happens. It may also help to reinforce corporate policy by notifying employees of the appropriate policy during the logon process. This text is often used for legal reasons—for example, to warn users about the ramifications of misusing company information or to warn them that their actions may be audited. Note: Any warning that you display should first be approved by your organization's legal and human resources representatives.

#### Impact

Users will see a message in a dialog box before they can log on to the server console. Note that Windows XP and later versions of Windows support logon banners that can exceed 512 characters in length and that can also contain carriage-return line-feed sequences. However, Windows 2000-based clients cannot interpret and display these messages. You must use a Windows 2000-based computer to create a logon message policy that applies to Windows 2000-based computers. If you inadvertently create a logon message policy on a Windows Vista-based or Windows XP Professional-based computer and you discover that it does not display properly on Windows 2000-based computers, do the following: Change the setting to Not Defined, and then change the setting to the desired value by using a Windows 2000-based computer. Important: If you do not reconfigure this setting to Not Defined before reconfiguring the setting using a Windows 2000-based computer, the changes will not take effect properly.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System:LegalNoticeText
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Interactive logon: Message text for users attempting to log on
```

#### References

1. CCE-3672-3

<a id="rec-1-1-1-2-1-49"></a>

### 1.1.1.2.1.49 Set 'MSS: (ScreenSaverGracePeriod) The time in seconds before the screen saver grace period expires (0 recommended)' to '0' (Automated)

*PDF pages 136-137*

> **Derived for automation** (not CIS text): MSS: (ScreenSaverGracePeriod) The time in seconds before the screen saver grace period expires (0 recommended) = 0; HKLM\Software\Microsoft\Windows NT\CurrentVersion\Winlogon:ScreenSaverGracePeriod; HKLM\SYSTEM\Software\Microsoft\ Windows NT\CurrentVersion\Winlogon\ registry key. The entry appears as MSS:(ScreenSaverGracePeriod) The time in seconds before the screen saver grace period expires (0 recommended) in the SCE. Windows includes a grace period between when the screen saver is launched and when the console is actually locked automatically when screen saver locking is enabled. This setting is configured to 0 seconds for both of the environments that are discussed in this guide

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

The registry value entry ScreenSaverGracePeriod was added to the template file in the HKEY_LOCAL_MACHINE\SYSTEM\Software\Microsoft\ Windows NT\CurrentVersion\Winlogon\ registry key. The entry appears as MSS: (ScreenSaverGracePeriod) The time in seconds before the screen saver grace period expires (0 recommended) in the SCE. Windows includes a grace period between when the screen saver is launched and when the console is actually locked automatically when screen saver locking is enabled. This setting is configured to 0 seconds for both of the environments that are discussed in this guide.

#### Rationale

The default grace period that is allowed for user movement before the screen saver lock takes effect is five seconds. If you leave the default grace period configuration, your computer is vulnerable to a potential attack from someone who could approach the console and attempt to log on to the computer before the lock takes effect. An entry to the registry can be made to adjust the length of the grace period.

#### Impact

Users will have to enter their passwords to resume their console sessions as soon as the screen saver activates.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows NT\CurrentVersion\Winlogon:ScreenSaverGracePeriod
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `0`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\MSS: (ScreenSaverGracePeriod) The time in seconds before the screen saver grace period expires (0 recommended)
```

#### References

1. CCE-3764-8

<a id="rec-1-1-1-2-1-50"></a>

### 1.1.1.2.1.50 Set 'Microsoft network client: Digitally sign communications (if server agrees)' to 'Enabled' (Automated)

*PDF pages 138-139*

> **Derived for automation** (not CIS text): Microsoft network client: Digitally sign communications (if server agrees) = Enabled; HKLM\System\CurrentControlSet\Services\LanmanWorkstation\Parameters:EnableSecuritySignature

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether the SMB client will attempt to negotiate SMB packet signing. The implementation of digital signing in Windowsbased networks helps to prevent sessions from being hijacked. If you enable this policy setting, the Microsoft network client will use signing only if the server with which it communicates accepts digitally signed communication. Microsoft recommends to enable The Microsoft network client: Digitally sign communications (if server agrees) setting. Note Enabling this policy setting on SMB clients on your network makes them fully effective for packet signing with all clients and servers in your environment.

#### Rationale

Session hijacking uses tools that allow attackers who have access to the same network as the client or server to interrupt, end, or steal a session in progress. Attackers can potentially intercept and modify unsigned SMB packets and then them so that the server might perform undesirable actions. Alternatively, the attacker could pose as the server or client after legitimate authentication and gain unauthorized access to data. SMB is the resource sharing protocol that is supported by many Windows operating systems. SMB signatures authenticate both users and the servers that host the data. If either side fails the authentication process, data transmission will not take place.

#### Impact

The Windows 2000 and later implementations of the SMB file and print sharing protocol support mutual authentication, which protect against session hijacking attacks and support message authentication to prevent man-in-the-middle attacks. SMB signing provides this authentication by placing a digital signature into each SMB, which is then verified by both the client and the server. Implementation of SMB signing may negatively affect performance, because each packet needs to be signed and verified. If these settings are enabled on a server that is performing multiple roles, such as a small business server that is serving as a domain controller, file server, print server, and application server performance may be substantially slowed. Additionally, if you configure computers to ignore all unsigned SMB communications, older applications and operating systems will not be able to connect. However, if you completely disable all SMB signing, computers will be vulnerable to session hijacking attacks. When SMB signing policies are enabled on domain controllers running Windows Server 2003 and member computers running Windows Vista SP1 or Windows Server 2008 group policy processing will fail. A hotfix is available from Microsoft that resolves this issue; see Microsoft Knowledgebase Article 950876 for more details: http://support.microsoft.com/default.aspx/kb/950876/.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\LanmanWorkstation\Parameters:EnableSecuritySignature
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `1`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Microsoft network client: Digitally sign communications (if server agrees)
```

#### References

1. CCE-8534-0

<a id="rec-1-1-1-2-1-51"></a>

### 1.1.1.2.1.51 Set 'Domain member: Digitally encrypt or sign secure channel data (always)' to 'Enabled' (Automated)

*PDF pages 140-141*

> **Derived for automation** (not CIS text): Domain member: Digitally encrypt or sign secure channel data (always) = Enabled; HKLM\System\CurrentControlSet\Services\Netlogon\Parameters:requiresignorseal

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether all secure channel traffic that is initiated by the domain member must be signed or encrypted. If a system is set to always encrypt or sign secure channel data, it cannot establish a secure channel with a domain controller that is not capable of signing or encrypting all secure channel traffic, because all secure channel data must be signed and encrypted. Microsoft recommends to configure the Domain member: Digitally encrypt or sign secure channel data (always) setting to Enabled.

#### Rationale

When a computer joins a domain, a computer account is created. After it joins the domain, the computer uses the password for that account to create a secure channel with the domain controller for its domain every time that it restarts. Requests that are sent on the secure channel are authenticatedâ€and sensitive information such as passwords are encryptedâ€but the channel is not integrity-checked, and not all information is encrypted. If a computer is configured to always encrypt or sign secure channel data but the domain controller cannot sign or encrypt any portion of the secure channel data, the computer and domain controller cannot establish a secure channel. If the computer is configured to encrypt or sign secure channel data when possible, a secure channel can be established, but the level of encryption and signing is negotiated.

#### Impact

Digital encryption and signing of the secure channel is a good idea where it is supported. The secure channel protects domain credentials as they are sent to the domain controller. However, only Windows NT 4.0 with Service Pack 6a (SP6a) and subsequent versions of the Windows operating system support digital encryption and signing of the secure channel. Windows 98 Second Edition clients do not support it unless they have the Dsclient installed. Therefore, you cannot enable the Domain member: Digitally encrypt or sign secure channel data (always) setting on domain controllers that support Windows 98 clients as members of the domain. Potential impacts can include the following: . The ability to create or delete trust relationships with clients running versions of Windows earlier than Windows NT 4.0 with SP6a will be disabled. . Logons from clients running versions of Windows earlier than Windows NT 4.0 with SP6a will be disabled. . The ability to authenticate other domains' users from a domain controller running a version of Windows earlier than Windows NT 4.0 with SP6a in a trusted domain will be disabled. You can enable this policy setting after you eliminate all Windows 9x clients from the domain and upgrade all Windows NT 4.0 servers and domain controllers from trusted/trusting domains to Windows NT 4.0 with SP6a. You can enable the other two policy settings, Domain member: Digitally encrypt secure channel data (when possible) and Domain member: Digitally encrypt sign channel data (when possible), on all computers in the domain that support them and clients running versions of Windows earlier than Windows NT 4.0 with SP6a and applications that run on these versions of Windows will not be affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Netlogon\Parameters:requiresignorseal
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `1`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Domain member: Digitally encrypt or sign secure channel data (always)
```

#### References

1. CCE-3731-7

<a id="rec-1-1-1-2-1-52"></a>

### 1.1.1.2.1.52 Set 'System objects: Strengthen default permissions of internal system objects (e.g. Symbolic Links)' to 'Enabled' (Automated)

*PDF pages 142-143*

> **Derived for automation** (not CIS text): System objects: Strengthen default permissions of internal system objects (e.g. Symbolic Links) = Enabled; HKLM\System\CurrentControlSet\Control\Session Manager:ProtectionMode

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines the strength of the default discretionary access control list (DACL) for objects. The setting helps secure objects that can be located and shared among processes and its default configuration strengthens the DACL, because it allows users who are not administrators to read shared objects but does not allow them to modify any that they did not create.

#### Rationale

This setting determines the strength of the default DACL for objects. Windows Server 2003 maintains a global list of shared computer resources so that objects can be located and shared among processes. Each type of object is created with a default DACL that specifies who can access the objects and with what permissions. If you enable this setting, the default DACL is strengthened because non-administrator users are allowed to read shared objects but not modify shared objects that they did not create.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Session Manager:ProtectionMode
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `1`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\System objects: Strengthen default permissions of internal system objects (e.g. Symbolic Links)
```

#### References

1. CCE-2963-7

<a id="rec-1-1-1-2-1-53"></a>

### 1.1.1.2.1.53 Set 'Network security: Do not store LAN Manager hash value on next password change' to 'Enabled' (Automated)

*PDF pages 144-145*

> **Derived for automation** (not CIS text): Network security: Do not store LAN Manager hash value on next password change = Enabled; HKLM\System\CurrentControlSet\Control\Lsa:NoLMHash

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether the LAN Manager (LM) hash value for the new password is stored when the password is changed. The LM hash is relatively weak and prone to attack compared to the cryptographically stronger Microsoft Windows NT® hash. Note Older operating systems and some third-party applications may fail when this policy setting is enabled. Also you will need to change the password on all accounts after you enable this setting.

#### Rationale

The SAM file can be targeted by attackers who seek access to username and password hashes. Such attacks use special tools to crack passwords, which can then be used to impersonate users and gain access to resources on your network. These types of attacks will not be prevented if you enable this policy setting, but it will be much more difficult for these types of attacks to succeed.

#### Impact

Earlier operating systems such as Windows 95, Windows 98, and Windows ME as well as some third-party applications will fail.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa:NoLMHash
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `1`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network security: Do not store LAN Manager hash value on next password change
```

#### Default Value

Disabled

#### References

1. CCE-3632-7

<a id="rec-1-1-1-2-1-54"></a>

### 1.1.1.2.1.54 Set 'Network access: Remotely accessible registry paths and sub-paths' to 'System\CurrentControlSet\Control\Print\Printers System\CurrentControlSet\Services\Eventlog Software\Microsoft\OLAP Server Software\Microsoft\Windows NT\CurrentVersion\Print Sof (Automated)

*PDF pages 146-147*

> **Derived for automation** (not CIS text): Network access: Remotely accessible registry paths and sub-paths = System\CurrentControlSet\Control\Print\Printers System\CurrentControlSet\Services\Eventlog Software\Microsoft\OLAP Server Software\Microsoft\Windows NT\CurrentVersion\Print Sof; HKLM\System\CurrentControlSet\Control\SecurePipeServers\Winreg\AllowedPaths:Machine

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines which registry paths and sub-paths will be accessible when an application or process references the WinReg key to determine access permissions. Note: In Windows XP this setting is called Network access: Remotely accessible registry paths, the setting with that same name in Windows Vista, Windows Server 2008, and Windows Server 2003 does not exist in Windows XP. Note: When you configure this setting you specify a list of one or more objects. The delimiter used when entering the list is a line feed or carriage return, that is, type the first object on the list, press the Enter button, type the next object, press Enter again, etc. The setting value is stored as a comma-delimited list in group policy security templates. It is also rendered as a comma-delimited list in Group Policy Editor's display pane and the Resultant Set of Policy console. It is recorded in the registry as a line-feed delimited list in a REG_MULTI_SZ value.

#### Rationale

The registry contains sensitive computer configuration information that could be used by an attacker to facilitate unauthorized activities. The fact that the default ACLs assigned throughout the registry are fairly restrictive and help to protect the registry from access by unauthorized users reduces the risk of such an attack.

#### Impact

Remote management tools such as the Microsoft Baseline Security Analyzer and Microsoft Systems Management Server require remote access to the registry to properly monitor and manage those computers. If you remove the default registry paths from the list of accessible ones, such remote management tools could fail. Note: If you want to allow remote access, you must also enable the Remote Registry service.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\SecurePipeServers\Winreg\AllowedPaths:Machine
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to System\CurrentControlSet\Control\Print\Printers System\CurrentControlSet\Services\Eventlog Software\Microsoft\OLAP Server Software\Microsoft\Windows NT\CurrentVersion\Print Software\Microsoft\Windows NT\CurrentVersion\Windows System\CurrentControlSet\Control\ContentIndex System\CurrentControlSet\Control\Terminal Server System\CurrentControlSet\Control\Terminal Server\UserConfig System\CurrentControlSet\Control\Terminal Server\DefaultUserConfiguration Software\Microsoft\Windows NT\CurrentVersion\Perflib System\CurrentControlSet\Services\SysmonLog.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Remotely accessible registry paths and sub-paths
```

#### Default Value

System\CurrentControlSet\Control\Print\Printers System\CurrentControlSet\Services\Eventlog, Software\Microsoft\OLAP Server Software\Microsoft\Windows NT\CurrentVersion\Print Software\Microsoft\Windows NT\CurrentVersion\Windows System\CurrentControlSet\Control\ContentIndex System\CurrentControlSet\Control\Terminal Server System\CurrentControlSet\Control\Terminal Server\UserConfig System\CurrentControlSet\Control\Terminal Server\DefaultUserConfiguration Software\Microsoft\Windows NT\CurrentVersion\Perflib System\CurrentControlSet\Services\SysmonLog

#### References

1. CCE-8325-3

<a id="rec-1-1-1-2-1-55"></a>

### 1.1.1.2.1.55 Configure 'System cryptography: Force strong key protection for user keys stored on the computer' (Manual)

*PDF pages 148-149*

> **Derived for automation** (not CIS text): System cryptography: Force strong key protection for user keys stored on the computer =; HKLM\Software\Policies\Microsoft\Cryptography:ForceKeyProtection

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether users' private keys (such as their S-MIME keys) require a password to be used. If you configure this policy setting so that users must provide a password—distinct from their domain password—every time that they use a key, then it will be more difficult for an attacker to access locally stored keys, even an attacker who discovers logon passwords.

#### Rationale

If a users account is compromised or their computer is inadvertently left unsecured the malicious user can use the keys stored for the user to access protected resources. You can configure this policy setting so that users must provide a password that is distinct from their domain password every time they use a key. This configuration makes it more difficult for an attacker to access locally stored user keys, even if the attacker takes control of the userâ€ s computer and determines their logon password.

#### Impact

Users will have to enter their password every time they access a key that is stored on their computer. For example, if users use an S-MIME certificate to digitally sign their e-mail they will be forced to enter the password for that certificate every time they send a signed e-mail message. For some organizations the overhead that is involved using this configuration may be too high. For end user computers that are used to access sensitive data this setting could be set to "User is prompted when the key is first used," but Microsoft does not recommend enforcing this setting on servers due to the significant impact on manageability. For example, if this setting is configured to "User is prompted when the key is first used" you may not be able to configure Remote Desktop Services to use SSL certificates. More information is available in the Windows PKI blog: http://blogs.technet.com/b/pki/archive/2009/06/17/what-is-a-strong-key-protection-in-windows.aspx.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Cryptography:ForceKeyProtection
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\System cryptography: Force strong key protection for user keys stored on the computer
```

#### References

1. CCE-8462-4

<a id="rec-1-1-1-2-1-56"></a>

### 1.1.1.2.1.56 Set 'MSS: (DisableIPSourceRouting) IP source routing protection level (protects against packet spoofing)' to 'Highest protection, source routing is completely disabled' (Automated)

*PDF pages 150-151*

> **Derived for automation** (not CIS text): MSS: (DisableIPSourceRouting) IP source routing protection level (protects against packet spoofing) = Highest protection, source routing is completely disabled; HKLM\System\CurrentControlSet\Services\Tcpip\Parameters:DisableIPSourceRouting; HKLM\System\CurrentControlSet\Services\Tcpip\Parameters\ registry key. The entry appears as MSS:(DisableIPSourceRouting) IP source routing protection level (protects against packet spoofing) in the SCE. IP source routing is a mechanism that allows the sender to determine the IP route that a datagram should take through the network. It is recommended to configure this setting to Not Defined for enterprise environments and to Highest Protection for high security environments to completely disable source routing

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

The registry value entry DisableIPSourceRouting was added to the template file in the HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Tcpip\Parameters\ registry key. The entry appears as MSS: (DisableIPSourceRouting) IP source routing protection level (protects against packet spoofing) in the SCE. IP source routing is a mechanism that allows the sender to determine the IP route that a datagram should take through the network. It is recommended to configure this setting to Not Defined for enterprise environments and to Highest Protection for high security environments to completely disable source routing.

#### Rationale

An attacker could use source routed packets to obscure their identity and location. Source routing allows a computer that sends a packet to specify the route that the packet takes.

#### Impact

If you configure this value to 2, all incoming source routed packets will be dropped.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Tcpip\Parameters:DisableIPSourceRouting
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `2`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\MSS: (DisableIPSourceRouting) IP source routing protection level (protects against packet spoofing)
```

#### References

1. CCE-3227-6

<a id="rec-1-1-1-2-1-57"></a>

### 1.1.1.2.1.57 Set 'MSS: (PerformRouterDiscovery) Allow IRDP to detect and configure Default Gateway addresses (could lead to DoS)' to 'Disabled' (Automated)

*PDF pages 152-153*

> **Derived for automation** (not CIS text): MSS: (PerformRouterDiscovery) Allow IRDP to detect and configure Default Gateway addresses (could lead to DoS) = Disabled; HKLM\System\CurrentControlSet\Services\Tcpip\Parameters:PerformRouterDiscovery; HKLM\System\CurrentControlSet\Services\Tcpip\Parameters\ registry key. The entry appears as MSS:(PerformRouterDiscovery) Allow IRDP to detect and configure Default Gateway addresses (could lead to DoS) in the SCE. This setting is used to enable or disable the Internet Router Discovery Protocol (IRDP), which allows the system to detect and configure default gateway addresses automatically as described in RFC 1256 on a per-interface basis

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

The registry value entry PerformRouterDiscovery was added to the template file in the HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Tcpip\Parameters\ registry key. The entry appears as MSS: (PerformRouterDiscovery) Allow IRDP to detect and configure Default Gateway addresses (could lead to DoS) in the SCE. This setting is used to enable or disable the Internet Router Discovery Protocol (IRDP), which allows the system to detect and configure default gateway addresses automatically as described in RFC 1256 on a per-interface basis.

#### Rationale

An attacker who has gained control of a computer on the same network segment could configure a computer on the network to impersonate a router. Other computers with IRDP enabled would then attempt to route their traffic through the already compromised computer.

#### Impact

If you disable this entry, Windows cannot automatically detect and configure default gateway addresses on the computer.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Tcpip\Parameters:PerformRouterDiscovery
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `0`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\MSS: (PerformRouterDiscovery) Allow IRDP to detect and configure Default Gateway addresses (could lead to DoS)
```

#### References

1. CCE-3509-7

<a id="rec-1-1-1-2-1-58"></a>

### 1.1.1.2.1.58 Set 'MSS: (TcpMaxConnectResponseRetransmissions) SYN-ACK retransmissions when a connection request is not acknowledged' to '3 & 6 seconds, half-open connections dropped after 21 seconds' (Automated)

*PDF pages 154-155*

> **Derived for automation** (not CIS text): MSS: (TcpMaxConnectResponseRetransmissions) SYN-ACK retransmissions when a connection request is not acknowledged = 3 & 6 seconds, half-open connections dropped after 21 seconds; HKLM\System\CurrentControlSet\Services\Tcpip\Parameters:TcpMaxConnectResponseRetransmissions

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This entry appears as MSS: (TcpMaxConnectResponseRetransmissions) SYN-ACK retransmissions when a connection request is not acknowledged in the SCE. This entry determines the number of times that TCP retransmits a SYN before it aborts the attempt. The retransmission time-out is doubled with each successive retransmission in a given connect attempt. The initial time-out value is three seconds. Not applicable to Windows Vista or Windows Server 2008.

#### Rationale

In a SYN flood attack, the attacker sends a continuous stream of SYN packets to a server. The server leaves the half-open connections open until it is overwhelmed and no longer is able to respond to legitimate requests.

#### Impact

If you configure this value to greater than or equal to 2, the stack will employ SYN-ATTACK protection internally. If you configure this entry to less than 2, the stack cannot read the registry values at all for SYN-ATTACK protection. This entry shortens the default amount of time that is needed to clean up a half-open TCP connection. A site that is under heavy attack might set the value as low as 1. A value of 0 is also valid. However, if this parameter is set to 0, SYN-ACKs will not be retransmitted at all and will time out in 3 seconds. If the value is this low, legitimate connection attempts from distant clients may fail.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Tcpip\Parameters:TcpMaxConnectResponseRetransmissions
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `2`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\MSS: (TcpMaxConnectResponseRetransmissions) SYN-ACK retransmissions when a connection request is not acknowledged
```

#### References

1. CCE-8472-3

<a id="rec-1-1-1-2-1-59"></a>

### 1.1.1.2.1.59 Set 'Microsoft network server: Disconnect clients when logon hours expire' to 'Enabled' (Automated)

*PDF pages 156-157*

> **Derived for automation** (not CIS text): Microsoft network server: Disconnect clients when logon hours expire = Enabled; HKLM\System\CurrentControlSet\Services\LanManServer\Parameters:enableforcedlogoff

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether to disconnect users who are connected to the local computer outside their user account's valid logon hours. It affects the SMB component. If you enable this policy setting, client sessions with the SMB service will be forcibly disconnected when the client's logon hours expire. If you disable this policy setting, established client sessions will be maintained after the client's logon hours expire. If you enable this policy setting you should also enable Network security: Force logoff when logon hours expire. If your organization configures logon hours for users, it makes sense to enable this policy setting.

#### Rationale

If your organization configures logon hours for users, then it makes sense to enable this policy setting. Otherwise, users who should not have access to network resources outside of their logon hours may actually be able to continue to use those resources with sessions that were established during allowed hours.

#### Impact

If logon hours are not used in your organization, this policy setting will have no impact. If logon hours are used, existing user sessions will be forcibly terminated when their logon hours expire.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\LanManServer\Parameters:enableforcedlogoff
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `1`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Microsoft network server: Disconnect clients when logon hours expire
```

#### References

1. CCE-3773-9

<a id="rec-1-1-1-2-1-60"></a>

### 1.1.1.2.1.60 Set 'Network access: Let Everyone permissions apply to anonymous users' to 'Disabled' (Automated)

*PDF pages 158-158*

> **Derived for automation** (not CIS text): Network access: Let Everyone permissions apply to anonymous users = Disabled; HKLM\System\CurrentControlSet\Control\Lsa:EveryoneIncludesAnonymous

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines what additional permissions are assigned for anonymous connections to the computer. If you enable this policy setting, anonymous Windows users are allowed to perform certain activities, such as enumerate the names of domain accounts and network shares. An unauthorized user could anonymously list account names and shared resources and use the information to guess passwords or perform social engineering attacks.

#### Rationale

An unauthorized user could anonymously list account names and shared resources and use the information to attempt to guess passwords, perform social engineering attacks, or launch denial of service (DoS) attacks.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa:EveryoneIncludesAnonymous
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `0`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Let Everyone permissions apply to anonymous users
```

#### References

1. CCE-3817-4

<a id="rec-1-1-1-2-1-61"></a>

### 1.1.1.2.1.61 Set 'Microsoft network server: Digitally sign communications (always)' to 'Enabled' (Automated)

*PDF pages 159-160*

> **Derived for automation** (not CIS text): Microsoft network server: Digitally sign communications (always) = Enabled; HKLM\System\CurrentControlSet\Services\LanManServer\Parameters:requiresecuritysignature

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines if the server side SMB service is required to perform SMB packet signing. Enable this policy setting in a mixed environment to prevent downstream clients from using the workstation as a network server.

#### Rationale

Session hijacking uses tools that allow attackers who have access to the same network as the client or server to interrupt, end, or steal a session in progress. Attackers can potentially intercept and modify unsigned SMB packets and then modify the traffic and forward it so that the server might perform undesirable actions. Alternatively, the attacker could pose as the server or client after legitimate authentication and gain unauthorized access to data. SMB is the resource sharing protocol that is supported by many Windows operating systems.SMB signatures authenticate both users and the servers that host the data. If either side fails the authentication process, data transmission will not take place.

#### Impact

The Windows 2000 and later implementations of the SMB file and print sharing protocol support mutual authentication, which protect against session hijacking attacks and support message authentication to prevent man-in-the-middle attacks. SMB signing provides this authentication by placing a digital signature into each SMB, which is then verified by both the client and the server. Implementation of SMB signing may negatively affect performance, because each packet needs to be signed and verified. If these settings are enabled on a server that is performing multiple roles, such as a small business server that is serving as a domain controller, file server, print server, and application server performance may be substantially slowed. Additionally, if you configure computers to ignore all unsigned SMB communications, older applications and operating systems will not be able to connect. However, if you completely disable all SMB signing, computers will be vulnerable to session hijacking attacks. When SMB signing policies are enabled on domain controllers running Windows Server 2003 and member computers running Windows Vista SP1 or Windows Server 2008 group policy processing will fail. A hotfix is available from Microsoft that resolves this issue; see Microsoft Knowledgebase Article 950876 for more details: http://support.microsoft.com/default.aspx/kb/950876/.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\LanManServer\Parameters:requiresecuritysignature
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `1`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Microsoft network server: Digitally sign communications (always)
```

#### Default Value

Enabled

#### References

1. CCE-3295-3

<a id="rec-1-1-1-2-1-62"></a>

### 1.1.1.2.1.62 Set 'Network security: LDAP client signing requirements' to 'Negotiate signing' or better (Automated)

*PDF pages 161-162*

> **Derived for automation** (not CIS text): Network security: LDAP client signing requirements = Negotiate signing; HKLM\System\CurrentControlSet\Services\LDAP:LDAPClientIntegrity

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines the level of data signing that is requested on behalf of clients that issue LDAP BIND requests, as follows: . None (least secure). The LDAP BIND request is issued with the caller-specified options. . Negotiate signing. If Transport Layer Security/Secure Sockets Layer (TLS/SSL) has not been started, the LDAP BIND request is initiated with the LDAP data signing option set in addition to the caller-specified options. If TLS/SSL has been started, the LDAP BIND request is initiated with the caller-specified options. . Require signature (most secure). This level is the same as Negotiate signing. However, if the LDAP server's intermediate saslBindInProgress response does not indicate that LDAP traffic signing is required, the caller is told that the LDAP BIND command request failed. Note: This policy setting does not have any impact on ldap_simple_bind or ldap_simple_bind_s. No Microsoft LDAP clients that are included with Windows XP Professional use ldap_simple_bind or ldap_simple_bind_s to communicate with a domain controller. The possible values for the Network security: LDAP client signing requirements setting are: . None . Negotiate signing . Require signature . Not Defined

#### Rationale

Unsigned network traffic is susceptible to man-in-the-middle attacks in which an intruder captures the packets between the client and server, modifies them, and then forwards them to the server. For an LDAP server, this susceptibility means that an attacker could cause a server to make decisions that are based on false or altered data from the LDAP queries. To lower this risk in your network, you can implement strong physical security measures to protect the network infrastructure. Also, you can make all types of man-in-the-middle attacks extremely difficult if you require digital signatures on all network packets by means of IPsec authentication headers.

#### Impact

If you configure the server to require LDAP signatures you must also configure the client. If you do not configure the client it will not be able to communicate with the server, which could cause many features to fail, including user authentication, Group Policy, and logon scripts.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\LDAP:LDAPClientIntegrity
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `1`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network security: LDAP client signing requirements
```

#### References

1. CCE-2819-1

<a id="rec-1-1-1-2-1-63"></a>

### 1.1.1.2.1.63 Set 'Devices: Allow undock without having to log on' to 'Disabled' (Automated)

*PDF pages 163-164*

> **Derived for automation** (not CIS text): Devices: Allow undock without having to log on = Disabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System:undockwithoutlogon

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether a portable computer can be undocked if the user does not log on to the system. Enable this policy setting to eliminate a Logon requirement and allow use of an external hardware eject button to undock the computer. If you disable this policy setting, a user must log on and have been assigned the Remove computer from docking station user right to undock the computer.

#### Rationale

If this policy setting is enabled, anyone with physical access to portable computers in docking stations could remove them and possibly tamper with them. However, the value of implementing this countermeasure is reduced by the following factors: . If attackers can restart the computer, they could remove it from the docking station after the BIOS starts but before the operating system starts. . This setting does not affect servers, because they typically are not installed in docking stations. . An attacker could steal the computer and the docking station together.

#### Impact

Users who have docked their computers will have to log on to the local console before they can undock their computers. For computers that do not have docking stations, this policy setting will have no impact.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System:undockwithoutlogon
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `0`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Devices: Allow undock without having to log on
```

#### References

1. CCE-3613-7

<a id="rec-1-1-1-2-1-64"></a>

### 1.1.1.2.1.64 Set 'Audit: Audit the access of global system objects' to 'Disabled' (Automated)

*PDF pages 165-166*

> **Derived for automation** (not CIS text): Audit: Audit the access of global system objects = Disabled; HKLM\System\CurrentControlSet\Control\Lsa:AuditBaseObjects

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting creates a default system access control list (SACL) for system objects such as mutexes (mutual exclusive), events, semaphores, and MS-DOS devices, and causes access to these system objects to be audited. If the Audit: Audit the access of global system objects setting is enabled, a very large number of security events could quickly fill the Security event log.

#### Rationale

A globally visible named object, if incorrectly secured, could be acted upon by malicious software that knows the name of the object. For instance, if a synchronization object such as a mutex had a poorly chosen discretionary access control list (DACL), then malicious software could access that mutex by name and cause the program that created it to malfunction. However, the risk of such an occurrence is very low.

#### Impact

If you enable the Audit: Audit the access of global system objects setting, a large number of security events could be generated, especially on busy domain controllers and application servers. Such an occurrence could cause servers to respond slowly and force the Security log to record numerous events of little significance. This policy setting can only be enabled or disabled, and there is no way to choose which events are recorded. Even organizations that have the resources to analyze events that are generated by this policy setting would not likely have the source code or a description of what each named object is used for. Therefore, it is unlikely that many organizations could benefit by enabling this policy setting.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa:AuditBaseObjects
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `0`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Audit: Audit the access of global system objects
```

#### Default Value

Disabled

#### References

1. CCE-3774-7

<a id="rec-1-1-1-2-1-65"></a>

### 1.1.1.2.1.65 Set 'MSS: (AutoReboot) Allow Windows to automatically restart after a system crash (recommended except for highly secure environments)' to 'Enabled' (Automated)

*PDF pages 167-168*

> **Derived for automation** (not CIS text): MSS: (AutoReboot) Allow Windows to automatically restart after a system crash (recommended except for highly secure environments) = Enabled; HKLM\SYSTEM\CurrentControlSet\Control\CrashControl:AutoReboot; HKLM\System\CurrentControlSet\Control\CrashControl\ subkey

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This entry appears as MSS: (AutoReboot) Allow Windows to automatically restart after a system crash (recommended except for highly secure environments) in the SCE. This entry, when enabled, permits a server to automatically reboot after a fatal crash. It is enabled by default, which is undesirable on highly secure servers. You can add this registry value to the template file in the HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\CrashControl\ subkey.

#### Rationale

There is some concern that a computer could get stuck in an endless loop of failures and reboots. However, the alternative to this entry may not be much more appealing—the computer will simply stop running.

#### Impact

The computer will no longer reboot automatically after a failure.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\CrashControl:AutoReboot
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `1`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\MSS: (AutoReboot) Allow Windows to automatically restart after a system crash (recommended except for highly secure environments)
```

#### Default Value

Enabled

#### References

1. CCE-7611-7

<a id="rec-1-1-1-2-1-66"></a>

### 1.1.1.2.1.66 Set 'Interactive logon: Require smart card' to 'Disabled' (Automated)

*PDF pages 169-170*

> **Derived for automation** (not CIS text): Interactive logon: Require smart card = Disabled; HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\System:scforceoption

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

Microsoft recommends that you use this setting, if appropriate to your environment and your organization's business requirements, to help protect end user computers. This policy setting requires users to log on to a computer with a smart card. Note: This setting applies to Windows 2000 computers, but it is not available through the Security Configuration Manager tools on these computers.

#### Rationale

It can be difficult to make users choose strong passwords, and even strong passwords are vulnerable to brute-force attacks if an attacker has sufficient time and computing resources.

#### Impact

All users of a computer with this setting enabled will have to use smart cards to log onto the local computer, which means that the organization will need a reliable public key infrastructure (PKI) as well as smart cards and smart card readers for these users. These requirements are significant challenges, because expertise and resources are required to plan for and deploy these technologies. However, Windows Server 2003 and later versions of Windows Server includes Certificate Services, a highly advanced service for implementing and managing certificates. When Certificate Services is combined with client computers that run Windows, features such as automatic user and computer enrollment and renewal become available. For more information about deploying Smart Cards with Windows Vista see the paper "Windows Vista Smart Card Infrastructure" available for download at the Microsoft Web site (http://www.microsoft.com/downloads/details.aspx?FamilyID=ac201438-3317-44d3-9638-07625fe397b9&displaylang=en).

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows\CurrentVersion\Policies\System:scforceoption
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `0`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Interactive logon: Require smart card
```

#### Default Value

Disabled

#### References

1. CCE-8542-3

<a id="rec-1-1-1-2-1-67"></a>

### 1.1.1.2.1.67 Configure 'Devices: Restrict floppy access to locally logged-on user only' (Manual)

*PDF pages 171-172*

> **Derived for automation** (not CIS text): Devices: Restrict floppy access to locally logged-on user only =; HKLM\Software\Microsoft\Windows NT\CurrentVersion\Winlogon:AllocateFloppies

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether removable floppy media are accessible to both local and remote users simultaneously. If you enable this policy setting, only the interactively logged-on user is allowed to access removable floppy media. If this policy setting is enabled and no one is logged on interactively, the floppy media is accessible over the network.

#### Rationale

A remote user could potentially access a mounted floppy that contains sensitive information. This risk is small because floppy disk drives are not automatically shared; administrators must deliberately choose to share the drive. However, administrators may wish to deny network users the ability to view data or run applications from removable media on the server.

#### Impact

Users who connect to the server over the network will not be able to use any floppy disk drives that are installed on the server whenever anyone is logged on to the local console of the server. System tools that require access to floppy disk drives will fail. For example, the Volume Shadow Copy service attempts to access all CD-ROM and floppy disk drives present on the computer when it initializes, and if the service cannot access one of these drives it will fail. This condition will cause the Windows Backup tool to fail if volume shadow copies were specified for the backup job. Any non-Microsoft backup products that use volume shadow copies will also fail.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows NT\CurrentVersion\Winlogon:AllocateFloppies
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Devices: Restrict floppy access to locally logged-on user only
```

#### Default Value

Disabled

#### References

1. CCE-2822-5

<a id="rec-1-1-1-2-1-68"></a>

### 1.1.1.2.1.68 Set 'Network access: Allow anonymous SID/Name translation' to 'Disabled' (Automated)

*PDF pages 173-174*

> **Derived for automation** (not CIS text): Network access: Allow anonymous SID/Name translation = Disabled

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether an anonymous user can request security identifier (SID) attributes for another user, or use a SID to obtain its corresponding user name. Disable this policy setting to prevent unauthenticated users from obtaining user names that are associated with their respective SIDs.

#### Rationale

If this policy setting is enabled, a user with local access could use the well-known Administrator's SID to learn the real name of the built-in Administrator account, even if it has been renamed. That person could then use the account name to initiate a password guessing attack.

#### Impact

Disabled is the default configuration for this policy setting on member computers; therefore it will have no impact on them. If you disable this policy setting on domain controllers, legacy computers may be unable to communicate with other computers in the domain. For example, the following computers may not work: . Windows NT 4.0based Remote Access Service servers. . Microsoft SQL Servers that run on Windows NT 3.xbased or Windows NT 4.0based computers. . Remote Access Service or Microsoft SQL servers that run on Windows 2000based computers and are located in Windows NT 3.x domains or Windows NT 4.0 domains.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `False`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Allow anonymous SID/Name translation
```

#### References

1. CCE-3402-5

<a id="rec-1-1-1-2-1-69"></a>

### 1.1.1.2.1.69 Set 'Domain member: Require strong (Windows 2000 or later) session key' to 'Enabled' (Automated)

*PDF pages 175-176*

> **Derived for automation** (not CIS text): Domain member: Require strong (Windows 2000 or later) session key = Enabled; HKLM\System\CurrentControlSet\Services\Netlogon\Parameters:requirestrongkey

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

When this policy setting is enabled, a secure channel can only be established with domain controllers that are capable of encrypting secure channel data with a strong (128-bit) session key. To enable this policy setting, all domain controllers in the domain must be able to encrypt secure channel data with a strong key, which means all domain controllers must be running Microsoft Windows 2000 or later. If communication to non-Windows 2000based domains is required, it is recommended that you disable this policy setting.

#### Rationale

Session keys that are used to establish secure channel communications between domain controllers and member computers are much stronger in Windows 2000 than they were in previous Microsoft operating systems. Whenever possible, you should take advantage of these stronger session keys to help protect secure channel communications from attacks thattempt to hijack network sessions and eavesdropping. (Eavesdropping is a form of hacking in which network data is read or altered in transit. The data can be modified to hide or change the sender, or be redirected.)

#### Impact

Computers that have this policy setting enabled will not be able to join Windows NT 4.0 domains, and trusts between Active Directory domains and Windows NT-style domains may not work properly. Also, computers that do not support this policy setting will not be able to join domains in which the domain controllers have this policy setting enabled.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Netlogon\Parameters:requirestrongkey
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `1`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Domain member: Require strong (Windows 2000 or later) session key
```

#### References

1. CCE-3478-5

<a id="rec-1-1-1-2-1-70"></a>

### 1.1.1.2.1.70 Set 'Network access: Remotely accessible registry paths' to 'System\CurrentControlSet\Control\ProductOptions System\CurrentControlSet\Control\Server Applications Software\Microsoft\Windows NT\CurrentVersion' (Automated)

*PDF pages 177-178*

> **Derived for automation** (not CIS text): Network access: Remotely accessible registry paths = System\CurrentControlSet\Control\ProductOptions System\CurrentControlSet\Control\Server Applications Software\Microsoft\Windows NT\CurrentVersion; HKLM\System\CurrentControlSet\Control\SecurePipeServers\Winreg\AllowedExactPaths:Machine

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines which registry paths will be accessible after referencing the WinReg key to determine access permissions to the paths. Note: This setting does not exist in Windows XP. There was a setting with that name in Windows XP, but it is called Network access: Remotely accessible registry paths and subpaths in Windows Server 2003, Windows Vista, and Windows Server 2008. Note: When you configure this setting you specify a list of one or more objects. The delimiter used when entering the list is a line feed or carriage return, that is, type the first object on the list, press the Enter button, type the next object, press Enter again, etc. The setting value is stored as a comma-delimited list in group policy security templates. It is also rendered as a comma-delimited list in Group Policy Editor's display pane and the Resultant Set of Policy console. It is recorded in the registry as a line-feed delimited list in a REG_MULTI_SZ value.

#### Rationale

The registry is a database that contains computer configuration information, and much of the information is sensitive. An attacker could use this information to facilitate unauthorized activities. To reduce the risk of such an attack, suitable ACLs are assigned throughout the registry to help protect it from access by unauthorized users.

#### Impact

Remote management tools such as the Microsoft Baseline Security Analyzer and Microsoft Systems Management Server require remote access to the registry to properly monitor and manage those computers. If you remove the default registry paths from the list of accessible ones, such remote management tools could fail. Note: If you want to allow remote access, you must also enable the Remote Registry service.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\SecurePipeServers\Winreg\AllowedExactPaths:Machine
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to System\CurrentControlSet\Control\ProductOptions System\CurrentControlSet\Control\Server Applications Software\Microsoft\Windows NT\CurrentVersion.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Remotely accessible registry paths
```

#### Default Value

System\CurrentControlSet\Control\ProductOptions System\CurrentControlSet\Control\Server Applications Software\Microsoft\Windows NT\CurrentVersion

#### References

1. CCE-3729-1

<a id="rec-1-1-1-2-1-71"></a>

### 1.1.1.2.1.71 Set 'Interactive logon: Number of previous logons to cache (in case domain controller is not available)' to '0' (Automated)

*PDF pages 179-180*

> **Derived for automation** (not CIS text): Interactive logon: Number of previous logons to cache (in case domain controller is not available) = 0; HKLM\Software\Microsoft\Windows NT\CurrentVersion\Winlogon:cachedlogonscount

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether a user can log on to a Windows domain using cached account information. Logon information for domain accounts can be cached locally to allow users to log on even if a domain controller cannot be contacted. This policy setting determines the number of unique users for whom logon information is cached locally. If this value is set to 0, the logon cache feature is disabled. An attacker who is able to access the file system of the server could locate this cached information and use a brute force attack to determine user passwords.

#### Rationale

The number that is assigned to this policy setting indicates the number of users whose logon information the servers will cache locally. If the number is set to 10, then the server caches logon information for 10 users. When an eleventh user logs on to the computer, the server overwrites the oldest cached logon session. Users who access the server console will have their logon credentials cached on that server. An attacker who is able to access the file system of the server could locate this cached information and use a brute force attack to attempt to determine user passwords. To mitigate this type of attack, Windows encrypts the information and obscures its physical location.

#### Impact

Users will be unable to log on to any computers if there is no domain controller available to authenticate them. Organizations may want to configure this value to 2 for end-user computers, especially for mobile users. A configuration value of 2 means that the userâ€ s logon information will still be in the cache, even if a member of the IT department has recently logged on to their computer to perform system maintenance. This method allows users to log on to their computers when they are not connected to the organizationâ€ s network.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows NT\CurrentVersion\Winlogon:cachedlogonscount
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `0`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Interactive logon: Number of previous logons to cache (in case domain controller is not available)
```

#### References

1. CCE-3709-3

<a id="rec-1-1-1-2-1-72"></a>

### 1.1.1.2.1.72 Configure 'Network access: Named Pipes that can be accessed anonymously' (Manual)

*PDF pages 181-182*

> **Derived for automation** (not CIS text): Network access: Named Pipes that can be accessed anonymously =; HKLM\System\CurrentControlSet\Services\LanManServer\Parameters:NullSessionPipes

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines which communication sessions, or pipes, will have attributes and permissions that allow anonymous access. Note: When you configure this setting you specify a list of one or more objects. The delimiter used when entering the list is a line feed or carriage return, that is, type the first object on the list, press the Enter button, type the next object, press Enter again, etc. The setting value is stored as a comma-delimited list in group policy security templates. It is also rendered as a comma-delimited list in Group Policy Editor's display pane and the Resultant Set of Policy console. It is recorded in the registry as a line-feed delimited list in a REG_MULTI_SZ value.

#### Rationale

You can restrict access over named pipes such as COMNAP and LOCATOR to help prevent unauthorized access to the network. The list of some of the default named pipes and their purpose is provided in the following list: Browser - Named pipe for the Computer Browser service. COMNAP - SNABase named pipe. Systems Network Architecture (SNA) is a collection of network protocols that were originally developed for IBM mainframe computers. COMNODE - SNA Server named pipe. EPMAPPER - End Point Mapper named pipe. LOCATOR - Remote Procedure Call Locator service named pipe. Lsarpc - Named pipe for the Local Security Authority Remote Procedure Call service. Netlogon - Named pipe for then NetLogon service. Samr - Named pipe for the Security Accounts Manager service. SPOOLSS - Named pipe for the Print Spooler service. SQL\QUERY - Default named pipe for SQL Server. Srvsvc - Named pipe for the Server service. TrkSvr - Distributed Link Tracking Server named pipe. TrkWks - Distributed Link Tracking Client named pipe. Wkssvc - Named pipe for the Workstation service.

#### Impact

This configuration will disable null session access over named pipes, and applications that rely on this feature or on unauthenticated access to named pipes will no longer function. For example, with Microsoft Commercial Internet System 1.0, the Internet Mail Service runs under the Inetinfo process. Inetinfo starts in the context of the System account. When Internet Mail Service needs to query the Microsoft SQL Server database, it uses the System account, which uses null credentials to access a SQL pipe on the computer that runs SQL Server. To avoid this problem, refer to the Microsoft Knowledge Base article How to access network files from IIS applications, which is located at http://support.microsoft.com/default.aspx?scid=207671.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\LanManServer\Parameters:NullSessionPipes
```

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Named Pipes that can be accessed anonymously
```

#### Default Value

COMNAP COMNODE SQL\QUERY SPOOLSS EPMAPPER LOCATOR TrkWks TrkSvr

#### References

1. CCE-3711-9

<a id="rec-1-1-1-2-1-73"></a>

### 1.1.1.2.1.73 Set 'Network access: Do not allow anonymous enumeration of SAM accounts and shares' to 'Enabled' (Automated)

*PDF pages 183-184*

> **Derived for automation** (not CIS text): Network access: Do not allow anonymous enumeration of SAM accounts and shares = Enabled; HKLM\System\CurrentControlSet\Control\Lsa:RestrictAnonymous

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting controls the ability of anonymous users to enumerate SAM accounts as well as shares. If you enable this policy setting, anonymous users will not be able to enumerate domain account user names and network share names on the workstations in your environment. The Network access: Do not allow anonymous enumeration of SAM accounts and shares setting is configured to Enabled for the two environments that are discussed in this guide.

#### Rationale

An unauthorized user could anonymously list account names and shared resources and use the information to attempt to guess passwords or perform social engineering attacks.

#### Impact

It will be impossible to grant access to users of another domain across a one-way trust because administrators in the trusting domain will be unable to enumerate lists of accounts in the other domain. Users who access file and print servers anonymously will be unable to list the shared network resources on those servers; the users will have to authenticate before they can view the lists of shared folders and printers.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa:RestrictAnonymous
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `1`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Do not allow anonymous enumeration of SAM accounts and shares
```

#### References

1. CCE-3591-5

<a id="rec-1-1-1-2-1-74"></a>

### 1.1.1.2.1.74 Set 'Recovery console: Allow automatic administrative logon' to 'Disabled' (Automated)

*PDF pages 185-185*

> **Derived for automation** (not CIS text): Recovery console: Allow automatic administrative logon = Disabled; HKLM\Software\Microsoft\Windows NT\CurrentVersion\Setup\RecoveryConsole:securitylevel

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

The recovery console is a command-line environment that is used to recover from system problems. If you enable this policy setting, the administrator account is automatically logged on to the recovery console when it is invoked during startup.

#### Rationale

The Recovery Console can be very useful when you need to troubleshoot and repair computers that do not start. However, it is dangerous to allow automatic logon to the console. Anyone could walk up to the server, disconnect the power to shut it down, restart it, select Recover Console from the Restart menu, and then assume full control of the server.

#### Impact

Users will have to enter a user name and password to access the Recovery Console.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows NT\CurrentVersion\Setup\RecoveryConsole:securitylevel
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `0`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Recovery console: Allow automatic administrative logon
```

#### References

1. CCE-3659-0

<a id="rec-1-1-1-2-1-75"></a>

### 1.1.1.2.1.75 Set 'Audit: Shut down system immediately if unable to log security audits' to 'Disabled' (Automated)

*PDF pages 186-187*

> **Derived for automation** (not CIS text): Audit: Shut down system immediately if unable to log security audits = Disabled; HKLM\System\CurrentControlSet\Control\Lsa:crashonauditfail

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether the system shuts down if it is unable to log Security events. It is a requirement for Trusted Computer System Evaluation Criteria (TCSEC)-C2 and Common Criteria certification to prevent auditable events from occurring if the audit system is unable to log them. Microsoft has chosen to meet this requirement by halting the system and displaying a stop message if the auditing system experiences a failure. When this policy setting is enabled, the system will be shut down if a security audit cannot be logged for any reason. If the Audit: Shut down system immediately if unable to log security audits setting is enabled, unplanned system failures can occur. Therefore, this policy setting is configured to Not Defined for both of the environments that are discussed in this chapter.

#### Rationale

If the computer is unable to record events to the Security log, critical evidence or important troubleshooting information may not be available for review after a security incident. Also, an attacker could potentially generate a large volume of Security log events to purposely force a computer shutdown.

#### Impact

If you enable this policy setting, the administrative burden can be significant, especially if you also configure the Retention method for the Security log to Do not overwrite events (clear log manually). This configuration causes a repudiation threat (a backup operator could deny that they backed up or restored data) to become a denial of service (DoS) vulnerability, because a server could be forced to shut down if it is overwhelmed with logon events and other security events that are written to the Security log. Also, because the shutdown is not graceful, it is possible that irreparable damage to the operating system, applications, or data could result. Although the NTFS file system guarantees its integrity when an ungraceful computer shutdown occurs, it cannot guarantee that every data file for every application will still be in a usable form when the computer restarts.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa:crashonauditfail
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `0`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Audit: Shut down system immediately if unable to log security audits
```

#### References

1. CCE-3430-6

<a id="rec-1-1-1-2-1-76"></a>

### 1.1.1.2.1.76 Set 'Microsoft network server: Digitally sign communications (if client agrees)' to 'Enabled' (Automated)

*PDF pages 188-189*

> **Derived for automation** (not CIS text): Microsoft network server: Digitally sign communications (if client agrees) = Enabled; HKLM\System\CurrentControlSet\Services\LanManServer\Parameters:enablesecuritysignature

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines if the server side SMB service is able to sign SMB packets if it is requested to do so by a client that attempts to establish a connection. If no signing request comes from the client, a connection will be allowed without a signature if the Microsoft network server: Digitally sign communications (always) setting is not enabled. Note Enable this policy setting on SMB clients on your network to make them fully effective for packet signing with all clients and servers in your environment.

#### Rationale

Session hijacking uses tools that allow attackers who have access to the same network as the client or server to interrupt, end, or steal a session in progress. Attackers can potentially intercept and modify unsigned SMB packets and then them so that the server might perform undesirable actions. Alternatively, the attacker could pose as the server or client after legitimate authentication and gain unauthorized access to data. SMB is the resource sharing protocol that is supported by many Windows operating systems. SMB signatures authenticate both users and the servers that host the data. If either side fails the authentication process, data transmission will not take place.

#### Impact

The Windows 2000 and later implementations of the SMB file and print sharing protocol support mutual authentication, which protect against session hijacking attacks and support message authentication to prevent man-in-the-middle attacks. SMB signing provides this authentication by placing a digital signature into each SMB, which is then verified by both the client and the server. Implementation of SMB signing may negatively affect performance, because each packet needs to be signed and verified. If these settings are enabled on a server that is performing multiple roles, such as a small business server that is serving as a domain controller, file server, print server, and application server performance may be substantially slowed. Additionally, if you configure computers to ignore all unsigned SMB communications, older applications and operating systems will not be able to connect. However, if you completely disable all SMB signing, computers will be vulnerable to session hijacking attacks. When SMB signing policies are enabled on domain controllers running Windows Server 2003 and member computers running Windows Vista SP1 or Windows Server 2008 group policy processing will fail. A hotfix is available from Microsoft that resolves this issue; see Microsoft Knowledgebase Article 950876 for more details: http://support.microsoft.com/default.aspx/kb/950876/.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\LanManServer\Parameters:enablesecuritysignature
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `1`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Microsoft network server: Digitally sign communications (if client agrees)
```

#### Default Value

Enabled

#### References

1. CCE-3189-8

<a id="rec-1-1-1-2-1-77"></a>

### 1.1.1.2.1.77 Set 'Network access: Sharing and security model for local accounts' to 'Classic - local users authenticate as themselves' (Automated)

*PDF pages 190-191*

> **Derived for automation** (not CIS text): Network access: Sharing and security model for local accounts = Classic - local users authenticate as themselves; HKLM\System\CurrentControlSet\Control\Lsa:ForceGuest

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines how network logons that use local accounts are authenticated. The Classic option allows precise control over access to resources, including the ability to assign different types of access to different users for the same resource. The Guest only option allows you to treat all users equally. In this context, all users authenticate as Guest only to receive the same access level to a given resource.

#### Rationale

With the Guest only model, any user who can authenticate to your computer over the network does so with guest privileges, which probably means that they will not have write access to shared resources on that computer. Although this restriction does increase security, it makes it more difficult for authorized users to access shared resources on those computers because ACLs on those resources must include access control entries (ACEs) for the Guest account. With the Classic model, local accounts should be password protected. Otherwise, if Guest access is enabled, anyone can use those user accounts to access shared system resources.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa:ForceGuest
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `0`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Sharing and security model for local accounts
```

#### Default Value

Classic - local users authenticate as themselves

#### References

1. CCE-3112-0

<a id="rec-1-1-1-2-1-78"></a>

### 1.1.1.2.1.78 Set 'Network access: Do not allow anonymous enumeration of SAM accounts' to 'Enabled' (Automated)

*PDF pages 192-193*

> **Derived for automation** (not CIS text): Network access: Do not allow anonymous enumeration of SAM accounts = Enabled; HKLM\System\CurrentControlSet\Control\Lsa:RestrictAnonymousSAM

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting controls the ability of anonymous users to enumerate the accounts in the Security Accounts Manager (SAM). If you enable this policy setting, users with anonymous connections cannot enumerate domain account user names on the workstations in your environment. This policy setting also allows additional restrictions on anonymous connections.

#### Rationale

An unauthorized user could anonymously list account names and use the information to perform social engineering attacks or attempt to guess passwords. (Social engineering attacks try to deceive users in some way to obtain passwords or some form of security information.)

#### Impact

It will be impossible to establish trusts with Windows NT 4.0â€based domains. Also, client computers that run older versions of the Windows operating system such as Windows NT 3.51 and Windows 95 will experience problems when they try to use resources on the server.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa:RestrictAnonymousSAM
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `1`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Do not allow anonymous enumeration of SAM accounts
```

#### References

1. CCE-3631-9

<a id="rec-1-1-1-2-1-79"></a>

### 1.1.1.2.1.79 Set 'Interactive logon: Require Domain Controller authentication to unlock workstation' to 'Enabled' (Automated)

*PDF pages 194-195*

> **Derived for automation** (not CIS text): Interactive logon: Require Domain Controller authentication to unlock workstation = Enabled; HKLM\Software\Microsoft\Windows NT\CurrentVersion\Winlogon:ForceUnlockLogon

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

Logon information is required to unlock a locked computer. For domain accounts, the Interactive logon: Require Domain Controller authentication to unlock workstation setting determines whether it is necessary to contact a domain controller to unlock a computer. If you enable this setting, a domain controller must authenticate the domain account that is being used to unlock the computer. If you disable this setting, logon information confirmation with a domain controller is not required for a user to unlock the computer. However, if you configure the Interactive logon: Number of previous logons to cache (in case domain controller is not available) setting to a value that is greater than zero, then the user's cached credentials will be used to unlock the computer. Note: This setting applies to Windows 2000 computers, but it is not available through the Security Configuration Manager tools on these computers.

#### Rationale

By default, the computer caches in memory the credentials of any users who are authenticated locally. The computer uses these cached credentials to authenticate anyone who attempts to unlock the console. When cached credentials are used, any changes that have recently been made to the accountâ€such as user rights assignments, account lockout, or the account being disabledâ€are not considered or applied after the account is authenticated. User privileges are not updated, and (more importantly) disabled accounts are still able to unlock the console of the computer.

#### Impact

When the console on a computer is locked, either by a user or automatically by a screen saver time-out, the console can only be unlocked if the user is able to re-authenticate to the domain controller. If no domain controller is available, then users cannot unlock their workstations. If you configure the Interactive logon: Number of previous logons to cache (in case domain controller is not available) setting to 0, users whose domain controllers are unavailable (such as mobile or remote users) will not be able to log on.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\Software\Microsoft\Windows NT\CurrentVersion\Winlogon:ForceUnlockLogon
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `1`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Interactive logon: Require Domain Controller authentication to unlock workstation
```

#### References

1. CCE-3504-8

<a id="rec-1-1-1-2-1-80"></a>

### 1.1.1.2.1.80 Set 'Network access: Do not allow storage of credentials or .NET Passports for network authentication' to 'Enabled' (Automated)

*PDF pages 196-197*

> **Derived for automation** (not CIS text): Network access: Do not allow storage of credentials or .NET Passports for network authentication = Enabled; HKLM\System\CurrentControlSet\Control\Lsa:DisableDomainCreds

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether the Stored User Names and Passwords feature may save passwords or credentials for later use when it gains domain authentication. If you enable this policy setting, the Stored User Names and Passwords feature of Windows does not store passwords and credentials.

#### Rationale

Passwords that are cached can be accessed by the user when logged on to the computer. Although this information may sound obvious, a problem can arise if the user unknowingly executes hostile code that reads the passwords and forwards them to another, unauthorized user.

#### Impact

Users will be forced to enter passwords whenever they log on to their Passport account or other network resources that aren't accessible to their domain account. Testing has shown that clients running Windows Vista or Windows Server 2008 will be unable to connect to Distributed File System (DFS) shares in untrusted domains. Enabling this setting also makes it impossible to specify alternate credentials for scheduled tasks, this can cause a variety of problems. For example, some third party backup products will no longer work. This policy setting should have no impact on users who access network resources that are configured to allow access with their Active Directorybased domain account.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa:DisableDomainCreds
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `1`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Network access: Do not allow storage of credentials or .NET Passports for network authentication
```

#### Default Value

Disabled

#### References

1. CCE-3420-7

<a id="rec-1-1-1-2-1-81"></a>

### 1.1.1.2.1.81 Set 'MSS: (EnableDeadGWDetect) Allow automatic detection of dead network gateways (could lead to DoS)' to 'Disabled' (Automated)

*PDF pages 198-198*

> **Derived for automation** (not CIS text): MSS: (EnableDeadGWDetect) Allow automatic detection of dead network gateways (could lead to DoS) = Disabled; HKLM\System\CurrentControlSet\Services\Tcpip\Parameters:EnableDeadGWDetect

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This entry appears as MSS: (EnableDeadGWDetect) Allow automatic detection of dead network gateways (could lead to DoS) in the SCE. When dead gateway detection is enabled, the IP may change to a backup gateway if a number of connections experience difficulty. Not applicable to Windows Vista or Windows Server 2008.

#### Rationale

An attacker could force the server to switch gateways, potentially to an unintended one. This would be very difficult to do, so the value of this entry is small.

#### Impact

If you configure this value to 0, Windows cannot detect dead gateways and automatically switch to alternates.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Tcpip\Parameters:EnableDeadGWDetect
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `0`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\MSS: (EnableDeadGWDetect) Allow automatic detection of dead network gateways (could lead to DoS)
```

#### References

1. CCE-2919-9

<a id="rec-1-1-1-2-1-82"></a>

### 1.1.1.2.1.82 Set 'System cryptography: Use FIPS compliant algorithms for encryption, hashing, and signing' to 'Disabled' (Automated)

*PDF pages 199-200*

> **Derived for automation** (not CIS text): System cryptography: Use FIPS compliant algorithms for encryption, hashing, and signing = Disabled; HKLM\System\CurrentControlSet\Control\Lsa:FIPSAlgorithmPolicy; HKLM\System\CurrentControlSet\Control\Lsa\FIPSAlgorithmPolicy, with Windows Vista and later versions of Windows it is stored at HKLM\System\CurrentControlSet\Control\Lsa\FIPSAlgorithmPolicy\Enabled. This means that you must use Windows XP or Windows Server 2003 to edit group policies and security templates which will be applied to computers running Windows XP or Windows Server 2003. However, when editing group policies or security templates which will be applied to computers running Windows Vista or Windows Server 2008 you must use Windows Vista or Windows Server 2008

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether the Transport Layer Security/Secure Sockets Layer (TLS/SSL) Security Provider supports only the TLS_RSA_WITH_3DES_EDE_CBC_SHA cipher suite. Although this policy setting increases security, most public Web sites that are secured with TLS or SSL do not support these algorithms. Client computers that have this policy setting enabled will also be unable to connect to Terminal Services on servers that are not configured to use the FIPS compliant algorithms. Note If you enable this policy setting, computer performance will be slower because the 3DES process is performed on each block of data in the file three times. This policy setting should only be enabled if your organization is required to be FIPS compliant. Important: This setting is recorded in different registry locations depending upon the version of Windows being used. For Windows XP and Windows Server 2003 it is stored at HKLM\System\CurrentControlSet\Control\Lsa\FIPSAlgorithmPolicy, with Windows Vista and later versions of Windows it is stored at HKLM\System\CurrentControlSet\Control\Lsa\FIPSAlgorithmPolicy\Enabled. This means that you must use Windows XP or Windows Server 2003 to edit group policies and security templates which will be applied to computers running Windows XP or Windows Server 2003. However, when editing group policies or security templates which will be applied to computers running Windows Vista or Windows Server 2008 you must use Windows Vista or Windows Server 2008.

#### Rationale

You can enable this policy setting to ensure that the computer will use the most powerful algorithms that are available for digital encryption, hashing and signing. Use of these algorithms will minimize the risk of compromise of digitally encrypted or signed data by an unauthorized user.

#### Impact

Client computers that have this policy setting enabled will be unable to communicate by means of digitally encrypted or signed protocols with servers that do not support these algorithms. Network clients that do not support these algorithms will not be able to use servers that require them for network communications. For example, many Apache-based Web servers are not configured to support TLS. If you enable this setting, you also need to configure Internet Explorer to use TLS. This policy setting also affects the encryption level that is used for the Remote Desktop Protocol (RDP). The Remote Desktop Connection tool uses the RDP protocol to communicate with servers that run Terminal Services and client computers that are configured for remote control; RDP connections will fail if both computers are not configured to use the same encryption algorithms. To enable Internet Explore to use TLS 1. On the Internet Explorer Tools menu, click Internet Options. 2. Click the Advanced tab. 3. Select the Use TLS 1.0 check box. It is also possible to configure this policy setting through Group Policy or by using the Internet Explorer Administrators Kit. Client computers running Windows XP, Windows XP SP1 and Windows XP SP2 that try to connect to a Terminal Services server that has this setting enabled will be unable to communicate with the server until an updated version of the Terminal Services client is installed. This issue could aslo affect Remote Assistance and Remote Desktop connections. For more information about the issue and how to resolve it see "Remote Assistance connection to Windows Server 2003 with FIPS encryption does not work" at http://support.microsoft.com/default.aspx?scid=kb;en-us;811770.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa:FIPSAlgorithmPolicy
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `0`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\System cryptography: Use FIPS compliant algorithms for encryption, hashing, and signing
```

#### References

1. CCE-3441-3

<a id="rec-1-1-1-2-1-83"></a>

### 1.1.1.2.1.83 Set 'Audit: Audit the use of Backup and Restore privilege' to 'Disabled' (Automated)

*PDF pages 201-202*

> **Derived for automation** (not CIS text): Audit: Audit the use of Backup and Restore privilege = Disabled; HKLM\System\CurrentControlSet\Control\Lsa:fullprivilegeauditing

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether to audit the use of all user privileges, including Backup and Restore, when the Audit privilege use setting is in effect. If you enable both policies, an audit event will be generated for every file that is backed up or restored. If the Audit: Audit the use of Backup and Restore privilege setting is enabled, a very large number of security events could quickly fill the Security event log.

#### Rationale

When back up and restore is used it creates a copy of the file system that is identical to the target of the backup. Making regular backups and restore volumes is an important part of a your incident response plan, but a malicious user could use a legitimate backup copy to get access to information or spoof a legitimate network resource to compromise your enterprise.

#### Impact

If you enable this policy setting, a large number of security events could be generated, which could cause servers to respond slowly and force the Security event log to record numerous events of little significance. If you increase the Security log size to reduce the chances of a system shutdown, an excessively large log file may affect system performance.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa:fullprivilegeauditing
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `00`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Audit: Audit the use of Backup and Restore privilege
```

#### Default Value

Disabled

#### References

1. CCE-3814-1

<a id="rec-1-1-1-2-1-84"></a>

### 1.1.1.2.1.84 Set 'MSS: (EnableICMPRedirect) Allow ICMP redirects to override OSPF generated routes' to 'Disabled' (Automated)

*PDF pages 203-204*

> **Derived for automation** (not CIS text): MSS: (EnableICMPRedirect) Allow ICMP redirects to override OSPF generated routes = Disabled; HKLM\System\CurrentControlSet\Services\Tcpip\Parameters:EnableICMPRedirect; HKLM\System\CurrentControlSet\Services\Tcpip\Parameters\ registry key. The entry appears as MSS:(EnableICMPRedirect) Allow ICMP redirects to override OSPF generated routes in the SCE. Internet Control Message Protocol (ICMP) redirects cause the stack to plumb host routes. These routes override the Open Shortest Path First (OSPF)generated routes. It is recommended to configure this setting to Not Defined for enterprise environments and to Disabled for high security environments

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

The registry value entry EnableICMPRedirect was added to the template file in the HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Tcpip\Parameters\ registry key. The entry appears as MSS: (EnableICMPRedirect) Allow ICMP redirects to override OSPF generated routes in the SCE. Internet Control Message Protocol (ICMP) redirects cause the stack to plumb host routes. These routes override the Open Shortest Path First (OSPF)generated routes. It is recommended to configure this setting to Not Defined for enterprise environments and to Disabled for high security environments.

#### Rationale

This behavior is expected. The problem is that the 10 minute time-out period for the ICMP redirect-plumbed routes temporarily creates a network situation in which traffic will no longer be routed properly for the affected host.

#### Impact

When Routing and Remote Access Service (RRAS) is configured as an autonomous system boundary router (ASBR), it does not correctly import connected interface subnet routes. Instead, this router injects host routes into the OSPF routes. However, the OSPF router cannot be used as an ASBR router, and when connected interface subnet routes are imported into OSPF the result is confusing routing tables with strange routing paths.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Tcpip\Parameters:EnableICMPRedirect
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `0`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\MSS: (EnableICMPRedirect) Allow ICMP redirects to override OSPF generated routes
```

#### References

1. CCE-3725-9

<a id="rec-1-1-1-2-1-85"></a>

### 1.1.1.2.1.85 Set 'MSS: (NoDefaultExempt) Configure IPSec exemptions for various types of network traffic.' to 'Only ISAKMP is exempt (recommended for Windows Server 2003)' (Automated)

*PDF pages 205-206*

> **Derived for automation** (not CIS text): MSS: (NoDefaultExempt) Configure IPSec exemptions for various types of network traffic. = Only ISAKMP is exempt (recommended for Windows Server 2003); HKLM\System\CurrentControlSet\Services\IPSEC:NoDefaultExempt; HKLM\System\CurrentControlSet\Services\IPSEC\ registry key. The entry appears as MSS:(NoDefaultExempt) Configure IPSec exemptions for various types of network traffic in the SCE. The default exemptions to IPsec policy filters are documented in the online help for the specific operating system. These filters make it possible for Internet Key Exchange (IKE) and the Kerberos authentication protocol to function. The filters also make it possible for the network Quality of Service (QoS) to be signaled (RSVP) when the data traffic is secured by IPsec, and for traffic that IPsec might not secure such as multicast and broadcast traffic. IPsec is increasingly used for basic host-firewall packet filtering, particularly in Internet-exposed scenarios, and the affect of these default exemptions has not been fully understood. Therefore, some IPsec administrators may create IPsec policies that they think are secure, but are not actually secure against inbound attacks that use the default exemptions. For additional information, see the Knowledge Base article 811832, IPSec Default Exemptions Can Be Used to Bypass IPsec Protection in Some Scenarios

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

The registry value entry NoDefaultExempt was added to the template file in the HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\IPSEC\ registry key. The entry appears as MSS: (NoDefaultExempt) Configure IPSec exemptions for various types of network traffic in the SCE. The default exemptions to IPsec policy filters are documented in the online help for the specific operating system. These filters make it possible for Internet Key Exchange (IKE) and the Kerberos authentication protocol to function. The filters also make it possible for the network Quality of Service (QoS) to be signaled (RSVP) when the data traffic is secured by IPsec, and for traffic that IPsec might not secure such as multicast and broadcast traffic. IPsec is increasingly used for basic host-firewall packet filtering, particularly in Internet-exposed scenarios, and the affect of these default exemptions has not been fully understood. Therefore, some IPsec administrators may create IPsec policies that they think are secure, but are not actually secure against inbound attacks that use the default exemptions. For additional information, see the Knowledge Base article 811832, IPSec Default Exemptions Can Be Used to Bypass IPsec Protection in Some Scenarios.

#### Rationale

As IPsec is increasingly used for basic host-firewall packet filtering, particularly in Internet-exposed scenarios, the affect of these default exemptions has not been fully understood. Some IPsec administrators may create IPsec policies that they think are secure, but are not actually secure against inbound attacks that use the default exemptions. Attackers could forge network traffic that appears to consist of legitimate IKE, RSVP, or Kerberos protocol packets but direct them to other network services on the host.

#### Impact

After you enable this entry, security policies that already exist may have to be changed to work correctly. For details, refer to the Microsoft Knowledge Base article "IPSec Default Exemptions Can Be Used to Bypass IPsec Protection in Some Scenarios" at http://support.microsoft.com/default.aspx?kbid=811832.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed. This group policy object is backed by the following registry location:

```
HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\IPSEC:NoDefaultExempt
```

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `3`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\MSS: (NoDefaultExempt) Configure IPSec exemptions for various types of network traffic.
```

#### Default Value

Enabled

#### References

1. CCE-8601-7

## 1.1.1.2.2 Audit Policy

<a id="rec-1-1-1-2-2-1"></a>

### 1.1.1.2.2.1 Set 'Audit directory service access' to 'Failure' (Automated)

*PDF pages 208-209*

> **Derived for automation** (not CIS text): Audit directory service access = Failure

#### Profile Applicability

- Level 1 - Domain Controller

#### Description

This policy setting determines whether to audit user access to an Active Directory object that has its own specified system access control list (SACL). If you define the Audit directory service access setting, you can specify whether to audit successes, failures, or not audit the event type at all. Success audits generate an audit entry when a user successfully accesses an Active Directory object that has a specified SACL. Failure audits generate an audit entry when a user unsuccessfully attempts to access an Active Directory object that has a specified SACL. If you enable the Audit directory service access setting in the DCBP and configure SACLs on directory objects, a large volume of entries can be generated in the Security logs on domain controllers. You should only enable this setting if you actually intend to use the information that is created. The following includes important security events that the Audit directory service access setting records in the Security log: Event ID Event description ID Description 566 A generic object operation took place.

#### Rationale

If audit settings are not configured, it can be difficult or impossible to determine what occurred during a security incident. However, if audit settings are configured so that events are generated for all activities the Security log will be filled with data and hard to use. Also, you can use a large amount of data storage as well as adversely affect overall computer performance if you configure audit settings for a large number of objects. If failure auditing is used and the Audit: Shut down system immediately if unable to log security audits setting in the Security Options section of Group Policy is enabled, an attacker could generate millions of failure events such as logon failures in order to fill the Security log and force the computer to shut down, creating a Denial of Service. If security logs are allowed to be overwritten, an attacker can overwrite part or all of their activity by generating large numbers of events so that the evidence of their intrusion is overwritten.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Failure`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Audit Policy\Audit directory service access
```

#### References

1. CCE-2827-4

<a id="rec-1-1-1-2-2-2"></a>

### 1.1.1.2.2.2 Set 'Audit account logon events' to 'Success, Failure' (Automated)

*PDF pages 210-211*

> **Derived for automation** (not CIS text): Audit account logon events = Success, Failure

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether to audit each instance of a user who logs on to or off from another computer that validates the account. Authentication of a domain user account on a domain controller generates an account logon event that is logged in the domain controller's Security log. Authentication of a local user on a local computer generates a logon event that is logged in the local Security log. No account logoff events are logged. The following table includes the important security events that this policy setting logs in the Security log. These event IDs can be useful when you want to create custom alerts to monitor any software suite, such as Microsoft Operations Manager (MOM). Table 4.3 Account Logon Events Event ID Event description 672 An authentication service (AS) ticket was successfully issued and validated. In Windows Server 2003 with SP1, the type of this event will be Success Audit for successful requests or Failure Audit for failed requests. 673 A ticket granting service (TGS) ticket was granted. A TGS is a ticket that is issued by the Kerberos version 5 TGS that allows a user to authenticate to a specific service in the domain. Windows Server 2003 with SP1 will log successes and failures for this event type. 674 A security principal renewed an AS ticket or a TGS ticket. 675 Pre-authentication failed. This event is generated on a Key Distribution Center (KDC) when a user enters an incorrect password. 676 Authentication ticket request failed. This event is not generated by Windows Server 2003 with SP1. Other Windows versions use this event to indicate an authentication failure that was not due to incorrect credentials. 677 A TGS ticket was not granted. This event is not generated by Windows Server 2003 with SP1, which uses a failure audit event with ID 672 for this case. 678 An account was successfully mapped to a domain account. 681 Logon failure. A domain account logon was attempted. This event is only generated by domain controllers. 682 A user has reconnected to a disconnected Terminal Server session. 683 A user disconnected a Terminal Server session but did not log off.

#### Rationale

If audit settings are not configured, it can be difficult or impossible to determine what occurred during a security incident. However, if audit settings are configured so that events are generated for all activities the Security log will be filled with data and hard to use. Also, you can use a large amount of data storage as well as adversely affect overall computer performance if you configure audit settings for a large number of objects. If failure auditing is used and the Audit: Shut down system immediately if unable to log security audits setting in the Security Options section of Group Policy is enabled, an attacker could generate millions of failure events such as logon failures in order to fill the Security log and force the computer to shut down, creating a Denial of Service. If security logs are allowed to be overwritten, an attacker can overwrite part or all of their activity by generating large numbers of events so that the evidence of their intrusion is overwritten.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Success, Failure`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Audit Policy\Audit account logon events
```

#### Default Value

Success

#### References

1. CCE-3321-7

<a id="rec-1-1-1-2-2-3"></a>

### 1.1.1.2.2.3 Set 'Audit logon events' to 'Success, Failure' (Automated)

*PDF pages 212-213*

> **Derived for automation** (not CIS text): Audit logon events = Success, Failure

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

The prescribed GPOs from Microsoft include settings that configure the audit categories present in previous versions of Windows. If you use the script and the GPOs included with this security guidance, these settings will not apply to computers running Windows Vista. The GPOs intended for use in enterprise environments have been designed to work with Windows XP based computers. Settings for audit categories are included in these GPOs so that computers running Windows XP in your environment receive the recommended audit policy settings for Windows XPbased computers. You can configure the Audit policy settings in Windows Vista at the following location in the Group Policy Object Editor: Computer Configuration\Windows Settings\Security Settings \Local Policies\Audit Policy

#### Rationale

If audit settings are not configured, it can be difficult or impossible to determine what occurred during a security incident. However, if audit settings are configured so that events are generated for all activities the Security log will be filled with data and hard to use. Also, you can use a large amount of data storage as well as adversely affect overall computer performance if you configure audit settings for a large number of objects. If failure auditing is used and the Audit: Shut down system immediately if unable to log security audits setting in the Security Options section of Group Policy is enabled, an attacker could generate millions of failure events such as logon failures in order to fill the Security log and force the computer to shut down, creating a Denial of Service. If security logs are allowed to be overwritten, an attacker can overwrite part or all of their activity by generating large numbers of events so that the evidence of their intrusion is overwritten.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Success, Failure`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Audit Policy\Audit logon events
```

#### Default Value

Success

#### References

1. CCE-3603-8

<a id="rec-1-1-1-2-2-4"></a>

### 1.1.1.2.2.4 Set 'Audit process tracking' to 'No Auditing' (Automated)

*PDF pages 214-215*

> **Derived for automation** (not CIS text): Audit process tracking = No Auditing

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether to audit detailed tracking information for events such as program activation, process exit, handle duplication, and indirect object access. Enabling Audit process tracking will generate a large number of events, so typically it is set to No Auditing. However, this setting can provide a great benefit during an incident response from the detailed log of the processes started and the time when they were launched.

#### Rationale

If audit settings are not configured, it can be difficult or impossible to determine what occurred during a security incident. However, if audit settings are configured so that events are generated for all activities the Security log will be filled with data and hard to use. Also, you can use a large amount of data storage as well as adversely affect overall computer performance if you configure audit settings for a large number of objects. If failure auditing is used and the Audit: Shut down system immediately if unable to log security audits setting in the Security Options section of Group Policy is enabled, an attacker could generate millions of failure events such as logon failures in order to fill the Security log and force the computer to shut down, creating a Denial of Service. If security logs are allowed to be overwritten, an attacker can overwrite part or all of their activity by generating large numbers of events so that the evidence of their intrusion is overwritten.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `No Auditing`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Audit Policy\Audit process tracking
```

#### Default Value

Not defined

#### References

1. CCE-3510-5

<a id="rec-1-1-1-2-2-5"></a>

### 1.1.1.2.2.5 Set 'Audit account management' to 'Success, Failure' (Automated)

*PDF pages 216-218*

> **Derived for automation** (not CIS text): Audit account management = Success, Failure

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether to audit each account management event on a computer. Examples of account management events include: . A user account or group is created, changed, or deleted. . A user account is renamed, disabled, or enabled. . A password is set or changed. Organizations need to be able to determine who creates, modifies, or deletes both domain and local accounts. Unauthorized changes could indicate mistaken changes made by an administrator who does not understand how to follow organizational policies, but could also indicate a deliberate attack. The following table includes the important security events that this policy setting records in the Security log. These event IDs can be useful when you want to create custom alerts to monitor any software suite, such as MOM. Most operational management software can be customized with scripts to capture or flag events that are based on these event IDs. Table 4.4 Account Management Events Event ID Event description 624 A user account was created. 627 A user password was changed. 628 A user password was set. 630 A user account was deleted. 631 A global group was created. 632 A member was added to a global group. 633 A member was removed from a global group. 634 A global group was deleted. 635 A new local group was created. 636 A member was added to a local group. 637 A member was removed from a local group. 638 A local group was deleted. 639 A local group account was changed. 641 A global group account was changed. 642 A user account was changed. 643 A domain policy was modified. 644 A user account was automatically locked. 645 A computer account was created. 646 A computer account was changed. 647 A computer account was deleted. 648 A local security group with security disabled was created. Note: SECURITY_DISABLED in the formal name means that this group cannot be used to grant permissions in access checks. 649 A local security group with security disabled was changed. 650 A member was added to a security-disabled local security group. 651 A member was removed from a security-disabled local security group. 652 A security-disabled local group was deleted. 653 A security-disabled global group was created. 654 A security-disabled global group was changed. 655 A member was added to a security-disabled global group. 656 A member was removed from a security-disabled global group. 657 A security-disabled global group was deleted. 658 A security-enabled universal group was created. 659 A security-enabled universal group was changed. 660 A member was added to a security-enabled universal group. 661 A member was removed from a security-enabled universal group. 662 A security-enabled universal group was deleted. 663 A security-disabled universal group was created. 664 A security-disabled universal group was changed. 665 A member was added to a security-disabled universal group. 666 A member was removed from a security-disabled universal group. 667 A security-disabled universal group was deleted. 668 A group type was changed. 684 The security descriptor of administrative group members was set. Note: Every 60 minutes on a domain controller, a background thread searches all members of administrative groups (such as domain, enterprise, and schema administrators) and applies a fixed security descriptor on them. This event is logged. 685 Name of an account was changed.

#### Rationale

If audit settings are not configured, it can be difficult or impossible to determine what occurred during a security incident. However, if audit settings are configured so that events are generated for all activities the Security log will be filled with data and hard to use. Also, you can use a large amount of data storage as well as adversely affect overall computer performance if you configure audit settings for a large number of objects. If failure auditing is used and the Audit: Shut down system immediately if unable to log security audits setting in the Security Options section of Group Policy is enabled, an attacker could generate millions of failure events such as logon failures in order to fill the Security log and force the computer to shut down, creating a Denial of Service. If security logs are allowed to be overwritten, an attacker can overwrite part or all of their activity by generating large numbers of events so that the evidence of their intrusion is overwritten.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Success, Failure`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Audit Policy\Audit account management
```

#### References

1. CCE-3427-2

<a id="rec-1-1-1-2-2-6"></a>

### 1.1.1.2.2.6 Set 'Audit policy change' to 'Success' (minimum) or 'Success and Failure' (Automated)

*PDF pages 219-220*

> **Derived for automation** (not CIS text): Audit policy change = Success' (minimum) or 'Success and Failure

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines whether to audit every incident of a change to user rights assignment policies, Windows Firewall policies, Trust policies, or changes to the Audit policy itself. The recommended settings would let you see any account privileges that an attacker attempts to elevate—for example, by adding the Debug programs privilege or the Back up files and directories privilege.

#### Rationale

If audit settings are not configured, it can be difficult or impossible to determine what occurred during a security incident. However, if audit settings are configured so that events are generated for all activities the Security log will be filled with data and hard to use. Also, you can use a large amount of data storage as well as adversely affect overall computer performance if you configure audit settings for a large number of objects. If failure auditing is used and the Audit: Shut down system immediately if unable to log security audits setting in the Security Options section of Group Policy is enabled, an attacker could generate millions of failure events such as logon failures in order to fill the Security log and force the computer to shut down, creating a Denial of Service. If security logs are allowed to be overwritten, an attacker can overwrite part or all of their activity by generating large numbers of events so that the evidence of their intrusion is overwritten.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Success` or `Success and Failure`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Audit Policy\Audit policy change
```

#### References

1. CCE-3546-9

<a id="rec-1-1-1-2-2-7"></a>

### 1.1.1.2.2.7 Set 'Audit system events' to 'Success' (minimum) or 'Success and Failure' (Automated)

*PDF pages 221-222*

> **Derived for automation** (not CIS text): Audit system events = Success' (minimum) or 'Success and Failure

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting is very important because it allows you to monitor system events that succeed and fail, and provides a record of these events that may help determine instances of unauthorized system access. System events include starting or shutting down computers in your environment, full event logs, or other security-related events that affect the entire system.

#### Rationale

If audit settings are not configured, it can be difficult or impossible to determine what occurred during a security incident. However, if audit settings are configured so that events are generated for all activities the Security log will be filled with data and hard to use. Also, you can use a large amount of data storage as well as adversely affect overall computer performance if you configure audit settings for a large number of objects. If failure auditing is used and the Audit: Shut down system immediately if unable to log security audits setting in the Security Options section of Group Policy is enabled, an attacker could generate millions of failure events such as logon failures in order to fill the Security log and force the computer to shut down, creating a Denial of Service. If security logs are allowed to be overwritten, an attacker can overwrite part or all of their activity by generating large numbers of events so that the evidence of their intrusion is overwritten.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Success` or `Success and Failure`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Audit Policy\Audit system events
```

#### References

1. CCE-3594-9

<a id="rec-1-1-1-2-2-8"></a>

### 1.1.1.2.2.8 Set 'Audit privilege use' to 'Failure' (minimum) or 'Success and Failure' (Automated)

*PDF pages 223-224*

> **Derived for automation** (not CIS text): Audit privilege use = Failure' (minimum) or 'Success and Failure

#### Profile Applicability

- Level 1 - Domain Controller

- Level 1 - Member Server

#### Description

This policy setting determines whether to audit each instance of a user exercising a user right. If you configure this value to Success, an audit entry is generated each time that a user right is exercised successfully. If you configure this value to Failure, an audit entry is generated each time that a user right is exercised unsuccessfully. This policy setting can generate a very large number of event records.

#### Rationale

If audit settings are not configured, it can be difficult or impossible to determine what occurred during a security incident. However, if audit settings are configured so that events are generated for all activities the Security log will be filled with data and hard to use. Also, you can use a large amount of data storage as well as adversely affect overall computer performance if you configure audit settings for a large number of objects. If failure auditing is used and the Audit: Shut down system immediately if unable to log security audits setting in the Security Options section of Group Policy is enabled, an attacker could generate millions of failure events such as logon failures in order to fill the Security log and force the computer to shut down, creating a Denial of Service. If security logs are allowed to be overwritten, an attacker can overwrite part or all of their activity by generating large numbers of events so that the evidence of their intrusion is overwritten.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Failure` or `Success and Failure`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Audit Policy\Audit privilege use
```

#### References

1. CCE-3211-0

<a id="rec-1-1-1-2-2-9"></a>

### 1.1.1.2.2.9 Configure 'Audit object access' (Manual)

*PDF pages 225-226*

> **Derived for automation** (not CIS text): Audit object access =

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

Earlier security GPOs from Microsoft include settings that configure the audit categories in previous versions of Windows. These earlier GPOs do not apply to computers running Windows Vista. The GPOs intended for use in enterprise environments have been designed to work with Windows XP-based computers. Settings for audit categories are included in these GPOs so that computers running Windows XP in your environment receive the recommended audit policy settings for Windows XPbased computers. You can configure the Audit policy settings in Windows Vista at the following location in the Group Policy Object Editor: Computer Configuration\Windows Settings\Security Settings \Local Policies\Audit Policy

#### Rationale

If audit settings are not configured, it can be difficult or impossible to determine what occurred during a security incident. However, if audit settings are configured so that events are generated for all activities the Security log will be filled with data and hard to use. Also, you can use a large amount of data storage as well as adversely affect overall computer performance if you configure audit settings for a large number of objects. If failure auditing is used and the Audit: Shut down system immediately if unable to log security audits setting in the Security Options section of Group Policy is enabled, an attacker could generate millions of failure events such as logon failures in order to fill the Security log and force the computer to shut down, creating a Denial of Service. If security logs are allowed to be overwritten, an attacker can overwrite part or all of their activity by generating large numbers of events so that the evidence of their intrusion is overwritten.

#### Impact

If no audit settings are configured, or if audit settings are too lax on the computers in your organization, security incidents might not be detected or not enough evidence will be available for network forensic analysis after security incidents occur. However, if audit settings are too severe, critically important entries in the Security log may be obscured by all of the meaningless entries and computer performance and the available amount of data storage may be seriously affected. Companies that operate in certain regulated industries may have legal obligations to log certain events or activities.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\Audit Policy\Audit object access
```

#### References

1. CCE-3286-2

## 1.1.1.2.3 User Rights Assignment

<a id="rec-1-1-1-2-3-1"></a>

### 1.1.1.2.3.1 Set 'Allow log on through Terminal Services' to 'Administrators' (Automated)

*PDF pages 228-229*

> **Derived for automation** (not CIS text): Allow log on through Terminal Services = Administrators

#### Profile Applicability

- Level 1 - Domain Controller

#### Description

This policy setting determines which users or groups have the right to log on as a Terminal Services client. Remote desktop users require this user right. If your organization uses Remote Assistance as part of its help desk strategy, create a group and assign it this user right through Group Policy. If the help desk in your organization does not use Remote Assistance, assign this user right only to the Administrators group or use the restricted groups feature to ensure that no user accounts are part of the Remote Desktop Users group. Restrict this user right to the Administrators group, and possibly the Remote Desktop Users group, to prevent unwanted users from gaining access to computers on your network by means of the Remote Assistance feature. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

Any account with the Allow log on through Terminal Services user right can log on to the remote console of the computer. If you do not restrict this user right to legitimate users who need to log on to the console of the computer, unauthorized users could download and run malicious software to elevate their privileges.

#### Impact

Removal of the Allow log on through Terminal Services user right from other groups or membership changes in these default groups could limit the abilities of users who perform specific administrative roles in your environment. You should confirm that delegated activities will not be adversely affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Allow log on through Terminal Services
```

#### Default Value

Administrators, Remote Desktop Users

#### References

1. CCE-3499-1

<a id="rec-1-1-1-2-3-2"></a>

### 1.1.1.2.3.2 Set 'Allow log on through Terminal Services' to 'Administrators, Remote desktop Users' (Automated)

*PDF pages 230-231*

> **Derived for automation** (not CIS text): Allow log on through Terminal Services = Administrators, Remote desktop Users

#### Profile Applicability

- Level 1 - Member Server

#### Description

This policy setting determines which users or groups have the right to log on as a Terminal Services client. Remote desktop users require this user right. If your organization uses Remote Assistance as part of its help desk strategy, create a group and assign it this user right through Group Policy. If the help desk in your organization does not use Remote Assistance, assign this user right only to the Administrators group or use the restricted groups feature to ensure that no user accounts are part of the Remote Desktop Users group. Restrict this user right to the Administrators group, and possibly the Remote Desktop Users group, to prevent unwanted users from gaining access to computers on your network by means of the Remote Assistance feature. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

Any account with the Allow log on through Terminal Services user right can log on to the remote console of the computer. If you do not restrict this user right to legitimate users who need to log on to the console of the computer, unauthorized users could download and run malicious software to elevate their privileges.

#### Impact

Removal of the Allow log on through Terminal Services user right from other groups or membership changes in these default groups could limit the abilities of users who perform specific administrative roles in your environment. You should confirm that delegated activities will not be adversely affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators, Remote desktop Users`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Allow log on through Terminal Services
```

#### Default Value

Administrators, Remote Desktop Users

#### References

1. CCE-3499-1

<a id="rec-1-1-1-2-3-3"></a>

### 1.1.1.2.3.3 Set 'Take ownership of files or other objects' to 'Administrators' (Automated)

*PDF pages 232-232*

> **Derived for automation** (not CIS text): Take ownership of files or other objects = Administrators

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting allows users to take ownership of files, folders, registry keys, processes, or threads. This user right bypasses any permissions that are in place to protect objects to give ownership to the specified user. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

Any users with the Take ownership of files or other objects user right can take control of any object, regardless of the permissions on that object, and then make any changes they wish to that object. Such changes could result in exposure of data, corruption of data, or a denial of service (DoS) condition.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Take ownership of files or other objects
```

#### References

1. CCE-2848-0

<a id="rec-1-1-1-2-3-4"></a>

### 1.1.1.2.3.4 Set 'Enable computer and user accounts to be trusted for delegation' to 'Administrators' (Automated)

*PDF pages 233-233*

> **Derived for automation** (not CIS text): Enable computer and user accounts to be trusted for delegation = Administrators

#### Profile Applicability

- Level 1 - Domain Controller

#### Description

This policy setting allows users to change the Trusted for Delegation setting on a computer object in Active Directory. Abuse of this privilege could allow unauthorized users to impersonate other users on the network. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

Misuse of the Enable computer and user accounts to be trusted for delegation user right could allow unauthorized users to impersonate other users on the network. An attacker could exploit this privilege to gain access to network resources and make it difficult to determine what has happened after a security incident.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Enable computer and user accounts to be trusted for delegation
```

#### Default Value

Administrators

#### References

1. CCE-3473-6

<a id="rec-1-1-1-2-3-5"></a>

### 1.1.1.2.3.5 Configure 'Enable computer and user accounts to be trusted for delegation' (Manual)

*PDF pages 234-234*

> **Derived for automation** (not CIS text): Enable computer and user accounts to be trusted for delegation =

#### Profile Applicability

- Level 1 - Domain Controller

#### Description

This policy setting allows users to change the Trusted for Delegation setting on a computer object in Active Directory. Abuse of this privilege could allow unauthorized users to impersonate other users on the network. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

Misuse of the Enable computer and user accounts to be trusted for delegation user right could allow unauthorized users to impersonate other users on the network. An attacker could exploit this privilege to gain access to network resources and make it difficult to determine what has happened after a security incident.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Enable computer and user accounts to be trusted for delegation
```

#### Default Value

Administrators

#### References

1. CCE-3473-6

<a id="rec-1-1-1-2-3-6"></a>

### 1.1.1.2.3.6 Set 'Remove computer from docking station' to 'Administrators' (Automated)

*PDF pages 235-236*

> **Derived for automation** (not CIS text): Remove computer from docking station = Administrators

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting allows the user of a portable computer to click Eject PC on the Start menu to undock the computer. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

Anyone who has the Remove computer from docking station user right can log on and then remove a portable computer from its docking station. If this setting is not defined, it has the same effect as if everyone was granted this right. However, the value of implementing this countermeasure is reduced by the following factors: . If attackers can restart the computer, they could remove it from the docking station after the BIOS starts but before the operating system starts. . This setting does not affect servers, because they typically are not installed in docking stations. . An attacker could steal the computer and the docking station together.

#### Impact

In Windows XP and Windows Server 2003 only members of the local Administrators and Power Users groups are granted this right by default. In later versions of Windows members of the local Administrators and Users groups have this right by default. Other user accounts must be explicitly granted the right as necessary. If your organization's users are not members of these groups on their portable computers, they will be unable to remove their own portable computers from their docking stations without shutting them down first. Therefore, on Windows XP, you may want to assign the Remove computer from docking station privilege to the local Users group for portable computers.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Remove computer from docking station
```

#### Default Value

Administrators, Power Users

#### References

1. CCE-2663-3

<a id="rec-1-1-1-2-3-7"></a>

### 1.1.1.2.3.7 Configure 'Create permanent shared objects' (Manual)

*PDF pages 237-237*

> **Derived for automation** (not CIS text): Create permanent shared objects =

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This user right is useful to kernel-mode components that extend the object namespace. However, components that run in kernel mode have this user right inherently. Therefore, it is typically not necessary to specifically assign this user right. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

Users who have the Create permanent shared objects user right could create new shared objects and expose sensitive data to the network.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Create permanent shared objects
```

#### Default Value

No One

#### References

1. CCE-3269-8

<a id="rec-1-1-1-2-3-8"></a>

### 1.1.1.2.3.8 Set 'Debug programs' to 'Administrators' (Automated)

*PDF pages 238-239*

> **Derived for automation** (not CIS text): Debug programs = Administrators

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines which user accounts will have the right to attach a debugger to any process or to the kernel, which provides complete access to sensitive and critical operating system components. Developers who are debugging their own applications do not need to be assigned this user right; however, developers who are debugging new system components will need it. Note Microsoft released several security updates in October 2003 that used a version of Update.exe that required the administrator to have the Debug programs user right. Administrators who did not have this user right were unable to install these security updates until they reconfigured their user rights. This is not typical behavior for operating system updates. For more information, see Knowledge Base article 830846: Windows Product Updates may stop responding or may use most or all the CPU resources. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

The Debug programs user right can be exploited to capture sensitive computer information from system memory, or to access and modify kernel or application structures. Some attack tools exploit this user right to extract hashed passwords and other private security information, or to insert rootkit code. By default, the Debug programs user right is assigned only to administrators, which helps to mitigate the risk from this vulnerability. The value of removing this user right from members of the Administrators group is diminished by the fact that a malicious user who has administrative privileges can bypass the countermeasure by launching processes under the Local System account.

#### Impact

If you revoke this user right, no one will be able to debug programs. If you do revoke this privilege from all accounts and a problem arises that requires an application to be debugged on a production server, you can move the server to a different OU temporarily and assign the Debug programs user right to a separate Group Policy for that OU. The service account that is used for the cluster service needs the Debug programs privilege; if it does not have it, Windows Clustering will fail. For additional information about how to configure Windows Clustering in conjunction with computer hardening, see article 891597, How to apply more restrictive security settings on a Windows Server 2003based cluster server, in the Microsoft Knowledge Base (http://go.microsoft.com/fwlink/?LinkId=100746). Tools that are used to manage processes will be unable to affect processes that are not owned by the person who runs the tools. For example, the Windows Server 2003 Resource Kit tool Kill.exe requires this user right for administrators to terminate processes that they did not start. Task Manager will not be able to manage processes owned by other accounts. Also, some older versions of Update.exe (which is used to install Windows product updates) require the account that applies the update to have this user right. If you install one of the patches that uses this version of Update.exe, the computer could become unresponsive. For more information, see article 830846, Windows Product Updates may stop responding or may use most or all the CPU resources, in the Microsoft Knowledge Base (http://go.microsoft.com/fwlink/?LinkId=100747).

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Debug programs
```

#### References

1. CCE-2576-7

<a id="rec-1-1-1-2-3-9"></a>

### 1.1.1.2.3.9 Configure 'Load and unload device drivers' (Manual)

*PDF pages 240-240*

> **Derived for automation** (not CIS text): Load and unload device drivers =

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting allows users to dynamically load a new device driver on a system. An attacker could potentially use this capability to install malicious code that appears to be a device driver. This user right is required for users to add local printers or printer drivers in Windows Vista. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

Device drivers run as highly privileged code. A user who has the Load and unload device drivers user right could unintentionally install malicious code that masquerades as a device driver. Administrators should exercise greater care and install only drivers with verified digital signatures.

#### Impact

If you remove the Load and unload device drivers user right from the Print Operators group or other accounts you could limit the abilities of users who are assigned to specific administrative roles in your environment. You should ensure that delegated tasks will not be negatively affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Load and unload device drivers
```

#### References

1. CCE-3293-8

<a id="rec-1-1-1-2-3-10"></a>

### 1.1.1.2.3.10 Set 'Adjust memory quotas for a process' to 'Administrators, LOCAL SERVICE, NETWORK SERVICE' (Automated)

*PDF pages 241-242*

> **Derived for automation** (not CIS text): Adjust memory quotas for a process = Administrators, LOCAL SERVICE, NETWORK SERVICE

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting allows a user to adjust the maximum amount of memory that is available to a process. The ability to adjust memory quotas is useful for system tuning, but it can be abused. In the wrong hands, it could be used to launch a denial of service (DoS) attack. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

A user with the Adjust memory quotas for a process privilege can reduce the amount of memory that is available to any process, which could cause business-critical network applications to become slow or to fail. In the wrong hands, this privilege could be used to start a denial of service (DoS) attack.

#### Impact

Organizations that have not restricted users to roles with limited privileges will find it difficult to impose this countermeasure. Also, if you have installed optional components such as ASP.NET or IIS, you may need to assign the Adjust memory quotas for a process user right to additional accounts that are required by those components. IIS requires that this privilege be explicitly assigned to the IWAM_<ComputerName>, Network Service, and Service accounts. Otherwise, this countermeasure should have no impact on most computers. If this user right is necessary for a user account, it can be assigned to a local computer account instead of a domain account.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators, LOCAL SERVICE, NETWORK SERVICE`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Adjust memory quotas for a process
```

#### References

1. CCE-3147-6

<a id="rec-1-1-1-2-3-11"></a>

### 1.1.1.2.3.11 Configure 'Generate security audits' (Manual)

*PDF pages 243-243*

> **Derived for automation** (not CIS text): Generate security audits =

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines which users or processes can generate audit records in the Security log. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

An attacker could use this capability to create a large number of audited events, which would make it more difficult for a system administrator to locate any illicit activity. Also, if the event log is configured to overwrite events as needed, any evidence of unauthorized activities could be overwritten by a large number of unrelated events.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Generate security audits
```

#### References

1. CCE-3491-8

<a id="rec-1-1-1-2-3-12"></a>

### 1.1.1.2.3.12 Set 'Shut down the system' to 'Administrators' (Automated)

*PDF pages 244-245*

> **Derived for automation** (not CIS text): Shut down the system = Administrators

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines which users who are logged on locally to the computers in your environment can shut down the operating system with the Shut Down command. Misuse of this user right can result in a denial of service condition. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

The ability to shut down domain controllers should be limited to a very small number of trusted administrators. Although the Shut down the system user right requires the ability to log on to the server, you should be very careful about which accounts and groups you allow to shut down a domain controller. When a domain controller is shut down, it is no longer available to process logons, serve Group Policy, and answer Lightweight Directory Access Protocol (LDAP) queries. If you shut down domain controllers that possess Flexible SingleMaster Operations (FSMO) roles, you can disable key domain functionality, such as processing logons for new passwords—the Primary Domain Controller (PDC) Emulator role.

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

Administrators, Power Users, Backup Operators

#### References

1. CCE-3346-4

<a id="rec-1-1-1-2-3-13"></a>

### 1.1.1.2.3.13 Configure 'Increase scheduling priority' (Manual)

*PDF pages 246-246*

> **Derived for automation** (not CIS text): Increase scheduling priority =

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether users can increase the base priority class of a process. (It is not a privileged operation to increase relative priority within a priority class.) This user right is not required by administrative tools that are supplied with the operating system but might be required by software development tools. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

A user who is assigned this user right could increase the scheduling priority of a process to Real-Time, which would leave little processing time for all other processes and could lead to a denial of service (DoS) condition.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Increase scheduling priority
```

#### References

1. CCE-3539-4

<a id="rec-1-1-1-2-3-14"></a>

### 1.1.1.2.3.14 Set 'Replace a process level token' to 'LOCAL SERVICE, NETWORK SERVICE' (Automated)

*PDF pages 247-247*

> **Derived for automation** (not CIS text): Replace a process level token = LOCAL SERVICE, NETWORK SERVICE

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting allows one process or service to start another service or process with a different security access token, which can be used to modify the security access token of that sub-process and result in the escalation of privileges. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

User with the Replace a process level token privilege are able to start processes as other users whose credentials they know. They could use this method to hide their unauthorized actions on the computer. (On Windows 2000-based computers, use of the Replace a process level token user right also requires the user to have the Adjust memory quotas for a process user right that is discussed earlier in this section.)

#### Impact

On most computers, this is the default configuration and there will be no negative impact. However, if you have installed optional components such as ASP.NET or IIS, you may need to assign the Replace a process level token privilege to additional accounts. For example, IIS requires that the Service, Network Service, and IWAM_<ComputerName> accounts be explicitly granted this user right.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `LOCAL SERVICE, NETWORK SERVICE`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Replace a process level token
```

#### References

1. CCE-3447-0

<a id="rec-1-1-1-2-3-15"></a>

### 1.1.1.2.3.15 Configure 'Add workstations to domain' (Manual)

*PDF pages 248-249*

> **Derived for automation** (not CIS text): Add workstations to domain =

#### Profile Applicability

- Level 1 - Domain Controller

#### Description

This policy setting specifies which users can add computer workstations to a specific domain. For this policy setting to take effect, it must be assigned to the user as part of the Default Domain Controller Policy for the domain. A user who has been assigned this right can add up to 10 workstations to the domain. Users who have been assigned the Create Computer Objects permission for an OU or the Computers container in Active Directory can add an unlimited number of computers to the domain, regardless of whether they have been assigned the Add workstations to a domain user right. By default, all users in the Authenticated Users group have the ability to add up to 10 computer accounts to an Active Directory domain. These new computer accounts are created in the Computers container. In Windowsbased networks, the term security principal is defined as a user, group, or computer that is automatically assigned a security identifier to control access to resources. In an Active Directory domain, each computer account is a full security principal with the ability to authenticate and access domain resources. However, some organizations may want to limit the number of computers in an Active Directory environment so that they can consistently track, build, and manage the computers. If users are allowed to add computers to the domain, tracking and management efforts would be hampered. Also, users could perform activities that are more difficult to trace because of their ability to create additional unauthorized domain computers. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

The Add workstations to domain user right presents a moderate vulnerability. Users with this right could add a computer to the domain that is configured in a way that violates organizational security policies. For example, if your organization does not want its users to have administrative privileges on their computers, a user could install Windows on his or her computer and then add the computer to the domain. The user would know the password for the local administrator account, and could log on with that account and then add his or her domain account to the local Administrators group.

#### Impact

For organizations that have never allowed users to set up their own computers and add them to the domain, this countermeasure will have no impact. For those that have allowed some or all users to configure their own computers, this countermeasure will force the organization to establish a formal process for these procedures going forward. It will not affect existing computers unless they are removed from and re-added to the domain.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Add workstations to domain
```

#### Default Value

No One

#### References

1. CCE-3354-8

<a id="rec-1-1-1-2-3-16"></a>

### 1.1.1.2.3.16 Configure 'Change the system time' (Manual)

*PDF pages 250-251*

> **Derived for automation** (not CIS text): Change the system time =

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines which users and groups can change the time and date on the internal clock of the computers in your environment. Users who are assigned this user right can affect the appearance of event logs. When a computer's time setting is changed, logged events reflect the new time, not the actual time that the events occurred. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers. Note: Discrepancies between the time on the local computer and on the domain controllers in your environment may cause problems for the Kerberos authentication protocol, which could make it impossible for users to log on to the domain or obtain authorization to access domain resources after they are logged on. Also, problems will occur when Group Policy is applied to client computers if the system time is not synchronized with the domain controllers.

#### Rationale

Users who can change the time on a computer could cause several problems. For example, time stamps on event log entries could be made inaccurate, time stamps on files and folders that are created or modified could be incorrect, and computers that belong to a domain may not be able to authenticate themselves or users who try to log on to the domain from them. Also, because the Kerberos authentication protocol requires that the requestor and authenticator have their clocks synchronized within an administrator-defined skew period, an attacker who changes a computer's time may cause that computer to be unable to obtain or grant Kerberos tickets. The risk from these types of events is mitigated on most domain controllers, member servers, and end-user computers because the Windows Time service automatically synchronizes time with domain controllers in the following ways: . All client desktop computers and member servers use the authenticating domain controller as their inbound time partner. . All domain controllers in a domain nominate the primary domain controller (PDC) emulator operations master as their inbound time partner. . All PDC emulator operations masters follow the hierarchy of domains in the selection of their inbound time partner. . The PDC emulator operations master at the root of the domain is authoritative for the organization. Therefore it is recommended that you configure this computer to synchronize with a reliable external time server. This vulnerability becomes much more serious if an attacker is able to change the system time and then stop the Windows Time service or reconfigure it to synchronize with a time server that is not accurate.

#### Impact

There should be no impact, because time synchronization for most organizations should be fully automated for all computers that belong to the domain. Computers that do not belong to the domain should be configured to synchronize with an external source.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Change the system time
```

#### Default Value

Administrators, Power Users

#### References

1. CCE-3397-7

<a id="rec-1-1-1-2-3-17"></a>

### 1.1.1.2.3.17 Configure 'Restore files and directories' (Manual)

*PDF pages 252-253*

> **Derived for automation** (not CIS text): Restore files and directories =

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines which users can bypass file, directory, registry, and other persistent object permissions when restoring backed up files and directories on computers that run Windows Vista in your environment. This user right also determines which users can set valid security principals as object owners; it is similar to the Back up files and directories user right. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

An attacker with the Restore files and directories user right could restore sensitive data to a computer and overwrite data that is more recent, which could lead to loss of important data, data corruption, or a denial of service. Attackers could overwrite executable files that are used by legitimate administrators or system services with versions that include malicious software to grant themselves elevated privileges, compromise data, or install backdoors for continued access to the computer. Note: Even if the following countermeasure is configured, an attacker could still restore data to a computer in a domain that is controlled by the attacker. Therefore, it is critical that organizations carefully protect the media that are used to back up data.

#### Impact

If you remove the Restore files and directories user right from the Backup Operators group and other accounts you could make it impossible for users who have been delegated specific tasks to perform those tasks. You should verify that this change won't negatively affect the ability of your organizationâ€ s personnel to do their jobs.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Restore files and directories
```

#### References

1. CCE-3465-2

<a id="rec-1-1-1-2-3-18"></a>

### 1.1.1.2.3.18 Configure 'Create a token object' (Manual)

*PDF pages 254-255*

> **Derived for automation** (not CIS text): Create a token object =

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting allows a process to create an access token, which may provide elevated rights to access sensitive data. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

A user account that is given this user right has complete control over the system and can lead to the system being compromised. It is highly recommended that you do not assign any user accounts this right. The operating system examines a user's access token to determine the level of the user's privileges. Access tokens are built when users log on to the local computer or connect to a remote computer over a network. When you revoke a privilege, the change is immediately recorded, but the change is not reflected in the user's access token until the next time the user logs on or connects. Users with the ability to create or modify tokens can change the level of access for any currently logged on account. They could escalate their own privileges or create a denial of service (DoS) condition.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Create a token object
```

#### Default Value

No One

#### References

1. CCE-3498-3

<a id="rec-1-1-1-2-3-19"></a>

### 1.1.1.2.3.19 Configure 'Synchronize directory service data' (Manual)

*PDF pages 256-256*

> **Derived for automation** (not CIS text): Synchronize directory service data =

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description



#### Rationale

The Synchronize directory service data user right affects domain controllers; only domain controllers should be able to synchronize directory service data. Domain controllers have this user right inherently, because the synchronization process runs in the context of the System account on domain controllers. Attackers who have this user right can view all information stored within the directory. They could then use some of that information to facilitate additional attacks or expose sensitive data, such as direct telephone numbers or physical addresses.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Synchronize directory service data
```

#### Default Value

Not Defined

#### References

1. CCE-3368-8

<a id="rec-1-1-1-2-3-20"></a>

### 1.1.1.2.3.20 Set 'Profile system performance' to 'Administrators' (Automated)

*PDF pages 257-258*

> **Derived for automation** (not CIS text): Profile system performance = Administrators

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting allows users to use tools to view the performance of different system processes, which could be abused to allow attackers to determine a system's active processes and provide insight into the potential attack surface of the computer. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

The Profile system performance user right poses a moderate vulnerability. Attackers with this user right could monitor a computer's performance to help identify critical processes that they might wish to attack directly. Attackers may also be able to determine what processes are active on the computer so that they could identify countermeasures that they may need to avoid, such as antivirus software or an intrusion detection system.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Profile system performance
```

#### Default Value

Administrators

#### References

1. CCE-3002-3

<a id="rec-1-1-1-2-3-21"></a>

### 1.1.1.2.3.21 Configure 'Access this computer from the network' (Manual)

*PDF pages 259-260*

> **Derived for automation** (not CIS text): Access this computer from the network =

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting allows other users on the network to connect to the computer and is required by various network protocols that include Server Message Block (SMB)based protocols, NetBIOS, Common Internet File System (CIFS), and Component Object Model Plus (COM+). When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

Users who can connect from their computer to the network can access resources on target computers for which they have permission. For example, the Access this computer from the network user right is required for users to connect to shared printers and folders. If this user right is assigned to the Everyone group, then anyone in the group will be able to read the files in those shared folders. However, this situation is unlikely for new installations of recent versions of Windows, because the default share and NTFS permissions do not include the Everyone group. This vulnerability may have a higher level of risk for computers that you upgrade from Windows NT® 4.0 or Windows 2000, because the default permissions for these operating systems are not as restrictive as the default permissions in Windows Server 2003 and later versions of the Windows operating system.

#### Impact

If you remove the Access this computer from the network user right on domain controllers for all users, no one will be able to log on to the domain or use network resources. If you remove this user right on member servers, users will not be able to connect to those servers through the network. Successful negotiation of IPsec connections requires that the initiating machine has this right, therefore it is recommended that it is assigned to the Users group. If you have installed optional components such as ASP.NET or Internet Information Services (IIS), you may need to assign this user right to additional accounts that are required by those components. It is important to verify that authorized users are assigned this user right for the computers they need to access the network.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Access this computer from the network
```

#### Default Value

Everyone, Administrators, Users, Power Users, Backup Operators

#### References

1. CCE-3322-5

<a id="rec-1-1-1-2-3-22"></a>

### 1.1.1.2.3.22 Set 'Profile single process' to 'Administrators' (Automated)

*PDF pages 261-262*

> **Derived for automation** (not CIS text): Profile single process = Administrators

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines which users can use tools to monitor the performance of non-system processes. Typically, you do not need to configure this user right to use the Microsoft Management Console (MMC) Performance snap-in. However, you do need this user right if System Monitor is configured to collect data using Windows Management Instrumentation (WMI). Restricting the Profile single process user right prevents intruders from gaining additional information that could be used to mount an attack on the system. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

The Profile single process user right presents a moderate vulnerability. An attacker with this user right could monitor a computer's performance to help identify critical processes that they might wish to attack directly. The attacker may also be able to determine what processes run on the computer so that they could identify countermeasures that they may need to avoid, such as antivirus software, an intrusion-detection system, or which other users are logged on to a computer.

#### Impact

If you remove the Profile single process user right from the Power Users group or other accounts, you could limit the abilities of users who are assigned to specific administrative roles in your environment. You should ensure that delegated tasks will not be negatively affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Profile single process
```

#### Default Value

Administrators, Power Users

#### References

1. CCE-2861-3

<a id="rec-1-1-1-2-3-23"></a>

### 1.1.1.2.3.23 Configure 'Impersonate a client after authentication' (Manual)

*PDF pages 263-264*

> **Derived for automation** (not CIS text): Impersonate a client after authentication =

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

The policy setting allows programs that run on behalf of a user to impersonate that user (or another specified account) so that they can act on behalf of the user. If this user right is required for this kind of impersonation, an unauthorized user will not be able to convince a client to connect—for example, by remote procedure call (RPC) or named pipes—to a service that they have created to impersonate that client, which could elevate the unauthorized user's permissions to administrative or system levels. Services that are started by the Service Control Manager have the built-in Service group added by default to their access tokens. COM servers that are started by the COM infrastructure and configured to run under a specific account also have the Service group added to their access tokens. As a result, these processes are assigned this user right when they are started. Also, a user can impersonate an access token if any of the following conditions exist: . The access token that is being impersonated is for this user. . The user, in this logon session, logged on to the network with explicit credentials to create the access token. . The requested level is less than Impersonate, such as Anonymous or Identify. An attacker with the Impersonate a client after authentication user right could create a service, trick a client to make them connect to the service, and then impersonate that client to elevate the attacker's level of access to that of the client. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

An attacker with the Impersonate a client after authentication user right could create a service, trick a client to make them connect to the service, and then impersonate that client to elevate the attacker's level of access to that of the client.

#### Impact

In most cases this configuration will have no impact. If you have installed optional components such as ASP.NET or IIS, you may need to assign the Impersonate a client after authentication user right to additional accounts that are required by those components, such as IUSR_<ComputerName>, IIS_WPG, ASP.NET or IWAM_<ComputerName>.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Impersonate a client after authentication
```

#### Default Value

Administrators, SERVICE

#### References

1. CCE-8013-5

<a id="rec-1-1-1-2-3-24"></a>

### 1.1.1.2.3.24 Set 'Create a pagefile' to 'Administrators' (Automated)

*PDF pages 265-265*

> **Derived for automation** (not CIS text): Create a pagefile = Administrators

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting allows users to change the size of the pagefile. By making the pagefile extremely large or extremely small, an attacker could easily affect the performance of a compromised computer. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

Users who can change the page file size could make it extremely small or move the file to a highly fragmented storage volume, which could cause reduced computer performance.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Create a pagefile
```

#### References

1. CCE-3538-6

<a id="rec-1-1-1-2-3-25"></a>

### 1.1.1.2.3.25 Set 'Deny log on as a batch job' to 'Guests' (Automated)

*PDF pages 266-267*

> **Derived for automation** (not CIS text): Deny log on as a batch job = Guests

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines which accounts will not be able to log on to the computer as a batch job. A batch job is not a batch (.bat) file, but rather a batch-queue facility. Accounts that use the Task Scheduler to schedule jobs need this user right. The Deny log on as a batch job user right overrides the Log on as a batch job user right, which could be used to allow accounts to schedule jobs that consume excessive system resources. Such an occurrence could cause a DoS condition. Failure to assign this user right to the recommended accounts can be a security risk. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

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

No One

#### References

1. CCE-2649-2

<a id="rec-1-1-1-2-3-26"></a>

### 1.1.1.2.3.26 Set 'Deny log on through Terminal Services' to 'Guests' (Automated)

*PDF pages 268-269*

> **Derived for automation** (not CIS text): Deny log on through Terminal Services = Guests

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether users can log on as Terminal Services clients. After the baseline member server is joined to a domain environment, there is no need to use local accounts to access the server from the network. Domain accounts can access the server for administration and end-user processing. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

Any account with the right to log on through Terminal Services could be used to log on to the remote console of the computer. If this user right is not restricted to legitimate users who need to log on to the console of the computer, unauthorized users might download and run malicious software that elevates their privileges.

#### Impact

If you assign the Deny log on through Terminal Services user right to other groups, you could limit the abilities of users who are assigned to specific administrative roles in your environment. Accounts that have this user right will be unable to connect to the computer through either Terminal Services or Remote Assistance. You should confirm that delegated tasks will not be negatively impacted.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Guests`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Deny log on through Terminal Services
```

#### Default Value

No one

#### References

1. CCE-3438-9

<a id="rec-1-1-1-2-3-27"></a>

### 1.1.1.2.3.27 Configure 'Act as part of the operating system' (Manual)

*PDF pages 270-270*

> **Derived for automation** (not CIS text): Act as part of the operating system =

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting allows a process to assume the identity of any user and thus gain access to the resources that the user is authorized to access. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

The Act as part of the operating system user right is extremely powerful. Anyone with this user right can take complete control of the computer and erase evidence of their activities.

#### Impact

There should be little or no impact because the Act as part of the operating system user right is rarely needed by any accounts other than the Local System account.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Act as part of the operating system
```

#### Default Value

No one

#### References

1. CCE-3490-0

<a id="rec-1-1-1-2-3-28"></a>

### 1.1.1.2.3.28 Configure 'Back up files and directories' (Manual)

*PDF pages 271-271*

> **Derived for automation** (not CIS text): Back up files and directories =

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting allows users to circumvent file and directory permissions to back up the system. This user right is enabled only when an application (such as NTBACKUP) attempts to access a file or directory through the NTFS file system backup application programming interface (API). Otherwise, the assigned file and directory permissions apply. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

Users who are able to back up data from a computer could take the backup media to a non-domain computer on which they have administrative privileges and restore the data. They could take ownership of the files and view any unencrypted data that is contained within the backup set.

#### Impact

Changes in the membership of the groups that have the Back up files and directories user right could limit the abilities of users who are assigned to specific administrative roles in your environment. You should confirm that authorized backup administrators are still able to perform backup operations.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Back up files and directories
```

#### References

1. CCE-2869-6

<a id="rec-1-1-1-2-3-29"></a>

### 1.1.1.2.3.29 Set 'Log on as a service' to 'NETWORK SERVICE' (Automated)

*PDF pages 272-273*

> **Derived for automation** (not CIS text): Log on as a service = NETWORK SERVICE

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting allows accounts to launch network services or to register a process as a service running on the system. This user right should be restricted on any computer in a high security environment, but because many applications may require this privilege, it should be carefully evaluated and tested before configuring it in an enterprise environment. On Windows Vistabased computers, no users or groups have this privilege by default. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

Log on as a service is a powerful user right because it allows accounts to launch network services or services that run continuously on a computer, even when no one is logged on to the console. The risk is reduced by the fact that only users with administrative privileges can install and configure services. An attacker who has already attained that level of access could configure the service to run with the Local System account.

#### Impact

On most computers, this is the default configuration and there will be no negative impact. However, if you have installed optional components such as ASP.NET or IIS, you may need to assign the Log on as a service user right to additional accounts that are required by those components. IIS requires that this user right be explicitly granted to the ASPNET user account.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `NETWORK SERVICE`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Log on as a service
```

#### Default Value

NETWORK SERVICE

#### References

1. CCE-3332-4

<a id="rec-1-1-1-2-3-30"></a>

### 1.1.1.2.3.30 Set 'Deny access to this computer from the network' to 'ANONYMOUS LOGON, Guests' (Automated)

*PDF pages 274-275*

> **Derived for automation** (not CIS text): Deny access to this computer from the network = ANONYMOUS LOGON, Guests

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting prohibits users from connecting to a computer from across the network, which would allow users to access and potentially modify data remotely. In high security environments, there should be no need for remote users to access data on a computer. Instead, file sharing should be accomplished through the use of network servers. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

Users who can log on to the computer over the network can enumerate lists of account names, group names, and shared resources. Users with permission to access shared folders and files can connect over the network and possibly view or modify data.

#### Impact

If you configure the Deny access to this computer from the network user right for other groups, you could limit the abilities of users who are assigned to specific administrative roles in your environment. You should verify that delegated tasks will not be negatively affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `ANONYMOUS LOGON, Guests`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Deny access to this computer from the network
```

#### Default Value

SUPPORT_388945a0

#### References

1. CCE-3062-7

<a id="rec-1-1-1-2-3-31"></a>

### 1.1.1.2.3.31 Configure 'Perform volume maintenance tasks' (Manual)

*PDF pages 276-276*

> **Derived for automation** (not CIS text): Perform volume maintenance tasks =

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting allows users to manage the system's volume or disk configuration, which could allow a user to delete a volume and cause data loss as well as a denial-of-service condition. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

A user who is assigned the Perform volume maintenance tasks user right could delete a volume, which could result in the loss of data or a denial of service (DoS) condition.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Perform volume maintenance tasks
```

#### References

1. CCE-3319-1

<a id="rec-1-1-1-2-3-32"></a>

### 1.1.1.2.3.32 Configure 'Deny log on locally' (Manual)

*PDF pages 277-278*

> **Derived for automation** (not CIS text): Deny log on locally =

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This security setting determines which users are prevented from logging on at the computer. This policy setting supersedes the Allow log on locally policy setting if an account is subject to both policies.Important:If you apply this security policy to the Everyone group, no one will be able to log on locally. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

Any account with the ability to log on locally could be used to log on at the console of the computer. If this user right is not restricted to legitimate users who need to log on to the console of the computer, unauthorized users might download and run malicious software that elevates their privileges.

#### Impact

If you assign the Deny log on locally user right to additional accounts, you could limit the abilities of users who are assigned to specific roles in your environment. However, this user right should explicitly be assigned to the ASPNET account on computers that run IIS 6.0. You should confirm that delegated activities will not be adversely affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Deny log on locally
```

#### Default Value

SUPPORT_388945a0

#### References

1. CCE-3531-1

<a id="rec-1-1-1-2-3-33"></a>

### 1.1.1.2.3.33 Set 'Allow log on locally' to 'Administrators' (Automated)

*PDF pages 279-280*

> **Derived for automation** (not CIS text): Allow log on locally = Administrators

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines which users can interactively log on to computers in your environment. Logons that are initiated by pressing the CTRL+ALT+DEL key sequence on the client computer keyboard require this user right. Users who attempt to log on through Terminal Services or IIS also require this user right. The Guest account is assigned this user right by default. Although this account is disabled by default, it is recommended that you enable this setting through Group Policy. However, this user right should generally be restricted to the Administrators and Users groups. Assign this user right to the Backup Operators group if your organization requires that they have this capability. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

Any account with the Allow log on locally user right can log on at the console of the computer. If you do not restrict this user right to legitimate users who need to be able to log on to the console of the computer, unauthorized users could download and run malicious software to elevate their privileges.

#### Impact

If you remove these default groups, you could limit the abilities of users who are assigned to specific administrative roles in your environment. If you have installed optional components such as ASP.NET or Internet Information Services, you may need to assign Allow log on locally user right to additional accounts that are required by those components. IIS requires that this user right be assigned to the IUSR_<ComputerName> account. You should confirm that delegated activities will not be adversely affected by any changes that you make to the Allow log on locally user rights assignments.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Allow log on locally
```

#### Default Value

Administrators, Users, Power Users, Backup Operators (Administrators, Backup Operators, Account Operators, Server Operators, Print Operators for domain controllers)

#### References

1. CCE-3557-6

<a id="rec-1-1-1-2-3-34"></a>

### 1.1.1.2.3.34 Configure 'Create global objects' (Manual)

*PDF pages 281-281*

> **Derived for automation** (not CIS text): Create global objects =

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines whether users can create global objects that are available to all sessions. Users can still create objects that are specific to their own session if they do not have this user right. Users who can create global objects could affect processes that run under other users' sessions. This capability could lead to a variety of problems, such as application failure or data corruption. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

Users who can create global objects could affect processes that run under other users' sessions. This capability could lead to a variety of problems, such as application failure or data corruption.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Create global objects
```

#### Default Value

Administrators, SERVICE

#### References

1. CCE-7604-2

<a id="rec-1-1-1-2-3-35"></a>

### 1.1.1.2.3.35 Configure 'Bypass traverse checking' (Manual)

*PDF pages 282-283*

> **Derived for automation** (not CIS text): Bypass traverse checking =

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting allows users who do not have the Traverse Folder access permission to pass through folders when they browse an object path in the NTFS file system or the registry. This user right does not allow users to list the contents of a folder. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

The default configuration for the Bypass traverse checking setting is to allow all users, including the Everyone group, to bypass traverse checking. Permissions to files and folders are controlled though appropriate configuration of file system access control lists (ACLs), as the ability to traverse the folder does not provide any read or write permissions to the user. The only scenario in which the default configuration could lead to a mishap would be if the administrator who configures permissions does not understand how this policy setting works. For example, the administrator might expect that users who are unable to access a folder will be unable to access the contents of any child folders. Such a situation is unlikely, and therefore this vulnerability presents little risk.

#### Impact

The Windows operating systems, as well as many applications, were designed with the expectation that anyone who can legitimately access the computer will have this user right. Therefore, we recommend that you thoroughly test any changes to assignments of the Bypass traverse checking user right before you make such changes to production systems. In particular, IIS requires this user right to be assigned to the Network Service, Local Service, IIS_WPG, IUSR_<ComputerName>, and IWAM_<ComputerName> accounts. (It must also be assigned to the ASPNET account through its membership in the Users group.) We recommend that you leave this policy setting at its default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Bypass traverse checking
```

#### Default Value

Everyone, Administrators, Users, Power Users, Backup Operators

#### References

1. CCE-3375-3

<a id="rec-1-1-1-2-3-36"></a>

### 1.1.1.2.3.36 Configure 'Deny log on as a service' (Manual)

*PDF pages 284-285*

> **Derived for automation** (not CIS text): Deny log on as a service =

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This security setting determines which service accounts are prevented from registering a process as a service. This policy setting supersedes the Log on as a service policy setting if an account is subject to both policies.Note: This security setting does not apply to the System, Local Service, or Network Service accounts. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

Accounts that can log on as a service could be used to configure and start new unauthorized services, such as a keylogger or other malicious software. The benefit of the specified countermeasure is somewhat reduced by the fact that only users with administrative privileges can install and configure services, and an attacker who has already attained that level of access could configure the service to run with the System account.

#### Impact

If you assign the Deny log on as a service user right to specific accounts, services may not be able to start and a DoS condition could result.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Deny log on as a service
```

#### Default Value

No one

#### References

1. CCE-3543-6

<a id="rec-1-1-1-2-3-37"></a>

### 1.1.1.2.3.37 Set 'Manage auditing and security log' to 'Administrators' (Automated)

*PDF pages 286-286*

> **Derived for automation** (not CIS text): Manage auditing and security log = Administrators

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines which users can change the auditing options for files and directories and clear the Security log. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

The ability to manage the Security event log is a powerful user right and it should be closely guarded. Anyone with this user right can clear the Security log to erase important evidence of unauthorized activity.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Manage auditing and security log
```

#### References

1. CCE-3575-8

<a id="rec-1-1-1-2-3-38"></a>

### 1.1.1.2.3.38 Configure 'Lock pages in memory' (Manual)

*PDF pages 287-287*

> **Derived for automation** (not CIS text): Lock pages in memory =

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting allows a process to keep data in physical memory, which prevents the system from paging the data to virtual memory on disk. If this user right is assigned, significant degradation of system performance can occur. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

Users with the Lock pages in memory user right could assign physical memory to several processes, which could leave little or no RAM for other processes and result in a denial of service (DoS) condition.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Lock pages in memory
```

#### Default Value

No one

#### References

1. CCE-2936-3

<a id="rec-1-1-1-2-3-39"></a>

### 1.1.1.2.3.39 Configure 'Force shutdown from a remote system' (Manual)

*PDF pages 288-288*

> **Derived for automation** (not CIS text): Force shutdown from a remote system =

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting allows users to shut down Windows Vistabased computers from remote locations on the network. Anyone who has been assigned this user right can cause a denial of service (DoS) condition, which would make the computer unavailable to service user requests. Therefore, it is recommended that only highly trusted administrators be assigned this user right. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

Any user who can shut down a computer could cause a denial of service (DoS) condition to occur. Therefore, this user right should be tightly restricted.

#### Impact

If you remove the Force shutdown from a remote system user right from the Server Operator group you could limit the abilities of users who are assigned to specific administrative roles in your environment. You should confirm that delegated activities will not be adversely affected.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Force shutdown from a remote system
```

#### References

1. CCE-3359-7

<a id="rec-1-1-1-2-3-40"></a>

### 1.1.1.2.3.40 Set 'Modify firmware environment values' to 'Administrators' (Automated)

*PDF pages 289-289*

> **Derived for automation** (not CIS text): Modify firmware environment values = Administrators

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting allows users to configure the system-wide environment variables that affect hardware configuration. This information is typically stored in the Last Known Good Configuration. Modification of these values and could lead to a hardware failure that would result in a denial of service condition. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

Anyone who is assigned the Modify firmware environment values user right could configure the settings of a hardware component to cause it to fail, which could lead to data corruption or a denial of service (DoS) condition.

#### Impact

None. This is the default configuration.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `Administrators`.

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Modify firmware environment values
```

#### References

1. CCE-3218-5

<a id="rec-1-1-1-2-3-41"></a>

### 1.1.1.2.3.41 Configure 'Log on as a batch job' (Manual)

*PDF pages 290-291*

> **Derived for automation** (not CIS text): Log on as a batch job =

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting allows accounts to log on using the task scheduler service. Because the task scheduler is often used for administrative purposes, it may be needed in enterprise environments. However, its use should be restricted in high security environments to prevent misuse of system resources or to prevent attackers from using the right to launch malicious code after gaining user level access to a computer. When configuring a user right in the SCM enter a comma delimited list of accounts. Accounts can be either local or located in Active Directory, they can be groups, users, or computers.

#### Rationale

The Log on as a batch job user right presents a low-risk vulnerability. For most organizations, the default settings are sufficient.

#### Impact

If you configure the Log on as a batch job setting through domainbased Group Policies, the computer will not be able to assign the user right to accounts that are used for scheduled jobs in the Task Scheduler. If you install optional components such as ASP.NET or IIS, you might need to assign this user right to additional accounts that are required by those components. For example, IIS requires assignment of this user right to the IIS_WPG group and the IUSR_<ComputerName>, ASPNET, and IWAM_<ComputerName> accounts. If this user right is not assigned o this group and these accounts, IIS will be unable to run some COM objects that are necessary for proper functionality.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed for your organization.

#### Remediation

Configure the following Group Policy setting in a manner that is consistent with the security and operational requirements of your organization:

```
Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment\Log on as a batch job
```

#### Default Value

LOCAL SERVICE, SUPPORT_388945a0

#### References

1. CCE-3191-4

## 1.1.1.3 Event Log

<a id="rec-1-1-1-3-1"></a>

### 1.1.1.3.1 Set 'Retention method for system log' to 'Overwrites events as needed' (Automated)

*PDF pages 293-294*

> **Derived for automation** (not CIS text): Retention method for system log = Overwrites events as needed

#### Profile Applicability

- Level 1 - Member Server

- Level 1 - Domain Controller

#### Description

This policy setting determines the wrapping method for the System log. It is imperative that the System log is archived regularly if historical events are desirable for either forensics or troubleshooting purposes. Overwriting events as needed ensures that the log always stores the most recent events, although this configuration could result in a loss of historical data.

#### Rationale

If you significantly increase the number of objects to audit in your organization, there is a risk that the Security log will reach its capacity and force the computer to shut down. If such a shutdown occurs, the computer will be unusable until an administrator clears the Security log. To prevent such a shutdown, you can disable the Audit: Shut down system immediately if unable to log security audits setting that is described in Security Options and then increase the Security log size. If you set the Event log retention method to Manual or Overwrite events by days, it is possible for important recent events to not be recorded or for a DoS attack to occur.

#### Impact

When event logs fill to capacity, they will stop recording information unless the retention method is set so that the computer can overwrite the oldest entries with the most recent ones.

#### Audit

Navigate to the UI Path articulated in the Remediation section and confirm it is set as prescribed.

#### Remediation

To implement the recommended configuration state, set the following Group Policy setting to `WhenNeeded`.

```
Computer Configuration\Windows Settings\Security Settings\Event Log\Retention method for system log
```

#### References

1. CCE-3422-3

