# CIS Red Hat Enterprise Linux 8 STIG Benchmark v2.0.0

[Back to index](../README.md)

## 5.4 User Accounts and Environment

This section provides guidance on setting up secure defaults for system and user accounts and their environment.

## 5.4.1 Configure shadow password suite parameters

While a majority of the password control parameters have been moved to PAM, some parameters are still available through the shadow password suite. Any changes made to `/etc/login.defs` will only be applied if the `usermod` command is used. If user IDs are added a different way, use the `chage` command to effect changes to individual user IDs.

<a id="rec-5-4-1-1"></a>

### 5.4.1.1 Ensure password expiration is configured (Automated)

*PDF pages 1106-1109*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `PASS_MAX_DAYS` parameter in `/etc/login.defs` allows an administrator to force passwords to expire once they reach a defined age.

`PASS_MAX_DAYS` <N> - The maximum number of days a password may be used. If the password is older than this, a password change will be forced. If not specified, -1 will be assumed (which disables the restriction).

#### Rationale

The window of opportunity for an attacker to leverage compromised credentials or successfully compromise credentials via an online brute force attack is limited by the age of the password. Therefore, reducing the maximum age of a password also reduces an attacker's window of opportunity.

We recommend a yearly password change. This is primarily because for all their good intentions users will share credentials across accounts. Therefore, even if a breach is publicly identified, the user may not see this notification, or forget they have an account on that site. This could leave a shared credential vulnerable indefinitely. Having an organizational policy of a 1-year (annual) password expiration is a reasonable compromise to mitigate this with minimal user burden.

#### Impact

The password expiration must be greater than the minimum days between password changes or users will be unable to change their password.

Excessive password expiration requirements do more harm than good, because these requirements make users select predictable passwords, composed of sequential words and numbers that are closely related to each other. In these cases, the next password can be predicted based on the previous one (incrementing a number used in the password for example). Also, password expiration requirements offer no containment benefits because attackers will often use credentials as soon as they compromise them. Instead, immediate password changes should be based on key events including, but not limited to:

- Indication of compromise

- Change of user roles

- When a user leaves the organization.

Not only does changing passwords every few weeks or months frustrate the user, but it’s also been suggested that it does more harm than good, because it could lead to bad practices by the user such as adding a character to the end of their existing password.

#### Audit

Run the following command and verify `PASS_MAX_DAYS` is set to 365 days or less and conforms to local site policy:

```
# grep -Pi -- '^\h*PASS_MAX_DAYS\h+\d+\b' /etc/login.defs
```

Example output:

```
PASS_MAX_DAYS 365
```

Run the following command to verify all `/etc/shadow` passwords `PASS_MAX_DAYS`:

- is greater than `0` days

- is less than or equal to `365` days

- conforms to local site policy

```
# awk -F: '($2~/^\$.+\$/) {if($5 > 365 || $5 < 1)print "User: " $1 " PASS_MAX_DAYS: " $5}' /etc/shadow
```

Nothing should be returned

#### Remediation

Set the `PASS_MAX_DAYS` parameter to conform to site policy in `/etc/login.defs` :

```
PASS_MAX_DAYS 365
```

Modify user parameters for all users with a password set to match:

```
# chage --maxdays 365 <user>
```

Edit `/etc/login.defs` and set `PASS_MAX_DAYS` to a value greater than `0` that follows local site policy: Example:

```
PASS_MAX_DAYS 365
```

Run the following command to modify user parameters for all users with a password set to a maximum age no greater than `365` or less than `1` that follows local site policy:

```
# chage --maxdays <N> <user>
```

Example:

```
# awk -F: '($2~/^\$.+\$/) {if($5 > 365 || $5 < 1)system ("chage --maxdays 365 " $1)}' /etc/shadow
```

**Warning:** If a password has been set at system install or kickstart, the `last change` `date` field is not set, In this case, setting `PASS_MAX_DAYS` will immediately expire the password. One possible solution is to populate the `last change date` field through a command like: `chage -d "$(date +%Y-%m-%d)" root`

#### Default Value

PASS_MAX_DAYS 99999

#### References

1. CIS Password Policy Guide

2. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

A value of -1 will disable password expiration.

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.001, T1078.002, T1078.003, T1078.004, T1110, T1110.001, T1110.002, T1110.003, T1110.004

<a id="rec-5-4-1-2"></a>

### 5.4.1.2 Ensure minimum password days is configured (Automated)

*PDF pages 1110-1112*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

- STIG

#### Description

`PASS_MIN_DAYS` <N> - The minimum number of days allowed between password changes. Any password changes attempted sooner than this will be rejected. If not specified, 0 will be assumed (which disables the restriction).

#### Rationale

Users may have favorite passwords that they like to use because they are easy to remember and they believe that their password choice is secure from compromise. Unfortunately, passwords are compromised and if an attacker is targeting a specific individual user account, with foreknowledge of data about that user, reuse of old, potentially compromised passwords, may cause a security breach.

By restricting the frequency of password changes, an administrator can prevent users from repeatedly changing their password in an attempt to circumvent password reuse controls

#### Impact

If a users password is set by other personnel as a procedure in dealing with a lost or expired password, the user should be forced to update this "set" password with their own password. e.g. force "change at next logon".

If it is not possible to have a user set their own password immediately, and this recommendation or local site procedure may cause a user to continue using a third party generated password, `PASS_MIN_DAYS` for the effected user should be temporally changed to `0`, to allow a user to change their password immediately.

For applications where the user is not using the password at console, the ability to "change at next logon" may be limited. This may cause a user to continue to use a password created by other personnel.

#### Audit

Run the following command to verify that `PASS_MIN_DAYS` is set to a value greater than `0` and follows local site policy:

```
# grep -Pi -- '^\h*PASS_MIN_DAYS\h+\d+\b' /etc/login.defs
```

Example output:

```
PASS_MIN_DAYS   1
```

Run the following command to verify all passwords have a `PASS_MIN_DAYS` greater than `0`:

```
# awk -F: '($2~/^\$.+\$/) {if($4 < 1)print "User: " $1 " PASS_MIN_DAYS: " $4}' /etc/shadow
```

Nothing should be returned

#### Remediation

Edit `/etc/login.defs` and set `PASS_MIN_DAYS` to a value greater than `0` that follows local site policy: Example:

```
PASS_MIN_DAYS 1
```

Run the following command to modify user parameters for all users with a password set to a minimum days greater than zero that follows local site policy:

```
# chage --mindays <N> <user>
```

Example:

```
# awk -F: '($2~/^\$.+\$/) {if($4 < 1)system ("chage --mindays 1 " $1)}' /etc/shadow
```

#### Default Value

PASS_MIN_DAYS 0

#### References

1. CIS Password Policy Guide

2. NIST SP 800-53 :: IA-5 (1) (d)

3. NIST SP 800-53A :: IA-5 (1).1 (v)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

GROUP ID: V-230364
RULE ID: SV-230364r627750
STIG ID: RHEL-08-020180
SEVERITY: CAT II

Vul ID: V-230365
Rule ID: SV-230365r858727
STIG ID: RHEL-08-020190
Severity: CAT II
```

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.001, T1078.002, T1078.003, T1078.004, T1110, T1110.004 TA0006 M1027

<a id="rec-5-4-1-3"></a>

### 5.4.1.3 Ensure password expiration warning days is configured (Automated)

*PDF pages 1113-1114*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `PASS_WARN_AGE` parameter in `/etc/login.defs` allows an administrator to notify users that their password will expire in a defined number of days.

`PASS_WARN_AGE` <N> - The number of days warning given before a password expires. A zero means warning is given only upon the day of expiration, a negative value means no warning is given. If not specified, no warning will be provided.

#### Rationale

Providing an advance warning that a password will be expiring gives users time to think of a secure password. Users caught unaware may choose a simple password or write it down where it may be discovered.

#### Audit

Run the following command and verify `PASS_WARN_AGE` is `7` or more and follows local site policy:

```
# grep -Pi -- '^\h*PASS_WARN_AGE\h+\d+\b' /etc/login.defs
```

Example output:

```
PASS_WARN_AGE 7
```

Run the following command to verify all passwords have a `PASS_WARN_AGE` of `7` or more:

```
# awk -F: '($2~/^\$.+\$/) {if($6 < 7)print "User: " $1 " PASS_WARN_AGE: " $6}' /etc/shadow
```

Nothing should be returned

#### Remediation

Edit `/etc/login.defs` and set `PASS_WARN_AGE` to a value of `7` or more that follows local site policy: Example:

```
PASS_WARN_AGE 7
```

Run the following command to modify user parameters for all users with a password set to a minimum warning to `7` or more days that follows local site policy:

```
# chage --warndays <N> <user>
```

Example:

```
# awk -F: '($2~/^\$.+\$/) {if($6 < 7)system ("chage --warndays 7 " $1)}' /etc/shadow
```

#### Default Value

PASS_WARN_AGE 7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078 TA0006 M1027

<a id="rec-5-4-1-4"></a>

### 5.4.1.4 Ensure strong password hashing algorithm is configured (Automated)

*PDF pages 1115-1117*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

A cryptographic hash function converts an arbitrary-length input into a fixed length output. Password hashing performs a one-way transformation of a password, turning the password into another string, called the hashed password.

`ENCRYPT_METHOD` (string) - This defines the system default encryption algorithm for encrypting passwords (if no algorithm are specified on the command line). It can take one of these values:

- `MD5` - MD5-based algorithm will be used for encrypting password

- `SHA256` - SHA256-based algorithm will be used for encrypting password

- `SHA512` - SHA512-based algorithm will be used for encrypting password

- `BCRYPT` - BCRYPT-based algorithm will be used for encrypting password

- `YESCRYPT` - YESCRYPT-based algorithm will be used for encrypting password

- `DES` - DES-based algorithm will be used for encrypting password (default)

**Note:**

- This parameter overrides the deprecated `MD5_CRYPT_ENAB` variable.

- This parameter will only affect the generation of group passwords.

- The generation of user passwords is done by PAM and subject to the PAM configuration.

- It is recommended to set this variable consistently with the PAM configuration.

#### Rationale

The `SHA-512` and `yescrypt` algorithms provide a stronger hash than other algorithms used by Linux for password hash generation. A stronger hash provides additional protection to the system by increasing the level of effort needed for an attacker to successfully determine local group passwords.

#### Audit

Run the following command to verify the hashing algorithm is `sha512` or `yescrypt` in `/etc/login.defs`:

```
# grep -Pi -- '^\h*ENCRYPT_METHOD\h+(SHA512|yescrypt)\b' /etc/login.defs
```

Example output:

```
ENCRYPT_METHOD SHA512
 - OR -
ENCRYPT_METHOD  YESCRYPT
```

#### Remediation

Edit `/etc/login.defs` and set the `ENCRYPT_METHOD` to `SHA512` or `YESCRYPT`:

```
ENCRYPT_METHOD <HASHING_ALGORITHM>
```

Example:

```
ENCRYPT_METHOD YESCRYPT
```

**Note:**

- This only effects local groups' passwords created after updating the file to use `sha512` or `yescrypt`.

- If it is determined that the password algorithm being used is not `sha512` or `yescrypt`, once it is changed, it is recommended that all group passwords be updated to use the stronger hashing algorithm.

- It is recommended that the chosen hashing algorithm is consistent across `/etc/login.defs` and the PAM configuration

#### Default Value

ENCRYPT_METHOD SHA512

#### References

1. NIST SP 800-53 Rev. 5: IA-5

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.11 Encrypt Sensitive Data at Rest<br>Encrypt sensitive data at rest on servers, applications, and databases containing sensitive data. Storage-layer encryption, also known as server-side encryption, meets the minimum requirement of this Safeguard. Additional encryption methods may include application-layer encryption, also known as client-side encryption, where access to the data storage device(s) does not permit access to the plain-text data. |  | ● | ● |
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1003, T1003.008, T1110, T1110.002 TA0006 M1041

<a id="rec-5-4-1-5"></a>

### 5.4.1.5 Ensure inactive password lock is configured (Automated)

*PDF pages 1118-1120*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

User accounts that have been inactive for over a given period of time can be automatically disabled.

`INACTIVE` - Defines the number of days after the password exceeded its maximum age where the user is expected to replace this password.

The value is stored in the shadow password file. An input of `0` will disable an expired password with no delay. An input of `-1` will blank the respective field in the shadow password file.

#### Rationale

Inactive accounts pose a threat to system security since the users are not logging in to notice failed login attempts or other anomalies.

#### Audit

Run the following command and verify `INACTIVE` conforms to site policy (no more than 45 days):

```
# useradd -D | grep INACTIVE

INACTIVE=45
```

Verify all users with a password have Password inactive no more than 45 days after password expires Verify all users with a password have Password inactive no more than 45 days after password expires: Run the following command and Review list of users and `INACTIVE` to verify that all users `INACTIVE` conforms to site policy (no more than 45 days):

```
# awk -F: '($2~/^\$.+\$/) {if($7 > 45 || $7 < 0)print "User: " $1 " INACTIVE: " $7 "Days"}' /etc/shadow
```

Nothing should be returned

#### Remediation

Run the following command to set the default password inactivity period to 45 days or less that meets local site policy:

```
# useradd -D -f <N>
```

Example:

```
# useradd -D -f 45
```

Run the following command to modify user parameters for all users with a password set to a inactive age of `45` days or less that follows local site policy:

```
# chage --inactive <N> <user>
```

Example:

```
# awk -F: '($2~/^\$.+\$/) {if($7 > 45 || $7 < 0)system ("chage --inactive 45 " $1)}' /etc/shadow
```

#### Default Value

INACTIVE=-1

#### References

1. CIS Password Policy Guide

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

A value of -1 would disable this setting.

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.002, T1078.003 TA0001 M1027

<a id="rec-5-4-1-6"></a>

### 5.4.1.6 Ensure all users last password change date is in the past (Automated)

*PDF pages 1121-1122*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

All users should have a password change date in the past.

#### Rationale

If a user's recorded password change date is in the future, then they could bypass any set password expiration.

#### Audit

Run the following script and verify nothing is returned:

```
#!/usr/bin/env bash

{
   while IFS= read -r l_user; do
      l_change=$(date -d "$(chage --list $l_user | grep '^Last password change' | cut -d: -f2 | grep -v 'never$')" +%s)
      if [[ "$l_change" -gt "$(date +%s)" ]]; then
         echo "User: \"$l_user\" last password change was \"$(chage --list $l_user | grep '^Last password change' | cut -d: -f2)\""
      fi
   done < <(awk -F: '$2~/^\$.+\$/{print $1}' /etc/shadow)
}
```

#### Remediation

Investigate any users with a password change date in the future and correct them. Locking the account, expiring the password, or resetting the password manually may be appropriate.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.001, T1078.002, T1078.003, T1078.004, T1110, T1110.001, T1110.002, T1110.003, T1110.004

<a id="rec-5-4-1-7"></a>

### 5.4.1.7 Ensure passwords use FIPS 140-2 approved cryptographic hashing algorithm (Automated)

*PDF pages 1123-1125*

#### Profile Applicability

- STIG

#### Description

A cryptographic hash function converts an arbitrary-length input into a fixed length output. Password hashing performs a one-way transformation of a password, turning the password into another string, called the hashed password.

`ENCRYPT_METHOD` (string) - This defines the system default encryption algorithm for encrypting passwords (if no algorithm are specified on the command line). It can take one of these values:

- `MD5` - MD5-based algorithm will be used for encrypting password

- `SHA256` - SHA256-based algorithm will be used for encrypting password

- `SHA512` - SHA512-based algorithm will be used for encrypting password

- `BCRYPT` - BCRYPT-based algorithm will be used for encrypting password

- `YESCRYPT` - YESCRYPT-based algorithm will be used for encrypting password

- `DES` - DES-based algorithm will be used for encrypting password (default)

**Note:**

- This parameter overrides the deprecated `MD5_CRYPT_ENAB` variable.

- This parameter will only affect the generation of group passwords.

- The generation of user passwords is done by PAM and subject to the PAM configuration.

- It is recommended to set this variable consistently with the PAM configuration.

#### Rationale

The `SHA-512` algorithm provides a strong FIPS 140-2 approved hash for password hash generation. A stronger hash provides additional protection to the system by increasing the level of effort needed for an attacker to successfully determine local group passwords.

The operating system must encrypt all stored passwords with a FIPS 140-2 approved cryptographic hashing algorithm.

Passwords need to be protected at all times, and encryption is the standard method for protecting passwords. If passwords are not encrypted, they can be plainly read (i.e., clear text) and easily compromised.

Unapproved mechanisms that are used for authentication to the cryptographic module are not verified and therefore cannot be relied upon to provide confidentiality or integrity, and data may be compromised.

FIPS 140-2 is the current standard for validating that mechanisms used to access cryptographic modules utilize authentication that meets DoD requirements.

#### Audit

Run the following command to verify the hashing algorithm is `sha512` in `/etc/login.defs`:

```
# grep -Pi -- '^\h*ENCRYPT_METHOD\h+SHA512\b' /etc/login.defs
```

Verify output is:

```
ENCRYPT_METHOD SHA512
```

#### Remediation

Edit `/etc/login.defs` and set the `ENCRYPT_METHOD` to `SHA512`:

```
ENCRYPT_METHOD SHA512
```

**Note:**

- This only effects local groups' passwords created after updating the file to use `sha512`.

- If it is determined that the password algorithm being used is not `sha512`, once it is changed, it is recommended that all group passwords be updated to use the stronger hashing algorithm.

- It is recommended that the chosen hashing algorithm is consistent across `/etc/login.defs` and the PAM configuration

#### Default Value

ENCRYPT_METHOD SHA512

#### References

1. NIST SP 800-53 Rev. 5: IA-5

2. NIST SP 800-53 :: IA-5 (1) (c)

3. NIST SP 800-53A :: IA-5 (1).1 (v)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.11 Encrypt Sensitive Data at Rest<br>Encrypt sensitive data at rest on servers, applications, and databases containing sensitive data. Storage-layer encryption, also known as server-side encryption, meets the minimum requirement of this Safeguard. Additional encryption methods may include application-layer encryption, also known as client-side encryption, where access to the data storage device(s) does not permit access to the plain-text data. |  | ● | ● |
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  | ● | ● |

#### Additional Information

Red Hat Enterprise Linux 8

```
Red Hat Enterprise Linux 8 STIG
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

GROUP ID: V-230231
RULE ID: SV-230231r877397
STIG ID: RHEL-08-010110
SEVERITY: CAT II
```

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1003, T1003.008, T1110, T1110.002 TA0006 M1041

<a id="rec-5-4-1-8"></a>

### 5.4.1.8 Ensure minimum number of hashing rounds is configured (Automated)

*PDF pages 1126-1128*

#### Profile Applicability

- STIG

#### Description

When `ENCRYPT_METHOD` is set to `SHA256` or `SHA512`, the `SHA_CRYPT_MIN_ROUNDS` and `SHA_CRYPT_MAX_ROUNDS` parameters define the number of `SHA` rounds used by the encryption algorithm by default when the number of rounds is not specified on the command line.

With a lot of rounds, it is more difficult to brute force the password. But note also that more CPU resources will be needed to authenticate users.

If not specified, the `libc` will choose the default number of rounds (5000), which is orders of magnitude too low for modern hardware.

The values must be inside the 1000-999,999,999 range.

If only one of the `SHA_CRYPT_MIN_ROUNDS` or `SHA_CRYPT_MAX_ROUNDS` values is set, then this value will be used.

If SHA_CRYPT_MIN_ROUNDS > SHA_CRYPT_MAX_ROUNDS, the highest value will be used.

**Note:** This parameter only affect the generation of group passwords. The generation of user passwords is done by PAM and subject to the PAM configuration. It is recommended to set this variable consistently with the PAM configuration.

#### Rationale

The system must use a strong hashing algorithm to store the password. The system must use a sufficient number of hashing rounds to ensure the required level of entropy.

Passwords need to be protected at all times, and encryption is the standard method for protecting passwords. If passwords are not encrypted, they can be plainly read (i.e., clear text) and easily compromised.

#### Impact

A large number of rounds requires more CPU resources to authenticate users

#### Audit

Run the following command to verify `SHA_CRYPT_MIN_ROUNDS` is set to `5000` or greater:

```
# grep -Psi -- '^\h*SHA_CRYPT_(MAX|MIN)_ROUNDS\h+\d+\b' /etc/login.defs
```

Example output:

```
SHA_CRYPT_MAX_ROUNDS 5000
   -AND/OR-
SHA_CRYPT_MIN_ROUNDS 5000
```

**Note:** any value between `5,000` and `1000-999,999,999` is acceptable

#### Remediation

Edit `/etc/login.defs` and add of modify the line containing `SHA_CRYPT_MIN_ROUNDS`: Example:

```
SHA_CRYPT_MIN_ROUNDS 5000
```

#### References

1. NIST SP 800-53 :: IA-5 (1) (c)

2. NIST SP 800-53A :: IA-5 (1).1 (v)

3. LOGIN.DEFS(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.11 Encrypt Sensitive Data at Rest<br>Encrypt sensitive data at rest on servers, applications, and databases containing sensitive data. Storage-layer encryption, also known as server-side encryption, meets the minimum requirement of this Safeguard. Additional encryption methods may include application-layer encryption, also known as client-side encryption, where access to the data storage device(s) does not permit access to the plain-text data. |  | ● | ● |
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  | ● | ● |

#### Additional Information

Red Hat Enterprise Linux 8

```
Red Hat Enterprise Linux 8 STIG
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

GROUP ID: V-230233
RULE ID: SV-230233r880705
STIG ID: RHEL-08-010130
SEVERITY: CAT II
```

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1003, T1003.008, T1110, T1110.002 TA0006 M1041

<a id="rec-5-4-1-9"></a>

### 5.4.1.9 Ensure existing passwords use FIPS 140-2 approved cryptographic hashing algorithm (Automated)

*PDF pages 1129-1132*

#### Profile Applicability

- STIG

#### Description

A cryptographic hash function converts an arbitrary-length input into a fixed length output. Password hashing performs a one-way transformation of a password, turning the password into another string, called the hashed password.

NIST Federal Information Processing Standard (FIPS) 140-2 "Security Requirements for Cryptographic Modules"

Federal Information Processing Standard (140-2) specifies the security requirements that will be satisfied by a cryptographic module, providing four increasing, qualitative levels intended to cover a wide range of potential applications and environments. The areas covered, related to the secure design and implementation of a cryptographic module, include specification; ports and interfaces; roles, services, and authentication; finite state model; physical security; operational environment; cryptographic key management; electromagnetic interference/electromagnetic compatibility (EMI/EMC); self-tests; design assurance; and mitigation of other attacks.

#### Rationale

The `SHA-512` algorithm provides a strong FIPS 140-2 approved hash for password hash generation. A stronger hash provides additional protection to the system by increasing the level of effort needed for an attacker to successfully determine local group passwords.

The operating system must encrypt all stored passwords with a FIPS 140-2 approved cryptographic hashing algorithm.

Passwords need to be protected at all times, and encryption is the standard method for protecting passwords. If passwords are not encrypted, they can be plainly read (i.e., clear text) and easily compromised.

Unapproved mechanisms that are used for authentication to the cryptographic module are not verified and therefore cannot be relied upon to provide confidentiality or integrity, and data may be compromised.

FIPS 140-2 is the current standard for validating that mechanisms used to access cryptographic modules utilize authentication that meets DoD requirements.

#### Audit

Run the following script to verify all interactive user accounts passwords are hashed using the `sha512` hashing algorithm:

```
#!/usr/bin/env bash

{
   a_output2=()
   l_valid_shells="^($(awk -F\/ '$NF != "nologin" {print}' /etc/shells | sed -rn '/^\//{s,/,\\\\/,g;p}' | paste -s -d '|' - ))$"
   while IFS= read -r l_user; do
      l_fuser="$(awk -F: '($1=="'"$l_user"'" && $2 !~ /^\!/ && $2 !~ /^!?\$6\$/) {print $1}' /etc/shadow)"
      [ -n "$l_fuser" ] && a_output2+=("  - User: \"$l_fuser\" password was not hashed" \
      "    using the sha512 hashing algorithm")
   done < <(awk -v pat="$l_valid_shells" -F: '($(NF) ~ pat) {print $1}' /etc/passwd)
   if [ "${#a_output2[@]}" -le 0 ]; then
      printf '%s\n' "" "- Audit Result:" "  ** PASS **" \
      "   All interactive user's passwords were hashed using the sha512 hashing algorithm" ""
   else
      printf '%s\n' "" "- Audit Result:" "  ** FAIL **" " - Reason(s) for audit failure:" "${a_output2[@]}"
   fi
}
```

#### Remediation

Run the following script to lock all local interactive user accounts with a password that is not using the `sha512` hashing algorithm until the passwords can be regenerated using `sha512`:

```
#!/usr/bin/env bash

{
   a_output2=()
   l_valid_shells="^($(awk -F\/ '$NF != "nologin" {print}' /etc/shells | sed -rn '/^\//{s,/,\\\\/,g;p}' | paste -s -d '|' - ))$"
   while IFS= read -r l_user; do
      while IFS= read -r l_fuser; do
         a_output2+=("  - User: \"$l_fuser\" password was not hashed using the sha512 hashing algorithm")
         if [ "$l_fuser" = "root" ]; then
            a_output2+=("    The root user needs a new password" \
            "    Either create a new password or lock the root account")
         else
            a_output2+=("    * Locking user: \"$l_fuser\"")
            passwd -l "$l_fuser"
         fi
      done < <(awk -F: '($1=="'"$l_user"'" && $2 !~ /^\!/ && $2 !~ /^!?\$6\$/) {print $1}' /etc/shadow)
   done < <(awk -v pat="$l_valid_shells" -F: '($(NF) ~ pat) {print $1}' /etc/passwd)
   if [ "${#a_output2[@]}" -le 0 ]; then
      printf '%s\n' "" "  - Remediation complete" "     No remediation required" ""
   else
      printf '%s\n' "" "${a_output2[@]}" ""
   fi
}
```

Ensure all accounts that are locked either have a new password generated using the `SHA512` hashing algorithm

**- OR -** Ensure the account(s) are removed in accordance with local site account deletion policy **Important:** The root account will not be locked by the remediator script. If the Audit returned the root account as requiring an update to it's password hash, please manually update the root account password or lock the root account in accordance with local site policy

#### References

1. NIST SP 800-53 Rev. 5: IA-5

2. NIST SP 800-53 :: IA-5 (1) (c)

3. NIST SP 800-53A :: IA-5 (1).1 (v)

4. NIST FIPS 140-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.11 Encrypt Sensitive Data at Rest<br>Encrypt sensitive data at rest on servers, applications, and databases containing sensitive data. Storage-layer encryption, also known as server-side encryption, meets the minimum requirement of this Safeguard. Additional encryption methods may include application-layer encryption, also known as client-side encryption, where access to the data storage device(s) does not permit access to the plain-text data. |  | ● | ● |
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  | ● | ● |

#### Additional Information

Red Hat Enterprise Linux 8

```
Red Hat Enterprise Linux 8 STIG
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

GROUP ID: V-230232
RULE ID: SV-230232r877397
STIG ID: RHEL-08-010120
SEVERITY: CAT II
```

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1003, T1003.008, T1110, T1110.002 TA0006 M1041

<a id="rec-5-4-1-10"></a>

### 5.4.1.10 Ensure temporary accounts have been provisioned with an expiration date of 72 hours (Manual)

*PDF pages 1133-1134*

#### Profile Applicability

- STIG

#### Description

Temporary user accounts must be provisioned with an expiration time of 72 hours or less.

#### Rationale

If temporary user accounts remain active when no longer needed or for an excessive period, these accounts may be used to gain unauthorized access. To mitigate this risk, automated termination of all temporary accounts must be set upon account creation.

Temporary accounts are established as part of normal account activation procedures when there is a need for short-term accounts without the demand for immediacy in account activation.

If temporary accounts are used, the operating system must be configured to automatically terminate these types of accounts after a DoD-defined time period of 72 hours.

To address access requirements, many RHEL 8 operating systems may be integrated with enterprise-level authentication/access mechanisms that meet or exceed access control policy requirements.

#### Audit

Verify that temporary accounts have been provisioned with an expiration date of 72 hours. For every existing temporary account, run the following command to obtain its account expiration information.

```
# chage -l system_account_name
```

Verify each of these accounts has an expiration date set within 72 hours. If any temporary accounts have no expiration date set or do not expire within 72 hours, this is a finding.

#### Remediation

If a temporary account must be created configure the system to terminate the account after a 72 hour time period with the following command to set an expiration date on it. Substitute "system_account_name" with the account to be created.

```
# chage -E `date -d "+3 days" +%Y-%m-%d` system_account_name
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Red Hat Enterprise Linux 8
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

GROUP ID: V-230331
RULE ID: SV-230331r627750
STIG ID: RHEL-08-020000
SEVERITY: CAT II
```

<a id="rec-5-4-1-11"></a>

### 5.4.1.11 Ensure fail_delay is configured (Automated)

*PDF pages 1135-1136*

#### Profile Applicability

- STIG

#### Description

The operating system must enforce a delay of at least four seconds between logon prompts following a failed logon attempt.

#### Rationale

Configuring the operating system to implement organization-wide security implementation guides and security checklists verifies compliance with federal standards and establishes a common security baseline across the DoD that reflects the most restrictive security posture consistent with operational requirements.

Configuration settings are the set of parameters that can be changed in hardware, software, or firmware components of the system that affect the security posture and/or functionality of the system. Security-related parameters are those parameters impacting the security state of the system, including the parameters required to satisfy other security control requirements. Security-related parameters include, for example, registry settings; account, file, and directory permission settings; and settings for functions, ports, protocols, services, and remote connections.

#### Audit

Verify the operating system enforces a delay of at least four seconds between console logon prompts following a failed logon attempt with the following command:

```
# grep -i fail_delay /etc/login.defs

FAIL_DELAY 4
```

If the value of "FAIL_DELAY" is not set to "4" or greater, or the line is commented out, this is a finding.

#### Remediation

Configure the operating system to enforce a delay of at least four seconds between logon prompts following a failed console logon attempt. Modify the "/etc/login.defs" file to set the "FAIL_DELAY" parameter to "4" or greater:

```
FAIL_DELAY 4
```

#### References

1. NIST SP 800-53 Revision 5 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230378
Rule ID: SV-230378r627750
STIG ID: RHEL-08-020310
Severity: CAT II
```

<a id="rec-5-4-1-12"></a>

### 5.4.1.12 Ensure pass_min_len is configured (Automated)

*PDF pages 1137-1138*

#### Profile Applicability

- STIG

#### Description

Passwords for new users must have a minimum of 15 characters.

#### Rationale

The shorter the password, the lower the number of possible combinations that need to be tested before the password is compromised.

Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks. Password length is one factor of several that helps to determine strength and how long it takes to crack a password. Use of more characters in a password helps to increase exponentially the time and/or resources required to compromise the password.

The DoD minimum password requirement is 15 characters.

#### Audit

Verify that the operating system enforces a minimum 15-character password length for new user accounts by running the following command:

```
# grep -i pass_min_len /etc/login.defs

PASS_MIN_LEN 15
```

If the "PASS_MIN_LEN" parameter value is less than "15", or commented out, this is a finding.

#### Remediation

Configure operating system to enforce a minimum 15-character password length for new user accounts. Add, or modify the following line in the "/etc/login.defs" file:

```
PASS_MIN_LEN 15
```

#### References

1. NIST SP 800-53 :: IA-5 (1) (a)

2. NIST SP 800-53A :: IA-5 (1).1 (i)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230370
Rule ID: SV-230370r627750
STIG ID: RHEL-08-020231
Severity: CAT II
```

<a id="rec-5-4-1-13"></a>

### 5.4.1.13 Ensure the maximum time period for existing passwords is restricted to 60 days (Automated)

*PDF pages 1139-1140*

#### Profile Applicability

- STIG

#### Description

User account passwords must be configured so that existing passwords are restricted to a 60-day maximum lifetime.

#### Rationale

Any password, no matter how complex, can eventually be cracked. Therefore, passwords need to be changed periodically. If the operating system does not limit the lifetime of passwords and force users to change their passwords, there is the risk that the operating system's passwords could be compromised.

#### Audit

Check whether the maximum time period for existing passwords is restricted to 60 days with the following commands:

```
# awk -F: '$5 > 60 {print $1 " " $5}' /etc/shadow

# awk -F: '$5 <= 0 {print $1 " " $5}' /etc/shadow
```

If any results are returned that are not associated with a system account, this is a finding.

#### Remediation

Configure non-compliant accounts to enforce a 60-day maximum password lifetime restriction.

```
# chage -M 60 [user]
```

#### References

1. NIST SP 800-53 :: IA-5 (1) (d)

2. NIST SP 800-53A :: IA-5 (1).1 (v)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230367
Rule ID: SV-230367r627750
STIG ID: RHEL-08-020210
Severity: CAT II
```

## 5.4.2 Configure root and system accounts and environment

<a id="rec-5-4-2-1"></a>

### 5.4.2.1 Ensure root is the only UID 0 account (Automated)

*PDF pages 1142-1143*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

- STIG

#### Description

Any account with UID 0 has superuser privileges on the system.

#### Rationale

This access must be limited to only the default `root` account and only from the system console. Administrative access must be through an unprivileged account using an approved mechanism as noted in Item 5.6 Ensure access to the su command is restricted.

#### Audit

Run the following command and verify that only "root" is returned:

```
# awk -F: '($3 == 0) { print $1 }' /etc/passwd

root
```

#### Remediation

Run the following command to change the `root` account UID to `0`:

```
# usermod -u 0 root
```

Modify any users other than `root` with UID `0` and assign them a new UID.

#### References

1. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

2. NIST SP 800-53A :: CM-6.1 (iv)

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version 1, Release: 14 Benchmark Date: 24 APR 2024

Vul ID: V-230534
Rule ID: SV-230534r627750
STIG ID: RHEL-08-040200
Severity: CAT II
```

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1548, T1548.000 TA0001 M1026

<a id="rec-5-4-2-2"></a>

### 5.4.2.2 Ensure root is the only GID 0 account (Automated)

*PDF pages 1144-1145*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `usermod` command can be used to specify which group the `root` account belongs to. This affects permissions of files that are created by the `root` account.

#### Rationale

Using GID 0 for the `root` account helps prevent `root` -owned files from accidentally becoming accessible to non-privileged users.

#### Audit

Run the following command to verify the `root` user's primary GID is `0`, and no other user's have GID `0` as their primary GID:

```
# awk -F: '($1 !~ /^(sync|shutdown|halt|operator)/ && $4=="0") {print $1":"$4}' /etc/passwd

root:0
```

**Note:** User's: sync, shutdown, halt, and operator are excluded from the check for other user's with GID `0`

#### Remediation

Run the following command to set the `root` user's GID to `0`:

```
# usermod -g 0 root
```

Run the following command to set the `root` group's GID to `0`:

```
# groupmod -g 0 root
```

Remove any users other than the `root` user with GID 0 or assign them a new GID if appropriate.

#### References

1. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1548, T1548.000 TA0005 M1026

<a id="rec-5-4-2-3"></a>

### 5.4.2.3 Ensure group root is the only GID 0 group (Automated)

*PDF pages 1146-1147*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `groupmod` command can be used to specify which group the `root` group belongs to. This affects permissions of files that are group owned by the `root` group.

#### Rationale

Using GID 0 for the `root` group helps prevent `root` group owned files from accidentally becoming accessible to non-privileged users.

#### Audit

Run the following command to verify no group other than `root` is assigned GID `0`:

```
# awk -F: '$3=="0"{print $1":"$3}' /etc/group

root:0
```

#### Remediation

Run the following command to set the `root` group's GID to `0`:

```
# groupmod -g 0 root
```

Remove any groups other than the `root` group with GID 0 or assign them a new GID if appropriate.

#### References

1. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1548, T1548.000 TA0005 M1026

<a id="rec-5-4-2-4"></a>

### 5.4.2.4 Ensure root account access is controlled (Automated)

*PDF pages 1148-1149*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

There are a number of methods to access the root account directly. Without a password set any user would be able to gain access and thus control over the entire system.

#### Rationale

Access to `root` should be secured at all times.

#### Impact

If there are any automated processes that relies on access to the root account without authentication, they will fail after remediation.

#### Audit

Run the following command to verify that either the root user's password is set or the root user's account is locked:

```
# passwd -S root | awk '$2 ~ /^(P|L)/ {print "User: \"" $1 "\" Password is status: " $2}'
```

Verify the output is either:

```
User: "root" Password is status: P
- OR -
User: "root" Password is status: L
```

**Note:**

- `P` - Password is set

- `L` - Password is locked

#### Remediation

Run the following command to set a password for the `root` user:

```
# passwd root
```

**- OR -** Run the following command to lock the `root` user account:

```
# usermod -L root
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078 TA0005 M1026

<a id="rec-5-4-2-5"></a>

### 5.4.2.5 Ensure root path integrity (Automated)

*PDF pages 1150-1152*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `root` user can execute any command on the system and could be fooled into executing programs unintentionally if the `PATH` is not set correctly.

#### Rationale

Including the current working directory (.) or other writable directory in `root`'s executable path makes it likely that an attacker can gain superuser access by forcing an administrator operating as `root` to execute a Trojan horse program.

#### Audit

Run the following script to verify root's path does not include:

- Locations that are not directories

- An empty directory (`::`)

- A trailing (`:`)

- Current working directory (`.`)

- Non `root` owned directories

- Directories that less restrictive than mode `0755`

```
#!/usr/bin/env bash

{
   l_output2=""
   l_pmask="0022"
   l_maxperm="$( printf '%o' $(( 0777 & ~$l_pmask )) )"
   l_root_path="$(sudo -Hiu root env | grep '^PATH' | cut -d= -f2)"
   unset a_path_loc && IFS=":" read -ra a_path_loc <<< "$l_root_path"
   grep -q "::" <<< "$l_root_path" && l_output2="$l_output2\n - root's path contains a empty directory (::)"
   grep -Pq ":\h*$" <<< "$l_root_path" && l_output2="$l_output2\n - root's path contains a trailing (:)"
   grep -Pq '(\h+|:)\.(:|\h*$)' <<< "$l_root_path" && l_output2="$l_output2\n - root's path contains current working directory (.)"
   while read -r l_path; do
      if [ -d "$l_path" ]; then
         while read -r l_fmode l_fown; do
            [ "$l_fown" != "root" ] && l_output2="$l_output2\n - Directory: \"$l_path\" is owned by: \"$l_fown\" should be owned by \"root\""
            [ $(( $l_fmode & $l_pmask )) -gt 0 ] && l_output2="$l_output2\n - Directory: \"$l_path\" is mode: \"$l_fmode\" and should be mode: \"$l_maxperm\" or more restrictive"
         done <<< "$(stat -Lc '%#a %U' "$l_path")"
      else
         l_output2="$l_output2\n - \"$l_path\" is not a directory"
      fi
   done <<< "$(printf "%s\n" "${a_path_loc[@]}")"
   if [ -z "$l_output2" ]; then
      echo -e "\n- Audit Result:\n  *** PASS ***\n - Root's path is correctly configured\n"
   else
      echo -e "\n- Audit Result:\n  ** FAIL **\n - * Reasons for audit failure * :\n$l_output2\n"
   fi
}
```

#### Remediation

Correct or justify any:

- Locations that are not directories

- Empty directories (`::`)

- Trailing (`:`)

- Current working directory (`.`)

- Non `root` owned directories

- Directories that less restrictive than mode `0755`

#### References

1. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1204, T1204.002 TA0006 M1022

<a id="rec-5-4-2-6"></a>

### 5.4.2.6 Ensure root user umask is configured (Automated)

*PDF pages 1153-1155*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The user file-creation mode mask (`umask`) is used to determine the file permission for newly created directories and files. In Linux, the default permissions for any newly created directory is 0777 (`rwxrwxrwx`), and for any newly created file it is 0666 (`rw-rw-``rw-`). The `umask` modifies the default Linux permissions by restricting (masking) these permissions. The `umask` is not simply subtracted, but is processed bitwise. Bits set in the `umask` are cleared in the resulting file mode.

`umask` can be set with either `Octal` or `Symbolic` values:

- `Octal` (Numeric) Value - Represented by either three or four digits. ie `umask` `0027` or `umask 027`. If a four digit umask is used, the first digit is ignored. The remaining three digits effect the resulting permissions for user, group, and world/other respectively.

- `Symbolic` Value - Represented by a comma separated list for User `u`, group `g`, and world/other `o`. The permissions listed are not masked by `umask`. ie a `umask` set by `umask u=rwx,g=rx,o=` is the `Symbolic` equivalent of the `Octal umask` `027`. This `umask` would set a newly created directory with file mode `drwxr-x---` and a newly created file with file mode `rw-r-----`.

**root user Shell Configuration Files:**

- `/root/.bash_profile` - Is executed to configure the root users' shell before the initial command prompt. **Is only read by login shells.**

- `/root/.bashrc` - Is executed for interactive shells. **only read by a shell that's** **both interactive and non-login**

`umask` is set by order of precedence. If `umask` is set in multiple locations, this order of precedence will determine the system's default `umask`.

**Order of precedence:**

1. `/root/.bash_profile`

2. `/root/.bashrc`

3. The system default umask

#### Rationale

Setting a secure value for `umask` ensures that users make a conscious choice about their file permissions. A permissive `umask` value could result in directories or files with excessive permissions that can be read and/or written to by unauthorized users.

#### Audit

Run the following to verify the root user `umask` is set to enforce a newly created directories' permissions to be `750 (drwxr-x---)`, and a newly created file's permissions be `640 (rw-r-----)`, or more restrictive:

```
grep -Psi -- '^\h*umask\h+(([0-7][0-7][01][0-7]\b|[0-7][0-7][0-7][0-6]\b)|([0-7][01][0-7]\b|[0-7][0-7][0-6]\b)|(u=[rwx]{1,3},)?(((g=[rx]?[rx]?w[rx]?[rx]?\b)(,o=[rwx]{1,3})?)|((g=[wrx]{1,3},)?o=[wrx]{1,3}\b)))' /root/.bash_profile /root/.bashrc

Nothing should be returned
```

#### Remediation

Edit `/root/.bash_profile` and `/root/.bashrc` and remove, comment out, or update any line with `umask` to be `0027` or more restrictive.

#### Default Value

System default `umask`

#### References

1. NIST SP 800-53 Rev. 5: AC-3, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1083 TA0007

<a id="rec-5-4-2-7"></a>

### 5.4.2.7 Ensure system accounts do not have a valid login shell (Automated)

*PDF pages 1156-1158*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

There are a number of accounts provided with most distributions that are used to manage applications and are not intended to provide an interactive shell. Furthermore, a user may add special accounts that are not intended to provide an interactive shell.

#### Rationale

It is important to make sure that accounts that are not being used by regular users are prevented from being used to provide an interactive shell. By default, most distributions set the password field for these accounts to an invalid string, but it is also recommended that the shell field in the password file be set to the `nologin` shell. This prevents the account from potentially being used to run any commands.

#### Audit

Run the following command to verify system accounts, except for `root`, `halt`, `sync`, `shutdown` or `nfsnobody`, do not have a valid login shell:

```
#!/usr/bin/env bash

{
   l_valid_shells="^($(awk -F\/ '$NF != "nologin" {print}' /etc/shells | sed -rn '/^\//{s,/,\\\\/,g;p}' | paste -s -d '|' - ))$"
   awk -v pat="$l_valid_shells" -F: '($1!~/^(root|halt|sync|shutdown|nfsnobody)$/ && ($3<'"$(awk '/^\s*UID_MIN/{print $2}' /etc/login.defs)"' || $3 == 65534) && $(NF) ~ pat)
{print "Service account: \"" $1 "\" has a valid shell: " $7}' /etc/passwd
}
```

Nothing should be returned

#### Remediation

Run the following command to set the shell for any service accounts returned by the audit to `nologin`:

```
# usermod -s $(command -v nologin) <user>
```

Example script:

```
#!/usr/bin/env bash

{
   l_valid_shells="^($( awk -F\/ '$NF != "nologin" {print}' /etc/shells | sed -rn '/^\//{s,/,\\\\/,g;p}' | paste -s -d '|' - ))$"
   awk -v pat="$l_valid_shells" -F: '($1!~/^(root|halt|sync|shutdown|nfsnobody)$/ && ($3<'"$(awk '/^\s*UID_MIN/{print $2}' /etc/login.defs)"' || $3 == 65534) && $(NF) ~ pat)
{system ("usermod -s '"$(command -v nologin)"' " $1)}' /etc/passwd
}
```

#### References

1. NIST SP 800-53 Rev. 5: AC-2(5), AC-3, AC-11, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

The `root`, `sync`, `shutdown`, and `halt` users are exempted from requiring a non-login shell.

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.001, T1078.003 TA0005 M1026

<a id="rec-5-4-2-8"></a>

### 5.4.2.8 Ensure accounts without a valid login shell are locked (Automated)

*PDF pages 1159-1160*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

There are a number of accounts provided with most distributions that are used to manage applications and are not intended to provide an interactive shell. Furthermore, a user may add special accounts that are not intended to provide an interactive shell.

#### Rationale

It is important to make sure that accounts that are not being used by regular users are prevented from being used to provide an interactive shell. By default, most distributions set the password field for these accounts to an invalid string, but it is also recommended that the shell field in the password file be set to the `nologin` shell. This prevents the account from potentially being used to run any commands.

#### Audit

Run the following script to verify all non-root accounts without a valid login shell are locked.

```
#!/usr/bin/env bash

{
   l_valid_shells="^($(awk -F\/ '$NF != "nologin" {print}' /etc/shells | sed -rn '/^\//{s,/,\\\\/,g;p}' | paste -s -d '|' - ))$"
   while IFS= read -r l_user; do
      passwd -S "$l_user" | awk '$2 !~ /^L/ {print "Account: \"" $1 "\" does not have a valid login shell and is not locked"}'
   done < <(awk -v pat="$l_valid_shells" -F: '($1 != "root" && $(NF) !~ pat)
{print $1}' /etc/passwd)
}
```

Nothing should be returned

#### Remediation

Run the following command to lock any non-root accounts without a valid login shell returned by the audit:

```
# usermod -L <user>
```

Example script:

```
#!/usr/bin/env bash

{
   l_valid_shells="^($(awk -F\/ '$NF != "nologin" {print}' /etc/shells | sed -rn '/^\//{s,/,\\\\/,g;p}' | paste -s -d '|' - ))$"
   while IFS= read -r l_user; do
      passwd -S "$l_user" | awk '$2 !~ /^L/ {system ("usermod -L " $1)}'
   done < <(awk -v pat="$l_valid_shells" -F: '($1 != "root" && $(NF) !~ pat)
{print $1}' /etc/passwd)
}
```

#### References

1. NIST SP 800-53 Rev. 5: AC-2(5), AC-3, AC-11, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.001, T1078.003 TA0005 M1026

<a id="rec-5-4-2-9"></a>

### 5.4.2.9 Ensure all accounts on the system are assigned to an active system, application, or user account (Manual)

*PDF pages 1161-1162*

#### Profile Applicability

- STIG

#### Description

The operating system must not have unnecessary accounts.

#### Rationale

Accounts providing no operational purpose provide additional opportunities for system compromise. Unnecessary accounts include user accounts for individuals not requiring access to the system and application accounts for applications not installed on the system.

#### Audit

Verify all accounts on the system are assigned to an active system, application, or user account. Obtain the list of authorized system accounts from the Information System Security Officer (ISSO). Check the system accounts on the system with the following command:

```
# more /etc/passwd

root:x:0:0:root:/root:/bin/bash
bin:x:1:1:bin:/bin:/sbin/nologin
daemon:x:2:2:daemon:/sbin:/sbin/nologin
sync:x:5:0:sync:/sbin:/bin/sync
shutdown:x:6:0:shutdown:/sbin:/sbin/shutdown
halt:x:7:0:halt:/sbin:/sbin/halt
games:x:12:100:games:/usr/games:/sbin/nologin gopher:x:13:30:gopher:/var/gopher:/sbin/nologin
```

Accounts such as "games" and "gopher" are not authorized accounts as they do not support authorized system functions. If the accounts on the system do not match the provided documentation, or accounts that do not support an authorized system function are present, this is a finding.

#### Remediation

Configure the system so all accounts on the system are assigned to an active system, application, or user account. Remove accounts that do not support approved system activities or that allow for a normal user to perform administrative-level actions. Document all authorized accounts on the system.

#### References

1. NIST SP 800-53 Revision 5 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230379
Rule ID: SV-230379r627750
STIG ID: RHEL-08-020320
Severity: CAT II
```

## 5.4.3 Configure user default environment

<a id="rec-5-4-3-1"></a>

### 5.4.3.1 Ensure nologin is not listed in /etc/shells (Automated)

*PDF pages 1164-1164*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

`/etc/shells` is a text file which contains the full pathnames of valid login shells. This file is consulted by `chsh` and available to be queried by other programs.

Be aware that there are programs which consult this file to find out if a user is a normal user; for example, FTP daemons traditionally disallow access to users with shells not included in this file.

#### Rationale

A user can use `chsh` to change their configured shell.

If a user has a shell configured that isn't in in `/etc/shells`, then the system assumes that they're somehow restricted. In the case of `chsh` it means that the user cannot change that value.

Other programs might query that list and apply similar restrictions.

By putting `nologin` in `/etc/shells`, any user that has `nologin` as its shell is considered a full, unrestricted user. This is not the expected behavior for `nologin`.

#### Audit

Run the following command to verify that `nologin` is not listed in the `/etc/shells` file:

```
# grep -Ps '^\h*([^#\n\r]+)?\/nologin\b' /etc/shells
```

Nothing should be returned

#### Remediation

Edit `/etc/shells` and remove any lines that include `nologin`

#### References

1. shells(5)

2. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

<a id="rec-5-4-3-2"></a>

### 5.4.3.2 Ensure default user shell timeout is configured (Automated)

*PDF pages 1165-1168*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`TMOUT` is an environmental setting that determines the timeout of a shell in seconds.

- TMOUT=n - Sets the shell timeout to n seconds. A setting of `TMOUT=0` disables timeout.

- readonly TMOUT- Sets the TMOUT environmental variable as readonly, preventing unwanted modification during run-time.

- export TMOUT - exports the TMOUT variable

**System Wide Shell Configuration Files:**

- `/etc/profile` - used to set system wide environmental variables on users shells. The variables are sometimes the same ones that are in the `.bash_profile`, however this file is used to set an initial PATH or PS1 for all shell users of the system. **is only executed for interactive login shells, or** **shells executed with the --login parameter.**

- `/etc/profile.d` - `/etc/profile` will execute the scripts within `/etc/profile.d/*.sh`. It is recommended to place your configuration in a shell script within `/etc/profile.d` to set your own system wide environmental variables.

- `/etc/bashrc` - System wide version of `.bashrc`. In Fedora derived distributions, `/etc/bashrc` also invokes /etc/profile.d/*.sh if non-login shell, but redirects output to `/dev/null` if non-interactive. **Is only executed for interactive shells** **or if** `BASH_ENV` **is set to** `/etc/bashrc`**.**

#### Rationale

Setting a timeout value reduces the window of opportunity for unauthorized user access to another user's shell session that has been left unattended. It also ends the inactive session and releases the resources associated with that session.

#### Audit

Run the following script to verify that `TMOUT` is configured to: include a timeout of no more than `900` seconds, to be `readonly`, to be `exported`, and is not being changed to a longer timeout.

```
#!/usr/bin/env bash

{
   output1="" output2=""
   [ -f /etc/bashrc ] && BRC="/etc/bashrc"
   for f in "$BRC" /etc/profile /etc/profile.d/*.sh ; do
      grep -Pq '^\s*([^#]+\s+)?TMOUT=(900|[1-8][0-9][0-9]|[1-9][0-9]|[1-9])\b' "$f" && grep -Pq '^\s*([^#]+;\s*)?readonly\s+TMOUT(\s+|\s*;|\s*$|=(900|[1-8][0-9][0-9]|[1-9][0-9]|[1-9]))\b' "$f" && grep -Pq '^\s*([^#]+;\s*)?export\s+TMOUT(\s+|\s*;|\s*$|=(900|[1-8][0-9][0-9]|[1-9][0-9]|[1-9]))\b' "$f" &&
   output1="$f"
   done
   grep -Pq '^\s*([^#]+\s+)?TMOUT=(9[0-9][1-9]|9[1-9][0-9]|0+|[1-9]\d{3,})\b' /etc/profile /etc/profile.d/*.sh "$BRC" && output2=$(grep -Ps '^\s*([^#]+\s+)?TMOUT=(9[0-9][1-9]|9[1-9][0-9]|0+|[1-9]\d{3,})\b' /etc/profile /etc/profile.d/*.sh $BRC)
   if [ -n "$output1" ] && [ -z "$output2" ]; then
      echo -e "\nPASSED\n\nTMOUT is configured in: \"$output1\"\n"
   else
      [ -z "$output1" ] && echo -e "\nFAILED\n\nTMOUT is not configured\n"
      [ -n "$output2" ] && echo -e "\nFAILED\n\nTMOUT is incorrectly configured in: \"$output2\"\n"
   fi
}
```

#### Remediation

Review `/etc/bashrc`, `/etc/profile`, and all files ending in `*.sh` in the `/etc/profile.d/` directory and remove or edit all `TMOUT=_n_` entries to follow local site policy. `TMOUT` should not exceed 900 or be equal to `0`. Configure `TMOUT` in **one** of the following files:

- A file in the `/etc/profile.d/` directory ending in `.sh`

- `/etc/profile`

- `/etc/bashrc`

`TMOUT` configuration examples:

- As multiple lines:

```
TMOUT=900
readonly TMOUT
export TMOUT
```

- As a single line:

```
readonly TMOUT=900 ; export TMOUT
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.3 Configure Automatic Session Locking on Enterprise Assets<br>Configure automatic session locking on enterprise assets after a defined period of inactivity. For general purpose operating systems, the period must not exceed | ● | ● | ● |
| v8 | 15 minutes. For mobile end-user devices, the period must not exceed 2 minutes. |  |  |  |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

#### Additional Information

The audit and remediation in this recommendation apply to bash and shell. If other shells are supported on the system, it is recommended that their configuration files also are checked. Other methods of setting a timeout exist for other shells not covered here.

Ensure that the timeout conforms to your local policy.

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078 TA0005 M1026

<a id="rec-5-4-3-3"></a>

### 5.4.3.3 Ensure default user umask is configured (Automated)

*PDF pages 1169-1175*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The user file-creation mode mask (`umask`) is used to determine the file permission for newly created directories and files. In Linux, the default permissions for any newly created directory is 0777 (`rwxrwxrwx`), and for any newly created file it is 0666 (`rw-rw-``rw-`). The `umask` modifies the default Linux permissions by restricting (masking) these permissions. The `umask` is not simply subtracted, but is processed bitwise. Bits set in the `umask` are cleared in the resulting file mode.

`umask` can be set with either `Octal` or `Symbolic` values:

- `Octal` (Numeric) Value - Represented by either three or four digits. ie `umask` `0027` or `umask 027`. If a four digit umask is used, the first digit is ignored. The remaining three digits effect the resulting permissions for user, group, and world/other respectively.

- `Symbolic` Value - Represented by a comma separated list for User `u`, group `g`, and world/other `o`. The permissions listed are not masked by `umask`. ie a `umask` set by `umask u=rwx,g=rx,o=` is the `Symbolic` equivalent of the `Octal umask` `027`. This `umask` would set a newly created directory with file mode `drwxr-x---` and a newly created file with file mode `rw-r-----`.

The default `umask` can be set to use the `pam_umask` module or in a `System Wide` `Shell Configuration File`. The user creating the directories or files has the discretion of changing the permissions via the chmod command, or choosing a different default `umask` by adding the `umask` command into a `User Shell Configuration` `File`, ( `.bash_profile` or `.bashrc`), in their home directory.

**Setting the default umask:**

- pam_umask module: `o` will set the umask according to the system default in `/etc/login.defs` and user settings, solving the problem of different `umask` settings with different shells, display managers, remote sessions etc. `o umask=<mask>` value in the `/etc/login.defs` file is interpreted as Octal `o` Setting `USERGROUPS_ENAB` to yes in `/etc/login.defs` (default):

- will enable setting of the `umask` group bits to be the same as owner bits. (examples: 022 -> 002, 077 -> 007) for non-root users, if the `uid` is the same as `gid`, and `username` is the same as the `<primary group name>`

- userdel will remove the user's group if it contains no more members, and useradd will create by default a group with the name of the user

- `System Wide Shell Configuration File`: `o /etc/profile` - used to set system wide environmental variables on users shells. The variables are sometimes the same ones that are in the `.bash_profile`, however this file is used to set an initial PATH or PS1 for all shell users of the system. **is only executed for interactive login** **shells, or shells executed with the --login parameter.** `o /etc/profile.d` - `/etc/profile` will execute the scripts within `/etc/profile.d/*.sh`. It is recommended to place your configuration in a shell script within `/etc/profile.d` to set your own system wide environmental variables. `o /etc/bashrc` - System wide version of `.bashrc`. In Fedora derived distributions, `etc/bashrc` also invokes /etc/profile.d/*.sh if non-login shell, but redirects output to `/dev/null` if non-interactive. **Is only executed for** **interactive shells or if** `BASH_ENV` **is set to** `/etc/bashrc`**.**

**User Shell Configuration Files:**

- `~/.bash_profile` - Is executed to configure your shell before the initial command prompt. **Is only read by login shells.**

- `~/.bashrc` - Is executed for interactive shells. **only read by a shell that's both** **interactive and non-login**

`umask` is set by order of precedence. If `umask` is set in multiple locations, this order of precedence will determine the system's default `umask`.

**Order of precedence:**

1. A file in `/etc/profile.d/` ending in `.sh` - This will override any other system-wide `umask` setting

2. In the file `/etc/profile`

3. On the `pam_umask.so` module in `/etc/pam.d/postlogin`

4. In the file `/etc/login.defs`

5. In the file `/etc/default/login`

#### Rationale

Setting a secure default value for `umask` ensures that users make a conscious choice about their file permissions. A permissive `umask` value could result in directories or files with excessive permissions that can be read and/or written to by unauthorized users.

#### Audit

Run the following to verify the default user `umask` is set to `027`(octal) or `u=rwx,g=rx,o=` (Symbolic) to enforce newly created directories' permissions to be `750 (drwxr-x---)`, and newly created file's permissions be `640 (rw-r-----)`, or more restrictive:

```
#!/usr/bin/env bash

{
    l_output="" l_output2=""
    file_umask_chk()
    {
       if grep -Psiq -- '^\h*umask\h+(0?[0-7][2-7]7|u(=[rwx]{0,3}),g=([rx]{0,2}),o=)(\h*#.*)?$' "$l_file"; then
          l_output="$l_output\n - umask is set correctly in \"$l_file\""
       elif grep -Psiq -- '^\h*umask\h+(([0-7][0-7][01][0-7]\b|[0-7][0-7][0-7][0-6]\b)|([0-7][01][0-7]\b|[0-7][0-7][0-6]\b)|(u=[rwx]{1,3},)?(((g=[rx]?[rx]?w[rx]?[rx]?\b)(,o=[rwx]{1,3})?)|((g=[wrx]{1,3},)?o=[wrx]{1,3}\b)))' "$l_file"; then
          l_output2="$l_output2\n - umask is incorrectly set in \"$l_file\""
       fi
    }
    while IFS= read -r -d $'\0' l_file; do
       file_umask_chk
    done < <(find /etc/profile.d/ -type f -name '*.sh' -print0)
    [ -z "$l_output" ] && l_file="/etc/profile" && file_umask_chk
    [ -z "$l_output" ] && l_file="/etc/bashrc" && file_umask_chk
    [ -z "$l_output" ] && l_file="/etc/bash.bashrc" && file_umask_chk
    [ -z "$l_output" ] && l_file="/etc/pam.d/postlogin"
    if [ -z "$l_output" ]; then
       if grep -Psiq -- '^\h*session\h+[^#\n\r]+\h+pam_umask\.so\h+([^#\n\r]+\h+)?umask=(0?[0-7][2-7]7)\b' "$l_file"; then
          l_output1="$l_output1\n - umask is set correctly in \"$l_file\""
       elif grep -Psiq '^\h*session\h+[^#\n\r]+\h+pam_umask\.so\h+([^#\n\r]+\h+)?umask=(([0-7][0-7][01][0-7]\b|[0-7][0-7][0-7][0-6]\b)|([0-7][01][0-7]\b))' "$l_file"; then
          l_output2="$l_output2\n - umask is incorrectly set in \"$l_file\""
       fi
    fi
    [ -z "$l_output" ] && l_file="/etc/login.defs" && file_umask_chk
    [ -z "$l_output" ] && l_file="/etc/default/login" && file_umask_chk
    [[ -z "$l_output" && -z "$l_output2" ]] && l_output2="$l_output2\n - umask is not set"
    if [ -z "$l_output2" ]; then
       echo -e "\n- Audit Result:\n  ** PASS **\n - * Correctly configured * :\n$l_output\n"
    else
       echo -e "\n- Audit Result:\n  ** FAIL **\n - * Reasons for audit failure * :\n$l_output2"
       [ -n "$l_output" ] && echo -e "\n- * Correctly configured * :\n$l_output\n"
    fi
}
```

#### Remediation

Run the following script and perform the instructions in the output to set the default umask to `027` or more restrictive:

```
#!/usr/bin/env bash

{
   l_output="" l_output2="" l_out=""
   file_umask_chk()
   {
      if grep -Psiq -- '^\h*umask\h+(0?[0-7][2-7]7|u(=[rwx]{0,3}),g=([rx]{0,2}),o=)(\h*#.*)?$' "$l_file"; then
         l_out="$l_out\n - umask is set correctly in \"$l_file\""
      elif grep -Psiq -- '^\h*umask\h+(([0-7][0-7][01][0-7]\b|[0-7][0-7][0-7][0-6]\b)|([0-7][01][0-7]\b|[0-7][0-7][0-6]\b)|(u=[rwx]{1,3},)?(((g=[rx]?[rx]?w[rx]?[rx]?\b)(,o=[rwx]{1,3})?)|((g=[wrx]{1,3},)?o=[wrx]{1,3}\b)))' "$l_file"; then
         l_output2="$l_output2\n   - \"$l_file\""
      fi
   }
   while IFS= read -r -d $'\0' l_file; do
      file_umask_chk
   done < <(find /etc/profile.d/ -type f -name '*.sh' -print0)
   [ -n "$l_out" ] && l_output="$l_out"
   l_file="/etc/profile" && file_umask_chk
   l_file="/etc/bashrc" && file_umask_chk
   l_file="/etc/bash.bashrc" && file_umask_chk
   l_file="/etc/pam.d/postlogin"
   if grep -Psiq '^\h*session\h+[^#\n\r]+\h+pam_umask\.so\h+([^#\n\r]+\h+)?umask=(([0-7][0-7][01][0-7]\b|[0-7][0-7][0-7][0-6]\b)|([0-7][01][0-7]\b))' "$l_file"; then
      l_output2="$l_output2\n   - \"$l_file\""
   fi
   l_file="/etc/login.defs" && file_umask_chk
   l_file="/etc/default/login" && file_umask_chk
   if [ -z "$l_output2" ]; then
      echo -e " - No files contain a UMASK that is not restrictive enough\n No UMASK updates required to existing files"
   else
      echo -e "\n - UMASK is not restrictive enough in the following file(s):$l_output2\n\n- Remediation Procedure:\n - Update these files and comment out the UMASK line\n   or update umask to be \"0027\" or more restrictive"
   fi
   if [ -n "$l_output" ]; then
      echo -e "$l_output"
   else
      echo -e " - Configure UMASK in a file in the \"/etc/profile.d/\" directory ending in \".sh\"\n\n   Example Command (Hash to represent being run at a root prompt):\n\n# printf '%s\\\n' \"umask 027\" > /etc/profile.d/50-systemwide_umask.sh\n"
   fi
}
```

**Notes:**

- This method only applies to bash and shell. If other shells are supported on the system, it is recommended that their configuration files also are checked

- If the `pam_umask.so` module is going to be used to set `umask`, ensure that it's not being overridden by another setting. Refer to the PAM_UMASK(8) man page for more information

#### Default Value

UMASK 022

#### References

1. NIST SP 800-53 Rev. 5: AC-3, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

- Other methods of setting a default user umask exist

- If other methods are in use in your environment they should be audited

- The default user umask can be overridden with a user specific umask

- The user creating the directories or files has the discretion of changing the permissions: `o` Using the chmod command `o` Setting a different default umask by adding the umask command into a User Shell Configuration File, (.bashrc), in their home directory `o` Manually changing the umask for the duration of a login session by running the umask command

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1083 TA0007

<a id="rec-5-4-3-4"></a>

### 5.4.3.4 Ensure emergency accounts have been provisioned with an expiration date of 72 hours (Manual)

*PDF pages 1176-1177*

#### Profile Applicability

- STIG

#### Description

Emergency accounts must be automatically removed or disabled after the crisis is resolved or within 72 hours.

#### Rationale

Emergency accounts are privileged accounts established in response to crisis situations where the need for rapid account activation is required. Therefore, emergency account activation may bypass normal account authorization processes. If these accounts are automatically disabled, system maintenance during emergencies may not be possible, thus adversely affecting system availability.

Emergency accounts are different from infrequently used accounts (i.e., local logon accounts used by the organization's system administrators when network or normal logon/access is not available). Infrequently used accounts are not subject to automatic termination dates. Emergency accounts are accounts created in response to crisis situations, usually for use by maintenance personnel. The automatic expiration or disabling time period may be extended as needed until the crisis is resolved; however, it must not be extended indefinitely. A permanent account should be established for privileged users who need long-term maintenance accounts.

To address access requirements, many RHEL operating systems can be integrated with enterprise-level authentication/access mechanisms that meet or exceed access control policy requirements.

#### Audit

Verify emergency accounts have been provisioned with an expiration date of 72 hours. For every existing emergency account, run the following command to obtain its account expiration information.

```
# chage -l <temporary_account_name> | grep -i "account expires"
```

Verify each of these accounts has an expiration date set within 72 hours. If any emergency accounts have no expiration date set or do not expire within 72 hours, this is a finding.

#### Remediation

If an emergency account must be created, configure the system to terminate the account after 72 hours with the following command to set an expiration date for the account. Substitute <temporary_account_name> with the account to be created.

```
# chage -E $(date -d +3days +%Y-%m-%d) <temporary_account_name>
```

The automatic expiration or disabling time period may be extended as needed until the crisis is resolved.

#### References

1. NIST SP 800-53 Revision 5 :: AC-2 (2)

2. NIST SP 800-53A :: AC-2 (2).1 (ii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230374
Rule ID: SV-230374r903129
STIG ID: RHEL-08-020270
Severity: CAT II
```

<a id="rec-5-4-3-5"></a>

### 5.4.3.5 Ensure the account identifiers (individuals, groups, roles, and devices) are disabled after 35 days of inactivity (Automated)

*PDF pages 1178-1179*

#### Profile Applicability

- STIG

#### Description

Account identifiers (individuals, groups, roles, and devices) must be disabled after 35 days of inactivity.

#### Rationale

Inactive identifiers pose a risk to systems and applications because attackers may exploit an inactive identifier and potentially obtain undetected access to the system. Owners of inactive accounts will not notice if unauthorized access to their user account has been obtained.

The operating system needs to track periods of inactivity and disable application identifiers after 35 days of inactivity.

#### Audit

Verify the account identifiers (individuals, groups, roles, and devices) are disabled after 35 days of inactivity with the following command: Check the account inactivity value by performing the following command:

```
# grep -i inactive /etc/default/useradd

INACTIVE=35
```

If "INACTIVE" is set to "-1", a value greater than "35", or is commented out, this is a finding.

#### Remediation

Configure the operating system to disable account identifiers after 35 days of inactivity after the password expiration. Run the following command to change the configuration for useradd:

```
# useradd -D -f 35
```

DoD recommendation is 35 days, but a lower value is acceptable. The value "-1" will disable this feature, and "0" will disable the account immediately after the password expires.

#### References

1. NIST SP 800-53A :: IA-4.1 (iii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 16.9 Disable Dormant Accounts<br>Automatically disable dormant accounts after a set period of inactivity. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230373
Rule ID: SV-230373r627750
STIG ID: RHEL-08-020260
Severity: CAT II
```

<a id="rec-5-4-3-6"></a>

### 5.4.3.6 Ensure the operating system defines default permissions for all authenticated users in such a way that the user can only read and modify their own files (Automated)

*PDF pages 1180-1181*

#### Profile Applicability

- STIG

#### Description

The operating system must define default permissions for all authenticated users in such a way that the user can only read and modify their own files.

#### Rationale

Setting the most restrictive default permissions ensures that when new accounts are created, they do not have unnecessary access.

#### Audit

Setting the most restrictive default permissions ensures that when new accounts are created, they do not have unnecessary access. Check Text: Verify the operating system defines default permissions for all authenticated users in such a way that the user can only read and modify their own files. Check for the value of the "UMASK" parameter in "/etc/login.defs" file with the following command: Note: If the value of the "UMASK" parameter is set to "000" in "/etc/login.defs" file, the Severity is raised to a CAT I.

```
# grep -i umask /etc/login.defs

UMASK 077
```

If the value for the "UMASK" parameter is not "077", or the "UMASK" parameter is missing or is commented out, this is a finding.

#### Remediation

Configure the operating system to define default permissions for all authenticated users in such a way that the user can only read and modify their own files. Add or edit the line for the "UMASK" parameter in "/etc/login.defs" file to "077":

```
UMASK 077
```

#### References

1. NIST SP 800-53 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230383
Rule ID: SV-230383r627750
STIG ID: RHEL-08-020351
Severity: CAT II
```

<a id="rec-5-4-3-7"></a>

### 5.4.3.7 Ensure the operating system enforces a 60-day maximum password lifetime for new user accounts (Automated)

*PDF pages 1182-1183*

#### Profile Applicability

- STIG

#### Description

User account passwords must have a 60-day maximum password lifetime restriction.

#### Rationale

Any password, no matter how complex, can eventually be cracked. Therefore, passwords need to be changed periodically. If the operating system does not limit the lifetime of passwords and force users to change their passwords, there is the risk that the operating system's passwords could be compromised.

#### Audit

Verify that the operating system enforces a 60-day maximum password lifetime for new user accounts by running the following command:

```
# grep -i pass_max_days /etc/login.defs

PASS_MAX_DAYS 60
```

If the "PASS_MAX_DAYS" parameter value is greater than "60", or commented out, this is a finding.

#### Remediation

Configure the operating system to enforce a 60-day maximum password lifetime. Add, or modify the following line in the "/etc/login.defs" file:

```
PASS_MAX_DAYS 60
```

#### References

1. NIST SP 800-53A :: IA-5 (1).1 (v)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230366
Rule ID: SV-230366r646878
STIG ID: RHEL-08-020200
Severity: CAT II
```

<a id="rec-5-4-3-8"></a>

### 5.4.3.8 Ensure the umask default for installed shells is "077" (Automated)

*PDF pages 1184-1185*

#### Profile Applicability

- STIG

#### Description

The operating system must define default permissions for logon and non-logon shells.

#### Rationale

The umask controls the default access mode assigned to newly created files. A umask of 077 limits new files to mode 600 or less permissive. Although umask can be represented as a four-digit number, the first digit representing special access modes is typically ignored or required to be "0". This requirement applies to the globally configured system defaults and the local interactive user defaults for each account on the system.

#### Audit

Verify that the umask default for installed shells is "077". Check for the value of the "UMASK" parameter in the "/etc/bashrc", "/etc/csh.cshrc" and "/etc/profile" files with the following command: Note: If the value of the "UMASK" parameter is set to "000" in either the "/etc/bashrc" the "/etc/csh.cshrc" or the "/etc/profile" files, the Severity is raised to a CAT I.

```
# grep -i umask /etc/bashrc /etc/csh.cshrc /etc/profile

/etc/bashrc: umask 077
/etc/bashrc: umask 077
/etc/csh.cshrc: umask 077
/etc/csh.cshrc: umask 077
/etc/profile:      umask 077
/etc/profile:      umask 077
```

If the value for the "UMASK" parameter is not "077", or the "UMASK" parameter is missing or is commented out, this is a finding.

#### Remediation

Configure the operating system to define default permissions for all authenticated users in such a way that the user can only read and modify their own files. Add or edit the lines for the "UMASK" parameter in the "/etc/bashrc" and "/etc/csh.cshrc" and "/etc/profile" files to "077":

```
UMASK 077
```

#### References

1. NIST SP 800-53 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230385
Rule ID: SV-230385r792902
STIG ID: RHEL-08-020353
Severity: CAT II
```

<a id="rec-5-4-3-9"></a>

### 5.4.3.9 Ensure the default umask for all local interactive users is "077" (Manual)

*PDF pages 1186-1187*

#### Profile Applicability

- STIG

#### Description

The operating system must set the umask value to 077 for all local interactive user accounts.

#### Rationale

The umask controls the default access mode assigned to newly created files. A umask of 077 limits new files to mode 600 or less permissive. Although umask can be represented as a four-digit number, the first digit representing special access modes is typically ignored or required to be "0". This requirement applies to the globally configured system defaults and the local interactive user defaults for each account on the system.

#### Audit

Verify that the default umask for all local interactive users is "077". Identify the locations of all local interactive user home directories by looking at the "/etc/passwd" file. Check all local interactive user initialization files for interactive users with the following command: Note: The example is for a system that is configured to create users home directories in the "/home" directory.

```
# grep -ir ^umask /home | grep -v '.bash_history'
```

If any local interactive user initialization files are found to have a umask statement that has a value less restrictive than "077", this is a finding.

#### Remediation

Remove the umask statement from all local interactive user's initialization files. If the account is for an application, the requirement for a umask less restrictive than "077" can be documented with the Information System Security Officer, but the user agreement for access to the account must specify that the local interactive user must log on to their account first and then switch the user to the application account with the correct option to gain the account's environment variables.

#### References

1. NIST SP 800-53 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230384
Rule ID: SV-230384r858732
STIG ID: RHEL-08-020352
Severity: CAT II
```

<a id="rec-5-4-3-10"></a>

### 5.4.3.10 Ensure the operating system initiates a session lock after 15 minutes of inactivity (Automated)

*PDF pages 1188-1189*

#### Profile Applicability

- STIG

#### Description

The operating system must automatically lock command line user sessions after 15 minutes of inactivity.

#### Rationale

Terminating an idle session within a short time period reduces the window of opportunity for unauthorized personnel to take control of a management session enabled on the console or console port that has been left unattended. In addition, quickly terminating an idle session will also free up resources committed by the managed network element.

Terminating network connections associated with communications sessions includes, for example, de-allocating associated TCP/IP address/port pairs at the operating system level and de-allocating networking assignments at the application level if multiple application sessions are using a single operating system-level network connection. This does not mean the operating system terminates all sessions or network access; it only ends the inactive session and releases the resources associated with that session.

Satisfies: SRG-OS-000029-GPOS-00010, SRG-OS-000031-GPOS-00012

#### Audit

Verify the operating system initiates a session lock after 15 minutes of inactivity. Check the value of the system inactivity timeout with the following command:

```
# grep -i lock-after-time /etc/tmux.conf

set -g lock-after-time 900
```

If "lock-after-time" is not set to "900" or less in the global tmux configuration file to enforce session lock after inactivity, this is a finding.

#### Remediation

Configure the operating system to enforce session lock after a period of 15 minutes of inactivity by adding the following line to the "/etc/tmux.conf" global configuration file:

```
set -g lock-after-time 900
```

#### References

1. NIST SP 800-53 :: AC-11 a

2. NIST SP 800-53A :: AC-11.1 (ii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.3 Configure Automatic Session Locking on Enterprise Assets<br>Configure automatic session locking on enterprise assets after a defined period of inactivity. For general purpose operating systems, the period must not exceed 15 minutes. For mobile end-user devices, the period must not exceed 2 minutes. | ● | ● | ● |
| v8 | 4.10 Enforce Automatic Device Lockout on Portable End- User Devices<br>Enforce automatic device lockout following a predetermined threshold of local failed authentication attempts on portable end-user devices, where supported. For laptops, do not allow more than 20 failed authentication attempts; for tablets and smartphones, no more than 10 failed authentication attempts. Example implementations include Microsoft® InTune Device Lock and Apple® Configuration Profile maxFailedAttempts. |  | ● | ● |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230353
Rule ID: SV-230353r627750
STIG ID: RHEL-08-020070
Severity: CAT II
```

<a id="rec-5-4-3-11"></a>

### 5.4.3.11 Ensure the operating system prevents users from disabling the tmux terminal multiplexer (Automated)

*PDF pages 1190-1191*

#### Profile Applicability

- STIG

#### Description

The operating system must prevent users from disabling session control mechanisms.

#### Rationale

A session lock is a temporary action taken when a user stops work and moves away from the immediate physical vicinity of the information system but does not want to log out because of the temporary nature of the absence.

The session lock is implemented at the point where session activity can be determined. Rather than be forced to wait for a period of time to expire before the user session can be locked, the operating system needs to provide users with the ability to manually invoke a session lock so users can secure their session if it is necessary to temporarily vacate the immediate physical vicinity.

Tmux is a terminal multiplexer that enables a number of terminals to be created, accessed, and controlled from a single screen. Red Hat endorses tmux as the recommended session controlling package.

Satisfies: SRG-OS-000028-GPOS-00009, SRG-OS-000030-GPOS-00011

#### Audit

Verify the operating system prevents users from disabling the tmux terminal multiplexer with the following command:

```
# grep -i tmux /etc/shells
```

If any output is produced, this is a finding.

#### Remediation

Configure the operating system to prevent users from disabling the tmux terminal multiplexer by editing the "/etc/shells" configuration file to remove any instances of tmux.

#### References

1. NIST SP 800-53 :: AC-11 b

2. NIST SP 800-53A :: AC-11.1 (iii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.3 Configure Automatic Session Locking on Enterprise Assets<br>Configure automatic session locking on enterprise assets after a defined period of inactivity. For general purpose operating systems, the period must not exceed 15 minutes. For mobile end-user devices, the period must not exceed 2 minutes. | ● | ● | ● |
| v8 | 4.10 Enforce Automatic Device Lockout on Portable End- User Devices<br>Enforce automatic device lockout following a predetermined threshold of local failed authentication attempts on portable end-user devices, where supported. For laptops, do not allow more than 20 failed authentication attempts; for tablets and smartphones, no more than 10 failed authentication attempts. Example implementations include Microsoft® InTune Device Lock and Apple® Configuration Profile maxFailedAttempts. |  | ● | ● |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230350
Rule ID: SV-230350r627750
STIG ID: RHEL-08-020042
Severity: CAT III
```

<a id="rec-5-4-3-12"></a>

### 5.4.3.12 Ensure the operating system's shell initialization file is configured to start each shell with the tmux terminal multiplexer (Automated)

*PDF pages 1192-1194*

#### Profile Applicability

- STIG

#### Description

The operating system must ensure session control is automatically started at shell initialization.

#### Rationale

A session lock is a temporary action taken when a user stops work and moves away from the immediate physical vicinity of the information system but does not want to log out because of the temporary nature of the absence.

The session lock is implemented at the point where session activity can be determined. Rather than be forced to wait for a period of time to expire before the user session can be locked, the operating system needs to provide users with the ability to manually invoke a session lock so users can secure their session if it is necessary to temporarily vacate the immediate physical vicinity.

Tmux is a terminal multiplexer that enables a number of terminals to be created, accessed, and controlled from a single screen. Red Hat endorses tmux as the recommended session controlling package.

Satisfies: SRG-OS-000028-GPOS-00009, SRG-OS-000030-GPOS-00011

#### Audit

Verify the operating system shell initialization file is configured to start each shell with the tmux terminal multiplexer with the following command: Determine if tmux is currently running:

```
# ps all | grep tmux | grep -v grep
```

If the command does not produce output, this is a finding. Determine the location of the tmux script:

```
# grep -r tmux /etc/bashrc /etc/profile.d

/etc/profile.d/tmux.sh:  case "$name" in (sshd|login) tmux ;; esac
```

Review the tmux script by using the following example:

```
# cat /etc/profile.d/tmux.sh

if [ "$PS1" ]; then
parent=$(ps -o ppid= -p $$)
name=$(ps -o comm= -p $parent)
case "$name" in (sshd|login) tmux ;; esac
fi
```

If "tmux" is not configured as the example above, is commented out, or is missing, this is a finding.

#### Remediation

Configure the operating system to initialize the tmux terminal multiplexer as each shell is called by adding the following line to the end of the "/etc/bashrc" configuration file:

```
if [ "$PS1" ]; then
parent=$(ps -o ppid= -p $$)
name=$(ps -o comm= -p $parent)
case "$name" in (sshd|login) tmux ;; esac
fi
```

This setting will take effect at next logon.

#### References

1. NIST SP 800-53 :: AC-11 b

2. NIST SP 800-53A :: AC-11.1 (iii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.3 Configure Automatic Session Locking on Enterprise Assets<br>Configure automatic session locking on enterprise assets after a defined period of inactivity. For general purpose operating systems, the period must not exceed 15 minutes. For mobile end-user devices, the period must not exceed 2 minutes. | ● | ● | ● |
| v8 | 4.10 Enforce Automatic Device Lockout on Portable End- User Devices<br>Enforce automatic device lockout following a predetermined threshold of local failed authentication attempts on portable end-user devices, where supported. For laptops, do not allow more than 20 failed authentication attempts; for tablets and smartphones, no more than 10 failed authentication attempts. Example implementations include Microsoft® InTune Device Lock and Apple® Configuration Profile maxFailedAttempts. |  | ● | ● |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230349
Rule ID: SV-230349r917920
STIG ID: RHEL-08-020041
Severity: CAT II
```

<a id="rec-5-4-3-13"></a>

### 5.4.3.13 Ensure the operating system enables the user to initiate a session lock (Automated)

*PDF pages 1195-1196*

#### Profile Applicability

- STIG

#### Description

The operating system must enable a user session lock until that user re-establishes access using established identification and authentication procedures for command line sessions.

#### Rationale

A session lock is a temporary action taken when a user stops work and moves away from the immediate physical vicinity of the information system but does not want to log out because of the temporary nature of the absence.

The session lock is implemented at the point where session activity can be determined. Rather than be forced to wait for a period of time to expire before the user session can be locked, the operating system needs to provide users with the ability to manually invoke a session lock so users can secure their session if it is necessary to temporarily vacate the immediate physical vicinity.

Tmux is a terminal multiplexer that enables a number of terminals to be created, accessed, and controlled from a single screen. Red Hat endorses tmux as the recommended session controlling package.

Satisfies: SRG-OS-000028-GPOS-00009, SRG-OS-000030-GPOS-00011

#### Audit

Verify the operating system enables the user to initiate a session lock with the following command:

```
# grep -Ei lock-command|lock-session' /etc/tmux.conf

set -g lock-command vlock
bind X lock-session
```

If the "lock-command" is not set in the global settings to call "vlock", this is a finding.

#### Remediation

Configure the operating system to enable a user to initiate a session lock via tmux. Create a global configuration file "/etc/tmux.conf" and add the following line:

```
set -g lock-command vlock
```

Reload tmux configuration to take effect. This can be performed in tmux while it is running:

```
# tmux source-file /etc/tmux.conf
```

#### References

1. NIST SP 800-53 :: AC-11 b

2. NIST SP 800-53A :: AC-11.1 (iii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.3 Configure Automatic Session Locking on Enterprise Assets<br>Configure automatic session locking on enterprise assets after a defined period of inactivity. For general purpose operating systems, the period must not exceed 15 minutes. For mobile end-user devices, the period must not exceed 2 minutes. | ● | ● | ● |
| v8 | 4.10 Enforce Automatic Device Lockout on Portable End- User Devices<br>Enforce automatic device lockout following a predetermined threshold of local failed authentication attempts on portable end-user devices, where supported. For laptops, do not allow more than 20 failed authentication attempts; for tablets and smartphones, no more than 10 failed authentication attempts. Example implementations include Microsoft® InTune Device Lock and Apple® Configuration Profile maxFailedAttempts. |  | ● | ● |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230348
Rule ID: SV-230348r902725
STIG ID: RHEL-08-020040
Severity: CAT II
```

<a id="rec-5-4-3-14"></a>

### 5.4.3.14 Ensure the number of concurrent sessions is configured (Automated)

*PDF pages 1197-1198*

#### Profile Applicability

- STIG

#### Description

The operating system must limit the number of concurrent sessions to ten for all accounts and/or account types.

#### Rationale

Operating system management includes the ability to control the number of users and user sessions that utilize an operating system. Limiting the number of allowed users and sessions per user is helpful in reducing the risks related to DoS attacks.

This requirement addresses concurrent sessions for information system accounts and does not address concurrent sessions by single users via multiple system accounts. The maximum number of concurrent sessions should be defined based on mission needs and the operational environment for each system.

#### Audit

Verify the operating system limits the number of concurrent sessions to "10" for all accounts and/or account types by issuing the following command:

```
# grep -r -s '^[^#].*maxlogins' /etc/security/limits.conf /etc/security/limits.d/*.conf

* hard maxlogins 10
```

This can be set as a global domain (with the * wildcard) but may be set differently for multiple domains. If the "maxlogins" item is missing, commented out, or the value is set greater than "10" and is not documented with the Information System Security Officer (ISSO) as an operational requirement for all domains that have the "maxlogins" item assigned, this is a finding.

#### Remediation

Configure the operating system to limit the number of concurrent sessions to "10" for all accounts and/or account types. Add the following line to the top of the "/etc/security/limits.conf" or in a ".conf" file defined in "/etc/security/limits.d/":

```
* hard maxlogins 10
```

#### References

1. NIST SP 800-53 :: AC-10

2. NIST SP 800-53A :: AC-10.1 (ii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230346
Rule ID: SV-230346r877399
STIG ID: RHEL-08-020024
Severity: CAT III
```

<a id="rec-5-4-3-15"></a>

### 5.4.3.15 Ensure all local interactive users are assigned a home directory upon creation (Automated)

*PDF pages 1199-1200*

#### Profile Applicability

- STIG

#### Description

All local interactive user accounts must be assigned a home directory upon creation.

#### Rationale

If local interactive users are not assigned a valid home directory, there is no place for the storage and control of files they should own.

#### Audit

Verify all local interactive users are assigned a home directory upon creation with the following command:

```
# grep -i create_home /etc/login.defs

CREATE_HOME yes
```

If the value for "CREATE_HOME" parameter is not set to "yes", the line is missing, or the line is commented out, this is a finding.

#### Remediation

Configure the operating system to assign home directories to all new local interactive users by setting the "CREATE_HOME" parameter in "/etc/login.defs" to "yes" as follows.

```
CREATE_HOME yes
```

#### References

1. NIST SP 800-53 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230324
Rule ID: SV-230324r627750
STIG ID: RHEL-08-010760
Severity: CAT II
```

<a id="rec-5-4-3-16"></a>

### 5.4.3.16 Ensure StopIdleSessionSec is configured (Automated)

*PDF pages 1201-1202*

#### Profile Applicability

- STIG

#### Description

The Operating System (OS) must terminate idle user sessions.

#### Rationale

Terminating an idle session within a short time period reduces the window of opportunity for unauthorized personnel to take control of a management session enabled on the console or console port that has been left unattended.

#### Audit

Verify that RHEL 8 logs out sessions that are idle for 15 minutes with the following command:

```
# grep -i ^StopIdleSessionSec /etc/systemd/logind.conf

StopIdleSessionSec=900
```

If "StopIdleSessionSec" is not configured to "900" seconds, this is a finding.

#### Remediation

Configure RHEL 8 to log out idle sessions by editing the /etc/systemd/logind.conf file with the following line:

```
StopIdleSessionSec=900
```

The "logind" service must be restarted for the changes to take effect. To restart the "logind" service, run the following command:

```
# systemctl restart systemd-logind
```

**Note:** To preserve running user programs such as tmux, uncomment and/or edit "KillUserProccesses=no" in "/etc/systemd/logind.conf".

#### References

1. NIST SP 800-53 :: SC-10

2. NIST SP 800-53A :: SC-10.1 (ii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.3 Configure Automatic Session Locking on Enterprise Assets<br>Configure automatic session locking on enterprise assets after a defined period of inactivity. For general purpose operating systems, the period must not exceed 15 minutes. For mobile end-user devices, the period must not exceed 2 minutes. | ● | ● | ● |
| v8 | 4.10 Enforce Automatic Device Lockout on Portable End- User Devices<br>Enforce automatic device lockout following a predetermined threshold of local failed authentication attempts on portable end-user devices, where supported. For laptops, do not allow more than 20 failed authentication attempts; for tablets and smartphones, no more than 10 failed authentication attempts. Example implementations include Microsoft® InTune Device Lock and Apple® Configuration Profile maxFailedAttempts. |  | ● | ● |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

GROUP ID: V-257258
RULE ID: SV-257258r942953
STIG ID: RHEL-08-020035
SEVERITY: CAT II
```
